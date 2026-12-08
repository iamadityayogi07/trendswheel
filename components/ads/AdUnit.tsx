'use client';

import { useEffect, useRef } from 'react';
import { ADSENSE_CLIENT, adMinHeight, adSlots, type AdKind } from '@/config/ads';

declare global {
  interface Window {
    adsbygoogle?: unknown[];
  }
}

/**
 * One AdSense unit with guaranteed min-height (0 CLS) and clear editorial labeling.
 * Above-the-fold leaderboards push immediately; in-content units trigger at 200px rootMargin for higher viewability.
 */
export default function AdUnit({
  kind = 'display',
  className = '',
}: {
  kind?: AdKind;
  className?: string;
  showLabel?: boolean;
}) {
  const slot = kind === 'leaderboard' ? adSlots.display : adSlots[kind];
  const box = useRef<HTMLDivElement>(null);
  const pushed = useRef(false);

  useEffect(() => {
    const el = box.current;
    if (!slot || !el) return;
    const push = () => {
      if (pushed.current) return;
      pushed.current = true;
      try {
        (window.adsbygoogle = window.adsbygoogle || []).push({});
      } catch {
        /* ad blockers / script not loaded */
      }
    };
    if (kind === 'leaderboard' || !('IntersectionObserver' in window)) {
      push();
      return;
    }
    const io = new IntersectionObserver(
      (entries) => {
        if (entries.some((e) => e.isIntersecting)) {
          io.disconnect();
          push();
        }
      },
      { rootMargin: '200px 0px' },
    );
    io.observe(el);
    return () => io.disconnect();
  }, [kind, slot]);

  if (!slot) return null;

  const common = { className: 'adsbygoogle', 'data-ad-client': ADSENSE_CLIENT, 'data-ad-slot': slot } as const;
  return (
    <aside
      className={`ad-slot my-6 mx-auto w-full max-w-5xl overflow-hidden text-center ${className}`}
      aria-label="Advertisement"
      ref={box}
      style={{ minHeight: adMinHeight[kind] }}
    >
      <div className="flex w-full items-center justify-center overflow-hidden">
        {kind === 'inArticle' && (
          <ins {...common} style={{ display: 'block', textAlign: 'center', width: '100%' }} data-ad-layout="in-article" data-ad-format="fluid" />
        )}
        {kind === 'inFeed' && (
          <ins {...common} style={{ display: 'block', width: '100%' }} data-ad-format="fluid" data-ad-layout-key={adSlots.inFeedLayoutKey} />
        )}
        {kind === 'leaderboard' && (
          <ins {...common} style={{ display: 'block', width: '100%' }} data-ad-format="auto" data-full-width-responsive="true" />
        )}
        {kind === 'display' && (
          <ins {...common} style={{ display: 'block', width: '100%' }} data-ad-format="auto" data-full-width-responsive="true" />
        )}
      </div>
    </aside>
  );
}
