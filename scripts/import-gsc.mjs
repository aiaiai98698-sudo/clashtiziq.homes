#!/usr/bin/env node
/**
 * Safe importer for real Google Search Console (GSC) or Bing Webmaster Tools CSV exports
 * into data/keywords.json without fabricating metrics.
 *
 * Usage:
 *   node scripts/import-gsc.mjs --csv path/to/Queries.csv --source gsc --dry-run
 *   node scripts/import-gsc.mjs --csv path/to/Queries.csv --source gsc
 */
import fs from 'node:fs';
import path from 'node:path';

const args = process.argv.slice(2);
function getArg(flag) {
  const idx = args.indexOf(flag);
  return idx !== -1 && args[idx + 1] ? args[idx + 1] : null;
}

const csvPath = getArg('--csv');
const sourceType = getArg('--source') || 'gsc';
const dryRun = args.includes('--dry-run');
const keywordsFile = path.join(process.cwd(), 'data', 'keywords.json');

if (!csvPath) {
  console.log('[import-gsc] Usage: node scripts/import-gsc.mjs --csv <export.csv> [--source gsc|bing] [--dry-run]');
  console.log('[import-gsc] No CSV provided; data/keywords.json remains untouched (unmeasured metrics stay null).');
  process.exit(0);
}

if (!fs.existsSync(csvPath)) {
  console.error(`[import-gsc] CSV file not found: ${csvPath}`);
  process.exit(1);
}

function parseCsvLine(line) {
  const out = [];
  let cur = '';
  let inQuotes = false;
  for (let i = 0; i < line.length; i++) {
    const ch = line[i];
    if (ch === '"') {
      inQuotes = !inQuotes;
    } else if (ch === ',' && !inQuotes) {
      out.push(cur.trim());
      cur = '';
    } else {
      cur += ch;
    }
  }
  out.push(cur.trim());
  return out;
}

const rawCsv = fs.readFileSync(csvPath, 'utf8').replace(/^\uFEFF/, '');
const lines = rawCsv.split(/\r?\n/).filter((l) => l.trim());
if (lines.length < 2) {
  console.error('[import-gsc] CSV has fewer than 2 rows.');
  process.exit(1);
}

const headers = parseCsvLine(lines[0]).map((h) => h.toLowerCase());
const colQuery = headers.findIndex((h) => h.includes('query') || h.includes('queries') || h.includes('keyword') || h.includes('查询'));
const colClicks = headers.findIndex((h) => h.includes('click') || h.includes('点击'));
const colImp = headers.findIndex((h) => h.includes('impression') || h.includes('展示'));
const colCtr = headers.findIndex((h) => h.includes('ctr') || h.includes('点击率'));
const colPos = headers.findIndex((h) => h.includes('position') || h.includes('排名'));

if (colQuery === -1) {
  console.error('[import-gsc] Unable to locate query/keyword column in CSV header.');
  process.exit(1);
}

const metricsMap = new Map();
for (const line of lines.slice(1)) {
  const cols = parseCsvLine(line);
  const q = (cols[colQuery] || '').trim().toLowerCase();
  if (!q) continue;
  const clicks = colClicks >= 0 ? Number(cols[colClicks].replace(/,/g, '')) : null;
  const imp = colImp >= 0 ? Number(cols[colImp].replace(/,/g, '')) : null;
  let ctr = null;
  if (colCtr >= 0 && cols[colCtr]) {
    const rawCtr = cols[colCtr].replace('%', '').trim();
    const num = Number(rawCtr);
    if (!Number.isNaN(num)) {
      ctr = cols[colCtr].includes('%') ? Number((num / 100).toFixed(4)) : num;
    }
  }
  const pos = colPos >= 0 ? Number(cols[colPos]) : null;
  metricsMap.set(q, {
    clicks: clicks !== null && !Number.isNaN(clicks) ? clicks : null,
    impressions: imp !== null && !Number.isNaN(imp) ? imp : null,
    CTR: ctr,
    averagePosition: pos !== null && !Number.isNaN(pos) ? pos : null,
  });
}

const keywords = JSON.parse(fs.readFileSync(keywordsFile, 'utf8'));
const today = new Date().toISOString().slice(0, 10);
let updated = 0;

for (const kw of keywords) {
  const match = metricsMap.get(String(kw.keyword).toLowerCase());
  if (match) {
    kw.clicks = match.clicks;
    kw.impressions = match.impressions;
    kw.CTR = match.CTR;
    kw.averagePosition = match.averagePosition;
    kw.source = `${sourceType.toUpperCase()} 导入 (${today})`;
    kw.lastReviewed = today;
    updated++;
  }
}

if (dryRun) {
  console.log(`[import-gsc] DRY-RUN: ${metricsMap.size} CSV rows parsed, ${updated}/${keywords.length} keywords matched.`);
} else {
  fs.writeFileSync(keywordsFile, JSON.stringify(keywords, null, 2) + '\n', 'utf8');
  console.log(`[import-gsc] Updated ${updated}/${keywords.length} keywords in data/keywords.json.`);
}
