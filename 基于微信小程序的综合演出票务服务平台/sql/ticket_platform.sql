-- ============================================================
-- 基于微信小程序的综合演出票务服务平台 数据库脚本
-- 数据库名: ticket_platform
-- ============================================================

DROP DATABASE IF EXISTS ticket_platform;
CREATE DATABASE ticket_platform DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci;
USE ticket_platform;

-- ============================================================
-- 1. 菜单表 sys_menu
-- ============================================================
DROP TABLE IF EXISTS sys_menu;
CREATE TABLE sys_menu (
  id BIGINT PRIMARY KEY AUTO_INCREMENT COMMENT '菜单ID',
  parent_id BIGINT DEFAULT 0 COMMENT '父菜单ID，0表示顶级菜单',
  name VARCHAR(50) NOT NULL COMMENT '菜单名称',
  path VARCHAR(200) DEFAULT '' COMMENT '路由路径',
  component VARCHAR(200) DEFAULT '' COMMENT '组件路径',
  icon VARCHAR(100) DEFAULT '' COMMENT '菜单图标',
  sort_num INT DEFAULT 0 COMMENT '排序号',
  type TINYINT DEFAULT 1 COMMENT '菜单类型：1-目录 2-菜单 3-按钮',
  permission VARCHAR(100) DEFAULT '' COMMENT '权限标识',
  status TINYINT DEFAULT 1 COMMENT '状态：0-禁用 1-启用',
  create_time DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  update_time DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='菜单表';

-- ============================================================
-- 2. 角色表 sys_role
-- ============================================================
DROP TABLE IF EXISTS sys_role;
CREATE TABLE sys_role (
  id BIGINT PRIMARY KEY AUTO_INCREMENT COMMENT '角色ID',
  name VARCHAR(50) NOT NULL COMMENT '角色名称',
  code VARCHAR(50) NOT NULL COMMENT '角色标识',
  description VARCHAR(200) DEFAULT '' COMMENT '角色描述',
  status TINYINT DEFAULT 1 COMMENT '状态：0-禁用 1-启用',
  create_time DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  update_time DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='角色表';

-- ============================================================
-- 3. 角色菜单关联表 sys_role_menu
-- ============================================================
DROP TABLE IF EXISTS sys_role_menu;
CREATE TABLE sys_role_menu (
  id BIGINT PRIMARY KEY AUTO_INCREMENT COMMENT 'ID',
  role_id BIGINT NOT NULL COMMENT '角色ID',
  menu_id BIGINT NOT NULL COMMENT '菜单ID',
  KEY idx_role_id (role_id),
  KEY idx_menu_id (menu_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='角色菜单关联表';

-- ============================================================
-- 4. 管理员用户表 sys_user
-- ============================================================
DROP TABLE IF EXISTS sys_user;
CREATE TABLE sys_user (
  id BIGINT PRIMARY KEY AUTO_INCREMENT COMMENT '用户ID',
  username VARCHAR(50) NOT NULL UNIQUE COMMENT '用户名',
  password VARCHAR(200) NOT NULL COMMENT '密码',
  real_name VARCHAR(50) DEFAULT '' COMMENT '真实姓名',
  avatar VARCHAR(500) DEFAULT '' COMMENT '头像路径',
  email VARCHAR(100) DEFAULT '' COMMENT '邮箱',
  phone VARCHAR(20) DEFAULT '' COMMENT '手机号',
  role_id BIGINT DEFAULT NULL COMMENT '角色ID',
  status TINYINT DEFAULT 1 COMMENT '状态：0-禁用 1-启用',
  create_time DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  update_time DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='管理员用户表';

-- ============================================================
-- 5. 小程序用户表 wx_user
-- ============================================================
DROP TABLE IF EXISTS wx_user;
CREATE TABLE wx_user (
  id BIGINT PRIMARY KEY AUTO_INCREMENT COMMENT '用户ID',
  username VARCHAR(50) DEFAULT '' COMMENT '用户名',
  password VARCHAR(100) DEFAULT '' COMMENT '密码（MD5加密）',
  openid VARCHAR(100) DEFAULT '' COMMENT '微信openid',
  nickname VARCHAR(50) DEFAULT '' COMMENT '昵称',
  avatar VARCHAR(500) DEFAULT '' COMMENT '头像',
  phone VARCHAR(20) DEFAULT '' COMMENT '手机号',
  real_name VARCHAR(50) DEFAULT '' COMMENT '真实姓名',
  id_card VARCHAR(30) DEFAULT '' COMMENT '身份证号',
  gender TINYINT DEFAULT 0 COMMENT '性别：0-未知 1-男 2-女',
  status TINYINT DEFAULT 1 COMMENT '状态：0-禁用 1-启用',
  create_time DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  update_time DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='小程序用户表';

-- ============================================================
-- 6. 活动分类表 activity_category
-- ============================================================
DROP TABLE IF EXISTS activity_category;
CREATE TABLE activity_category (
  id BIGINT PRIMARY KEY AUTO_INCREMENT COMMENT '分类ID',
  name VARCHAR(50) NOT NULL COMMENT '分类名称',
  icon VARCHAR(200) DEFAULT '' COMMENT '分类图标',
  sort_order INT DEFAULT 0 COMMENT '排序号',
  status TINYINT DEFAULT 1 COMMENT '状态：0-禁用 1-启用',
  create_time DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  update_time DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='活动分类表';

-- ============================================================
-- 7. 场馆表 venue
-- ============================================================
DROP TABLE IF EXISTS venue;
CREATE TABLE venue (
  id BIGINT PRIMARY KEY AUTO_INCREMENT COMMENT '场馆ID',
  name VARCHAR(100) NOT NULL COMMENT '场馆名称',
  address VARCHAR(300) DEFAULT '' COMMENT '场馆地址',
  city VARCHAR(50) DEFAULT '' COMMENT '所在城市',
  capacity INT DEFAULT 0 COMMENT '场馆容量',
  image VARCHAR(500) DEFAULT '' COMMENT '场馆图片',
  description TEXT COMMENT '场馆描述',
  longitude DECIMAL(10,6) DEFAULT NULL COMMENT '经度',
  latitude DECIMAL(10,6) DEFAULT NULL COMMENT '纬度',
  status TINYINT DEFAULT 1 COMMENT '状态：0-禁用 1-启用',
  create_time DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  update_time DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='场馆表';

-- ============================================================
-- 8. 活动表 activity
-- ============================================================
DROP TABLE IF EXISTS activity;
CREATE TABLE activity (
  id BIGINT PRIMARY KEY AUTO_INCREMENT COMMENT '活动ID',
  name VARCHAR(200) NOT NULL COMMENT '活动名称',
  category_id BIGINT DEFAULT NULL COMMENT '分类ID',
  venue_id BIGINT DEFAULT NULL COMMENT '场馆ID',
  cover_image VARCHAR(500) DEFAULT '' COMMENT '封面图片',
  images TEXT COMMENT '详情图片，多张以逗号分隔',
  description TEXT COMMENT '活动描述',
  artist VARCHAR(200) DEFAULT '' COMMENT '艺人/表演者',
  city VARCHAR(50) DEFAULT '' COMMENT '演出城市',
  address VARCHAR(300) DEFAULT '' COMMENT '演出地址',
  start_time DATETIME DEFAULT NULL COMMENT '活动开始时间',
  end_time DATETIME DEFAULT NULL COMMENT '活动结束时间',
  min_price DECIMAL(10,2) DEFAULT 0 COMMENT '最低票价',
  max_price DECIMAL(10,2) DEFAULT 0 COMMENT '最高票价',
  has_seat TINYINT DEFAULT 0 COMMENT '是否有座位图：0-无 1-有',
  status TINYINT DEFAULT 0 COMMENT '状态：0-下架 1-上架 2-已结束',
  view_count INT DEFAULT 0 COMMENT '浏览量',
  want_count INT DEFAULT 0 COMMENT '想看人数',
  create_time DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  update_time DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='活动表';

-- ============================================================
-- 9. 场次表 activity_session
-- ============================================================
DROP TABLE IF EXISTS activity_session;
CREATE TABLE activity_session (
  id BIGINT PRIMARY KEY AUTO_INCREMENT COMMENT '场次ID',
  activity_id BIGINT NOT NULL COMMENT '活动ID',
  name VARCHAR(100) DEFAULT '' COMMENT '场次名称',
  session_date DATE DEFAULT NULL COMMENT '场次日期',
  start_time DATETIME DEFAULT NULL COMMENT '开始时间',
  end_time DATETIME DEFAULT NULL COMMENT '结束时间',
  status TINYINT DEFAULT 1 COMMENT '状态：0-取消 1-正常 2-已结束',
  create_time DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  update_time DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
  KEY idx_activity_id (activity_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='场次表';

-- ============================================================
-- 10. 票档表 ticket_type
-- ============================================================
DROP TABLE IF EXISTS ticket_type;
CREATE TABLE ticket_type (
  id BIGINT PRIMARY KEY AUTO_INCREMENT COMMENT '票档ID',
  session_id BIGINT NOT NULL COMMENT '场次ID',
  activity_id BIGINT DEFAULT NULL COMMENT '活动ID',
  name VARCHAR(50) NOT NULL COMMENT '票档名称',
  price DECIMAL(10,2) NOT NULL COMMENT '票价',
  total_count INT DEFAULT 0 COMMENT '总库存',
  remain_count INT DEFAULT 0 COMMENT '剩余库存',
  status TINYINT DEFAULT 1 COMMENT '状态：0-禁用 1-启用',
  create_time DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  update_time DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
  KEY idx_session_id (session_id),
  KEY idx_activity_id (activity_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='票档表';

-- ============================================================
-- 11. 座位表 seat
-- ============================================================
DROP TABLE IF EXISTS seat;
CREATE TABLE seat (
  id BIGINT PRIMARY KEY AUTO_INCREMENT COMMENT '座位ID',
  session_id BIGINT NOT NULL COMMENT '场次ID',
  ticket_type_id BIGINT DEFAULT NULL COMMENT '票档ID',
  area VARCHAR(50) DEFAULT '' COMMENT '区域',
  row_num VARCHAR(10) DEFAULT '' COMMENT '排号',
  col_num VARCHAR(10) DEFAULT '' COMMENT '座号',
  status TINYINT DEFAULT 0 COMMENT '状态：0-可选 1-已锁定 2-已售',
  order_id BIGINT DEFAULT NULL COMMENT '关联订单ID',
  create_time DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  update_time DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
  KEY idx_session_id (session_id),
  KEY idx_order_id (order_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='座位表';

-- ============================================================
-- 12. 订单表 ticket_order
-- ============================================================
DROP TABLE IF EXISTS ticket_order;
CREATE TABLE ticket_order (
  id BIGINT PRIMARY KEY AUTO_INCREMENT COMMENT '订单ID',
  order_no VARCHAR(50) NOT NULL UNIQUE COMMENT '订单编号',
  user_id BIGINT NOT NULL COMMENT '用户ID',
  activity_id BIGINT NOT NULL COMMENT '活动ID',
  session_id BIGINT NOT NULL COMMENT '场次ID',
  ticket_type_id BIGINT NOT NULL COMMENT '票档ID',
  quantity INT DEFAULT 1 COMMENT '购票数量',
  unit_price DECIMAL(10,2) DEFAULT 0 COMMENT '单价',
  total_amount DECIMAL(10,2) NOT NULL COMMENT '订单总额',
  status TINYINT DEFAULT 0 COMMENT '状态：0-待支付 1-已支付 2-已核销 3-已退款 4-已取消',
  contact_name VARCHAR(50) DEFAULT '' COMMENT '联系人姓名',
  contact_phone VARCHAR(20) DEFAULT '' COMMENT '联系人手机号',
  seat_info VARCHAR(200) DEFAULT '' COMMENT '座位信息',
  pay_time DATETIME DEFAULT NULL COMMENT '支付时间',
  verify_time DATETIME DEFAULT NULL COMMENT '核销时间',
  refund_time DATETIME DEFAULT NULL COMMENT '退款时间',
  qr_code VARCHAR(500) DEFAULT NULL COMMENT '电子票二维码/核验码',
  remark VARCHAR(500) DEFAULT '' COMMENT '备注',
  create_time DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  update_time DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
  KEY idx_user_id (user_id),
  KEY idx_activity_id (activity_id),
  KEY idx_order_no (order_no),
  UNIQUE KEY idx_qr_code (qr_code(100))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='订单表';

-- ============================================================
-- 13. 想看表 user_want
-- ============================================================
DROP TABLE IF EXISTS user_want;
CREATE TABLE user_want (
  id BIGINT PRIMARY KEY AUTO_INCREMENT COMMENT 'ID',
  user_id BIGINT NOT NULL COMMENT '用户ID',
  activity_id BIGINT NOT NULL COMMENT '活动ID',
  create_time DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  UNIQUE KEY uk_user_activity (user_id, activity_id),
  KEY idx_user_id (user_id),
  KEY idx_activity_id (activity_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='用户想看表';

-- ============================================================
-- 14. 评价表 review
-- ============================================================
DROP TABLE IF EXISTS review;
CREATE TABLE review (
  id BIGINT PRIMARY KEY AUTO_INCREMENT COMMENT '评价ID',
  user_id BIGINT NOT NULL COMMENT '用户ID',
  activity_id BIGINT NOT NULL COMMENT '活动ID',
  order_id BIGINT DEFAULT NULL COMMENT '订单ID',
  content TEXT COMMENT '评价内容',
  rating TINYINT DEFAULT 5 COMMENT '评分：1-5',
  images TEXT COMMENT '评价图片，多张以逗号分隔',
  status TINYINT DEFAULT 1 COMMENT '状态：0-隐藏 1-显示',
  create_time DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  update_time DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
  KEY idx_user_id (user_id),
  KEY idx_activity_id (activity_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='评价表';

-- ============================================================
-- 15. 收货地址表 user_address
-- ============================================================
DROP TABLE IF EXISTS user_address;
CREATE TABLE user_address (
  id BIGINT PRIMARY KEY AUTO_INCREMENT COMMENT '地址ID',
  user_id BIGINT NOT NULL COMMENT '用户ID',
  contact_name VARCHAR(50) DEFAULT '' COMMENT '联系人',
  phone VARCHAR(20) DEFAULT '' COMMENT '联系电话',
  province VARCHAR(50) DEFAULT '' COMMENT '省',
  city VARCHAR(50) DEFAULT '' COMMENT '市',
  district VARCHAR(50) DEFAULT '' COMMENT '区',
  detail VARCHAR(300) DEFAULT '' COMMENT '详细地址',
  is_default TINYINT DEFAULT 0 COMMENT '是否默认：0-否 1-是',
  create_time DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  update_time DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
  KEY idx_user_id (user_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='收货地址表';

-- ============================================================
-- 16. 意见反馈表 feedback
-- ============================================================
DROP TABLE IF EXISTS feedback;
CREATE TABLE feedback (
  id BIGINT PRIMARY KEY AUTO_INCREMENT COMMENT '反馈ID',
  user_id BIGINT NOT NULL COMMENT '用户ID',
  content TEXT COMMENT '反馈内容',
  images TEXT COMMENT '反馈图片',
  contact VARCHAR(100) DEFAULT '' COMMENT '联系方式',
  reply TEXT COMMENT '回复内容',
  status TINYINT DEFAULT 0 COMMENT '状态：0-待处理 1-已回复',
  create_time DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  update_time DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
  KEY idx_user_id (user_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='意见反馈表';

-- ============================================================
-- 17. 轮播图表 banner
-- ============================================================
DROP TABLE IF EXISTS banner;
CREATE TABLE banner (
  id BIGINT PRIMARY KEY AUTO_INCREMENT COMMENT '轮播图ID',
  title VARCHAR(100) DEFAULT '' COMMENT '标题',
  image VARCHAR(500) DEFAULT '' COMMENT '图片路径',
  link_type TINYINT DEFAULT 0 COMMENT '链接类型：0-无 1-活动详情',
  link_id BIGINT DEFAULT NULL COMMENT '链接目标ID',
  sort_order INT DEFAULT 0 COMMENT '排序号',
  status TINYINT DEFAULT 1 COMMENT '状态：0-禁用 1-启用',
  create_time DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  update_time DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='轮播图表';

-- ============================================================
-- 18. 搜索热词表 hot_search
-- ============================================================
DROP TABLE IF EXISTS hot_search;
CREATE TABLE hot_search (
  id BIGINT PRIMARY KEY AUTO_INCREMENT COMMENT 'ID',
  keyword VARCHAR(100) NOT NULL COMMENT '热搜关键词',
  search_count INT DEFAULT 0 COMMENT '搜索次数',
  sort_order INT DEFAULT 0 COMMENT '排序号',
  status TINYINT DEFAULT 1 COMMENT '状态：0-禁用 1-启用',
  create_time DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  update_time DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='搜索热词表';

-- ============================================================
-- 插入测试数据
-- ============================================================

-- 菜单数据（使用 sort_num, type, permission 列名）
INSERT INTO sys_menu (id, parent_id, name, path, component, icon, sort_num, type, permission, status, create_time) VALUES
(1, 0, '首页', '/dashboard', 'dashboard/index', 'HomeFilled', 1, 2, '', 1, '2025-12-01 09:00:00'),
(2, 0, '系统管理', '/system', '', 'Setting', 2, 1, '', 1, '2025-12-01 09:00:00'),
(3, 2, '菜单管理', '/system/menu', 'system/Menu', 'Menu', 1, 2, 'system:menu:list', 1, '2025-12-01 09:00:00'),
(4, 2, '角色管理', '/system/role', 'system/Role', 'UserFilled', 2, 2, 'system:role:list', 1, '2025-12-01 09:00:00'),
(5, 2, '用户管理', '/system/user', 'system/User', 'User', 3, 2, 'system:user:list', 1, '2025-12-01 09:00:00'),
(6, 0, '活动管理', '/activity', '', 'Ticket', 3, 1, '', 1, '2025-12-01 09:00:00'),
(7, 6, '活动列表', '/activity/list', 'activity/List', 'List', 1, 2, 'activity:list', 1, '2025-12-01 09:00:00'),
(8, 6, '活动分类', '/activity/category', 'activity/Category', 'Grid', 2, 2, 'activity:category:list', 1, '2025-12-01 09:00:00'),
(9, 0, '场馆管理', '/venue', '', 'OfficeBuilding', 4, 1, '', 1, '2025-12-01 09:00:00'),
(10, 9, '场馆列表', '/venue/list', 'venue/List', 'List', 1, 2, 'venue:list', 1, '2025-12-01 09:00:00'),
(11, 0, '场次票档', '/session', '', 'Calendar', 5, 1, '', 1, '2025-12-01 09:00:00'),
(12, 11, '场次管理', '/session/list', 'session/List', 'Clock', 1, 2, 'session:list', 1, '2025-12-01 09:00:00'),
(13, 11, '票档管理', '/session/ticket', 'session/Ticket', 'Tickets', 2, 2, 'ticket:list', 1, '2025-12-01 09:00:00'),
(23, 11, '座位管理', '/session/seat', 'session/Seat', 'Grid', 3, 2, 'seat:list', 1, '2025-12-01 09:00:00'),
(14, 0, '订单管理', '/order', '', 'Document', 6, 1, '', 1, '2025-12-01 09:00:00'),
(15, 14, '订单列表', '/order/list', 'order/List', 'List', 1, 2, 'order:list', 1, '2025-12-01 09:00:00'),
(16, 0, '用户管理', '/wxuser', '', 'Avatar', 7, 1, '', 1, '2025-12-01 09:00:00'),
(17, 16, '小程序用户', '/wxuser/list', 'wxuser/List', 'User', 1, 2, 'wxuser:list', 1, '2025-12-01 09:00:00'),
(18, 0, '内容管理', '/content', '', 'EditPen', 8, 1, '', 1, '2025-12-01 09:00:00'),
(19, 18, '评价管理', '/content/review', 'content/Review', 'ChatDotSquare', 1, 2, 'review:list', 1, '2025-12-01 09:00:00'),
(20, 18, '轮播图管理', '/content/banner', 'content/Banner', 'Picture', 2, 2, 'banner:list', 1, '2025-12-01 09:00:00'),
(21, 18, '热搜管理', '/content/hotsearch', 'content/HotSearch', 'Search', 3, 2, 'hotsearch:list', 1, '2025-12-01 09:00:00'),
(22, 18, '反馈管理', '/content/feedback', 'content/Feedback', 'ChatLineSquare', 4, 2, 'feedback:list', 1, '2025-12-01 09:00:00');

-- 角色数据（使用 name, code 列名）
INSERT INTO sys_role (id, name, code, description, status, create_time) VALUES
(1, '超级管理员', 'admin', '拥有系统全部权限', 1, '2025-12-01 09:00:00'),
(2, '活动管理员', 'activity_admin', '可管理活动、场次、票档、订单', 1, '2025-12-05 10:30:00'),
(3, '内容管理员', 'content_admin', '可管理评价、轮播图、热搜等内容', 1, '2025-12-10 14:00:00');

-- 角色菜单关联
INSERT INTO sys_role_menu (role_id, menu_id) VALUES
(1,1),(1,2),(1,3),(1,4),(1,5),(1,6),(1,7),(1,8),(1,9),(1,10),(1,11),(1,12),(1,13),(1,23),(1,14),(1,15),(1,16),(1,17),(1,18),(1,19),(1,20),(1,21),(1,22),
(2,1),(2,6),(2,7),(2,8),(2,9),(2,10),(2,11),(2,12),(2,13),(2,23),(2,14),(2,15),
(3,1),(3,16),(3,17),(3,18),(3,19),(3,20),(3,21),(3,22);

-- 管理员用户（密码为md5(123456+ticket_platform)加密后的值）
INSERT INTO sys_user (id, username, password, real_name, avatar, email, phone, role_id, status, create_time) VALUES
(1, 'admin', 'fac94d8bf51245f202bfc411c075e2fb', '超级管理员', '', 'admin@ticket.com', '13800000001', 1, 1, '2025-12-01 09:00:00'),
(2, 'manager', 'fac94d8bf51245f202bfc411c075e2fb', '活动经理', '', 'manager@ticket.com', '13800000002', 2, 1, '2025-12-05 10:30:00'),
(3, 'editor', 'fac94d8bf51245f202bfc411c075e2fb', '内容编辑', '', 'editor@ticket.com', '13800000003', 3, 1, '2025-12-10 14:00:00');

-- 小程序用户
INSERT INTO wx_user (id, username, password, openid, nickname, avatar, phone, real_name, id_card, gender, status, create_time) VALUES
(1, 'user01', 'fac94d8bf51245f202bfc411c075e2fb', 'ox_user_001', '音乐达人', '', '13900000001', '张三', '430102199001011234', 1, 1, '2026-01-05 08:30:00'),
(2, 'user02', 'fac94d8bf51245f202bfc411c075e2fb', 'ox_user_002', '票务爱好者', '', '13900000002', '李四', '430102199202022345', 2, 1, '2026-01-08 14:20:00'),
(3, 'user03', 'fac94d8bf51245f202bfc411c075e2fb', 'ox_user_003', '演出控', '', '13900000003', '王五', '430102199303033456', 1, 1, '2026-01-12 10:15:00'),
(4, 'user04', 'fac94d8bf51245f202bfc411c075e2fb', 'ox_user_004', '文艺青年', '', '13900000004', '赵六', '430102199404044567', 2, 1, '2026-01-15 16:45:00'),
(5, 'user05', 'fac94d8bf51245f202bfc411c075e2fb', 'ox_user_005', '快乐观众', '', '13900000005', '钱七', '430102199505055678', 1, 1, '2026-01-20 09:00:00'),
(6, 'user06', 'fac94d8bf51245f202bfc411c075e2fb', 'ox_user_006', '追星族', '', '13900000006', '孙八', '430102199606066789', 2, 1, '2026-01-25 11:30:00'),
(7, 'user07', 'fac94d8bf51245f202bfc411c075e2fb', 'ox_user_007', '戏迷', '', '13900000007', '周九', '430102199707077890', 1, 1, '2026-02-01 13:00:00'),
(8, 'user08', 'fac94d8bf51245f202bfc411c075e2fb', 'ox_user_008', '展览控', '', '13900000008', '吴十', '430102199808088901', 2, 1, '2026-02-05 15:20:00'),
(9, 'user09', 'fac94d8bf51245f202bfc411c075e2fb', 'ox_user_009', '体育迷', '', '13900000009', '郑十一', '430102199909099012', 1, 1, '2026-02-10 08:00:00'),
(10, 'user10', 'fac94d8bf51245f202bfc411c075e2fb', 'ox_user_010', '夜猫子', '', '13900000010', '冯十二', '430102200010100123', 1, 1, '2026-02-15 20:00:00');

-- 活动分类
INSERT INTO activity_category (id, name, icon, sort_order, status, create_time) VALUES
(1, '演唱会', '', 1, 1, '2025-12-01 09:00:00'),
(2, '音乐节', '', 2, 1, '2025-12-01 09:00:00'),
(3, '话剧歌剧', '', 3, 1, '2025-12-01 09:00:00'),
(4, '展览', '', 4, 1, '2025-12-01 09:00:00'),
(5, '体育赛事', '', 5, 1, '2025-12-01 09:00:00'),
(6, '音乐会', '', 6, 1, '2025-12-01 09:00:00'),
(7, '相声脱口秀', '', 7, 1, '2025-12-01 09:00:00');

-- 场馆
INSERT INTO venue (id, name, address, city, capacity, image, description, longitude, latitude, status, create_time) VALUES
(1, '马栏山鸭嘴公园', '湖南省长沙市开福区马栏山鸭嘴公园', '长沙', 30000, '', '长沙知名户外演出场地，环境优美', 112.982279, 28.228209, 1, '2025-12-15 09:00:00'),
(2, '国家大剧院', '北京市西城区西长安街2号', '北京', 5000, '', '中国最高表演艺术中心', 116.383331, 39.903889, 1, '2025-12-15 09:30:00'),
(3, '上海梅赛德斯奔驰文化中心', '上海市浦东新区世博大道1200号', '上海', 18000, '', '上海标志性演出场馆', 121.491832, 31.186123, 1, '2025-12-16 10:00:00'),
(4, '广州体育馆', '广东省广州市白云区白云大道南783号', '广州', 12000, '', '广州大型综合体育场馆', 113.264385, 23.129110, 1, '2025-12-16 11:00:00'),
(5, '深圳湾体育中心', '广东省深圳市南山区滨海大道3001号', '深圳', 20000, '', '深圳标志性体育文化综合体', 113.943359, 22.517456, 1, '2025-12-17 09:00:00'),
(6, '成都露天音乐公园', '四川省成都市金牛区北三环路三段', '成都', 40000, '', '西南地区最大的露天音乐演出场地', 104.065735, 30.572961, 1, '2025-12-18 10:00:00'),
(7, '杭州奥体中心', '浙江省杭州市萧山区奥体中心', '杭州', 80000, '', '2022年亚运会主场馆', 120.210792, 30.213352, 1, '2025-12-20 09:00:00'),
(8, '武汉琴台大剧院', '湖北省武汉市汉阳区知音大道7号', '武汉', 1800, '', '武汉高端文化演出场所', 114.248456, 30.553789, 1, '2025-12-22 14:00:00');

-- 活动数据
INSERT INTO activity (id, name, category_id, venue_id, cover_image, images, description, artist, city, address, start_time, end_time, min_price, max_price, has_seat, status, view_count, want_count, create_time) VALUES
(1, '2026马栏山音乐节', 2, 1, '', '', '2026马栏山音乐节，汇聚国内顶尖音乐人，两天狂欢不停歇！阵容包括C-BLOCK、邓典果DDG、KNOWKNOW、李尔新、马思唯等众多实力艺人。', 'C-BLOCK,邓典果DDG,KNOWKNOW,李尔新,马思唯', '长沙', '长沙市开福区马栏山鸭嘴公园', '2026-03-28 14:00:00', '2026-03-29 22:00:00', 399.00, 958.00, 0, 1, 21654, 8523, '2026-01-10 09:00:00'),
(2, '周杰伦2026嘉年华世界巡回演唱会-上海站', 1, 3, '', '', '周杰伦2026嘉年华世界巡回演唱会上海站，天王驾到，不容错过！', '周杰伦', '上海', '上海梅赛德斯奔驰文化中心', '2026-04-15 19:30:00', '2026-04-15 22:30:00', 580.00, 2080.00, 1, 1, 156789, 45678, '2026-01-15 10:00:00'),
(3, '薛之谦"天外来物"巡回演唱会-广州站', 1, 4, '', '', '薛之谦"天外来物"巡回演唱会广州站，感受音乐的力量！', '薛之谦', '广州', '广州体育馆', '2026-04-20 19:30:00', '2026-04-20 22:00:00', 480.00, 1680.00, 1, 1, 89234, 23456, '2026-01-20 14:00:00'),
(4, '开心麻花话剧《乌龙山伯爵》', 3, 8, '', '', '开心麻花经典话剧《乌龙山伯爵》武汉站，爆笑来袭！', '开心麻花', '武汉', '武汉琴台大剧院', '2026-04-10 19:30:00', '2026-04-10 21:30:00', 180.00, 680.00, 1, 1, 12345, 3456, '2026-01-25 09:00:00'),
(5, '印象派大师真迹展', 4, 2, '', '', '莫奈、梵高、雷诺阿等印象派大师真迹首次集中亮相北京，百余幅珍贵画作等你来赏。', '莫奈,梵高,雷诺阿', '北京', '国家大剧院艺术展厅', '2026-03-01 09:00:00', '2026-05-31 17:00:00', 98.00, 198.00, 0, 1, 34567, 12345, '2026-02-01 10:00:00'),
(6, 'CBA全明星赛2026', 5, 5, '', '', '2026CBA全明星赛，南北对抗，星光璀璨！', 'CBA全明星', '深圳', '深圳湾体育中心', '2026-03-20 19:00:00', '2026-03-20 21:30:00', 280.00, 1280.00, 1, 1, 67890, 15678, '2026-02-05 11:00:00'),
(7, '成都草莓音乐节2026', 2, 6, '', '', '2026成都草莓音乐节，春日音乐狂欢，数十组艺人轮番登场！', '新裤子,痛仰,达达乐队,陈粒', '成都', '成都露天音乐公园', '2026-04-05 12:00:00', '2026-04-06 22:00:00', 320.00, 680.00, 0, 1, 45678, 18234, '2026-02-10 09:00:00'),
(8, '郎朗钢琴独奏音乐会', 6, 2, '', '', '国际钢琴大师郎朗2026年度钢琴独奏音乐会，聆听指尖上的艺术。', '郎朗', '北京', '国家大剧院音乐厅', '2026-05-10 19:30:00', '2026-05-10 21:30:00', 380.00, 1580.00, 1, 1, 23456, 8901, '2026-02-15 14:00:00'),
(9, '德云社相声专场-杭州站', 7, 7, '', '', '德云社相声专场杭州站，郭德纲、于谦领衔，笑声不断！', '郭德纲,于谦', '杭州', '杭州奥体中心', '2026-05-01 19:00:00', '2026-05-01 21:30:00', 280.00, 880.00, 1, 1, 78901, 25678, '2026-02-20 10:00:00'),
(10, '五月天"人生无限公司"演唱会-深圳站', 1, 5, '', '', '五月天"人生无限公司"巡回演唱会深圳站，青春永不散场！', '五月天', '深圳', '深圳湾体育中心', '2026-05-15 19:00:00', '2026-05-15 22:00:00', 480.00, 1880.00, 1, 1, 123456, 56789, '2026-02-25 09:00:00'),
(11, '国家宝藏特展', 4, 2, '', '', '故宫博物院联合国家博物馆推出"国家宝藏"特展，百件国宝级文物首次公开展出。', '', '北京', '国家大剧院展厅', '2026-04-01 09:00:00', '2026-06-30 17:00:00', 68.00, 128.00, 0, 1, 56789, 23456, '2026-03-01 10:00:00'),
(12, '李荣浩"纵横四海"演唱会-成都站', 1, 6, '', '', '李荣浩"纵横四海"巡回演唱会成都站，用音乐点亮城市夜空。', '李荣浩', '成都', '成都露天音乐公园', '2026-05-20 19:30:00', '2026-05-20 22:00:00', 380.00, 1580.00, 0, 1, 34567, 12345, '2026-03-05 14:00:00');

-- 场次数据
INSERT INTO activity_session (id, activity_id, name, session_date, start_time, end_time, status, create_time) VALUES
(1, 1, 'DAY1', '2026-03-28', '2026-03-28 14:00:00', '2026-03-28 22:00:00', 1, '2026-01-10 09:00:00'),
(2, 1, 'DAY2', '2026-03-29', '2026-03-29 14:00:00', '2026-03-29 22:00:00', 1, '2026-01-10 09:00:00'),
(3, 2, '上海站', '2026-04-15', '2026-04-15 19:30:00', '2026-04-15 22:30:00', 1, '2026-01-15 10:00:00'),
(4, 3, '广州站', '2026-04-20', '2026-04-20 19:30:00', '2026-04-20 22:00:00', 1, '2026-01-20 14:00:00'),
(5, 4, '武汉站第一场', '2026-04-10', '2026-04-10 19:30:00', '2026-04-10 21:30:00', 1, '2026-01-25 09:00:00'),
(6, 4, '武汉站第二场', '2026-04-11', '2026-04-11 19:30:00', '2026-04-11 21:30:00', 1, '2026-01-25 09:00:00'),
(7, 5, '全期票', '2026-03-01', '2026-03-01 09:00:00', '2026-05-31 17:00:00', 1, '2026-02-01 10:00:00'),
(8, 6, '全明星赛', '2026-03-20', '2026-03-20 19:00:00', '2026-03-20 21:30:00', 1, '2026-02-05 11:00:00'),
(9, 7, 'DAY1', '2026-04-05', '2026-04-05 12:00:00', '2026-04-05 22:00:00', 1, '2026-02-10 09:00:00'),
(10, 7, 'DAY2', '2026-04-06', '2026-04-06 12:00:00', '2026-04-06 22:00:00', 1, '2026-02-10 09:00:00'),
(11, 8, '独奏音乐会', '2026-05-10', '2026-05-10 19:30:00', '2026-05-10 21:30:00', 1, '2026-02-15 14:00:00'),
(12, 9, '杭州站', '2026-05-01', '2026-05-01 19:00:00', '2026-05-01 21:30:00', 1, '2026-02-20 10:00:00'),
(13, 10, '深圳站', '2026-05-15', '2026-05-15 19:00:00', '2026-05-15 22:00:00', 1, '2026-02-25 09:00:00'),
(14, 11, '全期票', '2026-04-01', '2026-04-01 09:00:00', '2026-06-30 17:00:00', 1, '2026-03-01 10:00:00'),
(15, 12, '成都站', '2026-05-20', '2026-05-20 19:30:00', '2026-05-20 22:00:00', 1, '2026-03-05 14:00:00');

-- 票档数据
INSERT INTO ticket_type (id, session_id, activity_id, name, price, total_count, remain_count, status, create_time) VALUES
(1, 1, 1, '单日预售票', 399.00, 10000, 3457, 1, '2026-01-10 09:00:00'),
(2, 1, 1, '单日VIP票', 958.00, 2000, 124, 1, '2026-01-10 09:00:00'),
(3, 2, 1, '单日预售票', 399.00, 10000, 2766, 1, '2026-01-10 09:00:00'),
(4, 2, 1, '单日VIP票', 958.00, 2000, 346, 1, '2026-01-10 09:00:00'),
(5, 3, 2, '看台票', 580.00, 8000, 110, 1, '2026-01-15 10:00:00'),
(6, 3, 2, '内场票', 1280.00, 5000, 433, 1, '2026-01-15 10:00:00'),
(7, 3, 2, 'VIP票', 2080.00, 2000, 13, 1, '2026-01-15 10:00:00'),
(8, 4, 3, '看台票', 480.00, 5000, 1544, 1, '2026-01-20 14:00:00'),
(9, 4, 3, '内场票', 980.00, 3000, 655, 1, '2026-01-20 14:00:00'),
(10, 4, 3, 'VIP票', 1680.00, 1000, 124, 1, '2026-01-20 14:00:00'),
(11, 5, 4, '普通票', 180.00, 800, 146, 1, '2026-01-25 09:00:00'),
(12, 5, 4, '贵宾票', 480.00, 200, 22, 1, '2026-01-25 09:00:00'),
(13, 5, 4, 'VIP票', 680.00, 100, 11, 1, '2026-01-25 09:00:00'),
(14, 6, 4, '普通票', 180.00, 800, 368, 1, '2026-01-25 09:00:00'),
(15, 6, 4, '贵宾票', 480.00, 200, 77, 1, '2026-01-25 09:00:00'),
(16, 7, 5, '单人票', 98.00, 5000, 2655, 1, '2026-02-01 10:00:00'),
(17, 7, 5, '双人票', 198.00, 2000, 766, 1, '2026-02-01 10:00:00'),
(18, 8, 6, '看台票', 280.00, 10000, 2346, 1, '2026-02-05 11:00:00'),
(19, 8, 6, '内场票', 680.00, 5000, 1544, 1, '2026-02-05 11:00:00'),
(20, 8, 6, 'VIP票', 1280.00, 2000, 433, 1, '2026-02-05 11:00:00'),
(21, 9, 7, '单日预售票', 320.00, 15000, 5124, 1, '2026-02-10 09:00:00'),
(22, 9, 7, '单日VIP票', 680.00, 5000, 1544, 1, '2026-02-10 09:00:00'),
(23, 10, 7, '单日预售票', 320.00, 15000, 6235, 1, '2026-02-10 09:00:00'),
(24, 10, 7, '单日VIP票', 680.00, 5000, 2655, 1, '2026-02-10 09:00:00'),
(25, 11, 8, '普通票', 380.00, 1000, 433, 1, '2026-02-15 14:00:00'),
(26, 11, 8, '贵宾票', 880.00, 500, 155, 1, '2026-02-15 14:00:00'),
(27, 11, 8, 'VIP票', 1580.00, 200, 22, 1, '2026-02-15 14:00:00'),
(28, 12, 9, '普通票', 280.00, 3000, 655, 1, '2026-02-20 10:00:00'),
(29, 12, 9, '贵宾票', 580.00, 1500, 266, 1, '2026-02-20 10:00:00'),
(30, 12, 9, 'VIP票', 880.00, 500, 44, 1, '2026-02-20 10:00:00'),
(31, 13, 10, '看台票', 480.00, 10000, 1235, 1, '2026-02-25 09:00:00'),
(32, 13, 10, '内场票', 1080.00, 5000, 679, 1, '2026-02-25 09:00:00'),
(33, 13, 10, 'VIP票', 1880.00, 2000, 124, 1, '2026-02-25 09:00:00'),
(34, 14, 11, '普通票', 68.00, 3000, 1766, 1, '2026-03-01 10:00:00'),
(35, 14, 11, '学生票', 48.00, 2000, 1013, 1, '2026-03-01 10:00:00'),
(36, 14, 11, 'VIP票', 128.00, 500, 155, 1, '2026-03-01 10:00:00'),
(37, 15, 12, '普通票', 380.00, 15000, 8457, 1, '2026-03-05 14:00:00'),
(38, 15, 12, 'VIP票', 1580.00, 3000, 655, 1, '2026-03-05 14:00:00');

-- 订单数据
INSERT INTO ticket_order (id, order_no, user_id, activity_id, session_id, ticket_type_id, quantity, unit_price, total_amount, status, contact_name, contact_phone, seat_info, pay_time, verify_time, refund_time, remark, create_time) VALUES
(1, 'TP202601100001', 1, 1, 1, 1, 2, 399.00, 798.00, 1, '张三', '13900000001', '', '2026-01-10 10:05:00', NULL, NULL, '', '2026-01-10 10:00:00'),
(2, 'TP202601100002', 2, 1, 1, 2, 1, 958.00, 958.00, 1, '李四', '13900000002', '', '2026-01-10 11:15:00', NULL, NULL, '', '2026-01-10 11:10:00'),
(3, 'TP202601150001', 3, 2, 3, 5, 2, 580.00, 1160.00, 1, '王五', '13900000003', '', '2026-01-15 14:20:00', NULL, NULL, '', '2026-01-15 14:15:00'),
(4, 'TP202601150002', 4, 2, 3, 7, 1, 2080.00, 2080.00, 2, '赵六', '13900000004', '', '2026-01-15 15:30:00', '2026-04-15 19:00:00', NULL, '', '2026-01-15 15:25:00'),
(5, 'TP202601200001', 5, 3, 4, 8, 3, 480.00, 1440.00, 1, '钱七', '13900000005', '', '2026-01-20 16:00:00', NULL, NULL, '', '2026-01-20 15:55:00'),
(6, 'TP202601250001', 1, 4, 5, 11, 2, 180.00, 360.00, 1, '张三', '13900000001', '', '2026-01-25 10:30:00', NULL, NULL, '', '2026-01-25 10:25:00'),
(7, 'TP202601250002', 6, 4, 5, 13, 1, 680.00, 680.00, 3, '孙八', '13900000006', '', '2026-01-25 11:00:00', NULL, '2026-02-01 09:00:00', '个人原因退票', '2026-01-25 10:55:00'),
(8, 'TP202602010001', 7, 5, 7, 16, 2, 98.00, 196.00, 1, '周九', '13900000007', '', '2026-02-01 14:00:00', NULL, NULL, '', '2026-02-01 13:55:00'),
(9, 'TP202602050001', 8, 6, 8, 18, 2, 280.00, 560.00, 1, '吴十', '13900000008', '', '2026-02-05 15:30:00', NULL, NULL, '', '2026-02-05 15:25:00'),
(10, 'TP202602050002', 9, 6, 8, 20, 1, 1280.00, 1280.00, 1, '郑十一', '13900000009', '', '2026-02-05 16:00:00', NULL, NULL, '', '2026-02-05 15:55:00'),
(11, 'TP202602100001', 10, 7, 9, 21, 2, 320.00, 640.00, 1, '冯十二', '13900000010', '', '2026-02-10 10:00:00', NULL, NULL, '', '2026-02-10 09:55:00'),
(12, 'TP202602100002', 1, 7, 10, 24, 1, 680.00, 680.00, 4, '张三', '13900000001', '', NULL, NULL, NULL, '超时未支付', '2026-02-10 11:30:00'),
(13, 'TP202602150001', 2, 8, 11, 25, 2, 380.00, 760.00, 1, '李四', '13900000002', '', '2026-02-15 16:00:00', NULL, NULL, '', '2026-02-15 15:55:00'),
(14, 'TP202602200001', 3, 9, 12, 28, 3, 280.00, 840.00, 1, '王五', '13900000003', '', '2026-02-20 11:00:00', NULL, NULL, '', '2026-02-20 10:55:00'),
(15, 'TP202602200002', 4, 9, 12, 30, 1, 880.00, 880.00, 0, '赵六', '13900000004', '', NULL, NULL, NULL, '', '2026-02-20 14:00:00'),
(16, 'TP202602250001', 5, 10, 13, 31, 2, 480.00, 960.00, 1, '钱七', '13900000005', '', '2026-02-25 10:00:00', NULL, NULL, '', '2026-02-25 09:55:00'),
(17, 'TP202602250002', 6, 10, 13, 33, 1, 1880.00, 1880.00, 1, '孙八', '13900000006', '', '2026-02-25 11:00:00', NULL, NULL, '', '2026-02-25 10:55:00'),
(18, 'TP202603010001', 7, 11, 14, 34, 2, 68.00, 136.00, 1, '周九', '13900000007', '', '2026-03-01 11:00:00', NULL, NULL, '', '2026-03-01 10:55:00'),
(19, 'TP202603050001', 8, 12, 15, 37, 2, 380.00, 760.00, 1, '吴十', '13900000008', '', '2026-03-05 15:00:00', NULL, NULL, '', '2026-03-05 14:55:00'),
(20, 'TP202603050002', 9, 12, 15, 38, 1, 1580.00, 1580.00, 1, '郑十一', '13900000009', '', '2026-03-05 16:00:00', NULL, NULL, '', '2026-03-05 15:55:00'),
(21, 'TP202603080001', 10, 1, 2, 3, 2, 399.00, 798.00, 1, '冯十二', '13900000010', '', '2026-03-08 09:00:00', NULL, NULL, '', '2026-03-08 08:55:00'),
(22, 'TP202603080002', 1, 2, 3, 6, 1, 1280.00, 1280.00, 1, '张三', '13900000001', '', '2026-03-08 10:00:00', NULL, NULL, '', '2026-03-08 09:55:00'),
(23, 'TP202603100001', 2, 3, 4, 9, 2, 980.00, 1960.00, 1, '李四', '13900000002', '', '2026-03-10 14:00:00', NULL, NULL, '', '2026-03-10 13:55:00'),
(24, 'TP202603100002', 3, 5, 7, 17, 1, 198.00, 198.00, 1, '王五', '13900000003', '', '2026-03-10 15:00:00', NULL, NULL, '', '2026-03-10 14:55:00'),
(25, 'TP202603120001', 4, 8, 11, 27, 1, 1580.00, 1580.00, 0, '赵六', '13900000004', '', NULL, NULL, NULL, '', '2026-03-12 10:00:00');

-- 想看数据
INSERT INTO user_want (user_id, activity_id, create_time) VALUES
(1, 1, '2026-01-08 10:00:00'), (1, 2, '2026-01-12 14:00:00'), (1, 10, '2026-02-20 09:00:00'),
(2, 2, '2026-01-10 11:00:00'), (2, 3, '2026-01-18 16:00:00'), (2, 8, '2026-02-12 10:00:00'),
(3, 1, '2026-01-09 08:00:00'), (3, 9, '2026-02-15 13:00:00'), (3, 12, '2026-03-02 09:00:00'),
(4, 2, '2026-01-14 15:00:00'), (4, 4, '2026-01-22 10:00:00'), (4, 7, '2026-02-08 14:00:00'),
(5, 3, '2026-01-19 11:00:00'), (5, 6, '2026-02-03 16:00:00'), (5, 10, '2026-02-22 09:00:00'),
(6, 1, '2026-01-11 09:00:00'), (6, 5, '2026-01-30 14:00:00'), (6, 11, '2026-02-28 10:00:00'),
(7, 4, '2026-01-24 10:00:00'), (7, 7, '2026-02-09 11:00:00'), (7, 9, '2026-02-18 15:00:00'),
(8, 5, '2026-01-28 13:00:00'), (8, 6, '2026-02-04 09:00:00'), (8, 12, '2026-03-04 11:00:00'),
(9, 6, '2026-02-02 10:00:00'), (9, 10, '2026-02-24 14:00:00'), (9, 11, '2026-03-01 09:00:00'),
(10, 7, '2026-02-08 16:00:00'), (10, 8, '2026-02-14 10:00:00'), (10, 12, '2026-03-06 13:00:00');

-- 评价数据
INSERT INTO review (id, user_id, activity_id, order_id, content, rating, images, status, create_time) VALUES
(1, 1, 1, 1, '马栏山音乐节太棒了！现场氛围超级好，音乐节的舞台设计很震撼，期待明年再来！', 5, '', 1, '2026-03-29 23:00:00'),
(2, 2, 1, 2, '音乐节体验很好，就是人太多了，排队时间有点长。VIP区域体验还不错。', 4, '', 1, '2026-03-30 10:00:00'),
(3, 7, 5, 8, '印象派大师展非常值得一看，画作保存完好，展览布置很有艺术感。', 5, '', 1, '2026-03-15 14:00:00'),
(4, 8, 6, 9, 'CBA全明星赛很精彩，球员们都很卖力，现场气氛热烈！', 5, '', 1, '2026-03-21 10:00:00'),
(5, 9, 6, 10, '比赛很精彩，但座位有点远，看不太清楚。下次要买更好的票。', 3, '', 1, '2026-03-21 11:00:00');

-- 收货地址
INSERT INTO user_address (user_id, contact_name, phone, province, city, district, detail, is_default, create_time) VALUES
(1, '张三', '13900000001', '湖南省', '长沙市', '岳麓区', '麓山南路xxx号', 1, '2026-01-05 09:00:00'),
(1, '张三', '13900000001', '湖南省', '长沙市', '天心区', '芙蓉路xxx号', 0, '2026-01-10 10:00:00'),
(2, '李四', '13900000002', '上海市', '上海市', '浦东新区', '世纪大道xxx号', 1, '2026-01-08 15:00:00'),
(3, '王五', '13900000003', '北京市', '北京市', '朝阳区', '建国路xxx号', 1, '2026-01-12 11:00:00'),
(4, '赵六', '13900000004', '广东省', '广州市', '天河区', '天河路xxx号', 1, '2026-01-15 17:00:00'),
(5, '钱七', '13900000005', '四川省', '成都市', '武侯区', '科华北路xxx号', 1, '2026-01-20 09:30:00');

-- 意见反馈
INSERT INTO feedback (user_id, content, images, contact, reply, status, create_time) VALUES
(1, '建议增加更多支付方式，比如银行卡支付', '', '13900000001', '感谢您的建议，我们会考虑增加更多支付方式。', 1, '2026-02-01 10:00:00'),
(3, '希望能增加活动提醒功能，在活动开始前提醒我', '', '13900000003', '', 0, '2026-02-15 14:00:00'),
(5, '退票流程有点复杂，希望能简化一下', '', '13900000005', '感谢反馈，我们正在优化退票流程。', 1, '2026-03-01 09:00:00'),
(7, '小程序加载速度有时候比较慢，希望能优化', '', '13900000007', '', 0, '2026-03-10 16:00:00');

-- 轮播图
INSERT INTO banner (title, image, link_type, link_id, sort_order, status, create_time) VALUES
('2026马栏山音乐节', '', 1, 1, 1, 1, '2026-01-10 09:00:00'),
('周杰伦演唱会上海站', '', 1, 2, 2, 1, '2026-01-15 10:00:00'),
('印象派大师真迹展', '', 1, 5, 3, 1, '2026-02-01 10:00:00'),
('CBA全明星赛', '', 1, 6, 4, 1, '2026-02-05 11:00:00'),
('成都草莓音乐节', '', 1, 7, 5, 1, '2026-02-10 09:00:00');

-- 热搜词
INSERT INTO hot_search (keyword, search_count, sort_order, status, create_time) VALUES
('周杰伦', 156789, 1, 1, '2026-01-15 10:00:00'),
('马栏山音乐节', 89234, 2, 1, '2026-01-10 09:00:00'),
('五月天', 78901, 3, 1, '2026-02-25 09:00:00'),
('德云社', 67890, 4, 1, '2026-02-20 10:00:00'),
('薛之谦', 56789, 5, 1, '2026-01-20 14:00:00'),
('草莓音乐节', 45678, 6, 1, '2026-02-10 09:00:00'),
('郎朗', 34567, 7, 1, '2026-02-15 14:00:00'),
('开心麻花', 23456, 8, 1, '2026-01-25 09:00:00'),
('李荣浩', 12345, 9, 1, '2026-03-05 14:00:00'),
('CBA全明星', 9876, 10, 1, '2026-02-05 11:00:00');
