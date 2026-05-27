package com.ticket.service.impl;

import com.github.pagehelper.PageHelper;
import com.github.pagehelper.PageInfo;
import com.ticket.entity.Seat;
import com.ticket.mapper.SeatMapper;
import com.ticket.service.SeatService;
import com.ticket.utils.PageResult;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.ArrayList;
import java.util.List;

/**
 * 座位 服务实现类
 */
@Service
public class SeatServiceImpl implements SeatService {

    @Autowired
    private SeatMapper seatMapper;

    @Override
    public List<Seat> findBySessionId(Integer sessionId) {
        return seatMapper.selectBySessionId(sessionId);
    }

    @Override
    public PageResult<Seat> findPage(Integer sessionId, Integer pageNum, Integer pageSize) {
        PageHelper.startPage(pageNum, pageSize);
        List<Seat> list = seatMapper.selectPage(sessionId);
        PageInfo<Seat> pageInfo = new PageInfo<>(list);
        return PageResult.of(list, pageInfo.getTotal(), pageNum, pageSize);
    }

    @Override
    public Seat findById(Integer id) {
        return seatMapper.selectById(id);
    }

    @Override
    public List<Seat> findByIds(List<Integer> ids) {
        if (ids == null || ids.isEmpty()) return new ArrayList<>();
        return seatMapper.selectByIds(ids);
    }

    @Override
    public void add(Seat seat) {
        if (seat.getStatus() == null) {
            seat.setStatus(0);
        }
        seatMapper.insert(seat);
    }

    @Override
    @Transactional
    public void batchAdd(Integer sessionId, String area, Integer rowCount, Integer colCount, Integer ticketTypeId) {
        batchAdd(sessionId, area, rowCount, colCount, ticketTypeId, null);
    }

    public void batchAdd(Integer sessionId, String area, Integer rowCount, Integer colCount, Integer ticketTypeId, Integer startRow) {
        if (startRow == null || startRow <= 1) {
            seatMapper.deleteBySessionAndArea(sessionId, area);
        }
        int fromRow = (startRow != null && startRow > 0) ? startRow : 1;
        int toRow = fromRow + rowCount - 1;

        List<Seat> seats = new ArrayList<>();
        for (int r = fromRow; r <= toRow; r++) {
            for (int c = 1; c <= colCount; c++) {
                Seat seat = new Seat();
                seat.setSessionId(sessionId);
                seat.setArea(area);
                seat.setRowNum(String.valueOf(r));
                seat.setSeatNum(String.valueOf(c));
                seat.setTicketTypeId(ticketTypeId);
                seats.add(seat);
            }
        }

        if (!seats.isEmpty()) {
            int batchSize = 500;
            for (int i = 0; i < seats.size(); i += batchSize) {
                int end = Math.min(i + batchSize, seats.size());
                seatMapper.batchInsert(seats.subList(i, end));
            }
        }
    }

    @Override
    public void update(Seat seat) {
        seatMapper.updateById(seat);
    }

    @Override
    public void delete(Integer id) {
        seatMapper.deleteById(id);
    }

    @Override
    public void deleteBySessionId(Integer sessionId) {
        seatMapper.deleteBySessionId(sessionId);
    }

    @Override
    public void deleteBySessionAndArea(Integer sessionId, String area) {
        seatMapper.deleteBySessionAndArea(sessionId, area);
    }

    @Override
    public void updateStatus(Integer id, Integer status) {
        seatMapper.updateStatus(id, status);
    }

    @Override
    @Transactional
    public int lockSeats(List<Integer> seatIds, Integer orderId) {
        return seatMapper.updateStatusByIds(seatIds, 2, orderId, 0);
    }

    @Override
    public void releaseByOrderId(Integer orderId) {
        seatMapper.releaseByOrderId(orderId);
    }
}
