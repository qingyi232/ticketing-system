package com.ticket.service.impl;

import cn.hutool.core.util.IdUtil;
import cn.hutool.core.util.StrUtil;
import com.github.pagehelper.PageHelper;
import com.github.pagehelper.PageInfo;
import com.ticket.entity.Seat;
import com.ticket.entity.TicketOrder;
import com.ticket.entity.TicketType;
import com.ticket.mapper.SeatMapper;
import com.ticket.mapper.TicketOrderMapper;
import com.ticket.mapper.TicketTypeMapper;
import com.ticket.service.TicketOrderService;
import com.ticket.utils.PageResult;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.math.BigDecimal;
import java.util.Arrays;
import java.util.Date;
import java.util.List;
import java.util.Map;
import java.util.stream.Collectors;

/**
 * 票务订单 服务实现类
 */
@Service
public class TicketOrderServiceImpl implements TicketOrderService {

    @Autowired
    private TicketOrderMapper ticketOrderMapper;

    @Autowired
    private TicketTypeMapper ticketTypeMapper;

    @Autowired
    private SeatMapper seatMapper;

    @Override
    public PageResult<TicketOrder> findPage(String orderNo, Integer status, String activityName, Integer userId, Integer pageNum, Integer pageSize) {
        PageHelper.startPage(pageNum, pageSize);
        List<TicketOrder> list = ticketOrderMapper.selectPage(orderNo, status, activityName, userId);
        PageInfo<TicketOrder> pageInfo = new PageInfo<>(list);
        return PageResult.of(list, pageInfo.getTotal(), pageNum, pageSize);
    }

    @Override
    public TicketOrder findById(Integer id) {
        return ticketOrderMapper.selectById(id);
    }

    @Override
    @Transactional
    public TicketOrder createOrder(TicketOrder order) {
        TicketType ticketType = ticketTypeMapper.selectById(order.getTicketTypeId());
        if (ticketType == null) {
            throw new RuntimeException("票种不存在");
        }

        String seatIdsStr = order.getSeatIds();
        boolean hasSeat = StrUtil.isNotBlank(seatIdsStr);

        if (hasSeat) {
            List<Integer> seatIdList = Arrays.stream(seatIdsStr.split(","))
                    .map(String::trim).filter(s -> !s.isEmpty())
                    .map(Integer::parseInt).collect(Collectors.toList());

            if (seatIdList.isEmpty()) {
                throw new RuntimeException("请选择座位");
            }

            List<Seat> seats = seatMapper.selectByIds(seatIdList);
            if (seats.size() != seatIdList.size()) {
                throw new RuntimeException("部分座位不存在");
            }
            for (Seat seat : seats) {
                if (!seat.getSessionId().equals(order.getSessionId())) {
                    throw new RuntimeException("座位不属于当前场次");
                }
            }

            order.setQuantity(seatIdList.size());
            order.setOrderNo(IdUtil.getSnowflakeNextIdStr());
            order.setStatus(0);
            order.setUnitPrice(ticketType.getPrice());

            BigDecimal total = BigDecimal.ZERO;
            StringBuilder seatInfoBuilder = new StringBuilder();
            for (Seat seat : seats) {
                BigDecimal price = seat.getTicketPrice() != null ? seat.getTicketPrice() : ticketType.getPrice();
                total = total.add(price);
                if (seatInfoBuilder.length() > 0) seatInfoBuilder.append(", ");
                seatInfoBuilder.append(seat.getArea()).append(" ")
                        .append(seat.getRowNum()).append("排")
                        .append(seat.getSeatNum()).append("座");
            }
            order.setSeatInfo(seatInfoBuilder.toString());
            order.setTotalAmount(total);

            ticketOrderMapper.insert(order);

            /* 原子锁定座位：AND status=0 保证并发安全，只有一个请求能锁定成功 */
            int locked = seatMapper.updateStatusByIds(seatIdList, 1, order.getId(), 0);
            if (locked != seatIdList.size()) {
                throw new RuntimeException("部分座位已被他人选走，请重新选座");
            }

            ticketTypeMapper.decreaseStock(ticketType.getId(), seatIdList.size());
        } else {
            if (ticketType.getRemainCount() < order.getQuantity()) {
                throw new RuntimeException("库存不足");
            }

            order.setOrderNo(IdUtil.getSnowflakeNextIdStr());
            order.setUnitPrice(ticketType.getPrice());
            order.setTotalAmount(ticketType.getPrice().multiply(new BigDecimal(order.getQuantity())));
            order.setStatus(0);

            int rows = ticketTypeMapper.decreaseStock(ticketType.getId(), order.getQuantity());
            if (rows <= 0) {
                throw new RuntimeException("库存不足，下单失败");
            }

            ticketOrderMapper.insert(order);
        }

        return ticketOrderMapper.selectById(order.getId());
    }

    @Override
    @Transactional
    public void payOrder(Integer id) {
        TicketOrder order = ticketOrderMapper.selectById(id);
        if (order == null) {
            throw new RuntimeException("订单不存在");
        }
        if (order.getStatus() != 0) {
            throw new RuntimeException("订单状态不正确，无法支付");
        }
        String verifyCode = "VF" + IdUtil.getSnowflakeNextIdStr();
        TicketOrder updateOrder = new TicketOrder();
        updateOrder.setId(id);
        updateOrder.setStatus(1);
        updateOrder.setPayTime(new Date());
        updateOrder.setQrCode(verifyCode);
        ticketOrderMapper.updateById(updateOrder);

        /* 如果有锁定的座位，将座位状态从锁定(1)改为已售(2) */
        seatMapper.confirmByOrderId(id);
    }

    @Override
    public void verifyOrder(Integer id) {
        TicketOrder order = ticketOrderMapper.selectById(id);
        if (order == null) {
            throw new RuntimeException("订单不存在");
        }
        if (order.getStatus() != 1) {
            throw new RuntimeException("订单状态不正确，无法核销");
        }
        TicketOrder updateOrder = new TicketOrder();
        updateOrder.setId(id);
        updateOrder.setStatus(2);
        updateOrder.setVerifyTime(new Date());
        ticketOrderMapper.updateById(updateOrder);
    }

    @Override
    @Transactional
    public TicketOrder verifyByCode(String qrCode) {
        if (StrUtil.isBlank(qrCode)) {
            throw new RuntimeException("核验码不能为空");
        }
        TicketOrder order = ticketOrderMapper.selectByQrCode(qrCode);
        if (order == null) {
            throw new RuntimeException("无效的核验码");
        }
        if (order.getStatus() == 2) {
            throw new RuntimeException("该订单已核销，请勿重复核销");
        }
        if (order.getStatus() != 1) {
            throw new RuntimeException("订单状态不正确，无法核销（当前状态：" + order.getStatus() + "）");
        }
        TicketOrder updateOrder = new TicketOrder();
        updateOrder.setId(order.getId());
        updateOrder.setStatus(2);
        updateOrder.setVerifyTime(new Date());
        ticketOrderMapper.updateById(updateOrder);
        order.setStatus(2);
        order.setVerifyTime(updateOrder.getVerifyTime());
        return order;
    }

    @Override
    public void applyRefund(Integer id) {
        TicketOrder order = ticketOrderMapper.selectById(id);
        if (order == null) {
            throw new RuntimeException("订单不存在");
        }
        if (order.getStatus() != 1) {
            throw new RuntimeException("订单状态不正确，无法申请退款");
        }
        ticketOrderMapper.updateStatus(id, 5);
    }

    @Override
    @Transactional
    public void approveRefund(Integer id) {
        TicketOrder order = ticketOrderMapper.selectById(id);
        if (order == null) {
            throw new RuntimeException("订单不存在");
        }
        if (order.getStatus() != 5) {
            throw new RuntimeException("该订单未在退款审核中");
        }
        TicketOrder updateOrder = new TicketOrder();
        updateOrder.setId(id);
        updateOrder.setStatus(3);
        updateOrder.setRefundTime(new Date());
        ticketOrderMapper.updateById(updateOrder);

        ticketTypeMapper.increaseStock(order.getTicketTypeId(), order.getQuantity());
        seatMapper.releaseByOrderId(id);
    }

    @Override
    public void rejectRefund(Integer id) {
        TicketOrder order = ticketOrderMapper.selectById(id);
        if (order == null) {
            throw new RuntimeException("订单不存在");
        }
        if (order.getStatus() != 5) {
            throw new RuntimeException("该订单未在退款审核中");
        }
        ticketOrderMapper.updateStatus(id, 1);
    }

    @Override
    @Transactional
    public void cancelOrder(Integer id) {
        TicketOrder order = ticketOrderMapper.selectById(id);
        if (order == null) {
            throw new RuntimeException("订单不存在");
        }
        if (order.getStatus() != 0 && order.getStatus() != 1) {
            throw new RuntimeException("订单状态不正确，无法取消");
        }
        ticketOrderMapper.updateStatus(id, 4);

        /* 待支付和已支付的订单都已扣减库存，取消时都需要恢复 */
        ticketTypeMapper.increaseStock(order.getTicketTypeId(), order.getQuantity());
        seatMapper.releaseByOrderId(id);
    }

    @Override
    public int getCount() {
        return ticketOrderMapper.selectCount();
    }

    @Override
    public BigDecimal getTodaySales() {
        return ticketOrderMapper.selectTodaySales();
    }

    @Override
    public BigDecimal getWeekSales() {
        return ticketOrderMapper.selectWeekSales();
    }

    @Override
    public BigDecimal getMonthSales() {
        return ticketOrderMapper.selectMonthSales();
    }

    @Override
    public List<Map<String, Object>> getOrderCountTrend() {
        return ticketOrderMapper.selectOrderCountTrend();
    }

    @Override
    public List<Map<String, Object>> getRevenueTrend() {
        return ticketOrderMapper.selectRevenueTrend();
    }

    @Override
    public List<Map<String, Object>> getStatusDistribution() {
        return ticketOrderMapper.selectStatusDistribution();
    }

    @Override
    public List<TicketOrder> findByUserId(Integer userId, Integer status) {
        return ticketOrderMapper.selectByUserId(userId, status);
    }
}
