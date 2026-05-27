package com.ticket.entity;

import com.fasterxml.jackson.annotation.JsonFormat;
import lombok.Data;

import java.util.Date;

/**
 * 用户反馈实体类
 * 对应数据库表 feedback
 */
@Data
public class Feedback {

    /** 反馈ID */
    private Integer id;

    /** 用户ID */
    private Integer userId;

    /** 反馈内容 */
    private String content;

    /** 反馈图片（多张用逗号分隔） */
    private String images;

    /** 联系方式 */
    private String contact;

    /** 回复内容 */
    private String reply;

    /** 状态（0-待处理，1-已回复） */
    private Integer status;

    /** 创建时间 */
    @JsonFormat(pattern = "yyyy-MM-dd HH:mm:ss", timezone = "Asia/Shanghai")
    private Date createTime;

    /** 用户昵称（非数据库字段） */
    private String userNickname;

    /** 用户头像（非数据库字段） */
    private String userAvatar;
}
