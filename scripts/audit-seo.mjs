#!/usr/bin/env node
import fs from 'node:fs';
import path from 'node:path';

const DIST = path.join(process.cwd(), 'docs', '.vitepress', 'dist');
const SITE_URL = 'https://clashtiziq.homes';
const IS_INDEXABLE = process.env.INDEXABLE !== 'false';

function walkHtml(dir, list = []) {
  for (const ent of fs.readdirSync(dir, { withFileTypes: true })) {
    const full = path.join(dir, ent.name);
    if (ent.isDirectory()) {
      if (ent.name === 'assets' || ent.name === 'pagefind') continue;
      walkHtml(full, list);
    } else if (ent.isFile() && ent.name.endsWith('.html')) {
      list.push(full);
    }
  }
  return list;
}

function stripTags(s) {
  return s.replace(/<[^>]+>/g, '').replace(/\s+/g, ' ').trim();
}

function decodeHtml(s) {
  return s
    .replace(/&amp;/g, '&')
    .replace(/&lt;/g, '<')
    .replace(/&gt;/g, '>')
    .replace(/&quot;/g, '"')
    .replace(/&#39;/g, "'");
}

const errors = [];
const htmlFiles = walkHtml(DIST);
const titles = new Map();
const canonicals = new Set();
let faqPagesChecked = 0;
let faqMismatches = 0;
let indexableCount = 0;

for (const file of htmlFiles) {
  const rel = path.relative(DIST, file).replace(/\\/g, '/');
  const html = fs.readFileSync(file, 'utf8');
  const is404 = rel === '404.html';
  const isSearch = rel === 'search/index.html';

  // Robots check (dynamic with IS_INDEXABLE)
  const robotsMatch = html.match(/<meta name="robots" content="([^"]+)"/i);
  const robotsVal = robotsMatch ? robotsMatch[1].toLowerCase() : '';
  if (is404 || isSearch || !IS_INDEXABLE) {
    if (!robotsVal.includes('noindex')) {
      errors.push(`${rel}: expected noindex robots meta, got "${robotsVal}"`);
    }
  } else {
    if (!robotsVal.includes('index') || robotsVal.includes('noindex')) {
      errors.push(`${rel}: expected indexable robots meta, got "${robotsVal}"`);
    }
    indexableCount++;
  }

  if (is404) continue;

  // Title & Description
  const tMatch = html.match(/<title>([^<]+)<\/title>/i);
  if (!tMatch || !tMatch[1].trim()) errors.push(`${rel}: missing <title>`);
  else {
    const t = tMatch[1].trim();
    if (titles.has(t)) errors.push(`${rel}: duplicate <title> "${t}" (also in ${titles.get(t)})`);
    else titles.set(t, rel);
  }

  const dMatch = html.match(/<meta name="description" content="([^"]+)"/i);
  if (!dMatch || dMatch[1].trim().length < 20) errors.push(`${rel}: missing or short meta description`);

  const ogImgMatch = html.match(/<meta property="og:image" content="([^"]+)"/i);
  if (!ogImgMatch || !ogImgMatch[1].endsWith('.png')) {
    errors.push(`${rel}: expected PNG og:image, got "${ogImgMatch ? ogImgMatch[1] : 'none'}"`);
  }

  // Canonical uniqueness
  const cMatch = html.match(/<link rel="canonical" href="([^"]+)"/i);
  if (!cMatch) errors.push(`${rel}: missing canonical`);
  else {
    if (!cMatch[1].startsWith(SITE_URL)) errors.push(`${rel}: canonical domain mismatch ${cMatch[1]}`);
    if (canonicals.has(cMatch[1])) errors.push(`${rel}: duplicate canonical ${cMatch[1]}`);
    canonicals.add(cMatch[1]);
  }

  // Single H1 check
  const h1Matches = html.match(/<h1\b[^>]*>[\s\S]*?<\/h1>/gi) || [];
  if (h1Matches.length !== 1) errors.push(`${rel}: expected exactly 1 <h1>, found ${h1Matches.length}`);

  // JSON-LD validity & verbatim FAQPage sync
  const ldMatches = [...html.matchAll(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/gi)];
  if (ldMatches.length === 0) errors.push(`${rel}: missing JSON-LD`);
  for (const m of ldMatches) {
    try {
      const parsed = JSON.parse(m[1]);
      if (m[1].includes('AggregateRating')) {
        errors.push(`${rel}: forbidden AggregateRating found in JSON-LD`);
      }
      const graph = parsed['@graph'] || [parsed];
      const faqNode = graph.find((n) => n['@type'] === 'FAQPage');
      if (faqNode && Array.isArray(faqNode.mainEntity)) {
        faqPagesChecked++;
        const h3Texts = [...html.matchAll(/<h3\b[^>]*>([\s\S]*?)<\/h3>/gi)].map((x) =>
          decodeHtml(stripTags(x[1]))
        );
        for (const qObj of faqNode.mainEntity) {
          const qName = String(qObj.name || '').trim();
          if (!h3Texts.includes(qName)) {
            faqMismatches++;
            errors.push(`${rel}: FAQPage question not matched verbatim in visible <h3>: "${qName}"`);
          }
        }
      }
    } catch (err) {
      errors.push(`${rel}: invalid JSON-LD (${err.message})`);
    }
  }
}

// Check robots.txt, sitemap.xml, rss.xml, _headers, pagefind
const robotsTxtPath = path.join(DIST, 'robots.txt');
const sitemapPath = path.join(DIST, 'sitemap.xml');
const rssPath = path.join(DIST, 'rss.xml');
const headersPath = path.join(DIST, '_headers');
const pfPath = path.join(DIST, 'pagefind', 'pagefind.js');

if (!fs.existsSync(robotsTxtPath)) errors.push('Missing dist/robots.txt');
if (!fs.existsSync(sitemapPath)) errors.push('Missing dist/sitemap.xml');
if (!fs.existsSync(rssPath)) errors.push('Missing dist/rss.xml');
if (!fs.existsSync(headersPath)) errors.push('Missing dist/_headers');
if (!fs.existsSync(pfPath)) errors.push('Missing dist/pagefind/pagefind.js (Pagefind index not generated)');

if (fs.existsSync(headersPath)) {
  const hTxt = fs.readFileSync(headersPath, 'utf8');
  if (IS_INDEXABLE && /X-Robots-Tag:\s*noindex/i.test(hTxt)) {
    errors.push('dist/_headers must NOT contain X-Robots-Tag: noindex in production');
  }
}

let sitemapUrlCount = 0;
if (fs.existsSync(sitemapPath)) {
  const sXml = fs.readFileSync(sitemapPath, 'utf8');
  const locs = [...sXml.matchAll(/<loc>([^<]+)<\/loc>/g)].map((m) => m[1]);
  sitemapUrlCount = locs.length;
  if (IS_INDEXABLE && sitemapUrlCount !== indexableCount) {
    errors.push(`Sitemap URL count (${sitemapUrlCount}) != indexable HTML count (${indexableCount})`);
  }
  if (locs.some((u) => u.includes('/search/') || u.includes('404'))) {
    errors.push('Sitemap contains noindex URL (/search/ or 404)');
  }
}

if (errors.length > 0) {
  console.error(`[audit:seo] FAILED (${errors.length} issues):\n - ` + errors.slice(0, 40).join('\n - '));
  process.exit(1);
}

console.log(
  `[audit:seo] PASS — totalHtml=${htmlFiles.length}, indexable=${indexableCount}, sitemapUrls=${sitemapUrlCount}, faqPages=${faqPagesChecked}, faqMismatches=${faqMismatches}, pagefind=OK`
);
