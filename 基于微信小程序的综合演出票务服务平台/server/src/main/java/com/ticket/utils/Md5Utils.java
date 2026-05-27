package com.ticket.utils;

import cn.hutool.crypto.digest.DigestUtil;

/**
 * MD5 加密工具类
 * 用于用户密码加密
 */
public class Md5Utils {

    /** 加密盐值 */
    private static final String SALT = "ticket_platform";

    /**
     * MD5加密（带盐值）
     *
     * @param password 明文密码
     * @return 加密后的密码
     */
    public static String encrypt(String password) {
        return DigestUtil.md5Hex(password + SALT);
    }

    /**
     * 验证密码是否正确
     *
     * @param inputPassword 用户输入的明文密码
     * @param dbPassword    数据库中存储的加密密码
     * @return true-密码正确，false-密码错误
     */
    public static boolean verify(String inputPassword, String dbPassword) {
        return encrypt(inputPassword).equals(dbPassword);
    }
}
