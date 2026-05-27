package com.ticket.controller;

import com.ticket.entity.Activity;
import com.ticket.service.ActivityService;
import com.ticket.utils.PageResult;
import com.ticket.utils.Result;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;

/**
 * 演出活动 控制器
 * 提供活动的增删改查、上架/下架等接口
 */
@RestController
@RequestMapping("/activity")
public class ActivityController {

    @Autowired
    private ActivityService activityService;

    /**
     * 分页查询活动列表
     *
     * @param name       活动名称（模糊查询）
     * @param categoryId 分类ID
     * @param status     状态
     * @param pageNum    页码
     * @param pageSize   每页大小
     */
    @GetMapping("/page")
    public Result<PageResult<Activity>> page(
            @RequestParam(required = false) String name,
            @RequestParam(required = false) Integer categoryId,
            @RequestParam(required = false) Integer status,
            @RequestParam(defaultValue = "1") Integer pageNum,
            @RequestParam(defaultValue = "10") Integer pageSize) {
        return Result.success(activityService.findPage(name, categoryId, status, pageNum, pageSize));
    }

    /**
     * 查询活动列表（小程序端使用，只查上架的）
     *
     * @param name       活动名称（模糊查询）
     * @param categoryId 分类ID
     * @param pageNum    页码
     * @param pageSize   每页大小
     */
    @GetMapping("/list")
    public Result<PageResult<Activity>> list(
            @RequestParam(required = false) String name,
            @RequestParam(required = false) Integer categoryId,
            @RequestParam(defaultValue = "1") Integer pageNum,
            @RequestParam(defaultValue = "10") Integer pageSize) {
        return Result.success(activityService.findPage(name, categoryId, 1, pageNum, pageSize));
    }

    /**
     * 根据ID查询活动详情
     *
     * @param id 活动ID
     */
    @GetMapping("/detail/{id}")
    public Result<Activity> detail(@PathVariable Integer id) {
        activityService.incrementViewCount(id);
        return Result.success(activityService.findById(id));
    }

    /**
     * 新增活动
     *
     * @param activity 活动信息
     */
    @PostMapping("/add")
    public Result<?> add(@RequestBody Activity activity) {
        activityService.add(activity);
        return Result.success();
    }

    /**
     * 更新活动
     *
     * @param activity 活动信息
     */
    @PutMapping("/update")
    public Result<?> update(@RequestBody Activity activity) {
        activityService.update(activity);
        return Result.success();
    }

    /**
     * 删除活动
     *
     * @param id 活动ID
     */
    @DeleteMapping("/delete/{id}")
    public Result<?> delete(@PathVariable Integer id) {
        activityService.delete(id);
        return Result.success();
    }

    /**
     * 更新活动状态（上架/下架）
     *
     * @param id     活动ID
     * @param status 状态值（0-下架，1-上架）
     */
    @PutMapping("/changeStatus/{id}/{status}")
    public Result<?> changeStatus(@PathVariable Integer id, @PathVariable Integer status) {
        activityService.changeStatus(id, status);
        return Result.success();
    }
}
