package com.ticket.service;

import com.ticket.entity.Banner;
import com.ticket.utils.PageResult;

import java.util.List;

/**
 * 轮播图 服务接口
 */
public interface BannerService {

    /** 分页查询轮播图列表 */
    PageResult<Banner> findPage(Integer pageNum, Integer pageSize);

    /** 查询所有启用的轮播图 */
    List<Banner> findAll();

    /** 根据ID查询轮播图 */
    Banner findById(Integer id);

    /** 新增轮播图 */
    void add(Banner banner);

    /** 更新轮播图 */
    void update(Banner banner);

    /** 删除轮播图 */
    void delete(Integer id);
}
