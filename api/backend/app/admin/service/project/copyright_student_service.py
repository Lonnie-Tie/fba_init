from __future__ import annotations

import csv
import io
from typing import Any

from fastapi import UploadFile
from sqlalchemy.ext.asyncio import AsyncSession

from backend.app.admin.crud.project.crud_student import copyright_student_dao
from backend.app.admin.model.project import CopyrightProjectStudent
from backend.app.admin.schema.project.student import (
    CreateCopyrightStudentParam,
    GetCopyrightStudentDetail,
    ImportCopyrightStudentResult,
    UpdateCopyrightStudentParam,
)
from backend.app.admin.service.project.copyright_training_service import copyright_training_service
from backend.common.exception import errors
from backend.common.pagination import paging_data


class CopyrightStudentService:
    """项目学员"""

    @staticmethod
    async def get(*, db: AsyncSession, pk: int) -> CopyrightProjectStudent:
        row = await copyright_student_dao.get(db, pk)
        if not row:
            raise errors.NotFoundError(msg='学员不存在')
        return row

    @staticmethod
    async def ensure_training(db: AsyncSession, training_id: int) -> None:
        await copyright_training_service.get(db=db, pk=training_id)

    @staticmethod
    async def get_list(
        *,
        db: AsyncSession,
        training_id: int,
        student_no: str | None,
        name: str | None,
    ) -> dict[str, Any]:
        await CopyrightStudentService.ensure_training(db, training_id)
        stmt = copyright_student_dao.build_list_select(training_id, student_no, name)
        data = await paging_data(db, stmt)
        data['items'] = [GetCopyrightStudentDetail.model_validate(x).model_dump() for x in data['items']]
        return data

    @staticmethod
    async def create(*, db: AsyncSession, training_id: int, obj: CreateCopyrightStudentParam) -> None:
        await CopyrightStudentService.ensure_training(db, training_id)
        exists = await copyright_student_dao.get_by_training_and_no(db, training_id, obj.student_no)
        if exists:
            raise errors.ConflictError(msg='该学号已存在')
        row = CopyrightProjectStudent(
            training_id=training_id,
            student_no=obj.student_no,
            name=obj.name,
        )
        db.add(row)

    @staticmethod
    async def update(*, db: AsyncSession, pk: int, obj: UpdateCopyrightStudentParam) -> int:
        row = await CopyrightStudentService.get(db=db, pk=pk)
        other = await copyright_student_dao.get_by_training_and_no(db, row.training_id, obj.student_no)
        if other and other.id != pk:
            raise errors.ConflictError(msg='该学号已存在')
        return await copyright_student_dao.update_model(db, pk, obj)

    @staticmethod
    async def delete(*, db: AsyncSession, pk: int) -> int:
        await CopyrightStudentService.get(db=db, pk=pk)
        return await copyright_student_dao.delete_model(db, pk)

    @staticmethod
    async def import_csv(*, db: AsyncSession, training_id: int, file: UploadFile) -> ImportCopyrightStudentResult:
        await CopyrightStudentService.ensure_training(db, training_id)
        raw = await file.read()
        text = raw.decode('utf-8-sig')
        reader = csv.reader(io.StringIO(text))
        success = 0
        fail = 0
        errs: list[str] = []
        for i, row in enumerate(reader, start=1):
            if not row or all(not (c or '').strip() for c in row):
                continue
            if len(row) < 2:
                fail += 1
                errs.append(f'第{i}行：列数不足')
                continue
            student_no, name = row[0].strip(), row[1].strip()
            if not student_no or not name:
                fail += 1
                errs.append(f'第{i}行：学号或姓名为空')
                continue
            exists = await copyright_student_dao.get_by_training_and_no(db, training_id, student_no)
            if exists:
                fail += 1
                errs.append(f'第{i}行：学号 {student_no} 已存在')
                continue
            db.add(
                CopyrightProjectStudent(training_id=training_id, student_no=student_no, name=name),
            )
            success += 1
        return ImportCopyrightStudentResult(success_count=success, fail_count=fail, errors=errs[:50])


copyright_student_service = CopyrightStudentService()
