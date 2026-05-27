package com.ticket.controller;

import com.ticket.utils.Result;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.multipart.MultipartFile;

import java.io.File;
import java.io.IOException;
import java.util.UUID;

/**
 * 文件上传 控制器
 * 提供文件上传接口，文件保存到指定目录，返回相对访问路径
 */
@RestController
@RequestMapping("/file")
public class FileController {

    /** 文件上传保存路径 */
    @Value("${file.upload-path}")
    private String uploadPath;

    /**
     * 文件上传
     * 将文件保存到指定目录，使用UUID重命名防止文件名冲突
     *
     * @param file 上传的文件
     * @return 文件的相对访问路径
     */
    @PostMapping("/upload")
    public Result<String> upload(@RequestParam("file") MultipartFile file) {
        if (file.isEmpty()) {
            return Result.error("上传文件不能为空");
        }

        String originalFilename = file.getOriginalFilename();
        String suffix = "";
        if (originalFilename != null && originalFilename.contains(".")) {
            suffix = originalFilename.substring(originalFilename.lastIndexOf("."));
        }

        String newFilename = UUID.randomUUID().toString().replace("-", "") + suffix;

        File uploadDir = new File(uploadPath);
        if (!uploadDir.exists()) {
            uploadDir.mkdirs();
        }

        File destFile = new File(uploadPath + newFilename);
        try {
            file.transferTo(destFile);
            String relativePath = "/files/" + newFilename;
            return Result.success("上传成功", relativePath);
        } catch (IOException e) {
            return Result.error("文件上传失败：" + e.getMessage());
        }
    }

    /**
     * 删除文件
     *
     * @param filename 文件名
     */
    @DeleteMapping("/delete/{filename}")
    public Result<?> delete(@PathVariable String filename) {
        File file = new File(uploadPath + filename);
        if (file.exists()) {
            file.delete();
        }
        return Result.success();
    }
}
