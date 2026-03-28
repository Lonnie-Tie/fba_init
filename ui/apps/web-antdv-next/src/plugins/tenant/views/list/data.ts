import type { VbenFormSchema } from '#/adapter/form';
import type { OnActionClickFn, VxeGridProps } from '#/adapter/vxe-table';
import type { TenantResult } from '#/plugins/tenant/api';

import type { Ref } from 'vue';

import { $t } from '@vben/locales';

import { z } from '#/adapter/form';
import { DictEnum, getDictOptions } from '#/utils/dict';

export const querySchema: VbenFormSchema[] = [
  {
    component: 'Input',
    fieldName: 'name',
    label: $t('tenant.field.name'),
  },
  {
    component: 'Input',
    fieldName: 'code',
    label: $t('tenant.field.code'),
  },
  {
    component: 'Input',
    fieldName: 'domain',
    label: $t('tenant.field.domain'),
  },
  {
    component: 'Select',
    componentProps: {
      allowClear: true,
      options: [],
      placeholder: $t('common.form.select'),
    },
    fieldName: 'package_id',
    label: $t('tenant.field.package'),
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

export interface TenantListColumnAccess {
  edit?: boolean;
  del?: boolean;
  pwd?: boolean;
}

export function useColumns(
  onActionClick?: OnActionClickFn<TenantResult>,
  access?: TenantListColumnAccess,
): VxeGridProps['columns'] {
  return [
    { field: 'checkbox', type: 'checkbox', align: 'left', width: 50 },
    {
      field: 'seq',
      title: $t('common.table.id'),
      type: 'seq',
      width: 50,
    },
    { field: 'code', title: $t('tenant.field.code'), width: 120 },
    { field: 'name', title: $t('tenant.field.name'), width: 140 },
    { field: 'package_id', title: $t('tenant.field.package'), width: 90 },
    { field: 'contact', title: $t('tenant.field.contact'), width: 100 },
    { field: 'phone', title: $t('tenant.field.phone'), width: 120 },
    { field: 'domain', title: $t('tenant.field.domain'), width: 160 },
    { field: 'admin_username', title: $t('tenant.field.adminUsername'), width: 120 },
    {
      field: 'expire_time',
      title: $t('tenant.field.expireTime'),
      width: 168,
      formatter({ cellValue }) {
        return cellValue || '—';
      },
    },
    {
      field: 'status',
      title: $t('common.form.status'),
      width: 90,
      cellRender: {
        name: 'CellTag',
        options: getDictOptions(DictEnum.SYS_STATUS),
      },
    },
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
      width: 220,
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
          {
            code: 'more',
            text: $t('tenant.action.more'),
            show: access?.pwd !== false,
            items: [
              {
                code: 'change_password',
                text: $t('tenant.action.changeAdminPwd'),
              },
            ],
          },
        ],
      },
    },
  ];
}

export function useCreateTenantSchema(
  packageOptions: Ref<{ label: string; value: number }[]>,
): VbenFormSchema[] {
  return [
    {
      component: 'Select',
      componentProps: {
        class: 'w-full',
        options: packageOptions,
        placeholder: $t('common.form.select'),
      },
      fieldName: 'package_id',
      label: $t('tenant.field.package'),
      rules: 'selectRequired',
    },
    {
      component: 'Input',
      fieldName: 'name',
      label: $t('tenant.field.name'),
      rules: 'required',
    },
    {
      component: 'Input',
      fieldName: 'contact',
      label: $t('tenant.field.contact'),
    },
    {
      component: 'Input',
      fieldName: 'phone',
      label: $t('tenant.field.phone'),
    },
    {
      component: 'Input',
      fieldName: 'domain',
      label: $t('tenant.field.domain'),
    },
    {
      component: 'DatePicker',
      componentProps: {
        class: 'w-full',
        showTime: true,
      },
      fieldName: 'expire_time',
      label: $t('tenant.field.expireTime'),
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
    {
      component: 'Input',
      fieldName: 'admin_username',
      label: $t('tenant.field.adminUsername'),
      rules: 'required',
    },
    {
      component: 'InputPassword',
      fieldName: 'admin_password',
      label: $t('tenant.field.adminPassword'),
      rules: 'required',
    },
  ];
}

export function useEditTenantSchema(
  packageOptions: Ref<{ label: string; value: number }[]>,
): VbenFormSchema[] {
  return [
    {
      component: 'Input',
      fieldName: 'code',
      componentProps: {
        disabled: true,
      },
      label: $t('tenant.field.code'),
    },
    {
      component: 'Select',
      componentProps: {
        class: 'w-full',
        options: packageOptions,
        placeholder: $t('common.form.select'),
      },
      fieldName: 'package_id',
      label: $t('tenant.field.package'),
      rules: 'selectRequired',
    },
    {
      component: 'Input',
      fieldName: 'name',
      label: $t('tenant.field.name'),
      rules: 'required',
    },
    {
      component: 'Input',
      fieldName: 'contact',
      label: $t('tenant.field.contact'),
    },
    {
      component: 'Input',
      fieldName: 'phone',
      label: $t('tenant.field.phone'),
    },
    {
      component: 'Input',
      fieldName: 'domain',
      label: $t('tenant.field.domain'),
    },
    {
      component: 'DatePicker',
      componentProps: {
        class: 'w-full',
        showTime: true,
      },
      fieldName: 'expire_time',
      label: $t('tenant.field.expireTime'),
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
}

export const tenantAdminPwdSchema: VbenFormSchema[] = [
  {
    component: 'InputPassword',
    fieldName: 'password',
    label: $t('tenant.field.newPassword'),
    rules: z
      .string({ message: $t('tenant.validate.passwordRequired') })
      .min(6, $t('tenant.validate.passwordMin'))
      .max(20, $t('tenant.validate.passwordMax')),
  },
];
