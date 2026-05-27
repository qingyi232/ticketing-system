package com.ticket.service;

import com.ticket.entity.Venue;
import com.ticket.utils.PageResult;

import java.util.List;

/**
 * 演出场馆 服务接口
 */
public interface VenueService {

    /** 分页查询场馆列表 */
    PageResult<Venue> findPage(String name, Integer pageNum, Integer pageSize);

    /** 查询所有启用的场馆 */
    List<Venue> findAll();

    /** 根据ID查询场馆 */
    Venue findById(Integer id);

    /** 新增场馆 */
    void add(Venue venue);

    /** 更新场馆 */
    void update(Venue venue);

    /** 删除场馆 */
    void delete(Integer id);
}
