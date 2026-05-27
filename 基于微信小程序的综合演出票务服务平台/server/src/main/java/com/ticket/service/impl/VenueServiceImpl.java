package com.ticket.service.impl;

import com.github.pagehelper.PageHelper;
import com.github.pagehelper.PageInfo;
import com.ticket.entity.Venue;
import com.ticket.mapper.VenueMapper;
import com.ticket.service.VenueService;
import com.ticket.utils.PageResult;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.util.List;

/**
 * 演出场馆 服务实现类
 */
@Service
public class VenueServiceImpl implements VenueService {

    @Autowired
    private VenueMapper venueMapper;

    @Override
    public PageResult<Venue> findPage(String name, Integer pageNum, Integer pageSize) {
        PageHelper.startPage(pageNum, pageSize);
        List<Venue> list = venueMapper.selectPage(name);
        PageInfo<Venue> pageInfo = new PageInfo<>(list);
        return PageResult.of(list, pageInfo.getTotal(), pageNum, pageSize);
    }

    @Override
    public List<Venue> findAll() {
        return venueMapper.selectAll();
    }

    @Override
    public Venue findById(Integer id) {
        return venueMapper.selectById(id);
    }

    @Override
    public void add(Venue venue) {
        venueMapper.insert(venue);
    }

    @Override
    public void update(Venue venue) {
        venueMapper.updateById(venue);
    }

    @Override
    public void delete(Integer id) {
        venueMapper.deleteById(id);
    }
}
