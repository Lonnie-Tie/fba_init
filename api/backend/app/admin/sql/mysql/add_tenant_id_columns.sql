-- =============================================================================
-- 为已存在的核心表补加 tenant_id 列（MySQL）
-- 租户插件启用前必须执行，否则 ORM 模型与数据库不一致。
-- 若为全新库，可直接依赖 ORM 的 create_all() 建表。
-- =============================================================================

-- sys_dept
ALTER TABLE sys_dept
    ADD COLUMN IF NOT EXISTS tenant_id BIGINT NOT NULL DEFAULT 0 COMMENT '租户 ID',
    ADD INDEX ix_sys_dept_tenant_id (tenant_id);

-- sys_role
ALTER TABLE sys_role
    ADD COLUMN IF NOT EXISTS tenant_id BIGINT NOT NULL DEFAULT 0 COMMENT '租户 ID',
    ADD INDEX ix_sys_role_tenant_id (tenant_id);

-- sys_role: name 改为租户内唯一（原全局唯一会导致不同租户无法创建同名角色）
ALTER TABLE sys_role DROP INDEX `name`;
ALTER TABLE sys_role ADD UNIQUE INDEX uq_sys_role_name_tenant (name, tenant_id);

-- sys_user
ALTER TABLE sys_user
    ADD COLUMN IF NOT EXISTS tenant_id BIGINT NOT NULL DEFAULT 0 COMMENT '租户 ID',
    ADD INDEX ix_sys_user_tenant_id (tenant_id);

-- sys_login_log
ALTER TABLE sys_login_log
    ADD COLUMN IF NOT EXISTS tenant_id BIGINT NOT NULL DEFAULT 0 COMMENT '租户 ID',
    ADD INDEX ix_sys_login_log_tenant_id (tenant_id);

-- sys_opera_log
ALTER TABLE sys_opera_log
    ADD COLUMN IF NOT EXISTS tenant_id BIGINT NOT NULL DEFAULT 0 COMMENT '租户 ID',
    ADD INDEX ix_sys_opera_log_tenant_id (tenant_id);

-- sys_user_password_history
ALTER TABLE sys_user_password_history
    ADD COLUMN IF NOT EXISTS tenant_id BIGINT NOT NULL DEFAULT 0 COMMENT '租户 ID',
    ADD INDEX ix_sys_user_password_history_tenant_id (tenant_id);

-- sys_user_role (M2M)
ALTER TABLE sys_user_role
    ADD COLUMN IF NOT EXISTS tenant_id BIGINT NOT NULL DEFAULT 0 COMMENT '租户ID',
    ADD INDEX ix_sys_user_role_tenant_id (tenant_id);

-- sys_role_menu (M2M)
ALTER TABLE sys_role_menu
    ADD COLUMN IF NOT EXISTS tenant_id BIGINT NOT NULL DEFAULT 0 COMMENT '租户ID',
    ADD INDEX ix_sys_role_menu_tenant_id (tenant_id);

-- sys_role_data_scope (M2M)
ALTER TABLE sys_role_data_scope
    ADD COLUMN IF NOT EXISTS tenant_id BIGINT NOT NULL DEFAULT 0 COMMENT '租户 ID',
    ADD INDEX ix_sys_role_data_scope_tenant_id (tenant_id);

-- sys_notice
ALTER TABLE sys_notice
    ADD COLUMN IF NOT EXISTS tenant_id BIGINT NOT NULL DEFAULT 0 COMMENT '租户 ID',
    ADD INDEX ix_sys_notice_tenant_id (tenant_id);
