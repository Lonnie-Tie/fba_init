from typing import Annotated

from fastapi import APIRouter, Depends, Path, Query

from backend.app.admin.schema.project.questionnaire import (
    CreateCopyrightQuestionnaireParam,
    GetCopyrightQuestionnaireDetail,
    UpdateCopyrightQuestionnaireParam,
)
from backend.app.admin.service.project.copyright_questionnaire_service import copyright_questionnaire_service
from backend.common.pagination import DependsPagination, PageData
from backend.common.response.response_schema import ResponseModel, ResponseSchemaModel, response_base
from backend.common.security.jwt import DependsJwtAuth
from backend.common.security.permission import RequestPermission
from backend.common.security.rbac import DependsRBAC
from backend.database.db import CurrentSession, CurrentSessionTransaction

router = APIRouter(prefix='/trainings', tags=['版权培训问卷'])


@router.get(
    '/{training_id}/questionnaires',
    summary='分页问卷',
    dependencies=[DependsJwtAuth, DependsPagination],
)
async def list_questionnaires(
    db: CurrentSession,
    training_id: Annotated[int, Path()],
    q_type: Annotated[int | None, Query(description='1调研2访谈3测评', alias='type')] = None,
) -> ResponseSchemaModel[PageData[GetCopyrightQuestionnaireDetail]]:
    data = await copyright_questionnaire_service.get_list(db=db, training_id=training_id, q_type=q_type)
    return response_base.success(data=data)


@router.post(
    '/{training_id}/questionnaires',
    summary='创建问卷',
    dependencies=[
        Depends(RequestPermission('copyright:questionnaire:add')),
        DependsRBAC,
    ],
)
async def create_questionnaire(
    db: CurrentSessionTransaction,
    training_id: Annotated[int, Path()],
    obj: CreateCopyrightQuestionnaireParam,
) -> ResponseModel:
    await copyright_questionnaire_service.create(db=db, training_id=training_id, obj=obj)
    return response_base.success()


questionnaire_item_router = APIRouter(prefix='/questionnaires', tags=['版权培训问卷'])


@questionnaire_item_router.put(
    '/{pk}',
    summary='更新问卷',
    dependencies=[
        Depends(RequestPermission('copyright:questionnaire:edit')),
        DependsRBAC,
    ],
)
async def update_questionnaire(
    db: CurrentSessionTransaction,
    pk: Annotated[int, Path()],
    obj: UpdateCopyrightQuestionnaireParam,
) -> ResponseModel:
    count = await copyright_questionnaire_service.update(db=db, pk=pk, obj=obj)
    if count > 0:
        return response_base.success()
    return response_base.fail()


@questionnaire_item_router.delete(
    '/{pk}',
    summary='删除问卷',
    dependencies=[
        Depends(RequestPermission('copyright:questionnaire:del')),
        DependsRBAC,
    ],
)
async def delete_questionnaire(db: CurrentSessionTransaction, pk: Annotated[int, Path()]) -> ResponseModel:
    count = await copyright_questionnaire_service.delete(db=db, pk=pk)
    if count > 0:
        return response_base.success()
    return response_base.fail()


@questionnaire_item_router.put(
    '/{pk}/publish',
    summary='发布问卷',
    dependencies=[
        Depends(RequestPermission('copyright:questionnaire:publish')),
        DependsRBAC,
    ],
)
async def publish_questionnaire(db: CurrentSessionTransaction, pk: Annotated[int, Path()]) -> ResponseModel:
    await copyright_questionnaire_service.publish(db=db, pk=pk)
    return response_base.success()


@questionnaire_item_router.put(
    '/{pk}/unpublish',
    summary='撤回问卷',
    dependencies=[
        Depends(RequestPermission('copyright:questionnaire:unpublish')),
        DependsRBAC,
    ],
)
async def unpublish_questionnaire(db: CurrentSessionTransaction, pk: Annotated[int, Path()]) -> ResponseModel:
    await copyright_questionnaire_service.unpublish(db=db, pk=pk)
    return response_base.success()
