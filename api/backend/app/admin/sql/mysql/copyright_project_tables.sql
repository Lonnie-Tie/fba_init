-- =============================================================================
-- 版权培训课程：仅 DDL 建表（与 sys_menu 初始化、业务数据脚本分离）
-- 数据库：MySQL 8+（需支持 JSON）
-- 说明：
--   1. 主键默认按「自增 BIGINT」书写；若 .env 中 DATABASE_PK_MODE=snowflake，请去掉 AUTO_INCREMENT，
--      由应用层写入 id（与 ORM id_key 行为一致）。
--   2. 执行前请确认库名/字符集；可按需在表名前加库名前缀。
-- =============================================================================

SET NAMES utf8mb4;

-- -----------------------------------------------------------------------------
-- 1. 培训项目主表
-- -----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS fba_copyright_training_project (
    id BIGINT NOT NULL AUTO_INCREMENT COMMENT '主键 ID',
    customer_project VARCHAR(256) NOT NULL COMMENT '客户项目',
    project_no VARCHAR(64) NOT NULL COMMENT '项目编号',
    creator_id BIGINT NOT NULL COMMENT '创建人用户 ID',
    publish_status INT NOT NULL DEFAULT 0 COMMENT '发布状态（0未发布 1已发布）',
    close_status INT NOT NULL DEFAULT 0 COMMENT '结项状态（0未结项 1已结项）',
    deadline DATE NULL COMMENT '截止日期',
    h5_entry_url VARCHAR(512) NULL COMMENT 'H5 入口地址',
    qrcode_url VARCHAR(512) NULL COMMENT '二维码图片地址（可选）',
    persona_agent_key VARCHAR(128) NULL COMMENT '客群画像 Agent 占位',
    remark LONGTEXT NULL COMMENT '备注',
    tenant_id BIGINT NOT NULL DEFAULT 0 COMMENT '租户 ID',
    created_time DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6) COMMENT '创建时间',
    updated_time DATETIME(6) NULL DEFAULT NULL ON UPDATE CURRENT_TIMESTAMP(6) COMMENT '更新时间',
    PRIMARY KEY (id),
    UNIQUE KEY uq_fba_copyright_training_project_no (project_no),
    KEY ix_fba_copyright_training_project_no (project_no),
    KEY ix_fba_copyright_training_project_tenant_id (tenant_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='版权培训课程项目';

-- -----------------------------------------------------------------------------
-- 2. 项目学员（学号在同一 training_id 下唯一）
-- -----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS fba_copyright_project_student (
    id BIGINT NOT NULL AUTO_INCREMENT COMMENT '主键 ID',
    training_id BIGINT NOT NULL COMMENT '培训项目 ID',
    student_no VARCHAR(64) NOT NULL COMMENT '学号',
    name VARCHAR(64) NOT NULL COMMENT '姓名',
    tenant_id BIGINT NOT NULL DEFAULT 0 COMMENT '租户 ID',
    created_time DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6) COMMENT '创建时间',
    updated_time DATETIME(6) NULL DEFAULT NULL ON UPDATE CURRENT_TIMESTAMP(6) COMMENT '更新时间',
    PRIMARY KEY (id),
    UNIQUE KEY uq_fba_copyright_student_no_per_project (training_id, student_no),
    KEY ix_fba_copyright_project_student_training_id (training_id),
    KEY ix_fba_copyright_project_student_tenant_id (tenant_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='培训项目学员';

-- -----------------------------------------------------------------------------
-- 3. 问卷（调研/访谈/测评）
-- -----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS fba_copyright_questionnaire (
    id BIGINT NOT NULL AUTO_INCREMENT COMMENT '主键 ID',
    training_id BIGINT NOT NULL COMMENT '培训项目 ID',
    type SMALLINT NOT NULL COMMENT '类型（1调研 2访谈 3测评）',
    title VARCHAR(256) NOT NULL COMMENT '标题',
    schema_payload JSON NULL COMMENT '表单/配置 JSON',
    publish_status INT NOT NULL DEFAULT 0 COMMENT '发布状态（0未发布 1已发布）',
    sort INT NOT NULL DEFAULT 0 COMMENT '排序',
    material_url VARCHAR(512) NULL COMMENT '基础素材 URL 占位',
    prompt_text LONGTEXT NULL COMMENT '优化提示词占位',
    tenant_id BIGINT NOT NULL DEFAULT 0 COMMENT '租户 ID',
    created_time DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6) COMMENT '创建时间',
    updated_time DATETIME(6) NULL DEFAULT NULL ON UPDATE CURRENT_TIMESTAMP(6) COMMENT '更新时间',
    PRIMARY KEY (id),
    KEY ix_fba_copyright_questionnaire_training_id (training_id),
    KEY ix_fba_copyright_questionnaire_tenant_id (tenant_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='培训项目问卷';

-- -----------------------------------------------------------------------------
-- 4. 作业定义
-- -----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS fba_copyright_project_homework (
    id BIGINT NOT NULL AUTO_INCREMENT COMMENT '主键 ID',
    training_id BIGINT NOT NULL COMMENT '培训项目 ID',
    title VARCHAR(256) NOT NULL COMMENT '作业标题',
    description LONGTEXT NULL COMMENT '说明',
    sort INT NOT NULL DEFAULT 0 COMMENT '排序',
    tenant_id BIGINT NOT NULL DEFAULT 0 COMMENT '租户 ID',
    created_time DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6) COMMENT '创建时间',
    updated_time DATETIME(6) NULL DEFAULT NULL ON UPDATE CURRENT_TIMESTAMP(6) COMMENT '更新时间',
    PRIMARY KEY (id),
    KEY ix_fba_copyright_project_homework_training_id (training_id),
    KEY ix_fba_copyright_project_homework_tenant_id (tenant_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='培训项目作业';

-- -----------------------------------------------------------------------------
-- 5. 学员问卷填写记录
-- -----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS fba_copyright_student_questionnaire_fill (
    id BIGINT NOT NULL AUTO_INCREMENT COMMENT '主键 ID',
    training_id BIGINT NOT NULL COMMENT '培训项目 ID',
    questionnaire_id BIGINT NOT NULL COMMENT '问卷 ID',
    project_student_id BIGINT NOT NULL COMMENT '项目学员 ID',
    submitted_at DATETIME(6) NOT NULL COMMENT '提交时间',
    answers JSON NULL COMMENT '填写内容 JSON',
    tenant_id BIGINT NOT NULL DEFAULT 0 COMMENT '租户 ID',
    created_time DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6) COMMENT '创建时间',
    updated_time DATETIME(6) NULL DEFAULT NULL ON UPDATE CURRENT_TIMESTAMP(6) COMMENT '更新时间',
    PRIMARY KEY (id),
    KEY ix_fba_copyright_fill_training_id (training_id),
    KEY ix_fba_copyright_fill_questionnaire_id (questionnaire_id),
    KEY ix_fba_copyright_fill_project_student_id (project_student_id),
    KEY ix_fba_copyright_fill_tenant_id (tenant_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='学员问卷填写';

-- -----------------------------------------------------------------------------
-- 6. 学员作业提交
-- -----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS fba_copyright_student_homework_submission (
    id BIGINT NOT NULL AUTO_INCREMENT COMMENT '主键 ID',
    homework_id BIGINT NOT NULL COMMENT '作业 ID',
    project_student_id BIGINT NOT NULL COMMENT '项目学员 ID',
    submitted_at DATETIME(6) NOT NULL COMMENT '提交时间',
    payload JSON NULL COMMENT '提交内容 JSON',
    tenant_id BIGINT NOT NULL DEFAULT 0 COMMENT '租户 ID',
    created_time DATETIME(6) NOT NULL DEFAULT CURRENT_TIMESTAMP(6) COMMENT '创建时间',
    updated_time DATETIME(6) NULL DEFAULT NULL ON UPDATE CURRENT_TIMESTAMP(6) COMMENT '更新时间',
    PRIMARY KEY (id),
    KEY ix_fba_copyright_hw_sub_homework_id (homework_id),
    KEY ix_fba_copyright_hw_sub_project_student_id (project_student_id),
    KEY ix_fba_copyright_hw_sub_tenant_id (tenant_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='学员作业提交';
