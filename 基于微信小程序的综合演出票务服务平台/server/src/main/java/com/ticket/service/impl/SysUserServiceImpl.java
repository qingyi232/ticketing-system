package com.ticket.service.impl;

import com.github.pagehelper.PageHelper;
import com.github.pagehelper.PageInfo;
import com.ticket.entity.SysUser;
import com.ticket.mapper.SysUserMapper;
import com.ticket.service.SysUserService;
import com.ticket.utils.JwtUtils;
import com.ticket.utils.Md5Utils;
import com.ticket.utils.PageResult;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.util.List;

/**
 * 系统用户 服务实现类
 */
@Service
public class SysUserServiceImpl implements SysUserService {

    @Autowired
    private SysUserMapper sysUserMapper;

    @Autowired
    private JwtUtils jwtUtils;

    @Override
    public PageResult<SysUser> findPage(String username, String realName, Integer pageNum, Integer pageSize) {
        PageHelper.startPage(pageNum, pageSize);
        List<SysUser> list = sysUserMapper.selectPage(username, realName);
        PageInfo<SysUser> pageInfo = new PageInfo<>(list);
        return PageResult.of(list, pageInfo.getTotal(), pageNum, pageSize);
    }

    @Override
    public SysUser findById(Integer id) {
        return sysUserMapper.selectById(id);
    }

    @Override
    public SysUser login(String username, String password) {
        SysUser user = sysUserMapper.selectByUsername(username);
        if (user == null) {
            throw new RuntimeException("用户名不存在");
        }
        if (!Md5Utils.verify(password, user.getPassword())) {
            throw new RuntimeException("密码错误");
        }
        if (user.getStatus() != null && user.getStatus() == 0) {
            throw new RuntimeException("账号已被禁用");
        }
        String token = jwtUtils.generateToken(user.getId(), user.getUsername(), "admin");
        user.setToken(token);
        user.setPassword(null);
        return user;
    }

    @Override
    public void register(SysUser sysUser) {
        SysUser existUser = sysUserMapper.selectByUsername(sysUser.getUsername());
        if (existUser != null) {
            throw new RuntimeException("用户名已存在");
        }
        sysUser.setPassword(Md5Utils.encrypt(sysUser.getPassword()));
        if (sysUser.getStatus() == null) {
            sysUser.setStatus(1);
        }
        sysUserMapper.insert(sysUser);
    }

    @Override
    public void add(SysUser sysUser) {
        SysUser existUser = sysUserMapper.selectByUsername(sysUser.getUsername());
        if (existUser != null) {
            throw new RuntimeException("用户名已存在");
        }
        sysUser.setPassword(Md5Utils.encrypt(sysUser.getPassword()));
        if (sysUser.getStatus() == null) {
            sysUser.setStatus(1);
        }
        sysUserMapper.insert(sysUser);
    }

    @Override
    public void update(SysUser sysUser) {
        sysUser.setPassword(null);
        sysUserMapper.updateById(sysUser);
    }

    @Override
    public void delete(Integer id) {
        sysUserMapper.deleteById(id);
    }

    @Override
    public void changePassword(Integer id, String oldPassword, String newPassword) {
        SysUser user = sysUserMapper.selectById(id);
        if (user == null) {
            throw new RuntimeException("用户不存在");
        }
        if (!Md5Utils.verify(oldPassword, user.getPassword())) {
            throw new RuntimeException("原密码错误");
        }
        sysUserMapper.updatePassword(id, Md5Utils.encrypt(newPassword));
    }

    @Override
    public void updateAvatar(Integer id, String avatar) {
        sysUserMapper.updateAvatar(id, avatar);
    }
}
