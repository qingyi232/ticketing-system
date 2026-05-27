package com.ticket.config;

import com.ticket.interceptor.JwtInterceptor;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.context.annotation.Configuration;
import org.springframework.web.servlet.config.annotation.*;

/**
 * Web MVC 配置类
 * 配置跨域、静态资源映射、拦截器等
 */
@Configuration
public class WebMvcConfig implements WebMvcConfigurer {

    @Autowired
    private JwtInterceptor jwtInterceptor;

    /** 文件上传保存路径 */
    @Value("${file.upload-path}")
    private String uploadPath;

    /**
     * 跨域配置 - 允许所有来源访问
     */
    @Override
    public void addCorsMappings(CorsRegistry registry) {
        registry.addMapping("/**")
                .allowedOriginPatterns("*")
                .allowedMethods("GET", "POST", "PUT", "DELETE", "OPTIONS")
                .allowedHeaders("*")
                .allowCredentials(true)
                .maxAge(3600);
    }

    /**
     * 静态资源映射 - 将上传文件目录映射为可访问路径
     */
    @Override
    public void addResourceHandlers(ResourceHandlerRegistry registry) {
        registry.addResourceHandler("/files/**")
                .addResourceLocations("file:" + uploadPath);
    }

    /**
     * 注册拦截器
     */
    @Override
    public void addInterceptors(InterceptorRegistry registry) {
        registry.addInterceptor(jwtInterceptor)
                .addPathPatterns("/**")
                .excludePathPatterns(
                        "/sysUser/login",
                        "/sysUser/register",
                        "/wxUser/login",
                        "/wxUser/register",
                        "/wxUser/wxLogin",
                    "/wxUser/miniLogin",
                        "/file/upload",
                        "/files/**",
                        "/banner/list",
                        "/hotSearch/list",
                        "/activity/list",
                        "/activity/detail/**",
                        "/activityCategory/list",
                        "/venue/list",
                        "/activitySession/list/**",
                        "/ticketType/list/**",
                        "/review/list/**",
                        "/userWant/isWanted"
                );
    }
}
