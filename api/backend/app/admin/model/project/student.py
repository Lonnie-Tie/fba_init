"""项目学员"""

import sqlalchemy as sa

from sqlalchemy.orm import Mapped, mapped_column

from backend.common.model import Base, TenantMixin, id_key


class CopyrightProjectStudent(Base, TenantMixin):
    """培训项目学员（学号在项目内唯一）"""

    __tablename__ = 'fba_copyright_project_student'
    __table_args__ = (
        sa.UniqueConstraint('training_id', 'student_no', name='uq_fba_copyright_student_no_per_project'),
    )

    id: Mapped[id_key] = mapped_column(init=False)
    training_id: Mapped[int] = mapped_column(sa.BigInteger, index=True, comment='培训项目 ID')
    student_no: Mapped[str] = mapped_column(sa.String(64), comment='学号')
    name: Mapped[str] = mapped_column(sa.String(64), comment='姓名')
