package com.ticket.mapper;

import com.ticket.entity.Venue;
import org.apache.ibatis.annotations.Mapper;
import org.apache.ibatis.annotations.Param;

import java.util.List;

/**
 * 演出场馆 Mapper接口
 */
@Mapper
public interface VenueMapper {

    /** 分页查询场馆列表 */
    List<Venue> selectPage(@Param("name") String name);

    /** 查询所有启用的场馆 */
    List<Venue> selectAll();

    /** 根据ID查询场馆 */
    Venue selectById(@Param("id") Integer id);

    /** 新增场馆 */
    int insert(Venue venue);

    /** 更新场馆 */
    int updateById(Venue venue);

    /** 删除场馆 */
    int deleteById(@Param("id") Integer id);
}
