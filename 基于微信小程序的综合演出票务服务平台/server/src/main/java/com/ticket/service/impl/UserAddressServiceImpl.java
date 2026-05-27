package com.ticket.service.impl;

import com.ticket.entity.UserAddress;
import com.ticket.mapper.UserAddressMapper;
import com.ticket.service.UserAddressService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.List;

/**
 * 用户收货地址 服务实现类
 */
@Service
public class UserAddressServiceImpl implements UserAddressService {

    @Autowired
    private UserAddressMapper userAddressMapper;

    @Override
    public List<UserAddress> findByUserId(Integer userId) {
        return userAddressMapper.selectByUserId(userId);
    }

    @Override
    public UserAddress findById(Integer id) {
        return userAddressMapper.selectById(id);
    }

    @Override
    @Transactional
    public void add(UserAddress address) {
        if (address.getIsDefault() != null && address.getIsDefault() == 1) {
            userAddressMapper.resetDefault(address.getUserId());
        }
        userAddressMapper.insert(address);
    }

    @Override
    @Transactional
    public void update(UserAddress address) {
        if (address.getIsDefault() != null && address.getIsDefault() == 1) {
            UserAddress existAddress = userAddressMapper.selectById(address.getId());
            if (existAddress != null) {
                userAddressMapper.resetDefault(existAddress.getUserId());
            }
        }
        userAddressMapper.updateById(address);
    }

    @Override
    public void delete(Integer id) {
        userAddressMapper.deleteById(id);
    }

    @Override
    @Transactional
    public void setDefault(Integer userId, Integer id) {
        userAddressMapper.resetDefault(userId);
        userAddressMapper.setDefault(id);
    }
}
