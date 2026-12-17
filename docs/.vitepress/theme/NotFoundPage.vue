<script setup lang="ts">
import PagefindSearch from './PagefindSearch.vue';
</script>

<template>
  <main class="ct-container ct-notfound" data-pagefind-ignore>
    <div class="ct-notfound__card">
      <span class="ct-badge ct-badge--coral">404 · 页面未找到</span>
      <h1>抱歉，您访问的页面不存在或已迁移</h1>
      <p>
        请检查 URL 拼写，或通过下方站内检索查找机场品牌档案、Clash 代理客户端与网络故障教程。
      </p>
      <div class="ct-notfound__actions">
        <a href="/" class="ct-btn ct-btn--primary">返回首页</a>
        <a href="/brands/" class="ct-btn ct-btn--outline">浏览 34 家品牌大全</a>
        <a href="/clients/" class="ct-btn ct-btn--outline">查找 Clash 客户端</a>
        <a href="/sitemap/" class="ct-btn ct-btn--outline">查看网站地图</a>
      </div>
      <div class="ct-notfound__search">
        <PagefindSearch mode="inline" />
      </div>
    </div>
  </main>
</template>

<style scoped>
.ct-notfound {
  padding: 56px 20px;
}

.ct-notfound__card {
  max-width: 780px;
  margin: 0 auto;
  text-align: center;
  padding: 36px 24px;
  border: 1px solid var(--ct-border);
  border-radius: var(--ct-radius-lg);
  background: var(--ct-bg-soft);
}

.ct-notfound__card h1 {
  margin: 14px 0 10px;
  font-size: clamp(1.5rem, 3vw, 2rem);
}

.ct-notfound__card p {
  color: var(--ct-ink-secondary);
  margin: 0 auto 22px;
  max-width: 560px;
}

.ct-notfound__actions {
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  gap: 10px;
  margin-bottom: 26px;
}

.ct-notfound__search {
  text-align: left;
}
</style>
