from sqlalchemy import Select, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy_crud_plus import CRUDPlus

from backend.app.admin.model.project import CopyrightStudentQuestionnaireFill


class CRUDCopyrightFill(CRUDPlus[CopyrightStudentQuestionnaireFill]):
    async def get(self, db: AsyncSession, pk: int) -> CopyrightStudentQuestionnaireFill | None:
        return await self.select_model(db, pk)

    def build_list_select(
        self,
        training_id: int | None,
        questionnaire_id: int | None,
        project_student_id: int | None,
    ) -> Select:
        stmt = select(self.model)
        if training_id is not None:
            stmt = stmt.where(self.model.training_id == training_id)
        if questionnaire_id is not None:
            stmt = stmt.where(self.model.questionnaire_id == questionnaire_id)
        if project_student_id is not None:
            stmt = stmt.where(self.model.project_student_id == project_student_id)
        return stmt.order_by(self.model.submitted_at.desc())


copyright_fill_dao = CRUDCopyrightFill(CopyrightStudentQuestionnaireFill)
