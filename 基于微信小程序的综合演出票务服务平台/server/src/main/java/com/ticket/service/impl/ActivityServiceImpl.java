package com.ticket.service.impl;

import com.github.pagehelper.PageHelper;
import com.github.pagehelper.PageInfo;
import com.ticket.entity.Activity;
import com.ticket.mapper.ActivityMapper;
import com.ticket.service.ActivityService;
import com.ticket.utils.PageResult;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.util.List;
import java.util.Map;

/**
 * 演出活动 服务实现类
 */
@Service
public class ActivityServiceImpl implements ActivityService {

    @Autowired
    private ActivityMapper activityMapper;

    @Override
    public PageResult<Activity> findPage(String name, Integer categoryId, Integer status, Integer pageNum, Integer pageSize) {
        PageHelper.startPage(pageNum, pageSize);
        List<Activity> list = activityMapper.selectPage(name, categoryId, status);
        PageInfo<Activity> pageInfo = new PageInfo<>(list);
        return PageResult.of(list, pageInfo.getTotal(), pageNum, pageSize);
    }

    @Override
    public Activity findById(Integer id) {
        return activityMapper.selectById(id);
    }

    @Override
    public void add(Activity activity) {
        if (activity.getStatus() == null) {
            activity.setStatus(0);
        }
        activityMapper.insert(activity);
    }

    @Override
    public void update(Activity activity) {
        activityMapper.updateById(activity);
    }

    @Override
    public void delete(Integer id) {
        activityMapper.deleteById(id);
    }

    @Override
    public void changeStatus(Integer id, Integer status) {
        activityMapper.updateStatus(id, status);
    }

    @Override
    public void incrementViewCount(Integer id) {
        activityMapper.incrementViewCount(id);
    }

    @Override
    public int getCount() {
        return activityMapper.selectCount();
    }

    @Override
    public List<Map<String, Object>> getCountByCategory() {
        return activityMapper.selectCountByCategory();
    }

    @Override
    public List<Map<String, Object>> getSalesRanking() {
        return activityMapper.selectSalesRanking();
    }
}
