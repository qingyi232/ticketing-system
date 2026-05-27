package com.ticket.controller;

import com.ticket.entity.Feedback;
import com.ticket.service.FeedbackService;
import com.ticket.utils.PageResult;
import com.ticket.utils.Result;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;

import java.util.List;
import java.util.Map;

/**
 * 用户反馈 控制器
 * 提供反馈的列表查询、回复等接口
 */
@RestController
@RequestMapping("/feedback")
public class FeedbackController {

    @Autowired
    private FeedbackService feedbackService;

    /**
     * 分页查询反馈列表
     *
     * @param status   状态（0-待处理，1-已回复）
     * @param pageNum  页码
     * @param pageSize 每页大小
     */
    @GetMapping("/page")
    public Result<PageResult<Feedback>> page(
            @RequestParam(required = false) Integer status,
            @RequestParam(defaultValue = "1") Integer pageNum,
            @RequestParam(defaultValue = "10") Integer pageSize) {
        return Result.success(feedbackService.findPage(status, pageNum, pageSize));
    }

    /**
     * 根据ID查询反馈详情
     *
     * @param id 反馈ID
     */
    @GetMapping("/detail/{id}")
    public Result<Feedback> detail(@PathVariable Integer id) {
        return Result.success(feedbackService.findById(id));
    }

    /**
     * 根据用户ID查询反馈列表（小程序端我的反馈）
     *
     * @param userId 用户ID
     */
    @GetMapping("/list/{userId}")
    public Result<List<Feedback>> listByUser(@PathVariable Integer userId) {
        return Result.success(feedbackService.findByUserId(userId));
    }

    /**
     * 新增反馈（小程序端提交反馈）
     *
     * @param feedback 反馈信息
     */
    @PostMapping("/add")
    public Result<?> add(@RequestBody Feedback feedback) {
        feedbackService.add(feedback);
        return Result.success();
    }

    /**
     * 回复反馈
     *
     * @param params 包含id和reply
     */
    @PutMapping("/reply")
    public Result<?> reply(@RequestBody Map<String, String> params) {
        Integer id = Integer.parseInt(params.get("id"));
        String reply = params.get("reply");
        feedbackService.reply(id, reply);
        return Result.success();
    }

    /**
     * 删除反馈
     *
     * @param id 反馈ID
     */
    @DeleteMapping("/delete/{id}")
    public Result<?> delete(@PathVariable Integer id) {
        feedbackService.delete(id);
        return Result.success();
    }
}
