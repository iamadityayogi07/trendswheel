import AdUnit from '@/components/ads/AdUnit';
import {
  END_AD_BUFFER_CHARS,
  FIRST_AD_MIN_CHARS,
  MAX_IN_ARTICLE_ADS,
  MIN_CHARS_BETWEEN_ADS,
  WORDS_PER_AD,
} from '@/config/ads';
import { stripHtml, wordCount } from '@/lib/content';
import { processPostHtml, type TocItem } from '@/lib/post-html';

/** Pick evenly spaced block-end offsets across the article body using actual plain-text character distance. */
function pickPositions(words: number) {
  return (blockEnds: number[], html: string): number[] => {
    const wanted = Math.min(MAX_IN_ARTICLE_ADS, Math.max(1, Math.floor(words / WORDS_PER_AD)));
    if (!blockEnds.length || wanted <= 0) return [];

    // Compute cumulative plain-text length up to each block boundary
    const textAt: number[] = [];
    let totalChars = 0;
    let prevOffset = 0;
    for (const end of blockEnds) {
      totalChars += stripHtml(html.slice(prevOffset, end)).length;
      textAt.push(totalChars);
      prevOffset = end;
    }
    totalChars += stripHtml(html.slice(prevOffset)).length;

    const maxAllowedText = totalChars - END_AD_BUFFER_CHARS;
    if (maxAllowedText <= FIRST_AD_MIN_CHARS) return [];

    const step = Math.max(MIN_CHARS_BETWEEN_ADS, Math.floor((maxAllowedText - FIRST_AD_MIN_CHARS) / wanted));
    const picks: number[] = [];
    let nextTarget = FIRST_AD_MIN_CHARS;

    for (let i = 0; i < blockEnds.length && picks.length < wanted; i++) {
      const t = textAt[i];
      if (t >= nextTarget && t <= maxAllowedText) {
        picks.push(blockEnds[i]);
        nextTarget = t + step;
      }
    }
    return picks;
  };
}

export async function getPostBody(html: string): Promise<{ segments: string[]; toc: TocItem[] }> {
  return processPostHtml(html, pickPositions(wordCount(html)));
}

/** Renders the post body (identical visible text) with ad units between the segments. */
export default function PostBody({ segments }: { segments: string[] }) {
  return (
    <>
      <div data-post-body="1">
        {segments.map((html, i) => (
          <div key={i}>
            <div className="prose-tw" dangerouslySetInnerHTML={{ __html: html }} />
            {i < segments.length - 1 && <AdUnit kind="inArticle" />}
          </div>
        ))}
      </div>
      <div data-post-body-end="1" hidden />
    </>
  );
}
