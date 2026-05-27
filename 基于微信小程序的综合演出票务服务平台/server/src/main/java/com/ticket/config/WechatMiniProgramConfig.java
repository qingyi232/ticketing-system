package com.ticket.config;

import lombok.Data;
import org.springframework.boot.context.properties.ConfigurationProperties;
import org.springframework.stereotype.Component;

/**
 * 微信小程序配置
 */
@Data
@Component
@ConfigurationProperties(prefix = "wechat.mini-program")
public class WechatMiniProgramConfig {

    /** 小程序AppID */
    private String appid;

    /** 小程序AppSecret */
    private String secret;

    public boolean isConfigured() {
        return appid != null && !appid.trim().isEmpty()
                && secret != null && !secret.trim().isEmpty()
                && !"please-set-your-wechat-mini-program-secret".equals(secret.trim());
    }
}