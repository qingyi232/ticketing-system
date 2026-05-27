package com.ticket.controller;

import com.ticket.entity.WxUser;
import com.ticket.service.WxUserService;
import com.ticket.utils.PageResult;
import com.ticket.utils.Result;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;

import java.util.Map;

/**
 * 微信用户 控制器
 * 提供微信用户的列表查询、详情、状态切换、微信登录等接口
 */
@RestController
@RequestMapping("/wxUser")
public class WxUserController {

    @Autowired
    private WxUserService wxUserService;

    /**
     * 分页查询微信用户列表
     *
     * @param nickname 昵称（模糊查询）
     * @param phone    手机号（模糊查询）
     * @param pageNum  页码
     * @param pageSize 每页大小
     */
    @GetMapping("/page")
    public Result<PageResult<WxUser>> page(
            @RequestParam(required = false) String nickname,
            @RequestParam(required = false) String phone,
            @RequestParam(defaultValue = "1") Integer pageNum,
            @RequestParam(defaultValue = "10") Integer pageSize) {
        return Result.success(wxUserService.findPage(nickname, phone, pageNum, pageSize));
    }

    /**
     * 根据ID查询用户详情
     *
     * @param id 用户ID
     */
    @GetMapping("/detail/{id}")
    public Result<WxUser> detail(@PathVariable Integer id) {
        return Result.success(wxUserService.findById(id));
    }

    /**
     * 切换用户状态（启用/禁用）
     *
     * @param id 用户ID
     */
    @PutMapping("/toggleStatus/{id}")
    public Result<?> toggleStatus(@PathVariable Integer id) {
        wxUserService.toggleStatus(id);
        return Result.success();
    }

    /**
     * 更新用户信息
     *
     * @param wxUser 用户信息
     */
    @PutMapping("/update")
    public Result<?> update(@RequestBody WxUser wxUser) {
        wxUserService.update(wxUser);
        return Result.success();
    }

    /**
     * 账号密码登录
     *
     * @param params 包含username、password
     */
    @PostMapping("/login")
    public Result<WxUser> login(@RequestBody Map<String, String> params) {
        String username = params.get("username");
        String password = params.get("password");
        if (username == null || username.isEmpty() || password == null || password.isEmpty()) {
            return Result.error("用户名和密码不能为空");
        }
        try {
            WxUser user = wxUserService.loginByUsername(username, password);
            return Result.success("登录成功", user);
        } catch (RuntimeException e) {
            return Result.error(e.getMessage());
        }
    }

    /**
     * 账号密码注册
     *
     * @param params 包含username、password、nickname、phone
     */
    @PostMapping("/register")
    public Result<WxUser> register(@RequestBody Map<String, String> params) {
        String username = params.get("username");
        String password = params.get("password");
        String nickname = params.get("nickname");
        String phone = params.get("phone");
        if (username == null || username.isEmpty() || password == null || password.isEmpty()) {
            return Result.error("用户名和密码不能为空");
        }
        if (username.length() < 3 || username.length() > 20) {
            return Result.error("用户名长度需在3-20个字符之间");
        }
        if (password.length() < 3) {
            return Result.error("密码长度不能少于3位");
        }
        try {
            WxUser user = wxUserService.register(username, password, nickname, phone);
            return Result.success("注册成功", user);
        } catch (RuntimeException e) {
            return Result.error(e.getMessage());
        }
    }

    /**
     * 微信登录（自动注册新用户）
     *
     * @param params 包含phone、openid、nickname、avatar
     */
    @PostMapping("/wxLogin")
    public Result<WxUser> wxLogin(@RequestBody Map<String, String> params) {
        String phone = params.get("phone");
        String openid = params.get("openid");
        String nickname = params.get("nickname");
        String avatar = params.get("avatar");
        try {
            WxUser user = wxUserService.wxLogin(phone, openid, nickname, avatar);
            return Result.success("登录成功", user);
        } catch (RuntimeException e) {
            return Result.error(e.getMessage());
        }
    }

    /**
     * 小程序一键登录
     *
     * @param params 包含code、nickname、avatar
     */
    @PostMapping("/miniLogin")
    public Result<WxUser> miniLogin(@RequestBody Map<String, String> params) {
        String code = params.get("code");
        String nickname = params.get("nickname");
        String avatar = params.get("avatar");
        if (code == null || code.isEmpty()) {
            return Result.error("微信登录凭证不能为空");
        }
        try {
            String openid = wxUserService.getOpenidByCode(code);
            WxUser user = wxUserService.wxLogin(null, openid, nickname, avatar);
            return Result.success("登录成功", user);
        } catch (RuntimeException e) {
            return Result.error(e.getMessage());
        }
    }
}
