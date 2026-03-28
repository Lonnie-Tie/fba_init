"""项目域 ORM（版权培训课程）"""

from backend.app.admin.model.project.fill import CopyrightStudentQuestionnaireFill
from backend.app.admin.model.project.homework import CopyrightProjectHomework, CopyrightStudentHomeworkSubmission
from backend.app.admin.model.project.questionnaire import CopyrightQuestionnaire
from backend.app.admin.model.project.student import CopyrightProjectStudent
from backend.app.admin.model.project.training import CopyrightTrainingProject

__all__ = [
    'CopyrightProjectHomework',
    'CopyrightProjectStudent',
    'CopyrightQuestionnaire',
    'CopyrightStudentHomeworkSubmission',
    'CopyrightStudentQuestionnaireFill',
    'CopyrightTrainingProject',
]
