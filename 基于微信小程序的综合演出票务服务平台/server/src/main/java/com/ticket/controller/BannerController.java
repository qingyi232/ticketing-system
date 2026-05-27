package com.ticket.controller;

import com.ticket.entity.Banner;
import com.ticket.service.BannerService;
import com.ticket.utils.PageResult;
import com.ticket.utils.Result;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;

import java.util.List;

/**
 * 轮播图 控制器
 * 提供轮播图的增删改查接口
 */
@RestController
@RequestMapping("/banner")
public class BannerController {

    @Autowired
    private BannerService bannerService;

    /**
     * 分页查询轮播图列表
     *
     * @param pageNum  页码
     * @param pageSize 每页大小
     */
    @GetMapping("/page")
    public Result<PageResult<Banner>> page(
            @RequestParam(defaultValue = "1") Integer pageNum,
            @RequestParam(defaultValue = "10") Integer pageSize) {
        return Result.success(bannerService.findPage(pageNum, pageSize));
    }

    /**
     * 查询所有启用的轮播图列表（小程序端首页展示）
     */
    @GetMapping("/list")
    public Result<List<Banner>> list() {
        return Result.success(bannerService.findAll());
    }

    /**
     * 根据ID查询轮播图详情
     *
     * @param id 轮播图ID
     */
    @GetMapping("/detail/{id}")
    public Result<Banner> detail(@PathVariable Integer id) {
        return Result.success(bannerService.findById(id));
    }

    /**
     * 新增轮播图
     *
     * @param banner 轮播图信息
     */
    @PostMapping("/add")
    public Result<?> add(@RequestBody Banner banner) {
        bannerService.add(banner);
        return Result.success();
    }

    /**
     * 更新轮播图
     *
     * @param banner 轮播图信息
     */
    @PutMapping("/update")
    public Result<?> update(@RequestBody Banner banner) {
        bannerService.update(banner);
        return Result.success();
    }

    /**
     * 删除轮播图
     *
     * @param id 轮播图ID
     */
    @DeleteMapping("/delete/{id}")
    public Result<?> delete(@PathVariable Integer id) {
        bannerService.delete(id);
        return Result.success();
    }
}
