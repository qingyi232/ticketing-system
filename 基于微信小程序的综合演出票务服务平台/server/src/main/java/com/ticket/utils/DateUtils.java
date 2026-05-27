package com.ticket.utils;

import java.text.ParseException;
import java.text.SimpleDateFormat;
import java.util.Date;

/**
 * 日期时间工具类
 * 提供日期格式化和解析方法
 */
public class DateUtils {

    /** 日期时间格式 */
    private static final String DATE_TIME_FORMAT = "yyyy-MM-dd HH:mm:ss";

    /** 日期格式 */
    private static final String DATE_FORMAT = "yyyy-MM-dd";

    /** 时间格式 */
    private static final String TIME_FORMAT = "HH:mm:ss";

    /**
     * 格式化日期时间（yyyy-MM-dd HH:mm:ss）
     *
     * @param date 日期对象
     * @return 格式化后的日期时间字符串
     */
    public static String formatDateTime(Date date) {
        if (date == null) {
            return null;
        }
        return new SimpleDateFormat(DATE_TIME_FORMAT).format(date);
    }

    /**
     * 格式化日期（yyyy-MM-dd）
     *
     * @param date 日期对象
     * @return 格式化后的日期字符串
     */
    public static String formatDate(Date date) {
        if (date == null) {
            return null;
        }
        return new SimpleDateFormat(DATE_FORMAT).format(date);
    }

    /**
     * 格式化时间（HH:mm:ss）
     *
     * @param date 日期对象
     * @return 格式化后的时间字符串
     */
    public static String formatTime(Date date) {
        if (date == null) {
            return null;
        }
        return new SimpleDateFormat(TIME_FORMAT).format(date);
    }

    /**
     * 解析日期时间字符串为Date对象
     *
     * @param dateTimeStr 日期时间字符串（yyyy-MM-dd HH:mm:ss）
     * @return Date对象，解析失败返回null
     */
    public static Date parseDateTime(String dateTimeStr) {
        if (dateTimeStr == null || dateTimeStr.isEmpty()) {
            return null;
        }
        try {
            return new SimpleDateFormat(DATE_TIME_FORMAT).parse(dateTimeStr);
        } catch (ParseException e) {
            return null;
        }
    }

    /**
     * 解析日期字符串为Date对象
     *
     * @param dateStr 日期字符串（yyyy-MM-dd）
     * @return Date对象，解析失败返回null
     */
    public static Date parseDate(String dateStr) {
        if (dateStr == null || dateStr.isEmpty()) {
            return null;
        }
        try {
            return new SimpleDateFormat(DATE_FORMAT).parse(dateStr);
        } catch (ParseException e) {
            return null;
        }
    }
}
