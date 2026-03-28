"""学员问卷填写记录"""

from datetime import datetime

import sqlalchemy as sa

from sqlalchemy.orm import Mapped, mapped_column

from backend.common.model import Base, TenantMixin, TimeZone, id_key
from backend.utils.timezone import timezone


class CopyrightStudentQuestionnaireFill(Base, TenantMixin):
    """学员问卷填写"""

    __tablename__ = 'fba_copyright_student_questionnaire_fill'

    id: Mapped[id_key] = mapped_column(init=False)
    training_id: Mapped[int] = mapped_column(sa.BigInteger, index=True, comment='培训项目 ID')
    questionnaire_id: Mapped[int] = mapped_column(sa.BigInteger, index=True, comment='问卷 ID')
    project_student_id: Mapped[int] = mapped_column(sa.BigInteger, index=True, comment='项目学员 ID')
    submitted_at: Mapped[datetime] = mapped_column(
        TimeZone,
        default_factory=timezone.now,
        comment='提交时间',
    )
    answers: Mapped[dict | list | None] = mapped_column(sa.JSON, default=None, comment='填写内容 JSON')
