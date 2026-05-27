package com.ticket.service.impl;

import com.github.pagehelper.PageHelper;
import com.github.pagehelper.PageInfo;
import com.ticket.entity.HotSearch;
import com.ticket.mapper.HotSearchMapper;
import com.ticket.service.HotSearchService;
import com.ticket.utils.PageResult;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.util.List;

/**
 * 热门搜索 服务实现类
 */
@Service
public class HotSearchServiceImpl implements HotSearchService {

    @Autowired
    private HotSearchMapper hotSearchMapper;

    @Override
    public PageResult<HotSearch> findPage(Integer pageNum, Integer pageSize) {
        PageHelper.startPage(pageNum, pageSize);
        List<HotSearch> list = hotSearchMapper.selectPage();
        PageInfo<HotSearch> pageInfo = new PageInfo<>(list);
        return PageResult.of(list, pageInfo.getTotal(), pageNum, pageSize);
    }

    @Override
    public List<HotSearch> findAll() {
        return hotSearchMapper.selectAll();
    }

    @Override
    public HotSearch findById(Integer id) {
        return hotSearchMapper.selectById(id);
    }

    @Override
    public void add(HotSearch hotSearch) {
        if (hotSearch.getStatus() == null) {
            hotSearch.setStatus(1);
        }
        hotSearchMapper.insert(hotSearch);
    }

    @Override
    public void update(HotSearch hotSearch) {
        hotSearchMapper.updateById(hotSearch);
    }

    @Override
    public void delete(Integer id) {
        hotSearchMapper.deleteById(id);
    }
}
