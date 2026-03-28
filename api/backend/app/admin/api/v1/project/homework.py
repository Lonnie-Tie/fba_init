from typing import Annotated

from fastapi import APIRouter, Depends, Path, Query

from backend.app.admin.schema.project.homework import (
    CreateCopyrightHomeworkParam,
    GetCopyrightHomeworkDetail,
    GetCopyrightHomeworkSubmissionDetail,
    UpdateCopyrightHomeworkParam,
)
from backend.app.admin.service.project.copyright_homework_service import copyright_homework_service
from backend.common.pagination import DependsPagination, PageData
from backend.common.response.response_schema import ResponseModel, ResponseSchemaModel, response_base
from backend.common.security.jwt import DependsJwtAuth
from backend.common.security.permission import RequestPermission
from backend.common.security.rbac import DependsRBAC
from backend.database.db import CurrentSession, CurrentSessionTransaction

router = APIRouter(prefix='/trainings', tags=['版权培训作业'])


@router.get(
    '/{training_id}/homeworks',
    summary='分页作业定义',
    dependencies=[DependsJwtAuth, DependsPagination],
)
async def list_homeworks(
    db: CurrentSession,
    training_id: Annotated[int, Path()],
) -> ResponseSchemaModel[PageData[GetCopyrightHomeworkDetail]]:
    data = await copyright_homework_service.get_list(db=db, training_id=training_id)
    return response_base.success(data=data)


@router.post(
    '/{training_id}/homeworks',
    summary='创建作业',
    dependencies=[
        Depends(RequestPermission('copyright:homework:add')),
        DependsRBAC,
    ],
)
async def create_homework(
    db: CurrentSessionTransaction,
    training_id: Annotated[int, Path()],
    obj: CreateCopyrightHomeworkParam,
) -> ResponseModel:
    await copyright_homework_service.create(db=db, training_id=training_id, obj=obj)
    return response_base.success()


homework_item_router = APIRouter(prefix='/homeworks', tags=['版权培训作业'])


@homework_item_router.put(
    '/{pk}',
    summary='更新作业',
    dependencies=[
        Depends(RequestPermission('copyright:homework:edit')),
        DependsRBAC,
    ],
)
async def update_homework(
    db: CurrentSessionTransaction,
    pk: Annotated[int, Path()],
    obj: UpdateCopyrightHomeworkParam,
) -> ResponseModel:
    count = await copyright_homework_service.update(db=db, pk=pk, obj=obj)
    if count > 0:
        return response_base.success()
    return response_base.fail()


@homework_item_router.delete(
    '/{pk}',
    summary='删除作业',
    dependencies=[
        Depends(RequestPermission('copyright:homework:del')),
        DependsRBAC,
    ],
)
async def delete_homework(db: CurrentSessionTransaction, pk: Annotated[int, Path()]) -> ResponseModel:
    count = await copyright_homework_service.delete(db=db, pk=pk)
    if count > 0:
        return response_base.success()
    return response_base.fail()


submission_router = APIRouter(prefix='/homework-submissions', tags=['版权作业提交'])


@submission_router.get(
    '',
    summary='分页作业提交记录',
    dependencies=[
        DependsJwtAuth,
        DependsPagination,
        Depends(RequestPermission('copyright:submission:query')),
        DependsRBAC,
    ],
)
async def list_submissions(
    db: CurrentSession,
    homework_id: Annotated[int | None, Query(description='作业 ID')] = None,
    training_id: Annotated[int | None, Query(description='培训项目 ID')] = None,
) -> ResponseSchemaModel[PageData[GetCopyrightHomeworkSubmissionDetail]]:
    data = await copyright_homework_service.list_submissions(
        db=db, homework_id=homework_id, training_id=training_id
    )
    return response_base.success(data=data)
