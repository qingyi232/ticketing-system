package com.ticket.controller;

import com.ticket.entity.Venue;
import com.ticket.service.VenueService;
import com.ticket.utils.PageResult;
import com.ticket.utils.Result;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;

import java.util.List;

/**
 * 演出场馆 控制器
 * 提供场馆的增删改查接口
 */
@RestController
@RequestMapping("/venue")
public class VenueController {

    @Autowired
    private VenueService venueService;

    /**
     * 分页查询场馆列表
     *
     * @param name     场馆名称（模糊查询）
     * @param pageNum  页码
     * @param pageSize 每页大小
     */
    @GetMapping("/page")
    public Result<PageResult<Venue>> page(
            @RequestParam(required = false) String name,
            @RequestParam(defaultValue = "1") Integer pageNum,
            @RequestParam(defaultValue = "10") Integer pageSize) {
        return Result.success(venueService.findPage(name, pageNum, pageSize));
    }

    /**
     * 查询所有启用的场馆列表
     */
    @GetMapping("/list")
    public Result<List<Venue>> list() {
        return Result.success(venueService.findAll());
    }

    /**
     * 根据ID查询场馆详情
     *
     * @param id 场馆ID
     */
    @GetMapping("/detail/{id}")
    public Result<Venue> detail(@PathVariable Integer id) {
        return Result.success(venueService.findById(id));
    }

    /**
     * 新增场馆
     *
     * @param venue 场馆信息
     */
    @PostMapping("/add")
    public Result<?> add(@RequestBody Venue venue) {
        venueService.add(venue);
        return Result.success();
    }

    /**
     * 更新场馆
     *
     * @param venue 场馆信息
     */
    @PutMapping("/update")
    public Result<?> update(@RequestBody Venue venue) {
        venueService.update(venue);
        return Result.success();
    }

    /**
     * 删除场馆
     *
     * @param id 场馆ID
     */
    @DeleteMapping("/delete/{id}")
    public Result<?> delete(@PathVariable Integer id) {
        venueService.delete(id);
        return Result.success();
    }
}
