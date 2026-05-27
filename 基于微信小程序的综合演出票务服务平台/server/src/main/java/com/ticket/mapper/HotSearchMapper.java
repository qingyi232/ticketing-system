package com.ticket.mapper;

import com.ticket.entity.HotSearch;
import org.apache.ibatis.annotations.Mapper;
import org.apache.ibatis.annotations.Param;

import java.util.List;

/**
 * 热门搜索 Mapper接口
 */
@Mapper
public interface HotSearchMapper {

    /** 分页查询热搜列表 */
    List<HotSearch> selectPage();

    /** 查询所有启用的热搜（按排序号排序） */
    List<HotSearch> selectAll();

    /** 根据ID查询热搜 */
    HotSearch selectById(@Param("id") Integer id);

    /** 新增热搜 */
    int insert(HotSearch hotSearch);

    /** 更新热搜 */
    int updateById(HotSearch hotSearch);

    /** 删除热搜 */
    int deleteById(@Param("id") Integer id);
}
