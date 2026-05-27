package com.ticket.service;

import com.ticket.entity.ActivitySession;
import com.ticket.utils.PageResult;

import java.util.List;

/**
 * 演出场次 服务接口
 */
public interface ActivitySessionService {

    /** 根据活动ID查询场次列表 */
    List<ActivitySession> findByActivityId(Integer activityId);

    /** 分页查询场次列表 */
    PageResult<ActivitySession> findPage(Integer activityId, Integer pageNum, Integer pageSize);

    /** 根据ID查询场次 */
    ActivitySession findById(Integer id);

    /** 新增场次 */
    void add(ActivitySession session);

    /** 更新场次 */
    void update(ActivitySession session);

    /** 删除场次 */
    void delete(Integer id);
}
