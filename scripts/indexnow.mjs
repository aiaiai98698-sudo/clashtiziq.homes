#!/usr/bin/env node
/**
 * Safe IndexNow submission utility (defaults to --dry-run).
 * Usage:
 *   npm run indexnow                   (dry-run preview)
 *   INDEXNOW_KEY=xxx node scripts/indexnow.mjs --submit
 */
import fs from 'node:fs';
import path from 'node:path';

const SITE_HOST = 'clashtiziq.homes';
const SITEMAP_PATH = path.join(process.cwd(), 'docs', '.vitepress', 'dist', 'sitemap.xml');
const IS_INDEXABLE = process.env.INDEXABLE !== 'false';
const shouldSubmit = process.argv.includes('--submit') && !process.argv.includes('--dry-run');

if (!fs.existsSync(SITEMAP_PATH)) {
  console.error('[indexnow] Build first (`npm run build`) so sitemap.xml exists.');
  process.exit(1);
}

const xml = fs.readFileSync(SITEMAP_PATH, 'utf8');
const urls = [...xml.matchAll(/<loc>([^<]+)<\/loc>/g)].map((m) => m[1]);

if (!IS_INDEXABLE) {
  console.log('[indexnow] INDEXABLE=false; skipping submission.');
  process.exit(0);
}

const payload = {
  host: SITE_HOST,
  key: process.env.INDEXNOW_KEY || '<SET_INDEXNOW_KEY>',
  keyLocation: `https://${SITE_HOST}/${process.env.INDEXNOW_KEY || '<SET_INDEXNOW_KEY>'}.txt`,
  urlList: urls,
};

if (!shouldSubmit) {
  console.log(`[indexnow] DRY-RUN: ${urls.length} canonical URLs ready for Bing/IndexNow.`);
  console.log('Sample URLs:', urls.slice(0, 5));
  process.exit(0);
}

if (!process.env.INDEXNOW_KEY) {
  console.error('[indexnow] Missing INDEXNOW_KEY env variable.');
  process.exit(1);
}

const res = await fetch('https://api.indexnow.org/indexnow', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json; charset=utf-8' },
  body: JSON.stringify(payload),
});

console.log(`[indexnow] Submitted ${urls.length} URLs -> HTTP ${res.status}`);
