from __future__ import annotations

from typing import Any

from sqlalchemy import delete, select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.app.admin.crud.project.crud_homework import copyright_homework_dao, copyright_homework_submission_dao
from backend.app.admin.model.project import CopyrightProjectHomework, CopyrightStudentHomeworkSubmission
from backend.app.admin.schema.project.homework import (
    CreateCopyrightHomeworkParam,
    GetCopyrightHomeworkDetail,
    GetCopyrightHomeworkSubmissionDetail,
    UpdateCopyrightHomeworkParam,
)
from backend.app.admin.service.project.copyright_training_service import copyright_training_service
from backend.common.exception import errors
from backend.common.pagination import paging_data


class CopyrightHomeworkService:
    """项目作业"""

    @staticmethod
    async def get(*, db: AsyncSession, pk: int) -> CopyrightProjectHomework:
        row = await copyright_homework_dao.get(db, pk)
        if not row:
            raise errors.NotFoundError(msg='作业不存在')
        return row

    @staticmethod
    async def get_list(*, db: AsyncSession, training_id: int) -> dict[str, Any]:
        await copyright_training_service.get(db=db, pk=training_id)
        stmt = copyright_homework_dao.build_list_select(training_id)
        data = await paging_data(db, stmt)
        data['items'] = [GetCopyrightHomeworkDetail.model_validate(x).model_dump() for x in data['items']]
        return data

    @staticmethod
    async def create(*, db: AsyncSession, training_id: int, obj: CreateCopyrightHomeworkParam) -> None:
        await copyright_training_service.get(db=db, pk=training_id)
        db.add(
            CopyrightProjectHomework(
                training_id=training_id,
                title=obj.title,
                description=obj.description,
                sort=obj.sort,
            ),
        )

    @staticmethod
    async def update(*, db: AsyncSession, pk: int, obj: UpdateCopyrightHomeworkParam) -> int:
        await CopyrightHomeworkService.get(db=db, pk=pk)
        return await copyright_homework_dao.update_model(db, pk, obj)

    @staticmethod
    async def delete(*, db: AsyncSession, pk: int) -> int:
        await CopyrightHomeworkService.get(db=db, pk=pk)
        await db.execute(
            delete(CopyrightStudentHomeworkSubmission).where(CopyrightStudentHomeworkSubmission.homework_id == pk),
        )
        return await copyright_homework_dao.delete_model(db, pk)

    @staticmethod
    async def list_submissions(
        *,
        db: AsyncSession,
        homework_id: int | None,
        training_id: int | None,
    ) -> dict[str, Any]:
        if homework_id is None and training_id is None:
            stmt = select(CopyrightStudentHomeworkSubmission).where(CopyrightStudentHomeworkSubmission.id == -1)
        else:
            stmt = copyright_homework_submission_dao.build_list_select(homework_id, training_id)
        data = await paging_data(db, stmt)
        data['items'] = [
            GetCopyrightHomeworkSubmissionDetail.model_validate(x).model_dump() for x in data['items']
        ]
        return data


copyright_homework_service = CopyrightHomeworkService()
