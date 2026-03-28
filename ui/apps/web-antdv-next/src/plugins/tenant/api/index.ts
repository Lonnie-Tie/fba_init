import type { PaginationResult } from '#/types';

import { requestClient } from '#/api/request';

export interface TenantQueryParams {
  page?: number;
  size?: number;
  name?: string;
  code?: string;
  domain?: string;
  package_id?: number;
  status?: number;
}

export interface TenantResult {
  id: number;
  code: string;
  package_id: number;
  name: string;
  contact?: string | null;
  phone?: string | null;
  domain?: string | null;
  expire_time?: string | null;
  status: number;
  remark?: string | null;
  admin_user_id?: number | null;
  admin_username?: string | null;
  created_time: string;
  updated_time?: string | null;
}

export interface CreateTenantParams {
  package_id: number;
  name: string;
  contact?: string | null;
  phone?: string | null;
  domain?: string | null;
  expire_time?: string | null;
  status: number;
  remark?: string | null;
  admin_username: string;
  admin_password: string;
}

export interface UpdateTenantParams {
  package_id: number;
  name: string;
  contact?: string | null;
  phone?: string | null;
  domain?: string | null;
  expire_time?: string | null;
  status: number;
  remark?: string | null;
}

export interface UpdateTenantAdminPasswordParams {
  password: string;
}

export interface TenantPackageQueryParams {
  page?: number;
  size?: number;
  name?: string;
  status?: number;
}

export interface TenantPackageResult {
  id: number;
  name: string;
  sort: number;
  status: number;
  remark?: string | null;
  created_time: string;
  updated_time?: string | null;
  menu_ids: number[];
}

export interface CreateTenantPackageParams {
  name: string;
  sort: number;
  status: number;
  remark?: string | null;
  menus: number[];
}

export interface UpdateTenantPackageParams {
  name: string;
  sort: number;
  status: number;
  remark?: string | null;
  menus: number[];
}

export async function getTenantListApi(params: TenantQueryParams) {
  return await requestClient.get<PaginationResult<TenantResult>>(
    '/api/v1/tenants',
    { params },
  );
}

export async function getTenantDetailApi(pk: number) {
  return await requestClient.get<TenantResult>(`/api/v1/tenants/${pk}`);
}

export async function createTenantApi(data: CreateTenantParams) {
  return await requestClient.post('/api/v1/tenants', data);
}

export async function updateTenantApi(pk: number, data: UpdateTenantParams) {
  return await requestClient.put(`/api/v1/tenants/${pk}`, data);
}

export async function updateTenantAdminPasswordApi(
  pk: number,
  data: UpdateTenantAdminPasswordParams,
) {
  return await requestClient.put(
    `/api/v1/tenants/${pk}/admin/password`,
    data,
  );
}

export async function deleteTenantsApi(pks: number[]) {
  return await requestClient.delete('/api/v1/tenants', {
    data: { pks },
  });
}

export async function getTenantEnabledApi() {
  return await requestClient.get<boolean>('/api/v1/tenants/enabled');
}

export async function getTenantIdByDomainApi(domain: string) {
  return await requestClient.get<number | null>('/api/v1/tenants/id', {
    params: { domain },
  });
}

export async function getTenantPackageListApi(params: TenantPackageQueryParams) {
  return await requestClient.get<PaginationResult<TenantPackageResult>>(
    '/api/v1/tenant/packages',
    { params },
  );
}

export async function getTenantPackageDetailApi(pk: number) {
  return await requestClient.get<TenantPackageResult>(
    `/api/v1/tenant/packages/${pk}`,
  );
}

export async function createTenantPackageApi(data: CreateTenantPackageParams) {
  return await requestClient.post('/api/v1/tenant/packages', data);
}

export async function updateTenantPackageApi(
  pk: number,
  data: UpdateTenantPackageParams,
) {
  return await requestClient.put(`/api/v1/tenant/packages/${pk}`, data);
}

export async function deleteTenantPackageApi(pk: number) {
  return await requestClient.delete(`/api/v1/tenant/packages/${pk}`);
}
