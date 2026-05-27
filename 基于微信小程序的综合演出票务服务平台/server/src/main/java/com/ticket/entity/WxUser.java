package com.ticket.entity;

import com.fasterxml.jackson.annotation.JsonFormat;
import lombok.Data;

import java.util.Date;

/**
 * 微信用户实体类
 * 对应数据库表 wx_user
 */
@Data
public class WxUser {

    /** 用户ID */
    private Integer id;

    /** 用户名（账号密码登录） */
    private String username;

    /** 密码（MD5加密存储） */
    private String password;

    /** 微信openid */
    private String openid;

    /** 用户昵称 */
    private String nickname;

    /** 头像地址 */
    private String avatar;

    /** 手机号 */
    private String phone;

    /** 真实姓名 */
    private String realName;

    /** 身份证号 */
    private String idCard;

    /** 性别（0-未知，1-男，2-女） */
    private Integer gender;

    /** 状态（1-正常，0-禁用） */
    private Integer status;

    /** 创建时间 */
    @JsonFormat(pattern = "yyyy-MM-dd HH:mm:ss", timezone = "Asia/Shanghai")
    private Date createTime;

    /** 更新时间 */
    @JsonFormat(pattern = "yyyy-MM-dd HH:mm:ss", timezone = "Asia/Shanghai")
    private Date updateTime;

    /** JWT令牌（非数据库字段） */
    private String token;
}
