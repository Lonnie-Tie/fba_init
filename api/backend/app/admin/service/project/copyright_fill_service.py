from __future__ import annotations

from typing import Any

from sqlalchemy.ext.asyncio import AsyncSession

from backend.app.admin.crud.project.crud_fill import copyright_fill_dao
from backend.app.admin.schema.project.fill import GetCopyrightFillDetail
from backend.common.pagination import paging_data


class CopyrightFillService:
    """学员填写记录（只读）"""

    @staticmethod
    async def get_list(
        *,
        db: AsyncSession,
        training_id: int | None,
        questionnaire_id: int | None,
        project_student_id: int | None,
    ) -> dict[str, Any]:
        stmt = copyright_fill_dao.build_list_select(training_id, questionnaire_id, project_student_id)
        data = await paging_data(db, stmt)
        data['items'] = [GetCopyrightFillDetail.model_validate(x).model_dump() for x in data['items']]
        return data


copyright_fill_service = CopyrightFillService()
