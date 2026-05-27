package com.ticket.service.impl;

import com.github.pagehelper.PageHelper;
import com.github.pagehelper.PageInfo;
import com.ticket.entity.Banner;
import com.ticket.mapper.BannerMapper;
import com.ticket.service.BannerService;
import com.ticket.utils.PageResult;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.util.List;

/**
 * 轮播图 服务实现类
 */
@Service
public class BannerServiceImpl implements BannerService {

    @Autowired
    private BannerMapper bannerMapper;

    @Override
    public PageResult<Banner> findPage(Integer pageNum, Integer pageSize) {
        PageHelper.startPage(pageNum, pageSize);
        List<Banner> list = bannerMapper.selectPage();
        PageInfo<Banner> pageInfo = new PageInfo<>(list);
        return PageResult.of(list, pageInfo.getTotal(), pageNum, pageSize);
    }

    @Override
    public List<Banner> findAll() {
        return bannerMapper.selectAll();
    }

    @Override
    public Banner findById(Integer id) {
        return bannerMapper.selectById(id);
    }

    @Override
    public void add(Banner banner) {
        if (banner.getStatus() == null) {
            banner.setStatus(1);
        }
        bannerMapper.insert(banner);
    }

    @Override
    public void update(Banner banner) {
        bannerMapper.updateById(banner);
    }

    @Override
    public void delete(Integer id) {
        bannerMapper.deleteById(id);
    }
}
