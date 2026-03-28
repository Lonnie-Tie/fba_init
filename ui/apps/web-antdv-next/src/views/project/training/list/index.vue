<script lang="ts" setup>
import type { VbenFormProps } from '@vben/common-ui';

import type {
  OnActionClickParams,
  VxeTableGridOptions,
} from '#/adapter/vxe-table';
import type { CopyrightTrainingItem } from '#/api/project';

import { computed, ref } from 'vue';
import { useRouter } from 'vue-router';

import { useAccess } from '@vben/access';
import { confirm, Page, useVbenModal, VbenButton } from '@vben/common-ui';
import { MaterialSymbolsAdd } from '@vben/icons';
import { $t } from '@vben/locales';

import dayjs from 'dayjs';
import { message } from 'antdv-next';

import { useVbenVxeGrid } from '#/adapter/vxe-table';
import {
  closeCopyrightTrainingApi,
  deleteCopyrightTrainingApi,
  getCopyrightTrainingListApi,
  publishCopyrightTrainingApi,
  unpublishCopyrightTrainingApi,
} from '#/api/project';

import { querySchema, useColumns } from './data';

const router = useRouter();
const { hasAccessByCodes } = useAccess();

const qrRow = ref<CopyrightTrainingItem | null>(null);

function fullH5Url(row: CopyrightTrainingItem): string {
  const u = row.h5_entry_url || '';
  if (!u) {
    return '';
  }
  if (u.startsWith('http')) {
    return u;
  }
  const origin = window.location.origin;
  return `${origin}${u.startsWith('/') ? '' : '/'}${u}`;
}

const qrImgSrc = computed(() => {
  const url = qrRow.value ? fullH5Url(qrRow.value) : '';
  if (!url) {
    return '';
  }
  return `https://api.qrserver.com/v1/create-qr-code/?size=220x220&data=${encodeURIComponent(url)}`;
});

const formOptions: VbenFormProps = {
  collapsed: true,
  showCollapseButton: true,
  submitButtonOptions: {
    content: $t('common.form.query'),
  },
  schema: querySchema,
};

const gridOptions: VxeTableGridOptions<CopyrightTrainingItem> = {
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
  columns: useColumns(onActionClick),
  proxyConfig: {
    ajax: {
      query: async ({ page }, formValues: Record<string, any>) => {
        const { deadlineRange, ...rest } = formValues || {};
        const params: Record<string, any> = {
          page: page.currentPage,
          size: page.pageSize,
          ...rest,
        };
        if (deadlineRange?.length === 2) {
          params.deadline_start = dayjs(deadlineRange[0]).format('YYYY-MM-DD');
          params.deadline_end = dayjs(deadlineRange[1]).format('YYYY-MM-DD');
        }
        return await getCopyrightTrainingListApi(params);
      },
    },
  },
};

const [Grid, gridApi] = useVbenVxeGrid({ formOptions, gridOptions });

function onRefresh() {
  gridApi.query();
}

function onActionClick({ code, row }: OnActionClickParams<CopyrightTrainingItem>) {
  switch (code) {
    case 'delete': {
      deleteCopyrightTrainingApi(row.id).then(() => {
        message.success($t('ui.actionMessage.deleteSuccess', [row.customer_project]));
        onRefresh();
      });
      break;
    }
    case 'detail': {
      router.push({ name: 'CopyrightTrainingForm', query: { id: String(row.id) } });
      break;
    }
    case 'publish': {
      publishCopyrightTrainingApi(row.id).then(() => {
        message.success($t('ui.actionMessage.operationSuccess'));
        onRefresh();
      });
      break;
    }
    case 'unpublish': {
      unpublishCopyrightTrainingApi(row.id).then(() => {
        message.success($t('ui.actionMessage.operationSuccess'));
        onRefresh();
      });
      break;
    }
    case 'close': {
      confirm({ icon: 'warning', content: '确认结项该项目？' }).then(() => {
        closeCopyrightTrainingApi(row.id).then(() => {
          message.success($t('ui.actionMessage.operationSuccess'));
          onRefresh();
        });
      });
      break;
    }
  }
}

function openQr(row: CopyrightTrainingItem) {
  qrRow.value = row;
  qrModalApi.open();
}

const [QrModal, qrModalApi] = useVbenModal({
  footer: false,
  class: 'w-[400px]',
});
</script>

<template>
  <Page auto-content-height>
    <Grid>
      <template #toolbar-actions>
        <VbenButton
          v-if="hasAccessByCodes(['copyright:project:add'])"
          @click="router.push({ name: 'CopyrightTrainingForm' })"
        >
          <MaterialSymbolsAdd class="size-5" />
          {{ $t('ui.actionTitle.create', [$t('project.menu.trainingList')]) }}
        </VbenButton>
      </template>
      <template #h5_qr="{ row }">
        <a
          v-if="row.publish_status === 1 && fullH5Url(row)"
          class="text-primary"
          @click.prevent="openQr(row)"
        >
          二维码
        </a>
        <span v-else>—</span>
      </template>
    </Grid>
    <QrModal :title="$t('project.training.qrTitle')">
      <div v-if="qrRow" class="text-center">
        <div class="text-lg font-semibold">{{ qrRow.customer_project }}</div>
        <div class="mt-1 text-muted-foreground">
          {{ $t('project.training.projectNo') }}: {{ qrRow.project_no }}
        </div>
        <div class="mt-4 flex justify-center">
          <img
            v-if="qrImgSrc"
            :alt="$t('project.training.qrTitle')"
            class="rounded border border-border"
            :src="qrImgSrc"
          />
        </div>
        <div class="mt-3 text-sm text-muted-foreground">
          {{ $t('project.training.qrHint') }}
        </div>
        <a-button class="mt-6 w-full" type="primary" @click="qrModalApi.close()">
          关闭
        </a-button>
      </div>
    </QrModal>
  </Page>
</template>
