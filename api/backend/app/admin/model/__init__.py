"""Admin ORM 模型包；``model.system`` 为系统域，``model.project`` 为项目域。"""

from backend.app.admin.model.project import (
    CopyrightProjectHomework,
    CopyrightProjectStudent,
    CopyrightQuestionnaire,
    CopyrightStudentHomeworkSubmission,
    CopyrightStudentQuestionnaireFill,
    CopyrightTrainingProject,
)
from backend.app.admin.model.system import (
    DataRule,
    DataScope,
    Dept,
    LoginLog,
    Menu,
    OperaLog,
    Role,
    User,
    UserPasswordHistory,
    data_scope_rule,
    role_data_scope,
    role_menu,
    user_role,
)

__all__ = [
    'CopyrightProjectHomework',
    'CopyrightProjectStudent',
    'CopyrightQuestionnaire',
    'CopyrightStudentHomeworkSubmission',
    'CopyrightStudentQuestionnaireFill',
    'CopyrightTrainingProject',
    'DataRule',
    'DataScope',
    'Dept',
    'LoginLog',
    'Menu',
    'OperaLog',
    'Role',
    'User',
    'UserPasswordHistory',
    'data_scope_rule',
    'role_data_scope',
    'role_menu',
    'user_role',
]
