from datetime import datetime

from pydantic import ConfigDict, Field

from backend.common.schema import SchemaBase


class CreateCopyrightHomeworkParam(SchemaBase):
    """创建作业"""

    title: str = Field(description='标题')
    description: str | None = Field(None, description='说明')
    sort: int = Field(0, description='排序')


class UpdateCopyrightHomeworkParam(SchemaBase):
    """更新作业"""

    title: str = Field(description='标题')
    description: str | None = Field(None, description='说明')
    sort: int = Field(0, description='排序')


class GetCopyrightHomeworkDetail(SchemaBase):
    """作业详情"""

    model_config = ConfigDict(from_attributes=True)

    id: int
    training_id: int
    title: str
    description: str | None
    sort: int
    created_time: datetime
    updated_time: datetime | None


class GetCopyrightHomeworkSubmissionDetail(SchemaBase):
    """作业提交记录"""

    model_config = ConfigDict(from_attributes=True)

    id: int
    homework_id: int
    project_student_id: int
    payload: dict | list | None
    submitted_at: datetime
