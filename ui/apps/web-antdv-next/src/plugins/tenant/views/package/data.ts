import type { VbenFormSchema } from '#/adapter/form';
import type { OnActionClickFn, VxeGridProps } from '#/adapter/vxe-table';
import type { TenantPackageResult } from '#/plugins/tenant/api';

import { $t } from '@vben/locales';

import { DictEnum, getDictOptions } from '#/utils/dict';

export const querySchema: VbenFormSchema[] = [
  {
    component: 'Input',
    fieldName: 'name',
    label: $t('tenant.field.packageName'),
  },
  {
    component: 'Select',
    componentProps: {
      allowClear: true,
      options: getDictOptions(DictEnum.SYS_STATUS),
    },
    fieldName: 'status',
    label: $t('common.form.status'),
  },
];

export interface TenantPackageColumnAccess {
  edit?: boolean;
  del?: boolean;
}

export function useColumns(
  onActionClick?: OnActionClickFn<TenantPackageResult>,
  access?: TenantPackageColumnAccess,
): VxeGridProps['columns'] {
  return [
    {
      field: 'seq',
      title: $t('common.table.id'),
      type: 'seq',
      width: 50,
    },
    { field: 'name', title: $t('tenant.field.packageName'), width: 160 },
    { field: 'sort', title: $t('tenant.field.sort'), width: 80 },
    {
      field: 'status',
      title: $t('common.form.status'),
      width: 100,
      cellRender: {
        name: 'CellTag',
        options: getDictOptions(DictEnum.SYS_STATUS),
      },
    },
    { field: 'remark', title: $t('common.table.mark'), minWidth: 160 },
    {
      field: 'created_time',
      title: $t('common.table.created_time'),
      width: 168,
    },
    {
      field: 'operation',
      title: $t('common.table.operation'),
      align: 'center',
      fixed: 'right',
      width: 140,
      cellRender: {
        attrs: {
          nameField: 'name',
          onClick: onActionClick,
        },
        name: 'CellOperation',
        options: [
          {
            code: 'edit',
            show: access?.edit !== false,
          },
          {
            code: 'delete',
            show: access?.del !== false,
          },
        ],
      },
    },
  ];
}

export const packageFormSchema: VbenFormSchema[] = [
  {
    component: 'Input',
    fieldName: 'name',
    label: $t('tenant.field.packageName'),
    rules: 'required',
  },
  {
    component: 'InputNumber',
    componentProps: {
      class: 'w-full',
      min: 0,
    },
    fieldName: 'sort',
    label: $t('tenant.field.sort'),
    rules: 'required',
  },
  {
    component: 'Select',
    componentProps: {
      class: 'w-full',
      options: getDictOptions(DictEnum.SYS_STATUS),
    },
    fieldName: 'status',
    label: $t('common.form.status'),
    rules: 'selectRequired',
  },
  {
    component: 'Textarea',
    componentProps: {
      class: 'w-full',
    },
    fieldName: 'remark',
    label: $t('common.table.mark'),
  },
];
