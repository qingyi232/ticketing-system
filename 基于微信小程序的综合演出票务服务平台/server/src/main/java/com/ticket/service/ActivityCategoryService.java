package com.ticket.service;

import com.ticket.entity.ActivityCategory;
import com.ticket.utils.PageResult;

import java.util.List;

/**
 * 活动分类 服务接口
 */
public interface ActivityCategoryService {

    /** 分页查询分类列表 */
    PageResult<ActivityCategory> findPage(String name, Integer pageNum, Integer pageSize);

    /** 查询所有启用的分类 */
    List<ActivityCategory> findAll();

    /** 根据ID查询分类 */
    ActivityCategory findById(Integer id);

    /** 新增分类 */
    void add(ActivityCategory category);

    /** 更新分类 */
    void update(ActivityCategory category);

    /** 删除分类 */
    void delete(Integer id);
}
