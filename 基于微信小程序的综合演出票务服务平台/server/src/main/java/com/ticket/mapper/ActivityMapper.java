package com.ticket.mapper;

import com.ticket.entity.Activity;
import org.apache.ibatis.annotations.Mapper;
import org.apache.ibatis.annotations.Param;

import java.util.List;
import java.util.Map;

/**
 * 演出活动 Mapper接口
 */
@Mapper
public interface ActivityMapper {

    /** 分页查询活动列表（关联分类和场馆） */
    List<Activity> selectPage(@Param("name") String name,
                              @Param("categoryId") Integer categoryId,
                              @Param("status") Integer status);

    /** 根据ID查询活动详情（关联分类和场馆） */
    Activity selectById(@Param("id") Integer id);

    /** 新增活动 */
    int insert(Activity activity);

    /** 更新活动 */
    int updateById(Activity activity);

    /** 删除活动 */
    int deleteById(@Param("id") Integer id);

    /** 更新活动状态（上架/下架） */
    int updateStatus(@Param("id") Integer id, @Param("status") Integer status);

    /** 增加浏览量 */
    int incrementViewCount(@Param("id") Integer id);

    /** 更新想看人数 */
    int updateWantCount(@Param("id") Integer id, @Param("count") Integer count);

    /** 查询活动总数 */
    int selectCount();

    /** 按分类统计活动数量 */
    List<Map<String, Object>> selectCountByCategory();

    /** 查询票房排行榜（前10） */
    List<Map<String, Object>> selectSalesRanking();

    /** 根据票档价格自动更新活动的最低/最高价格 */
    int updatePriceRange(@Param("id") Integer id);
}
