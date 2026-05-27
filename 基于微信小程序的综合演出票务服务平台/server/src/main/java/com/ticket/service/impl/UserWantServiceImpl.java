package com.ticket.service.impl;

import com.github.pagehelper.PageHelper;
import com.github.pagehelper.PageInfo;
import com.ticket.entity.UserWant;
import com.ticket.mapper.ActivityMapper;
import com.ticket.mapper.UserWantMapper;
import com.ticket.service.UserWantService;
import com.ticket.utils.PageResult;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.List;

/**
 * 用户想看 服务实现类
 */
@Service
public class UserWantServiceImpl implements UserWantService {

    @Autowired
    private UserWantMapper userWantMapper;

    @Autowired
    private ActivityMapper activityMapper;

    @Override
    public List<UserWant> findByUserId(Integer userId) {
        return userWantMapper.selectByUserId(userId);
    }

    @Override
    public PageResult<UserWant> findPage(Integer userId, Integer activityId, Integer pageNum, Integer pageSize) {
        PageHelper.startPage(pageNum, pageSize);
        List<UserWant> list = userWantMapper.selectPage(userId, activityId);
        PageInfo<UserWant> pageInfo = new PageInfo<>(list);
        return PageResult.of(list, pageInfo.getTotal(), pageNum, pageSize);
    }

    @Override
    @Transactional
    public void addWant(Integer userId, Integer activityId) {
        UserWant exist = userWantMapper.selectByUserAndActivity(userId, activityId);
        if (exist != null) {
            throw new RuntimeException("已经添加过想看了");
        }
        UserWant userWant = new UserWant();
        userWant.setUserId(userId);
        userWant.setActivityId(activityId);
        userWantMapper.insert(userWant);
        activityMapper.updateWantCount(activityId, 1);
    }

    @Override
    @Transactional
    public void removeWant(Integer userId, Integer activityId) {
        userWantMapper.deleteByUserAndActivity(userId, activityId);
        activityMapper.updateWantCount(activityId, -1);
    }

    @Override
    public boolean isWanted(Integer userId, Integer activityId) {
        return userWantMapper.selectByUserAndActivity(userId, activityId) != null;
    }
}
