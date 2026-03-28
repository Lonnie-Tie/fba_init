import type { VbenFormSchema } from '#/adapter/form';
import type { OnActionClickFn, VxeGridProps } from '#/adapter/vxe-table';
import type { CopyrightTrainingItem } from '#/api/project';

import { $t } from '@vben/locales';

export const querySchema: VbenFormSchema[] = [
  {
    component: 'Input',
    fieldName: 'customer_project',
    label: $t('project.training.customerProject'),
  },
  {
    component: 'Input',
    fieldName: 'project_no',
    label: $t('project.training.projectNo'),
  },
  {
    component: 'RangePicker',
    fieldName: 'deadlineRange',
    label: $t('project.training.deadline'),
  },
  {
    component: 'Select',
    componentProps: {
      allowClear: true,
      options: [
        { label: $t('project.training.unpublished'), value: 0 },
        { label: $t('project.training.published'), value: 1 },
      ],
    },
    fieldName: 'publish_status',
    label: $t('project.training.publishStatus'),
  },
  {
    component: 'Select',
    componentProps: {
      allowClear: true,
      options: [
        { label: $t('project.training.notClosed'), value: 0 },
        { label: $t('project.training.closed'), value: 1 },
      ],
    },
    fieldName: 'close_status',
    label: $t('project.training.closeStatus'),
  },
];

export function useColumns(
  onActionClick?: OnActionClickFn<CopyrightTrainingItem>,
): VxeGridProps['columns'] {
  return [
    {
      field: 'seq',
      title: $t('common.table.id'),
      type: 'seq',
      width: 50,
    },
    {
      field: 'customer_project',
      title: $t('project.training.customerProject'),
      width: 140,
    },
    { field: 'project_no', title: $t('project.training.projectNo'), width: 140 },
    {
      field: 'creator_name',
      title: $t('project.training.creator'),
      width: 100,
      formatter: ({ row }) => row.creator_name || `—`,
    },
    {
      field: 'created_time',
      title: $t('project.training.createdAt'),
      width: 168,
    },
    {
      field: 'publish_status',
      title: $t('project.training.publishStatus'),
      width: 100,
      cellRender: {
        name: 'CellTag',
        options: [
          { color: 'processing', label: $t('project.training.published'), value: 1 },
          { color: 'error', label: $t('project.training.unpublished'), value: 0 },
        ],
      },
    },
    {
      field: 'close_status',
      title: $t('project.training.closeStatus'),
      width: 100,
      cellRender: {
        name: 'CellTag',
        options: [
          { color: 'processing', label: $t('project.training.closed'), value: 1 },
          { color: 'default', label: $t('project.training.notClosed'), value: 0 },
        ],
      },
    },
    {
      field: 'deadline',
      title: $t('project.training.deadline'),
      width: 120,
      formatter: ({ cellValue }) => cellValue || '—',
    },
    {
      field: 'h5_qr',
      title: $t('project.training.h5Qr'),
      width: 90,
      slots: { default: 'h5_qr' },
    },
    {
      field: 'operation',
      title: $t('common.table.operation'),
      align: 'center',
      fixed: 'right',
      width: 280,
      cellRender: {
        attrs: {
          nameField: 'customer_project',
          onClick: onActionClick,
        },
        name: 'CellOperation',
        options: [
          {
            code: 'detail',
            text: '详情',
          },
          {
            code: 'publish',
            text: $t('project.training.publish'),
            show: (row: CopyrightTrainingItem) => row.publish_status === 0,
          },
          {
            code: 'unpublish',
            text: $t('project.training.unpublish'),
            show: (row: CopyrightTrainingItem) => row.publish_status === 1,
          },
          {
            code: 'close',
            text: $t('project.training.close'),
            show: (row: CopyrightTrainingItem) => row.close_status === 0,
          },
          {
            code: 'delete',
            show: (row: CopyrightTrainingItem) => row.publish_status === 0,
          },
        ],
      },
    },
  ];
}
