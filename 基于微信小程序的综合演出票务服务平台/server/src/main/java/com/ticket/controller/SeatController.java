package com.ticket.controller;

import com.ticket.entity.Seat;
import com.ticket.service.SeatService;
import com.ticket.utils.PageResult;
import com.ticket.utils.Result;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;

import java.util.List;
import java.util.Map;

/**
 * 座位 控制器
 * 提供座位的增删改查、批量生成、状态管理接口
 */
@RestController
@RequestMapping("/seat")
public class SeatController {

    @Autowired
    private SeatService seatService;

    /**
     * 分页查询座位列表
     */
    @GetMapping("/page")
    public Result<PageResult<Seat>> page(
            @RequestParam(required = false) Integer sessionId,
            @RequestParam(defaultValue = "1") Integer pageNum,
            @RequestParam(defaultValue = "10") Integer pageSize) {
        return Result.success(seatService.findPage(sessionId, pageNum, pageSize));
    }

    /**
     * 根据场次ID查询座位列表（含票种信息）
     */
    @GetMapping("/list/{sessionId}")
    public Result<List<Seat>> listBySession(@PathVariable Integer sessionId) {
        return Result.success(seatService.findBySessionId(sessionId));
    }

    /**
     * 根据ID查询座位详情
     */
    @GetMapping("/detail/{id}")
    public Result<Seat> detail(@PathVariable Integer id) {
        return Result.success(seatService.findById(id));
    }

    /**
     * 新增座位
     */
    @PostMapping("/add")
    public Result<?> add(@RequestBody Seat seat) {
        seatService.add(seat);
        return Result.success();
    }

    /**
     * 批量生成座位（管理端配置座位用）
     * 参数：sessionId, area, rowCount, colCount, ticketTypeId
     */
    @PostMapping("/batchAdd")
    public Result<?> batchAdd(@RequestBody Map<String, Object> params) {
        Integer sessionId = (Integer) params.get("sessionId");
        String area = (String) params.get("area");
        Integer rowCount = (Integer) params.get("rowCount");
        Integer colCount = (Integer) params.get("colCount");
        Integer ticketTypeId = (Integer) params.get("ticketTypeId");
        Integer startRow = params.get("startRow") != null ? ((Number) params.get("startRow")).intValue() : null;

        if (sessionId == null || area == null || rowCount == null || colCount == null) {
            return Result.error("参数不完整");
        }
        if (rowCount > 50 || colCount > 50) {
            return Result.error("行列数不能超过50");
        }

        seatService.batchAdd(sessionId, area, rowCount, colCount, ticketTypeId, startRow);
        return Result.success();
    }

    /**
     * 更新座位
     */
    @PutMapping("/update")
    public Result<?> update(@RequestBody Seat seat) {
        seatService.update(seat);
        return Result.success();
    }

    /**
     * 删除座位
     */
    @DeleteMapping("/delete/{id}")
    public Result<?> delete(@PathVariable Integer id) {
        seatService.delete(id);
        return Result.success();
    }

    /**
     * 删除场次下所有座位
     */
    @DeleteMapping("/deleteBySession/{sessionId}")
    public Result<?> deleteBySession(@PathVariable Integer sessionId) {
        seatService.deleteBySessionId(sessionId);
        return Result.success();
    }
}
