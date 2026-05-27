package com.ticket.mapper;

import com.ticket.entity.Feedback;
import org.apache.ibatis.annotations.Mapper;
import org.apache.ibatis.annotations.Param;

import java.util.List;

/**
 * 用户反馈 Mapper接口
 */
@Mapper
public interface FeedbackMapper {

    /** 分页查询反馈列表（关联用户信息） */
    List<Feedback> selectPage(@Param("status") Integer status);

    /** 根据ID查询反馈 */
    Feedback selectById(@Param("id") Integer id);

    /** 根据用户ID查询反馈列表 */
    List<Feedback> selectByUserId(@Param("userId") Integer userId);

    /** 新增反馈 */
    int insert(Feedback feedback);

    /** 更新反馈（回复） */
    int updateById(Feedback feedback);

    /** 删除反馈 */
    int deleteById(@Param("id") Integer id);
}
