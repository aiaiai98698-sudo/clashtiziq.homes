<script setup lang="ts">
import { computed, ref } from 'vue';
import { brands, plans, SITE_META, trackCtaClick } from '../docs/.vitepress/data';

const props = withDefaults(
  defineProps<{
    limit?: number;
    showFilters?: boolean;
  }>(),
  { showFilters: true }
);

const activeFilter = ref<'all' | 'featured' | 'evidence' | 'clash' | 'onetime' | 'yearly'>('all');
const keyword = ref('');

const filterTabs = [
  { id: 'all', label: `全部收录（${brands.length}）` },
  { id: 'featured', label: '主推与重点（15）' },
  { id: 'evidence', label: `含实测截图（${brands.filter((b) => b.hasMeasuredEvidence).length}）` },
  { id: 'clash', label: '支持 Clash 订阅' },
  { id: 'yearly', label: '含年付套餐' },
  { id: 'onetime', label: '含不限时/一次性' },
] as const;

const filteredBrands = computed(() => {
  const kw = keyword.value.trim().toLowerCase();
  const list = brands.filter((b) => {
    const bPlans = plans.filter((p) => p.brandId === b.slug);
    if (activeFilter.value === 'featured' && b.displayOrder > 15) return false;
    if (activeFilter.value === 'evidence' && !b.hasMeasuredEvidence) return false;
    if (activeFilter.value === 'clash' && b.supportsClash !== '支持') return false;
    if (activeFilter.value === 'yearly' && !bPlans.some((p) => p.billingCycle === '年付')) return false;
    if (activeFilter.value === 'onetime' && !bPlans.some((p) => p.billingCycle === '一次性')) return false;
    if (kw) {
      const hay = `${b.name} ${b.slug} ${b.researchFocus} ${b.networkLines.join(' ')} ${b.protocols.join(' ')}`.toLowerCase();
      if (!hay.includes(kw)) return false;
    }
    return true;
  });
  return props.limit ? list.slice(0, props.limit) : list;
});

function planCount(slug: string): number {
  return plans.filter((p) => p.brandId === slug).length;
}
</script>

<template>
  <section class="ct-dir">
    <div v-if="showFilters" class="ct-dir__controls">
      <div class="ct-dir__tabs" role="tablist" aria-label="品牌目录筛选条件">
        <button
          v-for="tab in filterTabs"
          :key="tab.id"
          type="button"
          class="ct-dir__tab"
          :class="{ 'is-active': activeFilter === tab.id }"
          @click="activeFilter = tab.id"
        >
          {{ tab.label }}
        </button>
      </div>
      <input
        v-model="keyword"
        type="search"
        class="ct-dir__search"
        placeholder="筛选品牌、协议或线路（如 VLESS / IEPL）"
        aria-label="筛选机场品牌"
      />
    </div>

    <div class="ct-disclosure">
      排序说明：默认展示序按商业编辑目录（光速云为唯一主推）呈现，<strong>并非实测性能或速度排行榜</strong>。{{ SITE_META.disclosure }}
    </div>

    <div v-if="filteredBrands.length === 0" class="ct-card ct-card--soft">
      当前筛选条件下暂无匹配品牌，请点击「全部收录」或清空搜索词。
    </div>

    <ol v-else class="ct-brand-list">
      <li
        v-for="b in filteredBrands"
        :key="b.slug"
        class="ct-brand-row"
        :class="{ 'is-spotlight': b.isPrimarySpotlight }"
      >
        <div class="ct-brand-row__rank ct-num">
          {{ String(b.displayOrder).padStart(2, '0') }}
        </div>

        <div class="ct-brand-row__body">
          <div class="ct-brand-row__head">
            <a :href="b.canonicalUrl" class="ct-brand-row__name">{{ b.name }}</a>
            <span
              class="ct-badge"
              :class="b.isPrimarySpotlight ? 'ct-badge--coral' : b.tier === '重点推荐' ? 'ct-badge--primary' : 'ct-badge--neutral'"
            >
              {{ b.isPrimarySpotlight ? '唯一主推' : b.tier }}
            </span>
            <span v-if="b.hasMeasuredEvidence" class="ct-badge ct-badge--success">
              含实测截图（{{ b.evidenceIds.length }}）
            </span>
            <span v-else-if="b.verificationState === '历史记录'" class="ct-badge ct-badge--warn">
              历史档案
            </span>
            <span v-if="b.promoCode" class="ct-brand-row__promo">
              优惠码 <code>{{ b.promoCode }}</code>
            </span>
          </div>

          <p class="ct-brand-row__focus">{{ b.researchFocus }} · {{ b.foundedNote }}</p>

          <div class="ct-brand-row__specs">
            <span class="ct-spec-item"><strong>入口价：</strong>{{ b.entryPriceLabel }}</span>
            <span class="ct-spec-item"><strong>套餐数：</strong>{{ planCount(b.slug) }} 档</span>
            <span class="ct-spec-item"><strong>线路：</strong>{{ b.networkLines.slice(0, 2).join(' / ') }}</span>
            <span class="ct-spec-item"><strong>协议：</strong>{{ b.protocols.slice(0, 3).join(' / ') }}</span>
            <span class="ct-spec-item"><strong>Clash 兼容：</strong>{{ b.supportsClash }}</span>
          </div>
        </div>

        <div class="ct-brand-row__actions">
          <a :href="b.canonicalUrl" class="ct-btn ct-btn--outline ct-btn--sm">深度评测</a>
          <a
            v-if="b.affiliateUrl && b.verificationState !== '历史记录'"
            :href="b.affiliateUrl"
            target="_blank"
            rel="nofollow sponsored noopener"
            class="ct-btn ct-btn--sm"
            :class="b.isPrimarySpotlight ? 'ct-btn--coral' : 'ct-btn--primary'"
            @click="trackCtaClick(b.slug, 'brand-directory')"
          >
            注册入口 ↗
          </a>
        </div>
      </li>
    </ol>
  </section>
</template>

<style scoped>
.ct-dir__controls {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  gap: 12px;
  margin-bottom: 12px;
}

.ct-dir__tabs {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
}

.ct-dir__tab {
  border: 1px solid var(--ct-border);
  background: #ffffff;
  color: var(--ct-ink-secondary);
  border-radius: 8px;
  padding: 6px 11px;
  font-size: 13px;
  font-weight: 600;
  cursor: pointer;
}

.ct-dir__tab.is-active {
  background: var(--ct-primary);
  color: #ffffff;
  border-color: var(--ct-primary);
}

.ct-dir__search {
  min-width: 260px;
  flex: 1 1 310px;
  max-width: 360px;
  padding: 8px 12px;
  border: 1px solid var(--ct-border-strong);
  border-radius: 9px;
  font-size: 13.5px;
  background: #ffffff;
  color: var(--ct-ink);
}

.ct-brand-list {
  list-style: none;
  margin: 14px 0 0;
  padding: 0;
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.ct-brand-row {
  display: grid;
  grid-template-columns: 44px 1fr auto;
  align-items: center;
  gap: 16px;
  padding: 16px 18px;
  border: 1px solid var(--ct-border);
  border-radius: var(--ct-radius);
  background: #ffffff;
  transition: border-color 0.16s ease, box-shadow 0.16s ease;
}

.ct-brand-row:hover {
  border-color: var(--ct-primary-border);
  box-shadow: var(--ct-shadow-sm);
}

.ct-brand-row.is-spotlight {
  border: 1.5px solid var(--ct-coral-border);
  background: linear-gradient(120deg, #ffffff 0%, #fff8f9 60%, #f5f7ff 100%);
}

.ct-brand-row__rank {
  width: 40px;
  height: 40px;
  border-radius: 10px;
  background: var(--ct-bg-soft);
  border: 1px solid var(--ct-border);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 15px;
  font-weight: 800;
  color: var(--ct-ink);
}

.ct-brand-row.is-spotlight .ct-brand-row__rank {
  background: var(--ct-coral);
  color: #ffffff;
  border-color: var(--ct-coral);
}

.ct-brand-row__body {
  min-width: 0;
}

.ct-brand-row__head {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 7px;
  margin-bottom: 5px;
}

.ct-brand-row__name {
  font-size: 17px;
  font-weight: 800;
  color: var(--ct-ink);
}

.ct-brand-row__name:hover {
  color: var(--ct-primary);
}

.ct-brand-row__promo {
  font-size: 12px;
  color: var(--ct-ink-muted);
}

.ct-brand-row__promo code {
  background: var(--ct-coral-soft);
  color: var(--ct-coral);
  padding: 1px 6px;
  border-radius: 4px;
  font-weight: 700;
}

.ct-brand-row__focus {
  margin: 0 0 8px !important;
  font-size: 13.5px;
  color: var(--ct-ink-secondary);
}

.ct-brand-row__specs {
  display: flex;
  flex-wrap: wrap;
  gap: 6px 14px;
  font-size: 12.5px;
  color: var(--ct-ink-muted);
}

.ct-spec-item strong {
  color: var(--ct-ink-secondary);
}

.ct-brand-row__actions {
  display: flex;
  flex-direction: column;
  gap: 7px;
  min-width: 112px;
}

@media (max-width: 780px) {
  .ct-brand-row {
    grid-template-columns: 36px 1fr;
    gap: 12px;
    padding: 14px;
  }
  .ct-brand-row__rank {
    width: 34px;
    height: 34px;
    font-size: 13px;
  }
  .ct-brand-row__actions {
    grid-column: 1 / -1;
    flex-direction: row;
  }
  .ct-brand-row__actions .ct-btn {
    flex: 1;
  }
}
</style>
