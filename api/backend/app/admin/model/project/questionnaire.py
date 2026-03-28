"""项目问卷（调研/访谈/测评）"""

import sqlalchemy as sa

from sqlalchemy.orm import Mapped, mapped_column

from backend.common.model import Base, TenantMixin, UniversalText, id_key


class CopyrightQuestionnaire(Base, TenantMixin):
    """培训项目问卷"""

    __tablename__ = 'fba_copyright_questionnaire'

    id: Mapped[id_key] = mapped_column(init=False)
    training_id: Mapped[int] = mapped_column(sa.BigInteger, index=True, comment='培训项目 ID')
    type: Mapped[int] = mapped_column(sa.SmallInteger, comment='类型（1调研 2访谈 3测评）')
    title: Mapped[str] = mapped_column(sa.String(256), comment='标题')
    schema_payload: Mapped[dict | list | None] = mapped_column(sa.JSON, default=None, comment='表单/配置 JSON')
    publish_status: Mapped[int] = mapped_column(default=0, comment='发布状态（0未发布 1已发布）')
    sort: Mapped[int] = mapped_column(default=0, comment='排序')
    material_url: Mapped[str | None] = mapped_column(sa.String(512), default=None, comment='基础素材 URL 占位')
    prompt_text: Mapped[str | None] = mapped_column(UniversalText, default=None, comment='优化提示词占位')
