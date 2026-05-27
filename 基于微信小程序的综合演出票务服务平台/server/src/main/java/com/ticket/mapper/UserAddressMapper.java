package com.ticket.mapper;

import com.ticket.entity.UserAddress;
import org.apache.ibatis.annotations.Mapper;
import org.apache.ibatis.annotations.Param;

import java.util.List;

/**
 * 用户收货地址 Mapper接口
 */
@Mapper
public interface UserAddressMapper {

    /** 根据用户ID查询地址列表 */
    List<UserAddress> selectByUserId(@Param("userId") Integer userId);

    /** 分页查询地址列表 */
    List<UserAddress> selectPage(@Param("userId") Integer userId);

    /** 根据ID查询地址 */
    UserAddress selectById(@Param("id") Integer id);

    /** 新增地址 */
    int insert(UserAddress address);

    /** 更新地址 */
    int updateById(UserAddress address);

    /** 删除地址 */
    int deleteById(@Param("id") Integer id);

    /** 将用户所有地址设为非默认 */
    int resetDefault(@Param("userId") Integer userId);

    /** 设置默认地址 */
    int setDefault(@Param("id") Integer id);
}
