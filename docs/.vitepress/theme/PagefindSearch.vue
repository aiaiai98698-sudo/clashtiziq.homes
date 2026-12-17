<script setup lang="ts">
import { ref, watch, onMounted, onUnmounted } from 'vue';
import { brands, clients } from '../data';

const props = withDefaults(
  defineProps<{
    mode?: 'inline' | 'modal';
    open?: boolean;
  }>(),
  { mode: 'inline', open: false }
);

const emit = defineEmits<{ (e: 'close'): void }>();

interface SearchResultItem {
  url: string;
  title: string;
  excerpt: string;
  category: string;
}

const query = ref('');
const category = ref('全部');
const loading = ref(false);
const results = ref<SearchResultItem[]>([]);
const hasSearched = ref(false);
const inputRef = ref<HTMLInputElement | null>(null);
const pagefindReady = ref(false);
let pagefindApi: any = null;

const categories = ['全部', '品牌评测', '客户端', '套餐与推荐', '技术与故障'];
const hotChips = ['光速云', 'Clash Verge Rev', '年付套餐', 'IEPL 专线', '节点超时', '永久流量'];

function inferCategory(url: string): string {
  if (url.includes('/brands/')) return '品牌评测';
  if (url.includes('/clients/') || url.includes('/clash/')) return '客户端';
  if (url.includes('/pricing/') || url.includes('/recommend/')) return '套餐与推荐';
  return '技术与故障';
}

async function initPagefind(): Promise<void> {
  if (typeof window === 'undefined' || pagefindApi) return;
  try {
    const pfPath = '/pagefind/pagefind.js';
    const mod = await import(/* @vite-ignore */ pfPath);
    if (mod && typeof mod.search === 'function') {
      pagefindApi = mod;
      pagefindReady.value = true;
    }
  } catch {
    pagefindReady.value = false;
  }
}

function localFallbackSearch(q: string): SearchResultItem[] {
  const kw = q.trim().toLowerCase();
  if (!kw) return [];
  const items: SearchResultItem[] = [];
  for (const b of brands) {
    const hay = `${b.name} ${b.slug} ${b.researchFocus} ${b.networkLines.join(' ')} ${b.protocols.join(' ')} ${b.summary}`.toLowerCase();
    if (hay.includes(kw)) {
      items.push({
        url: b.canonicalUrl,
        title: `${b.name} 品牌档案与深度评测`,
        excerpt: `${b.entryPriceLabel} · ${b.researchFocus}`,
        category: '品牌评测',
      });
    }
  }
  for (const c of clients) {
    const hay = `${c.name} ${c.slug} ${c.platforms.join(' ')} ${c.researchFocus} ${c.features}`.toLowerCase();
    if (hay.includes(kw)) {
      items.push({
        url: c.canonicalUrl,
        title: `${c.name} 客户端下载与配置指南`,
        excerpt: `${c.platforms.join(' / ')} · ${c.researchFocus}`,
        category: '客户端',
      });
    }
  }
  return items;
}

async function runSearch(): Promise<void> {
  const q = query.value.trim();
  if (!q) {
    results.value = [];
    hasSearched.value = false;
    return;
  }
  loading.value = true;
  hasSearched.value = true;
  try {
    await initPagefind();
    let list: SearchResultItem[] = [];
    if (pagefindApi) {
      const searchRes = await pagefindApi.search(q);
      const top = searchRes.results.slice(0, 18);
      const loaded = await Promise.all(top.map((r: any) => r.data()));
      list = loaded.map((d: any) => ({
        url: d.url,
        title: d.meta?.title || d.url,
        excerpt: d.excerpt || '',
        category: inferCategory(d.url),
      }));
    } else {
      list = localFallbackSearch(q);
    }

    if (category.value !== '全部') {
      list = list.filter((x) => x.category === category.value);
    }
    results.value = list;
  } finally {
    loading.value = false;
  }
}

let timer: ReturnType<typeof setTimeout> | null = null;
watch([query, category], () => {
  if (timer) clearTimeout(timer);
  timer = setTimeout(runSearch, 140);
});

watch(
  () => props.open,
  (val) => {
    if (val) {
      setTimeout(() => inputRef.value?.focus(), 60);
    }
  }
);

function pickChip(chip: string): void {
  query.value = chip;
  runSearch();
}

function onKeydown(e: KeyboardEvent): void {
  if (props.mode === 'modal' && props.open && e.key === 'Escape') {
    emit('close');
  }
}

onMounted(() => {
  if (typeof window !== 'undefined') {
    const params = new URLSearchParams(window.location.search);
    const qParam = params.get('q');
    if (qParam && props.mode === 'inline') {
      query.value = qParam;
      runSearch();
    }
    window.addEventListener('keydown', onKeydown);
  }
});

onUnmounted(() => {
  if (typeof window !== 'undefined') {
    window.removeEventListener('keydown', onKeydown);
  }
});
</script>

<template>
  <div v-if="mode === 'inline'" class="ct-search-inline">
    <div class="ct-search-box">
      <svg class="ct-search-box__icon" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true">
        <circle cx="11" cy="11" r="8" />
        <path d="m21 21-4.3-4.3" />
      </svg>
      <input
        ref="inputRef"
        v-model="query"
        type="search"
        class="ct-search-box__input"
        placeholder="输入品牌名、客户端（如 Clash Verge Rev）、协议或故障关键词..."
        aria-label="全站全文搜索"
      />
      <button v-if="query" type="button" class="ct-search-box__clear" @click="query = ''">清除</button>
    </div>

    <div class="ct-search-bar-meta">
      <div class="ct-search-chips">
        <span class="ct-search-chips__label">常用检索：</span>
        <button v-for="chip in hotChips" :key="chip" type="button" class="ct-chip" @click="pickChip(chip)">
          {{ chip }}
        </button>
      </div>
      <div class="ct-search-cats" role="tablist" aria-label="搜索结果分类筛选">
        <button
          v-for="cat in categories"
          :key="cat"
          type="button"
          class="ct-cat-btn"
          :class="{ 'is-active': category === cat }"
          @click="category = cat"
        >
          {{ cat }}
        </button>
      </div>
    </div>

    <div v-if="loading" class="ct-search-state">正在检索全站 Pagefind 索引...</div>
    <div v-else-if="hasSearched && results.length === 0" class="ct-search-state">
      未找到与「{{ query }}」匹配的页面。可尝试切换分类，或前往
      <a href="/brands/">34 家品牌目录</a>、
      <a href="/clients/">28 款客户端大全</a>
      或
      <a href="/tools/">消费决策工具</a>。
    </div>
    <div v-else-if="results.length > 0" class="ct-search-results">
      <a v-for="item in results" :key="item.url" :href="item.url" class="ct-result-card">
        <div class="ct-result-card__top">
          <span class="ct-result-card__title">{{ item.title }}</span>
          <span class="ct-badge ct-badge--neutral">{{ item.category }}</span>
        </div>
        <p class="ct-result-card__excerpt" v-html="item.excerpt"></p>
        <span class="ct-result-card__url">{{ item.url }}</span>
      </a>
    </div>
  </div>

  <!-- Modal Variant -->
  <div v-else-if="open" class="ct-modal-backdrop" role="dialog" aria-modal="true" aria-label="全站快捷搜索" @click.self="emit('close')">
    <div class="ct-modal-panel">
      <div class="ct-modal-head">
        <input
          ref="inputRef"
          v-model="query"
          type="search"
          class="ct-search-box__input"
          placeholder="搜索 34 家机场品牌、28 款客户端、协议或故障排查..."
          aria-label="全站弹窗搜索"
        />
        <button type="button" class="ct-btn ct-btn--outline ct-btn--sm" @click="emit('close')">关闭</button>
      </div>
      <div class="ct-modal-body">
        <div class="ct-search-chips" style="margin-bottom: 12px;">
          <button v-for="chip in hotChips" :key="chip" type="button" class="ct-chip" @click="pickChip(chip)">
            {{ chip }}
          </button>
        </div>
        <div v-if="loading" class="ct-search-state">正在检索...</div>
        <div v-else-if="hasSearched && results.length === 0" class="ct-search-state">
          暂无匹配结果，可尝试更换关键词或访问 <a href="/sitemap/" @click="emit('close')">HTML 网站地图</a>。
        </div>
        <div v-else-if="results.length > 0" class="ct-search-results">
          <a v-for="item in results" :key="item.url" :href="item.url" class="ct-result-card" @click="emit('close')">
            <div class="ct-result-card__top">
              <span class="ct-result-card__title">{{ item.title }}</span>
              <span class="ct-badge ct-badge--neutral">{{ item.category }}</span>
            </div>
            <p class="ct-result-card__excerpt" v-html="item.excerpt"></p>
          </a>
        </div>
        <div v-else class="ct-search-state">
          输入任意中文关键词、品牌别名或客户端名称，例如：光速云、Clash Verge Rev、IPLC、不限时流量。
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.ct-search-inline {
  background: #ffffff;
  border: 1px solid var(--ct-border);
  border-radius: var(--ct-radius-lg);
  padding: 18px;
  box-shadow: var(--ct-shadow-xs);
}

.ct-search-box {
  display: flex;
  align-items: center;
  gap: 10px;
  border: 1.5px solid var(--ct-border-strong);
  border-radius: 10px;
  padding: 6px 12px;
  background: var(--ct-bg-soft);
}

.ct-search-box:focus-within {
  border-color: var(--ct-primary);
  background: #ffffff;
}

.ct-search-box__icon {
  color: var(--ct-ink-muted);
  flex-shrink: 0;
}

.ct-search-box__input {
  flex: 1;
  min-width: 0;
  border: none;
  background: transparent;
  font-size: 15px;
  color: var(--ct-ink);
  padding: 6px 2px;
  outline: none;
}

.ct-search-box__clear {
  border: none;
  background: transparent;
  color: var(--ct-ink-muted);
  font-size: 12.5px;
  cursor: pointer;
}

.ct-search-bar-meta {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  gap: 10px;
  margin-top: 12px;
}

.ct-search-chips,
.ct-search-cats {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 6px;
}

.ct-search-chips__label {
  font-size: 12.5px;
  color: var(--ct-ink-muted);
}

.ct-chip {
  border: 1px solid var(--ct-border);
  background: var(--ct-bg-soft);
  color: var(--ct-ink-secondary);
  border-radius: 999px;
  padding: 4px 10px;
  font-size: 12.5px;
  cursor: pointer;
}

.ct-chip:hover {
  border-color: var(--ct-primary);
  color: var(--ct-primary);
}

.ct-cat-btn {
  border: 1px solid var(--ct-border);
  background: #ffffff;
  color: var(--ct-ink-secondary);
  border-radius: 7px;
  padding: 4px 10px;
  font-size: 12.5px;
  font-weight: 600;
  cursor: pointer;
}

.ct-cat-btn.is-active {
  background: var(--ct-primary);
  color: #ffffff;
  border-color: var(--ct-primary);
}

.ct-search-state {
  margin-top: 14px;
  padding: 14px;
  border-radius: 10px;
  background: var(--ct-bg-soft);
  font-size: 13.5px;
  color: var(--ct-ink-muted);
}

.ct-search-results {
  margin-top: 14px;
  display: grid;
  gap: 10px;
}

.ct-result-card {
  display: block;
  padding: 13px 15px;
  border: 1px solid var(--ct-border);
  border-radius: 10px;
  background: #ffffff;
}

.ct-result-card:hover {
  border-color: var(--ct-primary);
  background: #fafbff;
}

.ct-result-card__top {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 8px;
}

.ct-result-card__title {
  font-size: 15px;
  font-weight: 700;
  color: var(--ct-ink);
}

.ct-result-card__excerpt {
  margin: 6px 0 4px;
  font-size: 13px;
  color: var(--ct-ink-secondary);
  line-height: 1.55;
}

.ct-result-card__excerpt :deep(mark) {
  background: #fef08a;
  color: var(--ct-ink);
  padding: 0 2px;
  border-radius: 2px;
}

.ct-result-card__url {
  font-size: 11.5px;
  font-family: var(--ct-font-mono);
  color: var(--ct-ink-muted);
}

.ct-modal-backdrop {
  position: fixed;
  inset: 0;
  z-index: 100;
  background: rgba(15, 23, 42, 0.56);
  backdrop-filter: blur(4px);
  display: flex;
  justify-content: center;
  align-items: flex-start;
  padding: 72px 16px 24px;
}

.ct-modal-panel {
  width: 100%;
  max-width: 720px;
  max-height: calc(100vh - 110px);
  background: #ffffff;
  border-radius: var(--ct-radius-lg);
  box-shadow: 0 24px 60px rgba(15, 23, 42, 0.25);
  display: flex;
  flex-direction: column;
  overflow: hidden;
}

.ct-modal-head {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 14px 16px;
  border-bottom: 1px solid var(--ct-border);
}

.ct-modal-body {
  padding: 16px;
  overflow-y: auto;
}
</style>
