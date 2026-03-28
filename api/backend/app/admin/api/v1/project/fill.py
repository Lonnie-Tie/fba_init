from typing import Annotated

from fastapi import APIRouter, Depends, Query

from backend.app.admin.schema.project.fill import GetCopyrightFillDetail
from backend.app.admin.service.project.copyright_fill_service import copyright_fill_service
from backend.common.pagination import DependsPagination, PageData
from backend.common.response.response_schema import ResponseSchemaModel, response_base
from backend.common.security.jwt import DependsJwtAuth
from backend.common.security.permission import RequestPermission
from backend.common.security.rbac import DependsRBAC
from backend.database.db import CurrentSession

router = APIRouter(prefix='/questionnaire-fills', tags=['版权学员填写'])


@router.get(
    '',
    summary='分页学员填写记录（只读）',
    dependencies=[
        DependsJwtAuth,
        DependsPagination,
        Depends(RequestPermission('copyright:fill:query')),
        DependsRBAC,
    ],
)
async def list_fills(
    db: CurrentSession,
    training_id: Annotated[int | None, Query(description='培训项目 ID')] = None,
    questionnaire_id: Annotated[int | None, Query(description='问卷 ID')] = None,
    project_student_id: Annotated[int | None, Query(description='项目学员 ID')] = None,
) -> ResponseSchemaModel[PageData[GetCopyrightFillDetail]]:
    data = await copyright_fill_service.get_list(
        db=db,
        training_id=training_id,
        questionnaire_id=questionnaire_id,
        project_student_id=project_student_id,
    )
    return response_base.success(data=data)
