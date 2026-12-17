export type EvidenceStatus =
  | '本站真实实测'
  | '品牌公开资料'
  | '用户提供资料'
  | '第三方记录'
  | '编辑计算或分析'
  | '待核实'
  | '无数据';

export type VerificationState = '已核验' | '待核实' | '存在冲突' | '历史记录' | '未知';

export type BillingCycle =
  | '月付'
  | '季付'
  | '半年付'
  | '年付'
  | '两年付'
  | '三年付'
  | '一次性'
  | '免费'
  | '其他';

export type TrafficResetType = '每月重置' | '一次性总流量' | '年度总流量' | '周期总流量' | '每日限额' | '未知';

export interface BrandRecord {
  id: string;
  slug: string;
  displayOrder: number;
  name: string;
  aliases: string[];
  tier: '主推品牌' | '重点推荐' | '全库收录';
  isPrimarySpotlight: boolean;
  foundedYear: number | null;
  foundedNote: string;
  archiveState: string;
  verificationState: VerificationState;
  evidenceStatus: EvidenceStatus;
  researchFocus: string;
  summary: string;
  entryPriceCny: number | null;
  entryPriceLabel: string;
  entryBillingCycle: BillingCycle | null;
  entryTrafficGb: number | null;
  promoCode: string | null;
  promoNote: string | null;
  paymentMethods: string[];
  affiliateUrl: string | null;
  affiliateStatus: '已收录待核验' | '无推广链接' | '存在冲突';
  networkLines: string[];
  protocols: string[];
  regions: string[];
  nodeCoverageNote: string;
  clientSupportNote: string;
  supportsClash: '支持' | '部分支持' | '专属客户端为主' | '待核实';
  hasProprietaryClient: boolean;
  deviceLimitNote: string;
  aiAndStreaming: {
    reportedSupported: string[];
    nodeDependent: string[];
    note: string;
    evidenceStatus: EvidenceStatus;
  };
  scenarios: string[];
  pros: string[];
  cons: string[];
  limits: string[];
  compareSlugs: string[];
  hasMeasuredEvidence: boolean;
  evidenceIds: string[];
  historicalSpeedNote: Array<{
    region: string;
    latencyMs: number | null;
    downloadMbps: number | null;
  }>;
  historicalSpeedDate: string | null;
  sourceFile: string;
  sourceLineRange: string;
  dataUpdatedAt: string;
  canonicalUrl: string;
  faq: Array<{ q: string; a: string }>;
}

export interface PlanRecord {
  planId: string;
  brandId: string;
  brandName: string;
  name: string;
  billingCycle: BillingCycle;
  billingOrder: number;
  priceCny: number | null;
  currency: string;
  monthlyEquivalentCny: number | null;
  trafficGb: number | null;
  trafficLabel: string;
  trafficReset: TrafficResetType;
  unitPricePerGb: number | null;
  multiplier: string | null;
  maxBandwidthNote: string | null;
  deviceLimit: string | null;
  lineType: string | null;
  discountNote: string | null;
  unlockNote: string | null;
  isFeatured: boolean;
  isVerifiedActive: boolean;
  evidenceStatus: EvidenceStatus;
  sourceFile: string;
  checkedAt: string;
}

export interface PriceHistoryRecord {
  snapshotId: string;
  planId: string;
  brandId: string;
  brandName: string;
  planName: string;
  billingCycle: BillingCycle;
  priceCny: number | null;
  trafficGb: number | null;
  observedDate: string;
  sourceFile: string;
  evidenceStatus: EvidenceStatus;
  note: string;
}

export interface ClientRecord {
  id: string;
  slug: string;
  name: string;
  aliases: string[];
  platforms: string[];
  platformRaw: string;
  officialUrl: string;
  cores: string[];
  protocols: string[];
  subscriptionFormats: string[];
  researchFocus: string;
  summary: string;
  features: string;
  compareSlugs: string[];
  pricingModel: string;
  maintenanceStatus: string;
  checkedAt: string;
  evidenceStatus: EvidenceStatus;
  canonicalUrl: string;
  faq: Array<{ q: string; a: string }>;
}

export interface CompatibilityRecord {
  brandId: string;
  brandName: string;
  clashVergeRev: string;
  mihomo: string;
  flClash: string;
  shadowrocket: string;
  stash: string;
  v2rayN: string;
  v2rayNG: string;
  singBox: string;
  proprietaryClient: string;
  evidenceStatus: EvidenceStatus;
  note: string;
}

export interface ProtocolRecord {
  id: string;
  name: string;
  slug: string;
  category: string;
  summary: string;
  characteristics: string[];
  typicalClients: string[];
  limitations: string[];
  canonicalUrl: string;
}

export interface NetworkLineRecord {
  id: string;
  name: string;
  slug: string;
  category: string;
  summary: string;
  characteristics: string[];
  misconceptions: string[];
  canonicalUrl: string;
}

export interface RegionRecord {
  code: string;
  name: string;
  brandCount: number;
  brandIds: string[];
  typicalUseCases: string[];
  note: string;
}

export interface EvidenceRecord {
  evidenceId: string;
  brandId: string;
  brandName: string;
  type: 'speedtest' | 'speed_and_unlock' | 'streaming_unlock';
  title: string;
  imagePath: string;
  thumbPath?: string;
  thumbWidth?: number;
  thumbHeight?: number;
  originalFileName: string;
  width: number;
  height: number;
  testedAt: string;
  timezone: string;
  dateConfidence: string;
  protocolDisplayed: string;
  toolFamily: string;
  ispBackend: string;
  nodeSummary: string;
  evidenceStatus: EvidenceStatus;
  limitations: string[];
  caption: string;
  altText: string;
}

export interface PerformanceRecord {
  recordId: string;
  brandId: string;
  brandName: string;
  evidenceId: string | null;
  recordKind: '截图批次实测' | '历史文字测速资料';
  observedAt: string;
  protocol: string;
  toolOrCondition: string;
  evidenceStatus: EvidenceStatus;
  regions: Array<{
    region: string;
    latencyMs: number | null;
    downloadMbps: number | null;
  }>;
  limitations: string;
}

export interface ServiceAvailabilityRecord {
  brandId: string;
  brandName: string;
  evidenceStatus: EvidenceStatus;
  observedAt: string | null;
  evidenceId: string | null;
  services: Record<string, '资料记载支持' | '实测部分节点解锁' | '视节点而定' | '未测试'>;
  note: string;
}

export interface RiskRecord {
  riskId: string;
  category: string;
  title: string;
  severity: '高' | '中' | '提示';
  summary: string;
  checkItems: string[];
  relatedUrl: string;
}

export interface EntityRecord {
  entityId: string;
  type: 'Brand' | 'Client' | 'Protocol' | 'NetworkLine' | 'AITool' | 'Resource' | 'Topic';
  name: string;
  aliases: string[];
  canonicalUrl: string;
  evidenceStatus: EvidenceStatus;
}

export interface RelationshipRecord {
  fromEntityId: string;
  relation: string;
  toEntityId: string;
  evidenceStatus: EvidenceStatus;
}

export interface KeywordRecord {
  keywordId: string;
  keyword: string;
  searchIntent: string;
  priority: 'P0' | 'P1' | 'P2' | 'P3' | 'P4' | 'P5' | 'P6' | 'P7';
  topicCluster: string;
  targetUrl: string;
  relatedEntities: string[];
  contentType: string;
  source: string;
  searchVolume: number | null;
  keywordDifficulty: number | null;
  impressions: number | null;
  clicks: number | null;
  CTR: number | null;
  averagePosition: number | null;
  conversionPath: string;
  contentStatus: '已发布' | '规划中' | '待核实';
  lastReviewed: string;
  nextReview: string;
}

export interface AffiliateRecord {
  brandId: string;
  brandName: string;
  isPrimary: boolean;
  displayOrder: number;
  url: string;
  promoCode: string | null;
  promoNote: string | null;
  rel: 'nofollow sponsored noopener';
  target: '_blank';
  disclosure: string;
  sourceFile: string;
  verificationState: VerificationState;
}

export interface AIToolRecord {
  id: string;
  name: string;
  category: string;
  provider: string;
  officialUrl: string;
  summary: string;
  networkRelevance: string;
  limitations: string;
  compareTargets: string[];
  evidenceStatus: EvidenceStatus;
}

export interface FreeResourceRecord {
  id: string;
  name: string;
  category: string;
  officialUrl: string;
  summary: string;
  licenseNote: string;
  relevanceNote: string;
  evidenceStatus: EvidenceStatus;
}

export interface ConflictRecord {
  conflictId: string;
  brandId: string;
  brandName: string;
  field: string;
  authoritativeValue: string;
  authoritativeSource: string;
  conflictingValue: string;
  conflictingSource: string;
  resolution: string;
  status: '待核实' | '已按专项资料采用';
}

export interface ChangelogEntry {
  date: string;
  version: string;
  scope: string;
  summary: string;
  items: string[];
}
