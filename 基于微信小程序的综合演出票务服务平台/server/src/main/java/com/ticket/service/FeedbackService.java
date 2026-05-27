package com.ticket.service;

import com.ticket.entity.Feedback;
import com.ticket.utils.PageResult;

import java.util.List;

/**
 * 用户反馈 服务接口
 */
public interface FeedbackService {

    /** 分页查询反馈列表 */
    PageResult<Feedback> findPage(Integer status, Integer pageNum, Integer pageSize);

    /** 根据ID查询反馈 */
    Feedback findById(Integer id);

    /** 根据用户ID查询反馈列表 */
    List<Feedback> findByUserId(Integer userId);

    /** 新增反馈 */
    void add(Feedback feedback);

    /** 回复反馈 */
    void reply(Integer id, String reply);

    /** 删除反馈 */
    void delete(Integer id);
}
