<script setup lang="ts">
import { computed, onMounted, ref } from 'vue';
import {
  brands,
  plans,
  clients,
  compatibility,
  risks,
  formatPrice,
} from '../docs/.vitepress/data';

const props = withDefaults(
  defineProps<{
    initialTab?: string;
    singleTool?: string;
  }>(),
  { initialTab: 'compare', singleTool: '' }
);

const toolsList = [
  { id: 'compare', name: '1. 机场品牌对比' },
  { id: 'filter', name: '2. 套餐价格筛选' },
  { id: 'budget', name: '3. 月度预算选择' },
  { id: 'traffic', name: '4. 月均流量计算' },
  { id: 'video', name: '5. 视频流量估算' },
  { id: 'cycle', name: '6. 月付年付对比' },
  { id: 'unit', name: '7. 单位流量单价' },
  { id: 'client', name: '8. 客户端兼容查询' },
  { id: 'devices', name: '9. 多设备需求匹配' },
  { id: 'risk', name: '10. 购前风险自检' },
  { id: 'trouble', name: '11. 网络故障辅助' },
];

const activeTab = ref(props.singleTool || props.initialTab || 'compare');
const currentTool = computed(() => props.singleTool || activeTab.value);
const shareCopied = ref(false);

function copyShareUrl(): void {
  if (typeof window === 'undefined') return;
  const u = new URL(window.location.href);
  u.searchParams.set('tool', currentTool.value);
  if (currentTool.value === 'compare') {
    u.searchParams.set('a', cmpA.value);
    u.searchParams.set('b', cmpB.value);
    u.searchParams.set('c', cmpC.value);
  } else if (currentTool.value === 'budget') {
    u.searchParams.set('budget', String(monthlyBudget.value));
  }
  window.history.replaceState({}, '', u.toString());
  if (navigator.clipboard) {
    navigator.clipboard.writeText(u.toString()).catch(() => {});
  }
  shareCopied.value = true;
  setTimeout(() => (shareCopied.value = false), 2000);
}

onMounted(() => {
  if (typeof window === 'undefined') return;
  const params = new URLSearchParams(window.location.search);
  const tParam = params.get('tool');
  if (!props.singleTool && tParam && toolsList.some((t) => t.id === tParam)) {
    activeTab.value = tParam;
  }
  const slugSet = new Set(brands.map((b) => b.slug));
  const aParam = params.get('a');
  const bParam = params.get('b');
  const cParam = params.get('c');
  if (aParam && slugSet.has(aParam)) cmpA.value = aParam;
  if (bParam && slugSet.has(bParam)) cmpB.value = bParam;
  if (cParam && slugSet.has(cParam)) cmpC.value = cParam;
  const bud = Number(params.get('budget'));
  if (!Number.isNaN(bud) && bud >= 5 && bud <= 100) {
    monthlyBudget.value = bud;
  }
});

/* Tool 1: Brand Comparison */
const cmpA = ref('guangsuyun');
const cmpB = ref('twilight');
const cmpC = ref('flycat');
const comparedBrands = computed(() =>
  [cmpA.value, cmpB.value, cmpC.value]
    .map((slug) => brands.find((b) => b.slug === slug))
    .filter((b): b is NonNullable<typeof b> => Boolean(b))
);

/* Tool 2: Plan Filter */
const filterCycle = ref('全部');
const filterMaxPrice = ref(150);
const filterMinTraffic = ref(60);
const filteredPlans = computed(() =>
  plans
    .filter((p) => {
      if (!p.isVerifiedActive) return false;
      if (filterCycle.value !== '全部' && p.billingCycle !== filterCycle.value) return false;
      if (p.priceCny !== null && p.priceCny > filterMaxPrice.value) return false;
      if (p.trafficGb !== null && p.trafficGb < filterMinTraffic.value) return false;
      return true;
    })
    .slice(0, 24)
);

/* Tool 3: Monthly Budget Selector */
const monthlyBudget = ref(25);
const budgetMatches = computed(() =>
  plans
    .filter(
      (p) =>
        p.isVerifiedActive &&
        p.monthlyEquivalentCny !== null &&
        p.monthlyEquivalentCny > 0 &&
        p.monthlyEquivalentCny <= monthlyBudget.value
    )
    .sort((a, b) => (b.trafficGb || 0) - (a.trafficGb || 0))
    .slice(0, 12)
);

/* Tool 4: Monthly Traffic Estimator */
const webHoursPerDay = ref(2);
const aiChatsPerDay = ref(40);
const videoHoursPerDay = ref(1.5);
const downloadsGbPerMonth = ref(15);
const multiplierFactor = ref(1);
const estimatedMonthlyGb = computed(() => {
  const base =
    Math.max(0, webHoursPerDay.value) * 0.15 * 30 +
    Math.max(0, aiChatsPerDay.value) * 0.008 * 30 +
    Math.max(0, videoHoursPerDay.value) * 1.8 * 30 +
    Math.max(0, downloadsGbPerMonth.value);
  return Math.round(base * Math.max(0.5, multiplierFactor.value) * 10) / 10;
});

/* Tool 5: Video Streaming Traffic Calculator */
const videoQuality = ref<'720p' | '1080p' | '1440p' | '4k'>('1080p');
const videoHoursDaily = ref(2);
const videoDaysMonthly = ref(26);
const videoRates: Record<string, number> = {
  '720p': 0.9,
  '1080p': 2.2,
  '1440p': 4.2,
  '4k': 7.5,
};
const estimatedVideoGb = computed(() =>
  Math.round(
    videoRates[videoQuality.value] *
      Math.max(0, videoHoursDaily.value) *
      Math.min(31, Math.max(1, videoDaysMonthly.value)) *
      10
  ) / 10
);

/* Tool 6: Monthly vs Yearly Comparator */
const mPrice = ref(25);
const yPrice = ref(99);
const expectMonths = ref(12);
const cycleDiff = computed(() => {
  const months = Math.max(1, Math.min(36, expectMonths.value));
  const totalM = Math.round(Math.max(0, mPrice.value) * months * 100) / 100;
  const yearsNeeded = Math.ceil(months / 12);
  const totalY = Math.round(Math.max(0, yPrice.value) * yearsNeeded * 100) / 100;
  const breakEven = mPrice.value > 0 ? Math.ceil(yPrice.value / mPrice.value) : null;
  return { totalM, totalY, diff: Math.round((totalM - totalY) * 100) / 100, breakEven };
});

/* Tool 7: Unit Traffic Price Calculator */
const unitPay = ref(147);
const unitGb = ref(247);
const unitCycleType = ref<'monthly' | 'yearly-monthly-reset' | 'onetime'>('onetime');
const unitExpectedUse = ref(35);
const unitResult = computed(() => {
  if (unitPay.value < 0 || unitGb.value <= 0) return { valid: false, costPerGb: 0, monthsLast: null as number | null };
  const totalNominalGb = unitCycleType.value === 'yearly-monthly-reset' ? unitGb.value * 12 : unitGb.value;
  const costPerGb = Math.round((unitPay.value / totalNominalGb) * 10000) / 10000;
  const monthsLast =
    unitCycleType.value === 'onetime' && unitExpectedUse.value > 0
      ? Math.round((unitGb.value / unitExpectedUse.value) * 10) / 10
      : null;
  return { valid: true, costPerGb, totalNominalGb, monthsLast };
});

/* Tool 8: Client Compatibility Lookup */
const selectedPlatform = ref('Windows');
const platformOptions = ['Windows', 'macOS', 'Android', 'iOS/iPadOS', 'Linux', 'OpenWrt'];
const matchedClients = computed(() =>
  clients.filter((c) => c.platforms.includes(selectedPlatform.value))
);
const clashReadyBrands = computed(() =>
  compatibility.filter((c) => c.clashVergeRev.includes('支持')).slice(0, 12)
);

/* Tool 9: Multi-device Matcher */
const deviceCount = ref(4);
const needClash = ref(true);
const multiDeviceMatches = computed(() =>
  brands.filter((b) => {
    if (needClash.value && b.supportsClash !== '支持') return false;
    if (deviceCount.value >= 4) {
      return b.deviceLimitNote.includes('不限') || b.deviceLimitNote.includes('多设备') || b.isPrimarySpotlight;
    }
    return true;
  })
);

/* Tool 10: Pre-Purchase Risk Checklist */
const checkedRisks = ref<string[]>([]);
const riskCheckItems = [
  { id: 'r1', text: '已核实实际单次付款总价（区分「年付一次性支付」与「折合月价」）' },
  { id: 'r2', text: '已确认流量是「每月重置」还是「一次性用完即止」以及常用节点倍率' },
  { id: 'r3', text: '已确认自己设备系统（Windows/macOS/iOS/Android/路由器）与客户端订阅格式兼容' },
  { id: 'r4', text: '已阅读服务条款中的退款限制与同时在线设备数说明' },
  { id: 'r5', text: '避免将大额资金压注多年付，且不轻信“永久满速/100%永不失联”宣传' },
  { id: 'r6', text: '注册账号采用独立密码，且绝不向第三方不明工具上传个人私密订阅链接' },
];

/* Tool 11: Network Troubleshooter */
const symptom = ref('timeout');
const diagnosisMap: Record<string, { title: string; causes: string[]; steps: string[]; guideUrl: string }> = {
  timeout: {
    title: '所有节点延迟显示超时（Timeout）',
    causes: ['系统时间偏差超过 60 秒导致 TLS/VLESS 握手失败', '订阅链接过期或套餐流量已用尽', '本地代理端口被其他软件占用或防火墙拦截'],
    steps: ['核对电脑/手机系统时间是否开启自动校时', '登录机场官网确认套餐有效期与剩余流量', '更新订阅链接，切换规则模式或尝试关闭/重启 TUN 模式'],
    guideUrl: '/help/node-timeout/',
  },
  subfail: {
    title: 'Clash / 客户端导入或更新订阅失败',
    causes: ['订阅域名在当前网络环境暂时受阻', '旧版 Clash 原版内核无法解析 VLESS / Hysteria 2 新字段', '复制订阅链接时误带空格或使用错误客户端格式'],
    steps: ['升级至支持 Mihomo（Clash Meta）内核的 Clash Verge Rev / FlClash', '检查链接是否为对应客户端的专用订阅格式', '尝试切换手机流量热点更新一次订阅，或查阅官网备用订阅域名'],
    guideUrl: '/help/subscription-failed/',
  },
  dns: {
    title: '部分海外网页打不开或出现地区/流媒体识别异常',
    causes: ['本地 ISP DNS 污染或 Fake-IP 缓存残留', '浏览器开启了与客户端冲突的安全 DNS（DoH）', '当前节点出口 IP 已被目标平台风控或标记为机房 IP'],
    steps: ['清理系统与浏览器 DNS 缓存，确认分流规则已更新', '切换至对应地区支持该服务的节点（如新加坡/日本/美国）', '阅读 DNS 泄露与劫持排查手册逐项验证'],
    guideUrl: '/help/dns-leak-hijack/',
  },
  slow: {
    title: '能连通但晚高峰看视频卡顿、下载慢',
    causes: ['晚间 20:00–23:00 国际出口拥塞或单节点并发过高', '所选节点经公网绕路或跨运营商互联丢包', '本地 Wi-Fi 干扰或客户端误走全局导致国内流量绕行'],
    steps: ['切换至规则模式（Rule），避免国内流量绕行境外节点', '更换同地区其他负载较低的专线节点测试', '用 Cloudflare Speed Test 对比直连与代理基准带宽'],
    guideUrl: '/help/slow-speed-diagnosis/',
  },
};
</script>

<template>
  <section class="ct-tools">
    <div v-if="!singleTool" class="ct-tools__nav" role="tablist" aria-label="11项消费决策工具切换">
      <button
        v-for="t in toolsList"
        :key="t.id"
        type="button"
        class="ct-tools__tab"
        :class="{ 'is-active': activeTab === t.id }"
        @click="activeTab = t.id"
      >
        {{ t.name }}
      </button>
    </div>

    <div class="ct-tool-panel">
      <div class="ct-tool-share-bar">
        <span class="ct-tool-share-bar__hint">纯本地计算 · 不上传订阅链接与个人隐私</span>
        <button type="button" class="ct-btn ct-btn--outline ct-btn--sm" @click="copyShareUrl">
          {{ shareCopied ? '已复制分享链接 ✓' : '复制当前参数分享链接' }}
        </button>
      </div>
      <!-- 1. Brand Compare -->
      <div v-if="currentTool === 'compare'">
        <h3>机场品牌多维横向对比工具</h3>
        <p class="ct-tool-note">从 34 家统一数据库实时读取对比，未知字段如实显示「待核实」，不以佣金高低改变客观数据。</p>
        <div class="ct-form-row">
          <label>品牌 A
            <select v-model="cmpA" class="ct-input">
              <option v-for="b in brands" :key="b.slug" :value="b.slug">{{ b.displayOrder }}. {{ b.name }}</option>
            </select>
          </label>
          <label>品牌 B
            <select v-model="cmpB" class="ct-input">
              <option v-for="b in brands" :key="b.slug" :value="b.slug">{{ b.displayOrder }}. {{ b.name }}</option>
            </select>
          </label>
          <label>品牌 C
            <select v-model="cmpC" class="ct-input">
              <option v-for="b in brands" :key="b.slug" :value="b.slug">{{ b.displayOrder }}. {{ b.name }}</option>
            </select>
          </label>
        </div>

        <div class="ct-table-wrap">
          <table class="ct-table">
            <thead>
              <tr>
                <th>比较维度</th>
                <th v-for="b in comparedBrands" :key="b.slug">
                  <a :href="b.canonicalUrl">{{ b.name }}</a>
                </th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <td>运营记载</td>
                <td v-for="b in comparedBrands" :key="b.slug">{{ b.foundedNote }}</td>
              </tr>
              <tr>
                <td>入口参考价</td>
                <td v-for="b in comparedBrands" :key="b.slug" class="ct-num">{{ b.entryPriceLabel }}</td>
              </tr>
              <tr>
                <td>线路架构</td>
                <td v-for="b in comparedBrands" :key="b.slug">{{ b.networkLines.join(' / ') }}</td>
              </tr>
              <tr>
                <td>底层协议</td>
                <td v-for="b in comparedBrands" :key="b.slug">{{ b.protocols.join(' / ') }}</td>
              </tr>
              <tr>
                <td>Clash 兼容</td>
                <td v-for="b in comparedBrands" :key="b.slug">{{ b.supportsClash }}</td>
              </tr>
              <tr>
                <td>实测截图证据</td>
                <td v-for="b in comparedBrands" :key="b.slug">
                  {{ b.hasMeasuredEvidence ? `已收录 ${b.evidenceIds.length} 份` : '尚未实测' }}
                </td>
              </tr>
              <tr>
                <td>优惠码</td>
                <td v-for="b in comparedBrands" :key="b.slug">{{ b.promoCode || '暂无记录' }}</td>
              </tr>
              <tr>
                <td>详细档案</td>
                <td v-for="b in comparedBrands" :key="b.slug">
                  <a :href="b.canonicalUrl" class="ct-btn ct-btn--outline ct-btn--sm">查看评测</a>
                </td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>

      <!-- 2. Plan Filter -->
      <div v-else-if="currentTool === 'filter'">
        <h3>全库套餐价格与周期筛选器</h3>
        <div class="ct-form-row">
          <label>付款周期
            <select v-model="filterCycle" class="ct-input">
              <option value="全部">全部周期</option>
              <option value="月付">月付</option>
              <option value="季付">季付</option>
              <option value="年付">年付</option>
              <option value="一次性">一次性不限时</option>
            </select>
          </label>
          <label>单次付款上限（¥{{ filterMaxPrice }}）
            <input v-model.number="filterMaxPrice" type="range" min="10" max="1000" step="10" class="ct-range" />
          </label>
          <label>最低流量门槛（{{ filterMinTraffic }}GB）
            <input v-model.number="filterMinTraffic" type="range" min="0" max="1000" step="20" class="ct-range" />
          </label>
        </div>
        <p class="ct-tool-note">共匹配 {{ filteredPlans.length }} 档在售参考套餐（仅展示已收录明确价格与流量口径的档位）。</p>
        <div class="ct-table-wrap">
          <table class="ct-table">
            <thead>
              <tr>
                <th>品牌</th>
                <th>套餐</th>
                <th>周期</th>
                <th>实际付款</th>
                <th>流量</th>
                <th>名义单价</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="p in filteredPlans" :key="p.planId">
                <td><a :href="`/brands/${p.brandId}/`">{{ p.brandName }}</a></td>
                <td>{{ p.name }}</td>
                <td>{{ p.billingCycle }}</td>
                <td class="ct-num">{{ formatPrice(p.priceCny) }}</td>
                <td class="ct-num">{{ p.trafficLabel }}</td>
                <td class="ct-num">{{ p.unitPricePerGb !== null ? `¥${p.unitPricePerGb.toFixed(3)}/GB` : '—' }}</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>

      <!-- 3. Budget Selector -->
      <div v-else-if="currentTool === 'budget'">
        <h3>月度预算智能筛选器（按折合月均支出）</h3>
        <div class="ct-form-row">
          <label>您的每月预算上限：<strong>¥{{ monthlyBudget }}/月</strong>
            <input v-model.number="monthlyBudget" type="range" min="5" max="100" step="5" class="ct-range" />
          </label>
        </div>
        <p class="ct-tool-note">注意：含「年付」标签的档位需按年一次性结算，折合月价仅作预算横向换算。</p>
        <div class="ct-match-grid">
          <a v-for="p in budgetMatches" :key="p.planId" :href="`/brands/${p.brandId}/`" class="ct-match-card">
            <div class="ct-match-card__top">
              <strong>{{ p.brandName }} · {{ p.name }}</strong>
              <span class="ct-badge ct-badge--primary">{{ p.billingCycle }}</span>
            </div>
            <div class="ct-match-card__num ct-num">
              折合 {{ formatPrice(p.monthlyEquivalentCny) }}/月（实付 {{ formatPrice(p.priceCny) }}）
            </div>
            <div class="ct-match-card__sub">流量：{{ p.trafficLabel }}</div>
          </a>
        </div>
      </div>

      <!-- 4. Monthly Traffic Calculator -->
      <div v-else-if="currentTool === 'traffic'">
        <h3>月均流量需求计算器</h3>
        <div class="ct-form-row">
          <label>每日网页/办公/社媒（小时）
            <input v-model.number="webHoursPerDay" type="number" min="0" max="24" step="0.5" class="ct-input" />
          </label>
          <label>每日 AI 对话/开发查询（次）
            <input v-model.number="aiChatsPerDay" type="number" min="0" max="500" step="10" class="ct-input" />
          </label>
          <label>每日高清视频播放（小时）
            <input v-model.number="videoHoursPerDay" type="number" min="0" max="16" step="0.5" class="ct-input" />
          </label>
          <label>每月大文件/代码包下载（GB）
            <input v-model.number="downloadsGbPerMonth" type="number" min="0" max="1000" step="5" class="ct-input" />
          </label>
          <label>节点流量倍率（如 1 / 1.5 / 2）
            <input v-model.number="multiplierFactor" type="number" min="0.5" max="5" step="0.5" class="ct-input" />
          </label>
        </div>
        <div class="ct-calc-result">
          <div class="ct-calc-result__val ct-num">约 {{ estimatedMonthlyGb }} GB / 月</div>
          <p>
            计算口径：网页 0.15GB/小时 + AI 对话 8MB/次 + 1080P 视频 1.8GB/小时 + 下载量，再乘以节点倍率（×{{ multiplierFactor }}）。建议留出 20% 余量，
            <span v-if="estimatedMonthlyGb <= 65">适合关注 60–100GB/月 的入门档（如 <a href="/brands/guangsuyun/">光速云轻量版 69GB/月</a>）。</span>
            <span v-else-if="estimatedMonthlyGb <= 160">适合 120–200GB/月 主力月付档（如 <a href="/brands/guangsuyun/">光速云极速版 168GB/月</a>）。</span>
            <span v-else>建议选择 300GB–1000GB 大流量档位，浏览 <a href="/pricing/heavy/">大流量机场专题</a>。</span>
          </p>
        </div>
      </div>

      <!-- 5. Video Streaming Estimator -->
      <div v-else-if="currentTool === 'video'">
        <h3>流媒体视频消耗流量估算器</h3>
        <div class="ct-form-row">
          <label>常用清晰度
            <select v-model="videoQuality" class="ct-input">
              <option value="720p">720P 高清（约 0.9 GB/小时）</option>
              <option value="1080p">1080P 全高清（约 2.2 GB/小时）</option>
              <option value="1440p">2K 超清（约 4.2 GB/小时）</option>
              <option value="4k">4K UHD（约 7.5 GB/小时）</option>
            </select>
          </label>
          <label>每天观看时长（小时）
            <input v-model.number="videoHoursDaily" type="number" min="0" max="16" step="0.5" class="ct-input" />
          </label>
          <label>每月观看天数
            <input v-model.number="videoDaysMonthly" type="number" min="1" max="31" class="ct-input" />
          </label>
        </div>
        <div class="ct-calc-result">
          <div class="ct-calc-result__val ct-num">约 {{ estimatedVideoGb }} GB / 月</div>
          <p>按 YouTube / Netflix 典型码率均值估算；HDR 与 60fps 视频码率可能额外上浮 25%–40%。若节点存在 2× 倍率，实际扣费流量需翻倍。</p>
        </div>
      </div>

      <!-- 6. Monthly vs Yearly Cost Comparator -->
      <div v-else-if="currentTool === 'cycle'">
        <h3>月付 vs 年付实际成本与回本周期比较器</h3>
        <div class="ct-form-row">
          <label>月付单价（元/月）
            <input v-model.number="mPrice" type="number" min="0" step="1" class="ct-input" />
          </label>
          <label>年付总价（元/年）
            <input v-model.number="yPrice" type="number" min="0" step="1" class="ct-input" />
          </label>
          <label>预计连续使用月数（1–36 月）
            <input v-model.number="expectMonths" type="number" min="1" max="36" class="ct-input" />
          </label>
        </div>
        <div class="ct-calc-result">
          <div class="ct-calc-result__val ct-num">
            月付总支出 ¥{{ cycleDiff.totalM }} vs 年付总支出 ¥{{ cycleDiff.totalY }}
          </div>
          <p>
            差额：{{ cycleDiff.diff >= 0 ? `年付名义节省 ¥${cycleDiff.diff}` : `按此使用时长月付更省 ¥${Math.abs(cycleDiff.diff)}` }}；
            <template v-if="cycleDiff.breakEven">需连续稳定使用满 <strong>{{ cycleDiff.breakEven }} 个月</strong> 以上，年付才具备成本优势。</template>
            提醒：年付需承担服务商变动或提前弃用时的沉没成本，详见 <a href="/risks/long-term-plan-risk/">长期年付风险说明</a>。
          </p>
        </div>
      </div>

      <!-- 7. Unit Traffic Price Calculator -->
      <div v-else-if="currentTool === 'unit'">
        <h3>单位流量单价与一次性流量续航计算器</h3>
        <div class="ct-form-row">
          <label>计费模式
            <select v-model="unitCycleType" class="ct-input">
              <option value="monthly">月付（每月重置）</option>
              <option value="yearly-monthly-reset">年付（每月重置额度）</option>
              <option value="onetime">一次性总流量（不限时）</option>
            </select>
          </label>
          <label>实际支付金额（元）
            <input v-model.number="unitPay" type="number" min="0" step="1" class="ct-input" />
          </label>
          <label>{{ unitCycleType === 'onetime' ? '套餐总流量（GB）' : '每月流量额度（GB）' }}
            <input v-model.number="unitGb" type="number" min="1" step="1" class="ct-input" />
          </label>
          <label v-if="unitCycleType === 'onetime'">预计每月消耗（GB）
            <input v-model.number="unitExpectedUse" type="number" min="1" step="5" class="ct-input" />
          </label>
        </div>
        <div class="ct-calc-result">
          <template v-if="unitResult.valid">
            <div class="ct-calc-result__val ct-num">名义单价：¥{{ unitResult.costPerGb }} / GB</div>
            <p>
              名义总可用流量：{{ unitResult.totalNominalGb }} GB。
              <template v-if="unitResult.monthsLast !== null">
                按每月消耗 {{ unitExpectedUse }} GB 估算，该一次性流量包预计可用约 <strong>{{ unitResult.monthsLast }} 个月</strong>（估算值，不代表服务商运营期限承诺）。
              </template>
            </p>
          </template>
          <p v-else>请输入大于 0 的有效流量与非负价格。</p>
        </div>
      </div>

      <!-- 8. Client Compatibility Finder -->
      <div v-else-if="currentTool === 'client'">
        <h3>按操作系统查询代理客户端与 Clash 兼容机场</h3>
        <div class="ct-form-row">
          <div class="ct-dir__tabs">
            <button
              v-for="plat in platformOptions"
              :key="plat"
              type="button"
              class="ct-dir__tab"
              :class="{ 'is-active': selectedPlatform === plat }"
              @click="selectedPlatform = plat"
            >
              {{ plat }}
            </button>
          </div>
        </div>
        <div class="ct-match-grid">
          <a v-for="c in matchedClients" :key="c.slug" :href="c.canonicalUrl" class="ct-match-card">
            <div class="ct-match-card__top">
              <strong>{{ c.name }}</strong>
              <span class="ct-badge ct-badge--neutral">{{ c.cores[0] }}</span>
            </div>
            <div class="ct-match-card__sub">{{ c.researchFocus }}</div>
            <div class="ct-match-card__sub">{{ c.pricingModel }}</div>
          </a>
        </div>
        <p class="ct-tool-note" style="margin-top: 14px;">
          资料记载明确支持 Clash 订阅的机场示例：
          <template v-for="(cb, idx) in clashReadyBrands" :key="cb.brandId">
            <a :href="`/brands/${cb.brandId}/`">{{ cb.brandName }}</a><span v-if="idx < clashReadyBrands.length - 1">、</span>
          </template>
        </p>
      </div>

      <!-- 9. Multi-device Matcher -->
      <div v-else-if="currentTool === 'devices'">
        <h3>多设备同时在线需求匹配</h3>
        <div class="ct-form-row">
          <label>同时在线设备数：<strong>{{ deviceCount }} 台</strong>
            <input v-model.number="deviceCount" type="range" min="1" max="10" class="ct-range" />
          </label>
          <label class="ct-check-inline">
            <input v-model="needClash" type="checkbox" />
            仅看资料支持 Clash 第三方订阅的品牌
          </label>
        </div>
        <p class="ct-tool-note">提醒：「不限设备」一般指不严格锁死客户端数量，但通常仍禁止多人账号共享或高频异常并发。</p>
        <div class="ct-match-grid">
          <a v-for="b in multiDeviceMatches.slice(0, 12)" :key="b.slug" :href="b.canonicalUrl" class="ct-match-card">
            <div class="ct-match-card__top">
              <strong>{{ b.name }}</strong>
              <span class="ct-badge" :class="b.isPrimarySpotlight ? 'ct-badge--coral' : 'ct-badge--neutral'">{{ b.tier }}</span>
            </div>
            <div class="ct-match-card__sub">{{ b.deviceLimitNote }}</div>
            <div class="ct-match-card__num ct-num">{{ b.entryPriceLabel }}</div>
          </a>
        </div>
      </div>

      <!-- 10. Pre-Purchase Risk Checklist -->
      <div v-else-if="currentTool === 'risk'">
        <h3>机场购买前 6 项风险自检清单</h3>
        <p class="ct-tool-note">本工具完全在本地浏览器运行，不上传任何个人信息。已完成核查：{{ checkedRisks.length }} / {{ riskCheckItems.length }}</p>
        <div class="ct-check-list">
          <label v-for="item in riskCheckItems" :key="item.id" class="ct-check-row">
            <input v-model="checkedRisks" type="checkbox" :value="item.id" />
            <span>{{ item.text }}</span>
          </label>
        </div>
        <div class="ct-calc-result" style="margin-top: 14px;">
          <strong>
            {{ checkedRisks.length === riskCheckItems.length ? '全部 6 项购前核查已完成，可按预算理性下单。' : `仍有 ${riskCheckItems.length - checkedRisks.length} 项核心条款建议在付款前确认。` }}
          </strong>
          <p>
            延伸风险情报：
            <template v-for="(r, idx) in risks" :key="r.riskId">
              <a :href="r.relatedUrl">{{ r.title }}</a><span v-if="idx < risks.length - 1"> ｜ </span>
            </template>
          </p>
        </div>
      </div>

      <!-- 11. Network Troubleshooter -->
      <div v-else-if="currentTool === 'trouble'">
        <h3>网络故障快速排查辅助工具</h3>
        <div class="ct-form-row">
          <label>选择您遇到的典型现象
            <select v-model="symptom" class="ct-input">
              <option value="timeout">所有节点测速显示超时 / 无法连接</option>
              <option value="subfail">订阅链接导入或更新失败</option>
              <option value="dns">能连接但部分网站/AI/流媒体异常</option>
              <option value="slow">连通但晚高峰速度慢或频繁断流</option>
            </select>
          </label>
        </div>
        <div class="ct-calc-result">
          <div class="ct-calc-result__val">{{ diagnosisMap[symptom].title }}</div>
          <p><strong>高频根因：</strong>{{ diagnosisMap[symptom].causes.join('；') }}。</p>
          <ol style="margin: 8px 0 12px; padding-left: 20px;">
            <li v-for="s in diagnosisMap[symptom].steps" :key="s">{{ s }}</li>
          </ol>
          <a :href="diagnosisMap[symptom].guideUrl" class="ct-btn ct-btn--primary ct-btn--sm">查看完整图文排查手册 →</a>
        </div>
      </div>
    </div>
  </section>
</template>

<style scoped>
.ct-tools__nav {
  display: flex;
  flex-wrap: wrap;
  gap: 7px;
  margin-bottom: 16px;
}

.ct-tools__tab {
  border: 1px solid var(--ct-border);
  background: var(--ct-bg-soft);
  color: var(--ct-ink-secondary);
  padding: 7px 12px;
  border-radius: 9px;
  font-size: 13px;
  font-weight: 600;
  cursor: pointer;
}

.ct-tools__tab.is-active {
  background: var(--ct-primary);
  color: #ffffff;
  border-color: var(--ct-primary);
}

.ct-tool-panel {
  border: 1px solid var(--ct-border);
  border-radius: var(--ct-radius-lg);
  background: #ffffff;
  padding: 22px;
  box-shadow: var(--ct-shadow-xs);
}

.ct-tool-share-bar {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  gap: 8px;
  margin-bottom: 12px;
  padding-bottom: 10px;
  border-bottom: 1px solid var(--ct-border);
}

.ct-tool-share-bar__hint {
  font-size: 12px;
  color: var(--ct-ink-muted);
}

.ct-tool-panel h3 {
  margin: 0 0 8px !important;
  font-size: 18px !important;
}

.ct-tool-note {
  margin: 0 0 14px !important;
  font-size: 13px;
  color: var(--ct-ink-muted);
}

.ct-form-row {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(190px, 1fr));
  gap: 12px;
  margin-bottom: 16px;
}

.ct-form-row label {
  display: flex;
  flex-direction: column;
  gap: 6px;
  font-size: 13px;
  font-weight: 600;
  color: var(--ct-ink);
}

.ct-input {
  width: 100%;
  padding: 9px 11px;
  border: 1px solid var(--ct-border-strong);
  border-radius: 8px;
  font-size: 14px;
  color: var(--ct-ink);
  background: #ffffff;
}

.ct-range {
  width: 100%;
  accent-color: var(--ct-primary);
}

.ct-check-inline {
  flex-direction: row !important;
  align-items: center;
  gap: 8px !important;
  padding-top: 18px;
}

.ct-calc-result {
  background: var(--ct-bg-soft);
  border: 1px solid var(--ct-primary-border);
  border-radius: var(--ct-radius);
  padding: 16px 18px;
}

.ct-calc-result__val {
  font-size: 20px;
  font-weight: 800;
  color: var(--ct-primary);
  margin-bottom: 6px;
}

.ct-calc-result p {
  margin: 4px 0 0 !important;
  font-size: 13.5px;
  color: var(--ct-ink-secondary);
}

.ct-match-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(230px, 1fr));
  gap: 10px;
}

.ct-match-card {
  display: block;
  padding: 13px;
  border: 1px solid var(--ct-border);
  border-radius: 10px;
  background: var(--ct-bg-soft);
  color: var(--ct-ink);
}

.ct-match-card:hover {
  border-color: var(--ct-primary);
  background: #ffffff;
}

.ct-match-card__top {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 6px;
  font-size: 14px;
  margin-bottom: 5px;
}

.ct-match-card__num {
  font-size: 13.5px;
  font-weight: 700;
  color: var(--ct-primary);
}

.ct-match-card__sub {
  font-size: 12.5px;
  color: var(--ct-ink-muted);
  margin-top: 3px;
}

.ct-check-list {
  display: grid;
  gap: 9px;
}

.ct-check-row {
  display: flex;
  align-items: flex-start;
  gap: 10px;
  padding: 10px 12px;
  border: 1px solid var(--ct-border);
  border-radius: 9px;
  background: var(--ct-bg-soft);
  font-size: 13.5px;
  cursor: pointer;
}

.ct-dir__tabs {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
}

.ct-dir__tab {
  border: 1px solid var(--ct-border);
  background: #ffffff;
  color: var(--ct-ink-secondary);
  border-radius: 8px;
  padding: 6px 12px;
  font-size: 13px;
  font-weight: 600;
  cursor: pointer;
}

.ct-dir__tab.is-active {
  background: var(--ct-primary);
  color: #ffffff;
  border-color: var(--ct-primary);
}
</style>
