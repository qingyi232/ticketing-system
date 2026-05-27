package com.ticket.config;

import lombok.Data;
import org.springframework.boot.context.properties.ConfigurationProperties;
import org.springframework.stereotype.Component;

/**
 * JWT 配置属性类
 * 从application.yml中读取jwt相关配置
 */
@Data
@Component
@ConfigurationProperties(prefix = "jwt")
public class JwtConfig {

    /** JWT密钥 */
    private String secret;

    /** JWT过期时间（毫秒） */
    private Long expiration;
}
