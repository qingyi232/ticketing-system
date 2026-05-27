package com.ticket.controller;

import com.ticket.entity.ActivitySession;
import com.ticket.service.ActivitySessionService;
import com.ticket.utils.PageResult;
import com.ticket.utils.Result;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;

import java.util.List;

/**
 * 演出场次 控制器
 * 提供场次的增删改查接口，按活动ID查询
 */
@RestController
@RequestMapping("/activitySession")
public class ActivitySessionController {

    @Autowired
    private ActivitySessionService activitySessionService;

    /**
     * 分页查询场次列表
     *
     * @param activityId 活动ID
     * @param pageNum    页码
     * @param pageSize   每页大小
     */
    @GetMapping("/page")
    public Result<PageResult<ActivitySession>> page(
            @RequestParam(required = false) Integer activityId,
            @RequestParam(defaultValue = "1") Integer pageNum,
            @RequestParam(defaultValue = "10") Integer pageSize) {
        return Result.success(activitySessionService.findPage(activityId, pageNum, pageSize));
    }

    /**
     * 根据活动ID查询场次列表
     *
     * @param activityId 活动ID
     */
    @GetMapping("/list/{activityId}")
    public Result<List<ActivitySession>> listByActivity(@PathVariable Integer activityId) {
        return Result.success(activitySessionService.findByActivityId(activityId));
    }

    /**
     * 根据ID查询场次详情
     *
     * @param id 场次ID
     */
    @GetMapping("/detail/{id}")
    public Result<ActivitySession> detail(@PathVariable Integer id) {
        return Result.success(activitySessionService.findById(id));
    }

    /**
     * 新增场次
     *
     * @param session 场次信息
     */
    @PostMapping("/add")
    public Result<?> add(@RequestBody ActivitySession session) {
        activitySessionService.add(session);
        return Result.success();
    }

    /**
     * 更新场次
     *
     * @param session 场次信息
     */
    @PutMapping("/update")
    public Result<?> update(@RequestBody ActivitySession session) {
        activitySessionService.update(session);
        return Result.success();
    }

    /**
     * 删除场次
     *
     * @param id 场次ID
     */
    @DeleteMapping("/delete/{id}")
    public Result<?> delete(@PathVariable Integer id) {
        activitySessionService.delete(id);
        return Result.success();
    }
}
