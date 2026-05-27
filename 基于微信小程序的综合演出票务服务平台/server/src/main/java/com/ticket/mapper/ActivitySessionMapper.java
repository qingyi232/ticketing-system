package com.ticket.mapper;

import com.ticket.entity.ActivitySession;
import org.apache.ibatis.annotations.Mapper;
import org.apache.ibatis.annotations.Param;

import java.util.List;

/**
 * 演出场次 Mapper接口
 */
@Mapper
public interface ActivitySessionMapper {

    /** 根据活动ID查询场次列表 */
    List<ActivitySession> selectByActivityId(@Param("activityId") Integer activityId);

    /** 分页查询场次列表 */
    List<ActivitySession> selectPage(@Param("activityId") Integer activityId);

    /** 根据ID查询场次 */
    ActivitySession selectById(@Param("id") Integer id);

    /** 新增场次 */
    int insert(ActivitySession session);

    /** 更新场次 */
    int updateById(ActivitySession session);

    /** 删除场次 */
    int deleteById(@Param("id") Integer id);

    /** 根据活动ID删除所有场次 */
    int deleteByActivityId(@Param("activityId") Integer activityId);
}
