-- 版权培训课程：菜单与按钮权限（MySQL）
-- 建表 DDL 见同目录 copyright_project_tables.sql（先执行建表，再执行本文件）。
-- 执行前请确认与现有 sys_menu 无 path/name 冲突；父级目录可按需调整 parent_id。

INSERT INTO sys_menu (title, name, path, sort, icon, type, component, perms, status, display, cache, link, remark, parent_id, created_time, updated_time)
VALUES
('版权项目', 'CopyrightProject', '/project', 50, 'mdi:book-education-outline', 0, NULL, NULL, 1, 1, 1, '', NULL, NULL, NOW(), NULL);

SET @copyright_dir_id = LAST_INSERT_ID();

INSERT INTO sys_menu (title, name, path, sort, icon, type, component, perms, status, display, cache, link, remark, parent_id, created_time, updated_time)
VALUES
('培训项目', 'CopyrightTrainingList', '/project/training/list', 1, NULL, 1, '/project/training/list/index', NULL, 1, 1, 1, '', NULL, @copyright_dir_id, NOW(), NULL);

SET @training_list_id = LAST_INSERT_ID();

INSERT INTO sys_menu (title, name, path, sort, icon, type, component, perms, status, display, cache, link, remark, parent_id, created_time, updated_time)
VALUES
('新增项目', 'CopyrightTrainingForm', '/project/training/form', 2, NULL, 1, '/project/training/form/index', NULL, 1, 0, 1, '', NULL, @copyright_dir_id, NOW(), NULL);

SET @training_form_id = LAST_INSERT_ID();

INSERT INTO sys_menu (title, name, path, sort, icon, type, component, perms, status, display, cache, link, remark, parent_id, created_time, updated_time)
VALUES
('新增', 'CopyrightProjectAdd', NULL, 1, NULL, 2, NULL, 'copyright:project:add', 1, 0, 1, '', NULL, @training_list_id, NOW(), NULL),
('编辑', 'CopyrightProjectEdit', NULL, 2, NULL, 2, NULL, 'copyright:project:edit', 1, 0, 1, '', NULL, @training_list_id, NOW(), NULL),
('删除', 'CopyrightProjectDel', NULL, 3, NULL, 2, NULL, 'copyright:project:del', 1, 0, 1, '', NULL, @training_list_id, NOW(), NULL),
('上架', 'CopyrightProjectPublish', NULL, 4, NULL, 2, NULL, 'copyright:project:publish', 1, 0, 1, '', NULL, @training_list_id, NOW(), NULL),
('下架', 'CopyrightProjectUnpublish', NULL, 5, NULL, 2, NULL, 'copyright:project:unpublish', 1, 0, 1, '', NULL, @training_list_id, NOW(), NULL),
('结项', 'CopyrightProjectClose', NULL, 6, NULL, 2, NULL, 'copyright:project:close', 1, 0, 1, '', NULL, @training_list_id, NOW(), NULL);

INSERT INTO sys_menu (title, name, path, sort, icon, type, component, perms, status, display, cache, link, remark, parent_id, created_time, updated_time)
VALUES
('学员-新增', 'CopyrightStudentAdd', NULL, 1, NULL, 2, NULL, 'copyright:student:add', 1, 0, 1, '', NULL, @training_form_id, NOW(), NULL),
('学员-编辑', 'CopyrightStudentEdit', NULL, 2, NULL, 2, NULL, 'copyright:student:edit', 1, 0, 1, '', NULL, @training_form_id, NOW(), NULL),
('学员-删除', 'CopyrightStudentDel', NULL, 3, NULL, 2, NULL, 'copyright:student:del', 1, 0, 1, '', NULL, @training_form_id, NOW(), NULL),
('学员-导入', 'CopyrightStudentImport', NULL, 4, NULL, 2, NULL, 'copyright:student:import', 1, 0, 1, '', NULL, @training_form_id, NOW(), NULL),
('问卷-新增', 'CopyrightQAdd', NULL, 5, NULL, 2, NULL, 'copyright:questionnaire:add', 1, 0, 1, '', NULL, @training_form_id, NOW(), NULL),
('问卷-编辑', 'CopyrightQEdit', NULL, 6, NULL, 2, NULL, 'copyright:questionnaire:edit', 1, 0, 1, '', NULL, @training_form_id, NOW(), NULL),
('问卷-删除', 'CopyrightQDel', NULL, 7, NULL, 2, NULL, 'copyright:questionnaire:del', 1, 0, 1, '', NULL, @training_form_id, NOW(), NULL),
('问卷-发布', 'CopyrightQPublish', NULL, 8, NULL, 2, NULL, 'copyright:questionnaire:publish', 1, 0, 1, '', NULL, @training_form_id, NOW(), NULL),
('问卷-撤回', 'CopyrightQUnpublish', NULL, 9, NULL, 2, NULL, 'copyright:questionnaire:unpublish', 1, 0, 1, '', NULL, @training_form_id, NOW(), NULL),
('填写记录', 'CopyrightFillQuery', NULL, 10, NULL, 2, NULL, 'copyright:fill:query', 1, 0, 1, '', NULL, @training_form_id, NOW(), NULL),
('作业-新增', 'CopyrightHwAdd', NULL, 11, NULL, 2, NULL, 'copyright:homework:add', 1, 0, 1, '', NULL, @training_form_id, NOW(), NULL),
('作业-编辑', 'CopyrightHwEdit', NULL, 12, NULL, 2, NULL, 'copyright:homework:edit', 1, 0, 1, '', NULL, @training_form_id, NOW(), NULL),
('作业-删除', 'CopyrightHwDel', NULL, 13, NULL, 2, NULL, 'copyright:homework:del', 1, 0, 1, '', NULL, @training_form_id, NOW(), NULL),
('作业提交查询', 'CopyrightSubmissionQuery', NULL, 14, NULL, 2, NULL, 'copyright:submission:query', 1, 0, 1, '', NULL, @training_form_id, NOW(), NULL);

-- 将上述菜单 ID 绑定到管理员角色（role_id=1 为常见超级管理员，请按环境调整）
-- INSERT INTO sys_role_menu (role_id, menu_id) SELECT 1, id FROM sys_menu WHERE name LIKE 'Copyright%';
