package com.ticket;

import org.mybatis.spring.annotation.MapperScan;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.scheduling.annotation.EnableScheduling;

/**
 * 综合演出票务服务平台 - 启动类
 */
@SpringBootApplication
@MapperScan("com.ticket.mapper")
@EnableScheduling
public class TicketApplication {

    public static void main(String[] args) {
        SpringApplication.run(TicketApplication.class, args);
        System.out.println("========== 综合演出票务服务平台启动成功 ==========");
    }
}
