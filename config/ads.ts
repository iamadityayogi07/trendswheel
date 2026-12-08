// Ad slots reused from the old Laravel site. Leave a slot as '' to render nothing for it.
export const ADSENSE_CLIENT = 'ca-pub-1412589887378400';

export const adSlots = {
  /** Responsive display unit (old slot used in layouts, sidebars and after the post). */
  display: '5022249621',
  /** In-article fluid unit (old slot used on legal/about pages). */
  inArticle: '6997676270',
  /** In-feed fluid unit used between post rows on the old homepage. */
  inFeed: '8047868213',
  inFeedLayoutKey: '-gi-2e+as-aj-bs',
} as const;

export type AdKind = 'display' | 'inArticle' | 'inFeed' | 'leaderboard';

/** Reserved heights (px) so an ad never makes the page jump. */
export const adMinHeight: Record<AdKind, number> = {
  display: 250,
  inArticle: 250,
  inFeed: 250,
  leaderboard: 100,
};

/** Balanced in-article density: ~1 ad per 350 words, capped at 4 for high fill rate & clean UX. */
export const WORDS_PER_AD = 350;
export const MAX_IN_ARTICLE_ADS = 4;
/** Minimum plain-text character thresholds (chars) so ads place early for mobile viewability without bunching. */
export const FIRST_AD_MIN_CHARS = 480;
export const MIN_CHARS_BETWEEN_ADS = 1200;
export const END_AD_BUFFER_CHARS = 600;
