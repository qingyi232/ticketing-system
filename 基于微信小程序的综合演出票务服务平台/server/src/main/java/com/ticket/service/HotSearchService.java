package com.ticket.service;

import com.ticket.entity.HotSearch;
import com.ticket.utils.PageResult;

import java.util.List;

/**
 * 热门搜索 服务接口
 */
public interface HotSearchService {

    /** 分页查询热搜列表 */
    PageResult<HotSearch> findPage(Integer pageNum, Integer pageSize);

    /** 查询所有启用的热搜 */
    List<HotSearch> findAll();

    /** 根据ID查询热搜 */
    HotSearch findById(Integer id);

    /** 新增热搜 */
    void add(HotSearch hotSearch);

    /** 更新热搜 */
    void update(HotSearch hotSearch);

    /** 删除热搜 */
    void delete(Integer id);
}
