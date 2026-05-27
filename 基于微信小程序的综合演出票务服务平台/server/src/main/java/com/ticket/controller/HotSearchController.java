package com.ticket.controller;

import com.ticket.entity.HotSearch;
import com.ticket.service.HotSearchService;
import com.ticket.utils.PageResult;
import com.ticket.utils.Result;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;

import java.util.List;

/**
 * 热门搜索 控制器
 * 提供热门搜索的增删改查接口
 */
@RestController
@RequestMapping("/hotSearch")
public class HotSearchController {

    @Autowired
    private HotSearchService hotSearchService;

    /**
     * 分页查询热搜列表
     *
     * @param pageNum  页码
     * @param pageSize 每页大小
     */
    @GetMapping("/page")
    public Result<PageResult<HotSearch>> page(
            @RequestParam(defaultValue = "1") Integer pageNum,
            @RequestParam(defaultValue = "10") Integer pageSize) {
        return Result.success(hotSearchService.findPage(pageNum, pageSize));
    }

    /**
     * 查询所有启用的热搜列表（小程序端搜索页展示）
     */
    @GetMapping("/list")
    public Result<List<HotSearch>> list() {
        return Result.success(hotSearchService.findAll());
    }

    /**
     * 根据ID查询热搜详情
     *
     * @param id 热搜ID
     */
    @GetMapping("/detail/{id}")
    public Result<HotSearch> detail(@PathVariable Integer id) {
        return Result.success(hotSearchService.findById(id));
    }

    /**
     * 新增热搜
     *
     * @param hotSearch 热搜信息
     */
    @PostMapping("/add")
    public Result<?> add(@RequestBody HotSearch hotSearch) {
        hotSearchService.add(hotSearch);
        return Result.success();
    }

    /**
     * 更新热搜
     *
     * @param hotSearch 热搜信息
     */
    @PutMapping("/update")
    public Result<?> update(@RequestBody HotSearch hotSearch) {
        hotSearchService.update(hotSearch);
        return Result.success();
    }

    /**
     * 删除热搜
     *
     * @param id 热搜ID
     */
    @DeleteMapping("/delete/{id}")
    public Result<?> delete(@PathVariable Integer id) {
        hotSearchService.delete(id);
        return Result.success();
    }
}
