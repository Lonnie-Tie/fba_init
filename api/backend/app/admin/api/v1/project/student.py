from typing import Annotated

from fastapi import APIRouter, Depends, File, Path, Query, UploadFile

from backend.app.admin.schema.project.student import (
    CreateCopyrightStudentParam,
    GetCopyrightStudentDetail,
    ImportCopyrightStudentResult,
    UpdateCopyrightStudentParam,
)
from backend.app.admin.service.project.copyright_student_service import copyright_student_service
from backend.common.pagination import DependsPagination, PageData
from backend.common.response.response_schema import ResponseModel, ResponseSchemaModel, response_base
from backend.common.security.jwt import DependsJwtAuth
from backend.common.security.permission import RequestPermission
from backend.common.security.rbac import DependsRBAC
from backend.database.db import CurrentSession, CurrentSessionTransaction

router = APIRouter(prefix='/trainings', tags=['版权培训学员'])


@router.get(
    '/{training_id}/students',
    summary='分页项目学员',
    dependencies=[DependsJwtAuth, DependsPagination],
)
async def list_students(
    db: CurrentSession,
    training_id: Annotated[int, Path(description='培训项目 ID')],
    student_no: Annotated[str | None, Query(description='学号')] = None,
    name: Annotated[str | None, Query(description='姓名')] = None,
) -> ResponseSchemaModel[PageData[GetCopyrightStudentDetail]]:
    data = await copyright_student_service.get_list(
        db=db, training_id=training_id, student_no=student_no, name=name
    )
    return response_base.success(data=data)


@router.post(
    '/{training_id}/students',
    summary='新增学员',
    dependencies=[
        Depends(RequestPermission('copyright:student:add')),
        DependsRBAC,
    ],
)
async def create_student(
    db: CurrentSessionTransaction,
    training_id: Annotated[int, Path()],
    obj: CreateCopyrightStudentParam,
) -> ResponseModel:
    await copyright_student_service.create(db=db, training_id=training_id, obj=obj)
    return response_base.success()


@router.post(
    '/{training_id}/students/import',
    summary='CSV 导入学员（列：学号,姓名）',
    dependencies=[
        Depends(RequestPermission('copyright:student:import')),
        DependsRBAC,
    ],
)
async def import_students(
    db: CurrentSessionTransaction,
    training_id: Annotated[int, Path()],
    file: Annotated[UploadFile, File(description='UTF-8 CSV')],
) -> ResponseSchemaModel[ImportCopyrightStudentResult]:
    data = await copyright_student_service.import_csv(db=db, training_id=training_id, file=file)
    return response_base.success(data=data)


student_item_router = APIRouter(prefix='/students', tags=['版权培训学员'])


@student_item_router.put(
    '/{pk}',
    summary='更新学员',
    dependencies=[
        Depends(RequestPermission('copyright:student:edit')),
        DependsRBAC,
    ],
)
async def update_student(
    db: CurrentSessionTransaction,
    pk: Annotated[int, Path()],
    obj: UpdateCopyrightStudentParam,
) -> ResponseModel:
    count = await copyright_student_service.update(db=db, pk=pk, obj=obj)
    if count > 0:
        return response_base.success()
    return response_base.fail()


@student_item_router.delete(
    '/{pk}',
    summary='删除学员',
    dependencies=[
        Depends(RequestPermission('copyright:student:del')),
        DependsRBAC,
    ],
)
async def delete_student(db: CurrentSessionTransaction, pk: Annotated[int, Path()]) -> ResponseModel:
    count = await copyright_student_service.delete(db=db, pk=pk)
    if count > 0:
        return response_base.success()
    return response_base.fail()
