package com.ticket.config;

import com.ticket.entity.TicketOrder;
import com.ticket.mapper.SeatMapper;
import com.ticket.mapper.TicketOrderMapper;
import com.ticket.mapper.TicketTypeMapper;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.scheduling.annotation.Scheduled;
import org.springframework.stereotype.Component;
import org.springframework.transaction.annotation.Transactional;

import java.util.List;

/**
 * 订单超时自动取消定时任务
 * 每分钟扫描超过30分钟未支付的订单，自动取消并释放座位和库存
 */
@Component
public class OrderTimeoutJob {

    private static final Logger log = LoggerFactory.getLogger(OrderTimeoutJob.class);

    private static final int TIMEOUT_MINUTES = 30;

    @Autowired
    private TicketOrderMapper ticketOrderMapper;

    @Autowired
    private TicketTypeMapper ticketTypeMapper;

    @Autowired
    private SeatMapper seatMapper;

    @Scheduled(fixedRate = 60000)
    @Transactional
    public void cancelExpiredOrders() {
        List<TicketOrder> expiredOrders = ticketOrderMapper.selectExpiredUnpaid(TIMEOUT_MINUTES);
        if (expiredOrders == null || expiredOrders.isEmpty()) {
            return;
        }
        for (TicketOrder order : expiredOrders) {
            try {
                ticketOrderMapper.updateStatus(order.getId(), 4);
                ticketTypeMapper.increaseStock(order.getTicketTypeId(), order.getQuantity());
                seatMapper.releaseByOrderId(order.getId());
                log.info("自动取消超时订单: id={}", order.getId());
            } catch (Exception e) {
                log.error("取消超时订单失败: id={}", order.getId(), e);
            }
        }
        log.info("本轮超时订单处理完成，共处理 {} 笔", expiredOrders.size());
    }
}
