package com.ticket.service;

import com.ticket.entity.Review;
import com.ticket.utils.PageResult;

import java.util.List;

/**
 * 评价 服务接口
 */
public interface ReviewService {

    /** 分页查询评价列表 */
    PageResult<Review> findPage(Integer activityId, Integer userId, Integer pageNum, Integer pageSize);

    /** 根据活动ID查询评价列表 */
    List<Review> findByActivityId(Integer activityId);

    /** 根据ID查询评价 */
    Review findById(Integer id);

    /** 根据订单ID查询评价 */
    Review findByOrderId(Integer orderId);

    /** 新增评价 */
    void add(Review review);

    /** 切换评价状态（显示/隐藏） */
    void toggleStatus(Integer id);

    /** 删除评价 */
    void delete(Integer id);
}
