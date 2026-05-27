package com.ticket.service.impl;

import com.github.pagehelper.PageHelper;
import com.github.pagehelper.PageInfo;
import com.ticket.entity.Review;
import com.ticket.mapper.ReviewMapper;
import com.ticket.service.ReviewService;
import com.ticket.utils.PageResult;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.util.List;

/**
 * 评价 服务实现类
 */
@Service
public class ReviewServiceImpl implements ReviewService {

    @Autowired
    private ReviewMapper reviewMapper;

    @Override
    public PageResult<Review> findPage(Integer activityId, Integer userId, Integer pageNum, Integer pageSize) {
        PageHelper.startPage(pageNum, pageSize);
        List<Review> list = reviewMapper.selectPage(activityId, userId);
        PageInfo<Review> pageInfo = new PageInfo<>(list);
        return PageResult.of(list, pageInfo.getTotal(), pageNum, pageSize);
    }

    @Override
    public List<Review> findByActivityId(Integer activityId) {
        return reviewMapper.selectByActivityId(activityId);
    }

    @Override
    public Review findById(Integer id) {
        return reviewMapper.selectById(id);
    }

    @Override
    public Review findByOrderId(Integer orderId) {
        return reviewMapper.selectByOrderId(orderId);
    }

    @Override
    public void add(Review review) {
        if (review.getOrderId() != null) {
            Review existing = reviewMapper.selectByOrderId(review.getOrderId());
            if (existing != null) {
                throw new RuntimeException("该订单已评价，不可重复评价");
            }
        }
        if (review.getStatus() == null) {
            review.setStatus(1);
        }
        reviewMapper.insert(review);
    }

    @Override
    public void toggleStatus(Integer id) {
        Review review = reviewMapper.selectById(id);
        if (review == null) {
            throw new RuntimeException("评价不存在");
        }
        int newStatus = review.getStatus() == 1 ? 0 : 1;
        reviewMapper.updateStatus(id, newStatus);
    }

    @Override
    public void delete(Integer id) {
        reviewMapper.deleteById(id);
    }
}
