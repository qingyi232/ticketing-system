package com.ticket.service;

import com.ticket.entity.Seat;
import com.ticket.utils.PageResult;

import java.util.List;

/**
 * 座位 服务接口
 */
public interface SeatService {

    /** 根据场次ID查询座位列表 */
    List<Seat> findBySessionId(Integer sessionId);

    /** 分页查询座位列表 */
    PageResult<Seat> findPage(Integer sessionId, Integer pageNum, Integer pageSize);

    /** 根据ID查询座位 */
    Seat findById(Integer id);

    /** 根据多个ID查询座位 */
    List<Seat> findByIds(List<Integer> ids);

    /** 新增座位 */
    void add(Seat seat);

    /** 批量新增座位（按区域生成） */
    void batchAdd(Integer sessionId, String area, Integer rowCount, Integer colCount, Integer ticketTypeId);

    /** 批量新增座位（按区域生成，支持指定起始行号） */
    void batchAdd(Integer sessionId, String area, Integer rowCount, Integer colCount, Integer ticketTypeId, Integer startRow);

    /** 更新座位 */
    void update(Seat seat);

    /** 删除座位 */
    void delete(Integer id);

    /** 根据场次ID删除所有座位 */
    void deleteBySessionId(Integer sessionId);

    /** 根据场次和区域删除座位 */
    void deleteBySessionAndArea(Integer sessionId, String area);

    /** 更新座位状态 */
    void updateStatus(Integer id, Integer status);

    /** 批量锁定座位（下单时） */
    int lockSeats(List<Integer> seatIds, Integer orderId);

    /** 根据订单ID释放座位（退款/取消时） */
    void releaseByOrderId(Integer orderId);
}
