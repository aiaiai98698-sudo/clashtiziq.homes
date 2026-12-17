<script setup lang="ts">
import { computed } from 'vue';
import {
  brands,
  plans,
  compatibility,
  serviceAvailability,
  regions,
  getBrand,
} from '../docs/.vitepress/data';

const props = defineProps<{
  mode:
    | 'pricing-bar'
    | 'unit-cost'
    | 'compatibility'
    | 'availability'
    | 'regions'
    | 'completeness'
    | 'topology'
    | 'historical-speed';
  brandSlug?: string;
  limit?: number;
}>();

// 1. Pricing horizontal bar chart (Monthly verified plans)
const monthlyBarRows = computed(() => {
  const bestPerBrand = new Map<string, { brand: string; slug: string; plan: string; price: number; traffic: number | null; isPrimary: boolean }>();
  for (const p of plans) {
    if (p.billingCycle !== '月付' || p.priceCny === null || p.priceCny <= 0 || !p.isVerifiedActive) continue;
    const prev = bestPerBrand.get(p.brandId);
    if (!prev || p.priceCny < prev.price) {
      bestPerBrand.set(p.brandId, {
        brand: p.brandName,
        slug: p.brandId,
        plan: p.name,
        price: p.priceCny,
        traffic: p.trafficGb,
        isPrimary: p.brandId === 'guangsuyun',
      });
    }
  }
  const arr = Array.from(bestPerBrand.values()).sort((a, b) => a.price - b.price);
  return arr.slice(0, props.limit || 14);
});

const maxMonthlyPrice = computed(() => Math.max(...monthlyBarRows.value.map((r) => r.price), 30));

// 2. Unit cost per GB (calculated transparently from real plans)
const unitCostRows = computed(() => {
  const valid = plans
    .filter((p) => p.isVerifiedActive && p.unitPricePerGb !== null && p.unitPricePerGb > 0 && p.priceCny !== null && p.priceCny > 0)
    .sort((a, b) => (a.unitPricePerGb ?? 99) - (b.unitPricePerGb ?? 99));
  const seen = new Set<string>();
  const out = [];
  for (const p of valid) {
    if (seen.has(p.brandId)) continue;
    seen.add(p.brandId);
    out.push(p);
    if (out.length >= (props.limit || 12)) break;
  }
  return out;
});
const maxUnitCost = computed(() => Math.max(...unitCostRows.value.map((r) => r.unitPricePerGb || 0), 0.3));

// 3. Compatibility rows
const compatRows = computed(() => {
  if (props.brandSlug) return compatibility.filter((c) => c.brandId === props.brandSlug);
  return compatibility.slice(0, props.limit || 16);
});

// 4. Service Availability rows
const availRows = computed(() => {
  if (props.brandSlug) return serviceAvailability.filter((a) => a.brandId === props.brandSlug);
  return serviceAvailability.slice(0, props.limit || 15);
});
const availCols = ['ChatGPT', 'Claude', 'Gemini', 'Netflix', 'Disney+', 'YouTube', 'TikTok'];

// 5. Regions
const regionRows = computed(() => regions.slice(0, props.limit || 14));
const maxRegionCount = computed(() => Math.max(...regionRows.value.map((r) => r.brandCount), 1));

// 6. Data completeness
const completenessStats = computed(() => {
  const total = brands.length;
  const withPlans = brands.filter((b) => plans.some((p) => p.brandId === b.slug)).length;
  const withAff = brands.filter((b) => Boolean(b.affiliateUrl)).length;
  const withEvidence = brands.filter((b) => b.hasMeasuredEvidence).length;
  const withProto = brands.filter((b) => b.protocols[0] !== '未公开/待核实').length;
  const withYear = brands.filter((b) => b.foundedYear !== null).length;
  return [
    { label: '已建档并收录套餐规格', count: withPlans, total, pct: Math.round((withPlans / total) * 100) },
    { label: '已核对原始注册/推广入口', count: withAff, total, pct: Math.round((withAff / total) * 100) },
    { label: '原始资料明确底层协议', count: withProto, total, pct: Math.round((withProto / total) * 100) },
    { label: '具备原始实测截图证据', count: withEvidence, total, pct: Math.round((withEvidence / total) * 100) },
    { label: '资料记载运营起始年份', count: withYear, total, pct: Math.round((withYear / total) * 100) },
  ];
});

// 7. Historical speed records for a specific brand
const brandObj = computed(() => (props.brandSlug ? getBrand(props.brandSlug) : undefined));
const maxHistSpeed = computed(() => {
  const rows = brandObj.value?.historicalSpeedNote || [];
  return Math.max(...rows.map((r) => r.downloadMbps || 0), 100);
});

function statusClass(val: string): string {
  if (val.includes('实测') || val.includes('资料支持')) return 'obs-pill--ok';
  if (val.includes('资料记载') || val.includes('视节点') || val.includes('部分')) return 'obs-pill--warn';
  return 'obs-pill--unknown';
}
</script>

<template>
  <!-- Mode 1: Pricing Horizontal Bar Chart -->
  <section v-if="mode === 'pricing-bar'" class="obs-frame">
    <div class="obs-frame__head">
      <div>
        <h3 class="obs-frame__title">主流品牌入门月付价格横向柱状图（零基线 · CNY/月）</h3>
        <p class="obs-frame__sub">
          仅纳入具备明确月付实际付款金额的在售参考套餐（不含仅年付折算项与历史存档品牌），按价格由低至高排列。
        </p>
      </div>
      <span class="obs-pill obs-pill--ok">真实套餐数据计算</span>
    </div>

    <div class="obs-bars">
      <div v-for="row in monthlyBarRows" :key="row.slug" class="obs-bar-row">
        <div class="obs-bar-row__label">
          <a :href="`/brands/${row.slug}/`" class="obs-link">{{ row.brand }}</a>
          <span v-if="row.isPrimary" class="obs-tag-primary">主推</span>
          <span class="obs-bar-row__meta">{{ row.plan }} · {{ row.traffic ? `${row.traffic}GB` : '流量待核' }}</span>
        </div>
        <div class="obs-bar-track">
          <div
            class="obs-bar-fill"
            :class="{ 'is-primary': row.isPrimary }"
            :style="{ width: `${Math.max(8, (row.price / maxMonthlyPrice) * 100)}%` }"
          ></div>
        </div>
        <div class="obs-bar-val ct-num">¥{{ row.price }}/月</div>
      </div>
    </div>

    <div class="obs-frame__foot">
      <span>排序口径：纯月付实际付款金额（非性能排名，不代表线路或解锁一致）。</span>
      <span class="obs-watermark">整理/制图：clash梯子全 · clashtiziq.homes</span>
    </div>
  </section>

  <!-- Mode 2: Unit Cost Comparison -->
  <section v-else-if="mode === 'unit-cost'" class="obs-frame">
    <div class="obs-frame__head">
      <div>
        <h3 class="obs-frame__title">名义单位流量成本对照（元 / GB · 公开公式计算）</h3>
        <p class="obs-frame__sub">
          公式：月付 = 实际月价 ÷ 月流量；年付每月重置 = 年付总价 ÷ (12 × 月流量)；一次性 = 买断总价 ÷ 总流量。仅代表名义单价，未计入未用完结转损耗与倍率。
        </p>
      </div>
      <span class="obs-pill obs-pill--ok">编辑计算 · 公式公开</span>
    </div>

    <div class="obs-bars">
      <div v-for="p in unitCostRows" :key="p.planId" class="obs-bar-row">
        <div class="obs-bar-row__label">
          <a :href="`/brands/${p.brandId}/`" class="obs-link">{{ p.brandName }}</a>
          <span class="obs-bar-row__meta">{{ p.name }}（{{ p.billingCycle }} ¥{{ p.priceCny }}）</span>
        </div>
        <div class="obs-bar-track">
          <div
            class="obs-bar-fill"
            :class="{ 'is-primary': p.brandId === 'guangsuyun' }"
            :style="{ width: `${Math.max(8, ((p.unitPricePerGb || 0) / maxUnitCost) * 100)}%` }"
          ></div>
        </div>
        <div class="obs-bar-val ct-num">¥{{ p.unitPricePerGb?.toFixed(3) }}/GB</div>
      </div>
    </div>

    <div class="obs-frame__foot">
      <span>提示：低名义单价往往对应年付一次性预付或大流量高门槛档位，选购时须结合资金风险与实际月消耗。</span>
      <span class="obs-watermark">整理/制图：clash梯子全 · clashtiziq.homes</span>
    </div>
  </section>

  <!-- Mode 3: Client Compatibility Matrix -->
  <section v-else-if="mode === 'compatibility'" class="obs-frame">
    <div class="obs-frame__head">
      <div>
        <h3 class="obs-frame__title">机场品牌 × 主流代理客户端兼容性矩阵</h3>
        <p class="obs-frame__sub">
          依据品牌资料区分「资料支持」「部分支持」「受限/以专属端为主」与「待核实」，不按底层协议自动推定第三方订阅兼容。
        </p>
      </div>
      <span class="obs-pill obs-pill--warn">品牌公开资料 / 待核实标注</span>
    </div>

    <div class="obs-table-wrap">
      <table class="obs-table">
        <thead>
          <tr>
            <th>品牌</th>
            <th>Clash Verge Rev / Mihomo</th>
            <th>Shadowrocket</th>
            <th>Stash</th>
            <th>v2rayN / v2rayNG</th>
            <th>专属客户端</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="c in compatRows" :key="c.brandId">
            <td><a :href="`/brands/${c.brandId}/`" class="obs-link">{{ c.brandName }}</a></td>
            <td><span class="obs-pill" :class="statusClass(c.clashVergeRev)">{{ c.clashVergeRev }}</span></td>
            <td><span class="obs-pill" :class="statusClass(c.shadowrocket)">{{ c.shadowrocket }}</span></td>
            <td><span class="obs-pill" :class="statusClass(c.stash)">{{ c.stash }}</span></td>
            <td><span class="obs-pill" :class="statusClass(c.v2rayN)">{{ c.v2rayN }}</span></td>
            <td class="obs-muted-cell">{{ c.proprietaryClient }}</td>
          </tr>
        </tbody>
      </table>
    </div>

    <div class="obs-frame__foot">
      <span>未知或待核实状态不代表明确不支持；部分套餐可能单独限制第三方订阅导入权限。</span>
      <span class="obs-watermark">整理/制图：clash梯子全 · clashtiziq.homes</span>
    </div>
  </section>

  <!-- Mode 4: AI & Streaming Availability Matrix -->
  <section v-else-if="mode === 'availability'" class="obs-frame">
    <div class="obs-frame__head">
      <div>
        <h3 class="obs-frame__title">AI 办公与流媒体平台可用性矩阵（实测与资料严格分列）</h3>
        <p class="obs-frame__sub">
          严格区分「实测部分节点解锁」「资料记载支持」「视节点而定」与「未测试」，禁止将未测试标注为可用或永久解锁。
        </p>
      </div>
      <span class="obs-pill obs-pill--ok">来源与结果分离</span>
    </div>

    <div class="obs-table-wrap">
      <table class="obs-table">
        <thead>
          <tr>
            <th>品牌</th>
            <th v-for="col in availCols" :key="col">{{ col }}</th>
            <th>证据来源</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="a in availRows" :key="a.brandId">
            <td><a :href="`/brands/${a.brandId}/`" class="obs-link">{{ a.brandName }}</a></td>
            <td v-for="col in availCols" :key="col">
              <span class="obs-pill" :class="statusClass(a.services[col] || '未测试')">
                {{ a.services[col] || '未测试' }}
              </span>
            </td>
            <td class="obs-muted-cell">{{ a.evidenceStatus }}</td>
          </tr>
        </tbody>
      </table>
    </div>

    <div class="obs-frame__foot">
      <span>流媒体与 AI 风控随 IP 段和账号地区策略实时变动，单节点解锁不代表全节点或永久可用。</span>
      <span class="obs-watermark">整理/制图：clash梯子全 · clashtiziq.homes</span>
    </div>
  </section>

  <!-- Mode 5: Regional Coverage Distribution -->
  <section v-else-if="mode === 'regions'" class="obs-frame">
    <div class="obs-frame__head">
      <div>
        <h3 class="obs-frame__title">34 家品牌节点地区覆盖频次分布</h3>
        <p class="obs-frame__sub">
          按各品牌公开资料中明确列出的地区名称统计，仅表示资料记载覆盖频次，不代表服务器真实物理机房位置。
        </p>
      </div>
      <span class="obs-pill obs-pill--ok">全库 34 品牌统计</span>
    </div>

    <div class="obs-bars">
      <div v-for="r in regionRows" :key="r.code" class="obs-bar-row">
        <div class="obs-bar-row__label">
          <strong>{{ r.name }}（{{ r.code }}）</strong>
          <span class="obs-bar-row__meta">{{ r.typicalUseCases.join(' / ') }}</span>
        </div>
        <div class="obs-bar-track">
          <div class="obs-bar-fill" :style="{ width: `${(r.brandCount / maxRegionCount) * 100}%` }"></div>
        </div>
        <div class="obs-bar-val ct-num">{{ r.brandCount }} 家</div>
      </div>
    </div>

    <div class="obs-frame__foot">
      <span>港、台、日、新、美为高频核心地区；小众冷门地区节点需按具体品牌套餐详情核实。</span>
      <span class="obs-watermark">整理/制图：clash梯子全 · clashtiziq.homes</span>
    </div>
  </section>

  <!-- Mode 6: Brand Data Completeness -->
  <section v-else-if="mode === 'completeness'" class="obs-frame">
    <div class="obs-frame__head">
      <div>
        <h3 class="obs-frame__title">全站品牌数据库证据完整度统计（分母 = 34 家已收录品牌）</h3>
        <p class="obs-frame__sub">
          数据完整度仅反映本站已核对资料的字段覆盖率，不代表任何品牌的速度、稳定性或安全评级。
        </p>
      </div>
      <span class="obs-pill obs-pill--ok">客观统计 · 零虚构</span>
    </div>

    <div class="obs-bars">
      <div v-for="s in completenessStats" :key="s.label" class="obs-bar-row">
        <div class="obs-bar-row__label">
          <strong>{{ s.label }}</strong>
        </div>
        <div class="obs-bar-track">
          <div class="obs-bar-fill is-primary" :style="{ width: `${s.pct}%` }"></div>
        </div>
        <div class="obs-bar-val ct-num">{{ s.count }}/{{ s.total }}（{{ s.pct }}%）</div>
      </div>
    </div>

    <div class="obs-frame__foot">
      <span>缺失字段在数据库中统一留空（null）或标记「待核实」，绝不以估算值补齐。</span>
      <span class="obs-watermark">整理/制图：clash梯子全 · clashtiziq.homes</span>
    </div>
  </section>

  <!-- Mode 7: Network Path Principle Diagram (SVG) -->
  <section v-else-if="mode === 'topology'" class="obs-frame">
    <div class="obs-frame__head">
      <div>
        <h3 class="obs-frame__title">代理连接与专线中转通用技术原理示意图</h3>
        <p class="obs-frame__sub">
          本图为通用网络传输技术原理示意，用于解释「直连 / BGP 中转 / IEPL 专线 / 落地出口」概念差异，不代表任一品牌真实物理拓扑。
        </p>
      </div>
      <span class="obs-pill obs-pill--unknown">通用技术原理示意</span>
    </div>

    <div class="obs-svg-wrap">
      <svg viewBox="0 0 880 230" width="880" height="230" role="img" aria-label="用户设备经本地客户端、国内入口、跨境链路与境外落地访问目标服务的通用网络原理图">
        <defs>
          <marker id="arrowSolid" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
            <path d="M 0 1 L 10 5 L 0 9 z" fill="#54C6A0" />
          </marker>
          <marker id="arrowDash" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
            <path d="M 0 1 L 10 5 L 0 9 z" fill="#8CA9D6" />
          </marker>
        </defs>

        <!-- Background Grid -->
        <rect x="0" y="0" width="880" height="230" rx="10" fill="#172235" />

        <!-- Node 1: User Device -->
        <rect x="20" y="65" width="135" height="90" rx="10" fill="#1E2B40" stroke="#475569" stroke-width="1.5" />
        <text x="87" y="98" text-anchor="middle" fill="#F1F5F9" font-size="13" font-weight="700">用户终端设备</text>
        <text x="87" y="120" text-anchor="middle" fill="#B3C0D1" font-size="11">Clash / Mihomo</text>
        <text x="87" y="138" text-anchor="middle" fill="#8CA9D6" font-size="10.5">规则分流 / TUN</text>

        <!-- Node 2: Domestic Entry -->
        <rect x="205" y="65" width="150" height="90" rx="10" fill="#1E2B40" stroke="#6366F1" stroke-width="1.5" />
        <text x="280" y="98" text-anchor="middle" fill="#F1F5F9" font-size="13" font-weight="700">国内入口节点</text>
        <text x="280" y="120" text-anchor="middle" fill="#B3C0D1" font-size="11">电信/联通/移动 BGP</text>
        <text x="280" y="138" text-anchor="middle" fill="#818CF8" font-size="10.5">就近接入降低跨网丢包</text>

        <!-- Upper Path: IEPL/IPLC Dedicated -->
        <rect x="405" y="24" width="175" height="72" rx="10" fill="#102928" stroke="#54C6A0" stroke-width="1.5" />
        <text x="492" y="54" text-anchor="middle" fill="#54C6A0" font-size="12.5" font-weight="700">IEPL / IPLC 内网专线</text>
        <text x="492" y="75" text-anchor="middle" fill="#B3C0D1" font-size="10.5">运营商私有传输 · 延迟较稳</text>

        <!-- Lower Path: Public Transit -->
        <rect x="405" y="128" width="175" height="72" rx="10" fill="#1E2B40" stroke="#8CA9D6" stroke-width="1.5" stroke-dasharray="5 3" />
        <text x="492" y="158" text-anchor="middle" fill="#8CA9D6" font-size="12.5" font-weight="700">公网中转 / 直连链路</text>
        <text x="492" y="179" text-anchor="middle" fill="#B3C0D1" font-size="10.5">成本较低 · 受国际出口波动</text>

        <!-- Node 4: Exit / Landing -->
        <rect x="630" y="65" width="110" height="90" rx="10" fill="#1E2B40" stroke="#E7B96B" stroke-width="1.5" />
        <text x="685" y="98" text-anchor="middle" fill="#F1F5F9" font-size="13" font-weight="700">境外落地</text>
        <text x="685" y="120" text-anchor="middle" fill="#E7B96B" font-size="11">机房 / 原生 IP</text>
        <text x="685" y="138" text-anchor="middle" fill="#B3C0D1" font-size="10.5">决定解锁地区</text>

        <!-- Node 5: Target Service -->
        <rect x="772" y="65" width="90" height="90" rx="10" fill="#1E2B40" stroke="#475569" stroke-width="1.5" />
        <text x="817" y="98" text-anchor="middle" fill="#F1F5F9" font-size="12.5" font-weight="700">目标服务</text>
        <text x="817" y="120" text-anchor="middle" fill="#B3C0D1" font-size="10.5">AI / 流媒体</text>
        <text x="817" y="138" text-anchor="middle" fill="#B3C0D1" font-size="10.5">开发与网页</text>

        <!-- Connectors -->
        <line x1="155" y1="110" x2="201" y2="110" stroke="#54C6A0" stroke-width="2" marker-end="url(#arrowSolid)" />
        <path d="M 355 95 C 378 95, 380 60, 401 60" fill="none" stroke="#54C6A0" stroke-width="2" marker-end="url(#arrowSolid)" />
        <path d="M 355 125 C 378 125, 380 164, 401 164" fill="none" stroke="#8CA9D6" stroke-width="1.8" stroke-dasharray="5 3" marker-end="url(#arrowDash)" />
        <path d="M 580 60 C 605 60, 605 95, 626 95" fill="none" stroke="#54C6A0" stroke-width="2" marker-end="url(#arrowSolid)" />
        <path d="M 580 164 C 605 164, 605 125, 626 125" fill="none" stroke="#8CA9D6" stroke-width="1.8" stroke-dasharray="5 3" marker-end="url(#arrowDash)" />
        <line x1="740" y1="110" x2="768" y2="110" stroke="#54C6A0" stroke-width="2" marker-end="url(#arrowSolid)" />
      </svg>
    </div>

    <div class="obs-frame__foot">
      <span>图例：绿色实线表示专线原理路径；浅蓝虚线表示普通公网中转/直连原理路径。实际路径依各服务商具体架构而定。</span>
      <span class="obs-watermark">整理/制图：clash梯子全 · clashtiziq.homes</span>
    </div>
  </section>

  <!-- Mode 8: Brand Historical Text Speed Record (only when present!) -->
  <section v-else-if="mode === 'historical-speed' && brandObj && brandObj.historicalSpeedNote.length > 0" class="obs-frame">
    <div class="obs-frame__head">
      <div>
        <h3 class="obs-frame__title">{{ brandObj.name }} · 历史文字测速资料归档（非本站独立实测）</h3>
        <p class="obs-frame__sub">
          来源：原始品牌资料档案（标注日期：{{ brandObj.historicalSpeedDate || '未标注' }}，原文注明非晚高峰）。未附原始截图，仅供历史参考。
        </p>
      </div>
      <span class="obs-pill obs-pill--warn">用户提供历史文字资料</span>
    </div>

    <div class="obs-bars">
      <div v-for="row in brandObj.historicalSpeedNote" :key="row.region" class="obs-bar-row">
        <div class="obs-bar-row__label">
          <strong>{{ row.region }}</strong>
          <span class="obs-bar-row__meta">延迟：{{ row.latencyMs !== null ? `${row.latencyMs}ms` : '未知' }}</span>
        </div>
        <div class="obs-bar-track">
          <div
            class="obs-bar-fill"
            :style="{ width: `${row.downloadMbps ? Math.max(6, (row.downloadMbps / maxHistSpeed) * 100) : 0}%` }"
          ></div>
        </div>
        <div class="obs-bar-val ct-num">{{ row.downloadMbps !== null ? `${row.downloadMbps} Mbps` : '无数据' }}</div>
      </div>
    </div>

    <div class="obs-frame__foot">
      <span>局限：历史文字记录未经本站独立复测，不能与 2026-08-11/08-19 实测截图直接混合排名。</span>
      <span class="obs-watermark">整理/制图：clash梯子全 · clashtiziq.homes</span>
    </div>
  </section>
</template>

<style scoped>
.obs-bars {
  display: flex;
  flex-direction: column;
  gap: 11px;
}

.obs-bar-row {
  display: grid;
  grid-template-columns: minmax(170px, 230px) 1fr 112px;
  align-items: center;
  gap: 12px;
}

.obs-bar-row__label {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 6px;
  font-size: 13px;
  color: var(--obs-ink);
}

.obs-bar-row__meta {
  font-size: 11.5px;
  color: var(--obs-muted);
  width: 100%;
}

.obs-link {
  color: #e0e7ff;
  font-weight: 700;
}

.obs-link:hover {
  color: #ffffff;
  text-decoration: underline;
}

.obs-tag-primary {
  background: rgba(225, 29, 72, 0.25);
  color: #fda4af;
  border: 1px solid rgba(251, 113, 133, 0.45);
  font-size: 10.5px;
  padding: 1px 6px;
  border-radius: 999px;
}

.obs-bar-track {
  height: 12px;
  background: var(--obs-panel-2);
  border-radius: 999px;
  overflow: hidden;
  border: 1px solid var(--obs-grid);
}

.obs-bar-fill {
  height: 100%;
  background: linear-gradient(90deg, #6366f1, #8ca9d6);
  border-radius: 999px;
}

.obs-bar-fill.is-primary {
  background: linear-gradient(90deg, #e11d48, #fb7185);
}

.obs-bar-val {
  text-align: right;
  font-size: 13px;
  font-weight: 700;
  color: var(--obs-ink);
  white-space: nowrap;
}

.obs-table-wrap {
  width: 100%;
  overflow-x: auto;
  -webkit-overflow-scrolling: touch;
  border: 1px solid var(--obs-border);
  border-radius: 10px;
}

.obs-table {
  width: 100%;
  border-collapse: collapse;
  min-width: 660px;
  font-size: 12.5px;
}

.obs-table th,
.obs-table td {
  padding: 10px 11px;
  border-bottom: 1px solid var(--obs-grid);
  text-align: left;
  white-space: nowrap;
}

.obs-table th {
  background: var(--obs-panel);
  color: var(--obs-ink);
  font-weight: 700;
}

.obs-muted-cell {
  color: var(--obs-muted);
}

.obs-svg-wrap {
  width: 100%;
  overflow-x: auto;
}

@media (max-width: 680px) {
  .obs-bar-row {
    grid-template-columns: 1fr auto;
    gap: 6px;
  }
  .obs-bar-track {
    grid-column: 1 / -1;
    order: 3;
  }
}
</style>
