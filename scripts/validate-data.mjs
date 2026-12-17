#!/usr/bin/env node
import fs from 'node:fs';
import path from 'node:path';

const ROOT = process.cwd();
const DATA = path.join(ROOT, 'data');
const PUBLIC_DIR = path.join(ROOT, 'docs', 'public');

const requiredFiles = [
  'brands.json',
  'plans.json',
  'priceHistory.json',
  'clients.json',
  'compatibility.json',
  'protocols.json',
  'networks.json',
  'regions.json',
  'evidence.json',
  'performance.json',
  'serviceAvailability.json',
  'risks.json',
  'entities.json',
  'relationships.json',
  'keywords.json',
  'affiliates.json',
  'aiTools.json',
  'freeResources.json',
  'conflicts.json',
  'changelog.json',
];

const errors = [];

for (const f of requiredFiles) {
  const p = path.join(DATA, f);
  if (!fs.existsSync(p)) {
    errors.push(`Missing dataset: data/${f}`);
  }
}

if (errors.length > 0) {
  console.error(errors.join('\n'));
  process.exit(1);
}

const brands = JSON.parse(fs.readFileSync(path.join(DATA, 'brands.json'), 'utf8'));
const plans = JSON.parse(fs.readFileSync(path.join(DATA, 'plans.json'), 'utf8'));
const clients = JSON.parse(fs.readFileSync(path.join(DATA, 'clients.json'), 'utf8'));
const evidences = JSON.parse(fs.readFileSync(path.join(DATA, 'evidence.json'), 'utf8'));
const affiliates = JSON.parse(fs.readFileSync(path.join(DATA, 'affiliates.json'), 'utf8'));

if (brands.length !== 34) errors.push(`Expected 34 brands, got ${brands.length}`);
if (clients.length !== 28) errors.push(`Expected 28 clients, got ${clients.length}`);

// Check unique primary brand = 光速云 with exact affiliate URL & promo code AMM
const primaries = brands.filter((b) => b.isPrimarySpotlight);
if (primaries.length !== 1 || primaries[0].slug !== 'guangsuyun') {
  errors.push('Primary spotlight must be exclusively guangsuyun');
}
const gsy = primaries[0];
const expectedGsyUrl = 'https://sahude.gsyvipaff.com/#/?code=keqgvT5Y';
if (gsy.affiliateUrl !== expectedGsyUrl) {
  errors.push(`Guangsuyun affiliate URL mismatch: ${gsy.affiliateUrl}`);
}
if (gsy.promoCode !== 'AMM') {
  errors.push(`Guangsuyun promo code mismatch: ${gsy.promoCode}`);
}
const gsyPlans = plans.filter((p) => p.brandId === 'guangsuyun');
if (gsyPlans.length !== 4) {
  errors.push(`Guangsuyun active plans must be 4 authoritative plans, got ${gsyPlans.length}`);
}

// Check evidence images & WebP thumbnails exist with explicit width & height
for (const ev of evidences) {
  const imgFile = path.join(PUBLIC_DIR, ev.imagePath.replace(/^\//, ''));
  if (!fs.existsSync(imgFile)) {
    errors.push(`Missing evidence image file: ${ev.imagePath}`);
  }
  if (!ev.width || !ev.height) {
    errors.push(`Missing explicit width/height on evidence: ${ev.evidenceId}`);
  }
  if (!ev.thumbPath || !ev.thumbWidth || !ev.thumbHeight) {
    errors.push(`Missing WebP thumb metadata on evidence: ${ev.evidenceId}`);
  } else {
    const thumbFile = path.join(PUBLIC_DIR, ev.thumbPath.replace(/^\//, ''));
    if (!fs.existsSync(thumbFile)) {
      errors.push(`Missing WebP thumb file: ${ev.thumbPath}`);
    }
  }
}

// Check 1200x630 PNG OG cards exist
for (const ogName of ['default.png', 'guangsuyun.png', 'recommend.png', 'clash.png', 'tools.png']) {
  const ogFile = path.join(PUBLIC_DIR, 'og', ogName);
  if (!fs.existsSync(ogFile)) {
    errors.push(`Missing PNG OG card: docs/public/og/${ogName}`);
  }
}

// Check zero AI short-drama promotion leaked into datasets
const rawAll = JSON.stringify({ brands, plans, clients, affiliates });
if (/欲果短剧|AI欲果/.test(rawAll)) {
  errors.push('Forbidden AI short-drama promotion string found in data/');
}

// Check zero machine-local paths in data/
if (/\/Users\//.test(rawAll)) {
  errors.push('Machine-local /Users/ path found in data/');
}

if (errors.length > 0) {
  console.error('[validate-data] FAILED:\n - ' + errors.join('\n - '));
  process.exit(1);
}

console.log(
  `[validate-data] PASS — ${brands.length} brands, ${plans.length} plans, ${clients.length} clients, ${evidences.length} evidences verified.`
);
