from sqlalchemy import Select, delete, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy_crud_plus import CRUDPlus

from backend.app.admin.model.project import CopyrightProjectHomework, CopyrightStudentHomeworkSubmission


class CRUDCopyrightHomework(CRUDPlus[CopyrightProjectHomework]):
    async def get(self, db: AsyncSession, pk: int) -> CopyrightProjectHomework | None:
        return await self.select_model(db, pk)

    def build_list_select(self, training_id: int) -> Select:
        return (
            select(self.model)
            .where(self.model.training_id == training_id)
            .order_by(self.model.sort.asc(), self.model.id.asc())
        )


class CRUDCopyrightHomeworkSubmission(CRUDPlus[CopyrightStudentHomeworkSubmission]):
    async def get(self, db: AsyncSession, pk: int) -> CopyrightStudentHomeworkSubmission | None:
        return await self.select_model(db, pk)

    def build_list_select(self, homework_id: int | None, training_id: int | None) -> Select:
        stmt = select(self.model)
        if homework_id is not None:
            stmt = stmt.where(self.model.homework_id == homework_id)
        elif training_id is not None:
            stmt = stmt.join(
                CopyrightProjectHomework,
                CopyrightProjectHomework.id == self.model.homework_id,
            ).where(CopyrightProjectHomework.training_id == training_id)
        else:
            stmt = stmt.where(self.model.id == -1)
        return stmt.order_by(self.model.submitted_at.desc())


copyright_homework_dao = CRUDCopyrightHomework(CopyrightProjectHomework)
copyright_homework_submission_dao = CRUDCopyrightHomeworkSubmission(CopyrightStudentHomeworkSubmission)
