import type { RouteRecordRaw } from 'vue-router';

import { $t } from '#/locales';

const routes: RouteRecordRaw[] = [
  {
    name: 'TenantList',
    path: '/tenant/list',
    component: () => import('#/plugins/tenant/views/list/index.vue'),
    meta: {
      title: $t('tenant.menu.list'),
      icon: 'mdi:office-building',
    },
  },
  {
    name: 'TenantPackage',
    path: '/tenant/package',
    component: () => import('#/plugins/tenant/views/package/index.vue'),
    meta: {
      title: $t('tenant.menu.package'),
      icon: 'mdi:package-variant',
    },
  },
];

export default routes;
