-- 租户插件：菜单与按钮权限（MySQL）
-- 与主库初始化分离，按需单独执行；须已存在租户相关表（见 plugin/tenant/sql）。
-- 前端 web-antdv-next 的 pageMap 中插件页路径为 src/plugins/...，故 component 须为：
--   /plugins/tenant/views/list/index、/plugins/tenant/views/package/index（勿写 /tenant/list/index）。
-- 执行前请确认与现有 sys_menu 无 path/name 冲突。

INSERT INTO sys_menu (title, name, path, sort, icon, type, component, perms, status, display, cache, link, remark, parent_id, created_time, updated_time)
VALUES
('租户管理', 'TenantManagement', '/tenant', 99, 'icon-park-outline:peoples', 0, NULL, NULL, 1, 1, 1, '', NULL, NULL, NOW(), NULL);

SET @tenant_dir_id = LAST_INSERT_ID();

INSERT INTO sys_menu (title, name, path, sort, icon, type, component, perms, status, display, cache, link, remark, parent_id, created_time, updated_time)
VALUES
('租户管理', 'TenantList', '/tenant/list', 1, NULL, 1, '/plugins/tenant/views/list/index', NULL, 1, 1, 1, '', NULL, @tenant_dir_id, NOW(), NULL);

SET @tenant_list_menu_id = LAST_INSERT_ID();

INSERT INTO sys_menu (title, name, path, sort, icon, type, component, perms, status, display, cache, link, remark, parent_id, created_time, updated_time)
VALUES
('套餐管理', 'TenantPackage', '/tenant/package', 2, NULL, 1, '/plugins/tenant/views/package/index', NULL, 1, 1, 1, '', NULL, @tenant_dir_id, NOW(), NULL);

SET @tenant_package_menu_id = LAST_INSERT_ID();

INSERT INTO sys_menu (title, name, path, sort, icon, type, component, perms, status, display, cache, link, remark, parent_id, created_time, updated_time)
VALUES
('新增', 'AddTenant', NULL, 1, NULL, 2, NULL, 'tenant:management:add', 1, 0, 1, '', NULL, @tenant_list_menu_id, NOW(), NULL),
('编辑', 'EditTenant', NULL, 2, NULL, 2, NULL, 'tenant:management:edit', 1, 0, 1, '', NULL, @tenant_list_menu_id, NOW(), NULL),
('删除', 'DeleteTenant', NULL, 3, NULL, 2, NULL, 'tenant:management:del', 1, 0, 1, '', NULL, @tenant_list_menu_id, NOW(), NULL),
('修改管理员密码', 'ResetTenantAdminPwd', NULL, 4, NULL, 2, NULL, 'tenant:management:pwd', 1, 0, 1, '', NULL, @tenant_list_menu_id, NOW(), NULL);

INSERT INTO sys_menu (title, name, path, sort, icon, type, component, perms, status, display, cache, link, remark, parent_id, created_time, updated_time)
VALUES
('新增', 'AddTenantPackage', NULL, 1, NULL, 2, NULL, 'tenant:package:add', 1, 0, 1, '', NULL, @tenant_package_menu_id, NOW(), NULL),
('编辑', 'EditTenantPackage', NULL, 2, NULL, 2, NULL, 'tenant:package:edit', 1, 0, 1, '', NULL, @tenant_package_menu_id, NOW(), NULL),
('删除', 'DeleteTenantPackage', NULL, 3, NULL, 2, NULL, 'tenant:package:del', 1, 0, 1, '', NULL, @tenant_package_menu_id, NOW(), NULL);

-- 若菜单已存在但点击 404，多半是旧 component 路径错误，可执行下面两行修正后重新登录：
-- UPDATE sys_menu SET component = '/plugins/tenant/views/list/index' WHERE name = 'TenantList';
-- UPDATE sys_menu SET component = '/plugins/tenant/views/package/index' WHERE name = 'TenantPackage';

-- INSERT INTO sys_role_menu (role_id, menu_id) SELECT 1, id FROM sys_menu WHERE name IN ('TenantManagement', 'TenantList', 'TenantPackage', 'AddTenant', 'EditTenant', 'DeleteTenant', 'ResetTenantAdminPwd', 'AddTenantPackage', 'EditTenantPackage', 'DeleteTenantPackage');
