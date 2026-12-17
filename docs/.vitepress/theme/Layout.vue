<script setup lang="ts">
import { ref, onMounted, onUnmounted } from 'vue';
import { useData } from 'vitepress';
import SiteHeader from './SiteHeader.vue';
import SiteFooter from './SiteFooter.vue';
import HomePage from './HomePage.vue';
import ArticleShell from './ArticleShell.vue';
import NotFoundPage from './NotFoundPage.vue';
import PagefindSearch from './PagefindSearch.vue';

const { page, frontmatter } = useData();
const searchOpen = ref(false);

function handleGlobalKey(e: KeyboardEvent): void {
  const tag = (e.target as HTMLElement | null)?.tagName;
  if (tag === 'INPUT' || tag === 'TEXTAREA' || tag === 'SELECT') return;
  if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k') {
    e.preventDefault();
    searchOpen.value = true;
  } else if (e.key === '/') {
    e.preventDefault();
    searchOpen.value = true;
  }
}

onMounted(() => {
  if (typeof window !== 'undefined') {
    window.addEventListener('keydown', handleGlobalKey);
  }
});

onUnmounted(() => {
  if (typeof window !== 'undefined') {
    window.removeEventListener('keydown', handleGlobalKey);
  }
});
</script>

<template>
  <div class="ct-app">
    <SiteHeader @open-search="searchOpen = true" />

    <NotFoundPage v-if="page.isNotFound" />
    <HomePage v-else-if="frontmatter.layout === 'home'" />
    <ArticleShell v-else />

    <SiteFooter />
    <PagefindSearch mode="modal" :open="searchOpen" @close="searchOpen = false" />
  </div>
</template>

<style scoped>
.ct-app {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
}
</style>
