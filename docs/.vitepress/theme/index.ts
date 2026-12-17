import type { Theme } from 'vitepress';
import Layout from './Layout.vue';
import './tokens.css';

import PagefindSearch from './PagefindSearch.vue';
import BrandPlanTable from '../../../components/BrandPlanTable.vue';
import EvidenceGallery from '../../../components/EvidenceGallery.vue';
import DataVisualCharts from '../../../components/DataVisualCharts.vue';
import BrandDirectoryList from '../../../components/BrandDirectoryList.vue';
import DecisionToolsSuite from '../../../components/DecisionToolsSuite.vue';

export default {
  Layout,
  enhanceApp({ app }) {
    app.component('PagefindSearch', PagefindSearch);
    app.component('BrandPlanTable', BrandPlanTable);
    app.component('EvidenceGallery', EvidenceGallery);
    app.component('DataVisualCharts', DataVisualCharts);
    app.component('BrandDirectoryList', BrandDirectoryList);
    app.component('DecisionToolsSuite', DecisionToolsSuite);
  },
} satisfies Theme;
