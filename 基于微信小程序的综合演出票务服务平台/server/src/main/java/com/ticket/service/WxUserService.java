package com.ticket.service;

import com.ticket.entity.WxUser;
import com.ticket.utils.PageResult;

import java.util.List;
import java.util.Map;

/**
 * 微信用户 服务接口
 */
public interface WxUserService {

    /** 分页查询微信用户列表 */
    PageResult<WxUser> findPage(String nickname, String phone, Integer pageNum, Integer pageSize);

    /** 根据ID查询用户 */
    WxUser findById(Integer id);

    /** 微信登录（自动注册），支持phone+openid+nickname方式 */
    WxUser wxLogin(String phone, String openid, String nickname, String avatar);

    /** 通过小程序登录凭证换取openid */
    String getOpenidByCode(String code);

    /** 账号密码登录 */
    WxUser loginByUsername(String username, String password);

    /** 账号密码注册 */
    WxUser register(String username, String password, String nickname, String phone);

    /** 更新用户信息 */
    void update(WxUser wxUser);

    /** 切换用户状态 */
    void toggleStatus(Integer id);

    /** 查询用户总数 */
    int getCount();

    /** 查询最近30天用户增长趋势 */
    List<Map<String, Object>> getUserGrowth();
}
