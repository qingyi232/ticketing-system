package com.ticket.service;

import com.ticket.entity.TicketType;
import com.ticket.utils.PageResult;

import java.util.List;

/**
 * 票种 服务接口
 */
public interface TicketTypeService {

    /** 根据场次ID查询票种列表 */
    List<TicketType> findBySessionId(Integer sessionId);

    /** 分页查询票种列表 */
    PageResult<TicketType> findPage(Integer sessionId, Integer pageNum, Integer pageSize);

    /** 根据ID查询票种 */
    TicketType findById(Integer id);

    /** 新增票种 */
    void add(TicketType ticketType);

    /** 更新票种 */
    void update(TicketType ticketType);

    /** 删除票种 */
    void delete(Integer id);

    /** 扣减库存 */
    boolean decreaseStock(Integer id, Integer quantity);

    /** 增加库存 */
    void increaseStock(Integer id, Integer quantity);
}
