<script setup lang="ts">
import { computed, nextTick, onMounted, onUnmounted, ref, watch } from 'vue';
import { useData, useRoute } from 'vitepress';
import { formatDateYmd, SITE_META } from '../data';
import SiteSidebar from './SiteSidebar.vue';

const { frontmatter } = useData();
const route = useRoute();

const labelMap: Record<string, string> = {
  recommend: '机场推荐',
  clash: 'Clash 梯子',
  brands: '品牌大全',
  pricing: '套餐价格',
  clients: '客户端',
  scenes: '场景指南',
  wiki: '网络百科',
  help: '故障排查',
  risks: '风险情报',
  evidence: '实测证据',
  tools: '决策工具',
  resources: '实用资源',
  sitemap: '网站地图',
  about: '关于本站',
  changelog: '更新日志',
  search: '全站搜索',
};

const breadcrumbs = computed(() => {
  const segs = route.path.split('/').filter(Boolean);
  const list = [{ label: '首页', href: '/' }];
  let acc = '';
  segs.forEach((s, idx) => {
    acc += `/${s}`;
    const isLast = idx === segs.length - 1;
    list.push({
      label: isLast ? frontmatter.value.breadcrumbTitle || frontmatter.value.title || s : labelMap[s] || s,
      href: `${acc}/`,
    });
  });
  return list;
});

const dateUpdated = computed(() => formatDateYmd(frontmatter.value.dateModified || SITE_META.updatedAt));
const faqItems = computed<Array<{ q: string; a: string }>>(() =>
  Array.isArray(frontmatter.value.faq) ? frontmatter.value.faq : []
);
const relatedLinks = computed<Array<{ label: string; href: string }>>(() =>
  Array.isArray(frontmatter.value.relatedLinks) ? frontmatter.value.relatedLinks : []
);

interface TocHeading {
  id: string;
  text: string;
  level: 2 | 3;
}

const articleRef = ref<HTMLElement | null>(null);
const tocHeadings = ref<TocHeading[]>([]);
const activeHeadingId = ref('');
const mobileTocOpen = ref(false);
const readingMinutes = ref(0);
const hanziCount = ref(0);
const showBackTop = ref(false);

const h2QuickLinks = computed(() => tocHeadings.value.filter((h) => h.level === 2));

let observer: IntersectionObserver | null = null;

function enhanceArticleDom(): void {
  if (typeof window === 'undefined' || !articleRef.value) return;
  const rootEl = articleRef.value;

  // 1. Reading metrics
  const plainText = rootEl.innerText || '';
  const cjkLen = (plainText.match(/[\u4e00-\u9fff]/g) || []).length;
  hanziCount.value = cjkLen;
  readingMinutes.value = Math.max(1, Math.ceil(cjkLen / 450));

  // 2. Extract H2/H3 headings with guaranteed IDs
  const headings: TocHeading[] = [];
  const usedIds = new Set<string>();
  const hNodes = rootEl.querySelectorAll('h2, h3');
  hNodes.forEach((el, idx) => {
    // Skip component-internal widget headings inside .obs-frame or .ct-tools
    if (el.closest('.obs-frame') || el.closest('.ct-tools') || el.closest('.ct-plan-block')) return;
    const text = (el.textContent || '').replace(/^#\s*/, '').trim();
    if (!text) return;
    let id = el.id || `sec-${idx + 1}`;
    if (usedIds.has(id)) id = `${id}-${idx + 1}`;
    usedIds.add(id);
    el.id = id;
    headings.push({
      id,
      text,
      level: el.tagName === 'H2' ? 2 : 3,
    });
  });
  tocHeadings.value = headings;
  if (headings.length > 0) {
    activeHeadingId.value = headings[0].id;
  }

  // 3. Inject Copy Code buttons cleanly inside VitePress language containers (or wrap standalone <pre>)
  const pres = rootEl.querySelectorAll('pre');
  pres.forEach((pre) => {
    const langWrap = pre.parentElement?.className.includes('language-') ? pre.parentElement : null;
    if (langWrap) {
      if (langWrap.querySelector('.ct-code-copy')) return;
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'ct-code-copy';
      btn.textContent = '复制代码';
      btn.setAttribute('aria-label', '复制代码块内容');
      btn.addEventListener('click', () => {
        const codeText = pre.querySelector('code')?.textContent || pre.textContent || '';
        if (navigator.clipboard) {
          navigator.clipboard.writeText(codeText).catch(() => {});
        }
        btn.textContent = '已复制 ✓';
        btn.classList.add('is-copied');
        setTimeout(() => {
          btn.textContent = '复制代码';
          btn.classList.remove('is-copied');
        }, 1800);
      });
      langWrap.appendChild(btn);
      return;
    }

    if (pre.parentElement?.classList.contains('ct-code-wrap')) return;
    const wrap = document.createElement('div');
    wrap.className = 'ct-code-wrap';
    pre.parentNode?.insertBefore(wrap, pre);
    wrap.appendChild(pre);

    const btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'ct-code-copy';
    btn.textContent = '复制代码';
    btn.setAttribute('aria-label', '复制代码块内容');
    btn.addEventListener('click', () => {
      const codeText = pre.querySelector('code')?.textContent || pre.textContent || '';
      if (navigator.clipboard) {
        navigator.clipboard.writeText(codeText).catch(() => {});
      }
      btn.textContent = '已复制 ✓';
      btn.classList.add('is-copied');
      setTimeout(() => {
        btn.textContent = '复制代码';
        btn.classList.remove('is-copied');
      }, 1800);
    });
    wrap.appendChild(btn);
  });

  // 3b. Wrap Markdown tables in responsive .ct-table-wrap for full-width column balance
  const tables = rootEl.querySelectorAll('table');
  tables.forEach((tbl) => {
    if (tbl.closest('.ct-table-wrap') || tbl.closest('.ct-tools') || tbl.closest('.obs-frame')) return;
    const wrap = document.createElement('div');
    wrap.className = 'ct-table-wrap';
    tbl.parentNode?.insertBefore(wrap, tbl);
    wrap.appendChild(tbl);
  });

  // 4. Observe heading scroll positions
  if (observer) observer.disconnect();
  if ('IntersectionObserver' in window && headings.length > 0) {
    observer = new IntersectionObserver(
      (entries) => {
        for (const entry of entries) {
          if (entry.isIntersecting) {
            activeHeadingId.value = entry.target.id;
          }
        }
      },
      { rootMargin: '-84px 0px -70% 0px', threshold: 0.05 }
    );
    headings.forEach((h) => {
      const el = document.getElementById(h.id);
      if (el) observer?.observe(el);
    });
  }
}

function handleScroll(): void {
  if (typeof window === 'undefined') return;
  showBackTop.value = window.scrollY > 480;
}

function scrollToTop(): void {
  if (typeof window === 'undefined') return;
  window.scrollTo({ top: 0, behavior: 'smooth' });
}

watch(
  () => route.path,
  async () => {
    mobileTocOpen.value = false;
    await nextTick();
    enhanceArticleDom();
  }
);

onMounted(async () => {
  await nextTick();
  enhanceArticleDom();
  if (typeof window !== 'undefined') {
    window.addEventListener('scroll', handleScroll, { passive: true });
  }
});

onUnmounted(() => {
  if (observer) observer.disconnect();
  if (typeof window !== 'undefined') {
    window.removeEventListener('scroll', handleScroll);
  }
});
</script>

<template>
  <div class="ct-container ct-doc-layout">
    <SiteSidebar />

    <main class="ct-doc-main" data-pagefind-body>
      <!-- Breadcrumbs -->
      <nav class="ct-breadcrumb" aria-label="面包屑导航" data-pagefind-ignore>
        <template v-for="(item, idx) in breadcrumbs" :key="item.href">
          <a v-if="idx < breadcrumbs.length - 1" :href="item.href">{{ item.label }}</a>
          <span v-else class="ct-breadcrumb__current" aria-current="page">{{ item.label }}</span>
          <span v-if="idx < breadcrumbs.length - 1" class="ct-breadcrumb__sep" aria-hidden="true">/</span>
        </template>
      </nav>

      <!-- Meta Strip -->
      <div class="ct-doc-meta">
        <span v-if="frontmatter.category" class="ct-badge ct-badge--primary">{{ frontmatter.category }}</span>
        <span v-if="frontmatter.evidenceBadge" class="ct-badge ct-badge--success">{{ frontmatter.evidenceBadge }}</span>
        <span class="ct-doc-meta__date">最近核查与更新：{{ dateUpdated }}</span>
        <span v-if="hanziCount > 600" class="ct-doc-meta__read ct-num">
          约 {{ hanziCount.toLocaleString() }} 字 · 阅读约 {{ readingMinutes }} 分钟
        </span>
        <span v-if="frontmatter.sourceNote" class="ct-doc-meta__source">来源：{{ frontmatter.sourceNote }}</span>
      </div>

      <!-- Quick-Jump H2 Anchor Strip -->
      <nav v-if="h2QuickLinks.length >= 3" class="ct-quick-nav" aria-label="章节快速跳转" data-pagefind-ignore>
        <span class="ct-quick-nav__label">快速跳转：</span>
        <a
          v-for="h in h2QuickLinks.slice(0, 6)"
          :key="h.id"
          :href="`#${h.id}`"
          class="ct-quick-nav__pill"
        >
          {{
            h.text
              .replace(/^[一二三四五六七八九十\d]+[、.\s]*/, '')
              .replace(/[（(][^）)]*[）)]$/g, '')
              .trim()
          }}
        </a>
      </nav>

      <!-- Mobile/Tablet Collapsible TOC -->
      <div v-if="tocHeadings.length >= 3" class="ct-mobile-toc" data-pagefind-ignore>
        <button
          type="button"
          class="ct-mobile-toc__btn"
          :aria-expanded="mobileTocOpen"
          @click="mobileTocOpen = !mobileTocOpen"
        >
          <span>本页大纲目录（{{ tocHeadings.length }} 节）</span>
          <span>{{ mobileTocOpen ? '收起 ▲' : '展开 ▼' }}</span>
        </button>
        <ul v-if="mobileTocOpen" class="ct-mobile-toc__list">
          <li v-for="h in tocHeadings" :key="h.id" :class="{ 'is-sub': h.level === 3 }">
            <a :href="`#${h.id}`" @click="mobileTocOpen = false">{{ h.text }}</a>
          </li>
        </ul>
      </div>

      <!-- Markdown Rendered Content -->
      <article ref="articleRef" class="ct-prose">
        <Content />

        <!-- Verbatim FAQ synced 1:1 with FAQPage JSON-LD -->
        <section v-if="faqItems.length > 0" class="ct-faq-section" id="faq">
          <h2>常见问题解答（FAQ）</h2>
          <div class="ct-faq-list">
            <div v-for="(item, i) in faqItems" :key="i" class="ct-faq-item">
              <h3>{{ item.q }}</h3>
              <p>{{ item.a }}</p>
            </div>
          </div>
        </section>
      </article>

      <!-- Related Navigation -->
      <section v-if="relatedLinks.length > 0" class="ct-related-box" data-pagefind-ignore>
        <div class="ct-related-box__title">相关延伸阅读与决策入口</div>
        <div class="ct-related-box__grid">
          <a v-for="lnk in relatedLinks" :key="lnk.href" :href="lnk.href" class="ct-related-link">
            <span>{{ lnk.label }}</span>
            <span aria-hidden="true">→</span>
          </a>
        </div>
      </section>
    </main>

    <!-- Desktop Sticky On-This-Page TOC -->
    <aside v-if="tocHeadings.length >= 3" class="ct-toc-aside" aria-label="文章大纲目录" data-pagefind-ignore>
      <div class="ct-toc-box">
        <div class="ct-toc-box__title">本页目录大纲</div>
        <ul class="ct-toc-list">
          <li
            v-for="h in tocHeadings"
            :key="h.id"
            :class="['ct-toc-item', { 'is-sub': h.level === 3, 'is-active': activeHeadingId === h.id }]"
          >
            <a :href="`#${h.id}`">{{ h.text }}</a>
          </li>
        </ul>
      </div>
    </aside>

    <button
      v-if="showBackTop"
      type="button"
      class="ct-back-top"
      aria-label="回到顶部"
      data-pagefind-ignore
      @click="scrollToTop"
    >
      ↑ 顶部
    </button>
  </div>
</template>

<style scoped>
.ct-doc-layout {
  display: flex;
  align-items: flex-start;
  gap: 28px;
  padding-top: 28px;
  padding-bottom: 32px;
}

.ct-doc-main {
  flex: 1;
  min-width: 0;
  max-width: 820px;
}

.ct-breadcrumb {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 6px;
  font-size: 13px;
  color: var(--ct-ink-muted);
  margin-bottom: 12px;
}

.ct-breadcrumb a {
  color: var(--ct-ink-muted);
}

.ct-breadcrumb a:hover {
  color: var(--ct-primary);
}

.ct-breadcrumb__current {
  color: var(--ct-ink);
  font-weight: 600;
}

.ct-breadcrumb__sep {
  opacity: 0.5;
}

.ct-doc-meta {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 6px 10px;
  padding: 8px 13px;
  background: var(--ct-bg-soft);
  border: 1px solid var(--ct-border);
  border-radius: 10px;
  margin-bottom: 10px;
  font-size: 12px;
  color: var(--ct-ink-muted);
}

.ct-doc-meta__read {
  color: var(--ct-primary);
  font-weight: 600;
}

.ct-quick-nav {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 6px;
  margin-bottom: 16px;
  padding: 7px 11px;
  border: 1px solid var(--ct-border);
  border-radius: 10px;
  background: #ffffff;
}

.ct-quick-nav__label {
  font-size: 12px;
  font-weight: 700;
  color: var(--ct-ink-muted);
}

.ct-quick-nav__pill {
  font-size: 12px;
  padding: 2.5px 9px;
  border-radius: 999px;
  background: var(--ct-bg-soft);
  border: 1px solid var(--ct-border);
  color: var(--ct-ink-secondary);
  max-width: 240px;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.ct-quick-nav__pill:hover {
  border-color: var(--ct-primary);
  color: var(--ct-primary);
  background: var(--ct-primary-soft);
}

.ct-mobile-toc {
  display: none;
  margin-bottom: 18px;
}

.ct-mobile-toc__btn {
  width: 100%;
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 10px 14px;
  border-radius: 10px;
  border: 1px solid var(--ct-border-strong);
  background: var(--ct-bg-soft);
  color: var(--ct-ink);
  font-size: 13.5px;
  font-weight: 600;
  cursor: pointer;
}

.ct-mobile-toc__list {
  list-style: none;
  margin: 6px 0 0;
  padding: 10px 14px;
  border: 1px solid var(--ct-border);
  border-radius: 10px;
  background: #ffffff;
  max-height: 280px;
  overflow-y: auto;
}

.ct-mobile-toc__list li {
  margin: 5px 0;
  font-size: 13px;
}

.ct-mobile-toc__list li.is-sub {
  padding-left: 14px;
  font-size: 12.5px;
}

.ct-toc-aside {
  width: 218px;
  flex-shrink: 0;
  align-self: stretch;
}

.ct-toc-box {
  position: sticky;
  top: 78px;
  max-height: calc(100vh - 154px);
  overflow-y: auto;
  scrollbar-width: thin;
  scrollbar-color: #cbd5e1 transparent;
  padding: 12px 13px;
  border: 1px solid var(--ct-border);
  border-radius: var(--ct-radius);
  background: var(--ct-bg-soft);
}

.ct-toc-box__title {
  font-size: 12.5px;
  font-weight: 750;
  color: var(--ct-ink);
  margin-bottom: 8px;
  padding-bottom: 6px;
  border-bottom: 1px solid var(--ct-border);
}

.ct-toc-list {
  list-style: none;
  margin: 0;
  padding: 0;
  display: flex;
  flex-direction: column;
  gap: 3px;
}

.ct-toc-item a {
  display: block;
  padding: 4px 7px;
  border-left: 2px solid transparent;
  font-size: 12.5px;
  line-height: 1.45;
  color: var(--ct-ink-muted);
}

.ct-toc-item.is-sub a {
  padding-left: 16px;
  font-size: 12px;
}

.ct-toc-item a:hover,
.ct-toc-item.is-active a {
  color: var(--ct-primary);
  border-left-color: var(--ct-primary);
  background: rgba(255, 255, 255, 0.75);
  font-weight: 600;
}

.ct-back-top {
  position: fixed;
  right: 22px;
  bottom: 24px;
  z-index: 45;
  padding: 9px 14px;
  border-radius: 999px;
  border: 1px solid var(--ct-primary-border);
  background: #ffffff;
  color: var(--ct-primary);
  font-size: 13px;
  font-weight: 700;
  box-shadow: var(--ct-shadow-md);
  cursor: pointer;
}

.ct-back-top:hover {
  background: var(--ct-primary);
  color: #ffffff;
}

/* Copy Code Button & Fallback Wrapper inside .ct-prose */
.ct-prose :deep(.ct-code-wrap) {
  position: relative;
  margin: 18px 0;
}

.ct-prose :deep(.ct-code-wrap pre) {
  margin: 0;
  padding-top: 40px;
}

.ct-prose :deep(.ct-code-copy) {
  position: absolute;
  top: 5px;
  right: 10px;
  z-index: 3;
  height: 26px;
  padding: 0 10px;
  border-radius: 6px;
  border: 1px solid rgba(148, 163, 184, 0.32);
  background: rgba(30, 43, 64, 0.92);
  color: #e2e8f0;
  font-size: 11.5px;
  font-weight: 600;
  line-height: 24px;
  cursor: pointer;
  transition: background-color 0.15s ease, border-color 0.15s ease;
}

.ct-prose :deep(.ct-code-copy:hover),
.ct-prose :deep(.ct-code-copy.is-copied) {
  background: #4338ca;
  color: #ffffff;
  border-color: #818cf8;
}

.ct-faq-section {
  margin-top: 38px;
}

.ct-faq-list {
  display: grid;
  gap: 12px;
}

.ct-faq-item {
  border: 1px solid var(--ct-border);
  border-radius: var(--ct-radius);
  padding: 16px 18px;
  background: var(--ct-bg-soft);
}

.ct-faq-item h3 {
  margin: 0 0 8px !important;
  font-size: 15.5px !important;
  color: var(--ct-ink) !important;
}

.ct-faq-item p {
  margin: 0 !important;
  font-size: 14.5px;
  line-height: 1.72;
}

.ct-related-box {
  margin-top: 38px;
  padding: 18px;
  border-radius: var(--ct-radius);
  border: 1px solid var(--ct-border);
  background: var(--ct-bg-soft);
}

.ct-related-box__title {
  font-size: 14px;
  font-weight: 750;
  color: var(--ct-ink);
  margin-bottom: 12px;
}

.ct-related-box__grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 10px;
}

.ct-related-link {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 8px;
  padding: 11px 14px;
  background: #ffffff;
  border: 1px solid var(--ct-border);
  border-radius: 9px;
  font-size: 13.5px;
  font-weight: 600;
  color: var(--ct-ink);
}

.ct-related-link:hover {
  border-color: var(--ct-primary);
  color: var(--ct-primary);
}

@media (max-width: 1240px) {
  .ct-toc-aside {
    display: none;
  }
  .ct-mobile-toc {
    display: block;
  }
  .ct-doc-main {
    max-width: none;
  }
}

@media (max-width: 980px) {
  .ct-doc-layout {
    flex-direction: column;
    gap: 10px;
    padding-top: 18px;
  }
  .ct-doc-main {
    width: 100%;
  }
}

@media (max-width: 600px) {
  .ct-related-box__grid {
    grid-template-columns: 1fr;
  }
  .ct-back-top {
    right: 12px;
    bottom: 16px;
  }
}
</style>
