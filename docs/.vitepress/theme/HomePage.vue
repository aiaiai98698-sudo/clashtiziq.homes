<script setup lang="ts">
import { computed, ref } from 'vue';
import { useData } from 'vitepress';
import {
  brands,
  plans,
  clients,
  evidences,
  protocols,
  networks,
  risks,
  changelog,
  SITE_META,
  getBrandPlans,
  formatPrice,
  trackCtaClick,
} from '../data';
import PagefindSearch from './PagefindSearch.vue';
import BrandDirectoryList from '../../../components/BrandDirectoryList.vue';
import DataVisualCharts from '../../../components/DataVisualCharts.vue';
import EvidenceGallery from '../../../components/EvidenceGallery.vue';

const { frontmatter } = useData();
const copied = ref(false);

const gsy = computed(() => brands.find((b) => b.slug === 'guangsuyun')!);
const gsyPlans = computed(() => getBrandPlans('guangsuyun'));
const homeFaqs = computed<Array<{ q: string; a: string }>>(() =>
  Array.isArray(frontmatter.value.faq) ? frontmatter.value.faq : []
);

const platformCards = [
  { name: 'Windows', href: '/clients/windows/', count: clients.filter((c) => c.platforms.includes('Windows')).length, top: 'Clash Verge Rev · v2rayN · FlClash' },
  { name: 'macOS', href: '/clients/macos/', count: clients.filter((c) => c.platforms.includes('macOS')).length, top: 'Clash Verge Rev · Surge Mac · sing-box' },
  { name: 'Android', href: '/clients/android/', count: clients.filter((c) => c.platforms.includes('Android')).length, top: 'FlClash · v2rayNG · Clash Meta' },
  { name: 'iOS / iPadOS', href: '/clients/ios/', count: clients.filter((c) => c.platforms.includes('iOS/iPadOS')).length, top: 'Shadowrocket · Stash · Quantumult X' },
  { name: 'Linux', href: '/clients/linux/', count: clients.filter((c) => c.platforms.includes('Linux')).length, top: 'Clash Verge Rev · v2rayA · sing-box' },
  { name: 'OpenWrt 路由', href: '/clients/openwrt/', count: clients.filter((c) => c.platforms.includes('OpenWrt')).length, top: 'OpenClash · PassWall2 · Nikki' },
];

const budgetEntries = [
  { title: '月付灵活试水', range: '¥15–¥40/月', desc: '降低资金沉没风险，适合新手首购与按月按需续费。', href: '/pricing/monthly/' },
  { title: '高性价比年付', range: '¥79–¥120/年', desc: '区分一次性年付总价与折合月价，严查流量重置规则。', href: '/pricing/yearly/' },
  { title: '不限时永久流量', range: '按总流量买断', desc: '适合低频用户与主线之外的第二备用订阅方案。', href: '/pricing/onetime/' },
  { title: '大流量与多设备', range: '300GB–1500GB+', desc: '面向高清视频、AI 研发、团队与家庭多终端并发场景。', href: '/pricing/heavy/' },
];

const deepArticles = [
  { tag: '万字主推深评', title: '光速云深度评测：套餐、IEPL/IPLC 专线、三网实测与购前核查', href: '/brands/guangsuyun/' },
  { tag: '综合推荐支柱', title: '2026–2027 靠谱机场推荐与横向选择方法论', href: '/recommend/' },
  { tag: 'Clash 核心专题', title: 'Clash 梯子与 Mihomo 内核订阅配置全指南', href: '/clash/' },
  { tag: 'AI 办公场景', title: 'ChatGPT / Claude / Gemini 网络条件与节点排查', href: '/scenes/chatgpt-claude-gemini/' },
  { tag: '技术线路百科', title: 'IEPL 与 IPLC 专线区别、BGP 中转与原生 IP 实务', href: '/wiki/iepl-vs-iplc/' },
  { tag: '避坑与风险', title: '机场跑路预警信号、虚假测速识别与购前核对', href: '/risks/exit-scam-warning/' },
];

function copyPromo(): void {
  if (typeof navigator !== 'undefined' && navigator.clipboard) {
    navigator.clipboard.writeText('AMM').catch(() => {});
  }
  copied.value = true;
  setTimeout(() => (copied.value = false), 2000);
}
</script>

<template>
  <main class="ct-home" data-pagefind-body>
    <!-- 1. Original Panoramic Subscription Atlas Hero -->
    <section class="ct-hero">
      <div class="ct-container ct-hero__grid">
        <div class="ct-hero__left">
          <div class="ct-hero__eyebrow">
            <span class="ct-badge ct-badge--primary">全景订阅目录 · Panoramic Atlas</span>
            <span class="ct-hero__updated">2026-12-17 全库复核</span>
          </div>
          <h1 class="ct-hero__h1">2026–2027 Clash 梯子推荐与机场订阅指南</h1>
          <p class="ct-hero__lead">
            <strong>{{ SITE_META.valueProp }}</strong>
            clash梯子全建立统一机场品牌数据库、透明套餐单价口径、28 款代理客户端档案与 24 份实测截图证据，帮助你在购买前看清价格周期、协议兼容与潜在风险。
          </p>

          <div class="ct-hero__actions">
            <a href="/recommend/" class="ct-btn ct-btn--primary">查看机场推荐</a>
            <a href="/pricing/" class="ct-btn ct-btn--outline">比较订阅套餐</a>
            <a href="/clients/" class="ct-btn ct-btn--outline">查找 Clash 客户端</a>
            <a href="/brands/guangsuyun/" class="ct-btn ct-btn--coral">浏览光速云评测</a>
          </div>

          <div class="ct-hero__stats ct-num">
            <div class="ct-stat-chip"><strong>{{ brands.length }}</strong><span>收录机场品牌</span></div>
            <div class="ct-stat-chip"><strong>{{ plans.length }}</strong><span>核对套餐档位</span></div>
            <div class="ct-stat-chip"><strong>{{ clients.length }}</strong><span>代理客户端档案</span></div>
            <div class="ct-stat-chip"><strong>{{ evidences.length }}</strong><span>原始实测截图</span></div>
          </div>
        </div>

        <!-- Right: Original 3D Layered Network & Subscription Atlas SVG Visual -->
        <div class="ct-hero__visual" aria-hidden="true">
          <svg viewBox="0 0 540 410" width="540" height="410" class="ct-hero-svg">
            <defs>
              <linearGradient id="heroCardGrad" x1="0" y1="0" x2="1" y2="1">
                <stop offset="0%" stop-color="#101827" />
                <stop offset="100%" stop-color="#1E293B" />
              </linearGradient>
              <linearGradient id="orbitGrad" x1="0" y1="0" x2="1" y2="0">
                <stop offset="0%" stop-color="#6366F1" />
                <stop offset="50%" stop-color="#38BDF8" />
                <stop offset="100%" stop-color="#FB7185" />
              </linearGradient>
            </defs>

            <!-- Soft Backdrop Plate -->
            <rect x="14" y="16" width="512" height="378" rx="22" fill="#F1F5F9" stroke="#CBD5E1" stroke-width="1.2" />
            <!-- Subtle Editorial Grid -->
            <g stroke="#E2E8F0" stroke-width="1">
              <line x1="14" y1="90" x2="526" y2="90" />
              <line x1="14" y1="170" x2="526" y2="170" />
              <line x1="14" y1="250" x2="526" y2="250" />
              <line x1="14" y1="330" x2="526" y2="330" />
              <line x1="140" y1="16" x2="140" y2="394" />
              <line x1="270" y1="16" x2="270" y2="394" />
              <line x1="400" y1="16" x2="400" y2="394" />
            </g>

            <!-- Isometric Data Orbits -->
            <ellipse cx="270" cy="185" rx="210" ry="74" fill="none" stroke="url(#orbitGrad)" stroke-width="2" stroke-dasharray="6 5" opacity="0.7" />
            <ellipse cx="270" cy="185" rx="145" ry="48" fill="none" stroke="#4338CA" stroke-width="1.5" opacity="0.45" />

            <!-- Primary Dark Observatory Card -->
            <rect x="44" y="42" width="300" height="194" rx="16" fill="url(#heroCardGrad)" stroke="#334155" stroke-width="1.4" />
            <circle cx="66" cy="64" r="4.5" fill="#FB7185" />
            <circle cx="80" cy="64" r="4.5" fill="#FBBF24" />
            <circle cx="94" cy="64" r="4.5" fill="#34D399" />
            <text x="114" y="68" fill="#94A3B8" font-size="11" font-family="ui-monospace, monospace">ATLAS // SUBSCRIPTION INDEX</text>
            <text x="64" y="102" fill="#FFFFFF" font-size="15" font-weight="700">全景节点与订阅索引</text>
            <text x="64" y="124" fill="#94A3B8" font-size="11.5">统一核查：价格 · 流量 · 协议 · 客户端</text>

            <!-- Mini Metric Bars inside Observatory -->
            <rect x="64" y="144" width="256" height="10" rx="5" fill="#1E2B40" />
            <rect x="64" y="144" width="218" height="10" rx="5" fill="#6366F1" />
            <text x="64" y="170" fill="#CBD5E1" font-size="10.5">HK / JP / SG / TW / US 地区覆盖追踪</text>

            <rect x="64" y="182" width="256" height="10" rx="5" fill="#1E2B40" />
            <rect x="64" y="182" width="176" height="10" rx="5" fill="#54C6A0" />
            <text x="64" y="208" fill="#CBD5E1" font-size="10.5">18 家品牌保留 24 份原始实测截图</text>

            <!-- Floating Brand Spotlight Panel -->
            <rect x="268" y="200" width="242" height="162" rx="16" fill="#FFFFFF" stroke="#C7D2FE" stroke-width="1.6" />
            <rect x="284" y="216" width="66" height="20" rx="10" fill="#FFF1F2" stroke="#FECDD3" />
            <text x="317" y="230" text-anchor="middle" fill="#E11D48" font-size="10.5" font-weight="700">唯一主推</text>
            <text x="362" y="230" fill="#64748B" font-size="10.5">2020年运营</text>
            <text x="284" y="260" fill="#0F172A" font-size="17" font-weight="800">光速云 · 4档核验</text>
            <text x="284" y="284" fill="#334155" font-size="12">极速版 ¥25/月 · 168GB</text>
            <text x="284" y="304" fill="#334155" font-size="12">轻量版 ¥99/年 · 69GB/月</text>
            <text x="284" y="324" fill="#334155" font-size="12">永久包 ¥147 · 247GB总量</text>
            <rect x="284" y="336" width="134" height="16" rx="4" fill="#EEF2FF" />
            <text x="290" y="348" fill="#4338CA" font-size="10.5" font-weight="700">优惠码 AMM · Clash 兼容</text>

            <!-- Floating Client Terminal Pill -->
            <rect x="30" y="268" width="222" height="94" rx="14" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.4" />
            <text x="46" y="294" fill="#4338CA" font-size="11.5" font-weight="700">终端与内核兼容矩阵</text>
            <text x="46" y="317" fill="#0F172A" font-size="12.5" font-weight="700">Mihomo / sing-box / Xray</text>
            <text x="46" y="339" fill="#64748B" font-size="10.5">Win · macOS · iOS · Android · 路由器</text>

            <!-- Orbiting Accent Nodes -->
            <circle cx="445" cy="94" r="9" fill="#4338CA" stroke="#FFFFFF" stroke-width="2.5" />
            <circle cx="478" cy="144" r="6" fill="#E11D48" stroke="#FFFFFF" stroke-width="2" />
            <circle cx="388" cy="72" r="5" fill="#10B981" stroke="#FFFFFF" stroke-width="2" />
          </svg>
        </div>
      </div>
    </section>

    <!-- 2. Sitewide Instant Search -->
    <section class="ct-section ct-section--tight">
      <div class="ct-container">
        <PagefindSearch mode="inline" />
      </div>
    </section>

    <!-- 3. Guangsuyun Exclusive Primary Spotlight -->
    <section class="ct-section">
      <div class="ct-container">
        <div class="ct-sec-head">
          <div>
            <span class="ct-badge ct-badge--coral">唯一主推品牌专区 · 商业编辑推荐位</span>
            <h2>光速云：2020 年运营综合型 IEPL/IPLC 机场深度档案</h2>
          </div>
          <a href="/brands/guangsuyun/" class="ct-btn ct-btn--outline ct-btn--sm">阅读光速云万字深度评测 →</a>
        </div>

        <div class="ct-gsy-box">
          <div class="ct-gsy-box__left">
            <p class="ct-gsy-box__lead">
              光速云是本站唯一主推品牌（商业编辑推荐位，不冒充实测性能第一）。专用品牌资料显示自 2020 年运营，采用 IEPL/企业级内网专线及部分套餐全球 IPLC 架构，支持 VLESS 协议与自研客户端 + Clash / Shadowrocket 第三方订阅，不限设备数，并已在本站归档 2026-08-11 及 2026-08-19 共 6 份三网测速与流媒体/AI 检测原始截图。
            </p>
            <div class="ct-gsy-box__tags">
              <span class="ct-badge ct-badge--primary">IEPL / IPLC 专线</span>
              <span class="ct-badge ct-badge--primary">VLESS & Shadowsocks</span>
              <span class="ct-badge ct-badge--success">6 份原始实测截图</span>
              <span class="ct-badge ct-badge--neutral">自研 + Clash 第三方订阅</span>
              <span class="ct-badge ct-badge--neutral">支付宝 / 微信 / USDT</span>
            </div>

            <div class="ct-gsy-box__cta-row">
              <div class="ct-gsy-promo">
                <span>新人优惠码：</span>
                <code>AMM</code>
                <button type="button" class="ct-btn ct-btn--outline ct-btn--sm" @click="copyPromo">
                  {{ copied ? '已复制 AMM' : '复制优惠码' }}
                </button>
              </div>
              <a
                v-if="gsy?.affiliateUrl"
                :href="gsy.affiliateUrl"
                target="_blank"
                rel="nofollow sponsored noopener"
                class="ct-btn ct-btn--coral"
                @click="trackCtaClick('guangsuyun', 'home-spotlight')"
              >
                前往光速云注册入口 ↗
              </a>
            </div>
            <p class="ct-disclosure">
              {{ SITE_META.disclosure }}本站为独立消费决策研究平台，非光速云官方网站；年付折合价不代表支持按月付款，具体活动与节点解锁以结账页为准。
            </p>
          </div>

          <div class="ct-gsy-box__plans">
            <div class="ct-gsy-plan-grid">
              <div v-for="p in gsyPlans" :key="p.planId" class="ct-gsy-plan">
                <div class="ct-gsy-plan__top">
                  <strong>{{ p.name }}</strong>
                  <span class="ct-badge ct-badge--primary">{{ p.billingCycle }}</span>
                </div>
                <div class="ct-gsy-plan__price ct-num">{{ formatPrice(p.priceCny) }}<span>{{ p.billingCycle === '月付' ? '/月' : p.billingCycle === '年付' ? '/年' : '/次' }}</span></div>
                <div class="ct-gsy-plan__meta">{{ p.trafficLabel }}</div>
                <div class="ct-gsy-plan__sub">{{ p.lineType }} · {{ p.deviceLimit }}</div>
              </div>
            </div>
            <div class="ct-gsy-sublinks">
              <a href="/brands/guangsuyun/plans/">套餐与折扣详解</a>
              <a href="/brands/guangsuyun/tutorial/">Clash 订阅教程</a>
              <a href="/brands/guangsuyun/speedtest/">三网实测与解锁图</a>
              <a href="/brands/guangsuyun/alternatives/">同价位横向对比</a>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 4. Panoramic Vertical Long-Form Brand Directory (All 34 Brands) -->
    <section class="ct-section ct-section--soft" id="brand-directory">
      <div class="ct-container">
        <div class="ct-sec-head">
          <div>
            <span class="ct-badge ct-badge--primary">全库 34 家实体 · 静态 HTML 完整可抓取</span>
            <h2>全品牌纵向推荐长榜单与资料目录</h2>
          </div>
          <a href="/brands/" class="ct-btn ct-btn--outline ct-btn--sm">进入完整品牌数据库 →</a>
        </div>
        <BrandDirectoryList />
      </div>
    </section>

    <!-- 5. Budget & Traffic Decision Entries -->
    <section class="ct-section">
      <div class="ct-container">
        <div class="ct-sec-head">
          <div>
            <h2>按预算、付款周期与流量需求选购</h2>
            <p class="ct-sec-sub">先确定真实月消耗与资金风险承受度，再挑选合适付款周期。</p>
          </div>
          <a href="/tools/budget-calculator/" class="ct-btn ct-btn--outline ct-btn--sm">打开预算与单价计算器 →</a>
        </div>
        <div class="ct-grid-4">
          <a v-for="item in budgetEntries" :key="item.href" :href="item.href" class="ct-entry-card">
            <span class="ct-badge ct-badge--primary ct-num">{{ item.range }}</span>
            <h3>{{ item.title }}</h3>
            <p>{{ item.desc }}</p>
            <span class="ct-entry-card__go">进入专题 →</span>
          </a>
        </div>
      </div>
    </section>

    <!-- 6. Real Pricing Bar Chart & Unit Cost -->
    <section class="ct-section ct-section--soft">
      <div class="ct-container">
        <div class="ct-sec-head">
          <div>
            <h2>机场月付价格与名义流量单价数据对照</h2>
            <p class="ct-sec-sub">全部数值直接读取自统一 JSON 套餐数据库，零虚构评分。</p>
          </div>
          <a href="/pricing/" class="ct-btn ct-btn--outline ct-btn--sm">查看完整价格中心 →</a>
        </div>
        <DataVisualCharts mode="pricing-bar" :limit="12" />
      </div>
    </section>

    <!-- 7. Clash Client Compatibility Overview -->
    <section class="ct-section">
      <div class="ct-container">
        <div class="ct-sec-head">
          <div>
            <h2>Clash 与全平台代理客户端知识库（28 款）</h2>
            <p class="ct-sec-sub">覆盖 Windows、macOS、Android、iOS/iPadOS、Linux 与 OpenWrt 路由器，均指向官方发布源。</p>
          </div>
          <a href="/clients/" class="ct-btn ct-btn--outline ct-btn--sm">查看 28 款客户端大全 →</a>
        </div>
        <div class="ct-grid-3">
          <a v-for="p in platformCards" :key="p.name" :href="p.href" class="ct-entry-card">
            <div class="ct-plat-head">
              <strong>{{ p.name }}</strong>
              <span class="ct-badge ct-badge--neutral ct-num">{{ p.count }} 款收录</span>
            </div>
            <p>{{ p.top }}</p>
            <span class="ct-entry-card__go">查看平台配置指南 →</span>
          </a>
        </div>
      </div>
    </section>

    <!-- 8. AI Office & Streaming Scenarios -->
    <section class="ct-section ct-section--soft">
      <div class="ct-container">
        <div class="ct-sec-head">
          <div>
            <h2>AI 办公、流媒体与多场景使用指南</h2>
            <p class="ct-sec-sub">将「节点连通性」「出口 IP 地区」与「平台账号地区政策」分开核查，拒绝笼统承诺。</p>
          </div>
          <a href="/scenes/" class="ct-btn ct-btn--outline ct-btn--sm">进入全部场景专题 →</a>
        </div>
        <DataVisualCharts mode="availability" :limit="10" />
      </div>
    </section>

    <!-- 9. Real Network Evidence Showcase -->
    <section class="ct-section">
      <div class="ct-container">
        <div class="ct-sec-head">
          <div>
            <h2>真实网络测速与解锁原始截图证据中心</h2>
            <p class="ct-sec-sub">收录 18 家品牌共 24 份原始截图（含 2026-08-19 光速云三网测速解锁及 2026-08-11 批次），异常与 0B 节点如实保留。</p>
          </div>
          <a href="/evidence/" class="ct-btn ct-btn--outline ct-btn--sm">浏览全部 24 份证据 →</a>
        </div>
        <EvidenceGallery :limit="6" title="精选原始测速与流媒体/AI 检测截图快照" />
      </div>
    </section>

    <!-- 10. Lines & Protocols Knowledge Strip -->
    <section class="ct-section ct-section--soft">
      <div class="ct-container">
        <div class="ct-sec-head">
          <div>
            <h2>网络线路与传输协议技术百科</h2>
            <p class="ct-sec-sub">搞懂 IEPL、IPLC、BGP、VLESS、Trojan、Shadowsocks 与 Hysteria 2 的真实边界。</p>
          </div>
          <a href="/wiki/" class="ct-btn ct-btn--outline ct-btn--sm">进入网络百科 →</a>
        </div>
        <DataVisualCharts mode="topology" />
        <div class="ct-grid-4" style="margin-top: 16px;">
          <a v-for="pr in protocols.slice(0, 4)" :key="pr.id" :href="pr.canonicalUrl" class="ct-entry-card">
            <span class="ct-badge ct-badge--primary">{{ pr.category }}</span>
            <h3>{{ pr.name }}</h3>
            <p>{{ pr.summary }}</p>
          </a>
        </div>
      </div>
    </section>

    <!-- 11. Beginner 4-Step Workflow & 12. Risk Alerts -->
    <section class="ct-section">
      <div class="ct-container ct-two-col">
        <div class="ct-card">
          <span class="ct-badge ct-badge--primary">新手 4 步上手流程</span>
          <h2 style="margin: 10px 0 14px; font-size: 20px;">从选购机场到完成 Clash 分流配置</h2>
          <ol class="ct-steps-ol">
            <li><strong>评估预算与月流量：</strong>使用 <a href="/tools/budget-calculator/">流量与单价计算器</a>，新手优先月付或小额年付试水。</li>
            <li><strong>核实客户端兼容：</strong>确认目标品牌提供 Clash/Mihomo 通用订阅还是专属客户端，下载官方正版 <a href="/clients/clash-verge-rev/">Clash Verge Rev</a>。</li>
            <li><strong>导入订阅并选规则模式：</strong>在客户端粘贴订阅 URL，启用规则（Rule）分流，避免国内网站绕行境外。</li>
            <li><strong>实测本地宽带表现：</strong>用 <a href="/resources/network-diagnostics/">Cloudflare Speed Test</a> 验证晚高峰稳定性与 DNS 状态。</li>
          </ol>
        </div>

        <div class="ct-card ct-card--warn-edge">
          <span class="ct-badge ct-badge--coral">风险预警与购前避坑</span>
          <h2 style="margin: 10px 0 14px; font-size: 20px;">购买订阅前必须核查的 5 类风险</h2>
          <ul class="ct-risk-ul">
            <li v-for="r in risks" :key="r.riskId">
              <a :href="r.relatedUrl"><strong>[{{ r.severity }}] {{ r.title }}</strong></a>
              <span> — {{ r.summary }}</span>
            </li>
          </ul>
        </div>
      </div>
    </section>

    <!-- 13. Featured Deep Research Articles -->
    <section class="ct-section ct-section--soft">
      <div class="ct-container">
        <div class="ct-sec-head">
          <div>
            <h2>核心深度评测与专题支柱文章</h2>
          </div>
          <a href="/sitemap/" class="ct-btn ct-btn--outline ct-btn--sm">查看全站内容地图 →</a>
        </div>
        <div class="ct-grid-3">
          <a v-for="art in deepArticles" :key="art.href" :href="art.href" class="ct-entry-card">
            <span class="ct-badge ct-badge--primary">{{ art.tag }}</span>
            <h3>{{ art.title }}</h3>
            <span class="ct-entry-card__go">阅读全文 →</span>
          </a>
        </div>
      </div>
    </section>

    <!-- 14. Verbatim FAQ (synced with JSON-LD FAQPage) -->
    <section v-if="homeFaqs.length > 0" class="ct-section" id="faq">
      <div class="ct-container">
        <h2>常见问题解答（Answer-First 核心问答）</h2>
        <div class="ct-faq-grid">
          <div v-for="(item, idx) in homeFaqs" :key="idx" class="ct-faq-box">
            <h3>{{ item.q }}</h3>
            <p>{{ item.a }}</p>
          </div>
        </div>
      </div>
    </section>

    <!-- 15. Latest Data & Content Changelog -->
    <section class="ct-section ct-section--soft">
      <div class="ct-container">
        <div class="ct-sec-head">
          <div>
            <h2>最新数据核查与内容更新记录</h2>
          </div>
          <a href="/changelog/" class="ct-btn ct-btn--outline ct-btn--sm">查看全部更新日志 →</a>
        </div>
        <div class="ct-card" v-for="log in changelog.slice(0, 1)" :key="log.version">
          <div class="ct-log-head">
            <span class="ct-badge ct-badge--success ct-num">{{ log.date }}</span>
            <strong>{{ log.version }} · {{ log.scope }}</strong>
          </div>
          <p style="margin: 8px 0 10px; font-size: 14px; color: var(--ct-ink-secondary);">{{ log.summary }}</p>
          <ul style="margin: 0; padding-left: 20px; font-size: 13.5px; color: var(--ct-ink-muted);">
            <li v-for="it in log.items" :key="it">{{ it }}</li>
          </ul>
        </div>
      </div>
    </section>
  </main>
</template>

<style scoped>
.ct-hero {
  background: radial-gradient(circle at 12% 10%, #eef2ff 0%, #ffffff 48%, #f8fafc 100%);
  border-bottom: 1px solid var(--ct-border);
  padding: 44px 0 40px;
}

.ct-hero__grid {
  display: grid;
  grid-template-columns: 1.15fr 0.95fr;
  align-items: center;
  gap: 32px;
}

.ct-hero__eyebrow {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 10px;
  margin-bottom: 14px;
}

.ct-hero__updated {
  font-size: 12.5px;
  color: var(--ct-ink-muted);
  font-weight: 600;
}

.ct-hero__h1 {
  margin: 0 0 14px;
  font-size: clamp(1.9rem, 3.4vw, 2.75rem);
  line-height: 1.22;
  letter-spacing: -0.025em;
  color: var(--ct-ink);
  font-weight: 850;
}

.ct-hero__lead {
  margin: 0 0 22px;
  font-size: 15.5px;
  line-height: 1.75;
  color: var(--ct-ink-secondary);
}

.ct-hero__actions {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  margin-bottom: 24px;
}

.ct-hero__stats {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 10px;
}

.ct-stat-chip {
  background: #ffffff;
  border: 1px solid var(--ct-border);
  border-radius: 10px;
  padding: 10px 12px;
  display: flex;
  flex-direction: column;
}

.ct-stat-chip strong {
  font-size: 20px;
  font-weight: 850;
  color: var(--ct-primary);
  line-height: 1.2;
}

.ct-stat-chip span {
  font-size: 12px;
  color: var(--ct-ink-muted);
  margin-top: 2px;
}

.ct-hero-svg {
  width: 100%;
  height: auto;
  display: block;
}

.ct-section {
  padding: 46px 0;
}

.ct-section--tight {
  padding: 24px 0 8px;
}

.ct-section--soft {
  background: var(--ct-bg-soft);
  border-top: 1px solid var(--ct-border);
  border-bottom: 1px solid var(--ct-border);
}

.ct-sec-head {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: flex-end;
  gap: 12px;
  margin-bottom: 20px;
}

.ct-sec-head h2 {
  margin: 6px 0 0;
  font-size: clamp(1.35rem, 2.2vw, 1.7rem);
  font-weight: 800;
  color: var(--ct-ink);
  line-height: 1.3;
}

.ct-sec-sub {
  margin: 5px 0 0;
  font-size: 14px;
  color: var(--ct-ink-muted);
}

.ct-gsy-box {
  display: grid;
  grid-template-columns: 1.05fr 1.15fr;
  gap: 24px;
  padding: 24px;
  border-radius: var(--ct-radius-lg);
  border: 1.5px solid var(--ct-coral-border);
  background: linear-gradient(135deg, #ffffff 0%, #fff8f9 55%, #eef2ff 100%);
  box-shadow: var(--ct-shadow-sm);
}

.ct-gsy-box__lead {
  margin: 0 0 14px;
  font-size: 14.5px;
  line-height: 1.75;
  color: var(--ct-ink-secondary);
}

.ct-gsy-box__tags {
  display: flex;
  flex-wrap: wrap;
  gap: 7px;
  margin-bottom: 16px;
}

.ct-gsy-box__cta-row {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 12px;
  margin-bottom: 10px;
}

.ct-gsy-promo {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 5px 10px;
  background: #ffffff;
  border: 1px solid var(--ct-coral-border);
  border-radius: 9px;
  font-size: 13.5px;
}

.ct-gsy-promo code {
  color: var(--ct-coral);
  font-weight: 800;
  font-size: 15px;
}

.ct-gsy-plan-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 12px;
}

.ct-gsy-plan {
  background: #ffffff;
  border: 1px solid var(--ct-border);
  border-radius: 12px;
  padding: 14px;
}

.ct-gsy-plan__top {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 6px;
  font-size: 14px;
}

.ct-gsy-plan__price {
  font-size: 22px;
  font-weight: 850;
  color: var(--ct-primary);
  margin: 6px 0 3px;
}

.ct-gsy-plan__price span {
  font-size: 12.5px;
  font-weight: 600;
  color: var(--ct-ink-muted);
}

.ct-gsy-plan__meta {
  font-size: 13px;
  font-weight: 600;
  color: var(--ct-ink);
}

.ct-gsy-plan__sub {
  font-size: 12px;
  color: var(--ct-ink-muted);
  margin-top: 3px;
}

.ct-gsy-sublinks {
  display: flex;
  flex-wrap: wrap;
  gap: 12px;
  margin-top: 12px;
  font-size: 13px;
  font-weight: 600;
}

.ct-grid-4 {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 14px;
}

.ct-grid-3 {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 14px;
}

.ct-entry-card {
  display: flex;
  flex-direction: column;
  gap: 8px;
  padding: 18px;
  border: 1px solid var(--ct-border);
  border-radius: var(--ct-radius);
  background: #ffffff;
  color: var(--ct-ink);
}

.ct-entry-card:hover {
  border-color: var(--ct-primary);
  box-shadow: var(--ct-shadow-sm);
}

.ct-entry-card h3 {
  margin: 0;
  font-size: 16px;
  font-weight: 750;
  color: var(--ct-ink);
}

.ct-entry-card p {
  margin: 0;
  font-size: 13.5px;
  color: var(--ct-ink-muted);
  line-height: 1.6;
}

.ct-entry-card__go {
  margin-top: auto;
  font-size: 13px;
  font-weight: 700;
  color: var(--ct-primary);
}

.ct-plat-head {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 8px;
}

.ct-two-col {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 20px;
}

.ct-card--warn-edge {
  border-left: 4px solid var(--ct-coral);
}

.ct-steps-ol,
.ct-risk-ul {
  margin: 0;
  padding-left: 20px;
  display: flex;
  flex-direction: column;
  gap: 10px;
  font-size: 14px;
  color: var(--ct-ink-secondary);
}

.ct-faq-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 14px;
  margin-top: 16px;
}

.ct-faq-box {
  padding: 18px;
  border: 1px solid var(--ct-border);
  border-radius: var(--ct-radius);
  background: var(--ct-bg-soft);
}

.ct-faq-box h3 {
  margin: 0 0 8px;
  font-size: 15.5px;
  color: var(--ct-ink);
}

.ct-faq-box p {
  margin: 0;
  font-size: 14px;
  color: var(--ct-ink-secondary);
}

.ct-log-head {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 10px;
}

@media (max-width: 1024px) {
  .ct-hero__grid,
  .ct-gsy-box,
  .ct-two-col {
    grid-template-columns: 1fr;
  }
  .ct-grid-4 {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
  .ct-grid-3 {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
}

@media (max-width: 640px) {
  .ct-hero {
    padding: 28px 0 26px;
  }
  .ct-hero__stats {
    grid-template-columns: repeat(2, minmax(0, 1fr));
  }
  .ct-gsy-plan-grid,
  .ct-grid-4,
  .ct-grid-3,
  .ct-faq-grid {
    grid-template-columns: 1fr;
  }
  .ct-gsy-box {
    padding: 16px;
  }
}
</style>
