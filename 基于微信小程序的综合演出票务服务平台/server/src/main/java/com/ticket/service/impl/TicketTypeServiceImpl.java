package com.ticket.service.impl;

import com.github.pagehelper.PageHelper;
import com.github.pagehelper.PageInfo;
import com.ticket.entity.TicketType;
import com.ticket.mapper.ActivityMapper;
import com.ticket.mapper.TicketTypeMapper;
import com.ticket.service.TicketTypeService;
import com.ticket.utils.PageResult;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.util.List;

/**
 * 票种 服务实现类
 */
@Service
public class TicketTypeServiceImpl implements TicketTypeService {

    @Autowired
    private TicketTypeMapper ticketTypeMapper;

    @Autowired
    private ActivityMapper activityMapper;

    @Override
    public List<TicketType> findBySessionId(Integer sessionId) {
        return ticketTypeMapper.selectBySessionId(sessionId);
    }

    @Override
    public PageResult<TicketType> findPage(Integer sessionId, Integer pageNum, Integer pageSize) {
        PageHelper.startPage(pageNum, pageSize);
        List<TicketType> list = ticketTypeMapper.selectPage(sessionId);
        PageInfo<TicketType> pageInfo = new PageInfo<>(list);
        return PageResult.of(list, pageInfo.getTotal(), pageNum, pageSize);
    }

    @Override
    public TicketType findById(Integer id) {
        return ticketTypeMapper.selectById(id);
    }

    @Override
    public void add(TicketType ticketType) {
        if (ticketType.getRemainCount() == null) {
            ticketType.setRemainCount(ticketType.getTotalCount());
        }
        if (ticketType.getStatus() == null) {
            ticketType.setStatus(1);
        }
        ticketTypeMapper.insert(ticketType);
        if (ticketType.getActivityId() != null) {
            activityMapper.updatePriceRange(ticketType.getActivityId());
        }
    }

    @Override
    public void update(TicketType ticketType) {
        ticketTypeMapper.updateById(ticketType);
        if (ticketType.getActivityId() != null) {
            activityMapper.updatePriceRange(ticketType.getActivityId());
        } else {
            TicketType existing = ticketTypeMapper.selectById(ticketType.getId());
            if (existing != null && existing.getActivityId() != null) {
                activityMapper.updatePriceRange(existing.getActivityId());
            }
        }
    }

    @Override
    public void delete(Integer id) {
        TicketType existing = ticketTypeMapper.selectById(id);
        ticketTypeMapper.deleteById(id);
        if (existing != null && existing.getActivityId() != null) {
            activityMapper.updatePriceRange(existing.getActivityId());
        }
    }

    @Override
    public boolean decreaseStock(Integer id, Integer quantity) {
        return ticketTypeMapper.decreaseStock(id, quantity) > 0;
    }

    @Override
    public void increaseStock(Integer id, Integer quantity) {
        ticketTypeMapper.increaseStock(id, quantity);
    }
}
