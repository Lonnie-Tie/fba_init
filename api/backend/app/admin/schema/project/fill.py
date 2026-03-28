from datetime import datetime
from typing import Any

from pydantic import ConfigDict, Field

from backend.common.schema import SchemaBase


class GetCopyrightFillDetail(SchemaBase):
    """学员填写记录（管理端只读）"""

    model_config = ConfigDict(from_attributes=True)

    id: int
    training_id: int
    questionnaire_id: int
    project_student_id: int
    answers: dict[str, Any] | list[Any] | None
    submitted_at: datetime
