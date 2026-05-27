package com.ticket.service.impl;

import com.github.pagehelper.PageHelper;
import com.github.pagehelper.PageInfo;
import com.ticket.entity.Feedback;
import com.ticket.mapper.FeedbackMapper;
import com.ticket.service.FeedbackService;
import com.ticket.utils.PageResult;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.util.List;

/**
 * 用户反馈 服务实现类
 */
@Service
public class FeedbackServiceImpl implements FeedbackService {

    @Autowired
    private FeedbackMapper feedbackMapper;

    @Override
    public PageResult<Feedback> findPage(Integer status, Integer pageNum, Integer pageSize) {
        PageHelper.startPage(pageNum, pageSize);
        List<Feedback> list = feedbackMapper.selectPage(status);
        PageInfo<Feedback> pageInfo = new PageInfo<>(list);
        return PageResult.of(list, pageInfo.getTotal(), pageNum, pageSize);
    }

    @Override
    public Feedback findById(Integer id) {
        return feedbackMapper.selectById(id);
    }

    @Override
    public List<Feedback> findByUserId(Integer userId) {
        return feedbackMapper.selectByUserId(userId);
    }

    @Override
    public void add(Feedback feedback) {
        feedbackMapper.insert(feedback);
    }

    @Override
    public void reply(Integer id, String reply) {
        Feedback feedback = new Feedback();
        feedback.setId(id);
        feedback.setReply(reply);
        feedback.setStatus(1);
        feedbackMapper.updateById(feedback);
    }

    @Override
    public void delete(Integer id) {
        feedbackMapper.deleteById(id);
    }
}
