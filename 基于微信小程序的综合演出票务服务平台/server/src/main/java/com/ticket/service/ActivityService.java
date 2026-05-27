package com.ticket.service;

import com.ticket.entity.Activity;
import com.ticket.utils.PageResult;

import java.util.List;
import java.util.Map;

/**
 * 演出活动 服务接口
 */
public interface ActivityService {

    /** 分页查询活动列表 */
    PageResult<Activity> findPage(String name, Integer categoryId, Integer status, Integer pageNum, Integer pageSize);

    /** 根据ID查询活动详情 */
    Activity findById(Integer id);

    /** 新增活动 */
    void add(Activity activity);

    /** 更新活动 */
    void update(Activity activity);

    /** 删除活动 */
    void delete(Integer id);

    /** 更新活动状态（上架/下架） */
    void changeStatus(Integer id, Integer status);

    /** 增加浏览量 */
    void incrementViewCount(Integer id);

    /** 查询活动总数 */
    int getCount();

    /** 按分类统计活动数量 */
    List<Map<String, Object>> getCountByCategory();

    /** 查询票房排行榜 */
    List<Map<String, Object>> getSalesRanking();
}
