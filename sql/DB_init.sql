CREATE DATABASE IF NOT EXISTS pdf_view_tools
    DEFAULT CHARSET=utf8mb4
    DEFAULT COLLATE utf8mb4_unicode_ci;

USE pdf_view_tools;
DROP TABLE IF EXISTS user_select;
CREATE TABLE IF NOT EXISTS user_select(
    pk_id BINARY(16) NOT NULL PRIMARY KEY,
    name VARCHAR(20) NOT NULL,
    uk_user_id CHAR(18) NOT NULL COLLATE utf8mb4_bin UNIQUE COMMENT '身份证',
    uk_mobile_phone_number VARCHAR(11) NOT NULL UNIQUE COMMENT '手机号',
    salary_id INT UNSIGNED NOT NULL COMMENT '薪资id',
    address_id INT UNSIGNED NOT NULL COMMENT '地址id',
    position_id INT UNSIGNED NOT NULL COMMENT '职位id',
    gmt_create DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    gmt_modified DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE utf8mb4_unicode_ci COMMENT '用户表';

CREATE INDEX idx_user_select_name ON user_select(name);

DROP TABLE IF EXISTS user_salary_select;
CREATE TABLE IF NOT EXISTS user_salary_select(
    pk_salary_id INT UNSIGNED NOT NULL PRIMARY KEY AUTO_INCREMENT,
    salary INT UNSIGNED NOT NULL COMMENT '薪资(月)',
    gmt_create DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    gmt_modified DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE utf8mb4_unicode_ci COMMENT '薪资表';

DROP TABLE IF EXISTS user_address_select;
CREATE TABLE IF NOT EXISTS user_address_select(
    pk_address_id INT UNSIGNED NOT NULL PRIMARY KEY AUTO_INCREMENT,
    address VARCHAR(25) COMMENT '地址',
    gmt_create DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    gmt_modified DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE utf8mb4_unicode_ci COMMENT '地址表';

DROP TABLE IF EXISTS user_position_select;
CREATE TABLE IF NOT EXISTS user_position_select(
    pk_position_id INT UNSIGNED NOT NULL PRIMARY KEY AUTO_INCREMENT,
    uk_position VARCHAR(8) NOT NULL UNIQUE COMMENT '职位',
    gmt_create DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    gmt_modified DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE utf8mb4_unicode_ci COMMENT '职位表';

DROP TABLE IF EXISTS history_pdf_show;
CREATE TABLE IF NOT EXISTS history_pdf_show(
    pk_history_id INT UNSIGNED NOT NULL PRIMARY KEY AUTO_INCREMENT,
    user_id BINARY(16) NOT NULL,
    gmt_create DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '查看时间'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE utf8mb4_unicode_ci COMMENT '查看历史文件表';

DROP TABLE IF EXISTS user_file_select;
CREATE TABLE IF NOT EXISTS user_file_select(
    pk_user_id BINARY(16) NOT NULL PRIMARY KEY,
    show_file_path VARCHAR(125) NOT NULL COMMENT '文件地址',
    show_file_name VARCHAR(50) NOT NULL COMMENT '文件名称',
    gmt_create DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE utf8mb4_unicode_ci COMMENT '文件表';

CREATE INDEX idx_user_file_select_name_path ON
    user_file_select(show_file_name, show_file_path);


# SHOW INDEX FROM history_pdf_show;


# 开始慢查询
SET @@global.slow_query_log=1;
SET @@long_query_time=2;


# 测试数据
# INSERT INTO history_pdf_show(user_id)
# VALUES (0x178f832238144f08908275d932a71c4),
#        (0x96e91f9782c44352b4786d3c567a029),
#        (0x178f832238144f08908275d932a71c4),
#        (0xc0d571e218ab40419bc29ef6817d07d),
#        (0xd1267f50987e451892031e85ac3059b);
#
# INSERT INTO user_file_select(pk_user_id, show_file_path, show_file_name)
# values (0x178f832238144f08908275d932a71c4, './DB/USER', 'USER1'),
#        (0x96e91f9782c44352b4786d3c567a029, './DB/ROOT', 'USER2'),
#        (0xc0d571e218ab40419bc29ef6817d07d, './DB/ADMIN', 'USER3'),
#        (0x4f8295a7266b4113a08c77e1952c603, './', 'USER4');

# SELECT u.name,
#        h.pk_history_id,
#        f.show_file_path,
#        f.show_file_name,
#        h.gmt_create
# FROM  history_pdf_show AS h
#     LEFT JOIN user_file_select AS f ON h.user_id = f.pk_user_id
#     LEFT JOIN user_select as u ON f.pk_user_id = u.pk_id
# ORDER BY h.pk_history_id;


# 创建视图
CREATE OR REPLACE VIEW pdf_file_history_show AS
    SELECT u.name,
           h.pk_history_id,
           f.show_file_path,
           f.show_file_name,
           h.gmt_create
    FROM  history_pdf_show AS h
        LEFT JOIN user_file_select AS f ON h.user_id = f.pk_user_id
        LEFT JOIN user_select as u ON f.pk_user_id = u.pk_id
    ORDER BY h.pk_history_id;

SELECT * FROM pdf_file_history_show;
