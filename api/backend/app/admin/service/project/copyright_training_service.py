from __future__ import annotations

from datetime import date, datetime
from typing import Any

from sqlalchemy import delete, func, select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.app.admin.crud.system.crud_user import user_dao
from backend.app.admin.crud.project.crud_training import copyright_training_dao
from backend.app.admin.model.system import User
from backend.app.admin.model.project import (
    CopyrightProjectHomework,
    CopyrightProjectStudent,
    CopyrightQuestionnaire,
    CopyrightStudentHomeworkSubmission,
    CopyrightStudentQuestionnaireFill,
    CopyrightTrainingProject,
)
from backend.app.admin.schema.project.training import (
    CreateCopyrightTrainingParam,
    GetCopyrightTrainingDetail,
    UpdateCopyrightTrainingParam,
)
from backend.common.exception import errors
from backend.common.pagination import paging_data
from backend.core.conf import settings
from backend.utils.timezone import timezone


class CopyrightTrainingService:
    """版权培训项目"""

    @staticmethod
    async def _next_project_no(db: AsyncSession) -> str:
        prefix = f'PX{timezone.now().strftime("%Y%m%d")}'
        stmt = select(func.count()).select_from(CopyrightTrainingProject).where(
            CopyrightTrainingProject.project_no.like(f'{prefix}%'),
        )
        n = (await db.execute(stmt)).scalar_one()
        return f'{prefix}{int(n) + 1:04d}'

    @staticmethod
    def _build_h5_url(project_no: str) -> str:
        base = (settings.COPYRIGHT_H5_BASE_URL or '').rstrip('/')
        if not base:
            return f'/h5/training/{project_no}'
        return f'{base}?projectNo={project_no}'

    @staticmethod
    async def get(*, db: AsyncSession, pk: int) -> CopyrightTrainingProject:
        row = await copyright_training_dao.get(db, pk)
        if not row:
            raise errors.NotFoundError(msg='培训项目不存在')
        return row

    @staticmethod
    async def get_detail(*, db: AsyncSession, pk: int) -> GetCopyrightTrainingDetail:
        row = await CopyrightTrainingService.get(db=db, pk=pk)
        d = GetCopyrightTrainingDetail.model_validate(row).model_dump()
        u = await user_dao.get(db, row.creator_id)
        d['creator_name'] = u.username if u else None
        return GetCopyrightTrainingDetail(**d)

    @staticmethod
    async def get_list(
        *,
        db: AsyncSession,
        customer_project: str | None,
        project_no: str | None,
        deadline_start: date | None,
        deadline_end: date | None,
        created_start: datetime | None,
        created_end: datetime | None,
        publish_status: int | None,
        close_status: int | None,
    ) -> dict[str, Any]:
        stmt = copyright_training_dao.build_list_select(
            customer_project,
            project_no,
            deadline_start,
            deadline_end,
            created_start,
            created_end,
            publish_status,
            close_status,
        )
        data = await paging_data(db, stmt)
        rows = [GetCopyrightTrainingDetail.model_validate(x).model_dump() for x in data['items']]
        if rows:
            c_ids = {r['creator_id'] for r in rows}
            users = (await db.scalars(select(User).where(User.id.in_(c_ids)))).all()
            u_map = {u.id: u.username for u in users}
            for r in rows:
                r['creator_name'] = u_map.get(r['creator_id'])
        data['items'] = rows
        return data

    @staticmethod
    async def create(*, db: AsyncSession, obj: CreateCopyrightTrainingParam, creator_id: int) -> int:
        project_no = await CopyrightTrainingService._next_project_no(db)
        row = CopyrightTrainingProject(
            customer_project=obj.customer_project,
            project_no=project_no,
            creator_id=creator_id,
            publish_status=0,
            close_status=0,
            deadline=obj.deadline,
            h5_entry_url=None,
            qrcode_url=None,
            persona_agent_key=obj.persona_agent_key,
            remark=obj.remark,
        )
        db.add(row)
        await db.flush()
        return row.id

    @staticmethod
    async def update(*, db: AsyncSession, pk: int, obj: UpdateCopyrightTrainingParam) -> int:
        await CopyrightTrainingService.get(db=db, pk=pk)
        return await copyright_training_dao.update_model(db, pk, obj)

    @staticmethod
    async def delete(*, db: AsyncSession, pk: int) -> int:
        await CopyrightTrainingService.get(db=db, pk=pk)
        hw_ids = (
            await db.scalars(select(CopyrightProjectHomework.id).where(CopyrightProjectHomework.training_id == pk))
        ).all()
        if hw_ids:
            await db.execute(
                delete(CopyrightStudentHomeworkSubmission).where(
                    CopyrightStudentHomeworkSubmission.homework_id.in_(hw_ids),
                ),
            )
        await db.execute(delete(CopyrightProjectHomework).where(CopyrightProjectHomework.training_id == pk))
        await db.execute(
            delete(CopyrightStudentQuestionnaireFill).where(CopyrightStudentQuestionnaireFill.training_id == pk),
        )
        await db.execute(delete(CopyrightQuestionnaire).where(CopyrightQuestionnaire.training_id == pk))
        await db.execute(delete(CopyrightProjectStudent).where(CopyrightProjectStudent.training_id == pk))
        return await copyright_training_dao.delete_model(db, pk)

    @staticmethod
    async def publish(*, db: AsyncSession, pk: int) -> None:
        row = await CopyrightTrainingService.get(db=db, pk=pk)
        if row.publish_status == 1:
            return
        row.publish_status = 1
        row.h5_entry_url = CopyrightTrainingService._build_h5_url(row.project_no)

    @staticmethod
    async def unpublish(*, db: AsyncSession, pk: int) -> None:
        row = await CopyrightTrainingService.get(db=db, pk=pk)
        row.publish_status = 0
        row.h5_entry_url = None
        row.qrcode_url = None

    @staticmethod
    async def close(*, db: AsyncSession, pk: int) -> None:
        row = await CopyrightTrainingService.get(db=db, pk=pk)
        row.close_status = 1


copyright_training_service = CopyrightTrainingService()
