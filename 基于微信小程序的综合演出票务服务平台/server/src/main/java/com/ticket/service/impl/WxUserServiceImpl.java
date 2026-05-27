package com.ticket.service.impl;

import cn.hutool.http.HttpUtil;
import cn.hutool.json.JSONObject;
import cn.hutool.json.JSONUtil;
import com.github.pagehelper.PageHelper;
import com.github.pagehelper.PageInfo;
import com.ticket.config.WechatMiniProgramConfig;
import com.ticket.entity.WxUser;
import com.ticket.mapper.WxUserMapper;
import com.ticket.service.WxUserService;
import com.ticket.utils.JwtUtils;
import com.ticket.utils.Md5Utils;
import com.ticket.utils.PageResult;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.util.List;
import java.util.Map;

/**
 * 微信用户 服务实现类
 */
@Service
public class WxUserServiceImpl implements WxUserService {

    private static final String DEFAULT_WX_NICKNAME = "微信用户";

    @Autowired
    private WxUserMapper wxUserMapper;

    @Autowired
    private JwtUtils jwtUtils;

    @Autowired
    private WechatMiniProgramConfig wechatMiniProgramConfig;

    @Override
    public PageResult<WxUser> findPage(String nickname, String phone, Integer pageNum, Integer pageSize) {
        PageHelper.startPage(pageNum, pageSize);
        List<WxUser> list = wxUserMapper.selectPage(nickname, phone);
        PageInfo<WxUser> pageInfo = new PageInfo<>(list);
        return PageResult.of(list, pageInfo.getTotal(), pageNum, pageSize);
    }

    @Override
    public WxUser findById(Integer id) {
        return wxUserMapper.selectById(id);
    }

    @Override
    public String getOpenidByCode(String code) {
        if (code == null || code.trim().isEmpty()) {
            throw new RuntimeException("微信登录凭证不能为空");
        }
        if (!wechatMiniProgramConfig.isConfigured()) {
            throw new RuntimeException("微信小程序登录未配置，请先完善服务端微信参数");
        }

        String url = "https://api.weixin.qq.com/sns/jscode2session"
                + "?appid=" + wechatMiniProgramConfig.getAppid()
                + "&secret=" + wechatMiniProgramConfig.getSecret()
                + "&js_code=" + code
                + "&grant_type=authorization_code";

        String responseBody;
        try {
            responseBody = HttpUtil.get(url, 5000);
        } catch (Exception e) {
            throw new RuntimeException("调用微信登录服务失败");
        }

        JSONObject result = JSONUtil.parseObj(responseBody);
        Integer errorCode = result.getInt("errcode");
        if (errorCode != null && errorCode != 0) {
            throw new RuntimeException(result.getStr("errmsg", "微信登录失败"));
        }

        String openid = result.getStr("openid");
        if (openid == null || openid.trim().isEmpty()) {
            throw new RuntimeException("未获取到微信用户标识");
        }
        return openid;
    }

    @Override
    public WxUser wxLogin(String phone, String openid, String nickname, String avatar) {
        WxUser user = null;
        String resolvedNickname = (nickname == null || nickname.trim().isEmpty()) ? DEFAULT_WX_NICKNAME : nickname.trim();
        String resolvedAvatar = avatar == null ? "" : avatar;

        if (phone != null && !phone.isEmpty()) {
            user = wxUserMapper.selectByPhone(phone);
        }
        if (user == null && openid != null && !openid.isEmpty()) {
            user = wxUserMapper.selectByOpenid(openid);
        }
        if (user == null) {
            user = new WxUser();
            user.setPhone(phone);
            user.setOpenid(openid);
            user.setNickname(resolvedNickname);
            user.setAvatar(resolvedAvatar);
            user.setStatus(1);
            wxUserMapper.insert(user);
        } else {
            if (user.getStatus() != null && user.getStatus() == 0) {
                throw new RuntimeException("账号已被禁用");
            }
            if (nickname != null && !nickname.trim().isEmpty()) {
                user.setNickname(resolvedNickname);
            } else if (user.getNickname() == null || user.getNickname().trim().isEmpty()) {
                user.setNickname(DEFAULT_WX_NICKNAME);
            }
            if (avatar != null) {
                user.setAvatar(resolvedAvatar);
            }
            if (openid != null && !openid.isEmpty()) {
                user.setOpenid(openid);
            }
            if (phone != null && !phone.isEmpty()) {
                user.setPhone(phone);
            }
            wxUserMapper.updateById(user);
        }
        String token = jwtUtils.generateToken(user.getId(), user.getOpenid(), "wx");
        user.setToken(token);
        return user;
    }

    @Override
    public WxUser loginByUsername(String username, String password) {
        WxUser user = wxUserMapper.selectByUsername(username);
        if (user == null) {
            throw new RuntimeException("用户名不存在");
        }
        if (user.getStatus() != null && user.getStatus() == 0) {
            throw new RuntimeException("账号已被禁用");
        }
        if (!Md5Utils.verify(password, user.getPassword())) {
            throw new RuntimeException("密码错误");
        }
        String token = jwtUtils.generateToken(user.getId(), user.getUsername(), "wx");
        user.setToken(token);
        user.setPassword(null);
        return user;
    }

    @Override
    public WxUser register(String username, String password, String nickname, String phone) {
        WxUser existing = wxUserMapper.selectByUsername(username);
        if (existing != null) {
            throw new RuntimeException("用户名已存在");
        }
        if (phone != null && !phone.isEmpty()) {
            WxUser phoneUser = wxUserMapper.selectByPhone(phone);
            if (phoneUser != null) {
                throw new RuntimeException("手机号已被注册");
            }
        }
        WxUser user = new WxUser();
        user.setUsername(username);
        user.setPassword(Md5Utils.encrypt(password));
        user.setNickname(nickname != null ? nickname : username);
        user.setPhone(phone);
        user.setStatus(1);
        wxUserMapper.insert(user);

        String token = jwtUtils.generateToken(user.getId(), user.getUsername(), "wx");
        user.setToken(token);
        user.setPassword(null);
        return user;
    }

    @Override
    public void update(WxUser wxUser) {
        wxUserMapper.updateById(wxUser);
    }

    @Override
    public void toggleStatus(Integer id) {
        WxUser user = wxUserMapper.selectById(id);
        if (user == null) {
            throw new RuntimeException("用户不存在");
        }
        WxUser updateUser = new WxUser();
        updateUser.setId(id);
        updateUser.setStatus(user.getStatus() == 1 ? 0 : 1);
        wxUserMapper.updateById(updateUser);
    }

    @Override
    public int getCount() {
        return wxUserMapper.selectCount();
    }

    @Override
    public List<Map<String, Object>> getUserGrowth() {
        return wxUserMapper.selectUserGrowth();
    }
}
