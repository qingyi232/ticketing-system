package com.ticket.mapper;

import com.ticket.entity.Seat;
import org.apache.ibatis.annotations.Mapper;
import org.apache.ibatis.annotations.Param;

import java.util.List;

/**
 * 座位 Mapper接口
 */
@Mapper
public interface SeatMapper {

    /** 根据场次ID查询座位列表（关联票种信息） */
    List<Seat> selectBySessionId(@Param("sessionId") Integer sessionId);

    /** 分页查询座位列表 */
    List<Seat> selectPage(@Param("sessionId") Integer sessionId);

    /** 根据ID查询座位 */
    Seat selectById(@Param("id") Integer id);

    /** 根据多个ID查询座位 */
    List<Seat> selectByIds(@Param("ids") List<Integer> ids);

    /** 新增座位 */
    int insert(Seat seat);

    /** 批量新增座位 */
    int batchInsert(@Param("list") List<Seat> list);

    /** 更新座位 */
    int updateById(Seat seat);

    /** 删除座位 */
    int deleteById(@Param("id") Integer id);

    /** 根据场次ID删除所有座位 */
    int deleteBySessionId(@Param("sessionId") Integer sessionId);

    /** 更新座位状态 */
    int updateStatus(@Param("id") Integer id, @Param("status") Integer status);

    /** 批量更新座位状态和订单ID（乐观锁：仅当前状态为expectedStatus时才更新） */
    int updateStatusByIds(@Param("ids") List<Integer> ids, @Param("status") Integer status,
                          @Param("orderId") Integer orderId, @Param("expectedStatus") Integer expectedStatus);

    /** 根据订单ID释放座位 */
    int releaseByOrderId(@Param("orderId") Integer orderId);

    /** 根据订单ID将锁定座位确认为已售（status 1→2） */
    int confirmByOrderId(@Param("orderId") Integer orderId);

    /** 根据场次和区域删除座位 */
    int deleteBySessionAndArea(@Param("sessionId") Integer sessionId, @Param("area") String area);
}
