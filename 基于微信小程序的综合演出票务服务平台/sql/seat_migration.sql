-- 座位选座功能迁移脚本
-- 1. 给seat表增加order_id列（主SQL已含该列，此处做兼容检查）
-- ALTER TABLE seat ADD COLUMN order_id BIGINT DEFAULT NULL COMMENT '关联订单ID' AFTER status;
-- ALTER TABLE seat ADD INDEX idx_order_id (order_id);

-- 2. 给sys_menu表增加座位管理菜单
INSERT IGNORE INTO sys_menu (id, parent_id, name, path, component, icon, sort_num, type, permission, status, create_time)
VALUES (23, 11, '座位管理', '/session/seat', 'session/Seat', 'Grid', 3, 2, 'seat:list', 1, '2025-12-01 09:00:00');

-- 3. 给超级管理员和活动管理员分配座位管理菜单
INSERT IGNORE INTO sys_role_menu (role_id, menu_id) VALUES (1, 23), (2, 23);

-- 4. 核验码索引（主SQL已含，此处做兼容）
-- ALTER TABLE ticket_order ADD UNIQUE INDEX idx_qr_code (qr_code(100));

-- 5. 为已有的已支付订单补充生成核验码
UPDATE ticket_order
SET qr_code = CONCAT('VF', id, UNIX_TIMESTAMP(), FLOOR(RAND() * 100000))
WHERE status = 1 AND (qr_code IS NULL OR qr_code = '');

-- 6. 扫码核销菜单
INSERT IGNORE INTO sys_menu (id, parent_id, name, path, component, icon, sort_num, type, permission, status, create_time)
VALUES (24, 14, '扫码核销', '/order/verify', 'order/Verify', 'Camera', 2, 2, 'order:verify', 1, '2026-05-11 00:00:00');

-- 7. 给超级管理员和活动管理员分配扫码核销菜单
INSERT IGNORE INTO sys_role_menu (role_id, menu_id) VALUES (1, 24), (2, 24);
