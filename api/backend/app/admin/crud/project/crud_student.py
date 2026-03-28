from sqlalchemy import Select, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy_crud_plus import CRUDPlus

from backend.app.admin.model.project import CopyrightProjectStudent


class CRUDCopyrightStudent(CRUDPlus[CopyrightProjectStudent]):
    async def get(self, db: AsyncSession, pk: int) -> CopyrightProjectStudent | None:
        return await self.select_model(db, pk)

    async def get_by_training_and_no(
        self, db: AsyncSession, training_id: int, student_no: str
    ) -> CopyrightProjectStudent | None:
        return await self.select_model_by_column(db, training_id=training_id, student_no=student_no)

    def build_list_select(self, training_id: int, student_no: str | None, name: str | None) -> Select:
        stmt = select(self.model).where(self.model.training_id == training_id)
        if student_no:
            stmt = stmt.where(self.model.student_no.contains(student_no))
        if name:
            stmt = stmt.where(self.model.name.contains(name))
        return stmt.order_by(self.model.id.desc())


copyright_student_dao = CRUDCopyrightStudent(CopyrightProjectStudent)
