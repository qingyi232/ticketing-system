package com.ticket.service.impl;

import com.github.pagehelper.PageHelper;
import com.github.pagehelper.PageInfo;
import com.ticket.entity.SysRole;
import com.ticket.mapper.SysRoleMapper;
import com.ticket.service.SysRoleService;
import com.ticket.utils.PageResult;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.List;

/**
 * 系统角色 服务实现类
 */
@Service
public class SysRoleServiceImpl implements SysRoleService {

    @Autowired
    private SysRoleMapper sysRoleMapper;

    @Override
    public PageResult<SysRole> findPage(String name, Integer pageNum, Integer pageSize) {
        PageHelper.startPage(pageNum, pageSize);
        List<SysRole> list = sysRoleMapper.selectPage(name);
        PageInfo<SysRole> pageInfo = new PageInfo<>(list);
        return PageResult.of(list, pageInfo.getTotal(), pageNum, pageSize);
    }

    @Override
    public List<SysRole> findAll() {
        return sysRoleMapper.selectAll();
    }

    @Override
    public SysRole findById(Integer id) {
        return sysRoleMapper.selectById(id);
    }

    @Override
    public void add(SysRole sysRole) {
        sysRoleMapper.insert(sysRole);
    }

    @Override
    public void update(SysRole sysRole) {
        sysRoleMapper.updateById(sysRole);
    }

    @Override
    @Transactional
    public void delete(Integer id) {
        sysRoleMapper.deleteRoleMenus(id);
        sysRoleMapper.deleteById(id);
    }

    @Override
    @Transactional
    public void assignMenus(Integer roleId, List<Integer> menuIds) {
        sysRoleMapper.deleteRoleMenus(roleId);
        if (menuIds != null && !menuIds.isEmpty()) {
            sysRoleMapper.insertRoleMenus(roleId, menuIds);
        }
    }

    @Override
    public List<Integer> findMenuIds(Integer roleId) {
        return sysRoleMapper.selectMenuIdsByRoleId(roleId);
    }
}
