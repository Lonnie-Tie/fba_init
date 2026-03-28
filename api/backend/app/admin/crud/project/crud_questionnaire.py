from sqlalchemy import Select, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy_crud_plus import CRUDPlus

from backend.app.admin.model.project import CopyrightQuestionnaire


class CRUDCopyrightQuestionnaire(CRUDPlus[CopyrightQuestionnaire]):
    async def get(self, db: AsyncSession, pk: int) -> CopyrightQuestionnaire | None:
        return await self.select_model(db, pk)

    def build_list_select(self, training_id: int, q_type: int | None) -> Select:
        stmt = select(self.model).where(self.model.training_id == training_id)
        if q_type is not None:
            stmt = stmt.where(self.model.type == q_type)
        return stmt.order_by(self.model.sort.asc(), self.model.id.asc())


copyright_questionnaire_dao = CRUDCopyrightQuestionnaire(CopyrightQuestionnaire)
