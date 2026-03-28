from datetime import datetime
from typing import Any

from pydantic import ConfigDict, Field

from backend.common.schema import SchemaBase


class CreateCopyrightStudentParam(SchemaBase):
    """新增项目学员"""

    student_no: str = Field(description='学号')
    name: str = Field(description='姓名')


class UpdateCopyrightStudentParam(SchemaBase):
    """更新项目学员"""

    student_no: str = Field(description='学号')
    name: str = Field(description='姓名')


class GetCopyrightStudentDetail(SchemaBase):
    """项目学员详情"""

    model_config = ConfigDict(from_attributes=True)

    id: int
    training_id: int
    student_no: str
    name: str
    created_time: datetime
    updated_time: datetime | None


class ImportCopyrightStudentRow(SchemaBase):
    """导入单行"""

    student_no: str
    name: str


class ImportCopyrightStudentResult(SchemaBase):
    """导入结果"""

    success_count: int
    fail_count: int
    errors: list[str] = Field(default_factory=list)
