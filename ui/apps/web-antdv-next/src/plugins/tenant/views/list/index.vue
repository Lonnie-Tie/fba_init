<script lang="ts" setup>
import type { VbenFormProps } from '@vben/common-ui';

import type {
  OnActionClickParams,
  VxeGridListeners,
  VxeTableGridOptions,
} from '#/adapter/vxe-table';
import type {
  CreateTenantParams,
  TenantResult,
  UpdateTenantParams,
} from '#/plugins/tenant/api';

import { computed, onMounted, ref, watch } from 'vue';

import { useAccess } from '@vben/access';
import { confirm, Page, useVbenModal, VbenButton } from '@vben/common-ui';
import { MaterialSymbolsAdd } from '@vben/icons';
import { $t } from '@vben/locales';

import dayjs from 'dayjs';
import { message } from 'antdv-next';

import { useVbenForm } from '#/adapter/form';
import { useVbenVxeGrid } from '#/adapter/vxe-table';
import {
  createTenantApi,
  deleteTenantsApi,
  getTenantListApi,
  getTenantPackageListApi,
  updateTenantAdminPasswordApi,
  updateTenantApi,
} from '#/plugins/tenant/api';

import {
  querySchema,
  tenantAdminPwdSchema,
  useColumns,
  useCreateTenantSchema,
  useEditTenantSchema,
} from './data';

const { hasAccessByCodes } = useAccess();

const columnAccess = {
  edit: hasAccessByCodes(['tenant:management:edit']),
  del: hasAccessByCodes(['tenant:management:del']),
  pwd: hasAccessByCodes(['tenant:management:pwd']),
};

const packageOptions = ref<{ label: string; value: number }[]>([]);

async function loadPackageOptions() {
  const res = await getTenantPackageListApi({ page: 1, size: 200 });
  packageOptions.value = (res.items || []).map((p) => ({
    label: p.name,
    value: p.id,
  }));
}

const formOptions: VbenFormProps = {
  collapsed: true,
  showCollapseButton: true,
  submitButtonOptions: {
    content: $t('common.form.query'),
  },
  schema: querySchema,
};

const gridOptions: VxeTableGridOptions<TenantResult> = {
  rowConfig: {
    keyField: 'id',
  },
  checkboxConfig: {
    highlight: true,
  },
  height: 'auto',
  exportConfig: {},
  printConfig: {},
  toolbarConfig: {
    export: true,
    print: true,
    refresh: true,
    refreshOptions: {
      code: 'query',
    },
    custom: true,
    zoom: true,
  },
  columns: useColumns(onActionClick, columnAccess),
  proxyConfig: {
    ajax: {
      query: async ({ page }, formValues) => {
        return await getTenantListApi({
          page: page.currentPage,
          size: page.pageSize,
          ...formValues,
        });
      },
    },
  },
};

const gridEvents: VxeGridListeners<TenantResult> = {
  checkboxChange: () => syncChecked(),
  checkboxAll: () => syncChecked(),
};

function syncChecked() {
  const data = gridApi.grid?.getCheckboxRecords(true) ?? [];
  checkedRows.value = data.map((item: TenantResult) => item.id);
}

const [Grid, gridApi] = useVbenVxeGrid({
  formOptions,
  gridOptions,
  gridEvents,
});

onMounted(async () => {
  await loadPackageOptions();
  gridApi.formApi?.updateSchema([
    {
      fieldName: 'package_id',
      componentProps: {
        allowClear: true,
        options: packageOptions.value,
        placeholder: $t('common.form.select'),
      },
    },
  ]);
});

function onRefresh() {
  gridApi.query();
}

const isCreate = ref(true);
const editingId = ref<number>(0);

const [TenantForm, tenantFormApi] = useVbenForm({
  layout: 'vertical',
  showDefaultActions: false,
  schema: useCreateTenantSchema(packageOptions),
});

function normalizeExpire(v: unknown): string | null {
  if (v === undefined || v === null || v === '') {
    return null;
  }
  if (dayjs.isDayjs(v)) {
    return v.toISOString();
  }
  if (typeof v === 'string') {
    return v;
  }
  return null;
}

const tenantModalTitle = computed(() =>
  isCreate.value
    ? $t('ui.actionTitle.create', [$t('tenant.entity.tenant')])
    : $t('ui.actionTitle.edit', [$t('tenant.entity.tenant')]),
);

const [TenantModal, tenantModalApi] = useVbenModal({
  destroyOnClose: true,
  class: 'w-[520px]',
  async onConfirm() {
    const { valid } = await tenantFormApi.validate();
    if (!valid) {
      return;
    }
    tenantModalApi.lock();
    try {
      const raw = await tenantFormApi.getValues<
        CreateTenantParams & UpdateTenantParams & { code?: string }
      >();
      if (isCreate.value) {
        const payload: CreateTenantParams = {
          package_id: Number(raw.package_id),
          name: raw.name,
          contact: raw.contact ?? null,
          phone: raw.phone ?? null,
          domain: raw.domain ?? null,
          expire_time: normalizeExpire(raw.expire_time),
          status: raw.status,
          remark: raw.remark ?? null,
          admin_username: raw.admin_username,
          admin_password: raw.admin_password,
        };
        await createTenantApi(payload);
      } else {
        const payload: UpdateTenantParams = {
          package_id: Number(raw.package_id),
          name: raw.name,
          contact: raw.contact ?? null,
          phone: raw.phone ?? null,
          domain: raw.domain ?? null,
          expire_time: normalizeExpire(raw.expire_time),
          status: raw.status,
          remark: raw.remark ?? null,
        };
        await updateTenantApi(editingId.value, payload);
      }
      message.success($t('ui.actionMessage.operationSuccess'));
      await tenantModalApi.close();
      onRefresh();
    } finally {
      tenantModalApi.unlock();
    }
  },
  onOpenChange(isOpen) {
    if (!isOpen) {
      return;
    }
    const row = tenantModalApi.getData() as TenantResult | null | undefined;
    tenantFormApi.resetForm();
    isCreate.value = !row?.id;
    editingId.value = row?.id ?? 0;
    tenantFormApi.setState({
      schema: isCreate.value
        ? useCreateTenantSchema(packageOptions)
        : useEditTenantSchema(packageOptions),
    });
    if (row?.id) {
      tenantFormApi.setValues({
        ...row,
        expire_time: row.expire_time ? dayjs(row.expire_time) : undefined,
      });
    } else {
      tenantFormApi.setValues({
        status: 1,
      });
    }
  },
});

const pwdTenantId = ref(0);

const [PwdForm, pwdFormApi] = useVbenForm({
  layout: 'vertical',
  showDefaultActions: false,
  schema: tenantAdminPwdSchema,
});

const [PwdModal, pwdModalApi] = useVbenModal({
  destroyOnClose: true,
  class: 'w-[400px]',
  async onConfirm() {
    const { valid } = await pwdFormApi.validate();
    if (!valid) {
      return;
    }
    pwdModalApi.lock();
    try {
      const { password } = await pwdFormApi.getValues<{ password: string }>();
      await updateTenantAdminPasswordApi(pwdTenantId.value, { password });
      message.success($t('ui.actionMessage.operationSuccess'));
      await pwdModalApi.close();
    } finally {
      pwdModalApi.unlock();
    }
  },
  onOpenChange(isOpen) {
    if (isOpen) {
      pwdFormApi.resetForm();
      const d = pwdModalApi.getData<{ id: number }>();
      pwdTenantId.value = d?.id ?? 0;
    }
  },
});

function onActionClick({ code, row }: OnActionClickParams<TenantResult>) {
  switch (code) {
    case 'delete': {
      deleteTenantsApi([row.id]).then(() => {
        message.success({
          content: $t('ui.actionMessage.deleteSuccess', [row.name]),
          key: 'action_process_msg',
        });
        onRefresh();
      });
      break;
    }
    case 'edit': {
      tenantModalApi.setData(row).open();
      break;
    }
    case 'change_password': {
      pwdModalApi.setData({ id: row.id }).open();
      break;
    }
  }
}

const checkedRows = ref<number[]>([]);
const deleteDisable = ref(true);
const deleteLoading = ref(false);

watch(checkedRows, () => {
  deleteDisable.value = checkedRows.value.length === 0;
});

function onBatchDelete() {
  confirm({
    icon: 'warning',
    content: $t('tenant.confirm.batchDelete'),
  }).then(async () => {
    deleteLoading.value = true;
    try {
      await deleteTenantsApi(checkedRows.value);
      message.success($t('ui.actionMessage.deleteSuccess'));
      checkedRows.value = [];
      onRefresh();
    } catch (e) {
      console.error(e);
    } finally {
      deleteLoading.value = false;
    }
  });
}
</script>

<template>
  <Page auto-content-height>
    <Grid>
      <template #toolbar-actions>
        <VbenButton
          v-access:code="'tenant:management:add'"
          @click="
            () => {
              loadPackageOptions();
              tenantModalApi.setData(null).open();
            }
          "
        >
          <MaterialSymbolsAdd class="size-5" />
          {{ $t('ui.actionTitle.create', [$t('tenant.entity.tenant')]) }}
        </VbenButton>
        <VbenButton
          v-access:code="'tenant:management:del'"
          :disabled="deleteDisable"
          :loading="deleteLoading"
          class="ml-2"
          variant="destructive"
          @click="onBatchDelete"
        >
          {{ $t('tenant.action.batchDelete') }}
        </VbenButton>
      </template>
    </Grid>
    <TenantModal :title="tenantModalTitle">
      <TenantForm />
    </TenantModal>
    <PwdModal :title="$t('tenant.action.changeAdminPwd')">
      <PwdForm />
    </PwdModal>
  </Page>
</template>
