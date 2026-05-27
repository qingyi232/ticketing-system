package com.ticket.service;

import com.ticket.entity.UserAddress;

import java.util.List;

/**
 * 用户收货地址 服务接口
 */
public interface UserAddressService {

    /** 根据用户ID查询地址列表 */
    List<UserAddress> findByUserId(Integer userId);

    /** 根据ID查询地址 */
    UserAddress findById(Integer id);

    /** 新增地址 */
    void add(UserAddress address);

    /** 更新地址 */
    void update(UserAddress address);

    /** 删除地址 */
    void delete(Integer id);

    /** 设置默认地址 */
    void setDefault(Integer userId, Integer id);
}
