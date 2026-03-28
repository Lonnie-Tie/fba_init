from __future__ import annotations

from typing import Any

from sqlalchemy.ext.asyncio import AsyncSession

from backend.app.admin.crud.project.crud_questionnaire import copyright_questionnaire_dao
from backend.app.admin.model.project import CopyrightQuestionnaire
from backend.app.admin.schema.project.questionnaire import (
    CreateCopyrightQuestionnaireParam,
    GetCopyrightQuestionnaireDetail,
    UpdateCopyrightQuestionnaireParam,
)
from backend.app.admin.service.project.copyright_training_service import copyright_training_service
from backend.common.exception import errors
from backend.common.pagination import paging_data


class CopyrightQuestionnaireService:
    """项目问卷"""

    @staticmethod
    async def get(*, db: AsyncSession, pk: int) -> CopyrightQuestionnaire:
        row = await copyright_questionnaire_dao.get(db, pk)
        if not row:
            raise errors.NotFoundError(msg='问卷不存在')
        return row

    @staticmethod
    async def get_list(*, db: AsyncSession, training_id: int, q_type: int | None) -> dict[str, Any]:
        await copyright_training_service.get(db=db, pk=training_id)
        stmt = copyright_questionnaire_dao.build_list_select(training_id, q_type)
        data = await paging_data(db, stmt)
        data['items'] = [GetCopyrightQuestionnaireDetail.model_validate(x).model_dump() for x in data['items']]
        return data

    @staticmethod
    async def create(*, db: AsyncSession, training_id: int, obj: CreateCopyrightQuestionnaireParam) -> None:
        await copyright_training_service.get(db=db, pk=training_id)
        row = CopyrightQuestionnaire(
            training_id=training_id,
            type=obj.type,
            title=obj.title,
            schema_payload=obj.schema_payload,
            publish_status=0,
            sort=obj.sort,
            material_url=obj.material_url,
            prompt_text=obj.prompt_text,
        )
        db.add(row)

    @staticmethod
    async def update(*, db: AsyncSession, pk: int, obj: UpdateCopyrightQuestionnaireParam) -> int:
        await CopyrightQuestionnaireService.get(db=db, pk=pk)
        return await copyright_questionnaire_dao.update_model(db, pk, obj)

    @staticmethod
    async def delete(*, db: AsyncSession, pk: int) -> int:
        await CopyrightQuestionnaireService.get(db=db, pk=pk)
        return await copyright_questionnaire_dao.delete_model(db, pk)

    @staticmethod
    async def publish(*, db: AsyncSession, pk: int) -> None:
        row = await CopyrightQuestionnaireService.get(db=db, pk=pk)
        row.publish_status = 1

    @staticmethod
    async def unpublish(*, db: AsyncSession, pk: int) -> None:
        row = await CopyrightQuestionnaireService.get(db=db, pk=pk)
        row.publish_status = 0


copyright_questionnaire_service = CopyrightQuestionnaireService()
