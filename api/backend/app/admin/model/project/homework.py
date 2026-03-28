"""项目作业与提交"""

from datetime import datetime

import sqlalchemy as sa

from sqlalchemy.orm import Mapped, mapped_column

from backend.common.model import Base, TenantMixin, TimeZone, UniversalText, id_key
from backend.utils.timezone import timezone


class CopyrightProjectHomework(Base, TenantMixin):
    """培训项目作业定义"""

    __tablename__ = 'fba_copyright_project_homework'

    id: Mapped[id_key] = mapped_column(init=False)
    training_id: Mapped[int] = mapped_column(sa.BigInteger, index=True, comment='培训项目 ID')
    title: Mapped[str] = mapped_column(sa.String(256), comment='作业标题')
    description: Mapped[str | None] = mapped_column(UniversalText, default=None, comment='说明')
    sort: Mapped[int] = mapped_column(default=0, comment='排序')


class CopyrightStudentHomeworkSubmission(Base, TenantMixin):
    """学员作业提交"""

    __tablename__ = 'fba_copyright_student_homework_submission'

    id: Mapped[id_key] = mapped_column(init=False)
    homework_id: Mapped[int] = mapped_column(sa.BigInteger, index=True, comment='作业 ID')
    project_student_id: Mapped[int] = mapped_column(sa.BigInteger, index=True, comment='项目学员 ID')
    submitted_at: Mapped[datetime] = mapped_column(
        TimeZone,
        default_factory=timezone.now,
        comment='提交时间',
    )
    payload: Mapped[dict | list | None] = mapped_column(sa.JSON, default=None, comment='提交内容 JSON')
