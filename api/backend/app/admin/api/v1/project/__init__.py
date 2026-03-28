from fastapi import APIRouter

from backend.app.admin.api.v1.project import fill, homework, questionnaire, student, training

router = APIRouter(prefix='/project')

router.include_router(training.router)
router.include_router(student.router)
router.include_router(student.student_item_router)
router.include_router(questionnaire.router)
router.include_router(questionnaire.questionnaire_item_router)
router.include_router(fill.router)
router.include_router(homework.router)
router.include_router(homework.homework_item_router)
router.include_router(homework.submission_router)
