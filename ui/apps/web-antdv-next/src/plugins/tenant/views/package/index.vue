<script lang="ts" setup>
import type { VbenFormProps } from '@vben/common-ui';

import type { OnActionClickParams, VxeTableGridOptions } from '#/adapter/vxe-table';
import type { SysMenuTreeResult } from '#/api';
import type {
  CreateTenantPackageParams,
  TenantPackageResult,
  UpdateTenantPackageParams,
} from '#/plugins/tenant/api';

import { onMounted, ref } from 'vue';

import { useAccess } from '@vben/access';
import { Page, useVbenModal, VbenButton } from '@vben/common-ui';
import { MaterialSymbolsAdd } from '@vben/icons';
import { $t } from '@vben/locales';

import { message } from 'antdv-next';

import { useVbenForm } from '#/adapter/form';
import { useVbenVxeGrid } from '#/adapter/vxe-table';
import { getSysMenuTreeApi } from '#/api';
import {
  createTenantPackageApi,
  deleteTenantPackageApi,
  getTenantPackageDetailApi,
  getTenantPackageListApi,
  updateTenantPackageApi,
} from '#/plugins/tenant/api';

import { packageFormSchema, querySchema, useColumns } from './data';

const { hasAccessByCodes } = useAccess();

const columnAccess = {
  edit: hasAccessByCodes(['tenant:package:edit']),
  del: hasAccessByCodes(['tenant:package:del']),
};

const menuTreeData = ref<SysMenuTreeResult[]>([]);
const checkedMenuKeys = ref<number[]>([]);
const checkStrictly = ref(true);

const formOptions: VbenFormProps = {
  collapsed: true,
  showCollapseButton: true,
  submitButtonOptions: {
    content: $t('common.form.query'),
  },
  schema: querySchema,
};

const gridOptions: VxeTableGridOptions<TenantPackageResult> = {
  rowConfig: {
    keyField: 'id',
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
        return await getTenantPackageListApi({
          page: page.currentPage,
          size: page.pageSize,
          ...formValues,
        });
      },
    },
  },
};

const [Grid, gridApi] = useVbenVxeGrid({ formOptions, gridOptions });

function onRefresh() {
  gridApi.query();
}

async function loadMenuTree() {
  menuTreeData.value = await getSysMenuTreeApi({ status: 1 });
}

onMounted(() => {
  loadMenuTree();
});

const editingId = ref(0);
const isPackageEdit = ref(false);

const [PackageForm, packageFormApi] = useVbenForm({
  layout: 'vertical',
  showDefaultActions: false,
  schema: packageFormSchema,
});

const [PackageModal, packageModalApi] = useVbenModal({
  destroyOnClose: true,
  class: 'w-[640px]',
  async onConfirm() {
    const { valid } = await packageFormApi.validate();
    if (!valid) {
      return;
    }
    packageModalApi.lock();
    try {
      const raw = await packageFormApi.getValues<{
        name: string;
        sort: number;
        status: number;
        remark?: string | null;
      }>();
      const menus = (checkedMenuKeys.value || []).map((k) => Number(k));
      if (editingId.value) {
        const payload: UpdateTenantPackageParams = {
          name: raw.name,
          sort: Number(raw.sort),
          status: Number(raw.status),
          remark: raw.remark ?? null,
          menus,
        };
        await updateTenantPackageApi(editingId.value, payload);
      } else {
        const payload: CreateTenantPackageParams = {
          name: raw.name,
          sort: Number(raw.sort),
          status: Number(raw.status),
          remark: raw.remark ?? null,
          menus,
        };
        await createTenantPackageApi(payload);
      }
      message.success($t('ui.actionMessage.operationSuccess'));
      await packageModalApi.close();
      onRefresh();
    } finally {
      packageModalApi.unlock();
    }
  },
  async onOpenChange(isOpen) {
    if (!isOpen) {
      return;
    }
    const row = packageModalApi.getData() as TenantPackageResult | null | undefined;
    packageFormApi.resetForm();
    editingId.value = row?.id ?? 0;
    isPackageEdit.value = !!row?.id;
    checkedMenuKeys.value = [];
    if (row?.id) {
      const detail = await getTenantPackageDetailApi(row.id);
      packageFormApi.setValues({
        name: detail.name,
        sort: detail.sort,
        status: detail.status,
        remark: detail.remark,
      });
      checkedMenuKeys.value = [...(detail.menu_ids || [])];
    } else {
      packageFormApi.setValues({
        sort: 999,
        status: 1,
      });
    }
  },
});

function onActionClick({ code, row }: OnActionClickParams<TenantPackageResult>) {
  switch (code) {
    case 'delete': {
      deleteTenantPackageApi(row.id).then(() => {
        message.success({
          content: $t('ui.actionMessage.deleteSuccess', [row.name]),
          key: 'action_process_msg',
        });
        onRefresh();
      });
      break;
    }
    case 'edit': {
      packageModalApi.setData(row).open();
      break;
    }
  }
}

</script>

<template>
  <Page auto-content-height>
    <Grid>
      <template #toolbar-actions>
        <VbenButton
          v-access:code="'tenant:package:add'"
          @click="
            () => {
              loadMenuTree();
              packageModalApi.setData(null).open();
            }
          "
        >
          <MaterialSymbolsAdd class="size-5" />
          {{ $t('ui.actionTitle.create', [$t('tenant.entity.package')]) }}
        </VbenButton>
      </template>
    </Grid>
    <PackageModal
      :title="
        isPackageEdit
          ? $t('ui.actionTitle.edit', [$t('tenant.entity.package')])
          : $t('ui.actionTitle.create', [$t('tenant.entity.package')])
      "
    >
      <PackageForm />
      <div class="mt-4">
        <div class="mb-2 font-medium">
          {{ $t('tenant.package.menuTree') }}
        </div>
        <a-radio-group
          v-model:value="checkStrictly"
          button-style="solid"
          class="mb-2"
          size="small"
        >
          <a-radio-button :value="true">
            {{ $t('tenant.package.checkStrict') }}
          </a-radio-button>
          <a-radio-button :value="false">
            {{ $t('tenant.package.checkLinked') }}
          </a-radio-button>
        </a-radio-group>
        <div class="max-h-[320px] overflow-y-auto rounded border border-border p-2">
          <a-tree
            v-if="menuTreeData.length"
            :key="String(checkStrictly)"
            v-model:checked-keys="checkedMenuKeys"
            checkable
            :check-strictly="checkStrictly"
            :field-names="{ title: 'title', key: 'id' }"
            :tree-data="menuTreeData"
            default-expand-all
          />
          <a-empty v-else :description="$t('tenant.package.emptyMenuTree')" />
        </div>
      </div>
    </PackageModal>
  </Page>
</template>
