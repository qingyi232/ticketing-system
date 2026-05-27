package com.ticket.interceptor;

import cn.hutool.core.util.StrUtil;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.ticket.utils.JwtUtils;
import com.ticket.utils.Result;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Component;
import org.springframework.web.servlet.HandlerInterceptor;

import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;
import java.util.Arrays;
import java.util.List;

/**
 * JWT令牌验证拦截器
 * 对需要认证的接口进行令牌校验
 */
@Component
public class JwtInterceptor implements HandlerInterceptor {

    @Autowired
    private JwtUtils jwtUtils;

    private static final ObjectMapper objectMapper = new ObjectMapper();

    /** 无需token验证的白名单路径 */
    private static final List<String> WHITE_LIST = Arrays.asList(
            "/sysUser/login", "/sysUser/register",
            "/wxUser/login", "/wxUser/register", "/wxUser/wxLogin", "/wxUser/miniLogin",
            "/file/upload",
            "/banner/list", "/hotSearch/list",
            "/activity/list",
            "/activityCategory/list", "/venue/list"
    );

    /** 白名单路径前缀 */
    private static final List<String> WHITE_PREFIX = Arrays.asList(
            "/files/", "/activity/detail/",
            "/activitySession/list/", "/ticketType/list/", "/review/list/",
            "/seat/list/"
    );

    /**
     * 请求预处理 - 验证JWT令牌
     * 从请求头中获取token并验证其有效性
     */
    @Override
    public boolean preHandle(HttpServletRequest request, HttpServletResponse response, Object handler) throws Exception {
        // OPTIONS预检请求直接放行
        if ("OPTIONS".equalsIgnoreCase(request.getMethod())) {
            return true;
        }

        // 白名单路径直接放行
        String uri = request.getRequestURI();
        if (WHITE_LIST.contains(uri)) {
            return true;
        }
        for (String prefix : WHITE_PREFIX) {
            if (uri.startsWith(prefix)) {
                return true;
            }
        }

        // 从请求头中获取token
        String token = request.getHeader("token");

        // token为空，尝试从Authorization头获取
        if (StrUtil.isBlank(token)) {
            token = request.getHeader("Authorization");
            if (StrUtil.isNotBlank(token) && token.startsWith("Bearer ")) {
                token = token.substring(7);
            }
        }

        // token仍为空，返回未授权
        if (StrUtil.isBlank(token)) {
            response.setContentType("application/json;charset=UTF-8");
            response.getWriter().write(objectMapper.writeValueAsString(Result.unauthorized("请先登录")));
            return false;
        }

        // 验证token有效性
        if (!jwtUtils.validateToken(token)) {
            response.setContentType("application/json;charset=UTF-8");
            response.getWriter().write(objectMapper.writeValueAsString(Result.unauthorized("登录已过期，请重新登录")));
            return false;
        }

        // 将用户信息存入request属性中，供后续使用
        request.setAttribute("userId", jwtUtils.getUserId(token));
        request.setAttribute("username", jwtUtils.getUsername(token));
        request.setAttribute("role", jwtUtils.getRole(token));

        return true;
    }
}
