package com.ticket.controller;

import com.ticket.entity.TicketType;
import com.ticket.service.TicketTypeService;
import com.ticket.utils.PageResult;
import com.ticket.utils.Result;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;

import java.util.List;

/**
 * 票种 控制器
 * 提供票种的增删改查接口，按场次ID查询
 */
@RestController
@RequestMapping("/ticketType")
public class TicketTypeController {

    @Autowired
    private TicketTypeService ticketTypeService;

    /**
     * 分页查询票种列表
     *
     * @param sessionId 场次ID
     * @param pageNum   页码
     * @param pageSize  每页大小
     */
    @GetMapping("/page")
    public Result<PageResult<TicketType>> page(
            @RequestParam(required = false) Integer sessionId,
            @RequestParam(defaultValue = "1") Integer pageNum,
            @RequestParam(defaultValue = "10") Integer pageSize) {
        return Result.success(ticketTypeService.findPage(sessionId, pageNum, pageSize));
    }

    /**
     * 根据场次ID查询票种列表
     *
     * @param sessionId 场次ID
     */
    @GetMapping("/list/{sessionId}")
    public Result<List<TicketType>> listBySession(@PathVariable Integer sessionId) {
        return Result.success(ticketTypeService.findBySessionId(sessionId));
    }

    /**
     * 根据ID查询票种详情
     *
     * @param id 票种ID
     */
    @GetMapping("/detail/{id}")
    public Result<TicketType> detail(@PathVariable Integer id) {
        return Result.success(ticketTypeService.findById(id));
    }

    /**
     * 新增票种
     *
     * @param ticketType 票种信息
     */
    @PostMapping("/add")
    public Result<?> add(@RequestBody TicketType ticketType) {
        ticketTypeService.add(ticketType);
        return Result.success();
    }

    /**
     * 更新票种
     *
     * @param ticketType 票种信息
     */
    @PutMapping("/update")
    public Result<?> update(@RequestBody TicketType ticketType) {
        ticketTypeService.update(ticketType);
        return Result.success();
    }

    /**
     * 删除票种
     *
     * @param id 票种ID
     */
    @DeleteMapping("/delete/{id}")
    public Result<?> delete(@PathVariable Integer id) {
        ticketTypeService.delete(id);
        return Result.success();
    }
}
