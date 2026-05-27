package com.ticket.controller;

import com.ticket.entity.ActivityCategory;
import com.ticket.service.ActivityCategoryService;
import com.ticket.utils.PageResult;
import com.ticket.utils.Result;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;

import java.util.List;

/**
 * 活动分类 控制器
 * 提供活动分类的增删改查接口
 */
@RestController
@RequestMapping("/activityCategory")
public class ActivityCategoryController {

    @Autowired
    private ActivityCategoryService activityCategoryService;

    /**
     * 分页查询分类列表
     *
     * @param name     分类名称（模糊查询）
     * @param pageNum  页码
     * @param pageSize 每页大小
     */
    @GetMapping("/page")
    public Result<PageResult<ActivityCategory>> page(
            @RequestParam(required = false) String name,
            @RequestParam(defaultValue = "1") Integer pageNum,
            @RequestParam(defaultValue = "10") Integer pageSize) {
        return Result.success(activityCategoryService.findPage(name, pageNum, pageSize));
    }

    /**
     * 查询所有启用的分类列表
     */
    @GetMapping("/list")
    public Result<List<ActivityCategory>> list() {
        return Result.success(activityCategoryService.findAll());
    }

    /**
     * 根据ID查询分类详情
     *
     * @param id 分类ID
     */
    @GetMapping("/detail/{id}")
    public Result<ActivityCategory> detail(@PathVariable Integer id) {
        return Result.success(activityCategoryService.findById(id));
    }

    /**
     * 新增分类
     *
     * @param category 分类信息
     */
    @PostMapping("/add")
    public Result<?> add(@RequestBody ActivityCategory category) {
        activityCategoryService.add(category);
        return Result.success();
    }

    /**
     * 更新分类
     *
     * @param category 分类信息
     */
    @PutMapping("/update")
    public Result<?> update(@RequestBody ActivityCategory category) {
        activityCategoryService.update(category);
        return Result.success();
    }

    /**
     * 删除分类
     *
     * @param id 分类ID
     */
    @DeleteMapping("/delete/{id}")
    public Result<?> delete(@PathVariable Integer id) {
        activityCategoryService.delete(id);
        return Result.success();
    }
}
