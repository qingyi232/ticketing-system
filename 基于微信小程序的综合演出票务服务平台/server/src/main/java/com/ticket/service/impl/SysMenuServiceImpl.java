package com.ticket.service.impl;

import com.ticket.entity.SysMenu;
import com.ticket.mapper.SysMenuMapper;
import com.ticket.service.SysMenuService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.util.ArrayList;
import java.util.List;
import java.util.stream.Collectors;

/**
 * 系统菜单 服务实现类
 */
@Service
public class SysMenuServiceImpl implements SysMenuService {

    @Autowired
    private SysMenuMapper sysMenuMapper;

    @Override
    public List<SysMenu> findAll() {
        return sysMenuMapper.selectAll();
    }

    @Override
    public List<SysMenu> findTree() {
        List<SysMenu> allMenus = sysMenuMapper.selectAll();
        return buildTree(allMenus, 0);
    }

    @Override
    public List<SysMenu> findTreeByRoleId(Integer roleId) {
        List<SysMenu> roleMenus = sysMenuMapper.selectByRoleId(roleId);
        return buildTree(roleMenus, 0);
    }

    @Override
    public SysMenu findById(Integer id) {
        return sysMenuMapper.selectById(id);
    }

    @Override
    public void add(SysMenu sysMenu) {
        sysMenuMapper.insert(sysMenu);
    }

    @Override
    public void update(SysMenu sysMenu) {
        sysMenuMapper.updateById(sysMenu);
    }

    @Override
    public void delete(Integer id) {
        sysMenuMapper.deleteByParentId(id);
        sysMenuMapper.deleteById(id);
    }

    /**
     * 递归构建菜单树
     *
     * @param allMenus 所有菜单列表
     * @param parentId 父菜单ID
     * @return 树形菜单列表
     */
    private List<SysMenu> buildTree(List<SysMenu> allMenus, Integer parentId) {
        return allMenus.stream()
                .filter(menu -> parentId.equals(menu.getParentId()))
                .peek(menu -> {
                    List<SysMenu> children = buildTree(allMenus, menu.getId());
                    menu.setChildren(children.isEmpty() ? null : children);
                })
                .collect(Collectors.toList());
    }
}
