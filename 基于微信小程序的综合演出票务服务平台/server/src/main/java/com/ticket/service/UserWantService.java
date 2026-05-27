package com.ticket.service;

import com.ticket.entity.UserWant;
import com.ticket.utils.PageResult;

import java.util.List;

/**
 * 用户想看 服务接口
 */
public interface UserWantService {

    /** 查询用户的想看列表 */
    List<UserWant> findByUserId(Integer userId);

    /** 分页查询想看列表 */
    PageResult<UserWant> findPage(Integer userId, Integer activityId, Integer pageNum, Integer pageSize);

    /** 添加想看 */
    void addWant(Integer userId, Integer activityId);

    /** 取消想看 */
    void removeWant(Integer userId, Integer activityId);

    /** 查询用户是否已想看某活动 */
    boolean isWanted(Integer userId, Integer activityId);
}
