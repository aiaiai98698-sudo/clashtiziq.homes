import brandsData from '../../data/brands.json';
import plansData from '../../data/plans.json';
import priceHistoryData from '../../data/priceHistory.json';
import clientsData from '../../data/clients.json';
import compatibilityData from '../../data/compatibility.json';
import protocolsData from '../../data/protocols.json';
import networksData from '../../data/networks.json';
import regionsData from '../../data/regions.json';
import evidenceData from '../../data/evidence.json';
import performanceData from '../../data/performance.json';
import serviceAvailabilityData from '../../data/serviceAvailability.json';
import risksData from '../../data/risks.json';
import entitiesData from '../../data/entities.json';
import relationshipsData from '../../data/relationships.json';
import keywordsData from '../../data/keywords.json';
import affiliatesData from '../../data/affiliates.json';
import aiToolsData from '../../data/aiTools.json';
import freeResourcesData from '../../data/freeResources.json';
import conflictsData from '../../data/conflicts.json';
import changelogData from '../../data/changelog.json';

import type {
  BrandRecord,
  PlanRecord,
  PriceHistoryRecord,
  ClientRecord,
  CompatibilityRecord,
  ProtocolRecord,
  NetworkLineRecord,
  RegionRecord,
  EvidenceRecord,
  PerformanceRecord,
  ServiceAvailabilityRecord,
  RiskRecord,
  EntityRecord,
  RelationshipRecord,
  KeywordRecord,
  AffiliateRecord,
  AIToolRecord,
  FreeResourceRecord,
  ConflictRecord,
  ChangelogEntry,
} from '../../schemas/types';

export const SITE_META = {
  name: 'clash梯子全',
  domain: 'https://clashtiziq.homes',
  host: 'clashtiziq.homes',
  tgContact: '@XXFF555333',
  primaryBrandSlug: 'guangsuyun',
  primaryBrandName: '光速云',
  disclosure: '含推广链接，通过链接注册可能为本站带来佣金。',
  valueProp: '查品牌、看价格、选客户端、比套餐、懂线路、避风险。',
  updatedAt: '2026-12-17',
} as const;

export const brands = brandsData as BrandRecord[];
export const plans = plansData as PlanRecord[];
export const priceHistory = priceHistoryData as PriceHistoryRecord[];
export const clients = clientsData as ClientRecord[];
export const compatibility = compatibilityData as CompatibilityRecord[];
export const protocols = protocolsData as ProtocolRecord[];
export const networks = networksData as NetworkLineRecord[];
export const regions = regionsData as RegionRecord[];
export const evidences = evidenceData as EvidenceRecord[];
export const performances = performanceData as PerformanceRecord[];
export const serviceAvailability = serviceAvailabilityData as ServiceAvailabilityRecord[];
export const risks = risksData as RiskRecord[];
export const entities = entitiesData as EntityRecord[];
export const relationships = relationshipsData as RelationshipRecord[];
export const keywords = keywordsData as KeywordRecord[];
export const affiliates = affiliatesData as AffiliateRecord[];
export const aiTools = aiToolsData as AIToolRecord[];
export const freeResources = freeResourcesData as FreeResourceRecord[];
export const conflicts = conflictsData as ConflictRecord[];
export const changelog = changelogData as ChangelogEntry[];

export function getBrand(slug: string): BrandRecord | undefined {
  return brands.find((b) => b.slug === slug);
}

export function getBrandPlans(slug: string): PlanRecord[] {
  return plans
    .filter((p) => p.brandId === slug)
    .sort((a, b) => a.billingOrder - b.billingOrder || (a.priceCny ?? 99999) - (b.priceCny ?? 99999));
}

export function getBrandEvidence(slug: string): EvidenceRecord[] {
  return evidences.filter((e) => e.brandId === slug);
}

export function getBrandAffiliate(slug: string): AffiliateRecord | undefined {
  return affiliates.find((a) => a.brandId === slug);
}

export function getClient(slug: string): ClientRecord | undefined {
  return clients.find((c) => c.slug === slug);
}

export function formatDateYmd(raw?: string | null): string {
  if (!raw) return SITE_META.updatedAt;
  const m = String(raw).match(/(\d{4}-\d{2}-\d{2})/);
  return m ? m[1] : SITE_META.updatedAt;
}

export function formatPrice(val: number | null | undefined): string {
  if (val === null || val === undefined || Number.isNaN(val)) return '待核实';
  return Number.isInteger(val) ? `¥${val}` : `¥${val.toFixed(2).replace(/\.?0+$/, '')}`;
}

export function trackCtaClick(brandId: string, placement: string): void {
  if (typeof window === 'undefined') return;
  try {
    window.dispatchEvent(
      new CustomEvent('clashtiziq:cta_click', {
        detail: { brandId, placement, ts: Date.now() },
      })
    );
  } catch {
    // Privacy-friendly no-op if analytics listener is not configured
  }
}
