package com.ticket.mapper;

import com.ticket.entity.UserWant;
import org.apache.ibatis.annotations.Mapper;
import org.apache.ibatis.annotations.Param;

import java.util.List;

/**
 * 用户想看 Mapper接口
 */
@Mapper
public interface UserWantMapper {

    /** 查询用户的想看列表（关联活动信息） */
    List<UserWant> selectByUserId(@Param("userId") Integer userId);

    /** 分页查询想看列表 */
    List<UserWant> selectPage(@Param("userId") Integer userId, @Param("activityId") Integer activityId);

    /** 查询用户是否已想看某活动 */
    UserWant selectByUserAndActivity(@Param("userId") Integer userId, @Param("activityId") Integer activityId);

    /** 新增想看记录 */
    int insert(UserWant userWant);

    /** 删除想看记录 */
    int deleteById(@Param("id") Integer id);

    /** 根据用户ID和活动ID删除 */
    int deleteByUserAndActivity(@Param("userId") Integer userId, @Param("activityId") Integer activityId);

    /** 统计活动的想看人数 */
    int selectCountByActivityId(@Param("activityId") Integer activityId);
}
