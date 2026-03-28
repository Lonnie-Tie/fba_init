-- 租户插件：菜单与按钮权限（PostgreSQL）
-- 与主库初始化分离，按需单独执行；须已存在租户相关表（见 plugin/tenant/sql）。
-- component 须与 web-antdv-next pageMap 一致：/plugins/tenant/views/list|package/index

DO $$
DECLARE
    dir_id BIGINT;
    tenant_menu_id BIGINT;
    package_menu_id BIGINT;
BEGIN
    INSERT INTO sys_menu (title, name, path, sort, icon, type, component, perms, status, display, cache, link, remark, parent_id, created_time, updated_time)
    VALUES ('租户管理', 'TenantManagement', '/tenant', 99, 'icon-park-outline:peoples', 0, NULL, NULL, 1, 1, 1, '', NULL, NULL, NOW(), NULL)
    RETURNING id INTO dir_id;

    INSERT INTO sys_menu (title, name, path, sort, icon, type, component, perms, status, display, cache, link, remark, parent_id, created_time, updated_time)
    VALUES ('租户管理', 'TenantList', '/tenant/list', 1, NULL, 1, '/plugins/tenant/views/list/index', NULL, 1, 1, 1, '', NULL, dir_id, NOW(), NULL)
    RETURNING id INTO tenant_menu_id;

    INSERT INTO sys_menu (title, name, path, sort, icon, type, component, perms, status, display, cache, link, remark, parent_id, created_time, updated_time)
    VALUES ('套餐管理', 'TenantPackage', '/tenant/package', 2, NULL, 1, '/plugins/tenant/views/package/index', NULL, 1, 1, 1, '', NULL, dir_id, NOW(), NULL)
    RETURNING id INTO package_menu_id;

    INSERT INTO sys_menu (title, name, path, sort, icon, type, component, perms, status, display, cache, link, remark, parent_id, created_time, updated_time)
    VALUES
    ('新增', 'AddTenant', NULL, 1, NULL, 2, NULL, 'tenant:management:add', 1, 0, 1, '', NULL, tenant_menu_id, NOW(), NULL),
    ('编辑', 'EditTenant', NULL, 2, NULL, 2, NULL, 'tenant:management:edit', 1, 0, 1, '', NULL, tenant_menu_id, NOW(), NULL),
    ('删除', 'DeleteTenant', NULL, 3, NULL, 2, NULL, 'tenant:management:del', 1, 0, 1, '', NULL, tenant_menu_id, NOW(), NULL),
    ('修改管理员密码', 'ResetTenantAdminPwd', NULL, 4, NULL, 2, NULL, 'tenant:management:pwd', 1, 0, 1, '', NULL, tenant_menu_id, NOW(), NULL);

    INSERT INTO sys_menu (title, name, path, sort, icon, type, component, perms, status, display, cache, link, remark, parent_id, created_time, updated_time)
    VALUES
    ('新增', 'AddTenantPackage', NULL, 1, NULL, 2, NULL, 'tenant:package:add', 1, 0, 1, '', NULL, package_menu_id, NOW(), NULL),
    ('编辑', 'EditTenantPackage', NULL, 2, NULL, 2, NULL, 'tenant:package:edit', 1, 0, 1, '', NULL, package_menu_id, NOW(), NULL),
    ('删除', 'DeleteTenantPackage', NULL, 3, NULL, 2, NULL, 'tenant:package:del', 1, 0, 1, '', NULL, package_menu_id, NOW(), NULL);
END $$;

SELECT setval(pg_get_serial_sequence('sys_menu', 'id'), COALESCE(MAX(id), 0) + 1, true) FROM sys_menu;

-- 若菜单已存在但点击 404，可执行：
-- UPDATE sys_menu SET component = '/plugins/tenant/views/list/index' WHERE name = 'TenantList';
-- UPDATE sys_menu SET component = '/plugins/tenant/views/package/index' WHERE name = 'TenantPackage';
