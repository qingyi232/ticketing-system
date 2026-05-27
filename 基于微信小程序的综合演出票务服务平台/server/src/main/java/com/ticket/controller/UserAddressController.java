package com.ticket.controller;

import com.ticket.entity.UserAddress;
import com.ticket.service.UserAddressService;
import com.ticket.utils.Result;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.*;

import java.util.List;
import java.util.Map;

/**
 * 用户收货地址 控制器
 * 提供地址的增删改查和设置默认地址接口
 */
@RestController
@RequestMapping("/userAddress")
public class UserAddressController {

    @Autowired
    private UserAddressService userAddressService;

    /**
     * 根据用户ID查询地址列表
     *
     * @param userId 用户ID
     */
    @GetMapping("/list/{userId}")
    public Result<List<UserAddress>> list(@PathVariable Integer userId) {
        return Result.success(userAddressService.findByUserId(userId));
    }

    /**
     * 根据ID查询地址详情
     *
     * @param id 地址ID
     */
    @GetMapping("/detail/{id}")
    public Result<UserAddress> detail(@PathVariable Integer id) {
        return Result.success(userAddressService.findById(id));
    }

    /**
     * 新增地址
     *
     * @param address 地址信息
     */
    @PostMapping("/add")
    public Result<?> add(@RequestBody UserAddress address) {
        userAddressService.add(address);
        return Result.success();
    }

    /**
     * 更新地址
     *
     * @param address 地址信息
     */
    @PutMapping("/update")
    public Result<?> update(@RequestBody UserAddress address) {
        userAddressService.update(address);
        return Result.success();
    }

    /**
     * 删除地址
     *
     * @param id 地址ID
     */
    @DeleteMapping("/delete/{id}")
    public Result<?> delete(@PathVariable Integer id) {
        userAddressService.delete(id);
        return Result.success();
    }

    /**
     * 设置默认地址
     *
     * @param params 包含userId和id
     */
    @PutMapping("/setDefault")
    public Result<?> setDefault(@RequestBody Map<String, Integer> params) {
        Integer userId = params.get("userId");
        Integer id = params.get("id");
        userAddressService.setDefault(userId, id);
        return Result.success();
    }
}
