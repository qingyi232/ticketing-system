package com.ticket.mapper;

import com.ticket.entity.Review;
import org.apache.ibatis.annotations.Mapper;
import org.apache.ibatis.annotations.Param;

import java.util.List;

/**
 * 评价 Mapper接口
 */
@Mapper
public interface ReviewMapper {

    /** 分页查询评价列表（关联用户和活动信息） */
    List<Review> selectPage(@Param("activityId") Integer activityId, @Param("userId") Integer userId);

    /** 根据活动ID查询评价列表 */
    List<Review> selectByActivityId(@Param("activityId") Integer activityId);

    /** 根据ID查询评价 */
    Review selectById(@Param("id") Integer id);

    /** 新增评价 */
    int insert(Review review);

    /** 更新评价 */
    int updateById(Review review);

    /** 更新评价状态（显示/隐藏） */
    int updateStatus(@Param("id") Integer id, @Param("status") Integer status);

    /** 根据订单ID查询评价 */
    Review selectByOrderId(@Param("orderId") Integer orderId);

    /** 删除评价 */
    int deleteById(@Param("id") Integer id);
}
