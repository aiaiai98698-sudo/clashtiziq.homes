<script setup lang="ts">
import { SITE_META } from '../data';
</script>

<template>
  <footer class="ct-footer" data-pagefind-ignore>
    <div class="ct-container ct-footer__grid">
      <div class="ct-footer__brand">
        <a href="/" aria-label="clash梯子全 首页">
          <img src="/brand/logo.svg" alt="clash梯子全" width="162" height="36" />
        </a>
        <p class="ct-footer__lead">
          {{ SITE_META.valueProp }}面向中文用户的全景订阅目录、机场品牌数据库、代理客户端指南与透明消费决策平台。
        </p>
        <div class="ct-footer__contact">
          <span>TG 联系与勘误反馈：</span>
          <a href="https://t.me/XXFF555333" target="_blank" rel="noopener noreferrer">{{ SITE_META.tgContact }}</a>
        </div>
        <p class="ct-footer__disclosure">{{ SITE_META.disclosure }}本站不冒充任何机场或客户端官方主体。</p>
      </div>

      <div class="ct-footer__col">
        <div class="ct-footer__head">核心目录</div>
        <ul>
          <li><a href="/recommend/">机场综合推荐</a></li>
          <li><a href="/brands/">34 家机场品牌大全</a></li>
          <li><a href="/brands/guangsuyun/">光速云深度评测（主推）</a></li>
          <li><a href="/pricing/">套餐价格对比</a></li>
          <li><a href="/evidence/">实测测速与解锁证据</a></li>
        </ul>
      </div>

      <div class="ct-footer__col">
        <div class="ct-footer__head">客户端与技术</div>
        <ul>
          <li><a href="/clash/">Clash 梯子专题</a></li>
          <li><a href="/clients/">28 款代理客户端大全</a></li>
          <li><a href="/wiki/">网络线路与协议百科</a></li>
          <li><a href="/help/">常见网络故障排查</a></li>
          <li><a href="/scenes/">AI 办公与流媒体场景</a></li>
        </ul>
      </div>

      <div class="ct-footer__col">
        <div class="ct-footer__head">工具与站点治理</div>
        <ul>
          <li><a href="/tools/">11 项消费决策工具</a></li>
          <li><a href="/risks/">风险情报与购前避坑</a></li>
          <li><a href="/resources/">实用 AI 与免费工具</a></li>
          <li><a href="/sitemap/">HTML 网站地图</a></li>
          <li><a href="/changelog/">数据与内容更新日志</a></li>
          <li><a href="/about/">关于本站与编辑规范</a></li>
        </ul>
      </div>
    </div>

    <div class="ct-footer__bottom">
      <div class="ct-container ct-footer__bottom-inner">
        <span>© 2026 {{ SITE_META.name }}（{{ SITE_META.host }}）· 数据最近核查：{{ SITE_META.updatedAt }}</span>
        <div class="ct-footer__meta-links">
          <a href="/sitemap.xml">XML Sitemap</a>
          <a href="/rss.xml">RSS 订阅</a>
          <a href="/search/">全站搜索</a>
        </div>
      </div>
    </div>
  </footer>
</template>

<style scoped>
.ct-footer {
  margin-top: 64px;
  background: var(--ct-bg-soft);
  border-top: 1px solid var(--ct-border);
  color: var(--ct-ink-secondary);
}

.ct-footer__grid {
  display: grid;
  grid-template-columns: 1.7fr 1fr 1fr 1fr;
  gap: 32px;
  padding: 44px 20px 36px;
}

.ct-footer__lead {
  margin: 12px 0;
  font-size: 13.5px;
  line-height: 1.68;
  color: var(--ct-ink-muted);
}

.ct-footer__contact {
  font-size: 13.5px;
  font-weight: 600;
  color: var(--ct-ink);
  margin-bottom: 10px;
}

.ct-footer__disclosure {
  font-size: 12px;
  color: var(--ct-ink-muted);
  margin: 0;
  line-height: 1.55;
}

.ct-footer__head {
  font-size: 13.5px;
  font-weight: 750;
  color: var(--ct-ink);
  margin-bottom: 12px;
}

.ct-footer__col ul {
  list-style: none;
  margin: 0;
  padding: 0;
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.ct-footer__col a {
  font-size: 13.5px;
  color: var(--ct-ink-secondary);
}

.ct-footer__col a:hover {
  color: var(--ct-primary);
}

.ct-footer__bottom {
  border-top: 1px solid var(--ct-border);
  background: #ffffff;
}

.ct-footer__bottom-inner {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  gap: 10px;
  padding-top: 16px;
  padding-bottom: 16px;
  font-size: 12.5px;
  color: var(--ct-ink-muted);
}

.ct-footer__meta-links {
  display: flex;
  gap: 16px;
}

.ct-footer__meta-links a {
  color: var(--ct-ink-muted);
}

@media (max-width: 900px) {
  .ct-footer__grid {
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 24px;
  }
}

@media (max-width: 560px) {
  .ct-footer__grid {
    grid-template-columns: 1fr;
    padding: 32px 14px 28px;
  }
}
</style>
