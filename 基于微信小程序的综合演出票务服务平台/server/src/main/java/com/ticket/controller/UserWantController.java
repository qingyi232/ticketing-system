package com.ticket.controller;

import com.ticket.entity.UserWant;
import com.ticket.service.UserWantService;
import com.ticket.utils.PageResult;
import com.ticket.utils.Result;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;

import java.util.HashMap;
import java.util.List;
import java.util.Map;

/**
 * 用户想看 控制器
 * 提供添加/取消想看、想看列表查询等接口
 */
@RestController
@RequestMapping("/userWant")
public class UserWantController {

    @Autowired
    private UserWantService userWantService;

    /**
     * 分页查询想看列表
     *
     * @param userId     用户ID
     * @param activityId 活动ID
     * @param pageNum    页码
     * @param pageSize   每页大小
     */
    @GetMapping("/page")
    public Result<PageResult<UserWant>> page(
            @RequestParam(required = false) Integer userId,
            @RequestParam(required = false) Integer activityId,
            @RequestParam(defaultValue = "1") Integer pageNum,
            @RequestParam(defaultValue = "10") Integer pageSize) {
        return Result.success(userWantService.findPage(userId, activityId, pageNum, pageSize));
    }

    /**
     * 查询用户的想看列表
     *
     * @param userId 用户ID
     */
    @GetMapping("/list/{userId}")
    public Result<List<UserWant>> list(@PathVariable Integer userId) {
        return Result.success(userWantService.findByUserId(userId));
    }

    /**
     * 添加想看
     *
     * @param params 包含userId和activityId
     */
    @PostMapping("/add")
    public Result<?> add(@RequestBody Map<String, Integer> params) {
        Integer userId = params.get("userId");
        Integer activityId = params.get("activityId");
        try {
            userWantService.addWant(userId, activityId);
            return Result.success();
        } catch (RuntimeException e) {
            return Result.error(e.getMessage());
        }
    }

    /**
     * 取消想看
     *
     * @param params 包含userId和activityId
     */
    @PostMapping("/remove")
    public Result<?> remove(@RequestBody Map<String, Integer> params) {
        Integer userId = params.get("userId");
        Integer activityId = params.get("activityId");
        userWantService.removeWant(userId, activityId);
        return Result.success();
    }

    /**
     * 查询用户是否已想看某活动
     *
     * @param userId     用户ID
     * @param activityId 活动ID
     */
    @GetMapping("/isWanted")
    public Result<Map<String, Boolean>> isWanted(
            @RequestParam Integer userId,
            @RequestParam Integer activityId) {
        boolean wanted = userWantService.isWanted(userId, activityId);
        Map<String, Boolean> result = new HashMap<>();
        result.put("wanted", wanted);
        return Result.success(result);
    }
}
