package com.ticket.service.impl;

import com.github.pagehelper.PageHelper;
import com.github.pagehelper.PageInfo;
import com.ticket.entity.ActivityCategory;
import com.ticket.mapper.ActivityCategoryMapper;
import com.ticket.service.ActivityCategoryService;
import com.ticket.utils.PageResult;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.util.List;

/**
 * 活动分类 服务实现类
 */
@Service
public class ActivityCategoryServiceImpl implements ActivityCategoryService {

    @Autowired
    private ActivityCategoryMapper activityCategoryMapper;

    @Override
    public PageResult<ActivityCategory> findPage(String name, Integer pageNum, Integer pageSize) {
        PageHelper.startPage(pageNum, pageSize);
        List<ActivityCategory> list = activityCategoryMapper.selectPage(name);
        PageInfo<ActivityCategory> pageInfo = new PageInfo<>(list);
        return PageResult.of(list, pageInfo.getTotal(), pageNum, pageSize);
    }

    @Override
    public List<ActivityCategory> findAll() {
        return activityCategoryMapper.selectAll();
    }

    @Override
    public ActivityCategory findById(Integer id) {
        return activityCategoryMapper.selectById(id);
    }

    @Override
    public void add(ActivityCategory category) {
        activityCategoryMapper.insert(category);
    }

    @Override
    public void update(ActivityCategory category) {
        activityCategoryMapper.updateById(category);
    }

    @Override
    public void delete(Integer id) {
        activityCategoryMapper.deleteById(id);
    }
}
