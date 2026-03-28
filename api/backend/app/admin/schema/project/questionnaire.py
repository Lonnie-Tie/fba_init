from datetime import datetime
from typing import Any

from pydantic import ConfigDict, Field

from backend.common.schema import SchemaBase


class CreateCopyrightQuestionnaireParam(SchemaBase):
    """创建问卷"""

    type: int = Field(description='类型（1调研 2访谈 3测评）')
    title: str = Field(description='标题')
    schema_payload: dict[str, Any] | list[Any] | None = Field(None, description='表单 JSON')
    sort: int = Field(0, description='排序')
    material_url: str | None = Field(None, description='素材 URL')
    prompt_text: str | None = Field(None, description='提示词占位')


class UpdateCopyrightQuestionnaireParam(SchemaBase):
    """更新问卷"""

    type: int = Field(description='类型')
    title: str = Field(description='标题')
    schema_payload: dict[str, Any] | list[Any] | None = Field(None, description='表单 JSON')
    sort: int = Field(0, description='排序')
    material_url: str | None = Field(None, description='素材 URL')
    prompt_text: str | None = Field(None, description='提示词占位')


class GetCopyrightQuestionnaireDetail(SchemaBase):
    """问卷详情"""

    model_config = ConfigDict(from_attributes=True)

    id: int
    training_id: int
    type: int
    title: str
    schema_payload: dict[str, Any] | list[Any] | None
    publish_status: int
    sort: int
    material_url: str | None
    prompt_text: str | None
    created_time: datetime
    updated_time: datetime | None
