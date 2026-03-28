-- =============================================================================
-- 版权培训课程：仅 DDL 建表（与 sys_menu 初始化、业务数据脚本分离）
-- 数据库：PostgreSQL
-- 说明：
--   1. 主键默认使用 BIGSERIAL（自增）；若 DATABASE_PK_MODE=snowflake，请改为 BIGINT NOT NULL PRIMARY KEY，
--      去掉序列/默认值，由应用写入 id。
--   2. 执行前请设置 search_path 或给表名加 schema 前缀（如 fba.xxx）。
-- =============================================================================

-- -----------------------------------------------------------------------------
-- 1. 培训项目主表
-- -----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS fba_copyright_training_project (
    id BIGSERIAL PRIMARY KEY,
    customer_project VARCHAR(256) NOT NULL,
    project_no VARCHAR(64) NOT NULL,
    creator_id BIGINT NOT NULL,
    publish_status INTEGER NOT NULL DEFAULT 0,
    close_status INTEGER NOT NULL DEFAULT 0,
    deadline DATE NULL,
    h5_entry_url VARCHAR(512) NULL,
    qrcode_url VARCHAR(512) NULL,
    persona_agent_key VARCHAR(128) NULL,
    remark TEXT NULL,
    tenant_id BIGINT NOT NULL DEFAULT 0,
    created_time TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_time TIMESTAMPTZ NULL,
    CONSTRAINT uq_fba_copyright_training_project_no UNIQUE (project_no)
);

CREATE INDEX IF NOT EXISTS ix_fba_copyright_training_project_no ON fba_copyright_training_project (project_no);
CREATE INDEX IF NOT EXISTS ix_fba_copyright_training_project_tenant_id ON fba_copyright_training_project (tenant_id);

COMMENT ON TABLE fba_copyright_training_project IS '版权培训课程项目';
COMMENT ON COLUMN fba_copyright_training_project.publish_status IS '0未发布 1已发布';
COMMENT ON COLUMN fba_copyright_training_project.close_status IS '0未结项 1已结项';

-- -----------------------------------------------------------------------------
-- 2. 项目学员
-- -----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS fba_copyright_project_student (
    id BIGSERIAL PRIMARY KEY,
    training_id BIGINT NOT NULL,
    student_no VARCHAR(64) NOT NULL,
    name VARCHAR(64) NOT NULL,
    tenant_id BIGINT NOT NULL DEFAULT 0,
    created_time TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_time TIMESTAMPTZ NULL,
    CONSTRAINT uq_fba_copyright_student_no_per_project UNIQUE (training_id, student_no)
);

CREATE INDEX IF NOT EXISTS ix_fba_copyright_project_student_training_id ON fba_copyright_project_student (training_id);
CREATE INDEX IF NOT EXISTS ix_fba_copyright_project_student_tenant_id ON fba_copyright_project_student (tenant_id);

COMMENT ON TABLE fba_copyright_project_student IS '培训项目学员';

-- -----------------------------------------------------------------------------
-- 3. 问卷
-- -----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS fba_copyright_questionnaire (
    id BIGSERIAL PRIMARY KEY,
    training_id BIGINT NOT NULL,
    type SMALLINT NOT NULL,
    title VARCHAR(256) NOT NULL,
    schema_payload JSONB NULL,
    publish_status INTEGER NOT NULL DEFAULT 0,
    sort INTEGER NOT NULL DEFAULT 0,
    material_url VARCHAR(512) NULL,
    prompt_text TEXT NULL,
    tenant_id BIGINT NOT NULL DEFAULT 0,
    created_time TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_time TIMESTAMPTZ NULL
);

CREATE INDEX IF NOT EXISTS ix_fba_copyright_questionnaire_training_id ON fba_copyright_questionnaire (training_id);
CREATE INDEX IF NOT EXISTS ix_fba_copyright_questionnaire_tenant_id ON fba_copyright_questionnaire (tenant_id);

COMMENT ON TABLE fba_copyright_questionnaire IS '培训项目问卷';
COMMENT ON COLUMN fba_copyright_questionnaire.type IS '1调研 2访谈 3测评';

-- -----------------------------------------------------------------------------
-- 4. 作业定义
-- -----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS fba_copyright_project_homework (
    id BIGSERIAL PRIMARY KEY,
    training_id BIGINT NOT NULL,
    title VARCHAR(256) NOT NULL,
    description TEXT NULL,
    sort INTEGER NOT NULL DEFAULT 0,
    tenant_id BIGINT NOT NULL DEFAULT 0,
    created_time TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_time TIMESTAMPTZ NULL
);

CREATE INDEX IF NOT EXISTS ix_fba_copyright_project_homework_training_id ON fba_copyright_project_homework (training_id);
CREATE INDEX IF NOT EXISTS ix_fba_copyright_project_homework_tenant_id ON fba_copyright_project_homework (tenant_id);

COMMENT ON TABLE fba_copyright_project_homework IS '培训项目作业';

-- -----------------------------------------------------------------------------
-- 5. 学员问卷填写
-- -----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS fba_copyright_student_questionnaire_fill (
    id BIGSERIAL PRIMARY KEY,
    training_id BIGINT NOT NULL,
    questionnaire_id BIGINT NOT NULL,
    project_student_id BIGINT NOT NULL,
    submitted_at TIMESTAMPTZ NOT NULL,
    answers JSONB NULL,
    tenant_id BIGINT NOT NULL DEFAULT 0,
    created_time TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_time TIMESTAMPTZ NULL
);

CREATE INDEX IF NOT EXISTS ix_fba_copyright_fill_training_id ON fba_copyright_student_questionnaire_fill (training_id);
CREATE INDEX IF NOT EXISTS ix_fba_copyright_fill_tenant_id ON fba_copyright_student_questionnaire_fill (tenant_id);
CREATE INDEX IF NOT EXISTS ix_fba_copyright_fill_questionnaire_id ON fba_copyright_student_questionnaire_fill (questionnaire_id);
CREATE INDEX IF NOT EXISTS ix_fba_copyright_fill_project_student_id ON fba_copyright_student_questionnaire_fill (project_student_id);

COMMENT ON TABLE fba_copyright_student_questionnaire_fill IS '学员问卷填写';

-- -----------------------------------------------------------------------------
-- 6. 学员作业提交
-- -----------------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS fba_copyright_student_homework_submission (
    id BIGSERIAL PRIMARY KEY,
    homework_id BIGINT NOT NULL,
    project_student_id BIGINT NOT NULL,
    submitted_at TIMESTAMPTZ NOT NULL,
    payload JSONB NULL,
    tenant_id BIGINT NOT NULL DEFAULT 0,
    created_time TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_time TIMESTAMPTZ NULL
);

CREATE INDEX IF NOT EXISTS ix_fba_copyright_hw_sub_homework_id ON fba_copyright_student_homework_submission (homework_id);
CREATE INDEX IF NOT EXISTS ix_fba_copyright_hw_sub_tenant_id ON fba_copyright_student_homework_submission (tenant_id);
CREATE INDEX IF NOT EXISTS ix_fba_copyright_hw_sub_project_student_id ON fba_copyright_student_homework_submission (project_student_id);

COMMENT ON TABLE fba_copyright_student_homework_submission IS '学员作业提交';
