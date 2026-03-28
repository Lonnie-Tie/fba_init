import type { PaginationResult } from '#/types';

import { requestClient } from '#/api/request';

/** 培训项目 */
export interface CopyrightTrainingItem {
  id: number;
  customer_project: string;
  project_no: string;
  creator_id: number;
  creator_name?: string | null;
  publish_status: number;
  close_status: number;
  deadline?: string | null;
  h5_entry_url?: string | null;
  qrcode_url?: string | null;
  persona_agent_key?: string | null;
  remark?: string | null;
  created_time: string;
  updated_time?: string | null;
}

export interface CreateCopyrightTrainingParams {
  customer_project: string;
  deadline?: string | null;
  persona_agent_key?: string | null;
  remark?: string | null;
}

export interface UpdateCopyrightTrainingParams {
  customer_project: string;
  deadline?: string | null;
  persona_agent_key?: string | null;
  remark?: string | null;
}

export interface CopyrightTrainingQuery {
  page?: number;
  size?: number;
  customer_project?: string;
  project_no?: string;
  deadline_start?: string;
  deadline_end?: string;
  created_start?: string;
  created_end?: string;
  publish_status?: number;
  close_status?: number;
}

/** 学员 */
export interface CopyrightStudentItem {
  id: number;
  training_id: number;
  student_no: string;
  name: string;
  created_time: string;
  updated_time?: string | null;
}

export interface CopyrightStudentParams {
  student_no: string;
  name: string;
}

/** 问卷 */
export interface CopyrightQuestionnaireItem {
  id: number;
  training_id: number;
  type: number;
  title: string;
  schema_payload?: Record<string, unknown> | unknown[] | null;
  publish_status: number;
  sort: number;
  material_url?: string | null;
  prompt_text?: string | null;
  created_time: string;
  updated_time?: string | null;
}

export interface CopyrightQuestionnaireParams {
  type: number;
  title: string;
  schema_payload?: Record<string, unknown> | unknown[] | null;
  sort: number;
  material_url?: string | null;
  prompt_text?: string | null;
}

/** 填写记录 */
export interface CopyrightFillItem {
  id: number;
  training_id: number;
  questionnaire_id: number;
  project_student_id: number;
  answers?: Record<string, unknown> | unknown[] | null;
  submitted_at: string;
}

/** 作业 */
export interface CopyrightHomeworkItem {
  id: number;
  training_id: number;
  title: string;
  description?: string | null;
  sort: number;
  created_time: string;
  updated_time?: string | null;
}

export interface CopyrightHomeworkParams {
  title: string;
  description?: string | null;
  sort: number;
}

export interface CopyrightSubmissionItem {
  id: number;
  homework_id: number;
  project_student_id: number;
  payload?: Record<string, unknown> | unknown[] | null;
  submitted_at: string;
}

export async function getCopyrightTrainingListApi(params: CopyrightTrainingQuery) {
  return requestClient.get<PaginationResult<CopyrightTrainingItem>>(
    '/api/v1/project/trainings',
    { params },
  );
}

export async function getCopyrightTrainingDetailApi(pk: number) {
  return requestClient.get<CopyrightTrainingItem>(`/api/v1/project/trainings/${pk}`);
}

export async function createCopyrightTrainingApi(data: CreateCopyrightTrainingParams) {
  return requestClient.post<{ id: number }>('/api/v1/project/trainings', data);
}

export async function updateCopyrightTrainingApi(
  pk: number,
  data: UpdateCopyrightTrainingParams,
) {
  return requestClient.put(`/api/v1/project/trainings/${pk}`, data);
}

export async function deleteCopyrightTrainingApi(pk: number) {
  return requestClient.delete(`/api/v1/project/trainings/${pk}`);
}

export async function publishCopyrightTrainingApi(pk: number) {
  return requestClient.put(`/api/v1/project/trainings/${pk}/publish`);
}

export async function unpublishCopyrightTrainingApi(pk: number) {
  return requestClient.put(`/api/v1/project/trainings/${pk}/unpublish`);
}

export async function closeCopyrightTrainingApi(pk: number) {
  return requestClient.put(`/api/v1/project/trainings/${pk}/close`);
}

export async function getCopyrightStudentListApi(
  trainingId: number,
  params: { page?: number; size?: number; student_no?: string; name?: string },
) {
  return requestClient.get<PaginationResult<CopyrightStudentItem>>(
    `/api/v1/project/trainings/${trainingId}/students`,
    { params },
  );
}

export async function createCopyrightStudentApi(
  trainingId: number,
  data: CopyrightStudentParams,
) {
  return requestClient.post(
    `/api/v1/project/trainings/${trainingId}/students`,
    data,
  );
}

export async function updateCopyrightStudentApi(
  pk: number,
  data: CopyrightStudentParams,
) {
  return requestClient.put(`/api/v1/project/students/${pk}`, data);
}

export async function deleteCopyrightStudentApi(pk: number) {
  return requestClient.delete(`/api/v1/project/students/${pk}`);
}

export async function importCopyrightStudentsApi(trainingId: number, file: File) {
  const form = new FormData();
  form.append('file', file);
  return requestClient.post<{ success_count: number; fail_count: number; errors: string[] }>(
    `/api/v1/project/trainings/${trainingId}/students/import`,
    form,
  );
}

export async function getCopyrightQuestionnaireListApi(
  trainingId: number,
  params: { page?: number; size?: number; type?: number },
) {
  return requestClient.get<PaginationResult<CopyrightQuestionnaireItem>>(
    `/api/v1/project/trainings/${trainingId}/questionnaires`,
    { params },
  );
}

export async function createCopyrightQuestionnaireApi(
  trainingId: number,
  data: CopyrightQuestionnaireParams,
) {
  return requestClient.post(
    `/api/v1/project/trainings/${trainingId}/questionnaires`,
    data,
  );
}

export async function updateCopyrightQuestionnaireApi(
  pk: number,
  data: CopyrightQuestionnaireParams,
) {
  return requestClient.put(`/api/v1/project/questionnaires/${pk}`, data);
}

export async function deleteCopyrightQuestionnaireApi(pk: number) {
  return requestClient.delete(`/api/v1/project/questionnaires/${pk}`);
}

export async function publishCopyrightQuestionnaireApi(pk: number) {
  return requestClient.put(`/api/v1/project/questionnaires/${pk}/publish`);
}

export async function unpublishCopyrightQuestionnaireApi(pk: number) {
  return requestClient.put(`/api/v1/project/questionnaires/${pk}/unpublish`);
}

export async function getCopyrightFillListApi(params: {
  page?: number;
  size?: number;
  training_id?: number;
  questionnaire_id?: number;
  project_student_id?: number;
}) {
  return requestClient.get<PaginationResult<CopyrightFillItem>>(
    '/api/v1/project/questionnaire-fills',
    { params },
  );
}

export async function getCopyrightHomeworkListApi(
  trainingId: number,
  params: { page?: number; size?: number },
) {
  return requestClient.get<PaginationResult<CopyrightHomeworkItem>>(
    `/api/v1/project/trainings/${trainingId}/homeworks`,
    { params },
  );
}

export async function createCopyrightHomeworkApi(
  trainingId: number,
  data: CopyrightHomeworkParams,
) {
  return requestClient.post(
    `/api/v1/project/trainings/${trainingId}/homeworks`,
    data,
  );
}

export async function updateCopyrightHomeworkApi(
  pk: number,
  data: CopyrightHomeworkParams,
) {
  return requestClient.put(`/api/v1/project/homeworks/${pk}`, data);
}

export async function deleteCopyrightHomeworkApi(pk: number) {
  return requestClient.delete(`/api/v1/project/homeworks/${pk}`);
}

export async function getCopyrightSubmissionListApi(params: {
  page?: number;
  size?: number;
  homework_id?: number;
  training_id?: number;
}) {
  return requestClient.get<PaginationResult<CopyrightSubmissionItem>>(
    '/api/v1/project/homework-submissions',
    { params },
  );
}
