package com.ticket.mapper;

import com.ticket.entity.TicketType;
import org.apache.ibatis.annotations.Mapper;
import org.apache.ibatis.annotations.Param;

import java.util.List;

/**
 * 票种 Mapper接口
 */
@Mapper
public interface TicketTypeMapper {

    /** 根据场次ID查询票种列表 */
    List<TicketType> selectBySessionId(@Param("sessionId") Integer sessionId);

    /** 分页查询票种列表 */
    List<TicketType> selectPage(@Param("sessionId") Integer sessionId);

    /** 根据ID查询票种 */
    TicketType selectById(@Param("id") Integer id);

    /** 新增票种 */
    int insert(TicketType ticketType);

    /** 更新票种 */
    int updateById(TicketType ticketType);

    /** 删除票种 */
    int deleteById(@Param("id") Integer id);

    /** 根据场次ID删除所有票种 */
    int deleteBySessionId(@Param("sessionId") Integer sessionId);

    /** 扣减库存 */
    int decreaseStock(@Param("id") Integer id, @Param("quantity") Integer quantity);

    /** 增加库存（退票） */
    int increaseStock(@Param("id") Integer id, @Param("quantity") Integer quantity);
}
