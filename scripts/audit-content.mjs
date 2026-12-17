#!/usr/bin/env node
import fs from 'node:fs';
import path from 'node:path';

const ROOT = process.cwd();
const DIST = path.join(ROOT, 'docs', '.vitepress', 'dist');
const DOCS = path.join(ROOT, 'docs');

function walk(dir, ext, list = []) {
  for (const ent of fs.readdirSync(dir, { withFileTypes: true })) {
    const full = path.join(dir, ent.name);
    if (ent.isDirectory()) {
      if (['assets', 'pagefind', '.vitepress', 'public'].includes(ent.name)) continue;
      walk(full, ext, list);
    } else if (ent.isFile() && ent.name.endsWith(ext)) {
      list.push(full);
    }
  }
  return list;
}

function stripTags(s) {
  return s.replace(/<script[\s\S]*?<\/script>/gi, '').replace(/<style[\s\S]*?<\/style>/gi, '').replace(/<[^>]+>/g, '');
}

const errors = [];
const htmlFiles = walk(DIST, '.html');
const mdFiles = walk(DOCS, '.md');

const L1_HUBS = new Set([
  'recommend/index.md', 'brands/index.md', 'pricing/index.md', 'clash/index.md',
  'clients/index.md', 'scenes/index.md', 'wiki/index.md', 'tools/index.md',
  'evidence/index.md', 'help/index.md', 'risks/index.md', 'resources/index.md',
]);

const L2_HUBS = new Set([
  'recommend/stable/index.md', 'recommend/value/index.md', 'recommend/beginner/index.md',
  'recommend/backup/index.md', 'recommend/yearly/index.md', 'recommend/clash-ready/index.md',
  'brands/guangsuyun/plans/index.md', 'brands/guangsuyun/tutorial/index.md',
  'brands/guangsuyun/speedtest/index.md', 'brands/guangsuyun/ai-streaming/index.md',
  'brands/guangsuyun/alternatives/index.md',
  'pricing/monthly/index.md', 'pricing/yearly/index.md', 'pricing/budget/index.md',
  'pricing/onetime/index.md', 'pricing/heavy/index.md', 'pricing/coupons/index.md',
  'clash/subscription-guide/index.md', 'clash/mihomo-core/index.md', 'clash/routing-rules/index.md',
  'clash/compatible-airports/index.md', 'clash/subconverter-safety/index.md',
  'clients/windows/index.md', 'clients/macos/index.md', 'clients/android/index.md',
  'clients/ios/index.md', 'clients/linux/index.md', 'clients/openwrt/index.md',
  'scenes/ai-office/index.md', 'scenes/chatgpt-claude-gemini/index.md', 'scenes/streaming/index.md',
  'scenes/tiktok-ecommerce/index.md', 'scenes/beginner-student/index.md',
  'scenes/multi-device-family/index.md', 'scenes/vpn-vs-proxy/index.md',
  'wiki/iepl-vs-iplc/index.md', 'wiki/bgp-transit/index.md', 'wiki/native-ip/index.md',
  'wiki/vless/index.md', 'wiki/trojan/index.md', 'wiki/shadowsocks/index.md',
  'wiki/hysteria2/index.md', 'wiki/latency-jitter-loss/index.md',
  'wiki/traffic-multiplier/index.md', 'wiki/tun-and-dns/index.md',
  'tools/compare/index.md', 'tools/budget-calculator/index.md',
  'tools/client-finder/index.md', 'tools/troubleshooter/index.md',
  'evidence/speedtest-2026-08-11/index.md', 'evidence/methodology/index.md',
  'help/subscription-failed/index.md', 'help/node-timeout/index.md', 'help/dns-leak-hijack/index.md',
  'help/system-proxy-conflict/index.md', 'help/tun-mode-issues/index.md',
  'help/client-format-error/index.md', 'help/slow-speed-diagnosis/index.md',
  'risks/exit-scam-warning/index.md', 'risks/long-term-plan-risk/index.md',
  'risks/fake-speedtest-guide/index.md', 'risks/refund-and-tos/index.md', 'risks/free-airport-privacy/index.md',
  'resources/ai-tools/index.md', 'resources/network-diagnostics/index.md',
  'resources/open-source-tools/index.md', 'resources/free-ai-entry/index.md',
]);

const PRIORITY_BRAND_REVIEWS = new Set([
  'brands/twilight/index.md', 'brands/flycat/index.md', 'brands/breezenet/index.md',
  'brands/dalaoyun/index.md', 'brands/xingdaomeng/index.md', 'brands/jilianyun/index.md',
  'brands/speedworld/index.md', 'brands/invisible/index.md', 'brands/u1s1/index.md',
  'brands/weitu/index.md', 'brands/guangnianti/index.md', 'brands/kuaili/index.md',
  'brands/ermaoyun/index.md', 'brands/roxi/index.md',
]);

const FLAGSHIP_CLIENTS = new Set([
  'clients/clash-verge-rev/index.md', 'clients/flclash/index.md', 'clients/shadowrocket/index.md',
  'clients/stash/index.md', 'clients/v2rayn/index.md', 'clients/v2rayng/index.md',
  'clients/openclash/index.md',
]);

let totalHanzi = 0;
const tenKArticles = [];
const hubShingles = [];
const longParaOwners = new Map();

function buildCjkShingles(text, size = 10) {
  const clean = text.replace(/```[\s\S]*?```/g, '').replace(/[^\u4e00-\u9fff]/g, '');
  const set = new Set();
  for (let i = 0; i <= clean.length - size; i += 4) {
    set.add(clean.slice(i, i + size));
  }
  return set;
}

for (const md of mdFiles) {
  const rel = path.relative(DOCS, md).replace(/\\/g, '/');
  const raw = fs.readFileSync(md, 'utf8');
  const body = raw.replace(/^---[\s\S]*?---\s*/, '');
  const hanzi = (body.match(/[\u4e00-\u9fff]/g) || []).length;
  totalHanzi += hanzi;
  if (hanzi >= 10000) {
    tenKArticles.push({ file: rel, hanzi });
  }
  if (L1_HUBS.has(rel) && hanzi < 10000) {
    errors.push(`MD ${rel}: L1 hub below 10,000 Hanzi (${hanzi})`);
  }
  if (L2_HUBS.has(rel) && hanzi < 6500) {
    errors.push(`MD ${rel}: L2 hub below 6,500 Hanzi (${hanzi})`);
  }
  if (PRIORITY_BRAND_REVIEWS.has(rel) && hanzi < 4000) {
    errors.push(`MD ${rel}: Priority brand review below 4,000 Hanzi (${hanzi})`);
  }
  if (FLAGSHIP_CLIENTS.has(rel) && hanzi < 2800) {
    errors.push(`MD ${rel}: Flagship client walkthrough below 2,800 Hanzi (${hanzi})`);
  }
  if (L1_HUBS.has(rel) || L2_HUBS.has(rel)) {
    hubShingles.push({ rel, shingles: buildCjkShingles(body) });
    // Check identical long prose paragraphs (>= 120 Hanzi) across L1/L2 hubs
    const proseOnly = body.replace(/```[\s\S]*?```/g, '');
    for (const para of proseOnly.split(/\n\s*\n/)) {
      const pClean = para.trim();
      if (pClean.startsWith('|') || pClean.startsWith('#') || pClean.startsWith('<')) continue;
      const pHanzi = (pClean.match(/[\u4e00-\u9fff]/g) || []).length;
      if (pHanzi >= 120) {
        const prev = longParaOwners.get(pClean);
        if (prev && prev !== rel) {
          errors.push(`MD ${rel}: exact duplicate long prose paragraph (>=120 Hanzi) also in ${prev}`);
        } else {
          longParaOwners.set(pClean, rel);
        }
      }
    }
  }
  // Check bare URL adjacent to CJK punctuation
  if (/https?:\/\/[^\s)>"'`]+[。，、；：！？）】》]/.test(body)) {
    errors.push(`MD ${rel}: bare URL touching CJK punctuation`);
  }
  // Check forbidden AI short-drama promotion
  if (/欲果短剧|AI欲果/.test(raw)) {
    errors.push(`MD ${rel}: forbidden AI short-drama promotion content`);
  }
}

let maxHubSimilarity = 0;
let maxSimPair = '';
for (let i = 0; i < hubShingles.length; i++) {
  for (let j = i + 1; j < hubShingles.length; j++) {
    const a = hubShingles[i];
    const b = hubShingles[j];
    let inter = 0;
    for (const s of a.shingles) {
      if (b.shingles.has(s)) inter++;
    }
    const union = a.shingles.size + b.shingles.size - inter;
    const sim = union > 0 ? inter / union : 0;
    if (sim > maxHubSimilarity) {
      maxHubSimilarity = sim;
      maxSimPair = `${a.rel} <-> ${b.rel}`;
    }
    if (sim > 0.35) {
      errors.push(`Similarity ${sim.toFixed(3)} (>0.35) between ${a.rel} and ${b.rel}`);
    }
  }
}

for (const file of htmlFiles) {
  const rel = path.relative(DIST, file).replace(/\\/g, '/');
  const html = fs.readFileSync(file, 'utf8');
  const mainMatch = html.match(/<main[\s\S]*?<\/main>/i);
  const mainHtml = mainMatch ? mainMatch[0] : html;
  const visibleText = stripTags(mainHtml);

  // 1. Assert 0 unparsed ** tokens
  if (/\*\*/.test(visibleText)) {
    errors.push(`HTML ${rel}: unparsed '**' found in rendered text`);
  }

  // 2. Assert 0 duplicate <h2> on same page
  const h2s = [...mainHtml.matchAll(/<h2\b[^>]*>([\s\S]*?)<\/h2>/gi)].map((m) =>
    m[1].replace(/<[^>]+>/g, '').trim()
  );
  const seenH2 = new Set();
  for (const h of h2s) {
    if (seenH2.has(h)) {
      errors.push(`HTML ${rel}: duplicate <h2> "${h}"`);
    }
    seenH2.add(h);
  }

  // 3. Assert 0 raw ISO timestamps (T00:00:00.000Z) in visible UI
  if (/T00:00:00\.000Z/.test(visibleText)) {
    errors.push(`HTML ${rel}: raw ISO timestamp T00:00:00.000Z leaked into UI`);
  }

  // 4. Assert 0 /Users/ local paths
  if (/\/Users\//.test(html)) {
    errors.push(`HTML ${rel}: machine-local /Users/ path leaked`);
  }

  // 5. Assert explicit width & height on all <img>
  const imgs = [...mainHtml.matchAll(/<img\b[^>]*>/gi)];
  for (const im of imgs) {
    if (!/\bwidth=/.test(im[0]) || !/\bheight=/.test(im[0])) {
      errors.push(`HTML ${rel}: <img> missing explicit width/height -> ${im[0].slice(0, 90)}`);
    }
  }

  // 6. Assert affiliate links have rel="nofollow sponsored noopener"
  const affLinks = [...html.matchAll(/<a\b[^>]*href="https?:\/\/[^"]*(?:gsyvipaff|aff\.|\?code=)[^"]*"[^>]*>/gi)];
  for (const a of affLinks) {
    if (!/rel="[^"]*nofollow[^"]*sponsored[^"]*noopener[^"]*"/i.test(a[0])) {
      errors.push(`HTML ${rel}: affiliate link missing rel="nofollow sponsored noopener" -> ${a[0].slice(0, 120)}`);
    }
  }
}

if (errors.length > 0) {
  console.error(`[audit:content] FAILED (${errors.length} issues):\n - ` + errors.slice(0, 40).join('\n - '));
  process.exit(1);
}

console.log(
  `[audit:content] PASS — mdPages=${mdFiles.length}, totalHanzi=${totalHanzi}, tenKArticles=${tenKArticles.length}, maxHubSimilarity=${maxHubSimilarity.toFixed(3)} (${maxSimPair}), unparsedBold=0, dupH2=0`
);
