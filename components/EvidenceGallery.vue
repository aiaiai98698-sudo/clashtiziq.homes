<script setup lang="ts">
import { computed, ref } from 'vue';
import { evidences, getBrandEvidence, getBrand } from '../docs/.vitepress/data';
import type { EvidenceRecord } from '../schemas/types';

const props = defineProps<{
  brandSlug?: string;
  limit?: number;
  title?: string;
}>();

const activeImage = ref<EvidenceRecord | null>(null);

const items = computed<EvidenceRecord[]>(() => {
  const base = props.brandSlug ? getBrandEvidence(props.brandSlug) : evidences;
  return props.limit ? base.slice(0, props.limit) : base;
});

const brandName = computed(() => (props.brandSlug ? getBrand(props.brandSlug)?.name || props.brandSlug : '全站'));
</script>

<template>
  <section class="obs-frame">
    <div class="obs-frame__head">
      <div>
        <h3 class="obs-frame__title">{{ title || `${brandName} · 真实网络测试与解锁原始截图证据` }}</h3>
        <p class="obs-frame__sub">
          完整保留原始测试截图内的测试时间、测试工具、节点协议及异常/0B节点，不作删减美化。单次测试仅代表当次环境表现。
        </p>
      </div>
      <span class="obs-pill" :class="items.length > 0 ? 'obs-pill--ok' : 'obs-pill--unknown'">
        {{ items.length > 0 ? `本站保留原始截图 · ${items.length} 份` : '尚未实测 / 无原始截图' }}
      </span>
    </div>

    <div v-if="items.length === 0" class="obs-empty">
      <p>
        当前数据库尚未收录 <strong>{{ brandName }}</strong> 的原始测速或解锁截图证据。依据本站数据治理规范，没有原始测试证据的品牌不生成虚构测速曲线或模拟解锁矩阵；请参考套餐参数、客户端兼容性与购前风险清单综合评估。
      </p>
    </div>

    <div v-else class="obs-grid">
      <figure v-for="ev in items" :key="ev.evidenceId" class="obs-card">
        <div class="obs-card__meta">
          <span class="obs-pill obs-pill--ok">{{ ev.evidenceId }}</span>
          <span class="obs-card__brand">{{ ev.brandName }}</span>
          <span class="obs-card__proto">{{ ev.protocolDisplayed }}</span>
        </div>

        <button
          type="button"
          class="obs-img-btn"
          :aria-label="`放大查看 ${ev.title}`"
          @click="activeImage = ev"
        >
          <img
            :src="ev.thumbPath || ev.imagePath"
            :alt="ev.altText"
            :width="ev.thumbWidth || ev.width"
            :height="ev.thumbHeight || ev.height"
            loading="lazy"
            decoding="async"
            class="obs-img"
          />
          <span class="obs-img-zoom">点击放大原图</span>
        </button>

        <figcaption class="obs-cap">
          <div class="obs-cap__title">{{ ev.title }}</div>
          <div class="obs-cap__row">测试时间：{{ ev.testedAt }}</div>
          <div class="obs-cap__row">测试环境：{{ ev.ispBackend }}（{{ ev.toolFamily }}）</div>
          <p class="obs-cap__sum">{{ ev.nodeSummary }}</p>
        </figcaption>
      </figure>
    </div>

    <div class="obs-frame__foot">
      <span>口径说明：单日单点快照不代表全时段晚高峰稳定性，不同时间/后端样本不作直接性能排名。</span>
      <span class="obs-watermark">证据归档：clash梯子全 · clashtiziq.homes</span>
    </div>

    <!-- Lightbox Modal -->
    <div v-if="activeImage" class="obs-lightbox" role="dialog" aria-modal="true" @click.self="activeImage = null">
      <div class="obs-lightbox__box">
        <div class="obs-lightbox__bar">
          <strong>{{ activeImage.title }}</strong>
          <button type="button" class="ct-btn ct-btn--outline ct-btn--sm" @click="activeImage = null">关闭</button>
        </div>
        <div class="obs-lightbox__scroll">
          <img
            :src="activeImage.imagePath"
            :alt="activeImage.altText"
            :width="activeImage.width"
            :height="activeImage.height"
          />
        </div>
        <p class="obs-lightbox__cap">{{ activeImage.caption }}</p>
      </div>
    </div>
  </section>
</template>

<style scoped>
.obs-empty {
  background: var(--obs-panel);
  border: 1px dashed var(--obs-border);
  border-radius: 10px;
  padding: 18px;
  color: var(--obs-muted);
  font-size: 14px;
}

.obs-empty p {
  margin: 0;
}

.obs-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
  gap: 16px;
}

.obs-card {
  margin: 0;
  background: var(--obs-panel);
  border: 1px solid var(--obs-border);
  border-radius: 12px;
  padding: 12px;
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.obs-card__meta {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 6px;
  font-size: 12px;
}

.obs-card__brand {
  font-weight: 700;
  color: var(--obs-ink);
}

.obs-card__proto {
  margin-left: auto;
  font-family: var(--ct-font-mono);
  font-size: 11px;
  color: var(--obs-data);
}

.obs-img-btn {
  position: relative;
  display: block;
  width: 100%;
  padding: 0;
  border: 1px solid var(--obs-grid);
  border-radius: 8px;
  overflow: hidden;
  background: #0b1120;
  cursor: zoom-in;
  max-height: 290px;
}

.obs-img {
  display: block;
  width: 100%;
  height: auto;
  object-fit: cover;
  object-position: top;
}

.obs-img-zoom {
  position: absolute;
  right: 8px;
  bottom: 8px;
  background: rgba(16, 24, 39, 0.85);
  color: #f1f5f9;
  font-size: 11px;
  padding: 3px 8px;
  border-radius: 999px;
  border: 1px solid rgba(148, 163, 184, 0.35);
}

.obs-cap__title {
  font-size: 13.5px;
  font-weight: 700;
  color: var(--obs-ink);
  margin-bottom: 4px;
}

.obs-cap__row {
  font-size: 11.5px;
  color: var(--obs-muted);
  line-height: 1.5;
}

.obs-cap__sum {
  margin: 6px 0 0 !important;
  font-size: 12px;
  color: #cbd5e1;
  line-height: 1.55;
}

.obs-lightbox {
  position: fixed;
  inset: 0;
  z-index: 120;
  background: rgba(2, 6, 23, 0.84);
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 18px;
}

.obs-lightbox__box {
  background: var(--obs-bg);
  border: 1px solid var(--obs-border);
  border-radius: 14px;
  max-width: 1020px;
  width: 100%;
  max-height: 92vh;
  display: flex;
  flex-direction: column;
  overflow: hidden;
}

.obs-lightbox__bar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 10px;
  padding: 12px 16px;
  border-bottom: 1px solid var(--obs-grid);
  color: var(--obs-ink);
  font-size: 14px;
}

.obs-lightbox__scroll {
  overflow: auto;
  padding: 12px;
  text-align: center;
  background: #090e1a;
}

.obs-lightbox__scroll img {
  max-width: 100%;
  height: auto;
  border-radius: 6px;
}

.obs-lightbox__cap {
  margin: 0 !important;
  padding: 10px 16px;
  font-size: 12.5px;
  color: var(--obs-muted);
  border-top: 1px solid var(--obs-grid);
}
</style>
