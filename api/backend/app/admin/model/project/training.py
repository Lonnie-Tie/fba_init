"""版权培训项目主表"""

from datetime import date, datetime

import sqlalchemy as sa

from sqlalchemy.orm import Mapped, mapped_column

from backend.common.model import Base, TenantMixin, TimeZone, UniversalText, id_key


class CopyrightTrainingProject(Base, TenantMixin):
    """版权培训课程项目"""

    __tablename__ = 'fba_copyright_training_project'
    __table_args__ = (
        sa.UniqueConstraint('project_no', name='uq_fba_copyright_training_project_no'),
    )

    id: Mapped[id_key] = mapped_column(init=False)
    customer_project: Mapped[str] = mapped_column(sa.String(256), comment='客户项目')
    project_no: Mapped[str] = mapped_column(sa.String(64), index=True, comment='项目编号')
    creator_id: Mapped[int] = mapped_column(sa.BigInteger, comment='创建人用户 ID')
    publish_status: Mapped[int] = mapped_column(default=0, comment='发布状态（0未发布 1已发布）')
    close_status: Mapped[int] = mapped_column(default=0, comment='结项状态（0未结项 1已结项）')
    deadline: Mapped[date | None] = mapped_column(sa.Date(), default=None, comment='截止日期')
    h5_entry_url: Mapped[str | None] = mapped_column(sa.String(512), default=None, comment='H5 入口地址')
    qrcode_url: Mapped[str | None] = mapped_column(sa.String(512), default=None, comment='二维码图片地址（可选）')
    persona_agent_key: Mapped[str | None] = mapped_column(sa.String(128), default=None, comment='客群画像 Agent 占位')
    remark: Mapped[str | None] = mapped_column(UniversalText, default=None, comment='备注')
