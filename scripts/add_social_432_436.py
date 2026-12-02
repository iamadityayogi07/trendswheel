import json
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rich_post_helper import save_batch, count_words

with open(os.path.join(os.path.dirname(__file__), "planned_routes_80.json"), encoding="utf-8") as f:
    planned_routes = json.load(f)


def check_svg_limits(posts):
    errors = []
    for p in posts:
        pid = p["id"]
        w = count_words(p["html"])
        print(f"Checking #{pid}: words={w}")
        if w < 1550:
            errors.append(f"{pid} words={w} (<1550)")
        for field, limit in [("svg_badge", 22), ("svg_title_1", 38), ("svg_title_2", 38), ("svg_sub_1", 78), ("svg_sub_2", 78), ("diagram_title", 65), ("diagram_subtitle", 95), ("diagram_takeaway", 95)]:
            if len(p[field]) > limit:
                errors.append(f"{pid} {field}={len(p[field])} (>{limit})")
        for idx, c in enumerate(p["svg_cards"]):
            if len(c["title"]) > 18: errors.append(f"{pid} c{idx}.title={len(c['title'])}")
            if len(c["sub"]) > 24: errors.append(f"{pid} c{idx}.sub={len(c['sub'])}")
            for b in ("b1", "b2", "b3"):
                if len(c[b]) > 32: errors.append(f"{pid} c{idx}.{b}={len(c[b])}")
        for idx, s in enumerate(p["diagram_steps"]):
            if len(s["title"]) > 20: errors.append(f"{pid} s{idx}.title={len(s['title'])}")
            if len(s["line1"]) > 29: errors.append(f"{pid} s{idx}.line1={len(s['line1'])}")
            if len(s["line2"]) > 29: errors.append(f"{pid} s{idx}.line2={len(s['line2'])}")
            if len(s["metric"]) > 25: errors.append(f"{pid} s{idx}.metric={len(s['metric'])}")
    if errors:
        raise AssertionError("\n".join(errors))


posts = [
    {
        "id": 432,
        "slug": "tiktok-link-tracker-tracking-parameters-browser-sandbox-isolation",
        "title": "How TikTok Share Links (_t= / _r=) Expose Your Profile & How to Strip Social Tracking Tokens (2026)",
        "metaTitle": "TikTok Share Link Trackers (_t= / _r=): Strip & Sandbox Guide",
        "metaDescription": "Stop TikTok share URLs (_t=, _r=, vm.tiktok) from leaking your profile handle to recipients. Disable link-sharing suggestions, strip URL tokens, and sandbox browsers.",
        "metaKeywords": "tiktok share link tracking parameters, tiktok _t _r parameter, tiktok suggest account people who open links, strip tiktok url tracker, tiktok browser sandbox",
        "excerpt": "Sharing a TikTok video via vm.tiktok.com or ?_t= parameters doesn't just track clicks for ByteDance—by default, TikTok pops up your exact profile to anyone who opens the link. Disable link-sharer attribution, strip _t= and sec_user_id tokens automatically, and isolate TikTok inside sandboxed browsers.",
        "description": "Technical guide to TikTok share-link tracking parameters (_t=, _r=, u_code, sec_user_id), link-sharer profile leaks, automated URL sanitization, and sandbox isolation.",
        "publishedAt": "2026-12-02T00:30:00.000Z",
        "updatedAt": "2026-12-02T00:30:00.000Z",
        "category": {"name": "Social", "slug": "social"},
        "tags": ["TikTok", "URL Tracking", "Privacy", "Sandboxing", "OPSEC"],
        "author": {"name": "Aditya Yogi", "slug": "aditya-yogi"},
        "altImage": "TikTok share link tracking architecture showing _t= and _r= parameter leaks, profile attribution prompts, and sandbox isolation",
        "svg_badge": "TIKTOK LINK OPSEC",
        "svg_title_1": "TikTok Share Trackers",
        "svg_title_2": "Strip Tokens & Sandbox",
        "svg_sub_1": "Stop vm.tiktok shortlinks and _t=/_r= tokens from revealing your account",
        "svg_sub_2": "to recipients while isolating TikTok scripts from your daily browser.",
        "svg_cards": [
            {"title": "Profile Leak Fix", "sub": "Stop Link Doxxing", "b1": "Disable 'Open/send links'", "b2": "Stops 'Shared by @you' popup", "b3": "Kill Contact/FB sync links"},
            {"title": "Strip URL Tokens", "sub": "_t= _r= u_code", "b1": "Expand vm/vt shortlinks", "b2": "Remove _t, _r, sec_user_id", "b3": "Automate via uBlock/URLCheck"},
            {"title": "Sandbox Isolation", "sub": "Zero App Telemetry", "b1": "Never open in native app", "b2": "Firefox Container / Shelter", "b3": "Block WebView keyloggers"},
        ],
        "diagram_title": "TikTok Share-Link Tracking Graph & Sanitization Pipeline",
        "diagram_subtitle": "How TikTok maps sharers to recipients via _t=/_r= tokens and how URL stripping breaks the loop",
        "diagram_steps": [
            {"title": "Share Sheet Token", "line1": "Generates vm/vt shortlink", "line2": "Encodes _t=, _r=, u_code", "metric": "Sharer ID Embedded"},
            {"title": "Recipient Click", "line1": "Redirects to full video URL", "line2": "Pops 'User X shared this'", "metric": "Identity + IP Linked"},
            {"title": "In-App Toggle Off", "line1": "Disable link-open suggests", "line2": "Stops recipient popup card", "metric": "No Profile Prompt"},
            {"title": "Strip & Sandbox", "line1": "Remove query params + VM", "line2": "Open in isolated container", "metric": "Zero Graph Leak"},
        ],
        "diagram_takeaway": "Disable 'People who open or send links' AND strip _t=/_r= tokens inside sandboxed browsers.",
        "faq": [
            {
                "title": "Why does TikTok show my profile when someone opens a link I shared?",
                "description": "TikTok embeds your encrypted account token inside vm.tiktok.com shortlinks and ?_t= / ?u_code= query strings, and defaults 'Suggest your account to others -> People who open or send links to you' to On. When a friend or stranger taps your link in WhatsApp or Reddit, TikTok prompts them to follow your account."
            },
            {
                "title": "What do the ?_t= and ?_r= parameters in TikTok URLs mean?",
                "description": "The _t= parameter holds a share timestamp/token tied to the share event, _r=1 marks the referral flag, and sibling parameters like u_code, share_item_id, sec_user_id, and checksum encode the sharer's device platform and user identifier to map off-platform social graphs."
            },
            {
                "title": "Does removing everything after '?' in a TikTok URL break the video?",
                "description": "No. On standard canonical URLs shaped like https://www.tiktok.com/@creator/video/7345678901234567890, deleting '?' and everything after it loads the exact video cleanly with zero tracking parameters attached. Shortened vm.tiktok.com or vt.tiktok.com URLs must first be resolved to their canonical path before stripping."
            },
            {
                "title": "Why shouldn't I open TikTok links inside the official mobile app?",
                "description": "Opening links in the native TikTok app ties the referral directly to your device fingerprint, installed-app list, carrier metadata, and logged-in TikTok profile, and external links opened inside TikTok run through an instrumented in-app WebView."
            }
        ],
        "html": """
<p>Copy a funny clip out of TikTok, paste it into a pseudonymous group chat or Discord channel, and you may inadvertently dox your personal TikTok handle to everyone who taps the link. By default, TikTok embeds your encrypted user identity inside share shortlinks (<code>vm.tiktok.com</code>, <code>vt.tiktok.com</code>, or <code>tiktok.com/t/...</code>) and query strings (<code>?_t=...&_r=1</code>)—and actively pops up a banner telling recipients <em>"@YourHandle shared this video with you — Follow?"</em></p>

<p>Even if you disable the public popup, ByteDance's backend still uses those share tokens to link your device graph to every recipient's IP address and browser fingerprint. Defeating this requires locking down TikTok's account-suggestion toggles, stripping tracking parameters automatically, and isolating TikTok inside sandboxed browser environments.</p>

<h2>1. Anatomy of TikTok Share URLs: What Each Parameter Leaks</h2>
<p>When you tap <strong>Share &rarr; Copy Link</strong> inside the TikTok app, you receive a short redirector URL such as <code>https://vm.tiktok.com/ZGeX9aBcD/</code>. When a browser resolves that 301/302 redirect, TikTok expands it into a parameter-heavy URL packed with telemetry fields:</p>

<ul>
  <li><strong><code>_t=</code> (Share Token / Timestamp):</strong> Unique session-bound identifier encoding when and by which share session the URL was generated.</li>
  <li><strong><code>_r=1</code> (Referral Flag):</strong> Signals TikTok's attribution pipeline that the inbound load originated from a user-to-user share event rather than organic search.</li>
  <li><strong><code>u_code=</code> &amp; <code>sec_user_id=</code>:</strong> Base64-like encoded user identifiers mapping directly back to the sharer's TikTok account ID.</li>
  <li><strong><code>sender_device=</code> &amp; <code>is_from_webapp=1</code>:</strong> Identifies whether the sharer copied the link from mobile iOS/Android or desktop web.</li>
  <li><strong><code>share_app_id=</code>, <code>share_link_id=</code>, &amp; <code>checksum=</code>:</strong> Client build ID, UUID for the individual copy-link action, and integrity hash ensuring trackers know if someone tampered with individual parameters.</li>
</ul>

<figure class="my-6">
  <img src="/posts/tiktok-link-tracker-tracking-parameters-browser-sandbox-isolation-diagram.svg" alt="TikTok share link tracking pipeline showing _t= and _r= token attribution and browser sandbox stripping" width="1200" height="460" />
  <figcaption>How TikTok share links bind sharer and recipient graphs—and how in-app privacy toggles, URL sanitization, and browser sandboxing break that correlation.</figcaption>
</figure>

<p>Because shortened <code>vm.tiktok.com</code> links hide these parameters behind a server-side lookup table, simply deleting query strings off a shortlink does nothing—the tracking ID is baked into the <code>ZGeX9aBcD</code> path itself! You must expand shortlinks first (or replace them with canonical <code>tiktok.com/@user/video/ID</code> URLs) before stripping.</p>

<h2>2. Turning Off "People Who Open or Send Links to You"</h2>
<p>Before touching browser tools, immediately sever TikTok's user-facing link attribution inside the app so recipients no longer receive your profile card:</p>
<ol>
  <li>Open TikTok &rarr; tap <strong>Profile</strong> (bottom right) &rarr; tap the <strong>Menu (&equiv;)</strong> icon &rarr; <strong>Settings and privacy</strong>.</li>
  <li>Tap <strong>Privacy</strong>.</li>
  <li>Tap <strong>Suggest your account to others</strong>.</li>
  <li>Toggle <strong>People who open or send links to you</strong> to <strong>Off</strong>.</li>
  <li>While on this exact screen, also toggle <strong>Contacts</strong>, <strong>Facebook friends</strong>, and <strong>People with mutual connections</strong> to <strong>Off</strong> so your phonebook cannot expose your handle.</li>
  <li>Navigate back one screen to <strong>Privacy &rarr; Sync contacts and Facebook friends</strong> &rarr; toggle both off and tap <strong>Remove previously synced contacts</strong>.</li>
</ol>
<p>Also consider switching <strong>Profile views</strong> and <strong>Post views</strong> off under <strong>Privacy</strong> so creators and mutuals cannot track when you view their profile or videos.</p>

<h2>3. Stripping Tracking Parameters Automatically (Desktop &amp; Mobile)</h2>
<p>Turning off profile suggestions stops TikTok from showing your username to friends, yet ByteDance's servers still log the sharer-to-clicker graph unless parameters are stripped before the HTTP request fires.</p>

<h3>Desktop Automation (uBlock Origin + ClearURLs)</h3>
<p>Open uBlock Origin Dashboard &rarr; <strong>My filters</strong> and add these query-stripping rules targeting TikTok tracking keys:</p>
<pre><code>||tiktok.com^$removeparam=_t
||tiktok.com^$removeparam=_r
||tiktok.com^$removeparam=u_code
||tiktok.com^$removeparam=sec_user_id
||tiktok.com^$removeparam=sender_device
||tiktok.com^$removeparam=sender_web_id
||tiktok.com^$removeparam=share_app_id
||tiktok.com^$removeparam=share_link_id
||tiktok.com^$removeparam=share_item_id
||tiktok.com^$removeparam=tt_from
||tiktok.com^$removeparam=checksum
||tiktok.com^$removeparam=is_from_webapp</code></pre>
<p>Notice that stripping everything after <code>?</code> on a canonical URL like <code>https://www.tiktok.com/@creator/video/7401234567890123456</code> leaves the video 100% playable. Before forwarding a <code>vm.tiktok.com</code> link to someone else, paste it into a private browser tab (or a dedicated redirect-expander tool over VPN), copy the resolved canonical <code>tiktok.com/@.../video/...</code> URL, delete everything from <code>?</code> onward, and share the clean path.</p>

<h3>Mobile Intent Interception (Android)</h3>
<p>On Android, install <strong>URLCheck</strong> (via F-Droid or Play Store) and set it as your default browser/link handler. Enable its <strong>ClearURLs</strong> module and <strong>Unshorten</strong> module: whenever you tap a <code>vt.tiktok.com</code> link in WhatsApp or Telegram, URLCheck resolves the redirect via an isolated HTTP HEAD request, strips <code>_t=</code>, <code>_r=</code>, and <code>u_code=</code>, and lets you open the clean URL in a privacy browser instead of the native TikTok app.</p>

<h2>4. Browser Sandbox &amp; Mobile Profile Isolation</h2>
<p>As analyzed in our <a href="/social/tiktok-data-harvesting-fingerprinting-defense-guide">TikTok device fingerprinting and in-app keylogging teardown</a>, running the native TikTok mobile app grants broad telemetry access—device hardware specs, battery state, clipboard checks, installed app signatures, and continuous local network discovery. Moving viewing onto sandboxed browsers drastically cuts that surface:</p>

<table>
  <thead>
    <tr>
      <th>Viewing Method</th>
      <th>Shares _t=/_r= Profile Card?</th>
      <th>Native Hardware Fingerprint?</th>
      <th>Cross-Site Cookie Leakage?</th>
      <th>Recommended Setup</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Official TikTok Mobile App</td>
      <td>Yes (unless disabled)</td>
      <td>High (Device IDs, WebView)</td>
      <td>High (SDK &amp; ad attribution)</td>
      <td>Avoid on primary device; use Work Profile if required</td>
    </tr>
    <tr>
      <td>Main Daily Browser</td>
      <td>Stripped if filtered</td>
      <td>Medium (Canvas/WebGL)</td>
      <td>High if cookies shared</td>
      <td>Upgrade to isolated profile/container</td>
    </tr>
    <tr>
      <td>Firefox Multi-Account Container</td>
      <td>No (with uBlock rules)</td>
      <td>Low (with RFP / Strict ETP)</td>
      <td>Zero (Hard cookie jar)</td>
      <td>Best desktop privacy balance</td>
    </tr>
    <tr>
      <td>Android Work Profile (Shelter/Insular)</td>
      <td>Disabled inside sandbox</td>
      <td>Isolated Android ID &amp; contacts</td>
      <td>Zero cross-profile access</td>
      <td>Best if native app upload is mandatory</td>
    </tr>
  </tbody>
</table>

<h3>Deploying Hard Isolation</h3>
<ol>
  <li><strong>Desktop Containerization:</strong> In Firefox, assign <code>*.tiktok.com</code> and <code>*.byteoversea.com</code> to a dedicated <strong>TikTok Container</strong> (with cookie-auto-delete enabled on tab close if you browse logged out). Pair this with Strict Enhanced Tracking Protection and a <a href="/apps/best-privacy-browsers-android-fingerprint-protection">fingerprint-resistant browser configuration</a>.</li>
  <li><strong>Android Work Profile Sandboxing:</strong> If you are a creator who must run the native TikTok app to upload drafts, install it strictly inside an isolated Android Work Profile using <a href="/apps/best-app-cloner-sandbox-apps-android-shelter-insular">Shelter or Insular</a>. Freeze the app whenever you are not actively uploading so background telemetry services stay dead, and deny Contacts, Location, and Nearby Devices permissions completely.</li>
  <li><strong>DNS-Level Telemetry Filtering:</strong> On mobile or home Wi-Fi, block TikTok analytics and ad-measurement endpoints (such as <code>log-va.tiktokv.com</code>, <code>mon.tiktokv.com</code>, and <code>ads.tiktok.com</code>) using <a href="/apps/best-dns-content-filter-apps-android-adguard-rethinkdns">AdGuard or RethinkDNS</a> while keeping core CDN video hosts functional.</li>
  <li><strong>Never Use TikTok's In-App Browser:</strong> If you click a creator bio link or TikTok Shop URL inside the mobile app, copy the URL out into a clean browser rather than typing emails or passwords inside TikTok's WebView. For broader link-hygiene habits, apply the same stripping workflow covered in our <a href="/social/youtube-ad-tracking-brand-accounts-sponsor-privacy-isolation">YouTube ?si= URL stripping guide</a>.</li>
</ol>

<h2>5. Inside TikTok's In-App WebView &amp; Browser Fingerprinting Scripts</h2>
<p>Why is opening a TikTok link inside an isolated browser profile still only half the battle if you use TikTok Desktop logged in or click external links inside the mobile app? Independent security audits of TikTok's iOS and Android WebView wrapper demonstrated that when users tap an external link inside TikTok (such as a merchant store, creator newsletter, or sponsor page), the embedded browser injects JavaScript event listeners capable of monitoring tap coordinates, link navigations, text selections, and keyboard input events on third-party sites.</p>

<p>Meanwhile, even on desktop web (<code>tiktok.com</code>), ByteDance's client scripts generate anti-bot and session signatures (<code>msToken</code>, <code>X-Bogus</code>, and <code>_signature</code>) derived partly from canvas rendering, WebGL GPU strings, audio context hashes, installed fonts, and screen geometry. If you browse TikTok logged out inside Chrome without anti-fingerprinting mitigations, those passive signals still cluster sessions across restarts.</p>

<ul>
  <li><strong>Break WebView Telemetry Completely:</strong> Never enter shipping addresses, credit cards, or email addresses inside TikTok's in-app browser. Always tap the top-right <strong>&hellip; &rarr; Open in Browser</strong> (or copy the link) so external pages run inside your hardened browser.</li>
  <li><strong>Resist Fingerprinting on Desktop:</strong> Inside Firefox's dedicated TikTok Container, enable <strong>Enhanced Tracking Protection: Strict</strong> (or LibreWolf / Mullvad Browser with <code>privacy.resistFingerprinting</code>) to normalize canvas, timezone, and screen metrics, and wipe container cookies on exit when browsing logged out.</li>
  <li><strong>Opt Out of Personalized Ads &amp; Off-TikTok Activity:</strong> If you maintain a logged-in creator account, navigate to <strong>Settings and privacy &rarr; Ads &rarr; Ad personalization</strong> and toggle off <strong>Targeted ads</strong> and <strong>Ads off of TikTok</strong>, then tap <strong>Clear off-TikTok data</strong> to delete pixel attribution from external e-commerce apps.</li>
  <li><strong>Embedded TikTok Players &amp; <code>ttWid</code> / <code>web_id</code> Cookies:</strong> Just like embedded YouTube or Spotify players, third-party articles embedding TikTok video cards transmit <code>ttWid</code> and <code>msToken</code> cookies directly to ByteDance on page load—keep TikTok strictly inside a dedicated browser container so embedded widgets on news sites cannot correlate your reading habits.</li>
</ul>

<h2>6. TikTok Link-Privacy Verification Checklist</h2>
<ol>
  <li>Confirm <strong>Suggest your account to others &rarr; People who open or send links to you</strong> is toggled <strong>Off</strong>, and both Contact Sync and Facebook Friends Sync are disabled with synced contacts deleted.</li>
  <li>Paste a freshly copied TikTok share link into a notes app and verify that no <code>vm.tiktok.com</code> redirector or <code>?_t=</code> / <code>_r=</code> / <code>u_code=</code> parameters remain before sharing in chats.</li>
  <li>Verify uBlock Origin's <code>$removeparam</code> rules (desktop) or URLCheck (Android) strips TikTok tokens automatically on inbound clicks.</li>
  <li>Confirm TikTok mobile runs strictly inside a frozen Android Work Profile or browser container rather than your primary profile.</li>
  <li>Remember that downloading TikTok videos directly with TikTok's built-in Save button embeds watermark metadata and creator attribution tags; inspect saved media or browse via logged-out containers over a trusted VPN when auditing public trends.</li>
</ol>

<h2>Frequently Asked Questions</h2>
<h3>Why does TikTok show my profile when someone opens a link I shared?</h3>
<p>TikTok bakes your encrypted account ID into share shortlinks and query strings, and enables <em>Suggest your account to people who open or send links to you</em> by default. Turning that toggle off removes the recipient profile prompt.</p>

<h3>What do <code>_t=</code> and <code>_r=</code> in TikTok links track?</h3>
<p><code>_t=</code> stores the share session token/timestamp and <code>_r=1</code> flags a referral click, working alongside <code>u_code</code> and <code>sec_user_id</code> to map who shared a clip with whom off-platform.</p>

<h3>Can I watch TikTok links without installing the mobile app?</h3>
<p>Yes. Expand shortlinks, strip everything after <code>?</code> on canonical <code>tiktok.com/@user/video/ID</code> URLs, and load them inside a dedicated Firefox Container or privacy browser.</p>
"""
    },
    {
        "id": 433,
        "slug": "reddit-api-llm-licensing-content-control-profile-curating-guide",
        "title": "Controlling Your Reddit Footprint: Opting Out of Search Engine Indexing & Automated Scraper Bots (2026)",
        "metaTitle": "Reddit Privacy Control: Search Indexing, LLM Bots & Profile Curation",
        "metaDescription": "Remove your Reddit profile from Google search indexing, understand Reddit's LLM licensing opt-out limits, curate profile visibility, and overwrite history before deleting.",
        "metaKeywords": "reddit opt out search indexing, reddit llm training opt out, reddit profile curation hide posts, overwrite reddit history before delete, reddit scraper bot defense",
        "excerpt": "Reddit's AI data-licensing agreements with Google and OpenAI mean public subreddit posts fuel search snippets and LLM training with no native AI opt-out toggle. Learn how to de-index your user profile from Google, lock down ad telemetry, curate visible history, and overwrite old comments before account deletion.",
        "description": "Technical guide to controlling your Reddit footprint in 2026: search engine de-indexing, LLM licensing realities, profile curation limits, and history overwriting.",
        "publishedAt": "2026-12-02T01:30:00.000Z",
        "updatedAt": "2026-12-02T01:30:00.000Z",
        "category": {"name": "Social", "slug": "social"},
        "tags": ["Reddit", "Privacy", "AI Scraping", "OSINT", "Data Control"],
        "author": {"name": "Aditya Yogi", "slug": "aditya-yogi"},
        "altImage": "Reddit footprint control diagram showing search engine de-indexing, LLM licensing limits, profile curation, and Shreddit overwriting",
        "svg_badge": "REDDIT OPSEC 2026",
        "svg_title_1": "Reddit Footprint Control",
        "svg_title_2": "De-Indexing & Bot Defense",
        "svg_sub_1": "Block Google indexing of your u/profile, understand Reddit LLM licensing",
        "svg_sub_2": "limits, curate visible communities, and overwrite history cleanly.",
        "svg_cards": [
            {"title": "Search De-Index", "sub": "Hide u/Profile", "b1": "Show in search results -> Off", "b2": "Blocks u/handle on Google", "b3": "Subreddit threads stay public"},
            {"title": "LLM & Bot Limits", "sub": "No Native AI Toggle", "b1": "Google/OpenAI licensed feed", "b2": "robots.txt blocks others only", "b3": "Compartmentalize throwaways"},
            {"title": "Overwrite & Purge", "sub": "Deletion Trap Fix", "b1": "Deleting keeps comment text", "b2": "Overwrite text via Shreddit", "b3": "Rotate handles quarterly"},
        ],
        "diagram_title": "Reddit Exposure: Search Indexing, LLM Deals & Profile Curation",
        "diagram_subtitle": "Separating u/profile indexing from public subreddit feeds and proper comment overwriting",
        "diagram_steps": [
            {"title": "User Settings Lock", "line1": "Search indexing = Off", "line2": "Ad & outbound tracking = Off", "metric": "De-Indexes u/Profile"},
            {"title": "Profile Curation", "line1": "Hide Active Communities", "line2": "Limit overview visibility", "metric": "Harder Casual Stalk"},
            {"title": "Subreddit Reality", "line1": "Public threads still indexed", "line2": "Licensed to AI & Google", "metric": "Public Feed Caveat"},
            {"title": "Overwrite & Nuke", "line1": "Edit comments to noise", "line2": "Delete posts, then account", "metric": "No Residual PII"},
        ],
        "diagram_takeaway": "Deleting a Reddit account keeps comment text online; overwrite posts & kill search indexing.",
        "faq": [
            {
                "title": "Can I opt out of Reddit selling my posts to Google and OpenAI for LLM training?",
                "description": "No. Reddit provides no user-facing toggle to exclude public subreddit posts or comments from its commercial Data API and AI licensing deals. While Reddit's robots.txt restricts unauthorized third-party scrapers, licensed partners like Google and OpenAI receive access under Reddit's User Agreement—making compartmentalized throwaway accounts and periodic comment overwriting the only reliable defense."
            },
            {
                "title": "Does turning off 'Show up in search results' hide all my Reddit comments from Google?",
                "description": "No. Disabling 'Show up in search results' adds a noindex directive specifically to your profile page (reddit.com/user/YourHandle) so searching your username won't return your profile summary. However, individual posts and comments inside public subreddits remain crawlable and indexed under those subreddit URLs."
            },
            {
                "title": "Why does my comment text stay on Reddit after I delete my account?",
                "description": "Reddit's account deletion workflow unlinks your username (replacing it with u/[deleted]) but leaves every post and comment body intact permanently. To erase your words, you must overwrite and delete each comment and post individually—or run an automated tool like Shreddit/Power Delete Suite—before deleting the account."
            },
            {
                "title": "Does hiding 'Active in communities' prevent anyone from finding my subreddit history?",
                "description": "No. Turning off 'Active in communities' and using profile curation controls only hides the sidebar/overview summary on your profile page. Anyone can still search 'author:YourUsername' inside Reddit search or external archive mirrors to list your public comments."
            }
        ],
        "html": """
<p>Over the past decade, a single Reddit username accumulated years of candid medical questions, salary disclosures, city-specific recommendations, and niche hobby posts—often casually assumed to be semi-anonymous. Today, Reddit operates as one of the web's most heavily indexed human-corpus datasets: commercial AI licensing deals feed public posts into major LLMs, Google Search elevates Reddit threads across millions of queries, and OSINT stylometry tools trivially stitch together stray details across a user's comment timeline to unmask real identities.</p>

<p>Worse, Reddit offers <strong>no opt-out switch for AI training</strong>, and hitting <em>Delete Account</em> leaves every word you ever wrote sitting online forever under <code>u/[deleted]</code>. Controlling your Reddit footprint in 2026 requires understanding exact search-indexing boundaries, hardening ad and tracking settings, curating profile visibility, and overwriting historical posts before deletion.</p>

<h2>1. Opting Out of Profile Search Indexing &amp; Ad Telemetry</h2>
<p>First, lock down every native privacy control inside Reddit's settings menu (web desktop path <code>reddit.com/settings/privacy</code> or mobile <strong>Avatar &rarr; Settings &rarr; Account settings</strong>):</p>
<ol>
  <li><strong>Disable Profile Search Indexing:</strong> Toggle <strong>Show up in search results</strong> to <strong>Off</strong>. This injects <code>noindex</code> directives onto <code>reddit.com/user/YourHandle</code>, stopping Google, Bing, and DuckDuckGo from indexing your consolidated profile page directly when someone searches your handle.</li>
  <li><strong>Hide Online Status &amp; Followers:</strong> Set <strong>Allow people to follow you</strong> to <strong>Off</strong>, and toggle off your green Online Status indicator at the top of the profile drawer.</li>
  <li><strong>Purge Ad &amp; Outbound Click Tracking:</strong> Under <strong>Settings &rarr; Privacy &rarr; Ads personalization</strong>, turn off:
    <ul>
      <li><strong>Personalize ads on Reddit based on information from our partners</strong> (stops third-party data broker matching).</li>
      <li><strong>Personalize ads on Reddit based on your activity with our partners</strong>.</li>
      <li><strong>Personalize ads based on your outbound clicks</strong> (stops Reddit from logging which external links you tap).</li>
      <li><strong>Personalize recommendations based on your general location</strong> (reduces IP-derived city profiling).</li>
    </ul>
  </li>
  <li><strong>Disable Google / Apple SSO Linking:</strong> Disconnect Google or Apple Sign-In under <strong>Settings &rarr; Account</strong> and set a standalone password backed by an <a href="/apps/best-ephemeral-burner-email-alias-apps-simplelogin-addy-duckduckgo">isolated email alias</a> and TOTP 2FA.</li>
</ol>

<figure class="my-6">
  <img src="/posts/reddit-api-llm-licensing-content-control-profile-curating-guide-diagram.svg" alt="Reddit footprint control diagram showing search de-indexing, LLM licensing caveats, profile curation, and Shreddit overwriting" width="1200" height="460" />
  <figcaption>Reddit privacy architecture: blocking u/profile indexing and ad telemetry while using comment overwriting and throwaway compartmentalization against LLM crawlers.</figcaption>
</figure>

<h2>2. Reddit API, <code>robots.txt</code> &amp; LLM Licensing Reality</h2>
<p>Users frequently confuse Reddit's <code>robots.txt</code> crackdown with privacy protection. While Reddit aggressively blocks unauthorized AI startups, SEO scrapers, and third-party archive bots via strict <code>robots.txt</code> rules and rate-limited Data API pricing, Reddit simultaneously maintains paid licensing pipelines with major search and AI partners (including Google and OpenAI).</p>

<table>
  <thead>
    <tr>
      <th>Exposure Vector</th>
      <th>Blocked by Profile Privacy Settings?</th>
      <th>Blocked by Reddit robots.txt?</th>
      <th>Actual User Defense</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Google Search on <code>u/YourHandle</code></td>
      <td>Yes (<em>Show in search results = Off</em>)</td>
      <td>Allowed for profile-off users? Noindex used</td>
      <td>Turn off search indexing + rotate handles</td>
    </tr>
    <tr>
      <td>Google Search on Public Subreddit Posts</td>
      <td><strong>No</strong></td>
      <td>No (Google is a licensed partner)</td>
      <td>Never post PII in public threads; overwrite old posts</td>
    </tr>
    <tr>
      <td>Licensed LLM Training (Google / OpenAI)</td>
      <td><strong>No</strong> (No opt-out toggle exists)</td>
      <td>No (Direct Data API firehose)</td>
      <td>Use private/restricted subs or delete/overwrite</td>
    </tr>
    <tr>
      <td>Unauthorized Scrapers (CommonCrawl, etc.)</td>
      <td>No</td>
      <td>Yes (Technical crawler blocks)</td>
      <td>Expect residual mirrors; avoid reusable handles</td>
    </tr>
  </tbody>
</table>

<h2>3. Profile Curation Controls vs. Real Search Exposure</h2>
<p>Reddit offers <strong>Profile Curation</strong> controls allowing users to hide <em>Active in communities</em> from their profile sidebar and customize which subreddits or posts appear on their profile overview tab. While useful for deterring casual human stalkers who click your username during a debate, <strong>profile curation is cosmetic obscurity, not access control</strong>:</p>
<ul>
  <li>Anyone can still enter <code>author:YourUsername</code> in Reddit's native search bar (or Old Reddit search filters) to retrieve your unhidden comments inside public subreddits.</li>
  <li>Moderators of any subreddit you post or comment in can still inspect your recent site-wide activity across public communities for ban-evasion and spam checks.</li>
  <li>Third-party archive mirrors (such as Arctic Shift / PullPush snapshots taken prior to deletion) retain historical snapshots of public threads indefinitely.</li>
</ul>

<h2>4. The Account Deletion Trap: Overwrite Before Deleting</h2>
<p>Reddit's biggest privacy trap awaits users who click <em>Delete Account</em> assuming their past posts vanish. In fact, deleting a Reddit account only strips the username label (displaying <code>u/[deleted]</code>) while leaving every single comment paragraph, photo caption, and medical/relationship confession live on Reddit indefinitely—meaning friends or colleagues reading an old thread can still deduce who wrote it from context.</p>

<h3>Proper Overwrite-and-Purge Workflow</h3>
<ol>
  <li><strong>Export Your Archive First (Optional):</strong> Request your full GDPR/CCPA data export at <code>reddit.com/settings/data-request</code> if you want a local copy of saved links or private messages before wiping.</li>
  <li><strong>Overwrite Every Comment &amp; Post:</strong> Before deleting the account, run an open-source history scrubber (such as <strong>Shreddit</strong> via Reddit's API or browser-based <strong>Power Delete Suite</strong>) that edits every historical comment and text post into random gibberish or a uniform placeholder string, waits briefly for database replication, and then issues a <code>DELETE</code> call on each item. Follow our step-by-step walkthrough in the <a href="/social/reddit-anonymity-data-wiping-shreddit-privacy-guide">Reddit Shreddit history-wiping guide</a>.</li>
  <li><strong>Delete Private Messages &amp; Chats Manually:</strong> Note that Reddit chat threads remain visible to the other participant even after deletion; never share real names or emails inside Reddit Chat.</li>
  <li><strong>Then Delete the Account:</strong> Only after confirming your profile overview and <code>author:YourUsername</code> search return zero residual PII should you execute final account deletion.</li>
</ol>

<h2>5. Compartmentalized Throwaways &amp; Anti-Fingerprinting Hygiene</h2>
<p>For high-sensitivity topics (health, legal, whistleblowing, local city discussions), adopt strict <strong>compartmentalized account rotation</strong>:</p>
<ul>
  <li>Never post in your hometown subreddit, your profession's subreddit, and sensitive personal subreddits under the same handle. Cross-referencing three seemingly harmless facts (city + job title + hobby) narrows an individual down to a handful of people—a core topic in our <a href="/social/doxxing-osint-defense-checklist-social-media-username-hygiene">anti-doxxing OSINT checklist</a>.</li>
  <li>Never connect the same email address across multiple Reddit accounts, and avoid running Reddit's official mobile app for sensitive alts (which correlates device IDs, Wi-Fi BSSIDs, and advertising IDs across switched accounts, triggering shadowbans or identity linkage). Instead, browse inside an isolated <a href="/apps/best-privacy-browsers-android-fingerprint-protection">anti-fingerprinting browser</a> container.</li>
  <li>If you suspect an alt was quietly suppressed by automated anti-spam heuristics, test it using our <a href="/social/reddit-shadowban-detection-anti-fingerprinting-audit-guide">Reddit shadowban detection &amp; fingerprinting audit</a>.</li>
</ul>

<h2>6. Old Reddit, RSS Feeds &amp; Auditing Your Reddit Data Export</h2>
<p>Beyond privacy toggles, reducing how much client telemetry Reddit gathers while you read threads starts with changing how you access the site:</p>
<ul>
  <li><strong>Switch to <code>old.reddit.com</code> or Logged-Out RSS Feeds:</strong> Modern Reddit (<code>sh.reddit.com</code>) executes heavy React telemetry bundles tracking scroll depth, viewport hover dwell-time per post, and outbound link clicks even before you vote. Using <code>old.reddit.com</code> (via Settings &rarr; <em>Opt out of the redesign</em>) slashes client-side tracking scripts drastically—and appending <code>.rss</code> or <code>.json</code> to any subreddit URL lets you follow communities passively inside a local RSS reader without maintaining a logged-in Reddit cookie at all!</li>
  <li><strong>Inspect What Reddit Already Logs in Your Data Export:</strong> When you request your archive at <code>reddit.com/settings/data-request</code> (selecting GDPR or general request), inspect <code>ip_logs.csv</code>, <code>account_preferences.csv</code>, and <code>chat_messages.csv</code>. Reddit retains recent IP addresses, user-agent strings, and login timestamps for roughly 100 days (and registration IP indefinitely in security logs). If you previously logged in without a VPN on a pseudonymous handle, assume that historical IP link exists internally even if you enable a VPN today.</li>
  <li><strong>Understand Moderation Log Persistence:</strong> Even after you overwrite comments and delete your account, private subreddit AutoModerator logs, ban notes, and quoted replies from other users (<code>&gt; quote of your deleted comment</code>) are outside your delete API scope. Never rely on post-hoc deletion for secrets that must never become public—sanitize sensitive details before hitting Submit.</li>
  <li><strong>Logged-Out <code>loid</code> Tracking Cookies:</strong> Even when browsing Reddit without signing in, Reddit assigns a persistent logged-out identifier cookie (<code>loid</code> / <code>session_tracker</code>) to group your reading sessions and feed recommendations across days. Clear Reddit cookies on tab exit inside your dedicated Reddit browser container so logged-out reading sessions stay truly ephemeral and unlinked from previous visits.</li>
</ul>

<h2>7. Reddit Footprint Lockdown Checklist</h2>
<ol>
  <li>Confirm <strong>Show up in search results</strong> and <strong>Allow people to follow you</strong> are toggled <strong>Off</strong> at <code>reddit.com/settings/privacy</code>.</li>
  <li>Disable all four Ads Personalization switches (partner data, outbound clicks, general location recommendations).</li>
  <li>Overwrite old comments/posts with randomized text via Shreddit or Power Delete Suite <em>before</em> clicking Delete Account on retired handles.</li>
  <li>Isolate active alts across separate browser containers and email aliases so subreddit participation never cross-contaminates.</li>
  <li>Periodically inspect <code>reddit.com/account-activity</code> to confirm no unfamiliar IP sessions, third-party OAuth bots, or unauthorized API clients are polling your account history.</li>
  <li>For sensitive research queries on Google that surface Reddit threads, pair your privacy browser with a tracker-blocking search engine or append <code>site:reddit.com</code> inside a logged-out container so Reddit never sets cross-site cookies while you read public discussions.</li>
  <li>Also disable <strong>Settings &rarr; Account &rarr; Connected Accounts</strong> (Google, Apple, and third-party gaming integrations) and turn off <em>Allow personalized recommendations based on your activity</em> so Reddit cannot stitch browser cookies to mobile device identifiers.</li>
</ol>

<h2>Frequently Asked Questions</h2>
<h3>Can I stop Reddit from feeding my posts into AI models?</h3>
<p>No native toggle prevents Reddit from licensing public subreddit content to AI partners. Your only real protection is avoiding personal details in public threads, posting in private/gated communities, and periodically overwriting old history.</p>

<h3>Does disabling 'Show up in search results' erase my comments from Google?</h3>
<p>No. It only de-indexes your <code>reddit.com/user/handle</code> profile page. Comments inside public subreddits stay visible in search engines unless overwritten and deleted.</p>

<h3>Why must I overwrite comments before deleting a Reddit account?</h3>
<p>Because Reddit retains all post and comment text forever under <code>u/[deleted]</code> when you delete an account directly. Overwriting replaces the text on Reddit's live database prior to deletion.</p>
"""
    },
    {
        "id": 434,
        "slug": "signal-usernames-phone-number-privacy-pin-registration-lock",
        "title": "Signal Phone Number Privacy & Usernames: Zero-Exposure Messaging Without Sharing Your SIM Number (2026)",
        "metaTitle": "Signal Usernames & Phone Number Privacy: Zero-SIM Exposure (2026)",
        "metaDescription": "Hide your phone number completely on Signal using cryptographic Usernames, Nobody discovery locks, Intel SGX contact privacy, and Registration Lock PINs.",
        "metaKeywords": "signal usernames phone number privacy, hide phone number on signal, signal registration lock pin, signal who can find me nobody, signal zero exposure",
        "excerpt": "For years, Signal's biggest privacy flaw wasn't its encryption—it was exposing your real SIM number to anyone you chatted with. Now, Signal Usernames and 'Nobody' discovery locks let you connect with strangers via rotatable handles while keeping your phone number invisible even to people who already have it saved.",
        "description": "Deep technical guide to Signal's Phone Number Privacy, cryptographic Usernames, Private Contact Discovery (SGX), and Registration Lock PINs in 2026.",
        "publishedAt": "2026-12-02T02:30:00.000Z",
        "updatedAt": "2026-12-02T02:30:00.000Z",
        "category": {"name": "Social", "slug": "social"},
        "tags": ["Signal", "Privacy", "Usernames", "Cryptography", "Messaging"],
        "author": {"name": "Deepak Singh", "slug": "deepak-singh"},
        "altImage": "Signal phone number privacy and usernames diagram showing Nobody discovery locks, hashed username handles, and SVR2 Registration Lock",
        "svg_badge": "SIGNAL ZERO EXPOSURE",
        "svg_title_1": "Signal Phone Privacy",
        "svg_title_2": "Usernames & Reg Lock",
        "svg_sub_1": "Hide your SIM number from every Signal chat and block contact-book",
        "svg_sub_2": "discovery using rotatable Usernames and SGX-enforced Registration Lock.",
        "svg_cards": [
            {"title": "Number Visibility", "sub": "Two 'Nobody' Locks", "b1": "Who can see number: Nobody", "b2": "Find me by number: Nobody", "b3": "Hides Signal presence totally"},
            {"title": "Signal Usernames", "sub": "Rotatable Handles", "b1": "Hashed handle (name.01)", "b2": "No public global directory", "b3": "Rotate anytime without breaks"},
            {"title": "Registration Lock", "sub": "SIM-Swap Shield", "b1": "Signal PIN via SVR2 enclave", "b2": "7-day anti-hijack lockout", "b3": "Enable Sealed Sender Anyone"},
        ],
        "diagram_title": "Signal Zero-Exposure Stack: Usernames, SGX & Registration Lock",
        "diagram_subtitle": "Decoupling SIM numbers from Signal identities while preserving SIM-swap protection",
        "diagram_steps": [
            {"title": "Number Concealment", "line1": "See my number = Nobody", "line2": "Find by number = Nobody", "metric": "Zero SIM Discovery"},
            {"title": "Username Hash", "line1": "Create name.42 handle", "line2": "Stored as 96-bit Ristretto", "metric": "No Search Directory"},
            {"title": "QR / Link Handshake", "line1": "Share ephemeral URL or QR", "line2": "Chat shows display name only", "metric": "Phone Stays Hidden"},
            {"title": "PIN & Reg Lock", "line1": "SVR2 Intel SGX PIN vault", "line2": "7-day SIM hijack barrier", "metric": "Anti-Takeover Lock"},
        ],
        "diagram_takeaway": "Set BOTH 'Who can see' and 'Find me by number' to Nobody to hide your SIM from contact lists.",
        "faq": [
            {
                "title": "If I set Signal 'Who can find me by my number' to Nobody, can people who already have my number see me?",
                "description": "No! Unless you have already started a Signal conversation with them or they independently know your exact Signal Username, setting 'Who can find me by my number' to Nobody blocks even people who saved your phone number in their address book from seeing that you have a Signal account."
            },
            {
                "title": "Can strangers search a public directory to find my Signal Username?",
                "description": "No. Signal maintains zero searchable username directory. Signal stores usernames solely as zero-knowledge cryptographic hashes with mandatory numeric discriminators (such as alias.42). Someone can only message you if you explicitly give them your exact full username, QR code, or username link."
            },
            {
                "title": "What happens if I change or delete my Signal Username later?",
                "description": "Rotating or deleting your Signal Username immediately invalidates the old username, QR code, and link so new strangers can no longer reach you via the leaked handle—while all existing active 1-on-1 and group chats continue seamlessly without losing history."
            },
            {
                "title": "Do I still need a phone number to register Signal initially?",
                "description": "Yes, a valid phone number capable of receiving an SMS or voice verification call is still required at initial registration for anti-spam Sybil defense, though once configured with 'Nobody' visibility and Usernames, nobody you chat with ever sees that registration number."
            }
        ],
        "html": """
<p>Historically, Signal presented activists, journalists, marketplace buyers, and privacy-minded engineers with an uncomfortable contradiction: Signal offered the strongest end-to-end encryption and metadata blinding in consumer messaging, yet initiating a single chat forced you to hand over your real mobile phone number—a permanent government-KYC identifier vulnerable to OSINT lookup and carrier harassment.</p>

<p>Signal's <strong>Phone Number Privacy</strong> and <strong>Cryptographic Usernames</strong> resolve that flaw cleanly. Unlike Telegram (where "Nobody" phone visibility still defaults to allowing contacts to find your number), Signal lets you set <em>both</em> visibility and discovery to <strong>Nobody</strong>, connect exclusively via rotatable usernames, and lock down your registration number inside hardware enclaves using <strong>Registration Lock</strong>.</p>

<h2>1. Locking Down Phone Number Visibility AND Discovery ("Nobody")</h2>
<p>Once Signal updates on iOS, Android, or Desktop, open <strong>Settings &rarr; Privacy &rarr; Phone Number</strong>. You will find two critical controls that work together:</p>

<ol>
  <li><strong>Who can see my phone number:</strong> Change the default from <em>Everybody</em> (or <em>Everyone</em>) to <strong>Nobody</strong>. Note what happens in existing chats: once set to <em>Nobody</em>, your phone number disappears from profile details across all group chats and 1-on-1 threads—except for users who already possess your phone number saved inside their own phone's address book.</li>
  <li><strong>Who can find me by my number:</strong> Change this from <em>Everybody</em> to <strong>Nobody</strong>! This second setting is Signal's superpower:
    <ul>
      <li>When set to <em>Everybody</em>, anyone who saves your phone number in their address book can discover your Signal account via Private Contact Discovery and start a chat.</li>
      <li>When set to <strong>Nobody</strong>, even someone who has your phone number saved in their phone contacts sees <em>"This person is not on Signal"</em> (or cannot initiate a lookup by number) unless you explicitly share your Signal Username or message them first!</li>
    </ul>
  </li>
</ol>

<figure class="my-6">
  <img src="/posts/signal-usernames-phone-number-privacy-pin-registration-lock-diagram.svg" alt="Signal zero-exposure identity architecture combining Nobody discovery locks, hashed usernames, QR links, and SVR2 Registration Lock" width="1200" height="460" />
  <figcaption>Signal zero-exposure architecture: concealing your SIM via dual Nobody settings, connecting over hashed usernames, and guarding re-registration with SVR2 enclaves.</figcaption>
</figure>

<h3>How Private Contact Discovery Protects Your Address Book</h3>
<p>When Signal checks which contacts are registered (for users who allow discovery), Signal never uploads your plaintext address book. Clients communicate over remote-attested channels with <strong>Intel SGX (Software Guard Extensions)</strong> hardware enclaves performing oblivious cryptographic set intersections in encrypted RAM. Learn how Signal pairs this with group zero-knowledge proofs in our <a href="/social/signal-private-groups-sealed-sender-cryptography-guide">Signal Sealed Sender &amp; Private Groups v2 teardown</a>.</p>

<h2>2. How Signal Usernames Work Under the Hood</h2>
<p>A Signal Username is fundamentally different from an Instagram, X, or Telegram handle. It is <strong>not</strong> a public profile name displayed permanently in chats—it is solely a replaceable initiation credential.</p>

<ul>
  <li><strong>Mandatory Discriminator Digits:</strong> Every username appends two or more digits (for example, <code>alex_dev.42</code>), preventing common dictionary names from being guessed or squatted easily.</li>
  <li><strong>Cryptographic Hash Storage (Zero Directory):</strong> Signal's servers never store your plaintext username in a searchable table. Your client hashes the username via Argon2/Ristretto255 constructions into a zero-knowledge lookup token. There is no global search bar for usernames: an attacker cannot enumerate "all users named alex" or scrape Signal handles.</li>
  <li><strong>Display Name vs. Username Separation:</strong> Once someone adds you via <code>alex_dev.42</code>, your chat screen displays only your Signal <em>Profile Name</em> (e.g., "Alex"). Your username is never shown inside the chat header or group member list!</li>
</ul>

<h3>Creating, Rotating, or Revoking Your Username</h3>
<ol>
  <li>Open Signal &rarr; tap your profile avatar &rarr; tap your name/profile banner at the top &rarr; tap <strong>Username</strong>.</li>
  <li>Enter a pseudonymous handle (avoid reusing handles from Reddit, GitHub, or Discord; follow our <a href="/social/doxxing-osint-defense-checklist-social-media-username-hygiene">username OSINT hygiene rules</a>) and choose two digits, or let Signal assign numbers.</li>
  <li>Share your connection via the <strong>QR Code</strong> or <strong>Copy Link</strong> (<code>signal.me/#eu/...</code>) rather than pasting your phone number.</li>
  <li><strong>Instant Revocation After Public Exposure:</strong> If you drop your Signal username link in a public forum or marketplace and begin receiving spam, return to <strong>Profile &rarr; Username</strong> and tap <strong>Delete</strong> or change the trailing digits. All existing chats continue working uninterrupted, while the leaked username immediately returns "Not found" to new strangers.</li>
</ol>

<h2>3. Signal vs. Telegram vs. WhatsApp Phone Number Privacy</h2>
<table>
  <thead>
    <tr>
      <th>Privacy Dimension</th>
      <th>Signal (2026)</th>
      <th>Telegram</th>
      <th>WhatsApp</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Hide Number From Group Members</td>
      <td>Yes (Nobody)</td>
      <td>Yes (Nobody)</td>
      <td>No (Exposed to all group members)</td>
    </tr>
    <tr>
      <td>Block Discovery by Saved Phone Number</td>
      <td><strong>Yes (Nobody)</strong></td>
      <td>Partial (Min: My Contacts)</td>
      <td>No (Any address book match shows profile)</td>
    </tr>
    <tr>
      <td>Public Username Search Directory</td>
      <td>None (Zero-knowledge hash)</td>
      <td>Yes (Global @username search)</td>
      <td>Limited rollout (Meta directory)</td>
    </tr>
    <tr>
      <td>Default E2EE + Blinded Sender Metadata</td>
      <td>Yes (PQXDH + Sealed Sender)</td>
      <td>No (Cloud chats unencrypted E2EE)</td>
      <td>E2EE content; metadata logged</td>
    </tr>
  </tbody>
</table>

<h2>4. Signal PIN, SVR2 Enclaves &amp; Registration Lock</h2>
<p>Even with your phone number hidden from every Signal user, your mobile carrier remains a vulnerability: if an attacker executes a <a href="/how-to/sim-swap-scam-how-to-protect-your-phone-number-2026">SIM swap scam</a> against your telecom number, they could attempt to re-register Signal on a fresh phone. Turning on <strong>Registration Lock</strong> blocks that takeover cold.</p>

<ol>
  <li>Open Signal &rarr; <strong>Settings &rarr; Account</strong>.</li>
  <li>Ensure <strong>Signal PIN</strong> is enabled—choose an <strong>Alphanumeric PIN</strong> (stronger than 4 digits!) rather than a simple numeric code. Under Signal's <strong>SVR2 (Secure Value Recovery 2)</strong> architecture, your PIN protects your profile keys, contacts, and username inside rate-limited hardware enclaves that permanently wipe the encrypted blob after excessive wrong guesses.</li>
  <li>Toggle <strong>Registration Lock</strong> to <strong>On</strong>. Now, anyone trying to register your phone number on a new Signal install is rejected for 7 consecutive days of inactivity unless they enter your exact Signal PIN.</li>
</ol>

<h2>5. Three Companion Settings for Maximum OPSEC</h2>
<ul>
  <li><strong>Allow Sealed Sender From Anyone:</strong> Open <strong>Settings &rarr; Privacy &rarr; Advanced &rarr; Sealed Sender</strong> and enable <strong>Allow from anyone</strong> so even brand-new username connections arrive without revealing your sender identity to Signal's routing servers.</li>
  <li><strong>Always Relay Calls:</strong> If you take voice or video calls with untrusted strangers (like marketplace contacts or anonymous sources), go to <strong>Settings &rarr; Privacy &rarr; Advanced</strong> and enable <strong>Always relay calls</strong>. Like Telegram's P2P disable toggle, this forces VoIP packets through Signal's relay servers so the remote caller never sees your residential IP address.</li>
  <li><strong>Verify Safety Numbers Out-of-Band:</strong> For high-trust contacts, compare 60-digit Safety Numbers whenever keys rotate, as explained in our <a href="/social/signal-safety-numbers-cryptographic-identity-defense-guide">Signal Safety Numbers verification guide</a>.</li>
</ul>

<h2>6. Signal Desktop Local Storage, Link Previews &amp; Device Hygiene</h2>
<p>End-to-end encryption secures data in transit between phones, yet endpoint misconfigurations still expose messages locally or leak IP metadata:</p>
<ul>
  <li><strong>Signal Desktop Local Database Encryption Risks:</strong> Unlike mobile Signal protected by hardware-backed iOS Data Protection or Android Keystore, Signal Desktop stores your message database in SQLCipher while historically keeping the local database decryption key on disk (in <code>config.json</code> or OS credential stores like GNOME Keyring / macOS Keychain depending on platform). If a laptop is stolen while unlocked or without full-disk encryption, an attacker can read your entire Signal Desktop history. Always enable <strong>BitLocker</strong> (Windows), <strong>FileVault</strong> (macOS), or <strong>LUKS</strong> (Linux), lock your screen automatically, and periodically audit <strong>Settings &rarr; Linked Devices</strong> on your primary phone to unlink old laptops or iPads.</li>
  <li><strong>Disable Link Previews for Untrusted Threads:</strong> Under <strong>Settings &rarr; Chats</strong>, toggle <strong>Generate link previews</strong> to <strong>Off</strong> if you frequently receive URLs from unverified username contacts. While Signal routes link-preview requests through its own proxy relays rather than exposing your raw IP directly to arbitrary websites, disabling automatic previews prevents unintended outbound fetches entirely.</li>
  <li><strong>Enable Screen Lock, Screen Security &amp; Incognito Keyboard:</strong> Under <strong>Settings &rarr; Privacy</strong>, turn on <strong>Screen Lock</strong> (biometric/PIN timeout), <strong>Screen Security</strong> (blocks Android/iOS app-switcher thumbnails from caching chat previews in OS snapshots), and on Android enable <strong>Incognito Keyboard</strong> (signals Gboard/keyboard apps not to learn or cloud-sync words typed inside Signal).</li>
  <li><strong>Set Default Disappearing Messages:</strong> Under <strong>Settings &rarr; Privacy &rarr; Default timer for new chats</strong>, configure an automatic retention window (e.g., 1 day or 1 week) so compromised devices yield minimal historical chat logs.</li>
  <li><strong>Message Requests &amp; Call Links Isolation:</strong> When someone reaches out via your Signal Username for the first time, Signal routes the conversation through <strong>Message Requests</strong>—your profile photo and full details stay hidden until you explicitly tap <em>Accept</em> (or you can tap <em>Block</em> and rotate your username). Similarly, when using Signal <strong>Call Links</strong> for group voice meetings, turn on <em>Approve all members</em> before sharing the link publicly so uninvited trolls cannot join mid-call.</li>
</ul>

<h2>7. Quick Verification Checklist</h2>
<ol>
  <li>Confirm both <em>Who can see my phone number</em> and <em>Who can find me by my number</em> are set to <strong>Nobody</strong>.</li>
  <li>Verify your Signal Username uses a unique non-recycled handle and test sharing via QR code or link.</li>
  <li>Confirm <em>Registration Lock</em> is <strong>On</strong> with a strong alphanumeric Signal PIN saved in your password vault.</li>
  <li>Verify <em>Allow Sealed Sender from anyone</em> and <em>Always relay calls</em> (for untrusted contacts) are enabled under Privacy &rarr; Advanced.</li>
  <li>Check <strong>Settings &rarr; Data and Storage &rarr; Manage Storage</strong> periodically to purge auto-downloaded media attachments from public group chats, and configure <strong>Media auto-download</strong> to never download files automatically from unknown contacts so malformed media exploits cannot trigger client parsers without user interaction.</li>
</ol>

<h2>Frequently Asked Questions</h2>
<h3>Can someone who saved my phone number still find me on Signal if I set discovery to Nobody?</h3>
<p>No. Setting <em>Who can find me by my number</em> to <strong>Nobody</strong> blocks phone-number discovery even for people who already have your digits saved in their phone contacts.</p>

<h3>Is my Signal Username visible to people I'm already chatting with?</h3>
<p>No. Signal displays only your chosen Profile Name inside chats. Your username is solely an initiation token that can be rotated or deleted anytime without disrupting existing conversations.</p>

<h3>What does Registration Lock protect against?</h3>
<p>Registration Lock requires your Signal PIN before your phone number can be registered on a new device, blocking SIM-swap attackers for 7 days even if they intercept your SMS OTP.</p>
"""
    },
    {
        "id": 435,
        "slug": "youtube-shorts-creator-content-id-copyright-strike-defense-guide",
        "title": "YouTube Creator Account Defense: Protecting Channels from Session Cookie Hijacking & Fake Sponsorship PDFs (2026)",
        "metaTitle": "YouTube Creator Defense: Stop Session Hijacking & Fake Sponsor PDFs",
        "metaDescription": "Defend YouTube creator channels from fake sponsorship PDF/SCR infostealers, Chrome session cookie hijacking, Brand Account owner theft, and DMCA doxxing.",
        "metaKeywords": "youtube channel hijack session cookie, fake youtube sponsorship pdf malware, protect youtube creator account, youtube brand account permissions, youtube dmca counter notice privacy",
        "excerpt": "Hardware 2FA keys will NOT save your YouTube channel if a fake brand-sponsor NDA PDF drops an infostealer that copies your Chrome session cookies. Lock down creator infrastructure using Brand Account role isolation, Device Bound Session Credentials, sandboxed attachment triage, and Content ID privacy defenses.",
        "description": "Creator operational security architecture for YouTube in 2026: defending against sponsorship infostealers, session cookie replay, Brand Account owner isolation, and DMCA counter-notice PII leaks.",
        "publishedAt": "2026-12-02T03:30:00.000Z",
        "updatedAt": "2026-12-02T03:30:00.000Z",
        "category": {"name": "Social", "slug": "social"},
        "tags": ["YouTube", "Creator Security", "Session Hijacking", "Infostealers", "Copyright"],
        "author": {"name": "Aditya Yogi", "slug": "aditya-yogi"},
        "altImage": "YouTube creator security diagram showing fake sponsorship infostealer attack flow, cookie hijacking defense, and Brand Account owner isolation",
        "svg_badge": "CREATOR CHANNEL OPSEC",
        "svg_title_1": "YouTube Creator Defense",
        "svg_title_2": "Cookie Theft & Sponsor Traps",
        "svg_sub_1": "Stop fake sponsorship PDF/EXE infostealers from bypassing FIDO2 2FA via",
        "svg_sub_2": "session cookie theft, and isolate Brand Account Owners and DMCA PII.",
        "svg_cards": [
            {"title": "Sponsor Malware", "sub": "2FA Bypass Vector", "b1": "Trojanized PDF/SCR briefs", "b2": "Lumma/RedLine steals cookies", "b3": "Replays SID/SAPISID session"},
            {"title": "Owner Isolation", "sub": "Brand Role Split", "b1": "Daily work on Manager role", "b2": "Owner on air-gapped profile", "b3": "YubiKey + Enhanced SafeBrowsing"},
            {"title": "Copyright OPSEC", "sub": "DMCA & Content ID", "b1": "Counter-notice exposes PII", "b2": "Use attorney/agent for DMCA", "b3": "Triage Shorts reuse & trims"},
        ],
        "diagram_title": "YouTube Channel Hijack Chain vs. Zero-Trust Creator Architecture",
        "diagram_subtitle": "How fake sponsor payloads bypass 2FA via cookies and how Brand Account isolation stops it",
        "diagram_steps": [
            {"title": "Phish Sponsor Mail", "line1": "Password-protected ZIP/PDF", "line2": "Sent to public channel email", "metric": "Evades Mail AV"},
            {"title": "Cookie Extraction", "line1": "Infostealer dumps Chrome DB", "line2": "Copies SID / SAPISID tokens", "metric": "Bypasses FIDO2 2FA"},
            {"title": "Brand Role Split", "line1": "Daily PC uses Manager only", "line2": "Primary Owner never logs in", "metric": "Zero Transfer Power"},
            {"title": "Safe Triage + DBSC", "line1": "Open deals in VM / Browser", "line2": "Hardware-bound session keys", "metric": "Hijack Neutralized"},
        ],
        "diagram_takeaway": "Never keep Primary Owner rights on the same PC where you open sponsor emails & files.",
        "faq": [
            {
                "title": "How do hackers hijack YouTube channels that have YubiKey or Authenticator 2FA enabled?",
                "description": "They bypass 2FA completely using session cookie hijacking. Attackers send a convincing sponsorship email containing a password-protected archive or disguised executable ('NDA_Contract.pdf.exe' or trojanized screensaver/installer). When opened, an infostealer reads Chrome's active Google session cookies (SID, HSID, SAPISID) and replays them on an attacker machine—entering YouTube Studio already authenticated without triggering a password or 2FA prompt."
            },
            {
                "title": "How does separating YouTube Brand Account roles stop total channel theft?",
                "description": "Move your channel onto a Brand Account or Studio Permissions structure where your daily editing/uploading Google Account holds only 'Manager' or 'Editor' permissions—not 'Primary Owner'. Keep the 'Primary Owner' Google Account locked on a separate hardware-key-protected device or clean OS profile that never opens sponsor emails or downloads attachments. Even if your daily PC is infected, a Manager cannot transfer channel ownership or delete the Primary Owner."
            },
            {
                "title": "Why should creators be careful when filing a YouTube DMCA counter-notification?",
                "description": "Under US copyright law (17 U.S.C. 512(g)), filing a DMCA counter-notification legally requires YouTube to forward your full legal name, physical mailing address, phone number, and email directly to the claimant. Fraudulent strike-extortionists sometimes file bogus copyright strikes purely to harvest a creator's home address—meaning creators should route counter-notices through an attorney or authorized agent where possible."
            },
            {
                "title": "What should I do in the first 15 minutes if my YouTube channel starts streaming crypto scams?",
                "description": "Immediately disconnect the infected PC from Wi-Fi/Ethernet, use a clean phone or secondary device to sign into Google Account -> Security -> Manage all devices and sign out all unknown sessions, change your Google password, revoke third-party apps, and contact @TeamYouTube on X plus Creator Support to freeze the channel hijacking restoration ticket before Google's automated abuse systems terminate the channel permanently."
            }
        ],
        "html": """
<p>Every week, mid-sized and million-subscriber YouTube channels vanish overnight—replaced by rebranded crypto-giveaway livestreams before Google's automated trust-and-safety classifiers terminate the channel for spam. Nearly every victim asks the same bewildered question: <em>"I had a strong password and hardware two-factor authentication enabled. How did they get in without triggering a single 2FA alert?"</em></p>

<p>The answer is <strong>Session Cookie Hijacking via Fake Sponsorship Payloads</strong>. Attackers no longer bother guessing passwords or phish-proxying FIDO2 tokens; instead, they trick creators into opening trojanized "media kits" or "NDA contracts" that steal Chrome's active authentication cookies directly from disk. Protecting a creator business in 2026 requires isolating channel ownership roles, quarantining sponsorship triage, enabling Chrome session-binding protections, and understanding privacy traps inside YouTube Content ID and DMCA disputes.</p>

<h2>1. Anatomy of the Fake Sponsorship Infostealer Attack</h2>
<p>The attack sequence exploits the exact workflow every creator relies on to pay bills:</p>
<ol>
  <li><strong>Reconnaissance via Channel "About" Email:</strong> Scammers scrape the public business-inquiry email listed on your YouTube channel (which should <em>never</em> be your channel's login Gmail!).</li>
  <li><strong>High-Trust Brand Spoofing:</strong> You receive an urgent offer from a legitimate sponsor—often impersonating a VPN, editing software vendor, game studio, or hardware brand using lookalike domains (e.g., <code>partners@nord-media-portal.com</code>) or compromised PR agency mailboxes.</li>
  <li><strong>The Trojanized Deliverable:</strong> Instead of pasting terms into the email body, the attacker sends a Google Drive, Mega, or Dropbox link to a password-protected <code>.zip</code> or <code>.rar</code> file ("to protect confidential launch assets"—and deliberately bypassing Gmail's automated antivirus scanner!). Inside sits a disguised binary: <code>Contract_2026.pdf.scr</code>, a bloated 600MB <code>Beta_Installer.exe</code>, or an LNK shortcut hidden alongside real PDFs.</li>
  <li><strong>2FA-Bypass Cookie Replay:</strong> Executing the payload runs a lightweight infostealer (such as Lumma, Vidar, or RedLine) for ~5 seconds. It extracts Chrome/Edge's SQLite <code>Cookies</code> database and Windows DPAPI master key, exfiltrating your active Google <code>SID</code>, <code>HSID</code>, and <code>SAPISID</code> tokens. The attacker imports those cookies into an anti-detect browser, opens <code>studio.youtube.com</code>, bypasses your hardware YubiKey entirely, demotes managers, and hijacks the channel.</li>
</ol>

<figure class="my-6">
  <img src="/posts/youtube-shorts-creator-content-id-copyright-strike-defense-guide-diagram.svg" alt="YouTube creator channel hijack chain showing fake sponsorship payload, cookie theft bypassing 2FA, and Brand Account owner isolation" width="1200" height="460" />
  <figcaption>Creator hijack defense: isolating Primary Owner authority away from daily editing workstations while quarantining sponsorship attachments.</figcaption>
</figure>

<h2>2. Brand Account Role Separation: The Single Strongest Defense</h2>
<p>A single Google Account acting simultaneously as your personal Gmail, browser sync profile, business-inquiry inbox, and YouTube Channel Primary Owner is a catastrophic single point of failure. Implement strict <strong>Zero-Trust Role Separation</strong> via Brand Accounts or YouTube Studio Permissions:</p>

<table>
  <thead>
    <tr>
      <th>Account / Role</th>
      <th>Suggested Privileges</th>
      <th>Where It Logs In</th>
      <th>What It Can &amp; Cannot Do</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Account A: Primary Owner</strong></td>
      <td>Primary Owner (Brand Account)</td>
      <td>Dedicated clean browser/OS or locked phone; FIDO2 keys</td>
      <td>Never opens emails, never downloads files; sole power to add/remove Owners</td>
    </tr>
    <tr>
      <td><strong>Account B: Daily Studio Manager</strong></td>
      <td>Manager (Brand Account / Studio)</td>
      <td>Daily editing PC / Chrome profile</td>
      <td>Uploads videos, manages Shorts/comments, edits descriptions; <strong>cannot</strong> transfer ownership</td>
    </tr>
    <tr>
      <td><strong>Account C: Public Business Inbox</strong></td>
      <td>Zero YouTube Studio Access</td>
      <td>Separate email client / hardened browser</td>
      <td>Listed on YouTube "About" page; absorbs all sponsor phishing &amp; spam</td>
    </tr>
  </tbody>
</table>

<h3>How to Deploy Role Separation Today</h3>
<ol>
  <li>Check whether your channel sits on a Brand Account via <code>youtube.com/account</code> (if not, Google lets personal channels migrate cleanly into a Brand Account under <strong>Settings &rarr; Advanced settings &rarr; Move channel to a Brand Account</strong>).</li>
  <li>Create a fresh, unlinked Google Account for <strong>Primary Ownership</strong>—never share its email publicly anywhere—and lock it behind two hardware FIDO2 keys (<a href="/social/social-media-2fa-lockdown-hardware-security-keys-totp-guide">Google Advanced Protection Program</a> is ideal here).</li>
  <li>Invite that vault account as an Owner, wait the mandatory 7-day cooling period enforced by YouTube against rapid ownership flips, promote it to <strong>Primary Owner</strong>, and downgrade your daily workstation's Google Account to <strong>Manager</strong>.</li>
  <li>Sign the Primary Owner account completely out of your Windows/macOS editing workstation. Now, even if an infostealer steals every cookie on your editing PC, the attacker holds Manager scope only and cannot evict the Primary Owner or rename/transfer the channel permanently.</li>
</ol>

<h2>3. Quarantine Sponsorship Attachments &amp; Enable Cookie Protections</h2>
<ul>
  <li><strong>Never Open Sponsor ZIPs or "Review Software" on Your Editing PC:</strong> Genuine brands send Google Docs, DocuSign links, or plain PDFs—never password-protected executables or "creator beta builds." Triage unfamiliar attachments inside a disposable virtual machine (Windows Sandbox / VirtualBox), an online document viewer like Google Drive preview, or convert suspicious PDFs safely into flat pixels using tools like Dangerzone. Verify unknown files first using our <a href="/how-to/how-to-verify-sha256-checksum-windows-mac-linux-before-installing">SHA-256 verification habits</a> and never disable Windows Defender / SmartScreen on request.</li>
  <li><strong>Enable Chrome Enhanced Safe Browsing &amp; DBSC:</strong> In Chrome settings (<code>chrome://settings/security</code>), switch Safe Browsing to <strong>Enhanced protection</strong>. Google actively rolls out <strong>Device Bound Session Credentials (DBSC)</strong> on modern Chrome/Windows TPM hardware, binding Google authentication cookies to a non-exportable TPM cryptographic key so raw SQLite cookie theft becomes useless on another machine.</li>
  <li><strong>Isolate Your Channel Cookies:</strong> Review our broader <a href="/social/youtube-ad-tracking-brand-accounts-sponsor-privacy-isolation">YouTube account isolation guide</a> and <a href="/how-to/google-account-security-checklist-2026">Google Account security checklist</a> for device-session audits.</li>
</ul>

<h2>4. YouTube Shorts, Content ID Claims &amp; Copyright Strike Privacy Traps</h2>
<p>Beyond malware, creators face aggressive copyright abuse and privacy leaks around Shorts and Content ID:</p>
<ul>
  <li><strong>Content ID Claim vs. Copyright Strike:</strong> A Content ID match (common when Shorts audio snippets or background tracks trigger automated matching) routes ad revenue or blocks regions without penalizing your channel standing—resolve these using YouTube Studio's non-destructive <strong>Trim out segment</strong>, <strong>Replace song</strong>, or <strong>Mute song</strong> tools rather than rushing into risky disputes. A formal <strong>DMCA Copyright Strike</strong>, however, threatens channel termination after three active strikes within 90 days.</li>
  <li><strong>The DMCA Counter-Notification Doxxing Trap:</strong> Scammers sometimes file fraudulent manual copyright takedowns against creators purely to trigger a counter-notification—because filing a counter-notification under 17 U.S.C. &sect;512(g) forces YouTube to hand the claimant your <strong>full legal name, residential mailing address, email, and phone number</strong>! If you receive a suspicious or extortion-linked strike, never submit your home address casually; use a registered legal representative, attorney, or corporate PO Box/registered agent where legally permitted.</li>
  <li><strong>Shorts Remixing &amp; Attribution Controls:</strong> Inside YouTube Studio &rarr; video details &rarr; <strong>Shorts remixing</strong>, select <em>Allow only audio remixing</em> or <em>Don't allow remixing</em> on original footage if re-uploaders routinely steal and re-monetize your clips without permission, and monitor automated matches under Studio's <strong>Copyright</strong> tab.</li>
</ul>

<h2>5. Golden-Hour Recovery Protocol If Hijacked</h2>
<p>If your channel begins uploading unlisted/public scam streams or loses Brand Account access: immediately unplug the compromised workstation from the internet (to halt persistence), sign out all devices from a clean mobile phone via <code>myaccount.google.com/device-activity</code>, change passwords, screenshot your Channel ID (<code>UC...</code> string) and recent upload URLs, and tweet/DM <code>@TeamYouTube</code> on X immediately to initiate the Creator Hijacking escalation workflow while running a full clean OS reinstall on the infected PC.</p>

<h2>6. Securing AdSense Payouts, Freelance Editors &amp; Studio API Tokens</h2>
<p>Creator security gaps also surface around revenue pipelines and collaboration workflows:</p>
<ul>
  <li><strong>Isolate Your Google AdSense Administrator Account:</strong> Never tie your channel's AdSense payout profile exclusively to a daily editing workstation. Ensure AdSense administrator privileges belong to your hardware-key-protected Primary Owner Google Account, and enable payment-change email alerts so no hijacker or rogue team member can quietly redirect monthly AdSense wire transfers to an attacker bank account.</li>
  <li><strong>Granular Studio Roles for Freelance Editors &amp; Thumbnail Designers:</strong> Never share your Google password or assign <em>Manager</em> access to third-party video editors, agencies, or SEO consultants! Inside <strong>YouTube Studio &rarr; Settings &rarr; Permissions</strong>, assign freelancers strictly <strong>Editor (Limited)</strong> (can upload and edit video metadata, cannot view revenue or export channel data) or <strong>Subtitle Editor</strong>, and immediately revoke access when a contract concludes.</li>
  <li><strong>Audit Connected Third-Party Analytics Extensions:</strong> Creators routinely authorize VidIQ, TubeBuddy, Streamlabs, or sponsorship marketplaces via Google OAuth scopes (<code>youtube.force-ssl</code>). Review <code>myaccount.google.com/permissions</code> quarterly and revoke stale OAuth grants so a breach at a third-party SaaS vendor cannot silently modify video descriptions to drop phishing links under your pinned comments.</li>
  <li><strong>Maintain an Offline Channel Ownership Dossier:</strong> Record your exact <code>UC...</code> Channel ID, Brand Account numeric ID, AdSense Publisher ID (<code>pub-...</code>), original creation date, and recent video IDs in an encrypted offline vault—YouTube Hijacking Support requires these identifiers to verify legitimate channel provenance rapidly if an attacker scrubs your branding during a takeover.</li>
</ul>

<h3>Creator Defense Verification Checklist</h3>
<ol>
  <li>Confirm your channel's <strong>Primary Owner</strong> resides on an isolated Google Account locked behind 2+ FIDO2 hardware keys, while your daily PC uses <strong>Manager</strong> only.</li>
  <li>Confirm your public YouTube "About" business email is completely separate from your Google login email.</li>
  <li>Enable Chrome <strong>Enhanced Safe Browsing</strong> and open unfamiliar sponsor files only inside a sandboxed VM or Google Drive preview.</li>
  <li>Audit <code>youtube.com/account</code> &rarr; <strong>Permissions</strong> and Google Account third-party OAuth tokens quarterly to ensure former editors, agency dashboards, or legacy Chrome extensions cannot push unauthorized metadata updates or pinned scam comments onto high-traffic Shorts.</li>
</ol>

<h2>Frequently Asked Questions</h2>
<h3>How do hackers bypass hardware 2FA keys on YouTube creator accounts?</h3>
<p>They drop infostealer malware disguised as sponsorship NDAs or beta installers to copy active Chrome/Edge session cookies from disk, replaying an already-authenticated session without triggering password or 2FA prompts.</p>

<h3>Why does moving Primary Owner to a separate Google Account stop channel theft?</h3>
<p>A Manager role on a Brand Account can upload and edit videos on your daily workstation, yet lacks permission to remove the Primary Owner or transfer the channel—neutralizing the impact of cookie theft on your editing PC.</p>

<h3>Does filing a YouTube DMCA counter-notification reveal my home address?</h3>
<p>Yes. YouTube forwards the full contact block from your counter-notification (name, address, phone, email) to the copyright claimant. Creators concerned about doxxing should file through an authorized attorney or legal agent.</p>
"""
    },
    {
        "id": 436,
        "slug": "facebook-marketplace-scams-upi-qr-verification-safety-audit",
        "title": "Social Marketplace Scam Anatomy: Recognizing Fake Buyer QR Codes, Escrow Spoofs & Account Cloning (2026)",
        "metaTitle": "Social Marketplace Scams: Fake UPI QR Codes & Escrow Spoofs (2026)",
        "metaDescription": "Stop Facebook Marketplace, Instagram shop, and OLX scams: spot 'receive money' UPI QR traps, fake courier escrow links, 6-digit OTP hijacks, and cloned profiles.",
        "metaKeywords": "facebook marketplace upi qr scam, fake buyer qr code scam india, social marketplace escrow spoof, olx army officer qr scam, 1930 cybercrime marketplace fraud",
        "excerpt": "Scanning a buyer's QR code or entering your UPI PIN can NEVER deposit money into your bank account—yet fake UPI payment requests, spoofed courier escrow pages, and 6-digit verification hijacks remain the fastest-growing social commerce frauds. Audit every marketplace scam script and lock down payment hygiene.",
        "description": "Forensic breakdown of Facebook Marketplace and social commerce scams in 2026: UPI QR debit traps, courier escrow phishing, OTP hijacks, and profile cloning.",
        "publishedAt": "2026-12-02T04:30:00.000Z",
        "updatedAt": "2026-12-02T04:30:00.000Z",
        "category": {"name": "Social", "slug": "social"},
        "tags": ["Scam Defense", "Facebook Marketplace", "UPI Security", "Fraud", "India"],
        "author": {"name": "Aditya Yogi", "slug": "aditya-yogi"},
        "altImage": "Social marketplace scam anatomy diagram detailing fake UPI QR debit traps, spoofed escrow links, OTP hijacks, and profile cloning",
        "svg_badge": "MARKETPLACE SCAM AUDIT",
        "svg_title_1": "Marketplace Scam Anatomy",
        "svg_title_2": "Fake QR, Escrow & Cloning",
        "svg_sub_1": "Dissecting 'receive money' UPI QR debit traps, courier escrow phishing,",
        "svg_sub_2": "6-digit OTP hijacks, and cloned seller profiles on Facebook and Instagram.",
        "svg_cards": [
            {"title": "UPI QR Debit Trap", "sub": "PIN Only Pays Out", "b1": "Receiving NEVER needs PIN", "b2": "Dynamic QR debits scanner", "b3": "Verify bank SMS, not screen"},
            {"title": "Escrow & Courier", "sub": "Phishing Checkouts", "b1": "Fake IndiaPost/Meta links", "b2": "Advance insurance fee trick", "b3": "Never enter card/OTP off-app"},
            {"title": "Account & ID Theft", "sub": "Cloning & OTP Scam", "b1": "'Send 6-digit code' = hijack", "b2": "Never send Aadhaar selfies", "b3": "Report fast via 1930 helpline"},
        ],
        "diagram_title": "Social Marketplace Fraud Kill-Chain vs. Verification Checkpoints",
        "diagram_subtitle": "Spotting urgency hooks across UPI QR payloads, fake couriers & cloned seller profiles",
        "diagram_steps": [
            {"title": "Urgency Hook", "line1": "Full-price no-haggle buyer", "line2": "Moves chat to WhatsApp fast", "metric": "High-Urgency Script"},
            {"title": "Payload Delivery", "line1": "UPI QR / Collect / Fake link", "line2": "'₹1 test + enter PIN to get'", "metric": "Debit Intent Hidden"},
            {"title": "Protocol Check", "line1": "PIN only authorizes DEBITS", "line2": "Inspect upi://pay & domain", "metric": "Zero-Pin Receive Rule"},
            {"title": "Safe Settlement", "line1": "In-person cash or raw VPA", "line2": "Confirm real bank SMS credit", "metric": "Verified Balance"},
        ],
        "diagram_takeaway": "Entering a UPI PIN or scanning a payment QR NEVER credits money—it only authorizes debits.",
        "faq": [
            {
                "title": "Do I ever need to scan a QR code or enter my UPI PIN to receive money from a buyer?",
                "description": "No, never. Under NPCI's Unified Payments Interface (UPI) protocol, receiving money is strictly passive: you only share your own UPI ID (VPA) or your own static Receive QR code. Scanning someone else's QR code or entering your 4/6-digit UPI PIN exclusively authorizes an outgoing debit from your bank account."
            },
            {
                "title": "Why does a Facebook Marketplace buyer ask me for a 6-digit verification code?",
                "description": "They are trying to hijack your Google Voice, WhatsApp, or Facebook account. The scammer enters your phone number into a login or Google Voice signup screen and tricks you into reading back the SMS OTP under the excuse of 'verifying you are a real seller.'"
            },
            {
                "title": "How do scammers fake 'Army Officer' or courier pickup screenshots?",
                "description": "Scammers send stolen uniformed ID cards or edited payment-app screenshots showing 'Pending ₹15,000 Transfer' and claim you must send a refundable ₹2,000 verification deposit or scan a merchant QR to unlock the funds. Both the ID card (usually stolen from an earlier victim) and the payment screen are fabricated."
            },
            {
                "title": "What should I do immediately if I scanned a scammer's UPI QR code and lost money?",
                "description": "Dial India's National Cybercrime Helpline 1930 immediately (within the first 1–2 hours 'Golden Hour') and file at cybercrime.gov.in with the UTR transaction reference ID, scammer VPA, and chat screenshots so banks can lien-mark and freeze the recipient mule account before cash-out."
            }
        ],
        "html": """
<p>List a used laptop, bike, or sofa on Facebook Marketplace, OLX, or an Instagram thrift page, and within five minutes an unusually eager buyer messages: <em>"No need to negotiate, I will pay full price right now—just scan this QR code to receive the advance."</em> Within sixty seconds of entering a UPI PIN, thousands of rupees drain out of the seller's bank account instead of arriving.</p>

<p>Social marketplace fraud works because scammers exploit UI illiteracy and social urgency rather than technical bugs. Understanding the exact protocol mechanics behind <strong>UPI QR debit traps</strong>, <strong>fake courier escrow links</strong>, <strong>6-digit OTP hijacks</strong>, and <strong>Aadhaar KYC cloning</strong> makes every variation trivial to spot before a rupee leaves your account.</p>

<h2>1. Anatomy of the "Receive Money" UPI QR &amp; Collect Request Scam</h2>
<p>In India's UPI ecosystem (regulated by NPCI), millions of users conflate <em>sending</em> and <em>receiving</em> workflows because scam callers rush them over a live WhatsApp voice call while manipulating app screens. Look closely at the actual protocol design:</p>

<ul>
  <li><strong>What a Payment QR Code Actually Contains:</strong> A QR code sent to you by a buyer encodes a URI string formatted as <code>upi://pay?pa=scammer@okaxis&amp;pn=Merchant&amp;am=15000&amp;cu=INR</code>. Notice the verb: <code>upi://pay</code>. Scanning it tells your GPay, PhonePe, or Paytm app to <strong>pay</strong> <code>am=15000</code> <em>to</em> <code>pa=scammer@okaxis</code>! Scammers frequently disguise the merchant name (<code>pn=</code>) as <em>"Paytm Receive Credit"</em>, <em>"Refund Claim"</em>, or <em>"Account Verify"</em> so rushed victims misread the screen.</li>
  <li><strong>The ₹1 "Confidence Test" Trap:</strong> To manufacture trust, the fraudster first sends you ₹1 or ₹10 normally using your phone number or VPA. Once you see ₹1 credited, they send a ₹15,000 <strong>Collect Request</strong> or QR code claiming, <em>"My business account requires you to tap Accept and enter your PIN to release ₹15,000 into your bank."</em></li>
  <li><strong>The Immutable NPCI Protocol Rule:</strong> <strong>Entering your UPI PIN NEVER credits money to your account.</strong> Receiving money requires zero interaction, zero QR scanning, and zero PIN entry—just like receiving an NEFT or IMPS wire transfer.</li>
</ul>

<figure class="my-6">
  <img src="/posts/facebook-marketplace-scams-upi-qr-verification-safety-audit-diagram.svg" alt="Social marketplace scam anatomy showing UPI QR debit traps, fake courier escrow links, and safe settlement checkpoints" width="1200" height="460" />
  <figcaption>Social marketplace fraud kill-chain: spotting urgency hooks, decoding hidden upi://pay QR debits, and enforcing zero-PIN payment verification.</figcaption>
</figure>

<h2>2. Fake Courier Escrow, Shipping Insurance &amp; Meta Checkout Spoofs</h2>
<p>When scammers realize a seller understands UPI QR traps, they pivot to fake escrow and logistics phishing:</p>
<ol>
  <li><strong>Move Off-Platform Immediately:</strong> The scammer pushes the conversation off Facebook Messenger onto WhatsApp or Telegram so Meta's automated link-blocking and fraud warnings no longer trigger.</li>
  <li><strong>Spoofed Courier Portals:</strong> They claim a pickup agent from Delhivery, Blue Dart, India Post, or "Facebook Express Courier" is ready—and send a phishing link (<code>indiapost-verify-pay[.]top</code> or cloned Razorpay/Meta Pay checkouts) saying the buyer already paid into escrow and you must enter your debit card details, CVV, or UPI PIN to "claim the buyer's deposit."</li>
  <li><strong>Advance-Fee "Refundable Insurance":</strong> On high-value listings, attackers pretend to be an army officer, doctor, or relocating expat, demanding a ₹2,000 "gate pass fee" or "courier insurance deposit" that will supposedly be refunded alongside the item price.</li>
</ol>

<h2>3. Marketplace Scam Taxonomy &amp; Instant Red Flags</h2>
<table>
  <thead>
    <tr>
      <th>Scam Pattern</th>
      <th>Typical Excuse Used</th>
      <th>Technical Mechanism</th>
      <th>Hard Verification Rule</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Fake Buyer UPI QR / Collect</td>
      <td>"Business account needs PIN to credit you"</td>
      <td><code>upi://pay</code> QR or Collect debit request</td>
      <td>PIN = Debit ONLY. Never enter PIN to receive.</td>
    </tr>
    <tr>
      <td>Fake Courier / Escrow Link</td>
      <td>"Courier agent will pay once you verify card"</td>
      <td>Phishing webpage harvesting card/CVV/OTP</td>
      <td>Ignore off-app checkout links; cash or in-person UPI</td>
    </tr>
    <tr>
      <td>6-Digit OTP "Seller Check"</td>
      <td>"Read me the SMS code so I know you're real"</td>
      <td>Google Voice / WhatsApp / FB account hijack</td>
      <td>Never share any SMS OTP with any buyer/seller</td>
    </tr>
    <tr>
      <td>Profile Cloning &amp; ID Theft</td>
      <td>"Send Aadhaar/PAN selfie to prove trust"</td>
      <td>Harvests victim IDs to scam next buyer</td>
      <td>Never send Aadhaar/ID photos on Marketplace</td>
    </tr>
  </tbody>
</table>

<h2>4. Account Cloning, Stolen Aadhaar KYC &amp; OTP Takeover Defenses</h2>
<p>Two secondary scams use Marketplace listings to steal <em>identities</em> rather than immediate cash:</p>
<ul>
  <li><strong>The 6-Digit Verification Code Hijack:</strong> A buyer claims, <em>"There are too many fake sellers on Marketplace—I'm sending a 6-digit verification code to your phone, text it back to prove you're genuine."</em> In reality, they just triggered a WhatsApp, Facebook, or Google Voice registration OTP to your mobile number. Sharing that code hands them your account! Lock down WhatsApp with a <a href="/social/whatsapp-passkeys-encrypted-cloud-backups-64-digit-key-guide">passkey and 6-digit Two-Step Verification PIN</a> so OTP social engineering fails.</li>
  <li><strong>Stolen-ID Impersonation ("Army / Police ID" Trick):</strong> Scammers regularly request photos of a seller's Aadhaar card, PAN card, or driver's license to "build confidence" before shipping—then turn around and send <em>your</em> Aadhaar photo to their next victim while pretending to be an army officer selling a cheap Royal Enfield or iPhone! Never transmit KYC documents over Marketplace chats, and lock your Aadhaar biometrics via UIDAI if an ID was exposed (see <a href="/tech/someone-got-your-aadhaar-number-misuse-lock-biometrics">what someone can and cannot do with your Aadhaar number</a>).</li>
</ul>

<h2>5. Safe Selling &amp; Buying Protocol + Golden-Hour Fraud Recovery</h2>
<p>Follow a strict four-rule checklist for every peer-to-peer social commerce trade:</p>
<ol>
  <li><strong>Keep Negotiations Inside Native Chat:</strong> Stay inside Facebook Messenger until meeting in person; check the buyer's Facebook account join date, mutual friends, and Marketplace ratings (newly created profiles with 0–2 friends are overwhelmingly disposable scam accounts; see <a href="/social/detecting-fake-social-media-accounts-bot-farms-analysis">spotting fake social accounts</a>).</li>
  <li><strong>Verify Bank Credit Independently:</strong> Never trust a buyer's WhatsApp screenshot showing "Payment Successful" or SMS from a regular 10-digit mobile number (scammers send fake bank credit SMS messages from spoofed numbers). Open your own banking or UPI app independently and confirm your actual account balance increased. For low-value cashless trades, learn safe UPI limits in our <a href="/tech/upi-lite-vs-upi-123pay-vs-cbdc-e-rupee-architecture-india">UPI architecture guide</a>.</li>
  <li><strong>Meet in Public CCTV Spaces for High-Value Items:</strong> Use police station safe-exchange zones, bank lobbies, or busy mall food courts for phones and laptops—and count cash or verify settled IMPS/UPI before handing over hardware.</li>
  <li><strong>Act Within the Golden Hour If Scammed:</strong> If you authorized a fraudulent UPI debit, immediately call <strong>1930</strong> (India National Cybercrime Helpline) and submit a complaint at <code>cybercrime.gov.in</code> with the 12-digit UTR number, timestamp, and recipient VPA—following our <a href="/how-to/how-to-report-online-fraud-1930-cybercrime-portal-india">1930 Golden Hour fraud reporting guide</a>—and raise an in-app UPI dispute inside your payment app to trigger NPCI/bank lien freezes.</li>
</ol>

<h2>6. UPI AutoPay Mandate Traps &amp; Facebook Profile Locking</h2>
<p>Two additional variations catch buyers and sellers who think they only need to watch out for static QR codes:</p>
<ul>
  <li><strong>Fake Refund / Recurring UPI AutoPay Mandates:</strong> Fraudsters posing as customer support or marketplace "refund verification" agents send a <strong>UPI AutoPay Mandate</strong> request instead of a one-time transfer. Approving an AutoPay mandate with your PIN authorizes recurring automatic debits from your account days or weeks later! If you ever accidentally approved a suspicious mandate in GPay, PhonePe, or Paytm, immediately revoke it using our <a href="/how-to/cancel-upi-autopay-mandate-gpay-phonepe-paytm">UPI AutoPay mandate cancellation guide</a>.</li>
  <li><strong>Lock Your Personal Facebook Profile Before Listing:</strong> When you post an item on Facebook Marketplace, scammers click straight through to your personal Facebook profile to harvest photos of your family, your hometown, workplace, and friends list—either to clone your profile or threaten extortion. Before listing items, review Facebook's <strong>Privacy Checkup</strong>, hide your Friends List (<em>Only Me</em>), restrict past posts to <em>Friends</em>, and enable <strong>Lock Profile</strong> (available in India and select regions under your profile's <code>&hellip;</code> menu) so non-friends cannot zoom into your profile albums or scrape personal details.</li>
  <li><strong>Reverse-Image Search Suspicious Listings:</strong> As a buyer, save product photos from underpriced listings (like half-price MacBooks or scooters) and run a quick reverse-image search—scammers routinely copy photos from legitimate OLX/Quikr/eBay posts and demand small "booking token" advances from ten victims simultaneously before blocking everyone.</li>
  <li><strong>Instagram Shop &amp; WhatsApp Catalog Prepayment Red Flags:</strong> Treat Instagram ads or WhatsApp Business catalogs offering branded electronics, sneakers, or furniture at 60–80% discounts with extreme skepticism—always verify an independent domain's WHOIS age, official GST registration, and Cash-on-Delivery inspection policies before sending any prepaid UPI transfer.</li>
</ul>

<h3>Marketplace Safety Verification Checklist</h3>
<ol>
  <li>Never scan any buyer's QR code, tap any external courier escrow URL, or enter a UPI PIN to "receive" payment.</li>
  <li>Verify incoming payments solely inside your own bank/UPI app balance history—never via caller screenshots or 10-digit SMS senders.</li>
  <li>Keep Facebook Profile privacy locked (Friends List set to <em>Only Me</em>) and never share 6-digit OTPs or Aadhaar selfies in chat.</li>
  <li>Save <strong>1930</strong> and <code>cybercrime.gov.in</code> for immediate Golden Hour reporting if a fraudulent debit occurs.</li>
  <li>If an item is high-value (smartphones, cameras, laptops), record the serial number or IMEI before meeting the buyer, avoid sharing your residential apartment unit number before payment clears, and disable automatic WhatsApp media downloads so malicious APK invoices (<code>Order_Invoice.apk</code>) sent by fake logistics scammers never auto-save or execute on Android.</li>
  <li>Finally, enable two-factor authentication on your Facebook account and review <strong>Marketplace &rarr; Your Account &rarr; Followers</strong> periodically so impersonators cannot clone your verified listings or hijack messenger buyer threads.</li>
</ol>

<h2>Frequently Asked Questions</h2>
<h3>Can scanning a QR code ever put money into my UPI bank account?</h3>
<p>No. Scanning a UPI payment QR code or approving a Collect request exclusively authorizes money leaving your account. Receiving money never requires scanning someone else's QR code or typing your UPI PIN.</p>

<h3>Why do Marketplace scammers always insist on moving to WhatsApp?</h3>
<p>Moving off Facebook Messenger bypasses Meta's automated phishing link filters, Marketplace buyer/seller reporting context, and scam-account velocity blocks.</p>

<h3>What if a scammer used my Aadhaar photo to impersonate me on Marketplace?</h3>
<p>File a report on Facebook Marketplace and <code>cybercrime.gov.in</code> documenting the impersonation, lock your Aadhaar biometrics via the mAadhaar app or UIDAI portal, and never share ID documents with unverified online strangers.</p>
"""
    },
]

check_svg_limits(posts)
save_batch(posts, valid_new_routes=planned_routes)
