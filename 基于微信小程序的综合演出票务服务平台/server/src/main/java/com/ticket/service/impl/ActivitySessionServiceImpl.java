package com.ticket.service.impl;

import com.github.pagehelper.PageHelper;
import com.github.pagehelper.PageInfo;
import com.ticket.entity.ActivitySession;
import com.ticket.mapper.ActivitySessionMapper;
import com.ticket.service.ActivitySessionService;
import com.ticket.utils.PageResult;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.util.List;

/**
 * 演出场次 服务实现类
 */
@Service
public class ActivitySessionServiceImpl implements ActivitySessionService {

    @Autowired
    private ActivitySessionMapper activitySessionMapper;

    @Override
    public List<ActivitySession> findByActivityId(Integer activityId) {
        return activitySessionMapper.selectByActivityId(activityId);
    }

    @Override
    public PageResult<ActivitySession> findPage(Integer activityId, Integer pageNum, Integer pageSize) {
        PageHelper.startPage(pageNum, pageSize);
        List<ActivitySession> list = activitySessionMapper.selectPage(activityId);
        PageInfo<ActivitySession> pageInfo = new PageInfo<>(list);
        return PageResult.of(list, pageInfo.getTotal(), pageNum, pageSize);
    }

    @Override
    public ActivitySession findById(Integer id) {
        return activitySessionMapper.selectById(id);
    }

    @Override
    public void add(ActivitySession session) {
        if (session.getStatus() == null) {
            session.setStatus(1);
        }
        activitySessionMapper.insert(session);
    }

    @Override
    public void update(ActivitySession session) {
        activitySessionMapper.updateById(session);
    }

    @Override
    public void delete(Integer id) {
        activitySessionMapper.deleteById(id);
    }
}
