import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rich_post_helper import save_batch


def validate_svg_limits(posts):
    for p in posts:
        assert len(p["svg_badge"]) <= 22, f"svg_badge too long on {p['id']}: {len(p['svg_badge'])}"
        assert len(p["svg_title_1"]) <= 38, f"svg_title_1 too long on {p['id']}"
        assert len(p["svg_title_2"]) <= 38, f"svg_title_2 too long on {p['id']}"
        assert len(p["svg_sub_1"]) <= 78, f"svg_sub_1 too long on {p['id']}"
        assert len(p["svg_sub_2"]) <= 78, f"svg_sub_2 too long on {p['id']}"
        assert len(p["svg_cards"]) == 3
        for idx, c in enumerate(p["svg_cards"]):
            assert len(c["title"]) <= 18, f"card {idx} title too long on {p['id']}: {c['title']}"
            assert len(c["sub"]) <= 24, f"card {idx} sub too long on {p['id']}: {c['sub']}"
            for b in ("b1", "b2", "b3"):
                assert len(c[b]) <= 32, f"card {idx} {b} too long on {p['id']}: {c[b]}"
        assert len(p["diagram_title"]) <= 65, f"diagram_title too long on {p['id']}: {len(p['diagram_title'])}"
        assert len(p["diagram_subtitle"]) <= 95, f"diagram_subtitle too long on {p['id']}: {len(p['diagram_subtitle'])}"
        assert len(p["diagram_takeaway"]) <= 95, f"diagram_takeaway too long on {p['id']}: {len(p['diagram_takeaway'])}"
        assert len(p["diagram_steps"]) == 4
        for idx, s in enumerate(p["diagram_steps"]):
            assert len(s["title"]) <= 20, f"step {idx} title too long on {p['id']}: {s['title']}"
            assert len(s["line1"]) <= 29, f"step {idx} line1 too long on {p['id']}: {s['line1']}"
            assert len(s["line2"]) <= 29, f"step {idx} line2 too long on {p['id']}: {s['line2']}"
            assert len(s["metric"]) <= 25, f"step {idx} metric too long on {p['id']}: {s['metric']}"


CATEGORY = {"name": "Social", "slug": "social"}
ADITYA = {"name": "Aditya Yogi", "slug": "aditya-yogi"}
DEEPAK = {"name": "Deepak Singh", "slug": "deepak-singh"}


POSTS = [
    {
        "id": 492,
        "slug": "reddit-custom-feeds-user-flair-telemetry-two-factor-backup-codes",
        "title": "Reddit Account Hardening: TOTP Backup Codes, Old API OAuth Revocation & Public Comment Redaction (2026)",
        "metaTitle": "Reddit Security Hardening: TOTP Backup Codes & OAuth Audit (2026)",
        "metaDescription": "How to harden a Reddit account: store TOTP 2FA backup codes safely, revoke legacy third-party OAuth apps, quarantine custom feeds, and overwrite public comments.",
        "metaKeywords": "reddit account security hardening, reddit 2fa backup codes, revoke reddit oauth apps, overwrite reddit comments before delete, reddit privacy audit",
        "excerpt": "Reddit accounts routinely get hijacked via forgotten third-party OAuth tokens, credential stuffing, or lost TOTP authenticators—and simply clicking 'Delete' on old comments often leaves archives intact while Google and AI crawlers already indexed them. Here is the complete Reddit hardening and redaction protocol.",
        "description": "Technical hardening guide for Reddit accounts: TOTP backup code generation, legacy OAuth revocation, flair/custom-feed OSINT limits, and comment overwriting.",
        "publishedAt": "2026-12-02T12:40:00.000Z",
        "updatedAt": "2026-12-02T12:40:00.000Z",
        "category": CATEGORY,
        "tags": ["Reddit", "2FA", "OAuth", "Privacy", "OSINT"],
        "author": ADITYA,
        "altImage": "Diagram of Reddit account hardening workflow covering TOTP backup codes, OAuth revocation, telemetry opt-outs, and comment overwrite",
        "svg_badge": "REDDIT SECURITY AUDIT",
        "svg_title_1": "Reddit Account Hardening:",
        "svg_title_2": "2FA, OAuth & Redaction",
        "svg_sub_1": "Securing Reddit logins with offline TOTP backup codes, revoking legacy API",
        "svg_sub_2": "OAuth tokens, and scrubbing public comment histories & custom feed leaks.",
        "svg_cards": [
            {
                "title": "Login & 2FA Vault",
                "sub": "Zero Lockout Risk",
                "b1": "Enable TOTP app (no SMS 2FA)",
                "b2": "Save 10 one-time backup codes",
                "b3": "Verify sessions on old.reddit",
            },
            {
                "title": "OAuth & Telemetry",
                "sub": "Token & Ad Cleanup",
                "b1": "Revoke dead 3rd-party API apps",
                "b2": "Disable 4 Privacy ad switches",
                "b3": "Hide profile from Google search",
            },
            {
                "title": "Public OSINT Cut",
                "sub": "History & Feed Hygiene",
                "b1": "Overwrite text before deletion",
                "b2": "Keep Custom Feeds set Private",
                "b3": "Audit city/job user flairs",
            },
        ],
        "diagram_title": "Reddit Account Hardening & History Redaction Pipeline",
        "diagram_subtitle": "Eliminating stale OAuth tokens, 2FA lockout risk, ad telemetry, and OSINT comment leakage",
        "diagram_steps": [
            {
                "title": "TOTP + Backup Codes",
                "line1": "Bind authenticator app and",
                "line2": "export 10 single-use codes",
                "metric": "Lockout Proof 2FA",
            },
            {
                "title": "OAuth Session Purge",
                "line1": "Kill stale API apps on",
                "line2": "/prefs/apps & old logins",
                "metric": "Zero Rogue Tokens",
            },
            {
                "title": "Privacy & Feed Lock",
                "line1": "Shut off ad personalization,",
                "line2": "Google indexing & feeds",
                "metric": "Minimal Telemetry",
            },
            {
                "title": "Overwrite & Delete",
                "line1": "Edit comments to noise",
                "line2": "before issuing API delete",
                "metric": "Scrubbed Footprint",
            },
        ],
        "diagram_takeaway": "Pruning /prefs/apps OAuth grants and saving TOTP backup codes stops hijacks and lockouts.",
        "faq": [
            {
                "title": "Why should I edit my Reddit comments before deleting them?",
                "description": "When you delete a Reddit comment directly, Reddit removes it from the live thread, yet external scrapers, Pushshift/PullPush mirrors, or Reddit's internal edit/moderation caches may still hold the original text. Overwriting the body with meaningless text first updates the latest revision in live APIs before deletion."
            },
            {
                "title": "Where do I find and revoke old third-party apps connected to my Reddit account?",
                "description": "Visit reddit.com/prefs/apps (or Settings -> Privacy/Account -> Connected Apps on desktop web) and check 'Authorized Applications'. Even defunct third-party Reddit clients from prior years can still hold OAuth refresh tokens unless revoked explicitly."
            },
            {
                "title": "What happens if I lose my phone with Reddit 2FA enabled and didn't save backup codes?",
                "description": "Reddit support almost never bypasses lost TOTP 2FA manually—if you lose your authenticator seed and lack the 10 single-use backup codes, your account is usually permanently unrecoverable. Always generate and store backup codes inside an encrypted password manager immediately after enabling 2FA."
            },
            {
                "title": "Are Reddit Custom Feeds and User Flairs visible to strangers?",
                "description": "Custom Feeds default to Private unless toggled to Public, whereas User Flairs inside public subreddits (such as city names, employers, or universities) are fully public on every comment you leave and trivially searchable via OSINT tools."
            },
        ],
        "html": """
<p>Unlike Meta or Google accounts that tie recovery to government IDs or phone numbers, <strong>Reddit accounts sit on a razor's edge between easy hijacking and irreversible lockout</strong>. Leave two-factor authentication off, and credential-stuffing bots or forgotten OAuth tokens from old third-party Reddit clients can seize your 10-year-old account in seconds. Turn TOTP 2FA on without backing up your recovery codes, and one lost smartphone permanently locks you out forever because Reddit support refuses manual 2FA resets.</p>

<p>On top of credential hygiene, Reddit's public architecture creates persistent OSINT leaks: subreddit user flairs, public Custom Feeds, follower lists, and historical comments licensed to search engines and AI crawlers. Locking down a Reddit account properly requires auditing five distinct panels—including legacy <code>old.reddit.com</code> endpoints that modern redesign menus hide.</p>

<h2>1. TOTP 2FA &amp; The 10 Backup Codes That Save Your Account</h2>
<p>Reddit uses standard RFC 6238 TOTP (Time-based One-Time Passwords) rather than SMS 2FA. Because Reddit enforces strict self-service recovery, generating and safeguarding your backup codes is mandatory:</p>

<ol>
  <li>Log into Reddit on desktop web &rarr; open <strong>User Settings &rarr; Account &rarr; Two-factor authentication</strong> (or visit <code>reddit.com/prefs/update</code>).</li>
  <li>Scan the QR code (or copy the Base32 secret seed) into an encrypted open-source authenticator app—see our <a href="/apps/best-free-two-factor-authenticator-apps-android">best Android 2FA authenticators comparison</a>—or a passkey/password manager like Bitwarden or KeePassXC.</li>
  <li><strong>Immediately click "Generate backup codes":</strong> Reddit displays 10 single-use 6-digit recovery codes. Copy all 10 into an encrypted vault (never a plaintext desktop sticky note or Reddit DM), and mark off each code if you ever consume one.</li>
  <li><strong>Verify Active Sessions:</strong> Visit <code>reddit.com/account-activity</code> to inspect recent IP addresses, user agents, and active login locations. If anything looks unfamiliar, click <strong>Log out of all other sessions</strong> at the bottom of the page and rotate your password immediately.</li>
</ol>

<figure class="my-6">
  <img src="/posts/reddit-custom-feeds-user-flair-telemetry-two-factor-backup-codes-diagram.svg" alt="Diagram of Reddit account hardening workflow covering TOTP backup codes, OAuth revocation, telemetry opt-outs, and comment overwrite" width="1200" height="460" />
  <figcaption>Reddit hardening workflow: offline TOTP backup codes, /prefs/apps OAuth revocation, Privacy opt-outs, and overwrite-then-delete comment hygiene.</figcaption>
</figure>

<h2>2. Auditing Legacy API OAuth Apps &amp; Session Leaks</h2>
<p>Before Reddit's 2023 API pricing overhaul killed most third-party mobile apps, millions of users authorized external readers (Apollo, Sync, Boost, RIF), browser extensions, giveaway bots, or Reddit stats dashboards. Many of those refresh tokens still remain active in Reddit's authorization registry—meaning a breached developer database or sold domain could still access your inbox or post history.</p>

<ol>
  <li>Open <code>https://www.reddit.com/prefs/apps</code> in a desktop browser while logged in.</li>
  <li>Scroll to the <strong>Authorized Applications</strong> section (separate from developer apps you created).</li>
  <li>Inspect every entry's granted OAuth scopes (<code>identity</code>, <code>read</code>, <code>history</code>, <code>privatemessages</code>, <code>submit</code>).</li>
  <li>Click <strong>revoke access</strong> on every single legacy mobile client, bot verifier, or analytics tool you do not actively use today.</li>
</ol>

<h2>3. Comparison: Reddit Privacy, Telemetry &amp; Visibility Controls</h2>
<table>
  <thead>
    <tr>
      <th>Reddit Setting / Feature</th>
      <th>Default Behavior</th>
      <th>Privacy / OSINT Risk</th>
      <th>Recommended Hardening</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Show up in search results</strong></td>
      <td>Enabled</td>
      <td>Google/Bing index your profile page &amp; posts</td>
      <td>Turn <strong>Off</strong> in <em>Settings &rarr; Privacy</em></td>
    </tr>
    <tr>
      <td><strong>Personalize ads (4 toggles)</strong></td>
      <td>All Enabled</td>
      <td>Cross-site pixels &amp; partner list matching</td>
      <td>Disable all personalization toggles</td>
    </tr>
    <tr>
      <td><strong>Allow people to follow you</strong></td>
      <td>Enabled</td>
      <td>Strangers get alerts on profile posts</td>
      <td>Turn <strong>Off</strong> in <em>Settings &rarr; Privacy</em></td>
    </tr>
    <tr>
      <td><strong>Subreddit User Flair</strong></td>
      <td>Public per community</td>
      <td>Reveals city, employer, school, or age</td>
      <td>Clear location/work flairs across subs</td>
    </tr>
    <tr>
      <td><strong>Custom Feeds</strong></td>
      <td>Private (optional Public)</td>
      <td>Public feeds reveal niche topic interests</td>
      <td>Verify every Custom Feed is set <strong>Private</strong></td>
    </tr>
    <tr>
      <td><strong>Content visibility on profile</strong></td>
      <td>All posts/comments listed</td>
      <td>One-click OSINT scraping of full timeline</td>
      <td>Separate alt accounts + overwrite purge</td>
    </tr>
  </tbody>
</table>

<h2>4. Locking Down Telemetry, Custom Feeds &amp; Flair OSINT</h2>
<p>Open <strong>Settings &rarr; Privacy</strong> on desktop or mobile and shut down Reddit's behavioral profiling and discovery surfaces:</p>

<ul>
  <li><strong>Disable All Ad &amp; Activity Personalization:</strong> Turn <strong>Off</strong> <em>Personalize ads on Reddit based on information and activity from our partners</em>, <em>Personalize ads based on your Reddit activity</em>, and any <em>Allow Reddit to use location data</em> toggles.</li>
  <li><strong>Hide From Search Engines &amp; Curate Profile Indexing:</strong> Toggle <strong>Off</strong> <em>Show up in search results</em> and <em>Show in r/all</em> / active community visibility where offered. Remember that hiding your profile page from Google does not stop Google from indexing individual public subreddit threads where you commented; read our <a href="/social/reddit-api-llm-licensing-content-control-profile-curating-guide">Reddit search-indexing &amp; LLM crawler opt-out guide</a> for full caveats.</li>
  <li><strong>Audit Custom Feeds &amp; Subreddit Flairs:</strong> Open every Custom Feed you built and confirm visibility is <strong>Private</strong> (never <em>Public</em> or <em>Show on profile</em>). Next, check your comments in local city, university, alumni, and career subreddits—clearing identifying User Flairs prevents anyone scraping your profile from correlating your profession, graduation year, and home neighborhood in seconds.</li>
  <li><strong>Use Separate Topic Compartments:</strong> Never combine medical, financial, workplace, and local-city discussions on one Reddit handle. Pair compartmentalized accounts with our <a href="/social/doxxing-osint-defense-checklist-social-media-username-hygiene">username hygiene &amp; anti-doxxing checklist</a> and detect hidden silent suppressions using our <a href="/social/reddit-shadowban-detection-anti-fingerprinting-audit-guide">Reddit shadowban &amp; anti-fingerprinting audit</a>.</li>
</ul>

<h2>5. Overwriting Comments Before Deleting (Why Plain Delete Fails)</h2>
<p>Because Reddit's public threads have historically been mirrored by data-archival projects and LLM scrapers, clicking the simple <em>Delete</em> button leaves two blind spots: third-party caches often retain the unedited text, and deleted threads sometimes linger in partial feeds. If you are scrubbing an old account before retiring it, always <strong>overwrite first, wait briefly, then delete</strong>—automated locally via <a href="/social/reddit-anonymity-data-wiping-shreddit-privacy-guide">Shreddit comment-overwriting workflows</a>.</p>

<p>Also remember Reddit Chat and Legacy Private Messages are <em>not</em> end-to-end encrypted; sensitive conversations remain stored on Reddit servers and visible to the other recipient even if you delete your account.</p>

<h2>6. Reddit Data Exports, Vault / Collectible Avatars &amp; Email Hygiene</h2>
<p>Before wiping or retiring an older Reddit account, inspect two forgotten artifacts that often surprise users during security audits:</p>
<ul>
  <li><strong>Requesting a Full Reddit GDPR/CCPA Export:</strong> Visit <code>reddit.com/settings/data-request</code> to download your account's CSV archive—including <code>ip_logs.csv</code>, <code>saved_posts.csv</code>, <code>chat_messages.csv</code>, and <code>comment_headers.csv</code>. Reviewing <code>ip_logs.csv</code> reveals whether unknown VPN or residential IPs accessed your account before you enabled 2FA, and reminds you how long historical IP addresses persist on Reddit servers.</li>
  <li><strong>Reddit Vault &amp; Polygon Crypto Keys:</strong> If you ever claimed a free Collectible Avatar, Reddit provisioned a Polygon crypto wallet ("Vault") encrypted with a recovery phrase or Vault password. Exporting and securing that 12-word recovery phrase offline ensures you don't accidentally abandon on-chain wallet links tied to your profile before deletion.</li>
  <li><strong>Email Alias &amp; Password Isolation:</strong> Never reuse your primary banking email or password on Reddit. Assign a unique alias and 20-character random password stored alongside your 10 TOTP backup codes—if Reddit ever notifies you of a password reset you didn't initiate, inspect active sessions immediately.</li>
</ul>

<h2>7. Edge Cases: Google/Apple SSO Links, Moderator Logs &amp; Ban Evasion Traps</h2>
<ul>
  <li><strong>Unlinking Google / Apple Single Sign-On:</strong> If you created your Reddit account via "Continue with Google" or "Continue with Apple," someone who compromises your Google session can enter Reddit without touching Reddit's password. Set a standalone Reddit password inside <em>Account Settings</em>, disconnect the Google/Apple SSO link, and bind dedicated TOTP 2FA.</li>
  <li><strong>Subreddit Moderator Logs &amp; Modmail:</strong> Messages sent to subreddit moderators (Modmail) are permanently visible to every current and future moderator appointed to that subreddit—never put personal phone numbers, home addresses, or legal names inside Modmail appeals.</li>
  <li><strong>Browser Canvas &amp; IP Correlation Across Alts:</strong> Running two Reddit accounts inside the same browser profile shares cookies, localStorage, and TLS/WebGL fingerprints—making cross-account moderation flagging trivial. Isolate alt accounts into separate browser containers (such as Firefox Multi-Account Containers) or separate mobile browsers.</li>
  <li><strong>Deleted Account Post Persistence:</strong> Deleting your Reddit account strips your username to <code>[deleted]</code>, yet leaves every thread, comment body, and uploaded image online indefinitely. Always overwrite and delete individual comments first, then verify via an incognito tab before closing the account.</li>
</ul>

<h2>8. Verification Checklist</h2>
<ul>
  <li>Confirm TOTP 2FA is active and all <strong>10 backup codes</strong> are stored inside your encrypted password manager.</li>
  <li>Visit <code>reddit.com/prefs/apps</code> and revoke every legacy API client and unused web OAuth token.</li>
  <li>Confirm all Privacy ad toggles are <strong>Off</strong>, <em>Allow people to follow you</em> is <strong>Off</strong>, and <em>Show up in search results</em> is <strong>Off</strong>.</li>
  <li>Verify Custom Feeds are Private, identifying subreddit flairs are cleared, and sensitive old comments are overwritten before deletion.</li>
</ul>

<h2>Frequently Asked Questions</h2>
<h3>Why is saving Reddit's 10 backup codes so critical?</h3>
<p>Reddit does not offer phone-call or manual ID overrides for lost TOTP authenticators. If your phone dies or resets without a cloud authenticator export or one of those 10 single-use backup codes, your account is permanently locked.</p>

<h3>How do I check which old third-party apps still have access to my Reddit account?</h3>
<p>Log into Reddit on desktop web and visit <code>reddit.com/prefs/apps</code>. Scroll to <em>Authorized Applications</em> and revoke every stale mobile app, bot dashboard, or website token.</p>

<h3>Does deleting my Reddit account remove my old posts and comments?</h3>
<p>Deleting an account changes the author line to <code>[deleted]</code>, yet the text of all your public posts and comments remains visible in threads unless you overwrite and delete them before deleting the account.</p>

<h3>Can people see which subreddits I subscribe to or my Custom Feeds?</h3>
<p>Your subreddit subscription list is private, though every comment you leave publicly reveals participation in that subreddit. Custom Feeds are private by default unless explicitly set to Public or displayed on your profile.</p>
""",
    },
    {
        "id": 493,
        "slug": "twitch-extension-permissions-chat-moderation-bot-hijack-defense",
        "title": "Twitch Panel Extensions & Channel Moderator Security: Preventing Overlay Hijacks & Token Leaks (2026)",
        "metaTitle": "Twitch Extensions & Moderator Security: Preventing Hijacks (2026)",
        "metaDescription": "How malicious Twitch panel extensions, stale broadcaster OAuth tokens, and compromised moderator/bot dashboards hijack streams—plus zero-trust lockdown steps.",
        "metaKeywords": "twitch extension permissions security, twitch channel moderator hijack, twitch overlay phishing, revoke twitch connections, twitch stream key security",
        "excerpt": "Most Twitch channel hijacks don't happen by brute-forcing your password—they happen when an attacker compromises a channel moderator's browser, abuses an over-privileged third-party panel extension, or steals an OAuth token from a poorly secured alert/bot dashboard. Here is how to lock down Twitch extensions, moderators, and stream keys.",
        "description": "Technical security architecture for Twitch creators and viewers: auditing Extensions, Connections, Moderator scopes, OBS overlay browser sources, and stream-key safety.",
        "publishedAt": "2026-12-02T12:55:00.000Z",
        "updatedAt": "2026-12-02T12:55:00.000Z",
        "category": CATEGORY,
        "tags": ["Twitch", "Streaming Security", "OAuth", "Creator OPSEC", "Moderator"],
        "author": ADITYA,
        "altImage": "Architecture diagram showing Twitch broadcaster security boundaries across Extensions, OAuth bots, Moderator permissions, and OBS browser sources",
        "svg_badge": "TWITCH CREATOR OPSEC",
        "svg_title_1": "Twitch Extensions, Bots",
        "svg_title_2": "& Moderator Hijack Defense",
        "svg_sub_1": "Auditing over-privileged panel extensions, third-party alert dashboards,",
        "svg_sub_2": "channel editor roles, and OBS overlay URLs before an attacker pivots live.",
        "svg_cards": [
            {
                "title": "Extension Risks",
                "sub": "Broadcaster & Viewer",
                "b1": "Panels inject external iframes",
                "b2": "Viewer ID sharing leaks UID",
                "b3": "Dead extensions change hands",
            },
            {
                "title": "Bot & Mod Pivots",
                "sub": "OAuth & Editor Traps",
                "b1": "Editors change stream titles",
                "b2": "Bot tokens carry chat/ban scope",
                "b3": "Alert dashboards leak secrets",
            },
            {
                "title": "Zero-Trust Lock",
                "sub": "Channel Hardening",
                "b1": "Prune /settings/connections",
                "b2": "Enforce TOTP/2FA on all mods",
                "b3": "Rotate OBS overlay & stream key",
            },
        ],
        "diagram_title": "Twitch Channel Trust Boundaries & Hijack Attack Surfaces",
        "diagram_subtitle": "Isolating broadcaster credentials, OAuth Connections, Extensions, and Moderator roles",
        "diagram_steps": [
            {
                "title": "Extensions & Panels",
                "line1": "Sandboxed iframes request",
                "line2": "identity & Bits/chat hooks",
                "metric": "Audit Quarterly",
            },
            {
                "title": "Bot & Alert OAuth",
                "line1": "Nightbot / StreamElements",
                "line2": "hold channel write scopes",
                "metric": "High Blast Radius",
            },
            {
                "title": "Mods & Editors",
                "line1": "Editors can edit VODs, titles",
                "line2": "and Raid targets live",
                "metric": "Enforce 2FA Rule",
            },
            {
                "title": "Hardened Stream",
                "line1": "Separate mod/editor roles,",
                "line2": "prune tokens & rotate keys",
                "metric": "Zero Live Hijack",
            },
        ],
        "diagram_takeaway": "Channel Editors and stale OAuth bots can hijack streams without ever touching your password.",
        "faq": [
            {
                "title": "What is the difference between a Twitch Moderator and a Channel Editor?",
                "description": "A Moderator can time out/ban chatters, delete messages, and manage chat modes. A Channel Editor has dramatically broader power: they can edit your stream title/category, run commercials, delete/publish VODs and Clips, and modify channel metadata—never grant Editor casually."
            },
            {
                "title": "Can a Twitch Extension steal my Twitch password or payment card?",
                "description": "Twitch runs Extensions inside sandboxed iframes without access to your raw Twitch password or billing vault. However, malicious or sold Extensions can display deceptive links, request optional Twitch User ID sharing ('Grant Permission'), or phish viewers inside overlay popups."
            },
            {
                "title": "How do attackers hijack a stream through OBS Browser Sources or alert widgets?",
                "description": "Your StreamElements/Streamlabs/OBS overlay URL contains a secret widget token. If you accidentally expose that URL on stream, inside a leaked OBS scene backup, or through a compromised Discord/Google Drive link, anyone can trigger fake alerts or NSFW audio/video overlays live on your broadcast."
            },
            {
                "title": "How do I revoke third-party bots and websites connected to my Twitch account?",
                "description": "Visit twitch.tv/settings/connections, scroll to 'Other Connections', and click Disconnect next to every bot, drop tracker, or overlay service you no longer actively use."
            },
        ],
        "html": """
<p>When a live Twitch broadcast suddenly cuts to a crypto phishing QR code, spam raids a partner channel, or fires offensive text-to-speech overlays mid-stream, the root cause is rarely a cracked broadcaster password. Modern Twitch hijacks exploit <strong>delegated trust surfaces</strong>: stale third-party OAuth connections, over-privileged <em>Channel Editor</em> appointments, compromised moderator sessions, leaked OBS widget URLs, and abandoned Twitch Extensions whose developers sold control.</p>

<p>Because a single live hijack can trigger an automated Twitch suspension or drain viewers via phishing overlays, both streamers and viewers need a strict zero-trust audit of Twitch's extension, role, and OAuth architecture.</p>

<h2>1. Twitch Extensions: Broadcaster vs. Viewer Security Boundaries</h2>
<p>Twitch Extensions render external developer-hosted web apps directly inside video overlays or below-stream panels. Although Twitch isolates Extensions inside restricted sandboxed iframes, two real threats persist:</p>

<ul>
  <li><strong>Viewer Identity Exposure ("Manage Access"):</strong> Many interactive Extensions (trivia, leaderboard, game-drop panels) ask viewers to click <em>Grant Permission</em>. Doing so exposes your persistent Twitch numeric User ID and handle to the Extension developer's backend—allowing cross-channel viewer tracking across every streamer running that same Extension.</li>
  <li><strong>Extension Ownership Transfers &amp; Domain Hijacks:</strong> Free Extensions built years ago by hobbyist developers routinely go unmaintained or get transferred to ad/crypto buyers. Once an Extension is installed on your Creator Dashboard, an update pushed by the Extension owner immediately appears on your channel's panels unless deactivated.</li>
  <li><strong>Chat-Writing &amp; PubSub Capabilities:</strong> Broadcaster-configured Extensions frequently hold permissions to read channel subscriptions, Bits transactions, or post messages into chat under extension authority.</li>
</ul>

<figure class="my-6">
  <img src="/posts/twitch-extension-permissions-chat-moderation-bot-hijack-defense-diagram.svg" alt="Architecture diagram showing Twitch broadcaster security boundaries across Extensions, OAuth bots, Moderator permissions, and OBS browser sources" width="1200" height="460" />
  <figcaption>Twitch trust architecture: isolating broadcaster root logins from Extensions, OAuth bot dashboards, Moderator vs. Editor roles, and OBS widget tokens.</figcaption>
</figure>

<h2>2. Comparison: Twitch Delegated Roles &amp; OAuth Blast Radius</h2>
<table>
  <thead>
    <tr>
      <th>Trust Surface</th>
      <th>What It Can Modify</th>
      <th>Primary Hijack Vector</th>
      <th>Hardening Control</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Channel Moderator</strong></td>
      <td>Chat bans, timeouts, Shield Mode, slow mode</td>
      <td>Phished mod account spamming chat / banning regulars</td>
      <td>Require 2FA on all mods; audit <code>/mods</code> monthly</td>
    </tr>
    <tr>
      <td><strong>Channel Editor</strong></td>
      <td>Stream title, category, ads, VOD/Clip deletion</td>
      <td>Disgruntled/hacked editor wiping VODs or title phishing</td>
      <td>Keep list near zero; handle edits yourself</td>
    </tr>
    <tr>
      <td><strong>OAuth Connections (Bots/Alerts)</strong></td>
      <td>Read chat, ban users, manage rewards, stream info</td>
      <td>Compromised web dashboard or leaked OAuth token</td>
      <td>Prune <code>/settings/connections</code> quarterly</td>
    </tr>
    <tr>
      <td><strong>OBS Browser Source URLs</strong></td>
      <td>Visual &amp; audio overlays rendered on live video</td>
      <td>Accidental URL leak on screen or shared config ZIP</td>
      <td>Regenerate widget tokens if ever shown</td>
    </tr>
    <tr>
      <td><strong>Primary Stream Key</strong></td>
      <td>RTMP ingest video feed to Twitch</td>
      <td>Leaked OBS settings screenshot / infostealer malware</td>
      <td>Enable Stream Key protection + reset key on leak</td>
    </tr>
  </tbody>
</table>

<h2>3. Step-by-Step Twitch Channel &amp; Viewer Lockdown</h2>
<p>Whether you broadcast to thousands or just watch streams and claim Drops, run through these five configuration panels:</p>

<h3>Step 1: Prune "Other Connections" (OAuth Token Audit)</h3>
<ol>
  <li>Open <code>twitch.tv/settings/connections</code> while logged in.</li>
  <li>Scroll past Steam/YouTube/Discord links down to <strong>Other Connections</strong>.</li>
  <li>Disconnect every old tournament site, expired Twitch Drops tracker, clip downloader, follower counter, or unused bot dashboard. Each stale entry holds active OAuth access scopes against your channel or viewer profile.</li>
</ol>

<h3>Step 2: Audit Extensions &amp; Revoke Stale Viewer Access</h3>
<ol>
  <li><strong>For Streamers:</strong> Open <strong>Creator Dashboard &rarr; Extensions &rarr; My Extensions</strong>. Deactivate and <strong>Uninstall</strong> every panel or overlay Extension you haven't actively used in the past 30 days. Never leave forgotten Extensions sitting active in unused panel slots.</li>
  <li><strong>For Viewers:</strong> Whenever an Extension popup asks for identity permissions, check whether you actually need leaderboard tracking; you can revoke an Extension's user-identity grant directly from the Extension's gear/permission icon inside the player or panel menu.</li>
</ol>

<h3>Step 3: Enforce 2FA Across Broadcaster, Editors &amp; Moderators</h3>
<ol>
  <li>In <strong>Settings &rarr; Security and Privacy</strong>, confirm your broadcaster account uses an <strong>Authenticator App (TOTP)</strong>—not SMS—and enable <strong>Require 2FA for chat verification</strong> where appropriate for channel moderation.</li>
  <li>Open <strong>Creator Dashboard &rarr; Community &rarr; Roles Manager</strong>:
    <ul>
      <li>Remove inactive moderators who haven't appeared in months.</li>
      <li>Downgrade anyone listed as <strong>Editor</strong> who only needs chat moderation—an Editor can delete years of VODs or change your stream title to a phishing link.</li>
      <li>Require every trusted human moderator to enable TOTP 2FA on their personal Twitch account (if a mod gets phished via a fake Discord game-test exe, attackers weaponize their mod sword inside your chat immediately).</li>
    </ul>
  </li>
</ol>

<h3>Step 4: Protect Stream Keys, OBS Widget URLs &amp; IP Addresses</h3>
<ul>
  <li><strong>Hide Stream Keys &amp; Widget URLs Before Screen Sharing:</strong> Never open OBS <em>Settings &rarr; Stream</em> or Browser Source properties on a live monitor capture. If you suspect an alert widget URL leaked, immediately click <strong>Reset / Regenerate Token</strong> inside StreamElements/Streamlabs.</li>
  <li><strong>Separate Email &amp; Whisper OPSEC:</strong> Set <strong>Settings &rarr; Security and Privacy &rarr; Block Whispers from Strangers</strong> to <strong>On</strong> and review our dedicated <a href="/social/twitch-whisper-stream-sniping-ip-leak-defense-guide">Twitch streamer IP-leak &amp; Whisper defense guide</a> so game-invite links or Discord calls never expose your residential IP mid-stream.</li>
  <li><strong>Configure Shield Mode Emergency Macros:</strong> Pre-configure <strong>Shield Mode</strong> inside Creator Dashboard (Subscribers-only, Emote-only, block first-time chatters, auto-ban raid phrases) so a single hot-button stops coordinated bot raids in two seconds.</li>
</ul>

<h2>4. Securing Chat Moderation Bots, AutoMod &amp; External Dashboards</h2>
<p>Beyond native Twitch roles, nearly every mid-sized channel runs cloud-hosted moderation bots (Nightbot, StreamElements, Fossabot, Wizebot, or self-hosted Botisimo/Firebot instances). Those bot dashboards become single points of failure if neglected:</p>
<ul>
  <li><strong>Audit Bot Manager Access Lists:</strong> Open your StreamElements, Nightbot, or Streamlabs dashboard settings and check the <em>Managers / Account Access</em> roster. Former moderators who stepped down months ago frequently retain full bot-dashboard privileges, letting them add malicious spam commands or hijack alert overlays even after you remove their Twitch sword!</li>
  <li><strong>Lock Down Custom Chat Commands &amp; Timers:</strong> Restrict custom command creation (<code>!commands add</code>) strictly to the broadcaster or senior verified mods—never leave command aliases editable by VIPs or regular chatters, who can slip phishing domains into rotating automated timers.</li>
  <li><strong>Configure AutoMod &amp; Blocked Terms Defense:</strong> Inside <strong>Creator Dashboard &rarr; Settings &rarr; Moderation</strong>, set AutoMod to at least <strong>Level 2 or 3</strong>, enable <strong>Block hyperlinks</strong> globally (requiring explicit <code>!permit</code> for trusted regulars), and add known scam phrases, homoglyph domains, and your personal real name/address keywords to the <em>Blocked Terms and Phrases (Private)</em> list so trolls cannot dox you live on chat overlay.</li>
</ul>

<h2>5. Edge Cases: Shared Bot Accounts, Infostealers &amp; Account Recovery</h2>
<ul>
  <li><strong>Fake Sponsor "Build / NDA" Infostealers:</strong> One of the top creator compromises starts via a polite sponsorship email attaching a password-protected ZIP ("brand kit" or "pre-release game"). Running that executable steals Chrome/Edge session cookies and OBS stream keys directly—bypassing 2FA completely! Always inspect attachments inside isolated sandboxes and never run executables from unverified sponsors.</li>
  <li><strong>Cross-Platform Connected Accounts:</strong> Attackers often pivot from a breached Discord or Steam account linked on your Twitch Connections page—keep every linked platform locked with <a href="/social/social-media-2fa-lockdown-hardware-security-keys-totp-guide">TOTP or hardware-key 2FA</a> and review <a href="/social/discord-token-security-zero-trust-bot-permission-guide">Discord zero-trust bot permissions</a> if you run subscriber-only Discord servers.</li>
  <li><strong>Public Extension Data &amp; Analytics Scrapers:</strong> Even safe Extensions log public stream metadata; never store personal emails, home addresses, or private Discord invites inside public panel text or Twitch About links.</li>
  <li><strong>Emergency Hijack Recovery Protocol:</strong> If a rogue overlay or spam bot fires mid-stream, hit <strong>Stop Streaming</strong> in OBS immediately, trigger <strong>Shield Mode</strong> from Twitch mobile/dashboard, click <strong>Disconnect</strong> on all bot OAuth tokens under <code>/settings/connections</code>, reset your primary <strong>Stream Key</strong>, and rotate your Twitch password to invalidate all active browser cookies.</li>
</ul>

<h2>6. Verification Checklist</h2>
<ul>
  <li>Confirm <code>twitch.tv/settings/connections</code> contains only actively used bots and services.</li>
  <li>Uninstall unused Extensions from <strong>Creator Dashboard &rarr; Extensions &rarr; My Extensions</strong>.</li>
  <li>Audit <strong>Roles Manager</strong>: remove inactive mods and restrict <strong>Editor</strong> access strictly.</li>
  <li>Confirm TOTP 2FA is active on your account, moderators' accounts, and external bot dashboards (Nightbot/StreamElements).</li>
</ul>

<h2>Frequently Asked Questions</h2>
<h3>What is the difference between a Twitch Moderator and a Channel Editor?</h3>
<p>Moderators control live chat (timeouts, bans, message deletion, Shield Mode), whereas Channel Editors can modify stream titles, categories, ads, Clips, and delete VODs. Restrict Editor status strictly.</p>

<h3>Can an attacker take over my stream just by knowing my OBS Browser Source URL?</h3>
<p>They cannot take over your Twitch login, yet anyone holding a leaked alert-widget URL can trigger fake alerts or inject unauthorized visuals/audio directly into your live broadcast scene until you reset the token.</p>

<h3>Should viewers click 'Grant Permission' on every Twitch panel Extension?</h3>
<p>Only if you want that Extension to track your Twitch user ID for leaderboards or Drops. Declining permission keeps your identity hidden from the Extension developer's backend while still letting you view the stream.</p>

<h3>How do I stop spam bots from raiding my Twitch chat?</h3>
<p>Pre-configure <strong>Shield Mode</strong> in Creator Dashboard (requiring verified email/phone chatters and first-time chatter blocks) and revoke compromised moderator or bot OAuth tokens under <em>Settings &rarr; Connections</em>.</p>
""",
    },
    {
        "id": 494,
        "slug": "google-maps-timeline-on-device-storage-migration-privacy-audit",
        "title": "Google Maps Timeline On-Device Migration: Securing Location History Backups & Auto-Delete Audits (2026)",
        "metaTitle": "Google Maps Timeline On-Device Migration & Backup Audit (2026)",
        "metaDescription": "How Google Maps Timeline's shift from cloud storage to on-device storage works, how encrypted cloud backups handle keys, and how to prevent silent location data loss or leaks.",
        "metaKeywords": "google maps timeline on device storage, google location history migration, encrypted timeline backup google maps, google maps auto delete timeline, disable google timeline",
        "excerpt": "Google migrated Google Maps Timeline (formerly Location History) out of Google's central cloud servers onto individual smartphones—shrinking auto-delete defaults to 3 months and isolating history per device. Yet enabling 'Encrypted Cloud Backup' or missing migration deadlines still creates unexpected privacy and data-loss traps. Here is how to audit it.",
        "description": "Technical audit of Google Maps Timeline on-device migration: local device isolation, end-to-end encrypted backup keys, Web & App Activity overlap, and auto-delete settings.",
        "publishedAt": "2026-12-02T13:10:00.000Z",
        "updatedAt": "2026-12-02T13:10:00.000Z",
        "category": CATEGORY,
        "tags": ["Google Maps", "Location Privacy", "Timeline", "Encryption", "Android"],
        "author": ADITYA,
        "altImage": "Architecture diagram comparing legacy cloud Google Location History against on-device Timeline storage and encrypted backup handling",
        "svg_badge": "MAPS TIMELINE AUDIT",
        "svg_title_1": "Google Maps Timeline:",
        "svg_title_2": "On-Device Storage Audit",
        "svg_sub_1": "Why Google moved Location History off central servers onto your phone—and",
        "svg_sub_2": "what encrypted backups, Web & App Activity, and OS permissions still log.",
        "svg_cards": [
            {
                "title": "On-Device Shift",
                "sub": "Local Storage Only",
                "b1": "Stored locally on each phone",
                "b2": "No desktop web Timeline view",
                "b3": "Cuts cloud geofence warrants",
            },
            {
                "title": "Hidden Overlaps",
                "sub": "Cloud Leaks Remain",
                "b1": "Web & App Activity logs maps",
                "b2": "Google Photos EXIF holds GPS",
                "b3": "OS location pings ads/weather",
            },
            {
                "title": "Audit Controls",
                "sub": "3-Month Auto-Delete",
                "b1": "Verify backup encryption state",
                "b2": "Set 3-month auto-delete max",
                "b3": "Decouple Web & App Activity",
            },
        ],
        "diagram_title": "Google Maps Timeline On-Device Migration & Telemetry Overlap",
        "diagram_subtitle": "How Timeline isolates GPS routes locally while Web & App Activity still logs search coordinates",
        "diagram_steps": [
            {
                "title": "Legacy Cloud Era",
                "line1": "All visits stored centrally",
                "line2": "on Google servers & web UI",
                "metric": "Geofence Warrant Risk",
            },
            {
                "title": "On-Device Timeline",
                "line1": "Routes saved locally on phone",
                "line2": "with 3-month default purge",
                "metric": "Device-Scoped DB",
            },
            {
                "title": "Optional E2EE Backup",
                "line1": "Encrypted blob synced so",
                "line2": "new phones can restore logs",
                "metric": "User Key Protected",
            },
            {
                "title": "Full Location Audit",
                "line1": "Disable Web & App Activity,",
                "line2": "scrub Photos EXIF & exports",
                "metric": "Zero Cloud Trail",
            },
        ],
        "diagram_takeaway": "On-device Timeline stops central cloud routes, yet Web & App Activity still logs Maps searches.",
        "faq": [
            {
                "title": "Why can I no longer view my Google Maps Timeline on a desktop web browser?",
                "description": "Because Google migrated Timeline from central cloud servers to on-device storage tied to each smartphone. Removing cloud storage eliminated the shared desktop web interface (maps.google.com/timeline) and cut Google's ability to hand over broad server-side Location History archives."
            },
            {
                "title": "Does turning off Timeline mean Google never logs my location anymore?",
                "description": "No. Even with Timeline paused or deleted, 'Web & App Activity' still logs your approximate area and search coordinates whenever you search in Google Maps, open Google Search, or use Weather/Assistant—unless you also pause or auto-delete Web & App Activity."
            },
            {
                "title": "Is Google's encrypted Timeline cloud backup safe?",
                "description": "Google states that optional Timeline cloud backups are encrypted on your device before upload so Google cannot read the route data. However, if someone gains physical unlocked access to your phone or resets it without disabling backups first, local copies remain accessible on-device until auto-deleted."
            },
            {
                "title": "What happened to old Timeline data if I missed Google's migration deadline?",
                "description": "Google sent account-specific email/app deadlines requiring users to choose migration settings or export data via Google Takeout. Accounts that missed their migration cutoff had historical cloud Timeline entries permanently deleted (or truncated to 90 days depending on migration timing)."
            },
        ],
        "html": """
<p>For over a decade, Google Maps <strong>Location History</strong> (later renamed <strong>Timeline</strong>) stored a minute-by-minute breadcrumb trail of every café, clinic, workplace, and home address you visited directly inside Google's cloud servers—creating a single centralized database routinely targeted by law enforcement geofence warrants and account compromises.</p>

<p>To eliminate central server-side Location History retention, Google executed a sweeping architectural migration: <strong>moving Timeline storage off Google's cloud onto each individual smartphone</strong>, cutting default auto-delete windows from 18 months down to 3 months, and deprecating the desktop web Timeline viewer. Yet most users misunderstand two critical nuances: how <em>Encrypted Cloud Backups</em> work during phone upgrades, and why <em>Web &amp; App Activity</em> quietly keeps logging location signals even when Timeline is switched off.</p>

<h2>1. How the On-Device Timeline Architecture Works</h2>
<p>Under the migrated architecture, Timeline behaves like an on-device SQLite/encrypted travel log rather than a synced Google Drive folder:</p>

<ul>
  <li><strong>Per-Device Storage Isolation:</strong> Visits and routes recorded on your Android phone or iPhone live inside local app storage on that specific handset. Logging into the same Google account on a desktop browser or secondary tablet no longer shows a merged cross-device map.</li>
  <li><strong>Optional End-to-End Encrypted Cloud Backup:</strong> Because local-only storage disappears permanently if your phone is lost, stolen, or factory-reset, Google added an opt-in <strong>Backup</strong> cloud toggle inside Timeline. When enabled, your phone encrypts the Timeline database with a device-locked secret key (protected via your Google Account lockscreen/keychain framework) before uploading the ciphertext blob to Google servers so you can import it onto a replacement phone.</li>
  <li><strong>Elimination of Server-Side Geofence Exposure:</strong> Because Google servers no longer hold plaintext Location History tables for migrated accounts, broad "who was near address X at 2:00 PM?" geofence subpoenas against Google Location History lose central server visibility.</li>
</ul>

<figure class="my-6">
  <img src="/posts/google-maps-timeline-on-device-storage-migration-privacy-audit-diagram.svg" alt="Architecture diagram comparing legacy cloud Google Location History against on-device Timeline storage and encrypted backup handling" width="1200" height="460" />
  <figcaption>Google Maps Timeline shift: central cloud history moves to local device storage with optional encrypted backups, while Web &amp; App Activity remains a separate cloud channel.</figcaption>
</figure>

<h2>2. Comparison: Timeline vs. Web &amp; App Activity vs. Photos EXIF</h2>
<table>
  <thead>
    <tr>
      <th>Google Location Surface</th>
      <th>Where Data Lives Now</th>
      <th>Accessible to Google Cloud?</th>
      <th>How to Audit / Lock Down</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Maps Timeline (Migrated)</strong></td>
      <td>On-device (optional E2EE backup blob)</td>
      <td>No plaintext on servers</td>
      <td>Pause or set 3-month auto-delete</td>
    </tr>
    <tr>
      <td><strong>Web &amp; App Activity</strong></td>
      <td>Google Cloud (My Activity)</td>
      <td><strong>Yes</strong> (search + Maps queries + area)</td>
      <td>Pause or enforce 3-month auto-delete</td>
    </tr>
    <tr>
      <td><strong>Google Photos Location</strong></td>
      <td>Cloud + Photo EXIF headers</td>
      <td>Yes (unless EXIF stripped)</td>
      <td>Disable camera GPS tagging &amp; partner sharing</td>
    </tr>
    <tr>
      <td><strong>Find My Device / Find Hub</strong></td>
      <td>Encrypted crowdsourced network</td>
      <td>Encrypted (last-seen device pings)</td>
      <td>Keep on for theft defense; lock screen</td>
    </tr>
  </tbody>
</table>

<h2>3. Step-by-Step Timeline, Backup &amp; Web Activity Audit</h2>
<p>Open <strong>Google Maps</strong> on your primary smartphone, tap your <strong>Profile picture</strong> (top right), and select <strong>Your Timeline</strong>:</p>

<ol>
  <li><strong>Check Migration &amp; Device Backup Status:</strong>
    <ul>
      <li>Tap the <strong>Cloud icon</strong> (if present) or the <strong>three-dot menu (&hellip;) &rarr; Location &amp; privacy settings</strong> inside Your Timeline.</li>
      <li>Verify whether <strong>Timeline</strong> is <em>On</em> or <em>Off</em>, and check whether <strong>Backup</strong> is enabled. If you do not want even an encrypted backup blob sitting on Google's cloud—and accept losing travel history if your phone breaks—turn <strong>Backup Off</strong> and delete existing encrypted backups from the cloud menu.</li>
    </ul>
  </li>
  <li><strong>Enforce the Shortest Auto-Delete Window (or Pause Completely):</strong>
    <ul>
      <li>Inside <strong>Location &amp; privacy settings</strong>, tap <strong>Auto-delete Timeline</strong>.</li>
      <li>If you use Timeline for personal mileage or travel logs, confirm it is set to <strong>Auto-delete activity older than 3 months</strong> (never 18 or 36 months).</li>
      <li>If you want zero local route breadcrumbs stored on your phone, tap <strong>Turn off</strong> (or <strong>Turn off and delete activity</strong>) to wipe existing local entries immediately.</li>
    </ul>
  </li>
  <li><strong>Shut Down the Hidden Overlap—Web &amp; App Activity:</strong>
    <ul>
      <li>Turning off Timeline alone leaves <strong>Web &amp; App Activity</strong> running, which still logs every Google Maps search, navigation destination, and coarse IP/GPS location snapshot to your Google Account cloud!</li>
      <li>Follow our <a href="/social/google-my-activity-youtube-history-auto-delete-automation">Google My Activity 3-month auto-delete walkthrough</a> to pause or purge Web &amp; App Activity alongside Maps searches.</li>
    </ul>
  </li>
  <li><strong>Audit Google Photos &amp; OS Location Permissions:</strong>
    <ul>
      <li>Photos uploaded to Google Photos still embed exact GPS coordinates in EXIF metadata—creating a de facto cloud travel map even when Timeline is disabled. Review <a href="/social/google-photos-partner-sharing-face-grouping-ai-privacy-audit">Google Photos privacy &amp; partner-sharing controls</a> and strip GPS EXIF before sharing images publicly using dedicated <a href="/apps/best-metadata-exif-scrubber-apps-strip-photo-location-android-ios">EXIF metadata scrubber apps</a>.</li>
      <li>If you want private navigation without Google Maps telemetry at all, pair offline route planning with <a href="/apps/best-offline-vector-map-apps-android-osmand-organic-maps">OsmAnd or Organic Maps</a>.</li>
    </ul>
  </li>
</ol>

<h2>4. OS-Level Location Permissions, Wi-Fi Scanning &amp; Ad Telemetry</h2>
<p>Even with Google Maps Timeline turned completely off and Web &amp; App Activity paused, your smartphone's underlying OS location subsystem still supplies coordinates to Google Play Services and background apps unless constrained:</p>
<ul>
  <li><strong>Disable Background Wi-Fi &amp; Bluetooth Scanning:</strong> On Android, go to <strong>Settings &rarr; Location &rarr; Location services</strong> and switch off <strong>Wi-Fi scanning</strong> and <strong>Bluetooth scanning</strong>—otherwise, nearby BSSID router MAC addresses and BLE beacons continue pinpointing your indoor coordinates even when the main Location quick-tile looks off.</li>
  <li><strong>Restrict Google Maps Location to "While Using the App":</strong> Under Android/iOS App Permissions for Google Maps, never grant <em>Allow all the time</em>. Setting permission strictly to <strong>While using the app</strong> prevents Maps from polling GPS/cell towers passively in the background when you aren't navigating.</li>
  <li><strong>Audit Google Location Accuracy &amp; Shared Trips:</strong> Check <strong>Google Maps &rarr; Location sharing</strong> to confirm no expired or forgotten "Until you turn this off" live location link is still broadcasting your real-time GPS pin to a former coworker, roommate, or acquaintance.</li>
</ul>

<h2>5. Edge Cases: Upgrading Phones, Exported JSONs &amp; Physical Phone Seizures</h2>
<ul>
  <li><strong>Migrating Timeline to a New Phone Without Data Loss:</strong> Because Google no longer syncs Timeline via desktop cloud automatically, wiping or trading in your old phone without toggling on Timeline's encrypted <em>Backup</em> first—Wait until backup completes, then importing it on the new phone via the Cloud icon—erases years of travel logs permanently. Conversely, if you want clean erasure before selling your phone, delete Timeline data inside Maps <em>before</em> factory resetting and delete any cloud backup copy too.</li>
  <li><strong>Physical Device Access &amp; Unlocked Phones:</strong> Moving Timeline on-device shifts risk from cloud subpoenas to <em>physical phone access</em>. Anyone who unlocks your phone (via shoulder-surfed PIN or weak passcode) can open Google Maps &rarr; Your Timeline and browse months of exact locations locally—making strong alphanumeric screen locks and Android/iOS theft protection mandatory.</li>
  <li><strong>Google Takeout Legacy Archives:</strong> If you ever ran Google Takeout years ago and saved a <code>Location History.json</code> / <code>Records.json</code> file on your laptop or cloud drive, that unencrypted JSON still sits wherever you saved it. Encrypt or shred stale Takeout archives so old cloud exports don't outlive Google's own server purge.</li>
  <li><strong>Android vs. iPhone Timeline Parity:</strong> On dual-phone users signed into one Google account across an Android primary handset and an iPad/iPhone, each device writes its own isolated Timeline database unless encrypted cloud backup is manually imported; always verify backup &amp; auto-delete settings independently on every mobile device you carry.</li>
</ul>

<h2>6. Verification Checklist</h2>
<ul>
  <li>Open <strong>Google Maps &rarr; Your Timeline &rarr; Location &amp; privacy settings</strong> and verify Timeline is either <strong>Off</strong> or set to <strong>3-month auto-delete</strong>.</li>
  <li>Check the <strong>Cloud Backup</strong> toggle: enable only if cross-phone restoration is required, or disable and delete cloud backups for local-only storage.</li>
  <li>Verify <strong>Web &amp; App Activity</strong> in Google Account settings is paused or auto-deleted at 3 months so Maps destination searches aren't retained in the cloud.</li>
  <li>Confirm Camera GPS tagging / Google Photos location sharing aligns with your privacy model.</li>
</ul>

<h2>Frequently Asked Questions</h2>
<h3>Why did my Google Maps Timeline disappear from desktop browsers?</h3>
<p>Google retired cloud-hosted Location History and moved Timeline storage directly onto individual smartphones. Because routes are now stored locally on-device, they can no longer be viewed on desktop web browsers.</p>

<h3>If I turn off Google Maps Timeline, does Google still know where I go?</h3>
<p>Yes, if <strong>Web &amp; App Activity</strong> remains enabled, searching places in Google Maps or using Google Search/Weather still logs approximate location and search history to your cloud account unless Web &amp; App Activity is also paused or auto-deleted.</p>

<h3>Can I transfer my on-device Timeline to a new phone?</h3>
<p>Yes—provided you turn on Timeline's <strong>Encrypted Cloud Backup</strong> on the old phone before wiping it, then tap the cloud icon inside Your Timeline on your new phone to import the encrypted backup.</p>

<h3>Does Google's 3-month auto-delete cover Timeline automatically?</h3>
<p>For newly enabled or migrated accounts, Google reduced the default auto-delete window to 3 months (down from 18 months), though you should always verify inside <em>Location &amp; privacy settings</em> that an older 18- or 36-month preference didn't carry over.</p>
""",
    },
    {
        "id": 495,
        "slug": "microsoft-teams-workplace-read-receipts-activity-status-telemetry",
        "title": "Microsoft Teams & Slack Workplace Telemetry: What Admins See About Active Time, Messages & Private Channels (2026)",
        "metaTitle": "Microsoft Teams & Slack Admin Telemetry Audit (2026)",
        "metaDescription": "What IT and workspace admins actually see in Microsoft Teams and Slack: Viva Insights, presence logs, private channel exports, read receipts, and eDiscovery boundaries.",
        "metaKeywords": "microsoft teams admin tracking, can slack admins see private messages, teams read receipts privacy, workplace chat telemetry audit, teams activity status admin",
        "excerpt": "Employees routinely assume Private Channels, 1-on-1 DMs, or disabled read receipts hide workplace chat activity from employers. In reality, Microsoft 365 Purview eDiscovery, Slack Enterprise Discovery APIs, and Teams Call Quality / Activity reports expose far more—while some viral 'mouse-jiggler' myths about live keystroke logging are overstated. Here is the exact technical line.",
        "description": "Technical workplace telemetry audit for Microsoft Teams and Slack: admin presence/usage reports, Purview eDiscovery, Slack Discovery APIs, read receipts, and device boundaries.",
        "publishedAt": "2026-12-02T13:25:00.000Z",
        "updatedAt": "2026-12-02T13:25:00.000Z",
        "category": CATEGORY,
        "tags": ["Microsoft Teams", "Slack", "Workplace Privacy", "Telemetry", "Enterprise"],
        "author": DEEPAK,
        "altImage": "Comparison diagram of Microsoft Teams and Slack enterprise admin visibility across eDiscovery exports, presence reports, and local OS controls",
        "svg_badge": "WORKPLACE CHAT AUDIT",
        "svg_title_1": "Teams & Slack Telemetry:",
        "svg_title_2": "What Admins Actually See",
        "svg_sub_1": "Separating real enterprise compliance logs (Purview eDiscovery, Slack APIs,",
        "svg_sub_2": "call quality & login telemetry) from workplace surveillance myths.",
        "svg_cards": [
            {
                "title": "eDiscovery Scope",
                "sub": "Full Archive Exports",
                "b1": "Teams Purview logs 1:1 DMs",
                "b2": "Private channels are exported",
                "b3": "Edited/deleted drafts kept",
            },
            {
                "title": "Activity Metrics",
                "sub": "Reports & Viva",
                "b1": "Daily chat, meeting & call count",
                "b2": "Sign-in IP, OS & client build",
                "b3": "No raw keylogger inside Teams",
            },
            {
                "title": "Employee Hygiene",
                "sub": "Strict Compartments",
                "b1": "Disable peer read receipts",
                "b2": "Keep Teams off personal phone",
                "b3": "Assume every DM is archived",
            },
        ],
        "diagram_title": "Microsoft Teams & Slack Enterprise Admin Visibility Boundaries",
        "diagram_subtitle": "How corporate tenants log messages, edits, presence reports, and network telemetry",
        "diagram_steps": [
            {
                "title": "Chat & Private DMs",
                "line1": "Stored in Exchange / Slack",
                "line2": "compliance shadow mailboxes",
                "metric": "Always Exportable",
            },
            {
                "title": "Usage & Call Logs",
                "line1": "Admin center counts messages,",
                "line2": "call duration & client IPs",
                "metric": "Aggregate + Audit Log",
            },
            {
                "title": "Endpoint Boundary",
                "line1": "Teams itself lacks keylogger;",
                "line2": "work-laptop EDR sees more",
                "metric": "Device > App Scope",
            },
            {
                "title": "Clean Work Hygiene",
                "line1": "Separate personal chat and",
                "line2": "disable peer read receipts",
                "metric": "Zero Mixing",
            },
        ],
        "diagram_takeaway": "Teams and Slack Private channels only hide from coworkers—admins can export everything.",
        "faq": [
            {
                "title": "Can Microsoft Teams or Slack admins read private DMs and Private Channels?",
                "description": "Yes, depending on license tier and retention settings. In Microsoft 365, Teams 1-on-1 DMs, group chats, and Private Channels are journaled into Exchange Online / SharePoint substrates accessible to admins with Microsoft Purview eDiscovery permissions. On Slack Business+ and Enterprise Grid, Corporate Exports and Discovery APIs allow admins to export all private channels and DMs—even deleted messages if retention holds are active."
            },
            {
                "title": "Does Microsoft Teams track my active mouse movements or take screenshots?",
                "description": "Microsoft Teams itself does not record your screen silently or log raw keystrokes, though it flips your presence status from 'Available' to 'Away' after ~5 minutes of local OS idle time and logs aggregate message/call counts in Usage Reports. However, a company-managed laptop may run separate MDM/EDR or employee-monitoring agents outside Teams."
            },
            {
                "title": "Does turning off Read Receipts in Microsoft Teams hide my activity from IT admins?",
                "description": "No. Disabling Read Receipts (Settings -> Privacy -> Read receipts) only stops coworkers from seeing the eye icon indicating you read their DM. Your login timestamps, message delivery logs, and call joins remain logged in Microsoft Entra ID and Teams Admin Center."
            },
            {
                "title": "Should I install Microsoft Teams or Slack on my personal smartphone?",
                "description": "Installing corporate Teams/Slack often triggers Microsoft Intune MAM/MDM enrollment or Company Portal policies, exposing device OS version, patch state, and corporate sign-in IPs (or requiring device passcode/wipe authority). Prefer isolated browser profiles or a dedicated work phone when possible."
            },
        ],
        "html": """
<p>Remote and hybrid employees constantly try to decode what their employer can inspect inside <strong>Microsoft Teams</strong> and <strong>Slack</strong>. One camp assumes "Private Channels" and direct messages are confidential between coworkers; the other believes Teams secretly captures webcam snapshots and minute-by-minute mouse idle graphs for HR dashboards.</p>

<p>Both extremes miss the real technical architecture. Neither Teams nor Slack includes a covert screen recorder or keylogger inside the chat app—yet enterprise compliance pipelines give administrators <strong>vastly deeper visibility into messages, edits, deleted drafts, login IPs, and meeting attendance</strong> than standard chat UIs suggest.</p>

<h2>1. What Admins Actually See: Content vs. Activity Telemetry</h2>
<p>Enterprise visibility splits cleanly into two separate admin consoles: <strong>Compliance / eDiscovery</strong> (message content) and <strong>Usage / Audit Logs</strong> (behavioral metadata).</p>

<h3>Message Content &amp; "Private" Channels</h3>
<ul>
  <li><strong>Microsoft Teams (Microsoft Purview eDiscovery):</strong> Every Teams message—including 1-on-1 DMs, group chats, meeting chats, and <em>Private Channels</em>—is shadow-copied into hidden Exchange Online mailbox folders (and SharePoint sites for shared files). Any administrator granted eDiscovery Manager or Content Search privileges can export complete transcripts, including messages you edited or deleted if retention holds are enabled.</li>
  <li><strong>Slack (Standard vs. Business+ / Enterprise Grid):</strong> On Slack's Free and Pro plans, workspace owners normally export only public channels unless they apply for legal/compliance exceptions. On <strong>Business+</strong> and <strong>Enterprise Grid</strong>, Corporate Exports and the Slack Discovery API let authorized org owners pull private channels, multi-person DMs, 1-on-1 DMs, file uploads, and edit/deletion histories—often silently without notifying employees.</li>
</ul>

<h3>Presence, Active Time &amp; Meeting Telemetry</h3>
<ul>
  <li><strong>Microsoft Teams Usage Reports &amp; Viva Insights:</strong> Teams Admin Center shows 7/30/90/180-day counts of channel messages sent, chat messages sent, audio/video minutes, and client OS types per user. Meeting organizers can download exact <em>Attendance Reports</em> showing join/leave timestamps down to the second. What Teams Admin Center does <em>not</em> publish is a live minute-by-minute "Away vs. Available" timeline—though third-party Microsoft Graph API polling scripts or separate corporate endpoint agents can record presence changes if deployed on company laptops.</li>
  <li><strong>Entra ID / Okta Sign-In &amp; Call Quality Logs:</strong> Every time Teams or Slack refreshes an auth token, enterprise identity logs record your public IP address (revealing if you worked from abroad or an unauthorized cafe), ISP, device compliance status, and OS build.</li>
</ul>

<figure class="my-6">
  <img src="/posts/microsoft-teams-workplace-read-receipts-activity-status-telemetry-diagram.svg" alt="Comparison diagram of Microsoft Teams and Slack enterprise admin visibility across eDiscovery exports, presence reports, and local OS controls" width="1200" height="460" />
  <figcaption>Enterprise chat visibility matrix: Microsoft Purview and Slack Discovery APIs archive private DMs and edits, while device-level MDM/EDR governs anything outside the app.</figcaption>
</figure>

<h2>2. Comparison: Teams vs. Slack Admin Capabilities</h2>
<table>
  <thead>
    <tr>
      <th>Telemetry / Data Point</th>
      <th>Microsoft Teams (M365)</th>
      <th>Slack (Business+ / Enterprise)</th>
      <th>Visible to Regular Coworkers?</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>1-on-1 DMs &amp; Private Channels</strong></td>
      <td>Archived in Exchange / Purview eDiscovery</td>
      <td>Exportable via Corporate Export / Discovery API</td>
      <td>No (Participants + Admins only)</td>
    </tr>
    <tr>
      <td><strong>Edited &amp; Deleted Messages</strong></td>
      <td>Original revisions retained under Retention Policies</td>
      <td>Retained &amp; flagged when Retention/Compliance is on</td>
      <td>No (unless admin exports)</td>
    </tr>
    <tr>
      <td><strong>Read Receipts (Seen Eye Icon)</strong></td>
      <td>User-toggleable (hides from peers, not server logs)</td>
      <td>Not shown for standard DMs (huddle/status only)</td>
      <td>Yes when enabled in Teams</td>
    </tr>
    <tr>
      <td><strong>Meeting Join/Leave Timestamps</strong></td>
      <td>Exact join/leave &amp; duration in Attendance Report</td>
      <td>Huddle start/join logs in workspace analytics</td>
      <td>Organizer + Admins</td>
    </tr>
    <tr>
      <td><strong>Live Keystrokes / Screen Capture</strong></td>
      <td>No (requires external MDM/EDR monitoring tool)</td>
      <td>No (requires external endpoint monitor)</td>
      <td>No</td>
    </tr>
  </tbody>
</table>

<h2>3. Turning Off Peer Read Receipts &amp; Limiting App Exposure</h2>
<p>While you cannot block corporate eDiscovery on a company-owned tenant, you can eliminate unnecessary peer-level pressure and personal-device leakage:</p>

<ol>
  <li><strong>Disable Read Receipts in Microsoft Teams:</strong> Open Teams &rarr; <strong>Settings (&hellip;) &rarr; Privacy &rarr; Read receipts</strong> and toggle it <strong>Off</strong>. This stops coworkers and managers from seeing the exact minute you read a 1-on-1 or small group message, even if an admin tenant allows user overrides.</li>
  <li><strong>Audit Microsoft Viva Insights &amp; Personalization:</strong> If your tenant includes Microsoft Viva Insights, visit <code>myanalytics.microsoft.com</code> (or the Viva Insights app inside Teams &rarr; <strong>Settings &rarr; Privacy</strong>) and opt out of optional personal productivity digests where admin policies permit user opt-outs.</li>
  <li><strong>Check Slack Analytics &amp; Status Visibility:</strong> Inside Slack &rarr; <strong>Preferences &rarr; Privacy &amp; visibility</strong>, minimize profile discoverability across external Slack Connect workspaces and disable automatic status integrations (like Calendar "In a meeting" syncs) if you prefer manual status control.</li>
  <li><strong>Keep Work Chat Off Personal Smartphones:</strong> Installing corporate Teams or Slack on your personal Android/iPhone frequently triggers Microsoft Intune App Protection Policies or full MDM enrollment—giving corporate IT inventory visibility or remote corporate-data wipe powers. Read our technical breakdown of <a href="/tech/can-your-employer-see-what-you-do-on-work-laptop">what employers can actually see on work devices</a> and keep personal messaging isolated on end-to-end encrypted apps like <a href="/social/signal-usernames-phone-number-privacy-pin-registration-lock">Signal with usernames</a>.</li>
</ol>

<h2>4. Understanding What "Mouse Jigglers" &amp; Status Hacks Get Wrong</h2>
<p>Remote workers frequently obsess over keeping their green <em>Available</em> dot active in Teams or Slack using hardware mouse jigglers or background scripts. From a technical telemetry perspective, green status dots are the weakest signal IT security teams rely on:</p>
<ul>
  <li><strong>Presence APIs vs. Productivity Audits:</strong> While Teams automatically switches your badge to <em>Away</em> after ~5 minutes of zero local keyboard/mouse input (or when your screen locks), Teams Admin Center does not provide managers a live "second-by-second green-dot timeline" out of the box. Instead, companies looking for idle fraud look at Entra ID sign-in timestamps, VPN traffic bursts, Git/Jira ticket activity, and actual Teams call/message counts.</li>
  <li><strong>Software Jigglers Trigger EDR Alerts:</strong> Installing unapproved mouse-jiggler apps or PowerShell keep-alive loops on a corporate laptop is immediately flagged by CrowdStrike, SentinelOne, or Microsoft Defender for Endpoint as unauthorized binary execution—creating far worse HR risk than an Away badge while grabbing coffee.</li>
  <li><strong>Focus &amp; Do Not Disturb Discipline:</strong> Rather than fighting presence badges with scripts, use Teams/Slack scheduled working hours and <em>Do Not Disturb</em> calendar blocks legitimately while keeping your work-device activity strictly work-focused.</li>
</ul>

<h2>5. Edge Cases: Slack Connect, External Guests &amp; AI Meeting Copilots</h2>
<ul>
  <li><strong>AI Meeting Transcriptions &amp; Copilot Recaps:</strong> In both Teams Copilot and Slack AI, joining a meeting where Transcription or Intelligent Recap is active records everything spoken—including informal side comments before a meeting officially starts—into searchable SharePoint/tenant logs. Always look for the banner indicating recording or live transcription is active.</li>
  <li><strong>Slack Connect &amp; Federated Teams Chats:</strong> When messaging an external vendor or client over Slack Connect or Teams External Access, <em>both</em> companies' compliance/retention policies can archive the thread. Even if your own employer disables exports, the partner company's Enterprise Grid tenant may log every line.</li>
  <li><strong>Work Laptop vs. Personal Browser Boundary:</strong> Never open personal Gmail, banking, WhatsApp Web, or job-search tabs on a corporate laptop running Teams—as MDM root certificates and EDR agents on the OS sit completely outside Teams' permissions and inspect browser traffic directly. Also check <a href="/social/linkedin-stealth-job-search-open-to-work-privacy-guide">LinkedIn stealth job-search hygiene</a> on personal devices only.</li>
  <li><strong>Offboarding &amp; Personal Device Wipe Risks:</strong> If you added a corporate Microsoft 365 account inside Apple Mail, Outlook mobile, or Teams on your personal handset, confirm whether your employer enrolled the device under full MDM versus App-level MAM. Upon resignation or layoff, full MDM lets IT issue a device-wide remote wipe, whereas MAM wipes only the corporate Teams/Outlook container.</li>
</ul>

<h2>6. Verification Checklist</h2>
<ul>
  <li>Treat every Teams DM, Private Channel, Huddle, and Slack thread identically to corporate email—never vent about management, HR, or legal matters there.</li>
  <li>Toggle <strong>Read receipts</strong> to <strong>Off</strong> inside Teams &rarr; <em>Settings &rarr; Privacy</em>.</li>
  <li>Remove corporate Teams/Slack from personal smartphones if Intune/MDM enrollment is required; use an isolated work profile or dedicated hardware instead.</li>
  <li>Watch for active AI transcription banners before speaking candidly in meetings.</li>
</ul>

<h2>Frequently Asked Questions</h2>
<h3>Can my boss or IT admin read my private 1-on-1 DMs in Microsoft Teams or Slack?</h3>
<p>Authorized compliance/eDiscovery admins in Microsoft 365 (via Microsoft Purview) and Slack Business+/Enterprise Grid (via Corporate Exports / Discovery APIs) can export 1-on-1 DMs and Private Channels—including edited or deleted messages if retention holds are active.</p>

<h3>Does Microsoft Teams monitor mouse clicks or take screenshots?</h3>
<p>Teams itself does not capture screenshots or log keystrokes, though it changes your status to Away after ~5 minutes of idle time and logs message/call totals and sign-in IPs. Separate MDM/EDR software on a company laptop, however, can monitor much more.</p>

<h3>What does turning off Read Receipts in Teams actually hide?</h3>
<p>It hides the 'Seen' eye icon from other chat participants in 1-on-1 and small group chats. It does not hide your online sign-in timestamps or message logs from Microsoft 365 administrators.</p>

<h3>Are Private Channels in Slack or Teams hidden from everyone?</h3>
<p>Private Channels are hidden from regular coworkers who were not invited, yet workspace owners and compliance admins with export/eDiscovery permissions can still inspect and archive them.</p>
""",
    },
    {
        "id": 496,
        "slug": "tiktok-shop-payment-card-data-harvesting-in-app-webview-risks",
        "title": "TikTok Shop & In-App Checkout Privacy: Virtual Cards, WebView Tracking & Address Exposure Risks (2026)",
        "metaTitle": "TikTok Shop Checkout Privacy: Virtual Cards & WebView Risks (2026)",
        "metaDescription": "Audit what TikTok Shop and TikTok's in-app WebView collect during checkout: card tokenization, merchant shipping address sharing, keystroke telemetry, and virtual card defenses.",
        "metaKeywords": "tiktok shop payment safety, tiktok in app browser keylogging, tiktok shop address privacy, virtual card tiktok shop, tiktok checkout data harvesting",
        "excerpt": "Checking out inside TikTok Shop or tapping an external ad inside TikTok's in-app browser exposes far more than your order total—linking your behavioral scroll fingerprint directly to real legal names, billing ZIPs, home shipping addresses, and merchant data brokers. Here is how to isolate TikTok Shop payments with virtual cards and lock down checkout telemetry.",
        "description": "Technical privacy audit of TikTok Shop checkout flows, in-app WebView JavaScript injection risks, merchant shipping address leakage, and virtual-card compartmentalization.",
        "publishedAt": "2026-12-02T13:40:00.000Z",
        "updatedAt": "2026-12-02T13:40:00.000Z",
        "category": CATEGORY,
        "tags": ["TikTok", "TikTok Shop", "Payment Privacy", "WebView", "Virtual Cards"],
        "author": ADITYA,
        "altImage": "Diagram of TikTok Shop in-app checkout data flows showing WebView telemetry, identity binding, merchant address sharing, and virtual card isolation",
        "svg_badge": "TIKTOK SHOP AUDIT",
        "svg_title_1": "TikTok Shop & WebView",
        "svg_title_2": "Checkout Privacy Lockdown",
        "svg_sub_1": "How in-app checkouts bind your pseudonymous scroll profile to real names,",
        "svg_sub_2": "billing cards, and home addresses—and how virtual cards limit blast radius.",
        "svg_cards": [
            {
                "title": "Identity Binding",
                "sub": "Graph De-Anonymization",
                "b1": "Links device ID to legal name",
                "b2": "Captures home delivery street",
                "b3": "Binds phone & email for alerts",
            },
            {
                "title": "WebView Risks",
                "sub": "In-App Browser Traps",
                "b1": "Injected JS observes taps",
                "b2": "Saves payment tokens in app",
                "b3": "Bypasses external ad blockers",
            },
            {
                "title": "Checkout Defense",
                "sub": "Zero-Leak Payments",
                "b1": "Use Apple/Google Pay or virtual",
                "b2": "Never check out in WebView",
                "b3": "Use alias email & PO/pickup box",
            },
        ],
        "diagram_title": "TikTok Shop & In-App Checkout Data Propagation Pipeline",
        "diagram_subtitle": "How in-app purchases fuse behavioral device fingerprints with real identity and sellers",
        "diagram_steps": [
            {
                "title": "Behavioral Feed",
                "line1": "App builds device fingerprint",
                "line2": "and interest vector pre-buy",
                "metric": "Pseudonymous Graph",
            },
            {
                "title": "In-App Checkout",
                "line1": "WebView or native shop form",
                "line2": "collects card, email & phone",
                "metric": "Identity Anchored",
            },
            {
                "title": "Merchant Handoff",
                "line1": "Shipping name, street & phone",
                "line2": "sent to 3rd-party seller",
                "metric": "External Data Copy",
            },
            {
                "title": "Compartment Fix",
                "line1": "Single-use virtual card +",
                "line2": "system browser + email alias",
                "metric": "Blast Radius Capped",
            },
        ],
        "diagram_takeaway": "Use virtual cards and external browsers for shopping—never save debit cards in TikTok Shop.",
        "faq": [
            {
                "title": "Is it safe to save my debit or credit card directly inside TikTok Shop?",
                "description": "Saving a primary debit card inside any social commerce app carries elevated risk: if your TikTok account is hijacked or if an in-app third-party checkout page is compromised, unauthorized purchases pull directly from checking funds. Always use Apple Pay, Google Pay, PayPal, or a single-use / merchant-locked virtual card rather than a raw debit card."
            },
            {
                "title": "Does TikTok's in-app browser inject tracking JavaScript when I visit outside stores?",
                "description": "Security researchers have documented that TikTok's iOS/Android in-app WebView injects JavaScript telemetry hooks capable of observing page interactions, link clicks, and inputs on external websites opened inside the app. Always tap the share/menu button and choose 'Open in Safari/Chrome/Firefox' before entering passwords or checkout details."
            },
            {
                "title": "What personal data does a third-party TikTok Shop seller receive when I order?",
                "description": "Third-party sellers and dropshippers typically receive your full recipient name, shipping street address, phone number (for courier labels), order items, and sometimes masked or direct contact info depending on fulfillment method—even if your public TikTok profile is anonymous."
            },
            {
                "title": "How do I delete saved payment cards and addresses from TikTok Shop?",
                "description": "Open TikTok -> Profile -> Shop / Orders -> Payment methods (or Settings and privacy -> Orders -> Payment methods) to remove stored cards, and clear saved shipping addresses under Address book."
            },
        ],
        "html": """
<p>Up until TikTok Shop launched native in-app checkouts, a cautious user could browse TikTok under a burner email alias and never reveal their legal name, home street address, or bank card. The moment you buy a discounted gadget through <strong>TikTok Shop</strong>—or tap an external ad inside TikTok's embedded browser—you permanently collapse that separation, binding years of algorithmic scroll telemetry directly to your legal identity, physical residence, and payment instrument.</p>

<p>Worse, checking out inside TikTok introduces three distinct attack surfaces: <strong>in-app WebView telemetry injection</strong>, <strong>unvetted third-party merchant address exposure</strong>, and <strong>persistent stored card tokens</strong> vulnerable to account takeover. Here is how to audit and compartmentalize every layer.</p>

<h2>1. How TikTok Shop &amp; In-App WebViews Fuse Your Identity</h2>
<p>Even if TikTok processes payment cards via PCI-compliant payment processors (such as Stripe, Adyen, or regional gateways), three privacy boundaries break during checkout:</p>

<ul>
  <li><strong>Permanent Identity Anchor:</strong> Your previously pseudonymous TikTok User ID and hardware fingerprint immediately receive your legal billing name, ZIP/postal code, verified delivery phone number, and exact residential street address.</li>
  <li><strong>In-App WebView JavaScript Injection:</strong> When you tap a "Shop Now" ad linking to an external Shopify or standalone merchant site, TikTok opens it inside its custom WebView rather than your system browser. Privacy audits by security researchers (including Felix Krause's InAppBrowser diagnostics) showed TikTok's iOS WebView injecting monitoring scripts capable of logging taps, page events, and input interactions—meaning you should never type passwords or raw credit card numbers inside any social app's built-in browser.</li>
  <li><strong>Third-Party Seller Data Proliferation:</strong> TikTok Shop hosts thousands of independent dropshippers and third-party warehouses. Each purchase transmits your recipient name, street address, and phone number to that external merchant and their shipping aggregator—creating secondary breach and spam-SMS vectors completely outside TikTok's control.</li>
</ul>

<figure class="my-6">
  <img src="/posts/tiktok-shop-payment-card-data-harvesting-in-app-webview-risks-diagram.svg" alt="Diagram of TikTok Shop in-app checkout data flows showing WebView telemetry, identity binding, merchant address sharing, and virtual card isolation" width="1200" height="460" />
  <figcaption>TikTok Shop checkout exposure: in-app WebViews and merchant order handoffs fuse behavioral scroll profiles with real-world cards and shipping addresses.</figcaption>
</figure>

<h2>2. Comparison: Payment Instruments &amp; Checkout Methods on TikTok</h2>
<table>
  <thead>
    <tr>
      <th>Payment / Checkout Method</th>
      <th>Exposes Real Card PAN?</th>
      <th>Susceptible to Account Takeover?</th>
      <th>Recommended Safety Rating</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Raw Debit Card Stored in App</strong></td>
      <td>High risk if WebView / merchant compromised</td>
      <td><strong>Yes</strong> (saved 1-tap purchases)</td>
      <td>Avoid completely</td>
    </tr>
    <tr>
      <td><strong>Raw Credit Card Stored in App</strong></td>
      <td>Moderate (protected by issuer chargeback)</td>
      <td>Yes if saved without re-auth</td>
      <td>Weak—avoid saving in-app</td>
    </tr>
    <tr>
      <td><strong>Apple Pay / Google Pay / PayPal</strong></td>
      <td>No (device/wallet tokenization)</td>
      <td>Requires biometric / wallet auth</td>
      <td>Good—shields raw card digits</td>
    </tr>
    <tr>
      <td><strong>Merchant-Locked / Single-Use Virtual Card</strong></td>
      <td>No (capped spend + instant lock)</td>
      <td>Zero post-checkout reuse</td>
      <td><strong>Best</strong>—pair with non-saved entry</td>
    </tr>
  </tbody>
</table>

<h2>3. Step-by-Step TikTok Shop &amp; Checkout Hardening</h2>
<p>If you already placed orders on TikTok Shop—or want to isolate future purchases cleanly—execute these five steps:</p>

<ol>
  <li><strong>Purge Stored Payment Cards &amp; Addresses:</strong>
    <ul>
      <li>Open TikTok &rarr; tap <strong>Profile &rarr; Menu (&equiv;) &rarr; Orders</strong> (or the <em>TikTok Shop</em> tab &rarr; Orders/Account icon).</li>
      <li>Open <strong>Payment methods</strong> and delete every saved credit/debit card or bank account token so a hijacked TikTok session cannot fire 1-tap orders.</li>
      <li>Open <strong>Address book</strong> and remove old or sensitive secondary addresses (such as workplace or family residences).</li>
    </ul>
  </li>
  <li><strong>Never Check Out Inside TikTok's In-App Browser:</strong> When tapping external merchant links from ads or creator bios, tap the <strong>Share / &hellip;</strong> button in the top corner and select <strong>Open in Browser</strong> (Safari, Chrome, Firefox, or Brave). Better yet, close TikTok and visit the store's domain directly inside a <a href="/apps/best-privacy-browsers-android-fingerprint-protection">privacy-hardened browser</a> so TikTok cannot observe checkout steps or attach affiliate link trackers.</li>
  <li><strong>Use Virtual Cards or Wallet Tokenization Only:</strong> Generate a single-use or merchant-locked virtual card with a strict dollar/rupee spend cap (via your bank's virtual card feature, Revolut, Privacy.com, or credit card issuer), or pay via Apple Pay / Google Pay so neither TikTok nor external merchants hold your real card number.</li>
  <li><strong>Isolate Contact &amp; Email Details:</strong> Assign a dedicated <a href="/apps/best-ephemeral-burner-email-alias-apps-simplelogin-addy-duckduckgo">email alias</a> for shopping receipts so merchant spam or data breaches cannot correlate back to your primary banking email. Where possible, deliver high-risk third-party orders to a locker, parcel pickup point, or PO box rather than your home apartment.</li>
  <li><strong>Lock Down TikTok Fingerprinting, Link Trackers &amp; 2FA:</strong> Combine checkout hygiene with our <a href="/social/tiktok-data-harvesting-fingerprinting-defense-guide">TikTok device-fingerprinting defense guide</a>, strip identity-leaking <code>_t=</code> / <code>_r=</code> share parameters as explained in our <a href="/social/tiktok-link-tracker-tracking-parameters-browser-sandbox-isolation">TikTok link-tracker teardown</a>, and enforce TOTP two-factor authentication under <em>Settings &amp; privacy &rarr; Security</em>.</li>
</ol>

<h2>4. Auditing TikTok Account Security &amp; Session Hijack Defenses</h2>
<p>Once a payment method or shipping address touches your TikTok account, an ordinary social-media account takeover turns directly into financial fraud. Harden TikTok's authentication plane so stolen passwords or SMS intercepts cannot place unauthorized orders:</p>
<ul>
  <li><strong>Migrate Off SMS 2FA to Authenticator TOTP:</strong> Open <strong>Profile &rarr; Menu (&equiv;) &rarr; Settings and privacy &rarr; Security &rarr; 2-step verification</strong>. Enable <strong>Authenticator app</strong> alongside password/passkey verification and switch <strong>Off</strong> SMS fallback so a SIM-swap attacker cannot hijack your login and check out using saved addresses.</li>
  <li><strong>Terminate Unrecognized Active Devices:</strong> Under <strong>Security &rarr; Manage devices</strong>, inspect every phone, emulator, or desktop browser holding an active TikTok session token and remove anything unfamiliar immediately.</li>
  <li><strong>Inspect Linked OAuth &amp; Third-Party Services:</strong> Under <strong>Security &rarr; Manage app permissions</strong>, revoke external photo editors, analytics trackers, or clip-downloader websites that no longer need OAuth access to your TikTok account.</li>
</ul>

<h2>5. Edge Cases: Refund Loops, Counterfeit Sellers &amp; Cross-Device Sync</h2>
<ul>
  <li><strong>Chargebacks &amp; Virtual Cards:</strong> Make sure your virtual card issuer supports refunds back to closed or paused single-use cards (most modern virtual card platforms route merchant refunds back to your underlying funding source even after locking the virtual card number against new charges).</li>
  <li><strong>Lookalike TikTok Ad Stores:</strong> A huge percentage of scam shops run promoted TikTok video ads pointing to disposable Shopify clones inside TikTok's WebView, harvesting card numbers and shipping details with zero intention of shipping goods. Opening the URL externally in a normal browser with safe-browsing checks—and searching the domain independently—catches lookalike scams before checkout.</li>
  <li><strong>Ad Personalization &amp; Off-TikTok Activity:</strong> Even if you never buy inside TikTok Shop, open <strong>Settings and privacy &rarr; Ads &rarr; Ad personalization</strong> and turn <strong>Off</strong> off-TikTok partner activity so external retail pixels don't feed your shopping history back into TikTok's ad auction.</li>
  <li><strong>Disabling Clipboard &amp; Contacts Harvesting:</strong> On iOS/Android OS settings for TikTok, deny <em>Contacts</em> permission permanently (and delete previously synced contacts inside TikTok &rarr; <em>Privacy &rarr; Sync contacts and Facebook friends</em>) and block pasteboard auto-reads so copied OTPs or crypto/bank strings never bleed into the app.</li>
</ul>

<h2>6. Verification Checklist</h2>
<ul>
  <li>Confirm zero raw credit or debit cards remain saved under <strong>TikTok Orders &rarr; Payment methods</strong>.</li>
  <li>Never enter passwords, banking credentials, or card numbers inside TikTok's built-in WebView—always choose <em>Open in Browser</em>.</li>
  <li>Use merchant-locked virtual cards or Apple/Google Pay tokenization alongside an isolated email alias.</li>
  <li>Enable TOTP 2FA inside TikTok Security settings and disable off-TikTok ad personalization.</li>
</ul>

<h2>Frequently Asked Questions</h2>
<h3>Is TikTok Shop safe to enter my debit card into?</h3>
<p>Entering a primary debit card directly into any in-app social marketplace is risky because debit breaches drain checking accounts directly and offer weaker fraud protections. Use Apple Pay, Google Pay, or a capped virtual credit card instead—and never leave cards saved in the app.</p>

<h3>Why shouldn't I check out inside TikTok's in-app browser?</h3>
<p>TikTok's embedded WebView operates outside your primary browser's tracker blockers and has been shown to inject event-monitoring JavaScript across external pages. Always open external store links in your standalone browser before logging in or paying.</p>

<h3>Do third-party sellers on TikTok Shop see my home address and phone number?</h3>
<p>Yes. Independent sellers and fulfillment partners receive your recipient name, shipping address, and delivery phone number to generate courier labels—even if your public TikTok profile uses a pseudonym.</p>

<h3>How do I remove saved cards from TikTok?</h3>
<p>Go to <strong>Profile &rarr; Menu (&equiv;) &rarr; Orders &rarr; Payment methods</strong>, select each stored payment instrument, and delete it.</p>
""",
    },
]

if __name__ == "__main__":
    validate_svg_limits(POSTS)
    planned_routes = json.load(open("scripts/planned_routes_60.json", encoding="utf-8"))
    save_batch(POSTS, valid_new_routes=planned_routes)
