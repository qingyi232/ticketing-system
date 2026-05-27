package com.ticket.mapper;

import com.ticket.entity.Banner;
import org.apache.ibatis.annotations.Mapper;
import org.apache.ibatis.annotations.Param;

import java.util.List;

/**
 * 轮播图 Mapper接口
 */
@Mapper
public interface BannerMapper {

    /** 分页查询轮播图列表 */
    List<Banner> selectPage();

    /** 查询所有启用的轮播图（按排序号排序） */
    List<Banner> selectAll();

    /** 根据ID查询轮播图 */
    Banner selectById(@Param("id") Integer id);

    /** 新增轮播图 */
    int insert(Banner banner);

    /** 更新轮播图 */
    int updateById(Banner banner);

    /** 删除轮播图 */
    int deleteById(@Param("id") Integer id);
}
