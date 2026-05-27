package com.ticket.mapper;

import com.ticket.entity.ActivityCategory;
import org.apache.ibatis.annotations.Mapper;
import org.apache.ibatis.annotations.Param;

import java.util.List;

/**
 * 活动分类 Mapper接口
 */
@Mapper
public interface ActivityCategoryMapper {

    /** 分页查询分类列表 */
    List<ActivityCategory> selectPage(@Param("name") String name);

    /** 查询所有启用的分类 */
    List<ActivityCategory> selectAll();

    /** 根据ID查询分类 */
    ActivityCategory selectById(@Param("id") Integer id);

    /** 新增分类 */
    int insert(ActivityCategory category);

    /** 更新分类 */
    int updateById(ActivityCategory category);

    /** 删除分类 */
    int deleteById(@Param("id") Integer id);
}
