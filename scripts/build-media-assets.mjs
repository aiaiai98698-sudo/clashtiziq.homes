#!/usr/bin/env node
/**
 * Generates:
 * 1. Lightweight 640px WebP thumbnails in docs/public/evidence/thumbs/ while keeping the 24 original
 *    screenshots in docs/public/evidence/ untouched as archival originals.
 * 2. Crisp 1200x630 PNG Open Graph social sharing cards in docs/public/og/.
 * Uses headless Chrome via playwright-core so zero external native image binaries are needed.
 */
import fs from 'node:fs';
import path from 'node:path';
import { chromium } from 'playwright-core';

const ROOT = process.cwd();
const PUBLIC = path.join(ROOT, 'docs', 'public');
const EVIDENCE_JSON = path.join(ROOT, 'data', 'evidence.json');
const THUMBS_DIR = path.join(PUBLIC, 'evidence', 'thumbs');
const OG_DIR = path.join(PUBLIC, 'og');

fs.mkdirSync(THUMBS_DIR, { recursive: true });
fs.mkdirSync(OG_DIR, { recursive: true });

function findBrowserExecutable() {
  const candidates = [
    process.env.CHROME_PATH,
    '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
    '/Applications/Chromium.app/Contents/MacOS/Chromium',
    '/usr/bin/chromium',
    '/usr/bin/google-chrome',
  ].filter(Boolean);
  return candidates.find((p) => fs.existsSync(p));
}

const evidences = JSON.parse(fs.readFileSync(EVIDENCE_JSON, 'utf8'));
const executablePath = findBrowserExecutable();
const browser = await chromium.launch({
  headless: true,
  ...(executablePath ? { executablePath } : {}),
});

try {
  const page = await browser.newPage();

  // 1. Build 640px WebP thumbnails for all 24 evidence images
  let totalOrigBytes = 0;
  let totalThumbBytes = 0;

  for (const ev of evidences) {
    const origRel = ev.imagePath.replace(/^\//, '');
    const origFile = path.join(PUBLIC, origRel);
    const ext = path.extname(origFile).toLowerCase();
    const mime = ext === '.png' ? 'image/png' : 'image/jpeg';
    const origBuf = fs.readFileSync(origFile);
    totalOrigBytes += origBuf.length;

    const baseName = path.basename(origFile, ext) + '.webp';
    const thumbFile = path.join(THUMBS_DIR, baseName);
    const dataUri = `data:${mime};base64,${origBuf.toString('base64')}`;

    const result = await page.evaluate(async ({ src, targetWidth }) => {
      const img = new Image();
      img.src = src;
      await new Promise((resolve, reject) => {
        img.onload = resolve;
        img.onerror = reject;
      });
      const w = Math.min(targetWidth, img.naturalWidth);
      const h = Math.round((img.naturalHeight / img.naturalWidth) * w);
      const canvas = document.createElement('canvas');
      canvas.width = w;
      canvas.height = h;
      const ctx = canvas.getContext('2d');
      ctx.imageSmoothingEnabled = true;
      ctx.imageSmoothingQuality = 'high';
      ctx.drawImage(img, 0, 0, w, h);
      const webpDataUrl = canvas.toDataURL('image/webp', 0.80);
      return { w, h, b64: webpDataUrl.split(',')[1] };
    }, { src: dataUri, targetWidth: 640 });

    const outBuf = Buffer.from(result.b64, 'base64');
    fs.writeFileSync(thumbFile, outBuf);
    totalThumbBytes += outBuf.length;

    ev.thumbPath = `/evidence/thumbs/${baseName}`;
    ev.thumbWidth = result.w;
    ev.thumbHeight = result.h;
  }

  fs.writeFileSync(EVIDENCE_JSON, JSON.stringify(evidences, null, 2) + '\n', 'utf8');

  // 2. Build 1200x630 PNG OG sharing cards
  const ogSpecs = [
    {
      file: 'default.png',
      badge: '全景订阅目录 · Panoramic Atlas',
      title: 'clash梯子全 · Clash 梯子推荐与机场评测',
      sub: '查品牌 · 看价格 · 选客户端 · 比套餐 · 懂线路 · 避风险',
      stats: ['34 家机场档案', '214 档核验套餐', '28 款代理客户端', '24 份实测截图'],
      accent: '#4338CA',
    },
    {
      file: 'guangsuyun.png',
      badge: '唯一主推品牌 · 2020 年运营记载',
      title: '光速云机场万字深度评测与三网实测',
      sub: '极速版 ¥25/月 · 轻量版 ¥99/年 · 147 永久包 · 新人优惠码 AMM',
      stats: ['4 档核验套餐', 'IEPL / IPLC 专线', '6 份三网实测截图', 'Clash + 自研双轨'],
      accent: '#E11D48',
    },
    {
      file: 'recommend.png',
      badge: '消费决策支柱 · 商业与实测严分',
      title: '2026–2027 靠谱机场推荐与选购指南',
      sub: '透明单价公式 · 月付/年付/不限时对比 · 风险预警避坑',
      stats: ['透明 ¥/GB 公式', '18 家实测证据', '零虚构评分', '7 大细分榜单'],
      accent: '#4338CA',
    },
    {
      file: 'clash.png',
      badge: '工程技术生态 · Mihomo / sing-box',
      title: 'Clash 梯子配置与分流规则实战大全',
      sub: '订阅导入 · MRS 规则集 · Fake-IP DNS · TUN 虚拟网卡 · 安全边界',
      stats: ['六大平台覆盖', '可复制 YAML 模板', 'JS 覆写脚本', '防泄露转换指南'],
      accent: '#0F766E',
    },
    {
      file: 'tools.png',
      badge: '纯前端本地运算 · 零隐私上传',
      title: '11 项机场与 Clash 消费决策交互工具箱',
      sub: '三品牌自由对比 · 预算与流量估算 · 客户端兼容查询 · 风险自检',
      stats: ['品牌对比工具', '5 合 1 价格计算', '多设备匹配', '4 分支故障诊断'],
      accent: '#4338CA',
    },
  ];

  await page.setViewportSize({ width: 1200, height: 630 });
  for (const card of ogSpecs) {
    const html = `<!doctype html>
<html lang="zh-CN">
<head><meta charset="utf-8"><style>
* { box-sizing: border-box; margin: 0; padding: 0; }
body {
  width: 1200px; height: 630px; overflow: hidden;
  font-family: -apple-system, BlinkMacSystemFont, "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", sans-serif;
  background: radial-gradient(circle at 12% 14%, #eef2ff 0%, #ffffff 55%, #f8fafc 100%);
  color: #0f172a;
  display: flex; flex-direction: column; justify-content: space-between;
  padding: 56px 64px;
  border: 1px solid #e2e8f0;
}
.top { display: flex; justify-content: space-between; align-items: center; }
.brand { display: flex; align-items: center; gap: 14px; font-size: 26px; font-weight: 800; color: #0f172a; }
.logo-box { width: 44px; height: 44px; border-radius: 11px; background: #4338CA; display: flex; align-items: center; justify-content: center; color: #fff; font-size: 20px; font-weight: 900; }
.domain { font-family: ui-monospace, monospace; font-size: 18px; color: #64748b; font-weight: 600; }
.badge { display: inline-block; padding: 8px 18px; border-radius: 999px; background: ${card.accent}15; color: ${card.accent}; border: 1.5px solid ${card.accent}45; font-size: 20px; font-weight: 700; margin-bottom: 22px; }
h1 { font-size: 50px; line-height: 1.24; font-weight: 850; letter-spacing: -0.02em; margin-bottom: 18px; color: #0f172a; }
.sub { font-size: 25px; color: #334155; line-height: 1.5; }
.grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 16px; }
.stat { background: #101827; color: #f8fafc; border-radius: 14px; padding: 18px 20px; font-size: 20px; font-weight: 700; border: 1px solid #334155; }
</style></head>
<body>
  <div class="top">
    <div class="brand"><div class="logo-box">C</div><span>clash梯子全</span></div>
    <div class="domain">https://clashtiziq.homes</div>
  </div>
  <div>
    <div class="badge">${card.badge}</div>
    <h1>${card.title}</h1>
    <div class="sub">${card.sub}</div>
  </div>
  <div class="grid">
    ${card.stats.map((s) => `<div class="stat">${s}</div>`).join('')}
  </div>
</body>
</html>`;
    await page.setContent(html, { waitUntil: 'load' });
    await page.screenshot({ path: path.join(OG_DIR, card.file), type: 'png' });
  }

  console.log(
    JSON.stringify(
      {
        thumbnailsBuilt: evidences.length,
        originalTotalMB: Number((totalOrigBytes / 1024 / 1024).toFixed(2)),
        thumbTotalMB: Number((totalThumbBytes / 1024 / 1024).toFixed(2)),
        savedPercent: Number(((1 - totalThumbBytes / totalOrigBytes) * 100).toFixed(1)),
        ogCardsBuilt: ogSpecs.length,
      },
      null,
      2
    )
  );
} finally {
  await browser.close();
}
