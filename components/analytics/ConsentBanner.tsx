'use client';

import Link from 'next/link';
import { useEffect, useState } from 'react';

declare global {
  interface Window {
    gtag?: (...args: unknown[]) => void;
  }
}

const KEY = 'cookiesAccepted';

const GRANTED = {
  ad_storage: 'granted',
  ad_user_data: 'granted',
  ad_personalization: 'granted',
  analytics_storage: 'granted',
} as const;

/** Consent banner granting full Consent Mode v2 signals on Accept. */
export default function ConsentBanner() {
  const [show, setShow] = useState(false);

  useEffect(() => {
    // Deferred so the first client render matches the server HTML (no banner), then the banner appears if needed.
    const t = setTimeout(() => {
      let accepted = false;
      try {
        accepted = localStorage.getItem(KEY) === 'true';
      } catch {
        /* storage blocked */
      }
      if (accepted) window.gtag?.('consent', 'update', GRANTED);
      else setShow(true);
    }, 0);
    return () => clearTimeout(t);
  }, []);

  if (!show) return null;
  const accept = () => {
    window.gtag?.('consent', 'update', GRANTED);
    try {
      localStorage.setItem(KEY, 'true');
    } catch {
      /* private mode */
    }
    setShow(false);
  };
  return (
    <div role="region" aria-label="Cookie notice" className="fixed inset-x-0 bottom-0 z-[60] border-t border-line bg-surface/95 backdrop-blur-xs py-2 px-3 shadow-[0_-4px_20px_rgb(0_0_0/10%)]">
      <div className="container-page flex items-center justify-between gap-3">
        <p className="text-xs sm:text-sm text-ink-2 leading-snug">
          We use cookies to improve your experience. By using our site, you agree to our{' '}
          <Link href="/privacy-policy" className="font-semibold text-brand-strong underline">
            Privacy Policy
          </Link>
          .
        </p>
        <button type="button" onClick={accept} className="btn !min-h-9 !px-4 text-xs shrink-0">
          Accept
        </button>
      </div>
    </div>
  );
}
