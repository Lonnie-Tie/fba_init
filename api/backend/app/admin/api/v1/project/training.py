from datetime import date, datetime
from typing import Annotated

from fastapi import APIRouter, Depends, Path, Query, Request

from backend.app.admin.schema.project.training import (
    CreateCopyrightTrainingParam,
    GetCopyrightTrainingDetail,
    UpdateCopyrightTrainingParam,
)
from backend.app.admin.service.project.copyright_training_service import copyright_training_service
from backend.common.pagination import DependsPagination, PageData
from backend.common.response.response_schema import ResponseModel, ResponseSchemaModel, response_base
from backend.common.security.jwt import DependsJwtAuth
from backend.common.security.permission import RequestPermission
from backend.common.security.rbac import DependsRBAC
from backend.database.db import CurrentSession, CurrentSessionTransaction

router = APIRouter(prefix='/trainings', tags=['版权培训项目'])


@router.get(
    '',
    summary='分页培训项目',
    dependencies=[DependsJwtAuth, DependsPagination],
)
async def list_trainings(
    db: CurrentSession,
    customer_project: Annotated[str | None, Query(description='客户项目')] = None,
    project_no: Annotated[str | None, Query(description='项目编号')] = None,
    deadline_start: Annotated[date | None, Query(description='截止日期起')] = None,
    deadline_end: Annotated[date | None, Query(description='截止日期止')] = None,
    created_start: Annotated[datetime | None, Query(description='创建时间起')] = None,
    created_end: Annotated[datetime | None, Query(description='创建时间止')] = None,
    publish_status: Annotated[int | None, Query(description='发布状态')] = None,
    close_status: Annotated[int | None, Query(description='结项状态')] = None,
) -> ResponseSchemaModel[PageData[GetCopyrightTrainingDetail]]:
    data = await copyright_training_service.get_list(
        db=db,
        customer_project=customer_project,
        project_no=project_no,
        deadline_start=deadline_start,
        deadline_end=deadline_end,
        created_start=created_start,
        created_end=created_end,
        publish_status=publish_status,
        close_status=close_status,
    )
    return response_base.success(data=data)


@router.get(
    '/{pk}',
    summary='培训项目详情',
    dependencies=[DependsJwtAuth],
)
async def get_training(
    db: CurrentSession, pk: Annotated[int, Path(description='项目 ID')]
) -> ResponseSchemaModel[GetCopyrightTrainingDetail]:
    data = await copyright_training_service.get_detail(db=db, pk=pk)
    return response_base.success(data=data)


@router.post(
    '',
    summary='创建培训项目',
    dependencies=[
        Depends(RequestPermission('copyright:project:add')),
        DependsRBAC,
    ],
)
async def create_training(
    request: Request,
    db: CurrentSessionTransaction,
    obj: CreateCopyrightTrainingParam,
) -> ResponseSchemaModel[dict]:
    pk = await copyright_training_service.create(db=db, obj=obj, creator_id=request.user.id)
    return response_base.success(data={'id': pk})


@router.put(
    '/{pk}',
    summary='更新培训项目',
    dependencies=[
        Depends(RequestPermission('copyright:project:edit')),
        DependsRBAC,
    ],
)
async def update_training(
    db: CurrentSessionTransaction,
    pk: Annotated[int, Path(description='项目 ID')],
    obj: UpdateCopyrightTrainingParam,
) -> ResponseModel:
    count = await copyright_training_service.update(db=db, pk=pk, obj=obj)
    if count > 0:
        return response_base.success()
    return response_base.fail()


@router.delete(
    '/{pk}',
    summary='删除培训项目',
    dependencies=[
        Depends(RequestPermission('copyright:project:del')),
        DependsRBAC,
    ],
)
async def delete_training(
    db: CurrentSessionTransaction, pk: Annotated[int, Path(description='项目 ID')]
) -> ResponseModel:
    count = await copyright_training_service.delete(db=db, pk=pk)
    if count > 0:
        return response_base.success()
    return response_base.fail()


@router.put(
    '/{pk}/publish',
    summary='上架（发布）',
    dependencies=[
        Depends(RequestPermission('copyright:project:publish')),
        DependsRBAC,
    ],
)
async def publish_training(db: CurrentSessionTransaction, pk: Annotated[int, Path()]) -> ResponseModel:
    await copyright_training_service.publish(db=db, pk=pk)
    return response_base.success()


@router.put(
    '/{pk}/unpublish',
    summary='下架',
    dependencies=[
        Depends(RequestPermission('copyright:project:unpublish')),
        DependsRBAC,
    ],
)
async def unpublish_training(db: CurrentSessionTransaction, pk: Annotated[int, Path()]) -> ResponseModel:
    await copyright_training_service.unpublish(db=db, pk=pk)
    return response_base.success()


@router.put(
    '/{pk}/close',
    summary='结项',
    dependencies=[
        Depends(RequestPermission('copyright:project:close')),
        DependsRBAC,
    ],
)
async def close_training(db: CurrentSessionTransaction, pk: Annotated[int, Path()]) -> ResponseModel:
    await copyright_training_service.close(db=db, pk=pk)
    return response_base.success()
