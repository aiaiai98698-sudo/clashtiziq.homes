<script setup lang="ts">
import { ref, computed } from 'vue';
import { useRoute } from 'vitepress';

const emit = defineEmits<{ (e: 'open-search'): void }>();
const route = useRoute();
const mobileOpen = ref(false);

const navItems = [
  { label: '机场推荐', href: '/recommend/' },
  { label: '品牌大全', href: '/brands/' },
  { label: '套餐价格', href: '/pricing/' },
  { label: 'Clash 梯子', href: '/clash/' },
  { label: '客户端', href: '/clients/' },
  { label: '场景指南', href: '/scenes/' },
  { label: '网络百科', href: '/wiki/' },
  { label: '决策工具', href: '/tools/' },
];

const secondaryNav = [
  { label: '实测证据', href: '/evidence/' },
  { label: '故障排查', href: '/help/' },
  { label: '风险情报', href: '/risks/' },
  { label: '实用资源', href: '/resources/' },
];

const currentPath = computed(() => route.path);

function isActive(href: string): boolean {
  if (href === '/') return currentPath.value === '/';
  return currentPath.value.startsWith(href);
}
</script>

<template>
  <header class="ct-header" data-pagefind-ignore>
    <div class="ct-container ct-header__inner">
      <a class="ct-header__brand" href="/" aria-label="clash梯子全 首页">
        <img src="/brand/logo.svg" alt="clash梯子全 Logo" width="180" height="40" />
      </a>

      <nav class="ct-header__nav" aria-label="主导航">
        <a
          v-for="item in navItems"
          :key="item.href"
          :href="item.href"
          class="ct-header__link"
          :class="{ 'is-active': isActive(item.href) }"
        >
          {{ item.label }}
        </a>
      </nav>

      <div class="ct-header__actions">
        <button
          type="button"
          class="ct-search-btn"
          aria-label="打开全站搜索"
          @click="emit('open-search')"
        >
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true">
            <circle cx="11" cy="11" r="8" />
            <path d="m21 21-4.3-4.3" />
          </svg>
          <span class="ct-search-btn__label">搜索品牌/客户端</span>
          <kbd class="ct-kbd">/</kbd>
        </button>

        <a href="/brands/guangsuyun/" class="ct-btn ct-btn--primary ct-btn--sm ct-header__cta">
          光速云评测
        </a>

        <button
          type="button"
          class="ct-menu-toggle"
          :aria-expanded="mobileOpen"
          aria-label="切换移动端导航菜单"
          @click="mobileOpen = !mobileOpen"
        >
          <svg v-if="!mobileOpen" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <path d="M4 6h16M4 12h16M4 18h16" />
          </svg>
          <svg v-else width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <path d="M18 6 6 18M6 6l12 12" />
          </svg>
        </button>
      </div>
    </div>

    <div v-if="mobileOpen" class="ct-mobile-drawer">
      <div class="ct-container ct-mobile-drawer__inner">
        <div class="ct-mobile-drawer__group">
          <div class="ct-mobile-drawer__title">核心专题</div>
          <div class="ct-mobile-drawer__grid">
            <a
              v-for="item in navItems"
              :key="item.href"
              :href="item.href"
              class="ct-mobile-link"
              :class="{ 'is-active': isActive(item.href) }"
              @click="mobileOpen = false"
            >
              {{ item.label }}
            </a>
          </div>
        </div>
        <div class="ct-mobile-drawer__group">
          <div class="ct-mobile-drawer__title">研究与支持</div>
          <div class="ct-mobile-drawer__grid">
            <a
              v-for="item in secondaryNav"
              :key="item.href"
              :href="item.href"
              class="ct-mobile-link"
              :class="{ 'is-active': isActive(item.href) }"
              @click="mobileOpen = false"
            >
              {{ item.label }}
            </a>
          </div>
        </div>
        <div class="ct-mobile-drawer__cta">
          <a href="/brands/guangsuyun/" class="ct-btn ct-btn--primary" @click="mobileOpen = false">
            查看主推品牌：光速云深度评测
          </a>
        </div>
      </div>
    </div>
  </header>
</template>

<style scoped>
.ct-header {
  position: sticky;
  top: 0;
  z-index: 50;
  background: var(--ct-surface-glass);
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
  border-bottom: 1px solid var(--ct-border);
}

.ct-header__inner {
  height: var(--ct-header-h);
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 14px;
}

.ct-header__brand {
  display: inline-flex;
  align-items: center;
  flex-shrink: 0;
}

.ct-header__brand img {
  display: block;
  width: 162px;
  height: 36px;
}

.ct-header__nav {
  display: flex;
  align-items: center;
  gap: 4px;
  overflow-x: auto;
  scrollbar-width: none;
}

.ct-header__nav::-webkit-scrollbar {
  display: none;
}

.ct-header__link {
  padding: 6px 10px;
  border-radius: 8px;
  font-size: 14px;
  font-weight: 600;
  color: var(--ct-ink-secondary);
  white-space: nowrap;
}

.ct-header__link:hover,
.ct-header__link.is-active {
  color: var(--ct-primary);
  background: var(--ct-primary-soft);
}

.ct-header__actions {
  display: flex;
  align-items: center;
  gap: 8px;
  flex-shrink: 0;
}

.ct-search-btn {
  display: inline-flex;
  align-items: center;
  gap: 7px;
  padding: 6px 11px;
  height: 36px;
  border-radius: 9px;
  border: 1px solid var(--ct-border-strong);
  background: var(--ct-bg-soft);
  color: var(--ct-ink-muted);
  font-size: 13px;
  cursor: pointer;
}

.ct-search-btn:hover {
  border-color: var(--ct-primary);
  color: var(--ct-ink);
}

.ct-kbd {
  font-family: var(--ct-font-mono);
  font-size: 11px;
  padding: 1px 5px;
  border-radius: 4px;
  background: #ffffff;
  border: 1px solid var(--ct-border);
  color: var(--ct-ink-muted);
}

.ct-menu-toggle {
  display: none;
  align-items: center;
  justify-content: center;
  width: 38px;
  height: 38px;
  border-radius: 8px;
  border: 1px solid var(--ct-border);
  background: #ffffff;
  color: var(--ct-ink);
  cursor: pointer;
}

.ct-mobile-drawer {
  border-top: 1px solid var(--ct-border);
  background: #ffffff;
  box-shadow: var(--ct-shadow-md);
  padding: 16px 0 20px;
}

.ct-mobile-drawer__group {
  margin-bottom: 14px;
}

.ct-mobile-drawer__title {
  font-size: 12px;
  font-weight: 700;
  color: var(--ct-ink-muted);
  margin-bottom: 8px;
  text-transform: uppercase;
}

.ct-mobile-drawer__grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 8px;
}

.ct-mobile-link {
  padding: 10px 12px;
  border-radius: 8px;
  border: 1px solid var(--ct-border);
  background: var(--ct-bg-soft);
  color: var(--ct-ink);
  font-size: 14px;
  font-weight: 600;
}

.ct-mobile-link.is-active {
  background: var(--ct-primary-soft);
  border-color: var(--ct-primary-border);
  color: var(--ct-primary);
}

.ct-mobile-drawer__cta .ct-btn {
  width: 100%;
}

@media (max-width: 1140px) {
  .ct-search-btn__label,
  .ct-kbd {
    display: none;
  }
}

@media (max-width: 980px) {
  .ct-header__nav,
  .ct-header__cta {
    display: none;
  }
  .ct-menu-toggle {
    display: inline-flex;
  }
}
</style>
