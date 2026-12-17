<script setup lang="ts">
import { computed, ref } from 'vue';
import { useRoute } from 'vitepress';
import { brands, SITE_META, trackCtaClick } from '../data';

const route = useRoute();
const mobileExpanded = ref(false);

const gsy = computed(() => brands.find((b) => b.slug === 'guangsuyun')!);
const topBrands = computed(() => brands.slice(0, 8));

interface NavGroup {
  title: string;
  links: Array<{ label: string; href: string }>;
}

const sectionGroups = computed<NavGroup[]>(() => {
  const p = route.path;

  if (p.startsWith('/brands/')) {
    return [
      {
        title: '光速云主推专题',
        links: [
          { label: '光速云万字深度评测', href: '/brands/guangsuyun/' },
          { label: '套餐价格与 AMM 优惠', href: '/brands/guangsuyun/plans/' },
          { label: 'Clash 与多端使用教程', href: '/brands/guangsuyun/tutorial/' },
          { label: '实测测速与流媒体证据', href: '/brands/guangsuyun/speedtest/' },
          { label: 'AI 办公与流媒体分析', href: '/brands/guangsuyun/ai-streaming/' },
          { label: '同价位对比与替代方案', href: '/brands/guangsuyun/alternatives/' },
        ],
      },
      {
        title: '热门收录品牌',
        links: topBrands.value.map((b) => ({ label: `${b.displayOrder.toString().padStart(2, '0')} · ${b.name}`, href: b.canonicalUrl })),
      },
    ];
  }

  if (p.startsWith('/clients/')) {
    return [
      {
        title: '按平台查找客户端',
        links: [
          { label: '客户端大全总览', href: '/clients/' },
          { label: 'Windows 客户端指南', href: '/clients/windows/' },
          { label: 'macOS 客户端指南', href: '/clients/macos/' },
          { label: 'Android 客户端指南', href: '/clients/android/' },
          { label: 'iOS / iPadOS 指南', href: '/clients/ios/' },
          { label: 'Linux 客户端指南', href: '/clients/linux/' },
          { label: 'OpenWrt 路由器指南', href: '/clients/openwrt/' },
        ],
      },
      {
        title: '高频客户端档案',
        links: [
          { label: 'Clash Verge Rev', href: '/clients/clash-verge-rev/' },
          { label: 'FlClash', href: '/clients/flclash/' },
          { label: 'Shadowrocket', href: '/clients/shadowrocket/' },
          { label: 'v2rayN', href: '/clients/v2rayn/' },
          { label: 'v2rayNG', href: '/clients/v2rayng/' },
          { label: 'Stash', href: '/clients/stash/' },
          { label: 'OpenClash', href: '/clients/openclash/' },
        ],
      },
    ];
  }

  if (p.startsWith('/pricing/')) {
    return [
      {
        title: '套餐价格专题',
        links: [
          { label: '套餐价格总览', href: '/pricing/' },
          { label: '月付机场精选', href: '/pricing/monthly/' },
          { label: '年付机场与折算分析', href: '/pricing/yearly/' },
          { label: '低价与一元机场研究', href: '/pricing/budget/' },
          { label: '不限时与永久流量', href: '/pricing/onetime/' },
          { label: '大流量与多设备', href: '/pricing/heavy/' },
          { label: '优惠码与活动核查', href: '/pricing/coupons/' },
        ],
      },
      {
        title: '价格决策工具',
        links: [
          { label: '预算与单价计算器', href: '/tools/budget-calculator/' },
          { label: '多品牌套餐对比', href: '/tools/compare/' },
        ],
      },
    ];
  }

  if (p.startsWith('/clash/')) {
    return [
      {
        title: 'Clash 订阅专题',
        links: [
          { label: 'Clash 梯子总览', href: '/clash/' },
          { label: 'Clash 订阅配置指南', href: '/clash/subscription-guide/' },
          { label: 'Clash 核心与 Mihomo', href: '/clash/mihomo-core/' },
          { label: '分流规则配置详解', href: '/clash/routing-rules/' },
          { label: '兼容 Clash 机场汇总', href: '/clash/compatible-airports/' },
          { label: '订阅转换与安全边界', href: '/clash/subconverter-safety/' },
        ],
      },
      {
        title: '关联网络协议百科',
        links: [
          { label: 'IEPL 与 IPLC 专线区别', href: '/wiki/iepl-vs-iplc/' },
          { label: 'TUN 模式与 DNS 原理', href: '/wiki/tun-and-dns/' },
          { label: 'VLESS 协议解析', href: '/wiki/vless/' },
          { label: '网络百科总览 →', href: '/wiki/' },
        ],
      },
    ];
  }

  if (p.startsWith('/wiki/')) {
    return [
      {
        title: '网络线路与协议百科',
        links: [
          { label: 'IEPL 与 IPLC 专线区别', href: '/wiki/iepl-vs-iplc/' },
          { label: 'BGP 多线中转架构', href: '/wiki/bgp-transit/' },
          { label: '原生 IP 与住宅 IP', href: '/wiki/native-ip/' },
          { label: 'VLESS 协议解析', href: '/wiki/vless/' },
          { label: 'Trojan 协议解析', href: '/wiki/trojan/' },
          { label: 'Shadowsocks 协议', href: '/wiki/shadowsocks/' },
          { label: 'Hysteria 2 协议', href: '/wiki/hysteria2/' },
          { label: 'TUN 模式与 DNS 原理', href: '/wiki/tun-and-dns/' },
        ],
      },
      {
        title: 'Clash 配置联动',
        links: [
          { label: 'Clash 订阅配置指南', href: '/clash/subscription-guide/' },
          { label: '分流规则配置详解', href: '/clash/routing-rules/' },
          { label: '客户端兼容指南', href: '/clients/' },
        ],
      },
    ];
  }

  if (p.startsWith('/help/') || p.startsWith('/risks/')) {
    return [
      {
        title: '故障排查手册',
        links: [
          { label: '故障排查中心', href: '/help/' },
          { label: '订阅导入与更新失败', href: '/help/subscription-failed/' },
          { label: '节点全部超时诊断', href: '/help/node-timeout/' },
          { label: 'DNS 泄露与劫持修复', href: '/help/dns-leak-hijack/' },
          { label: '系统代理冲突解决', href: '/help/system-proxy-conflict/' },
          { label: 'TUN 模式无法联网', href: '/help/tun-mode-issues/' },
          { label: '订阅格式不兼容', href: '/help/client-format-error/' },
          { label: '速度变慢排查路径', href: '/help/slow-speed-diagnosis/' },
        ],
      },
      {
        title: '风险情报与避坑',
        links: [
          { label: '风险情报中心', href: '/risks/' },
          { label: '机场跑路风险预警', href: '/risks/exit-scam-warning/' },
          { label: '长期年付订阅风险', href: '/risks/long-term-plan-risk/' },
          { label: '虚假测速图识别', href: '/risks/fake-speedtest-guide/' },
          { label: '退款政策与 TOS', href: '/risks/refund-and-tos/' },
          { label: '免费机场隐私风险', href: '/risks/free-airport-privacy/' },
        ],
      },
    ];
  }

  // Default contextual sidebar for recommend, scenes, tools, evidence, resources
  return [
    {
      title: '核心推荐专题',
      links: [
        { label: '机场综合推荐榜单', href: '/recommend/' },
        { label: '稳定与 IEPL/IPLC 专线', href: '/recommend/stable/' },
        { label: '低价与性价比精选', href: '/recommend/value/' },
        { label: '新手入门首购指南', href: '/recommend/beginner/' },
        { label: '备用与不限时流量', href: '/recommend/backup/' },
        { label: '年付机场横向筛选', href: '/recommend/yearly/' },
      ],
    },
    {
      title: '场景与工具入口',
      links: [
        { label: 'AI 办公与编程网络', href: '/scenes/ai-office/' },
        { label: '流媒体与跨境解锁', href: '/scenes/streaming/' },
        { label: '实测测速证据中心', href: '/evidence/' },
        { label: '11 项消费决策工具', href: '/tools/' },
      ],
    },
  ];
});
</script>

<template>
  <aside class="ct-sidebar" data-pagefind-ignore aria-label="专题侧边栏">
    <button
      type="button"
      class="ct-sidebar__mobile-btn"
      :aria-expanded="mobileExpanded"
      @click="mobileExpanded = !mobileExpanded"
    >
      <span>展开本栏目导航与主推品牌速览</span>
      <span>{{ mobileExpanded ? '收起 ▲' : '展开 ▼' }}</span>
    </button>

    <div class="ct-sidebar__body" :class="{ 'is-open': mobileExpanded }">
      <!-- Primary Spotlight Card (Guangsuyun ONLY) -->
      <div class="ct-spotlight-card">
        <div class="ct-spotlight-card__top">
          <span class="ct-badge ct-badge--coral">唯一主推</span>
          <span class="ct-spotlight-card__year">2020年运营</span>
        </div>
        <div class="ct-spotlight-card__name">光速云</div>
        <p class="ct-spotlight-card__desc">
          年付轻量版 ¥99/年（69GB/月） · 极速版 ¥25/月（168GB/月） · 永久套餐 ¥147（247GB）
        </p>
        <div class="ct-spotlight-card__code">
          优惠码：<code>AMM</code>
        </div>
        <div class="ct-spotlight-card__btns">
          <a href="/brands/guangsuyun/" class="ct-btn ct-btn--outline ct-btn--sm">查看深度评测</a>
          <a
            v-if="gsy?.affiliateUrl"
            :href="gsy.affiliateUrl"
            target="_blank"
            rel="nofollow sponsored noopener"
            class="ct-btn ct-btn--primary ct-btn--sm"
            @click="trackCtaClick('guangsuyun', 'sidebar')"
          >
            前往注册
          </a>
        </div>
        <p class="ct-spotlight-card__note">{{ SITE_META.disclosure }}</p>
      </div>

      <!-- Dynamic Topic Nav Groups -->
      <div v-for="group in sectionGroups" :key="group.title" class="ct-side-group">
        <div class="ct-side-group__title">{{ group.title }}</div>
        <ul class="ct-side-list">
          <li v-for="link in group.links" :key="link.href">
            <a
              :href="link.href"
              class="ct-side-link"
              :class="{ 'is-active': route.path === link.href }"
            >
              {{ link.label }}
            </a>
          </li>
        </ul>
      </div>

      <!-- Data Integrity Notice -->
      <div class="ct-side-notice">
        <strong>数据与风险提示</strong>
        <p>本站商业推荐位与实测证据独立标注。套餐价格与解锁表现随时变化，请以结账页实时条款为准。</p>
        <a href="/risks/">查看购前风险核查 →</a>
      </div>
    </div>
  </aside>
</template>

<style scoped>
.ct-sidebar {
  width: 268px;
  flex-shrink: 0;
  align-self: stretch;
}

.ct-sidebar__mobile-btn {
  display: none;
  width: 100%;
  justify-content: space-between;
  align-items: center;
  padding: 11px 14px;
  border-radius: 10px;
  border: 1px solid var(--ct-border-strong);
  background: var(--ct-bg-soft);
  color: var(--ct-ink);
  font-size: 14px;
  font-weight: 600;
  cursor: pointer;
  margin-bottom: 14px;
}

.ct-sidebar__body {
  position: sticky;
  top: 76px;
  display: flex;
  flex-direction: column;
  gap: 12px;
  max-height: calc(100vh - 92px);
  overflow-y: auto;
  scrollbar-width: thin;
  scrollbar-color: #cbd5e1 transparent;
  padding-right: 4px;
  padding-bottom: 12px;
}

.ct-spotlight-card {
  background: linear-gradient(160deg, #ffffff 0%, #f5f7ff 100%);
  border: 1px solid var(--ct-primary-border);
  border-radius: var(--ct-radius);
  padding: 12px 13px;
  box-shadow: var(--ct-shadow-xs);
}

.ct-spotlight-card__top {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 6px;
}

.ct-spotlight-card__year {
  font-size: 11.5px;
  color: var(--ct-ink-muted);
  font-weight: 600;
}

.ct-spotlight-card__name {
  font-size: 16.5px;
  font-weight: 800;
  color: var(--ct-ink);
  margin-bottom: 4px;
}

.ct-spotlight-card__desc {
  margin: 0 0 8px;
  font-size: 12px;
  line-height: 1.48;
  color: var(--ct-ink-secondary);
}

.ct-spotlight-card__code {
  font-size: 12px;
  color: var(--ct-ink-secondary);
  margin-bottom: 8px;
}

.ct-spotlight-card__code code {
  background: var(--ct-coral-soft);
  color: var(--ct-coral);
  padding: 2px 7px;
  border-radius: 5px;
  font-weight: 700;
}

.ct-spotlight-card__btns {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 7px;
}

.ct-spotlight-card__note {
  margin: 6px 0 0;
  font-size: 10.5px;
  line-height: 1.38;
  color: var(--ct-ink-muted);
}

.ct-side-group {
  border: 1px solid var(--ct-border);
  border-radius: var(--ct-radius);
  padding: 10px 12px;
  background: #ffffff;
}

.ct-side-group__title {
  font-size: 12px;
  font-weight: 750;
  color: var(--ct-ink);
  margin-bottom: 6px;
  padding-bottom: 5px;
  border-bottom: 1px solid var(--ct-border);
}

.ct-side-list {
  list-style: none;
  margin: 0;
  padding: 0;
  display: flex;
  flex-direction: column;
  gap: 2px;
}

.ct-side-link {
  display: block;
  padding: 4.5px 8px;
  border-radius: 6px;
  font-size: 13px;
  line-height: 1.4;
  color: var(--ct-ink-secondary);
}

.ct-side-link:hover,
.ct-side-link.is-active {
  background: var(--ct-primary-soft);
  color: var(--ct-primary);
  font-weight: 600;
}

.ct-side-notice {
  background: var(--ct-warn-soft);
  border: 1px solid var(--ct-warn-border);
  border-radius: var(--ct-radius);
  padding: 10px 12px;
  font-size: 12px;
  color: #78350f;
}

.ct-side-notice strong {
  display: block;
  margin-bottom: 4px;
}

.ct-side-notice p {
  margin: 0 0 6px;
  line-height: 1.55;
}

.ct-side-notice a {
  font-weight: 600;
  color: var(--ct-warn);
}

@media (max-width: 980px) {
  .ct-sidebar {
    width: 100%;
  }
  .ct-sidebar__mobile-btn {
    display: flex;
  }
  .ct-sidebar__body {
    position: static;
    max-height: none;
    display: none;
    margin-bottom: 20px;
  }
  .ct-sidebar__body.is-open {
    display: flex;
  }
}
</style>
