<script setup lang="ts">
import { computed, ref } from 'vue';
import {
  getBrand,
  getBrandPlans,
  formatPrice,
  SITE_META,
  trackCtaClick,
} from '../docs/.vitepress/data';

const props = defineProps<{
  brandSlug: string;
  showCta?: boolean;
}>();

const copied = ref(false);
const brand = computed(() => getBrand(props.brandSlug));
const brandPlans = computed(() => getBrandPlans(props.brandSlug));

function copyCode(code: string): void {
  if (typeof navigator !== 'undefined' && navigator.clipboard) {
    navigator.clipboard.writeText(code).catch(() => {});
  }
  copied.value = true;
  setTimeout(() => (copied.value = false), 2000);
}
</script>

<template>
  <section v-if="brand" class="ct-plan-block">
    <div class="ct-plan-block__head">
      <div>
        <h3 class="ct-plan-block__title">{{ brand.name }} 收录套餐明细表</h3>
        <p class="ct-plan-block__sub">
          展示顺序固定为：月付 → 季付/半年付 → 年付 → 一次性；年付折合月价为换算参考，不代表支持按月付款。数据来源：{{ brand.sourceFile }}（最近核对：{{ brand.dataUpdatedAt }}）。
        </p>
      </div>
      <div v-if="brand.promoCode" class="ct-promo-pill">
        <span>优惠码：</span>
        <code>{{ brand.promoCode }}</code>
        <button type="button" class="ct-copy-btn" @click="copyCode(brand.promoCode)">
          {{ copied ? '已复制' : '复制' }}
        </button>
      </div>
    </div>

    <div class="ct-table-wrap">
      <table class="ct-table">
        <thead>
          <tr>
            <th>套餐名称</th>
            <th>付款周期</th>
            <th>实际付款</th>
            <th>折合月均</th>
            <th>流量与周期</th>
            <th>名义单价（元/GB）</th>
            <th>说明与权益</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="p in brandPlans" :key="p.planId">
            <td><strong>{{ p.name }}</strong></td>
            <td>
              <span
                class="ct-badge"
                :class="p.billingCycle === '月付' ? 'ct-badge--primary' : p.billingCycle === '一次性' ? 'ct-badge--coral' : 'ct-badge--neutral'"
              >
                {{ p.billingCycle }}
              </span>
            </td>
            <td class="ct-num"><strong>{{ formatPrice(p.priceCny) }}</strong></td>
            <td class="ct-num">
              <template v-if="p.monthlyEquivalentCny !== null">
                {{ formatPrice(p.monthlyEquivalentCny) }}/月
              </template>
              <template v-else>—</template>
            </td>
            <td class="ct-num">{{ p.trafficLabel }}（{{ p.trafficReset }}）</td>
            <td class="ct-num">
              <template v-if="p.unitPricePerGb !== null">¥{{ p.unitPricePerGb.toFixed(3) }}/GB</template>
              <template v-else>缺少口径/不计算</template>
            </td>
            <td class="ct-plan-note">
              <span v-if="p.deviceLimit">{{ p.deviceLimit }}；</span>
              <span v-if="p.lineType">{{ p.lineType }}；</span>
              <span v-if="p.discountNote">{{ p.discountNote }}</span>
              <span v-else-if="!p.deviceLimit && !p.lineType">以结账页实时条款为准</span>
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <div v-if="showCta !== false && brand.affiliateUrl" class="ct-plan-cta">
      <div class="ct-plan-cta__left">
        <span class="ct-badge" :class="brand.isPrimarySpotlight ? 'ct-badge--coral' : 'ct-badge--primary'">
          {{ brand.isPrimarySpotlight ? '本站唯一主推入口' : '品牌推广注册入口' }}
        </span>
        <span class="ct-plan-cta__disc">{{ SITE_META.disclosure }}</span>
      </div>
      <a
        :href="brand.affiliateUrl"
        target="_blank"
        rel="nofollow sponsored noopener"
        class="ct-btn"
        :class="brand.isPrimarySpotlight ? 'ct-btn--coral' : 'ct-btn--primary'"
        @click="trackCtaClick(brand.slug, 'plan-table')"
      >
        前往 {{ brand.name }} 注册页 ↗
      </a>
    </div>
  </section>
</template>

<style scoped>
.ct-plan-block {
  margin: 22px 0;
}

.ct-plan-block__head {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: flex-start;
  gap: 12px;
  margin-bottom: 10px;
}

.ct-plan-block__title {
  margin: 0 !important;
  font-size: 17px !important;
}

.ct-plan-block__sub {
  margin: 4px 0 0 !important;
  font-size: 12.5px;
  color: var(--ct-ink-muted);
}

.ct-promo-pill {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  background: var(--ct-coral-soft);
  border: 1px solid var(--ct-coral-border);
  border-radius: 999px;
  padding: 5px 12px;
  font-size: 13px;
}

.ct-promo-pill code {
  background: #ffffff;
  color: var(--ct-coral);
  font-weight: 800;
  padding: 1px 7px;
  border-radius: 4px;
}

.ct-copy-btn {
  border: none;
  background: var(--ct-coral);
  color: #ffffff;
  border-radius: 999px;
  padding: 3px 9px;
  font-size: 11.5px;
  font-weight: 600;
  cursor: pointer;
}

.ct-plan-note {
  font-size: 12.5px;
  color: var(--ct-ink-muted);
  min-width: 180px;
}

.ct-plan-cta {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  gap: 12px;
  padding: 14px 16px;
  background: var(--ct-bg-soft);
  border: 1px solid var(--ct-border);
  border-radius: var(--ct-radius);
}

.ct-plan-cta__left {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px;
}

.ct-plan-cta__disc {
  font-size: 12.5px;
  color: var(--ct-ink-muted);
}
</style>
