from datetime import date, datetime

from sqlalchemy import Select, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy_crud_plus import CRUDPlus

from backend.app.admin.model.project import CopyrightTrainingProject


class CRUDCopyrightTraining(CRUDPlus[CopyrightTrainingProject]):
    """培训项目 CRUD"""

    async def get(self, db: AsyncSession, pk: int) -> CopyrightTrainingProject | None:
        return await self.select_model(db, pk)

    def build_list_select(
        self,
        customer_project: str | None,
        project_no: str | None,
        deadline_start: date | None,
        deadline_end: date | None,
        created_start: datetime | None,
        created_end: datetime | None,
        publish_status: int | None,
        close_status: int | None,
    ) -> Select:
        stmt = select(self.model)
        if customer_project:
            stmt = stmt.where(self.model.customer_project.contains(customer_project))
        if project_no:
            stmt = stmt.where(self.model.project_no.contains(project_no))
        if deadline_start is not None:
            stmt = stmt.where(self.model.deadline >= deadline_start)
        if deadline_end is not None:
            stmt = stmt.where(self.model.deadline <= deadline_end)
        if created_start is not None:
            stmt = stmt.where(self.model.created_time >= created_start)
        if created_end is not None:
            stmt = stmt.where(self.model.created_time <= created_end)
        if publish_status is not None:
            stmt = stmt.where(self.model.publish_status == publish_status)
        if close_status is not None:
            stmt = stmt.where(self.model.close_status == close_status)
        return stmt.order_by(self.model.id.desc())


copyright_training_dao = CRUDCopyrightTraining(CopyrightTrainingProject)
