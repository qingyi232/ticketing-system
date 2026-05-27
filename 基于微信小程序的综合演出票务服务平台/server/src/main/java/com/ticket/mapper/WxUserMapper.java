package com.ticket.mapper;

import com.ticket.entity.WxUser;
import org.apache.ibatis.annotations.Mapper;
import org.apache.ibatis.annotations.Param;

import java.util.List;
import java.util.Map;

/**
 * 微信用户 Mapper接口
 */
@Mapper
public interface WxUserMapper {

    /** 分页查询微信用户列表 */
    List<WxUser> selectPage(@Param("nickname") String nickname, @Param("phone") String phone);

    /** 根据ID查询用户 */
    WxUser selectById(@Param("id") Integer id);

    /** 根据openid查询用户 */
    WxUser selectByOpenid(@Param("openid") String openid);

    /** 根据手机号查询用户 */
    WxUser selectByPhone(@Param("phone") String phone);

    /** 根据用户名查询用户 */
    WxUser selectByUsername(@Param("username") String username);

    /** 新增用户 */
    int insert(WxUser wxUser);

    /** 更新用户 */
    int updateById(WxUser wxUser);

    /** 删除用户 */
    int deleteById(@Param("id") Integer id);

    /** 查询用户总数 */
    int selectCount();

    /** 查询最近30天每日新增用户数 */
    List<Map<String, Object>> selectUserGrowth();
}
