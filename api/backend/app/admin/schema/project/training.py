from datetime import date, datetime

from pydantic import ConfigDict, Field

from backend.common.schema import SchemaBase


class CreateCopyrightTrainingParam(SchemaBase):
    """创建培训项目"""

    customer_project: str = Field(description='客户项目')
    deadline: date | None = Field(None, description='截止日期')
    persona_agent_key: str | None = Field(None, description='客群画像 Agent 占位')
    remark: str | None = Field(None, description='备注')


class UpdateCopyrightTrainingParam(SchemaBase):
    """更新培训项目"""

    customer_project: str = Field(description='客户项目')
    deadline: date | None = Field(None, description='截止日期')
    persona_agent_key: str | None = Field(None, description='客群画像 Agent 占位')
    remark: str | None = Field(None, description='备注')


class GetCopyrightTrainingDetail(SchemaBase):
    """培训项目详情"""

    model_config = ConfigDict(from_attributes=True)

    id: int
    customer_project: str
    project_no: str
    creator_id: int
    creator_name: str | None = Field(None, description='创建人用户名（列表接口填充）')
    publish_status: int
    close_status: int
    deadline: date | None
    h5_entry_url: str | None
    qrcode_url: str | None
    persona_agent_key: str | None
    remark: str | None
    created_time: datetime
    updated_time: datetime | None
