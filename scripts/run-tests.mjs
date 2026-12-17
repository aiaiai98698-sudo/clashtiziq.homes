#!/usr/bin/env node
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';

const DATA = path.join(process.cwd(), 'data');
const brands = JSON.parse(fs.readFileSync(path.join(DATA, 'brands.json'), 'utf8'));
const plans = JSON.parse(fs.readFileSync(path.join(DATA, 'plans.json'), 'utf8'));
const clients = JSON.parse(fs.readFileSync(path.join(DATA, 'clients.json'), 'utf8'));
const evidences = JSON.parse(fs.readFileSync(path.join(DATA, 'evidence.json'), 'utf8'));

// 1. Guangsuyun authoritative 4-plan math checks
const gsyPlans = plans.filter((p) => p.brandId === 'guangsuyun');
assert.equal(gsyPlans.length, 4, 'Guangsuyun must have 4 active authoritative plans');
const light = gsyPlans.find((p) => p.name === '轻量版');
assert.ok(light, 'Guangsuyun 轻量版 must exist');
assert.equal(light.priceCny, 99);
assert.equal(light.monthlyEquivalentCny, 8.25);
assert.equal(light.unitPricePerGb, Number((99 / (69 * 12)).toFixed(4)));

const snooker = gsyPlans.find((p) => p.name.includes('147'));
assert.ok(snooker, 'Guangsuyun 147 permanent plan must exist');
assert.equal(snooker.priceCny, 147);
assert.equal(snooker.trafficGb, 247);
assert.equal(snooker.billingCycle, '一次性');
assert.equal(snooker.unitPricePerGb, Number((147 / 247).toFixed(4)));

// 2. Plan ordering check: Monthly (1) <= Yearly (4) <= One-time (7)
for (const b of brands) {
  const bp = plans.filter((p) => p.brandId === b.slug);
  for (let i = 1; i < bp.length; i++) {
    assert.ok(
      bp[i].billingOrder >= bp[i - 1].billingOrder,
      `Brand ${b.slug} plans out of billing order at index ${i}`
    );
  }
}

// 3. No reverse-calculated annual price when source lacked total
const dalaoyunPlans = plans.filter((p) => p.brandId === 'dalaoyun');
assert.equal(dalaoyunPlans[0].priceCny, null, 'Annual-equivalent-only brand must keep priceCny=null');
assert.equal(dalaoyunPlans[0].monthlyEquivalentCny, 5.6);

// 4. Evidence coverage integrity
assert.equal(evidences.length, 24);
assert.equal(brands.length, 34);
assert.equal(clients.length, 28);

console.log('[test] PASS — All pricing math, plan ordering, null-safety, and entity integrity tests passed.');
