import type { RouteRecordRaw } from 'vue-router';

import { $t } from '#/locales';

const routes: RouteRecordRaw[] = [
  {
    name: 'CopyrightProject',
    path: '/project',
    meta: {
      title: $t('project.menu.root'),
      icon: 'mdi:book-education-outline',
      order: 50,
    },
    children: [
      {
        name: 'CopyrightTrainingList',
        path: '/project/training/list',
        component: () => import('#/views/project/training/list/index.vue'),
        meta: {
          title: $t('project.menu.trainingList'),
          icon: 'mdi:format-list-bulleted',
        },
      },
      {
        name: 'CopyrightTrainingForm',
        path: '/project/training/form',
        component: () => import('#/views/project/training/form/index.vue'),
        meta: {
          title: $t('project.menu.trainingForm'),
          hideInMenu: true,
          activePath: '/project/training/list',
        },
      },
    ],
  },
];

export default routes;
