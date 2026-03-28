<script lang="ts" setup>
import type { OnActionClickParams, VxeTableGridOptions } from '#/adapter/vxe-table';
import type {
  CopyrightFillItem,
  CopyrightHomeworkItem,
  CopyrightQuestionnaireItem,
  CopyrightStudentItem,
  CopyrightSubmissionItem,
} from '#/api/project';

import { computed, onMounted, ref, watch } from 'vue';
import { useRoute, useRouter } from 'vue-router';

import { Page, useVbenModal, VbenButton } from '@vben/common-ui';
import { $t } from '@vben/locales';

import dayjs from 'dayjs';
import { message } from 'antdv-next';

import { useVbenForm } from '#/adapter/form';
import { useVbenVxeGrid } from '#/adapter/vxe-table';
import {
  createCopyrightHomeworkApi,
  createCopyrightQuestionnaireApi,
  createCopyrightStudentApi,
  createCopyrightTrainingApi,
  deleteCopyrightHomeworkApi,
  deleteCopyrightQuestionnaireApi,
  deleteCopyrightStudentApi,
  getCopyrightFillListApi,
  getCopyrightHomeworkListApi,
  getCopyrightQuestionnaireListApi,
  getCopyrightStudentListApi,
  getCopyrightSubmissionListApi,
  getCopyrightTrainingDetailApi,
  importCopyrightStudentsApi,
  publishCopyrightQuestionnaireApi,
  unpublishCopyrightQuestionnaireApi,
  updateCopyrightHomeworkApi,
  updateCopyrightQuestionnaireApi,
  updateCopyrightStudentApi,
  updateCopyrightTrainingApi,
} from '#/api/project';

const route = useRoute();
const router = useRouter();

const trainingId = ref<number>(Number(route.query.id) || 0);

const basicSchema = computed(() => [
  {
    component: 'Input',
    fieldName: 'project_no',
    label: $t('project.training.projectNo'),
    componentProps: {
      disabled: true,
      placeholder: trainingId.value ? undefined : '保存后自动生成',
    },
  },
  {
    component: 'Input',
    fieldName: 'customer_project',
    label: $t('project.training.customerProject'),
    rules: 'required',
  },
  {
    component: 'DatePicker',
    fieldName: 'deadline',
    label: $t('project.training.deadline'),
    componentProps: { class: 'w-full' },
  },
  {
    component: 'Input',
    fieldName: 'persona_agent_key',
    label: '客群画像 Agent',
  },
  {
    component: 'Textarea',
    fieldName: 'remark',
    label: $t('common.table.mark'),
    componentProps: { class: 'w-full' },
  },
]);

const [BasicForm, basicFormApi] = useVbenForm({
  layout: 'vertical',
  showDefaultActions: false,
  wrapperClass: 'grid-cols-1 md:grid-cols-2',
  schema: basicSchema.value,
});

watch(basicSchema, (s) => basicFormApi.setState({ schema: s }));

async function loadDetail() {
  if (!trainingId.value) {
    basicFormApi.resetForm();
    return;
  }
  const d = await getCopyrightTrainingDetailApi(trainingId.value);
  basicFormApi.setValues({
    ...d,
    deadline: d.deadline ? dayjs(d.deadline) : undefined,
  });
}

async function saveBasic() {
  const { valid } = await basicFormApi.validate();
  if (!valid) {
    return;
  }
  const raw = await basicFormApi.getValues<{
    customer_project: string;
    deadline?: unknown;
    persona_agent_key?: string;
    remark?: string;
  }>();
  const payload = {
    customer_project: raw.customer_project,
    deadline: raw.deadline ? dayjs(raw.deadline as any).format('YYYY-MM-DD') : null,
    persona_agent_key: raw.persona_agent_key || null,
    remark: raw.remark || null,
  };
  if (!trainingId.value) {
    const res = await createCopyrightTrainingApi(payload);
    const id = res.id;
    trainingId.value = id;
    await router.replace({ query: { id: String(id) } });
    message.success($t('ui.actionMessage.operationSuccess'));
    await loadDetail();
    refreshSubs();
  } else {
    await updateCopyrightTrainingApi(trainingId.value, payload);
    message.success($t('ui.actionMessage.operationSuccess'));
    await loadDetail();
  }
}

const qTypeTab = ref(1);

const studentGridOptions: VxeTableGridOptions<CopyrightStudentItem> = {
  rowConfig: { keyField: 'id' },
  height: 320,
  pagerConfig: {},
  toolbarConfig: { refresh: true, zoom: true },
  columns: [
    { type: 'seq', width: 50, title: '#' },
    { field: 'student_no', title: '学号' },
    { field: 'name', title: '姓名' },
    {
      field: 'op',
      title: $t('common.table.operation'),
      width: 140,
      cellRender: {
        name: 'CellOperation',
        attrs: { onClick: onStudentAction },
        options: ['edit', 'delete'],
      },
    },
  ],
  proxyConfig: {
    ajax: {
      query: async ({ page }) => {
        if (!trainingId.value) {
          return { items: [], total: 0, page: 1, size: 20, total_pages: 0, links: {} };
        }
        return getCopyrightStudentListApi(trainingId.value, {
          page: page.currentPage,
          size: page.pageSize,
        });
      },
    },
  },
};

const [StudentGrid, studentGridApi] = useVbenVxeGrid({ gridOptions: studentGridOptions });

const qGridOptions: VxeTableGridOptions<CopyrightQuestionnaireItem> = {
  rowConfig: { keyField: 'id' },
  height: 280,
  pagerConfig: {},
  toolbarConfig: { refresh: true, zoom: true },
  columns: [
    { type: 'seq', width: 50 },
    { field: 'title', title: '标题' },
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
      field: 'op',
      title: $t('common.table.operation'),
      width: 220,
      cellRender: {
        name: 'CellOperation',
        attrs: { onClick: onQuestionnaireAction },
        options: ['edit', 'delete', { code: 'pub', text: '发布' }, { code: 'unpub', text: '撤回' }],
      },
    },
  ],
  proxyConfig: {
    ajax: {
      query: async ({ page }) => {
        if (!trainingId.value) {
          return { items: [], total: 0, page: 1, size: 20, total_pages: 0, links: {} };
        }
        return getCopyrightQuestionnaireListApi(trainingId.value, {
          page: page.currentPage,
          size: page.pageSize,
          type: qTypeTab.value,
        });
      },
    },
  },
};

const [QGrid, qGridApi] = useVbenVxeGrid({ gridOptions: qGridOptions });

watch(qTypeTab, () => qGridApi.query());

const hwGridOptions: VxeTableGridOptions<CopyrightHomeworkItem> = {
  rowConfig: { keyField: 'id' },
  height: 280,
  pagerConfig: {},
  toolbarConfig: { refresh: true, zoom: true },
  columns: [
    { type: 'seq', width: 50 },
    { field: 'title', title: '标题' },
    { field: 'sort', title: '排序', width: 80 },
    {
      field: 'op',
      title: $t('common.table.operation'),
      width: 120,
      cellRender: {
        name: 'CellOperation',
        attrs: { onClick: onHomeworkAction },
        options: ['edit', 'delete'],
      },
    },
  ],
  proxyConfig: {
    ajax: {
      query: async ({ page }) => {
        if (!trainingId.value) {
          return { items: [], total: 0, page: 1, size: 20, total_pages: 0, links: {} };
        }
        return getCopyrightHomeworkListApi(trainingId.value, {
          page: page.currentPage,
          size: page.pageSize,
        });
      },
    },
  },
};

const [HwGrid, hwGridApi] = useVbenVxeGrid({ gridOptions: hwGridOptions });

const fillGridOptions: VxeTableGridOptions<CopyrightFillItem> = {
  rowConfig: { keyField: 'id' },
  height: 260,
  pagerConfig: {},
  columns: [
    { type: 'seq', width: 50 },
    { field: 'questionnaire_id', title: '问卷ID', width: 100 },
    { field: 'project_student_id', title: '学员ID', width: 100 },
    { field: 'submitted_at', title: '提交时间', width: 168 },
  ],
  proxyConfig: {
    ajax: {
      query: async ({ page }) => {
        if (!trainingId.value) {
          return { items: [], total: 0, page: 1, size: 20, total_pages: 0, links: {} };
        }
        return getCopyrightFillListApi({
          page: page.currentPage,
          size: page.pageSize,
          training_id: trainingId.value,
        });
      },
    },
  },
};

const [FillGrid] = useVbenVxeGrid({ gridOptions: fillGridOptions });

const subGridOptions: VxeTableGridOptions<CopyrightSubmissionItem> = {
  rowConfig: { keyField: 'id' },
  height: 260,
  pagerConfig: {},
  columns: [
    { type: 'seq', width: 50 },
    { field: 'homework_id', title: '作业ID', width: 100 },
    { field: 'project_student_id', title: '学员ID', width: 100 },
    { field: 'submitted_at', title: '提交时间', width: 168 },
  ],
  proxyConfig: {
    ajax: {
      query: async ({ page }) => {
        if (!trainingId.value) {
          return { items: [], total: 0, page: 1, size: 20, total_pages: 0, links: {} };
        }
        return getCopyrightSubmissionListApi({
          page: page.currentPage,
          size: page.pageSize,
          training_id: trainingId.value,
        });
      },
    },
  },
};

const [SubGrid] = useVbenVxeGrid({ gridOptions: subGridOptions });

function refreshSubs() {
  studentGridApi.query();
  qGridApi.query();
  hwGridApi.query();
}

function onStudentAction({ code, row }: OnActionClickParams<CopyrightStudentItem>) {
  if (code === 'delete') {
    deleteCopyrightStudentApi(row.id).then(() => {
      message.success($t('ui.actionMessage.deleteSuccess', [row.student_no]));
      studentGridApi.query();
    });
  } else if (code === 'edit') {
    studentEditId.value = row.id;
    studentModalApi.setData(row).open();
  }
}

function onQuestionnaireAction({ code, row }: OnActionClickParams<CopyrightQuestionnaireItem>) {
  if (code === 'delete') {
    deleteCopyrightQuestionnaireApi(row.id).then(() => {
      message.success($t('ui.actionMessage.operationSuccess'));
      qGridApi.query();
    });
  } else if (code === 'edit') {
    qEditId.value = row.id;
    qModalApi.setData(row).open();
  } else if (code === 'pub') {
    publishCopyrightQuestionnaireApi(row.id).then(() => {
      message.success($t('ui.actionMessage.operationSuccess'));
      qGridApi.query();
    });
  } else if (code === 'unpub') {
    unpublishCopyrightQuestionnaireApi(row.id).then(() => {
      message.success($t('ui.actionMessage.operationSuccess'));
      qGridApi.query();
    });
  }
}

function onHomeworkAction({ code, row }: OnActionClickParams<CopyrightHomeworkItem>) {
  if (code === 'delete') {
    deleteCopyrightHomeworkApi(row.id).then(() => {
      message.success($t('ui.actionMessage.operationSuccess'));
      hwGridApi.query();
    });
  } else if (code === 'edit') {
    hwEditId.value = row.id;
    hwModalApi.setData(row).open();
  }
}

const studentEditId = ref(0);
const [StudentModalForm, studentFormApi] = useVbenForm({
  showDefaultActions: false,
  schema: [
    { component: 'Input', fieldName: 'student_no', label: '学号', rules: 'required' },
    { component: 'Input', fieldName: 'name', label: '姓名', rules: 'required' },
  ],
});

const [StudentModal, studentModalApi] = useVbenModal({
  async onConfirm() {
    const { valid } = await studentFormApi.validate();
    if (!valid || !trainingId.value) {
      return;
    }
    const v = await studentFormApi.getValues<{ student_no: string; name: string }>();
    studentModalApi.lock();
    try {
      if (studentEditId.value) {
        await updateCopyrightStudentApi(studentEditId.value, v);
      } else {
        await createCopyrightStudentApi(trainingId.value, v);
      }
      message.success($t('ui.actionMessage.operationSuccess'));
      await studentModalApi.close();
      studentGridApi.query();
    } finally {
      studentModalApi.unlock();
    }
  },
  onOpenChange(open) {
    if (open) {
      const d = studentModalApi.getData() as CopyrightStudentItem | null;
      studentFormApi.resetForm();
      studentEditId.value = d?.id || 0;
      if (d) {
        studentFormApi.setValues({ student_no: d.student_no, name: d.name });
      }
    }
  },
});

const qEditId = ref(0);
const [QModalForm, qFormApi] = useVbenForm({
  showDefaultActions: false,
  schema: [
    { component: 'Input', fieldName: 'title', label: '标题', rules: 'required' },
    { component: 'InputNumber', fieldName: 'sort', label: '排序', rules: 'required' },
    {
      component: 'Textarea',
      fieldName: 'prompt_text',
      label: '提示词（占位）',
      componentProps: { class: 'w-full' },
    },
  ],
});

const [QModal, qModalApi] = useVbenModal({
  async onConfirm() {
    const { valid } = await qFormApi.validate();
    if (!valid || !trainingId.value) {
      return;
    }
    const v = await qFormApi.getValues<{ title: string; sort: number; prompt_text?: string }>();
    qModalApi.lock();
    try {
      const body = {
        type: qTypeTab.value,
        title: v.title,
        sort: Number(v.sort),
        schema_payload: null,
        material_url: null,
        prompt_text: v.prompt_text || null,
      };
      if (qEditId.value) {
        await updateCopyrightQuestionnaireApi(qEditId.value, body);
      } else {
        await createCopyrightQuestionnaireApi(trainingId.value, body);
      }
      message.success($t('ui.actionMessage.operationSuccess'));
      await qModalApi.close();
      qGridApi.query();
    } finally {
      qModalApi.unlock();
    }
  },
  onOpenChange(open) {
    if (open) {
      const d = qModalApi.getData() as CopyrightQuestionnaireItem | null;
      qFormApi.resetForm();
      qEditId.value = d?.id || 0;
      if (d) {
        qFormApi.setValues({ title: d.title, sort: d.sort, prompt_text: d.prompt_text || '' });
      } else {
        qFormApi.setValues({ sort: 0 });
      }
    }
  },
});

const hwEditId = ref(0);
const [HwModalForm, hwFormApi] = useVbenForm({
  showDefaultActions: false,
  schema: [
    { component: 'Input', fieldName: 'title', label: '标题', rules: 'required' },
    { component: 'InputNumber', fieldName: 'sort', label: '排序', rules: 'required' },
    {
      component: 'Textarea',
      fieldName: 'description',
      label: '说明',
      componentProps: { class: 'w-full' },
    },
  ],
});

const [HwModal, hwModalApi] = useVbenModal({
  async onConfirm() {
    const { valid } = await hwFormApi.validate();
    if (!valid || !trainingId.value) {
      return;
    }
    const v = await hwFormApi.getValues<{
      title: string;
      sort: number;
      description?: string;
    }>();
    hwModalApi.lock();
    try {
      const body = {
        title: v.title,
        sort: Number(v.sort),
        description: v.description || null,
      };
      if (hwEditId.value) {
        await updateCopyrightHomeworkApi(hwEditId.value, body);
      } else {
        await createCopyrightHomeworkApi(trainingId.value, body);
      }
      message.success($t('ui.actionMessage.operationSuccess'));
      await hwModalApi.close();
      hwGridApi.query();
    } finally {
      hwModalApi.unlock();
    }
  },
  onOpenChange(open) {
    if (open) {
      const d = hwModalApi.getData() as CopyrightHomeworkItem | null;
      hwFormApi.resetForm();
      hwEditId.value = d?.id || 0;
      if (d) {
        hwFormApi.setValues({
          title: d.title,
          sort: d.sort,
          description: d.description || '',
        });
      } else {
        hwFormApi.setValues({ sort: 0 });
      }
    }
  },
});

async function onImportFile(e: Event) {
  const input = e.target as HTMLInputElement;
  const file = input.files?.[0];
  input.value = '';
  if (!file || !trainingId.value) {
    return;
  }
  const res = await importCopyrightStudentsApi(trainingId.value, file);
  message.info(`成功 ${res.success_count}，失败 ${res.fail_count}`);
  if (res.errors?.length) {
    console.warn(res.errors);
  }
  studentGridApi.query();
}

onMounted(async () => {
  await loadDetail();
  if (trainingId.value) {
    refreshSubs();
  }
});
</script>

<template>
  <Page auto-content-height>
    <div class="mb-4">
      <VbenButton class="mr-2" @click="router.back()">返回</VbenButton>
      <VbenButton type="primary" @click="saveBasic">保存基础信息</VbenButton>
    </div>
    <a-card :title="$t('project.training.basicInfo')" class="mb-4">
      <BasicForm />
    </a-card>
    <template v-if="trainingId">
      <a-card :title="$t('project.training.students')" class="mb-4">
        <div class="mb-2 flex gap-2">
          <VbenButton @click="studentModalApi.setData(null).open()">新增学员</VbenButton>
          <label class="inline-flex cursor-pointer items-center text-sm text-primary">
            <input accept=".csv,text/csv" class="sr-only" type="file" @change="onImportFile" />
            <span>{{ $t('project.training.importCsv') }}</span>
          </label>
        </div>
        <StudentGrid />
      </a-card>
      <a-card :title="$t('project.training.questionnaires')" class="mb-4">
        <a-radio-group v-model:value="qTypeTab" button-style="solid" class="mb-2">
          <a-radio-button :value="1">{{ $t('project.training.typeSurvey') }}</a-radio-button>
          <a-radio-button :value="2">{{ $t('project.training.typeInterview') }}</a-radio-button>
          <a-radio-button :value="3">{{ $t('project.training.typeEval') }}</a-radio-button>
        </a-radio-group>
        <VbenButton class="mb-2 mr-2" @click="qModalApi.setData(null).open()">新增问卷</VbenButton>
        <QGrid />
      </a-card>
      <a-card :title="$t('project.training.midPhase')" class="mb-4">
        <a-alert :message="$t('project.training.personaHint')" class="mb-2" type="info" />
        <div class="min-h-[120px] rounded border border-dashed border-border p-4 text-muted-foreground">
          {{ $t('project.training.materialPlaceholder') }}
        </div>
      </a-card>
      <a-card :title="$t('project.training.homework')" class="mb-4">
        <VbenButton class="mb-2" @click="hwModalApi.setData(null).open()">新增作业</VbenButton>
        <HwGrid />
      </a-card>
      <a-card :title="$t('project.training.fills')" class="mb-4">
        <FillGrid />
      </a-card>
      <a-card :title="$t('project.training.submissions')">
        <SubGrid />
      </a-card>
    </template>
    <a-alert
      v-else
      message="请先填写客户项目并点击「保存基础信息」创建项目，再管理学员与问卷。"
      type="warning"
    />
    <StudentModal title="学员">
      <StudentModalForm />
    </StudentModal>
    <QModal title="问卷">
      <QModalForm />
    </QModal>
    <HwModal title="作业">
      <HwModalForm />
    </HwModal>
  </Page>
</template>
