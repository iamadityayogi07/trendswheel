import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rich_post_helper import save_batch, strip_tags, count_words

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(os.path.join(ROOT, "scripts", "planned_routes_60_howto_social.json"), encoding="utf-8") as fp:
    PLANNED_ROUTES = json.load(fp)

CATEGORY = {"name": "Social", "slug": "social"}
ADITYA = {"name": "Aditya Yogi", "slug": "aditya-yogi"}
DEEPAK = {"name": "Deepak Singh", "slug": "deepak-singh"}


def check_svg_limits(posts):
    """Validate all SVG text slot lengths against rich_post_helper bounds."""
    errs = []
    for p in posts:
        pid = p["id"]
        if len(p["svg_badge"]) > 22:
            errs.append(f"{pid} svg_badge ({len(p['svg_badge'])}): {p['svg_badge']}")
        if len(p["svg_title_1"]) > 38:
            errs.append(f"{pid} svg_title_1 ({len(p['svg_title_1'])}): {p['svg_title_1']}")
        if len(p["svg_title_2"]) > 38:
            errs.append(f"{pid} svg_title_2 ({len(p['svg_title_2'])}): {p['svg_title_2']}")
        if len(p["svg_sub_1"]) > 78:
            errs.append(f"{pid} svg_sub_1 ({len(p['svg_sub_1'])}): {p['svg_sub_1']}")
        if len(p["svg_sub_2"]) > 78:
            errs.append(f"{pid} svg_sub_2 ({len(p['svg_sub_2'])}): {p['svg_sub_2']}")
        assert len(p["svg_cards"]) == 3
        for idx, c in enumerate(p["svg_cards"]):
            if len(c["title"]) > 18:
                errs.append(f"{pid} card {idx} title '{c['title']}': {len(c['title'])}")
            if len(c["sub"]) > 24:
                errs.append(f"{pid} card {idx} sub '{c['sub']}': {len(c['sub'])}")
            for bk in ("b1", "b2", "b3"):
                if len(c[bk]) > 32:
                    errs.append(f"{pid} card {idx} {bk} '{c[bk]}': {len(c[bk])}")
        if len(p["diagram_title"]) > 65:
            errs.append(f"{pid} diagram_title ({len(p['diagram_title'])}): {p['diagram_title']}")
        if len(p["diagram_subtitle"]) > 95:
            errs.append(f"{pid} diagram_subtitle ({len(p['diagram_subtitle'])}): {p['diagram_subtitle']}")
        if len(p["diagram_takeaway"]) > 95:
            errs.append(f"{pid} diagram_takeaway ({len(p['diagram_takeaway'])}): {p['diagram_takeaway']}")
        assert len(p["diagram_steps"]) == 4
        for idx, s in enumerate(p["diagram_steps"]):
            if len(s["title"]) > 20:
                errs.append(f"{pid} step {idx} title '{s['title']}': {len(s['title'])}")
            if len(s["line1"]) > 29:
                errs.append(f"{pid} step {idx} line1 '{s['line1']}': {len(s['line1'])}")
            if len(s["line2"]) > 29:
                errs.append(f"{pid} step {idx} line2 '{s['line2']}': {len(s['line2'])}")
            if len(s["metric"]) > 25:
                errs.append(f"{pid} step {idx} metric '{s['metric']}': {len(s['metric'])}")
    if errs:
        print("SVG ERRORS:\n" + "\n".join(errs))
    return errs


def check_meta_and_word_counts(posts):
    """Validate metadata lengths, quotes, tags, word counts, and internal link counts."""
    errs = []
    for p in posts:
        pid = p["id"]
        if '"' in p["title"]:
            errs.append(f"{pid} title contains double quotes")
        if '"' in p["metaTitle"]:
            errs.append(f"{pid} metaTitle contains double quotes")
        if '"' in p["metaDescription"]:
            errs.append(f"{pid} metaDescription contains double quotes")
        if "<h1" in p["html"].lower():
            errs.append(f"{pid} html contains h1")
        if "<aside" in p["html"].lower():
            errs.append(f"{pid} html contains aside")
        if not (50 <= len(p["metaTitle"]) <= 68):
            errs.append(f"{pid} metaTitle len {len(p['metaTitle'])} out of 50-68")
        if not (145 <= len(p["metaDescription"]) <= 160):
            errs.append(f"{pid} metaDescription len {len(p['metaDescription'])} out of 145-160")
        desc_w = len(strip_tags(p["description"]).split())
        exc_w = len(strip_tags(p["excerpt"]).split())
        m_first_p = re.search(r"<p[^>]*>([\s\S]*?)</p>", p["html"])
        first_p_w = len(strip_tags(m_first_p.group(1)).split()) if m_first_p else 0
        total_w = count_words(p["html"])
        links = re.findall(r'href="(/[^"#?]+)', p["html"])
        print(
            f"Pre-check #{pid}: desc={desc_w}w, excerpt={exc_w}w, first_p={first_p_w}w, "
            f"total={total_w}w, links={len(links)}, metaTitle={len(p['metaTitle'])}c, metaDesc={len(p['metaDescription'])}c"
        )
        if not (90 <= desc_w <= 105):
            errs.append(f"{pid} description words {desc_w} out of 90-105")
        if not (90 <= exc_w <= 105):
            errs.append(f"{pid} excerpt words {exc_w} out of 90-105")
        if not (90 <= first_p_w <= 115):
            errs.append(f"{pid} first <p> words {first_p_w} out of 90-115")
        if total_w < 1660:
            errs.append(f"{pid} total html words {total_w} < 1660")
        if not (4 <= len(links) <= 6):
            errs.append(f"{pid} internal links {len(links)} out of 4-6")
    if errs:
        print("META/WORD ERRORS:\n" + "\n".join(errs))
    return errs


POSTS = [
    {
        "id": 782,
        "slug": "steam-api-scam-trade-hijack-qr-login-family-view-security-guide",
        "title": "Steam API Scam & Trade Hijack Defense: QR Phishing & Family View Locks",
        "metaTitle": "Steam API Scam & Trade Hijack Fix: QR Login & Family View",
        "metaDescription": "Stop CS2, Dota 2, and TF2 Steam API scams. Revoke rogue Web API keys, spot fake Faceit QR logins, clear authorized devices, and lock trades with Family View.",
        "metaKeywords": "steam api scam trade hijack, steamcommunity dev apikey revoke, steam qr login phishing, faceit cup tournament scam, accidental report steam admin discord, steam family view trade lock, cs2 inventory hijack defense",
        "description": "High-value CS2, Dota 2, and Team Fortress 2 inventories are routinely drained through Steam Web API scams, fake Faceit tournament portals, and accidental report Discord admin social engineering. Attackers trick players into scanning a spoofed Steam Guard QR code or logging into a browser-in-the-browser OpenID overlay, silently registering an API key at steamcommunity.com/dev/apikey. When you send an item to a friend or skin site, the hijack bot cancels the genuine trade and clones an identical-looking offer you blindly confirm on mobile. Defend your Steam account by revoking unauthorized API keys, pruning Authorized Devices, checking QR geolocation prompts, and enforcing a Steam Family View PIN.",
        "excerpt": "Steam skin traders and CS2 players rarely lose inventories to brute-force password guessing; they lose them to Steam Web API hijacks and QR phishing traps. Fake tournament invites like faceit-cup mirrors or urgent Discord messages claiming someone accidentally reported your account for duplicated items steal an active session token and generate a silent API key. That key allows automated bots to monitor outgoing trades, cancel legitimate offers, and swap in clone accounts right before you tap Confirm in Steam Guard. Learn how to inspect steamcommunity.com/dev/apikey, clear Authorized Devices, read QR login warnings, and lock trading behind a Steam Family View PIN.",
        "publishedAt": "2026-12-13T02:15:00.000Z",
        "updatedAt": "2026-12-13T02:15:00.000Z",
        "category": CATEGORY,
        "tags": ["Steam Security", "CS2 Trading", "API Scam", "QR Phishing", "Family View", "Gaming OPSEC"],
        "author": ADITYA,
        "altImage": "Four-stage defensive workflow stopping Steam API trade hijacks from fake tournament QR phishing, silent dev API key creation, trade offer swapping, to Family View PIN locks",
        "svg_badge": "GAMING SECURITY",
        "svg_title_1": "Steam API Trade Hijack",
        "svg_title_2": "QR & Family View Defense",
        "svg_sub_1": "Stop fake Faceit tournament links, Discord report scams, and silent",
        "svg_sub_2": "steamcommunity.com/dev/apikey bots from hijacking mobile trade offers.",
        "svg_cards": [
            {
                "title": "Phishing Entry",
                "sub": "Fake Login & QR Traps",
                "b1": "Spoofed faceit-cup portals",
                "b2": "Accidental report Discord DMs",
                "b3": "Browser-in-browser OpenID box",
            },
            {
                "title": "API Key Hijack",
                "sub": "Silent Trade Intercept",
                "b1": "Registers dev/apikey silently",
                "b2": "Cancels real outgoing offers",
                "b3": "Clones friend avatar & level",
            },
            {
                "title": "Lockdown Stack",
                "sub": "Revoke & Enforce PIN",
                "b1": "Clear Authorized Devices",
                "b2": "Revoke Steam Web API Key",
                "b3": "Enable Family View Trade PIN",
            },
        ],
        "diagram_title": "Stopping Steam Web API Scams & Trade Offer Hijacks",
        "diagram_subtitle": "How stolen QR sessions register silent API keys to swap trades and how Family View blocks theft",
        "diagram_takeaway": "A Steam API key cancels real trades and sends lookalike bot swaps before mobile confirmation.",
        "diagram_steps": [
            {
                "title": "1. Session Lure",
                "line1": "Fake Faceit vote or Discord",
                "line2": "Steam Guard QR scan phish",
                "metric": "Auth Cookie Captured",
            },
            {
                "title": "2. Silent API Key",
                "line1": "Bot opens /dev/apikey",
                "line2": "Binds domain to read trades",
                "metric": "Persistent API Access",
            },
            {
                "title": "3. Trade Swap",
                "line1": "Cancels real outgoing offer",
                "line2": "Sends clone bot offer back",
                "metric": "Same Avatar & Nickname",
            },
            {
                "title": "4. Hardening Fix",
                "line1": "Deauthorize all devices",
                "line2": "Revoke key + Family PIN",
                "metric": "Inventory Trade-Locked",
            },
        ],
        "faq": [
            {
                "title": "Can a Steam Web API Key by itself confirm or send trades without Steam Guard?",
                "description": "No. A Steam Web API key cannot bypass Steam Guard Mobile Authenticator confirmations on its own. Instead, attackers use the API key (or a hijacked session) to watch your outgoing trade offers in real time, cancel the legitimate offer to your friend or marketplace bot, and immediately send an identical-looking offer from a throwaway bot account mimicking the recipient's avatar, Steam level, and display name so you confirm the wrong trade on your phone."
            },
            {
                "title": "Why does the accidental report Steam Admin Discord scam ask me to show purchase receipts or delete friends?",
                "description": "Fake Steam Support admins on Discord or Steam chat ask for purchase receipts, screenshots of your Steam Guard code, or your trade history so they can pass Valve recovery verification or socially engineer you into scanning a live QR login code under the guise of verifying account ownership. Legitimate Valve moderators never contact users on Discord, Telegram, or Steam chat, and never demand item trades to validate whether skins are duplicated."
            },
            {
                "title": "Does changing my Steam password automatically revoke a rogue Steam Web API key?",
                "description": "Not always immediately if existing sessions or API keys were already registered unless you explicitly visit steamcommunity.com/dev/apikey to revoke the active key and click Deauthorize all other devices under Account Details -> Manage Steam Guard. Always perform all three actions in sequence: deauthorize devices first, change your password, and revoke the Web API key."
            },
            {
                "title": "How does Steam Family View protect CS2, Dota 2, and TF2 items if my session cookie is stolen?",
                "description": "Steam Family View locks Store, Community Market, Friends, and Inventory/Trade access behind an independent 4-digit PIN that is not stored in your browser login cookie alone. Even if malware or a phishing page grabs your web session, automated trade hijack scripts hit a PIN gate before touching Community Market listings or initiating trade windows unless you unlock Family View."
            },
            {
                "title": "How can I spot a Browser-in-the-Browser (BitB) fake Steam OpenID login window?",
                "description": "A genuine Steam OpenID window is a separate OS browser popup whose address bar you can drag outside the parent tab and whose TLS certificate belongs to steamcommunity.com. If the popup cannot be dragged past the edge of the webpage, shows an unselectable address bar, or lacks your already-signed-in Steam session (asking for username, password, and QR scan even though steamcommunity.com is logged in on another tab), close the tab immediately."
            }
        ],
        "html": r"""<p class="lead">High-value CS2 knives, Dota 2 arcanas, and TF2 unusuals are rarely stolen via password guessing; attackers drain them through <strong>Steam Web API scams</strong>, spoofed Faceit portals, and fake Discord admin threats. Once tricked into scanning a phishing <strong>Steam Guard QR login</strong> or fake OpenID popup, an automated script generates a key at <code>steamcommunity.com/dev/apikey</code>. Whenever you later trade with a friend or marketplace, the bot cancels your real offer and swaps in a cloned trade you blindly approve. Revoking API keys, clearing Authorized Devices, and enforcing a <strong>Steam Family View PIN</strong> shuts down this hijack pipeline completely.</p>

<figure class="my-6"><img src="/posts/steam-api-scam-trade-hijack-qr-login-family-view-security-guide-diagram.svg" alt="Four-stage defensive workflow stopping Steam API trade hijacks from fake tournament QR phishing, silent dev API key creation, trade offer swapping, to Family View PIN locks" width="1200" height="460" /><figcaption>How Steam API trade hijacks capture sessions via QR phishing and swap outgoing offers, plus the exact recovery order.</figcaption></figure>

<h2>How Fake Tournament Sites and Discord Admin Scams Capture Your Session</h2>
<p>Most Steam inventory thefts start with a familiar social hook rather than an exploit against Valve servers. A hijacked account on your own Steam Friends list—often someone you played Counter-Strike 2 or Dota 2 with weeks earlier—messages you asking for a fifth player in an upcoming qualifier or asks you to upvote their team logo on a realistic-looking tournament site such as <code>faceit-cup[.]net</code>, <code>esl-qualifier[.]org</code>, or a spoofed skin-rating portal.</p>
<p>When you click <em>Sign in through Steam</em> on that phishing page, two technical tricks bypass your normal skepticism:</p>
<ul>
  <li><strong>Browser-in-the-Browser (BitB) OpenID Spoofing:</strong> Instead of redirecting to the genuine <code>https://steamcommunity.com/openid/login</code> endpoint, the attacker renders an HTML/CSS fake browser window inside the webpage. Because it draws its own fake address bar displaying <code>steamcommunity.com</code> with a padlock icon, users ignore the real browser URL bar behind it.</li>
  <li><strong>Live Steam Guard QR Code Relaying:</strong> Modern Steam phishing kits embed a live proxy that pulls a real QR login token from Valve servers for your browser session. When you scan that QR code with the Steam Mobile App, you are not logging into a tournament site—you are authorizing the attacker's remote headless browser session on Valve's own authentication backend.</li>
</ul>
<p>A parallel lure operates entirely through chat: the <strong>accidental report scam</strong>. A stranger (or compromised friend) messages you on Steam or Discord claiming they mistakenly reported your account for duplicated or scammed items and telling you to message a specific <em>Valve/Steam Moderator</em> on Discord before an automated ban triggers within two hours. That fake admin displays fabricated Valve employee certificates, asks for your purchase history screenshots, and pushes you to scan a QR code or trade items to a <em>database verification bot</em>—straight into their wallet.</p>

<div class="callout"><strong>Real Steam OpenID Rule:</strong> If you are already signed into <code>steamcommunity.com</code> inside your browser, legitimate third-party sites (Faceit, Buff, CSFloat, Skinport) show your existing Steam avatar and a single <em>Sign In</em> button—they never ask you to re-enter your password or scan a fresh QR code inside a popup window.</div>

<h2>Inside the Steam Web API Key Trade Hijack Mechanics</h2>
<p>Many players assume that losing an API key lets thieves instantly drain items without touching Steam Guard. That misconception causes victims to misunderstand why their items vanish <em>during</em> a trade they initiated themselves. Here is the exact sequence that happens after an attacker obtains a valid session cookie or Steam Web API Key:</p>
<ol>
  <li><strong>Silent API Key Registration:</strong> Using your stolen session cookie, the attacker's automation navigates to <code>https://steamcommunity.com/dev/apikey</code> and registers a 32-character hexadecimal Web API key tied to an arbitrary domain string (for example, <code>localhost</code> or a random string). Valve does not send an email or push alert when an API key is created on an already-authenticated session.</li>
  <li><strong>Continuous Offer Polling:</strong> Even if you do not trade for days or weeks, the hijacker's backend polls the <code>IEconService/GetTradeOffers</code> endpoint continuously waiting for you to create an outgoing trade offer—whether sending a knife to a friend or depositing skins onto a legitimate trading site.</li>
  <li><strong>Automated Cancellation and Clone Swap:</strong> The second you submit an outgoing trade offer and open the Steam Mobile App to confirm it, the attacker's script uses your session/API access to <strong>cancel your real offer</strong>, deletes or blocks the real friend temporarily, changes a throwaway bot account's display name, avatar, and Steam profile summary to match your friend or marketplace bot, and dispatches an identical trade offer requesting the exact same skins for nothing in return.</li>
  <li><strong>Human Confirmation Blindness:</strong> Because you expect a confirmation prompt in the Steam Mobile App's <em>Confirmations</em> tab seconds after clicking <em>Send Offer</em>, you tap <em>Confirm Trade</em> without realizing the original offer was canceled two seconds earlier and replaced by the clone bot's offer.</li>
</ol>

<table>
  <thead>
    <tr>
      <th>Attack Stage</th>
      <th>What the Attacker Sees / Controls</th>
      <th>Visible Symptom on Your Account</th>
      <th>Exact Defensive Countermeasure</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Fake Tournament / BitB Login</td>
      <td>Captures live QR approval or session cookies</td>
      <td>Popup cannot be dragged outside browser tab; asks for password even when already logged in</td>
      <td>Close tab; verify by opening <code>steamcommunity.com</code> manually in a new tab</td>
    </tr>
    <tr>
      <td>Steam Guard QR Phish</td>
      <td>Full authenticated web session on attacker VPS</td>
      <td>Steam app confirmation screen shows unfamiliar city/country geolocation</td>
      <td>Tap <strong>Cancel</strong> immediately if city/ISP does not match your physical device</td>
    </tr>
    <tr>
      <td><code>/dev/apikey</code> Registration</td>
      <td>Reads trade offers, friend lists, and cancels pending offers</td>
      <td>Non-empty key string &amp; unfamiliar domain at <code>steamcommunity.com/dev/apikey</code></td>
      <td>Click <strong>Revoke My Steam Web API Key</strong> after clearing Authorized Devices</td>
    </tr>
    <tr>
      <td>Trade Clone Bot Swap</td>
      <td>Mirrors recipient avatar, name, and level during mobile confirm</td>
      <td>Original offer appears in Sent Offers as <em>Canceled</em>; friend looks offline or blocked</td>
      <td>Compare recipient join date, Steam level, and trade token before tapping Confirm</td>
    </tr>
    <tr>
      <td>Discord Fake Admin Lure</td>
      <td>Social engineering for purchase receipts &amp; QR scans</td>
      <td>Urgent ban threats requiring Discord DMs or verification item transfers</td>
      <td>Block immediately; Valve staff only communicate inside official Steam Support tickets</td>
    </tr>
  </tbody>
</table>

<h2>Step-by-Step Emergency Recovery Order (Do Not Skip Sequence)</h2>
<p>If you suspect you scanned a dodgy QR code, logged into a fake Faceit site, or clicked an unknown link in Steam chat, changing your password alone leaves existing login tokens alive—and revoking your API key before killing the attacker's session lets their script re-create a new API key two seconds later. Execute these steps in strict order from a clean device:</p>
<ol>
  <li><strong>Deauthorize All Devices First:</strong> Open the official Steam client or browse directly to <code>https://store.steampowered.com/twofactor/manage</code> (or click your username &rarr; <em>Account details</em> &rarr; <em>Manage Steam Guard</em>). Inspect the <strong>Authorized Devices</strong> list for unfamiliar Windows/Linux headless sessions or foreign IP locations, then click <strong>Deauthorize all devices</strong>. This immediately invalidates every active web session token and refresh cookie, including the attacker's VPS session.</li>
  <li><strong>Change Your Steam Password Immediately:</strong> Still inside <em>Account details</em>, update your Steam password to a unique 16+ character passphrase generated inside a dedicated manager—see our <a href="/how-to/how-to-migrate-chrome-edge-passwords-to-bitwarden-keepassxc-safely">password manager migration guide</a> if you still reuse passwords across gaming forums.</li>
  <li><strong>Revoke Any Unknown Steam Web API Key:</strong> Navigate manually to <code>https://steamcommunity.com/dev/apikey</code>. If a 32-character key and domain name appear when you never built Steam developer tools yourself, click <strong>Revoke My Steam Web API Key</strong>. Refresh the page afterward to confirm it returns to the empty registration prompt.</li>
  <li><strong>Audit Blocked Users and Trade History:</strong> Hijack bots frequently block real friends so you do not notice their warning DMs while a trade swap runs. Open <em>Friends &rarr; Blocked</em> to unblock legitimate contacts, and inspect <em>Inventory &rarr; Trade Offers &rarr; Sent Offers</em> for suspicious canceled trades.</li>
  <li><strong>Check Malware Persistence on Windows:</strong> If you downloaded a fake tournament anti-cheat or Discord voice fix <code>.exe</code> alongside the phishing link, deauthorizing devices will not help until the infostealer is removed. Scan for rogue startup entries and review our <a href="/social/discord-token-stealers-qr-login-scams-account-recovery">Discord token stealer and QR login defense guide</a> to clean Chromium cookie stealers at the OS level.</li>
</ol>

<h2>Reading Steam Guard QR Confirmation Screens Like a Security Analyst</h2>
<p>Valve upgraded the Steam Mobile App login prompt specifically to expose remote QR phishing proxies, yet most gamers tap <em>Approve</em> automatically out of habit. Whenever you scan a QR code or approve a login notification inside the Steam Mobile App, check three indicators before swiping:</p>
<ul>
  <li><strong>Geolocation Map &amp; City/ISP Label:</strong> Steam renders an approximate map pin and city/country name for the requesting IP address. If you are sitting in Pune, London, or Chicago on your desktop PC, and the mobile confirmation shows an unfamiliar data-center city (such as Frankfurt, Amsterdam, Moscow, or Singapore), tap <strong>Cancel</strong> immediately—a remote attacker relayed that QR token from a VPS.</li>
  <li><strong>Why Are You Scanning a QR Code on a Third-Party Site?</strong> Legitimate sites using Steam OpenID redirect your browser to <code>steamcommunity.com</code>. If you are already logged in there, you never scan a QR code to join a CS2 cup or check skin prices.</li>
  <li><strong>Steam Guard Recovery Code Backup:</strong> Write your <code>R</code>-prefixed Steam Guard revocation code onto physical paper or store it in an encrypted vault, never as a plaintext screenshot on your desktop where infostealers sweep images. For broader account resilience, review our <a href="/social/social-media-2fa-lockdown-hardware-security-keys-totp-guide">2FA lockdown and backup hygiene walkthrough</a>.</li>
</ul>

<h2>Using Steam Family View PIN as a Zero-Cost Trading Firewall</h2>
<p>Few CS2 or Dota 2 players realize that <strong>Steam Family View</strong>—originally built for parental controls—functions as one of the strongest anti-hijack locks available on Steam. Even if a browser cookie stealer grabs an active session or an unauthorized user sits down at an unlocked PC, Family View blocks access to Store purchases, Community Market listings, Friends chat, and trading until a separate 4-digit PIN is entered.</p>
<p>Configure Family View strictly for security hardening:</p>
<ol>
  <li>Open Steam Desktop &rarr; <strong>Steam &rarr; Settings &rarr; Family</strong> (or on Steam Web, <em>Account Details &rarr; Family View</em>) and launch <strong>Manage Family View</strong>.</li>
  <li>Select <em>Only games I choose</em> or allow your full library under <em>Library content</em> so gameplay itself stays uninterrupted, while leaving <strong>Steam Store</strong>, <strong>Community-generated content</strong>, <strong>Friends, Chat, and Groups</strong>, and <strong>Online Profile, Screenshots, and Achievements</strong> unchecked (locked) or selectively unlocked only when needed. Most critically, keep Community/Market/Trading locked behind the PIN by default.</li>
  <li>Assign a dedicated 4-digit PIN completely unrelated to your phone passcode or birth year, and verify a separate recovery email address that is protected by hardware or TOTP 2FA.</li>
  <li>Whenever you genuinely intend to trade skins or list an item on the Steam Community Market, click the green Family View icon in the top-right corner of the Steam header, enter your PIN to unlock trading for that session, complete your verified offer, and re-lock Family View immediately afterward.</li>
</ol>
<p>When paired with Steam's <strong>Trade Protection</strong> hold behaviors and careful verification of recipient profiles inside Mobile Confirmations (matching exact Steam Level, account creation year, and original trade comment), Family View ensures silent background scripts hit a hard authorization wall instead of draining thousands of dollars in skins.</p>

<h2>Browser Profile Isolation for Skin Traders and Competitive Players</h2>
<p>If you regularly sign into third-party CS2 marketplaces, Faceit hubs, or tournament brackets, never do so inside the same browser profile where you store banking sessions, email logins, or primary Steam credentials. Create a dedicated browser container or separate Chrome/Firefox profile strictly for gaming marketplaces—as detailed in our <a href="/how-to/how-to-split-personal-work-chrome-firefox-profiles-containers-cleanly">browser profile and container isolation guide</a>—and bookmark the real URLs for Steam, Faceit, and verified skin sites instead of clicking links pasted inside Discord DMs or Steam group comments. Also remember that phishing lures often overlap across platforms; reviewing <a href="/how-to/how-to-spot-phishing-email-avoid-scams-2026">modern phishing inspection techniques</a> helps you catch lookalike domains such as Punycode homographs (for example, Cyrillic characters masquerading as Latin letters in <code>steamcommunity</code>) before a single keystroke leaves your keyboard.</p>

<pre><code># Quick sanity check inside your browser URL bar before approving any Steam login:
1. Drag the Steam OpenID login popup away from the main site window.
   -&gt; Cannot leave the viewport? It is a fake CSS BitB overlay. Close immediately.
2. Open a fresh tab manually to: https://steamcommunity.com/dev/apikey
   -&gt; Unexpected 32-char key present? Deauthorize all devices first, then revoke key.
3. Open: https://store.steampowered.com/twofactor/manage
   -&gt; Audit Authorized Devices &amp; remove unknown Linux/Windows browser sessions.</code></pre>""",
    },
    {
        "id": 783,
        "slug": "discord-server-verification-bots-oauth-join-servers-for-you-risks",
        "title": "Discord Verification Bot Scams: OAuth2 Join Servers Scope & Fake Captcha Traps",
        "metaTitle": "Discord Verification Scams: OAuth2 guilds.join & Fake Captcha",
        "metaDescription": "Stop Discord verification scams abusing the Join servers for you (guilds.join) OAuth2 scope, bookmarklet stealers, and fake Win+R mshta Captcha lures.",
        "metaKeywords": "discord verification bot scam, join servers for you guilds.join, discord authorized apps revoke, fake discord captcha mshta powershell, discord bookmarklet token stealer, discord oauth2 security, clickfix discord scam",
        "description": "Joining a crypto, gaming, or NFT Discord server often leads to a Verify to unlock channels portal demanding an external Discord OAuth2 authorization or an interactive human verification page. When you approve the innocent-looking Join servers for you (guilds.join) OAuth2 scope, shady networks gain permanent permission to pull your account into spam, NSFW, or scam servers months later even after you leave the original community. Worse, fake Verify human Discord Captcha portals now deploy ClickFix Win+R mshta or PowerShell clipboard payloads and bookmarklet token stealers. Learn how to audit and prune Settings -> Authorized Apps safely without compromising your account.",
        "excerpt": "Fake Discord verification gates have evolved far beyond simple phishing logins. Many legitimate-looking servers push new members toward external Verify portals requesting the Discord OAuth2 guilds.join permission—listed simply as Join servers for you—allowing automated botnets to force-add your account into dozens of spam, crypto-drainer, or NSFW servers indefinitely. Even more dangerous are fake Discord Captcha pages tricking users into dragging bookmarklets or pasting Win+R mshta and PowerShell commands from their clipboard to prove they are human. Inspect Discord OAuth2 consent screens properly and clean out risky integrations via Settings -> Authorized Apps.",
        "publishedAt": "2026-12-13T02:05:00.000Z",
        "updatedAt": "2026-12-13T02:05:00.000Z",
        "category": CATEGORY,
        "tags": ["Discord Security", "OAuth2", "guilds.join", "ClickFix Malware", "Authorized Apps", "Token Stealer"],
        "author": ADITYA,
        "altImage": "Four-stage breakdown of Discord server verification bot risks from guilds.join OAuth2 scope abuse and fake Win+R mshta Captcha malware to Authorized Apps pruning",
        "svg_badge": "DISCORD SECURITY",
        "svg_title_1": "Discord Verification Scams",
        "svg_title_2": "OAuth2 & Fake Captcha Defense",
        "svg_sub_1": "Why Join servers for you (guilds.join) drags you into scam servers and how",
        "svg_sub_2": "fake Win+R mshta Captcha traps & bookmarklets steal active Discord tokens.",
        "svg_cards": [
            {
                "title": "OAuth2 Scope Abuse",
                "sub": "guilds.join Permission",
                "b1": "Listed as Join servers for you",
                "b2": "Pulls account into 100+ servers",
                "b3": "Triggers mass spam & server bans",
            },
            {
                "title": "Fake Captcha Traps",
                "sub": "ClickFix & Bookmarklets",
                "b1": "Win+R -> mshta / PowerShell",
                "b2": "Drag-to-bookmarklet JS hijack",
                "b3": "Extracts localStorage token",
            },
            {
                "title": "Authorized Audit",
                "sub": "Prune & Sandbox Cleanly",
                "b1": "Revoke under Authorized Apps",
                "b2": "Deauthorize guilds.join bots",
                "b3": "Never run clipboard shell cmds",
            },
        ],
        "diagram_title": "Discord Server Verification Portals: OAuth2 vs Malware Traps",
        "diagram_subtitle": "Distinguishing safe Discord native onboarding from guilds.join abuse and ClickFix shell lures",
        "diagram_takeaway": "A Discord verification check never needs guilds.join permission or OS clipboard commands.",
        "diagram_steps": [
            {
                "title": "1. Verify Gate",
                "line1": "Locked channel links outside",
                "line2": "Fake Wick/Pandora/Captcha UI",
                "metric": "Social Engineering Hook",
            },
            {
                "title": "2. Scope or Shell",
                "line1": "Requests guilds.join OAuth",
                "line2": "Or Win+R PowerShell/mshta",
                "metric": "Persistent Control Point",
            },
            {
                "title": "3. Account Abuse",
                "line1": "Forced into NSFW/scam guilds",
                "line2": "Or infostealer grabs token",
                "metric": "Trust & Safety Risk",
            },
            {
                "title": "4. OAuth2 Purge",
                "line1": "Settings -> Authorized Apps",
                "line2": "Revoke guilds.join & new PW",
                "metric": "Clean Zero-Trust State",
            },
        ],
        "faq": [
            {
                "title": "What does the Join servers for you (guilds.join) Discord OAuth2 permission actually allow?",
                "description": "Granting guilds.join lets an external web application store an OAuth2 refresh token and silently call Discord's Add Guild Member API whenever it chooses—force-joining your Discord account into new servers without showing another prompt. Scammers sell or reuse lists of authorized tokens to inflate member counts on malicious crypto, phishing, or NSFW servers, which can also consume your 100-server cap or trigger Discord anti-spam suspensions."
            },
            {
                "title": "Why would a Discord server ask for Join servers for you during verification?",
                "description": "Most servers that request guilds.join during verification claim it is for backup server restoration if the main server gets nuked. In practice, shady operators abuse backup bots to herd verified users into unrelated promotional or scam servers—or sell the underlying bot token altogether. Legitimate verification only needs Discord's built-in Onboarding/Rules Screening or at most the identify scope."
            },
            {
                "title": "How does the fake Discord Captcha Win+R mshta or PowerShell scam work?",
                "description": "Known as a ClickFix attack, a spoofed Verify Human webpage mimics Cloudflare Turnstile or hCaptcha and instructs you to press Win+R, paste with Ctrl+V, and press Enter to complete verification. When you clicked Verify on the webpage, JavaScript secretly copied an obfuscated mshta.exe or PowerShell command onto your clipboard that downloads and executes an infostealer on your Windows PC."
            },
            {
                "title": "Does revoking an app in Discord Settings -> Authorized Apps remove me from servers it already joined?",
                "description": "No. Clicking Deauthorize inside Settings -> Authorized Apps revokes the app's OAuth2 access token so it cannot pull your account into additional servers in the future, nor read your updated profile data. You still need to manually right-click and leave any unwanted servers the bot already forced you to join."
            },
            {
                "title": "Can a bookmarklet verification step steal my Discord account even if I have 2FA enabled?",
                "description": "Yes. Dragging a Verify Me button to your bookmarks bar and clicking it on Discord Web executes arbitrary JavaScript in your authenticated browser context, reading your live Discord authentication token or triggering email/password swaps. Because a session token is already post-2FA, stealing it lets attackers send spam DMs across your friends list without triggering an Authenticator prompt."
            }
        ],
        "html": r"""<p class="lead">Joining a new gaming community, developer hub, or airdrop server on Discord frequently drops you into a single locked welcome channel demanding you click an external link to <em>Verify to unlock channels</em>. While legitimate Discord communities use built-in Onboarding or simple reaction checks, malicious verification portals exploit two distinct mechanisms: abusing the <strong>Join servers for you (<code>guilds.join</code>) OAuth2 scope</strong> to permanently drag your account into scam and NSFW servers, or deploying fake human verification Captchas that trick victims into executing <strong>bookmarklet token stealers</strong> or <strong><code>Win+R</code> PowerShell and <code>mshta</code> malware</strong>. Auditing <strong>Settings &rarr; Authorized Apps</strong> closes the OAuth2 door cleanly.</p>

<figure class="my-6"><img src="/posts/discord-server-verification-bots-oauth-join-servers-for-you-risks-diagram.svg" alt="Four-stage breakdown of Discord server verification bot risks from guilds.join OAuth2 scope abuse and fake Win+R mshta Captcha malware to Authorized Apps pruning" width="1200" height="460" /><figcaption>How Discord verification portals escalate from external links to persistent OAuth2 guilds.join control or host malware execution.</figcaption></figure>

<h2>Why Verify to Unlock Channels Portals Target OAuth2 Scopes</h2>
<p>Every third-party Discord bot or web dashboard relies on Discord's OAuth2 consent screen—hosted on <code>https://discord.com/oauth2/authorize</code>—before accessing anything about your account. Because that screen is genuine Discord infrastructure, many users glance past the bulleted permission list and click <strong>Authorize</strong> without reading what the application is actually requesting.</p>
<p>The single most abused permission on verification portals is displayed to users as <strong>Join servers for you</strong>, which corresponds to the API scope <code>guilds.join</code>. When you authorize an app holding <code>guilds.join</code>:</p>
<ul>
  <li><strong>Ongoing Server-Pulling Rights:</strong> The bot receives an OAuth2 access token and a long-lived refresh token. Even months after you leave the server where you clicked verify, the bot's backend server can repeatedly refresh that token and call Discord's <code>PUT /guilds/{guild.id}/members/{user.id}</code> endpoint to pull your account silently into arbitrary new servers.</li>
  <li><strong>Marketplace Resale of Verified Members:</strong> Underground operators openly market <em>real Discord member boosts</em> by accumulating tens of thousands of users who blindly clicked a <code>guilds.join</code> verification bot. Your account becomes inventory that gets dragged into pump-and-dump crypto groups, malware distribution servers, or explicit NSFW servers overnight.</li>
  <li><strong>Server Limit Exhaustion &amp; Trust &amp; Safety Risk:</strong> Standard Discord accounts cap out at 100 servers (200 with Nitro). Rogue pull-bots fill your slots with toxic servers—and if Discord Trust &amp; Safety terminates a scam network you were silently pulled into, associated accounts risk automated flag warnings or temporary locks.</li>
</ul>

<div class="callout"><strong>Zero-Exception Verification Rule:</strong> Proving you are a human inside a Discord server <em>never</em> requires granting <code>Join servers for you</code> (<code>guilds.join</code>). If an external verification page asks for <code>guilds.join</code>, cancel the authorization immediately and leave the server—or ask moderators why they rely on a member-pulling OAuth scope.</div>

<h2>Fake Discord Captcha Traps: ClickFix Win+R Malware &amp; Bookmarklet Hijacks</h2>
<p>Alongside OAuth2 abuse, scam servers have weaponized external verification websites to compromise the operating system itself or grab live browser authentication tokens. Watch out for two aggressive attack patterns masquerading as human verification:</p>

<h3>1. Fake Verify Human Captchas Using Win+R (mshta / PowerShell ClickFix)</h3>
<p>Popularized in targeted gaming, Mod/Cheat, and Web3 Discord servers, a spoofed verification portal mimics a familiar Cloudflare Turnstile or reCAPTCHA checkbox. The instant you click <em>Verify I am human</em>, page JavaScript silently writes a malicious one-liner onto your system clipboard, then shows fake troubleshooting instructions:</p>
<ol>
  <li><em>Step 1: Press Windows Key + R to open the Run dialog.</em></li>
  <li><em>Step 2: Press Ctrl + V to paste the verification token.</em></li>
  <li><em>Step 3: Press Enter to finish checking your browser environment.</em></li>
</ol>
<p>What is actually sitting on your clipboard is an obfuscated command invoking <code>mshta.exe</code>, <code>powershell -w hidden -ep bypass</code>, or <code>cmd /c curl</code> to download and execute an infostealer (such as Lumma, StealC, or Vidar) directly in memory. Because <strong>you</strong> ran the Run command manually, Windows SmartScreen and browser download protections are bypassed completely, handing over Discord tokens, saved browser passwords, Steam files, and crypto extension vaults in seconds.</p>

<h3>2. Drag-to-Bookmarks Bookmarklet Token Stealers</h3>
<p>Another recurring verification trick asks you to drag a blue <em>Verify Account</em> button up to your browser's bookmarks bar and click it while Discord Web is open. That link is not a webpage—it is a <code>javascript:(...)</code> payload that executes inside Discord's origin context, harvesting your session token or silently sending scam links to everyone on your friends list. For deeper analysis of how stolen tokens operate without tripping 2FA, read our teardown on <a href="/social/discord-token-stealers-qr-login-scams-account-recovery">Discord token stealers and QR login scams</a>.</p>

<table>
  <thead>
    <tr>
      <th>Verification Mechanism</th>
      <th>Where It Runs</th>
      <th>Primary Risk to User</th>
      <th>Safe vs. Malicious Verdict</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Discord Native Onboarding / Rules Screening</td>
      <td>Inside official Discord client UI</td>
      <td>Zero external access; answers stay inside guild</td>
      <td><strong>Safe</strong> — standard built-in feature</td>
    </tr>
    <tr>
      <td>OAuth2 requesting <code>identify</code> only</td>
      <td>Official <code>discord.com/oauth2/authorize</code></td>
      <td>Reveals username/avatar/ID to web dashboard</td>
      <td><strong>Low Risk</strong> — verify domain first</td>
    </tr>
    <tr>
      <td>OAuth2 requesting <code>guilds.join</code></td>
      <td>Official <code>discord.com/oauth2/authorize</code></td>
      <td>Permanent permission to force-join your account into scam servers</td>
      <td><strong>Unsafe</strong> — reject &amp; revoke immediately</td>
    </tr>
    <tr>
      <td>QR Code scan on external website</td>
      <td>Spoofed verification or Nitro gift page</td>
      <td>Grants full Discord account login session to attacker</td>
      <td><strong>Malicious</strong> — never scan external QR codes</td>
    </tr>
    <tr>
      <td>Drag bookmarklet or <code>Win+R</code> paste step</td>
      <td>Browser JS origin or Windows Run shell</td>
      <td>Immediate Discord token theft or full PC infostealer infection</td>
      <td><strong>Malicious Malware</strong> — close tab at once</td>
    </tr>
  </tbody>
</table>

<h2>How to Inspect &amp; Prune Discord Settings &rarr; Authorized Apps Safely</h2>
<p>Even if you have never fallen for a fake Captcha, there is a high chance old gaming bots, meme generators, or server portals you authorized years ago are still sitting inside your Authorized Apps list holding <code>guilds.join</code> or <code>guilds</code> read permissions. Audit them right now:</p>
<ol>
  <li>Open the Discord desktop app or <code>discord.com/app</code> and click the gear icon (<strong>User Settings</strong>) next to your username at the bottom left.</li>
  <li>Select <strong>Authorized Apps</strong> from the left navigation column.</li>
  <li>Click each listed app card carefully—do not just recognize the name, read the exact bullet points under <em>Access you've granted</em>.</li>
  <li>Look specifically for <strong>Join servers for you</strong>, <strong>Access your email address</strong>, or <strong>Know what servers you're in</strong> tied to random verification bots (for example, old RestoreCord, VaultCord, Panda, or custom server-named verification portals you no longer use).</li>
  <li>Click <strong>Deauthorize</strong> on every bot you do not actively rely on daily. Even for legitimate creator tools like Twitch Drops or Midjourney, verify the publisher name matches the real service—we break down similar OAuth connection hygiene in our <a href="/social/twitch-drops-oauth-connections-third-party-vod-clip-privacy">Twitch OAuth connections audit</a> and <a href="/social/discord-token-security-zero-trust-bot-permission-guide">zero-trust Discord bot permission guide</a>.</li>
  <li>Scroll down your left-hand server rail afterward and manually leave any unknown crypto, NFT, or NSFW servers you never remember joining—deauthorizing the app stops <em>future</em> server joins, while leaving clears past ones.</li>
</ol>

<h2>Inspecting OAuth2 URLs Before Clicking Authorize</h2>
<p>You do not even have to wait until the consent page loads to spot an over-privileged bot. Look directly at the query string inside the <code>discord.com/oauth2/authorize?...</code> URL in your browser address bar before touching anything:</p>
<pre><code># Safe minimal identity check (reads user ID &amp; username only):
https://discord.com/oauth2/authorize?client_id=123456&amp;response_type=code&amp;scope=identify

# Red flag verification portal requesting force-join permission:
https://discord.com/oauth2/authorize?client_id=987654&amp;response_type=code&amp;scope=identify%20guilds.join

# Also suspicious for simple role verification:
scope=identify%20email%20guilds%20guilds.join</code></pre>
<p>If you see <code>guilds.join</code> anywhere inside the <code>scope=</code> parameter of a server verification link, close the tab. Some users try editing <code>guilds.join</code> out of the URL manually, which usually fails the portal's backend check anyway—and a server refusing entry unless you hand over permanent server-joining rights is not a community worth entering.</p>

<h2>Remediation Checklist If You Ran a Fake Captcha Command</h2>
<p>While revoking an OAuth2 app takes ten seconds, recovering from a ClickFix <code>Win+R</code> PowerShell/<code>mshta</code> execution or bookmarklet hijack requires immediate host containment:</p>
<ul>
  <li><strong>Disconnect the Compromised PC or Kill Suspicious Processes:</strong> If you actually pasted a verification command into <code>Win+R</code>, disconnect that machine from Wi-Fi/Ethernet immediately, then change your Discord password and enable hardware/TOTP 2FA from a clean phone. Changing your Discord password invalidates active Discord auth tokens across all devices.</li>
  <li><strong>Test Untrusted Verification Tools Inside Windows Sandbox:</strong> If you must inspect a questionable file or community portal for research, never do so on your host OS—launch an ephemeral environment using our <a href="/how-to/how-to-enable-windows-sandbox-hyper-v-safely-test-suspicious-files">Windows Sandbox setup guide</a>.</li>
  <li><strong>Check Family &amp; Teen Account Settings:</strong> Younger Discord users are heavily targeted inside Roblox and Minecraft trading servers where fake verification bots circulate rapidly. Pair OAuth2 hygiene with the guardrails outlined in our <a href="/social/discord-family-center-teen-safety-telemetry-data-collection-audit">Discord Family Center and safety audit guide</a> and <a href="/social/steam-api-scam-trade-hijack-qr-login-family-view-security-guide">Steam API trade hijack defense guide</a>, because Discord scammers routinely pivot victims directly into Steam and Roblox phishing funnels.</li>
  <li><strong>Watch Out for Fake Friend Verification DMs:</strong> Even inside servers you already trust, a compromised moderator or friend DM saying <em>Check out this game I'm testing</em> or <em>Verify for our tournament team</em> often leads straight to the exact same ClickFix clipboard trap. Never run shell commands copied by any website—no legitimate anti-cheat, browser Captcha, or Discord bot ever uses <code>Win+R</code>.</li>
</ul>

<h2>How Real Discord Verification Differs From Scams (Server Owner Checklist)</h2>
<p>If you run a gaming clan, coding server, or study group yourself, never force new members onto sketchy external web portals asking for OAuth2 <code>guilds.join</code> rights. Discord natively gives admins safe alternatives that verify members cleanly inside the client without risking user tokens:</p>
<ul>
  <li><strong>Enable Built-In Discord Onboarding &amp; Rules Screening:</strong> Under <em>Server Settings &rarr; Onboarding</em> and <em>Access &amp; Safety Setup</em>, require newcomers to accept server rules and answer safe multiple-choice customization prompts inside Discord itself—zero external browser hops and zero OAuth scopes needed.</li>
  <li><strong>Turn On Email Verification &amp; Phone-Verified Safety Tiers:</strong> Setting Verification Level to <em>Medium</em> or <em>High</em> (5–10 minute account age plus verified email/phone) stops 99% of disposable raid bots without delegating permissions to third-party captcha websites.</li>
  <li><strong>Audit Your Own Bot Permissions Monthly:</strong> Remove unused moderation or welcome bots from your server, disable legacy webhook integrations you no longer recognize, and isolate role-assignment permissions strictly to audited open bots (or native Discord role selection) so a compromised bot developer account cannot push malicious verification links into your announcements channel while you sleep. Require server administrators and moderators to enroll hardware security keys or TOTP authenticators before granting <code>Manage Channels</code>, <code>Administrator</code>, or webhook editing privileges—stopping a single compromised moderator account from hijacking your entire Discord welcome flow overnight and posting fake token-draining captchas or phishing gift links to every active community member without warning. Keeping a written bot changelog inside a private staff channel ensures moderators spot unauthorized webhook additions immediately.</li>
</ul>""",
    },
    {
        "id": 784,
        "slug": "reddit-new-profile-curation-mod-logs-third-party-pullpush-archives",
        "title": "Deleting Reddit Posts: PullPush Archives, Mod Logs & New Profile Curation",
        "metaTitle": "Deleting Reddit Posts: PullPush Archives & Profile Curation",
        "metaDescription": "See what deleting Reddit posts really erases. Handle PullPush archives, mod logs, overwrite-before-delete tools, noindex flags, and profile curation.",
        "metaKeywords": "reddit delete post pullpush archive, reddit overwrite comments before deleting, reddit new profile curation hide communities, reddit appear in search results noindex, pushshift arctic shift reddit archive, reddit mod logs removeddit, reddit privacy compartmentalization",
        "description": "Clicking Delete on a Reddit post or comment removes your username from live Reddit threads, yet it rarely erases what you wrote from the public internet. Third-party real-time ingest archives such as PullPush and Arctic Shift, subreddit moderator audit caches, and Google Search snippets frequently retain snapshots of comments within seconds of posting. Meanwhile, Reddit's newer profile curation controls let you hide specific communities on your profile tab without deleting anything from search. Learn what Reddit deletion truly removes, how to overwrite text cleanly before deleting, configure noindex search opt-outs, and isolate hobby versus real-life accounts.",
        "excerpt": "Most users assume clicking Delete on Reddit permanently wipes old embarrassing threads or personal details. In reality, Reddit deletion leaves copies cached inside third-party ingest archives like PullPush and Arctic Shift, moderator removal logs, and search engine snippets. Worse, Reddit's newer profile curation settings only hide selected subreddits from casual profile browsers while keeping posts searchable inside individual communities. To minimize historical exposure, you must overwrite comment text cleanly before deleting, disable Appear in search results (noindex) across Old and New Reddit settings, understand mod-log persistence, and compartmentalize hobby versus real-life accounts.",
        "publishedAt": "2026-12-13T01:55:00.000Z",
        "updatedAt": "2026-12-13T01:55:00.000Z",
        "category": CATEGORY,
        "tags": ["Reddit Privacy", "PullPush", "Profile Curation", "Data Scrubbing", "OSINT Defense", "Search Indexing"],
        "author": DEEPAK,
        "altImage": "Four-stage Reddit history sanitization workflow showing PullPush ingest caching, overwrite-before-delete sanitization, noindex search opt-out, and profile curation limits",
        "svg_badge": "REDDIT PRIVACY",
        "svg_title_1": "Reddit Post Deletion Reality",
        "svg_title_2": "Archives, Mod Logs & Curation",
        "svg_sub_1": "Why hitting Delete leaves copies in PullPush archives & search snippets,",
        "svg_sub_2": "and how overwrite-before-delete, noindex, and profile curation protect you.",
        "svg_cards": [
            {
                "title": "Deletion Myth",
                "sub": "Live UI vs Ingest Caches",
                "b1": "PullPush ingests near-realtime",
                "b2": "Google keeps stale SERP text",
                "b3": "Mod logs retain removed text",
            },
            {
                "title": "Overwrite First",
                "sub": "Edit Before Delete",
                "b1": "Replace text with neutral words",
                "b2": "Wait for re-crawl or edit sync",
                "b3": "Then execute final deletion",
            },
            {
                "title": "Curation & Opt-Out",
                "sub": "Search & Profile Limits",
                "b1": "Disable Appear in search results",
                "b2": "Hide active subs on profile UI",
                "b3": "Split work vs hobby accounts",
            },
        ],
        "diagram_title": "Deleting Reddit Posts vs. Overwriting Before Deletion",
        "diagram_subtitle": "How PullPush mirrors, mod logs, and Google indexes treat plain deletes vs overwrites",
        "diagram_takeaway": "Plain deletes hide your handle only; overwrite before deleting plus separate accounts.",
        "diagram_steps": [
            {
                "title": "1. Post Published",
                "line1": "Live on Reddit JSON/API",
                "line2": "Ingested by archive mirrors",
                "metric": "Cached in Seconds",
            },
            {
                "title": "2. Plain Delete Trap",
                "line1": "Shows [deleted] on Reddit",
                "line2": "PullPush/Google keep old text",
                "metric": "History Still Readable",
            },
            {
                "title": "3. Scrub & Delete",
                "line1": "Edit text to scrub PII first",
                "line2": "Wait, then delete & noindex",
                "metric": "Replaces Live Snapshot",
            },
            {
                "title": "4. Account Split",
                "line1": "Profile curation hides tabs",
                "line2": "Separate real-life vs hobby",
                "metric": "Zero Cross-Doxxing",
            },
        ],
        "faq": [
            {
                "title": "Does deleting a Reddit account also delete all of my posts and comments?",
                "description": "No. Deleting a Reddit account only disassociates your username by replacing the author label with u/[deleted]. Every post and comment you ever submitted remains visible inside threads unless you individually edit and delete each item beforehand—and after account deletion, you lose all ability to go back and delete them."
            },
            {
                "title": "Can overwriting a Reddit comment erase what is already saved in PullPush or Arctic Shift?",
                "description": "Sometimes partially, and sometimes not retroactively. Real-time ingest archives capture comments within seconds to minutes of creation; some mirror updates when an edit occurs while older static Pushshift dumps retain the original snapshot permanently. Still, overwriting live text before deleting prevents future Google re-crawls, AI dataset scrapes, and user-facing live mirrors from indexing your original words."
            },
            {
                "title": "Does Reddit's new Profile Curation feature hide my posts from Google or subreddit search?",
                "description": "No. Hiding active communities or curating which posts appear on your u/username profile page only limits what someone sees when clicking directly on your profile overview. Anyone using subreddit search, Google site:reddit.com queries, or external indexing tools can still find your comments inside public threads unless you disable search indexing or delete the content."
            },
            {
                "title": "What is the difference between a Moderator removing my post and me deleting it?",
                "description": "When a subreddit moderator removes your post, it disappears from that subreddit's feed, yet the full post still remains visible on your own user profile and inside moderator tool caches until you personally delete it. Conversely, when you delete your own post, your username disconnects from the live thread, though bots or mod-log extensions that already fetched the post retain their local copy."
            },
            {
                "title": "How should I turn off Google indexing for my Reddit profile?",
                "description": "Open Reddit Settings -> Privacy (or Old Reddit Preferences -> privacy options) and toggle off Appear in search results (allow search engines like Google to link to your profile). Remember this instructs search crawlers not to index your u/username profile page itself, not individual comments inside public subreddits."
            }
        ],
        "html": r"""<p class="lead">Hitting <strong>Delete</strong> on an old Reddit post or account feels final, yet it is one of the most misunderstood privacy actions on the modern web. Simply clicking Delete removes your username from the live thread while leaving historical comments cached inside third-party ingest archives such as <strong>PullPush</strong> and Arctic Shift, moderator audit caches, and stale Google Search snippets. Meanwhile, Reddit's newer <strong>profile curation</strong> controls only hide chosen communities from your profile overview without stopping subreddit search. Protecting your identity requires <strong>overwriting comment text before deleting</strong>, configuring <code>Appear in search results</code> (<code>noindex</code>), understanding mod-log persistence, and separating hobby from real-life accounts.</p>

<figure class="my-6"><img src="/posts/reddit-new-profile-curation-mod-logs-third-party-pullpush-archives-diagram.svg" alt="Four-stage Reddit history sanitization workflow showing PullPush ingest caching, overwrite-before-delete sanitization, noindex search opt-out, and profile curation limits" width="1200" height="460" /><figcaption>Comparing plain Reddit deletion against overwrite-before-delete workflows, archive persistence, and profile curation.</figcaption></figure>

<h2>What Hitting Delete on Reddit Actually Erases (and What Survives)</h2>
<p>When you click <em>Delete</em> on a post or comment while signed in, Reddit modifies its primary database record to detach your <code>author</code> field and replace the live body inside the thread with <code>[deleted]</code>. That stops casual readers from clicking through to your profile from that thread—and nothing more.</p>
<p>Three external layers regularly preserve what you thought disappeared:</p>
<ul>
  <li><strong>Third-Party Ingest Mirrors (PullPush &amp; Pushshift Derivatives):</strong> Although Reddit restricted its free public API in 2023, archival crawlers like PullPush and academic Pushshift/Arctic Shift datasets continue ingesting public submissions and comments shortly after publication. Third-party search frontends query these mirrors to display historical comments tagged with your original username long after you delete them on <code>reddit.com</code>.</li>
  <li><strong>Subreddit Mod Logs, AutoModerator &amp; Bot Caches:</strong> Community moderation suites, Discord feed webhooks, and <em>Removeddit</em>-style viewer tools fetch comments immediately via RSS or API polling. Furthermore, when a moderator <em>removes</em> your post rather than you deleting it, the post stays live on your own profile tab and inside moderator removal logs.</li>
  <li><strong>Search Engine Snippets &amp; AI Training Snapshots:</strong> Google, Bing, and LLM dataset crawlers index high-ranking Reddit threads rapidly. Even after you delete a comment, the cached SERP description remains visible in Google Search until the next crawl—unless you remove or overwrite the source text and wait for recrawling, or submit a stale content removal request via Google Search Console's Refresh Outdated Content tool.</li>
</ul>

<div class="callout"><strong>Critical Account Deletion Warning:</strong> Deleting your Reddit account (<em>Settings &rarr; Account &rarr; Delete account</em>) does <strong>not</strong> wipe your comments or posts! It merely changes the author field to <code>u/[deleted]</code> while leaving every word you ever wrote online—and permanently locks you out from editing or deleting those posts later. Always scrub history <em>before</em> closing an account.</div>

<h2>Plain Delete vs. Overwrite-Before-Delete vs. Profile Curation</h2>
<p>To understand why simple deletion fails for sensitive personal details—such as an old city name, employer hint, salary figure, or medical question—compare how each Reddit privacy mechanism behaves across different layers of visibility:</p>

<table>
  <thead>
    <tr>
      <th>Action Taken</th>
      <th>Live Reddit Thread</th>
      <th>Your <code>u/Profile</code> Tab</th>
      <th>PullPush / Archive Mirrors</th>
      <th>Google / Subreddit Search</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Click <strong>Delete</strong> directly</td>
      <td>Shows <code>[deleted]</code></td>
      <td>Removed from overview</td>
      <td>Original text &amp; handle often survive</td>
      <td>Cached snippet persists until re-crawl</td>
    </tr>
    <tr>
      <td><strong>Edit/Overwrite</strong> then wait &rarr; <strong>Delete</strong></td>
      <td>Shows <code>[deleted]</code></td>
      <td>Removed from overview</td>
      <td>Re-ingesting archives may update to overwritten text</td>
      <td>Next crawl replaces old snippet cleanly</td>
    </tr>
    <tr>
      <td><strong>Profile Curation</strong> (Hide Communities)</td>
      <td>Unchanged &amp; visible</td>
      <td>Hidden from profile visitors</td>
      <td>Fully unaffected (public posts)</td>
      <td>Still searchable via Google &amp; subreddit search</td>
    </tr>
    <tr>
      <td>Toggle off <strong>Appear in search results</strong></td>
      <td>Unchanged &amp; visible</td>
      <td>Adds <code>noindex</code> to profile URL</td>
      <td>Fully unaffected</td>
      <td>Profile URL de-indexed; thread replies still index</td>
    </tr>
    <tr>
      <td>Delete Account Only (No Scrub)</td>
      <td>Full text stays under <code>u/[deleted]</code></td>
      <td>Profile page returns 404</td>
      <td>Historical username links remain</td>
      <td>Thread text stays indexed indefinitely</td>
    </tr>
  </tbody>
</table>

<h2>How to Overwrite Comment Text Cleanly Before Deleting</h2>
<p>Overwriting each comment and self-post with meaningless or neutral replacement text before executing a final delete forces Reddit's database—and any downstream crawlers or cache refreshes—to drop your original phrasing. While some historical Pushshift dumps remain immutable, overwriting before deleting minimizes damage across live search engines, RSS scrapers, and newer archival mirrors.</p>
<p>Follow this disciplined workflow rather than running questionable browser extensions:</p>
<ol>
  <li><strong>Request Your Official Reddit Data Export First:</strong> Before erasing anything, submit a GDPR/CCPA data export at <code>reddit.com/settings/data-request</code> if you want a private offline copy of saved threads or old posts you legitimately wrote.</li>
  <li><strong>Manually Scrub High-Risk Posts or Use Open-Source Scripts Carefully:</strong> For a few dozen sensitive comments, open <code>old.reddit.com/user/YOUR_NAME/comments/</code> (which loads fast and lists full edit buttons inline). Click <em>edit</em>, replace the text with a neutral sentence or random words (not obvious <code>[redacted by script]</code> strings that attract OSINT curiosity), save, wait 24–48 hours so search and sync indexers pick up the edited state, and then click <em>delete</em>.</li>
  <li><strong>Automate Large Histories Responsibly:</strong> If you have thousands of comments spanning years, avoid pasting your password into unknown web apps. Instead, review our <a href="/social/reddit-anonymity-data-wiping-shreddit-privacy-guide">Reddit data wiping with Shreddit guide</a> or <a href="/social/reddit-api-llm-licensing-content-control-profile-curating-guide">Reddit content control and API crawler guide</a> to run an open-source client locally with your own script credentials, overwrite first, pause, and delete in controlled batches so Reddit's API rate limits do not silently skip old items.</li>
  <li><strong>Remember Link Posts Cannot Be Edited:</strong> Reddit allows editing text bodies on comments and text-only self-posts, whereas URL link posts and uploaded images cannot have their titles or destinations overwritten—they can only be deleted directly (and any uploaded media link should be verified dead afterward).</li>
</ol>

<h2>Configuring Appear in Search Results (noindex) &amp; New Profile Curation</h2>
<p>Reddit gives users two separate visibility toggles that people constantly confuse—knowing what each actually does prevents a false sense of security:</p>
<ul>
  <li><strong>Turn Off Appear in Search Results (<code>noindex</code>):</strong> On New Reddit, open <strong>User Settings &rarr; Privacy</strong> and switch off <em>Show up in search results</em>. On Classic/Old Reddit, visit <code>old.reddit.com/prefs/</code> under <em>privacy options</em> and uncheck <em>allow search engines like Google to link to my profile</em> (do not forget to scroll down and click <strong>save options</strong>). This attaches a <code>noindex</code> directive to your <code>reddit.com/user/username</code> profile page so searching your handle on Google does not pull up a neat index of your hobbies. Keep in mind, however, that individual comments inside public subreddits like <code>r/personalfinance</code> or <code>r/india</code> remain indexable as part of those threads.</li>
  <li><strong>Use New Reddit Profile Curation as Friction, Not Encryption:</strong> Reddit's newer profile curation controls let you customize what appears on your public profile overview—hiding posts from specific communities or displaying selected activity only. This is great for stopping casual stalkers from clicking your username in a gaming thread and immediately seeing sensitive career, city, or relationship posts on your profile page. Yet anyone searching <code>author:YourUsername</code> inside Reddit search or using external OSINT queries can still correlate those public posts.</li>
  <li><strong>Disable Personalized Ads &amp; Data Sharing:</strong> Inside <strong>User Settings &rarr; Privacy</strong>, turn off ad personalization based on activity, third-party data partner sharing, and location customization so cross-session identifiers are minimized.</li>
</ul>

<h2>The Only Real Prevention: Compartmentalizing Hobby vs. Real-Life Accounts</h2>
<p>Once an anonymous Reddit account mixes details from two worlds—mentioning your hometown in a local city subreddit while posting niche debugging logs or gaming screenshots in another—retroactive deletion becomes a whack-a-mole race against mirrors and search caches. The cleanest architecture uses strict account compartmentalization:</p>
<ol>
  <li><strong>One Account Per Threat Domain:</strong> Keep one account strictly for career, tech, or portfolio-adjacent subreddits where being vaguely identifiable carries low risk, and a completely separate account (with a distinct, non-reused random handle) for local city threads, health questions, finance discussions, or sensitive hobbies.</li>
  <li><strong>Never Cross-Link Handles or Images:</strong> Avoid reusing your GitHub, Steam, or Discord username on Reddit—cross-platform handle correlation is the top technique described in our <a href="/social/doxxing-osint-defense-checklist-social-media-username-hygiene">anti-doxxing and OSINT defense checklist</a>. Also strip camera metadata and unique desktop backgrounds before posting screenshots, following our <a href="/how-to/how-to-strip-exif-gps-location-metadata-photos-videos-before-sharing">EXIF and GPS scrubbing guide</a>.</li>
  <li><strong>Rotate Accounts Periodically:</strong> Rather than accumulating a 10-year psychological dossier under one username, treat anonymous Reddit handles as ephemeral—retire and scrub an account every 12–18 months, and harden each active login with TOTP 2FA and backup codes as outlined in our <a href="/social/reddit-custom-feeds-user-flair-telemetry-two-factor-backup-codes">Reddit 2FA and privacy hardening guide</a>.</li>
  <li><strong>Verify Browser Session Isolation:</strong> Keep separate Reddit accounts in distinct Firefox Multi-Account Containers or separate Chrome profiles so shared cookies never link accounts inside Reddit's internal anti-evasion telemetry.</li>
</ol>

<pre><code># Safe Reddit privacy audit checklist (execute in order):
1. Old Reddit prefs: https://old.reddit.com/prefs/
   -&gt; Uncheck "allow search engines like Google to link to my profile" -&gt; Save Options
2. New Reddit Privacy: https://www.reddit.com/settings/privacy
   -&gt; Disable "Show up in search results" + personalized ad toggles
3. Scrub sensitive comments BEFORE deleting account:
   -&gt; Edit body to neutral string -&gt; wait 24h -&gt; Delete -&gt; Check PullPush/Google
4. Optional Google cache cleanup after deletion:
   -&gt; Request stale snippet drop via Google Refresh Outdated Content tool</code></pre>

<h2>How Reddit Search Indexing, GDPR Exports &amp; Cross-Post Echoes Behave</h2>
<p>Before running bulk cleanup scripts, account for three sneaky retention paths users miss when erasing old activity:</p>
<ul>
  <li><strong>Cross-Posted Threads &amp; Quoted Replies Preserve Text:</strong> Whenever another user quoted your deleted paragraph inside a reply (<code>&gt; quoted text</code>) or cross-posted your submission title into another subreddit, deleting your original comment does not edit their post body or that cross-post title. Check your inbox notifications for heavily quoted debates beforehand.</li>
  <li><strong>Download a Full Reddit Data Request Before Deleting:</strong> Under privacy laws globally, visiting <code>reddit.com/settings/data-request</code> lets you export every private chat, saved post, and submission history archive locally so nothing personally valuable vanishes permanently once your automated overwrite loop runs.</li>
  <li><strong>Rate Limits &amp; Account Age Signals When Scrubbing Old History:</strong> Modern Reddit OAuth scripts must pause cleanly between comment edits (1–2 seconds per call) to avoid automated spam locks while scrubbing thousands of items; wait 24 hours after the overwrite pass completes before hitting final Delete so cached database replicas ingest the blank overwritten placeholder text cleanly across search shards. Also inspect Reddit <em>Notifications &rarr; Chat Requests</em> and leave old dormant group chats manually before account deletion, since chat participants still keep local message logs on their own devices even after your handle changes to deleted. Finally, export or clear saved posts, revoke third-party OAuth tokens, rotate connected email recovery credentials, and unsubscribe from identifying local town or employer subreddits so lingering metadata traces stay minimal across future background searches.</li>
</ul>""",
    },
    {
        "id": 785,
        "slug": "roblox-xbox-playstation-child-privacy-voice-chat-spending-locks",
        "title": "Locking Down Child Accounts on Roblox, PS5 & Xbox: Voice Chat & Spend Locks",
        "metaTitle": "Roblox, PS5 & Xbox Child Privacy: Voice & Spending Locks",
        "metaDescription": "Lock down teen and child accounts across Roblox, PS5, and Xbox Family Settings. Mute stranger voice chat, set Parent PINs, and use gift-card wallets.",
        "metaKeywords": "roblox parent pin account restrictions, ps5 parental controls child privacy, xbox family settings voice chat lock, block accidental robux v-bucks purchases, hide real name playstation xbox, disable stranger voice chat roblox, teen gaming safety guide",
        "description": "Default privacy settings on Roblox, PlayStation Network (PS5), and Xbox leave children and teens exposed to unmoderated spatial voice chat, cross-platform stranger DMs, real-name leaks on friends lists, and one-tap credit card charges for Robux or V-Bucks. Simply telling kids not to talk to strangers fails when games enable proximity microphones or auto-join party invites by default. Learn how to enforce Account Restrictions and Parent PINs on Roblox, configure PS5 Family Management communication locks and Checkout Passcodes, lock Xbox Family Settings cross-network play, and switch consoles strictly to gift-card-only spending wallets.",
        "excerpt": "Modern multiplayer ecosystems turn a living room console or tablet into an open voice channel and frictionless storefront. Left on default settings, Roblox, PlayStation 5, and Xbox expose teen and child profiles to spatial voice chat with strangers, cross-platform friend requests, Real Name displays, and effortless in-game purchases for Robux, V-Bucks, or FIFA Points. Locking these accounts down takes more than a single toggle: you must separate adult and child logins, configure Roblox Parent PINs with Account Restrictions, restrict PS5 and Xbox cross-network communication, enforce password-per-checkout gates, and swap saved cards for prepaid gift-card wallets.",
        "publishedAt": "2026-12-13T01:45:00.000Z",
        "updatedAt": "2026-12-13T01:45:00.000Z",
        "category": CATEGORY,
        "tags": ["Parental Controls", "Roblox Safety", "PS5 Privacy", "Xbox Family Settings", "Gaming Security", "Child Online Safety"],
        "author": ADITYA,
        "altImage": "Cross-platform child gaming lockdown workflow across Roblox, PlayStation 5, and Xbox covering voice chat shutdown, Parent PIN enforcement, Real Name hiding, and gift-card wallets",
        "svg_badge": "FAMILY GAMING",
        "svg_title_1": "Roblox, PS5 & Xbox Child Locks",
        "svg_title_2": "Voice Chat, DMs & Spend Defense",
        "svg_sub_1": "Disable stranger voice/spatial mics, enforce Parent PINs, hide Real Name,",
        "svg_sub_2": "and stop accidental Robux or V-Bucks charges with gift-card-only wallets.",
        "svg_cards": [
            {
                "title": "Roblox Lockdown",
                "sub": "Parent PIN & Voice Off",
                "b1": "Enable 4-digit Parent PIN",
                "b2": "Disable Microphone Voice Chat",
                "b3": "Set Communication to No One",
            },
            {
                "title": "PS5 & Xbox Rules",
                "sub": "Cross-Play & Real Name",
                "b1": "Separate Parent vs Child ID",
                "b2": "Block Cross-Network Chat",
                "b3": "Hide Real Name & Online State",
            },
            {
                "title": "Spending Firewall",
                "sub": "Zero Saved Card Surprise",
                "b1": "Require password at checkout",
                "b2": "Remove stored Visa/UPI cards",
                "b3": "Use prepaid gift-card wallets",
            },
        ],
        "diagram_title": "Cross-Platform Child Gaming Hardening: Roblox, PS5 & Xbox",
        "diagram_subtitle": "Stopping stranger voice chat, Real Name leaks, and impulse spend across 4 layers",
        "diagram_takeaway": "Separate child logins, lock voice with a Parent PIN, and use prepaid gift cards.",
        "diagram_steps": [
            {
                "title": "1. Account Split",
                "line1": "Dedicated Child Account",
                "line2": "Never share Parent login",
                "metric": "Separate Privileges",
            },
            {
                "title": "2. Comms & Voice",
                "line1": "Mute spatial/party voice",
                "line2": "Block cross-network DMs",
                "metric": "Zero Stranger Contact",
            },
            {
                "title": "3. Identity Mask",
                "line1": "Hide Real Name & activity",
                "line2": "Lock Roblox Parent PIN",
                "metric": "No Settings Tampering",
            },
            {
                "title": "4. Spend Firewall",
                "line1": "Password-per-checkout ON",
                "line2": "Gift-card wallet only",
                "metric": "Zero Surprise Bills",
            },
        ],
        "faq": [
            {
                "title": "Why shouldn't I just let my child play on my adult PlayStation, Xbox, or Roblox account?",
                "description": "Sharing a single adult account bypasses every parental safety rail: age-gated voice chat stays unlocked, credit cards linked to your console store can be charged in two button presses, and Real Name or personal email notifications pop up onscreen while your child streams or plays with schoolmates. Creating a dedicated Child account under your Family Organizer profile keeps all restrictions enforceable from your phone."
            },
            {
                "title": "How do I completely disable spatial voice chat and stranger DMs in Roblox?",
                "description": "Sign into Roblox Settings -> Privacy & Content Restrictions (using your Parent Account or Parent PIN). Set Microphone / Voice Chat to Off, change Who can message me, Who can chat with me in app, and Who can chat with me in experience to No One (or Friends only for older teens), and lock Experience Maturity to the appropriate age bracket."
            },
            {
                "title": "Can a child bypass PS5 or Xbox parental limits by changing settings on the console?",
                "description": "Not if you lock the adult Family Manager profile on the console itself with a dedicated 4-digit PS5 Login Passcode or Xbox Sign-in Passkey, disable Guest Account creation, and require the adult passcode for creating new local users. Without locking the parent profile, any child can simply switch profiles on the home screen."
            },
            {
                "title": "What is the safest way to stop accidental Robux, V-Bucks, or FIFA Points charges?",
                "description": "Delete every saved credit card, debit card, PayPal link, or carrier billing option from the child's PlayStation Store, Microsoft Store, and Apple/Google Play billing settings. Enable Require Password / Ask to Buy for every checkout (including free downloads), and fund gaming allowances exclusively with redeemed prepaid gift cards so spending physically caps at the wallet balance."
            },
            {
                "title": "Why does hiding Real Name on PlayStation and Xbox matter if my child only adds school friends?",
                "description": "Friends-of-friends networks expand fast in Fortnite, Minecraft, and GTA lobbies. When Real Name sharing is set to Friends of Friends or Anyone, strangers invited into a party voice chat can view your child's full legal first and last name, and cross-reference it with school details or other social handles."
            }
        ],
        "html": r"""<p class="lead">Default settings across <strong>Roblox</strong>, <strong>PlayStation Network (PS5)</strong>, and <strong>Xbox Family Settings</strong> turn a bedroom tablet or living room console into an always-on voice room and frictionless digital storefront. Left unconfigured, younger players encounter unmoderated proximity microphone chat, cross-platform stranger DMs, visible <strong>Real Name</strong> tags on friends lists, and one-click purchases for Robux, V-Bucks, or battle passes. Hardening teen and child profiles requires separating parent and child logins, locking <strong>Roblox Parent PINs and Account Restrictions</strong>, blocking cross-network chat on PS5 and Xbox, enforcing password-per-checkout prompts, and switching strictly to prepaid gift-card wallets.</p>

<figure class="my-6"><img src="/posts/roblox-xbox-playstation-child-privacy-voice-chat-spending-locks-diagram.svg" alt="Cross-platform child gaming lockdown workflow across Roblox, PlayStation 5, and Xbox covering voice chat shutdown, Parent PIN enforcement, Real Name hiding, and gift-card wallets" width="1200" height="460" /><figcaption>Four-layer safety blueprint isolating child gaming accounts, muting stranger voice channels, masking identity, and capping store spend.</figcaption></figure>

<h2>Rule Zero: Never Share the Adult Primary Account</h2>
<p>The single most common mistake households make is letting a child or teenager play directly on the parent's PlayStation, Xbox, or Windows/iPad profile. Because an adult account carries no age-gate restrictions, stored payment methods sit one click away inside game shops, Real Name fields leak during party lobbies, and deleting a stray friend request or game invite fails to stop inbound spam.</p>
<p>Before adjusting any slider below, build the correct foundation:</p>
<ol>
  <li>Create a dedicated <strong>Child Account</strong> with their accurate birth year under your adult <strong>Family Organizer / Parent Account</strong> (Microsoft Family, PlayStation Family Management, or a linked Roblox Parent Account verified with government ID or card check).</li>
  <li>Protect the adult console profile with a secret <strong>PS5 Login Passcode</strong> or <strong>Xbox Sign-In Passkey</strong> so the child cannot switch into the unrestricted parent profile on the home screen.</li>
  <li>Disable <strong>Guest Sign-In / Add New User without Passcode</strong> in console system settings; otherwise, a savvy kid can spin up a fresh throwaway adult account in two minutes.</li>
</ol>

<div class="callout"><strong>Cross-Platform Blind Spot:</strong> Even if you lock Sony or Microsoft social settings, third-party games like Fortnite, Roblox, and Minecraft maintain their own internal friends lists and proximity voice systems. Always lock <em>both</em> the console OS settings and the in-game Epic/Roblox account settings.</div>

<h2>Roblox Privacy Lockdown: Parent PIN, Voice Chat &amp; Experience Limits</h2>
<p>Roblox transitioned legacy Account Restrictions into expanded <strong>Parental Controls managed via a dedicated linked Parent Account</strong> alongside in-account privacy gates. Whether you manage a younger child on tablet/PC or an early teen, lock these exact menus inside <strong>Settings &rarr; Privacy &amp; Content Restrictions</strong>:</p>
<ul>
  <li><strong>Disable Microphone / Spatial Voice Chat &amp; Camera Input:</strong> Under <em>Communication &rarr; Voice Chat</em>, toggle <strong>Use microphone to chat with voice</strong> to <strong>Off</strong> and keep camera animation input disabled. Even on age-verified 13+ accounts, disabling microphone input stops kids from accidentally broadcasting background home audio into crowded public lobbies.</li>
  <li><strong>Lock Text Chat &amp; Direct Messages:</strong> Set <em>Who can message me</em>, <em>Who can chat with me in app</em>, and <em>Who can chat with me in experience</em> to <strong>No One</strong> for children under 13, or strictly <strong>Friends</strong> for vetted teens. Also set <em>Who can invite me to private servers</em> to <strong>No One</strong> or <strong>Friends</strong>.</li>
  <li><strong>Restrict Experience Maturity &amp; Blocking:</strong> From your linked Parent Portal (<em>Parental Controls</em>), cap <em>Content Maturity</em> to <strong>Minimal</strong> or <strong>Mild</strong> based on age, disable <em>Who can join me in experiences</em> (preventing strangers from stalker-joining public servers), and review the <em>Blocked Users</em> and <em>Friends</em> list weekly.</li>
  <li><strong>Lock Settings Behind a Parent PIN / Linked Parent Account:</strong> Ensure every privacy, spend, and content toggle requires your separate Parent Account authentication or 4-digit Parent PIN so the child cannot re-enable chat while playing.</li>
</ul>

<h2>PlayStation 5 (PS5) Family Management: Voice, Real Name &amp; Checkout Locks</h2>
<p>Sony manages child protections through <strong>Settings &rarr; Family and Parental Controls &rarr; Family Management</strong> on the PS5 (or via the PlayStation Family web dashboard using the Family Manager account):</p>
<ol>
  <li><strong>Silence Stranger Communication &amp; User-Generated Content:</strong> Select the child's name under <em>Family Management</em> and set <strong>Communication and User-Generated Content</strong> to <strong>Restrict</strong>. This immediately blocks party voice chat, PSN text messages from strangers, and sharing player-created media in games.</li>
  <li><strong>Hide Real Name &amp; Online Presence:</strong> Sign into the child's profile briefly (or edit via PlayStation App privacy settings) under <strong>Settings &rarr; Users and Accounts &rarr; Privacy &rarr; View and Customize Your Privacy Settings</strong>. Set <em>Who can see your real name in searches / in games</em> to <strong>No One</strong>, <em>Who can see your online status and what you're playing</em> to <strong>Friends Only</strong> or <strong>No One</strong>, and <em>Who can send you friend requests</em> to <strong>No One</strong> or <strong>Friends of Friends</strong> depending on age.</li>
  <li><strong>Lock Console Creation &amp; System Bypass:</strong> Under <strong>Settings &rarr; Family and Parental Controls &rarr; PS5 Console Restrictions</strong>, create a 4-digit <strong>Console Restriction Passcode</strong> (never 0000!) and set <em>Creation of New Users and Guest Login</em> to <strong>Not Allowed</strong>, plus <em>Web Browsing</em> to <strong>Disabled</strong> so the hidden PS5 browser cannot open phishing links.</li>
  <li><strong>Enforce Monthly Spend Cap &amp; Password at Checkout:</strong> Under <em>Family Management &rarr; Monthly Spending Limit</em>, set the limit to <strong>$0 / &#x20B9;0</strong> unless explicitly topping up wallet funds, and toggle <strong>Require Password at Checkout</strong> to <strong>On</strong> inside <em>Account &rarr; Payment and Subscriptions</em>.</li>
</ol>

<h2>Xbox Family Settings: Cross-Network Play, Comms &amp; Ask to Buy</h2>
<p>Microsoft provides arguably the cleanest mobile control center through the <strong>Xbox Family Settings</strong> iOS/Android app paired with <code>account.microsoft.com/family</code>:</p>
<ul>
  <li><strong>Kill Cross-Network Voice &amp; Friends:</strong> Open the child's profile in the Xbox Family Settings app &rarr; <strong>Settings &rarr; Communication &amp; Multiplayer</strong>. Set <em>You can communicate outside of Xbox with voice &amp; text</em> to <strong>Block</strong>, set <em>Others can communicate with voice, text, or invites</em> to <strong>Friends</strong> or <strong>Block</strong>, and decide whether <em>You can join cross-network play</em> should stay <strong>Block</strong> for younger kids playing Minecraft or Roblox against unvetted PC/mobile lobbies.</li>
  <li><strong>Mask Real Name &amp; Activity Feed:</strong> Under <strong>Privacy &amp; Online Safety &rarr; Xbox Privacy</strong>, set <em>Share your real name</em> to <strong>Block</strong>, <em>See your online status and history</em> to <strong>Friends</strong>, and <em>Others can see what you're watching or listening to</em> to <strong>Block</strong>.</li>
  <li><strong>Turn On Ask to Buy &amp; Remove Stored Cards:</strong> Under <strong>Spending &rarr; Ask to buy</strong>, switch <strong>Require approval for every purchase</strong> to <strong>On</strong>. Even free-to-play titles and in-game currency prompts then route an approval alert straight to the parent's phone.</li>
  <li><strong>Set a Console Guest Key:</strong> On the Xbox console itself (<em>Profile &amp; system &rarr; Settings &rarr; System &rarr; Access restrictions</em>), configure a <strong>Guest Key</strong> to block unapproved new profiles from signing in.</li>
</ul>

<table>
  <thead>
    <tr>
      <th>Protection Layer</th>
      <th>Roblox Control</th>
      <th>PlayStation 5 (PS5)</th>
      <th>Xbox Series X|S / One</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Stranger Voice Chat</td>
      <td>Privacy &rarr; Microphone Voice Chat = <strong>Off</strong></td>
      <td>Family Management &rarr; Communication = <strong>Restrict</strong></td>
      <td>Xbox Family App &rarr; Voice/Text = <strong>Friends / Block</strong></td>
    </tr>
    <tr>
      <td>Cross-Platform DMs</td>
      <td>Chat in app / experience = <strong>No One</strong></td>
      <td>Messages &amp; Requests = <strong>Friends Only / No One</strong></td>
      <td>Outside-Xbox Comms = <strong>Block</strong></td>
    </tr>
    <tr>
      <td>Real Name Exposure</td>
      <td>Use non-identifying display handle only</td>
      <td>Privacy &rarr; Real Name in Search/Games = <strong>No One</strong></td>
      <td>Xbox Privacy &rarr; Share Real Name = <strong>Block</strong></td>
    </tr>
    <tr>
      <td>Settings Tamper Lock</td>
      <td>Linked Parent Account + 4-digit Parent PIN</td>
      <td>Console Restriction Passcode + Adult Login PIN</td>
      <td>Adult Sign-in Passkey + Guest Key enabled</td>
    </tr>
    <tr>
      <td>Spending Protection</td>
      <td>Monthly Spend Cap + delete saved iOS/Google card</td>
      <td>Monthly Limit &#x20B9;0/$0 + Password at Checkout</td>
      <td>Ask to Buy ON + delete stored payment card</td>
    </tr>
  </tbody>
</table>

<h2>The Gift-Card-Only Wallet Strategy (Zero Surprise Credit Card Bills)</h2>
<p>Even with checkout passwords enabled, many parents accidentally type their password once to buy a weekend battle pass and unknowingly leave Visa, UPI, or PayPal credentials stored on the tablet or console. Worse, mobile app stores (Apple App Store and Google Play) and game launchers sometimes cache payment authorization windows for 15 minutes—enough time for dozens of Robux taps.</p>
<p>The bulletproof solution is running consoles and tablets strictly on <strong>prepaid gift-card wallets</strong>:</p>
<ol>
  <li><strong>Delete Every Payment Instrument From the Child Account:</strong> Visit <code>account.microsoft.com/billing/payments</code>, PlayStation <em>Payment Management</em>, and Google Play / Apple Media &amp; Purchases on the child's device, and remove all debit cards, credit cards, and UPI mandates completely.</li>
  <li><strong>Redeem Digital Gift Cards for Allowances:</strong> When your child earns a game or Robux allowance, purchase an official PlayStation Store, Xbox, or Roblox digital gift card for that exact amount and redeem the code onto the account wallet. When the balance hits zero, microtransactions fail automatically—zero overdrafts, zero billing disputes.</li>
  <li><strong>Audit Connected Discord &amp; Streaming Accounts:</strong> Teens often link PlayStation, Xbox, or Roblox profiles directly to Discord or YouTube. Pair console hardening with our <a href="/social/discord-family-center-teen-safety-telemetry-data-collection-audit">Discord Family Center audit</a>, <a href="/social/discord-age-assurance-face-scan-safety-alerts-privacy-audit-guide">Discord teen DM safety alerts guide</a>, and <a href="/social/youtube-kids-supervised-accounts-watch-history-algorithm-guardrails">YouTube Supervised Accounts guardrails</a>.</li>
  <li><strong>Watch Out for Free Robux &amp; Skin Trade Traps:</strong> Remind kids that legitimate platforms never award free Robux or V-Bucks for logging into external survey sites or scanning Discord QR codes—those scams pivot straight into <a href="/social/discord-server-verification-bots-oauth-join-servers-for-you-risks">Discord verification scams</a> and <a href="/social/steam-api-scam-trade-hijack-qr-login-family-view-security-guide">Steam inventory hijacks</a>.</li>
</ol>

<pre><code># 10-minute parent gaming audit across all 3 platforms:
1. Roblox -&gt; Settings -&gt; Privacy &amp; Parental Controls -&gt; Mic OFF, Chat = No One, PIN locked
2. PS5    -&gt; Family Management -&gt; Comms = Restrict, Real Name = No One, New Users = Blocked
3. Xbox   -&gt; Family Settings App -&gt; Cross-Network Comms = Block, Ask to Buy = ON
4. Billing -&gt; Delete all saved cards on child devices; fund strictly with gift cards</code></pre>

<h3>Handling Cross-Play Lobbies, Friend Invites &amp; Monthly Allowance Audits</h3>
<p>Remember that many popular titles (such as Fortnite, Rocket League, Minecraft, and Valorant console editions) override individual console chat scopes unless <strong>Cross-Network Communication</strong> is disabled at the Xbox/PlayStation OS account level rather than merely inside a game's settings tab. Review your child's newly connected Epic Games, Microsoft, and Roblox linked apps monthly, disable automatic screen-capture uploading to public activity feeds, and require email approval alerts on every free or paid store download so unfamiliar games or voice-enabled lobbies never appear silently between weekly check-ins. Setting weekly screen-time downtime windows and turning off unmoderated custom user-generated worlds rounds out a dependable household gaming policy without spying awkwardly on private solo play—giving younger players safe creative spaces while blocking surprise bills, abusive voice lobbies, unwanted friend requests, suspicious group invites, and off-platform Discord phishing redirects before trouble begins.</p>""",
    },
    {
        "id": 786,
        "slug": "telegram-gift-stars-ton-airdrop-scams-account-freeze-recovery",
        "title": "Telegram Gift, Stars & Account Freeze Scams: Cloud Password & Recovery",
        "metaTitle": "Telegram Gift, Stars & Freeze Scams: Recovery & 2FA Lock",
        "metaDescription": "Stop Telegram Fake Premium Gift, Stars, TON airdrop, and 24h freeze scams. Terminate active hijackers, avoid hostile 2SV locks, and secure Cloud Password.",
        "metaKeywords": "telegram gift scam premium stars, telegram account will be frozen 24h scam, telegram hostile two step verification lockout, telegram settings devices terminate sessions, telegram cloud password recovery email, telegram ton airdrop webview phishing, recover hacked telegram account",
        "description": "Telegram users are facing an aggressive wave of Fake Telegram Premium Gift links, fraudulent Telegram Stars and TON airdrop Mini Apps, and urgent messages warning Your account will be frozen in 24 hours—verify here. Phishing portals capture your phone number and login OTP code inside spoofed WebViews, then immediately turn on a hostile Two-Step Verification cloud password to lock you out for a mandatory 7-day reset wait while draining channels, contacts, and linked TON wallets. Learn how to terminate active hijack sessions via Settings -> Devices, configure your own Cloud Password, Recovery Email, and Passcode Lock, and handle frozen account appeals.",
        "excerpt": "Spoofed Telegram Premium gifts, fake Telegram Stars giveaways, and urgent 24-hour account freeze alerts are hijacking accounts faster than SIM swaps. Once a victim forwards a 5-digit login code into a convincing Telegram WebView or phishing site, the attacker logs in silently and enables an unknown Two-Step Verification cloud password—triggering a mandatory 7-day lockout barrier against the real owner while spamming contacts and draining linked TON wallets. Learn how to inspect and terminate rogue sessions under Settings -> Devices, harden your account with a strong Cloud Password, Recovery Email, and Passcode Lock, and navigate genuine freeze appeals safely.",
        "publishedAt": "2026-12-13T01:35:00.000Z",
        "updatedAt": "2026-12-13T01:35:00.000Z",
        "category": CATEGORY,
        "tags": ["Telegram Security", "Phishing Scams", "Telegram Stars", "TON Wallet", "Two-Step Verification", "Account Recovery"],
        "author": ADITYA,
        "altImage": "Four-stage Telegram scam containment workflow blocking fake Premium gift and account freeze WebViews, hostile 2SV cloud password lockouts, and session termination",
        "svg_badge": "TELEGRAM SECURITY",
        "svg_title_1": "Telegram Gift, Stars & Freeze",
        "svg_title_2": "Scam Defense & 2SV Recovery",
        "svg_sub_1": "Stop fake Premium Gift, TON airdrop & 24h freeze phishing WebViews before",
        "svg_sub_2": "hijackers set a hostile Cloud Password and lock you out for 7 days.",
        "svg_cards": [
            {
                "title": "WebView Bait",
                "sub": "Gifts, Stars & Freezes",
                "b1": "Fake 3-Month Premium gift link",
                "b2": "24h Account Freeze support bot",
                "b3": "TON/Stars airdrop WebView login",
            },
            {
                "title": "Hostile 2SV Lock",
                "sub": "7-Day Owner Lockout",
                "b1": "Steals 5-digit Telegram OTP",
                "b2": "Sets attacker Cloud Password",
                "b3": "Blocks instant password reset",
            },
            {
                "title": "Account Fortress",
                "sub": "Sessions, 2SV & Passcode",
                "b1": "Kill sessions in Devices menu",
                "b2": "Set Cloud Password + Email",
                "b3": "Enable local Passcode Lock",
            },
        ],
        "diagram_title": "Telegram Gift, Stars & Account Freeze Attack vs. Recovery Path",
        "diagram_subtitle": "How fake Mini Apps steal OTPs and set hostile Cloud Passwords, plus lockout fixes",
        "diagram_takeaway": "Enable Cloud Password and Recovery Email now—attacker locks force a 7-day wait.",
        "diagram_steps": [
            {
                "title": "1. Bait Message",
                "line1": "Friend sends Premium Gift",
                "line2": "Or 24h Freeze warning DM",
                "metric": "Urgency / Reward Hook",
            },
            {
                "title": "2. OTP Harvest",
                "line1": "Fake WebView asks for phone",
                "line2": "Forwards 5-digit login code",
                "metric": "Session Hijacked Live",
            },
            {
                "title": "3. Hostile 2SV",
                "line1": "Sets attacker Cloud Password",
                "line2": "Kicks owner or steals groups",
                "metric": "7-Day Reset Delay",
            },
            {
                "title": "4. Hardened Lock",
                "line1": "Terminate Devices + 2SV ON",
                "line2": "Recovery Email + Passcode",
                "metric": "Phishing OTPs Blocked",
            },
        ],
        "faq": [
            {
                "title": "Why does an attacker enabling a Telegram Two-Step Verification password lock out the real phone owner?",
                "description": "Telegram login codes sent via SMS or inside the app prove only one factor. If you never configured your own Two-Step Verification cloud password, an attacker who captures your login OTP immediately enables a hostile Cloud Password. Without knowing that password—or waiting out Telegram's 7-day unconfirmed reset timer—the real owner cannot log back in on a new device."
            },
            {
                "title": "How can I tell a real Telegram Premium Gift or Telegram Stars link from a phishing WebView?",
                "description": "Genuine Telegram Premium Gifts render natively inside the Telegram client as an interactive gift card button (t.me/giftcode/...) and never open an external browser or Mini App asking you to enter your phone number, SMS code, or 2FA password to claim it. Any gift, Stars, or TON airdrop prompt asking for your login code is 100% phishing."
            },
            {
                "title": "Does Telegram ever send a DM warning that my account will be frozen in 24 hours unless I verify?",
                "description": "No. Messages from handles like Telegram Security, Verification System, or Support Bot claiming your account violates terms and will be frozen within 24 hours are classic phishing lures. Legitimate Telegram service notices appear only inside the verified blue-badged Telegram service chat (ID 777000) and never redirect to third-party WebViews asking for your login OTP."
            },
            {
                "title": "If I kick a hacker out under Settings -> Devices, why does Telegram sometimes say my session is too new?",
                "description": "Telegram enforces a security cooldown (typically 24 hours) during which a newly signed-in device cannot terminate older existing sessions. Unfortunately, attackers abuse this rule in reverse too—which is why checking Settings -> Devices immediately and keeping your own Cloud Password set beforehand is essential."
            },
            {
                "title": "What should I do if a hijacker already changed my Cloud Password and locked me out?",
                "description": "If you still have one active logged-in session on a phone or desktop, go immediately to Settings -> Privacy and Security -> Two-Step Verification and tap Forgot Password or Reset Account to trigger the 7-day countdown, while emailing recover@telegram.org only for genuine access errors. If your account was genuinely frozen or limited for spam caused by hijackers, submit a polite appeal directly through the official @SpamBot inside Telegram."
            }
        ],
        "html": r"""<p class="lead">Telegram users are currently hit by three interlocking account-takeover lures: <strong>Fake Telegram Premium Gift</strong> messages from compromised friends, fraudulent <strong>Telegram Stars and TON airdrop Mini Apps</strong>, and urgent warnings claiming <em>Your account will be frozen in 24 hours—verify here</em>. Each trap funnels victims into a spoofed WebView that steals their phone number and 5-digit login OTP code, then immediately turns on a hostile <strong>Two-Step Verification cloud password</strong> to lock the real owner out for seven days. Terminating rogue sessions under <code>Settings &rarr; Devices</code>, setting your own <strong>Cloud Password, Recovery Email, and Passcode Lock</strong>, and using official freeze appeal channels closes this vulnerability permanently.</p>

<figure class="my-6"><img src="/posts/telegram-gift-stars-ton-airdrop-scams-account-freeze-recovery-diagram.svg" alt="Four-stage Telegram scam containment workflow blocking fake Premium gift and account freeze WebViews, hostile 2SV cloud password lockouts, and session termination" width="1200" height="460" /><figcaption>How Telegram gift, Stars, and fake freeze WebViews capture login OTPs to impose a hostile 7-day 2SV lockout—and how to prevent it.</figcaption></figure>

<h2>Anatomy of the Gift, Stars, TON Airdrop &amp; 24-Hour Freeze Lures</h2>
<p>Unlike older phishing links that looked visibly broken on desktop browsers, modern Telegram scams operate natively inside Telegram chats and <strong>Telegram Mini Apps (WebViews)</strong>, exploiting your existing trust in the app's UI:</p>
<ol>
  <li><strong>The Fake Telegram Premium Gift Card:</strong> A hacked contact sends an authentic-looking message stating <em>You received a gift: Telegram Premium for 3 months</em> paired with an inline button or link disguised as <code>t.me/...</code> or a lookalike WebApp. Clicking <em>Activate Gift</em> opens a Mini App claiming you must verify your phone number and enter the 5-digit confirmation code to credit the subscription.</li>
  <li><strong>Fake Telegram Stars &amp; TON Airdrop Claim Portals:</strong> Exploiting the popularity of Telegram Stars mini-app economies and TON coin games, scammers spin up bots promising free Stars, Fragment usernames, or TON payouts. To <em>connect your account for payout verification</em>, the WebView requests your phone number and login code—or pushes a malicious TON wallet signature drain transaction as detailed in our <a href="/social/telegram-mini-apps-ton-wallet-web3-phishing-permissions-audit">Telegram Mini Apps and TON wallet audit</a>.</li>
  <li><strong>The Your Account Will Be Frozen in 24 Hours Alert:</strong> Attackers rename disposable accounts to <em>Telegram Security</em>, <em>Account Verification</em>, or <em>Support Notice</em> with a stolen verified-badge emoji, sending an official-sounding warning that your account was flagged for policy abuse and will be permanently deleted or frozen within 24 hours unless you verify ownership via their embedded portal.</li>
</ol>
<p>The moment you type your phone number into that fake WebView, the attacker's backend server triggers a genuine Telegram login request for your number. Seconds later, the real Telegram service chat (ID <code>777000</code>) sends you a genuine 5-digit login code—and you type that exact code directly into the attacker's waiting WebView form.</p>

<div class="callout"><strong>Hard Technical Truth:</strong> A real Telegram Premium Gift, Stars transfer, or genuine Telegram notice <em>never</em> opens an external webpage or Mini App asking you to enter a 5-digit login code, SMS OTP, or Cloud Password. Typing a code from chat <code>777000</code> anywhere outside Telegram's native login screen hands over your entire account.</div>

<h2>The Hostile Two-Step Verification 7-Day Lockout Trap</h2>
<p>Why is leaving Telegram without a <strong>Two-Step Verification (Cloud Password)</strong> catastrophic? Because a Telegram login code sent inside the app or by SMS only acts as <em>single-factor</em> authentication when Cloud Password is off.</p>
<p>The instant a phishing script signs into your account using your stolen 5-digit code, automated attacker tooling races to <strong>Settings &rarr; Privacy and Security &rarr; Two-Step Verification</strong> and sets a random password controlled exclusively by the hacker (sometimes paired with their own recovery email). Once a hostile Cloud Password is active:</p>
<ul>
  <li><strong>Immediate New-Device Block:</strong> If the attacker kicks out your older sessions (after Telegram's 24-hour new-device cooldown expires) or you log out by mistake, you cannot sign back in without entering the attacker's Cloud Password.</li>
  <li><strong>Mandatory 7-Day Reset Countdown:</strong> Telegram intentionally enforces a multi-day (typically 7-day) waiting period to reset a forgotten Cloud Password when no trusted recovery email is controlled by the owner—giving scammers an entire week to blast the exact same Premium Gift scam to all your contacts, steal admin ownership of channels, or impersonate you for money.</li>
</ul>

<table>
  <thead>
    <tr>
      <th>Scam Lure / Scenario</th>
      <th>What the Fake WebView Asks For</th>
      <th>Immediate Risk If Entered</th>
      <th>Legitimate Telegram Behavior</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Fake 3-Month Premium Gift</td>
      <td>Phone number + 5-digit Telegram code</td>
      <td>Full session hijack + spam blast to contacts</td>
      <td>Real gifts apply natively via inline Telegram Gift card</td>
    </tr>
    <tr>
      <td>Fake Telegram Stars / TON Airdrop</td>
      <td>Login code or unlimited TON wallet approval</td>
      <td>Account theft and/or instant crypto wallet drain</td>
      <td>Stars &amp; Fragment trades never ask for login OTPs</td>
    </tr>
    <tr>
      <td>24h Account Freeze Notice</td>
      <td><em>Verify ownership</em> via external/Mini App link</td>
      <td>Attacker grabs session &amp; sets hostile 2SV password</td>
      <td>Real notices arrive from verified <code>777000</code> or <code>@SpamBot</code> only</td>
    </tr>
    <tr>
      <td>Spoofed Support Bot Appeal</td>
      <td>Screenshot of code from chat <code>777000</code></td>
      <td>Image OCR reads your OTP and steals account</td>
      <td>Support never asks for login codes or screenshots</td>
    </tr>
  </tbody>
</table>

<h2>Immediate Triage: Terminating Active Sessions via Settings &rarr; Devices</h2>
<p>If you entered a code into a suspicious Mini App or suspect someone else has silent access to your Telegram chats, act before Telegram's 24-hour session window turns against you:</p>
<ol>
  <li>Open Telegram on your primary phone and navigate immediately to <strong>Settings &rarr; Devices</strong> (on Desktop, <strong>Settings &rarr; Privacy and Security &rarr; Active Sessions</strong>).</li>
  <li>Inspect every listed session carefully—look closely for unfamiliar operating systems (for example, <em>Telegram Web</em>, <em>Chrome Linux</em>, <em>Android Emulator</em>, or <em>Telethon / Python script</em> client strings) or strange IP countries.</li>
  <li>Tap <strong>Terminate All Other Sessions</strong> immediately to sever unauthorized access, or tap an individual suspicious device and hit <strong>Terminate Session</strong>.</li>
  <li>If Telegram displays a warning that you cannot terminate older sessions because your current device signed in within the last 24 hours, check whether the attacker's device appeared <em>after</em> yours; keep your genuine session alive, enable Two-Step Verification right away if it is off, and check back at the 24-hour mark to purge rogue sessions.</li>
  <li>Review <strong>Settings &rarr; Privacy and Security &rarr; Blocked Users</strong> and your <em>Sent Messages</em> / <em>Archived Chats</em>—hijack scripts routinely archive outgoing phishing blasts and mute victims so you do not notice friends replying <em>Hey, why did you send me a gift link?</em></li>
</ol>

<h2>Building an Unbreakable Telegram Account Fortress</h2>
<p>Stopping gift, Stars, and freeze phishing permanently requires turning on three layered controls inside <strong>Settings &rarr; Privacy and Security</strong>—take two minutes right now before any scam message arrives:</p>
<ul>
  <li><strong>1. Set Your Own Two-Step Verification Cloud Password + Recovery Email:</strong> Open <strong>Two-Step Verification</strong> and set a strong, unique passphrase stored in a password manager (never your phone number or birthday). Crucially, bind and verify a <strong>Recovery Email</strong> secured with hardware or TOTP 2FA—never skip the recovery email step, and ensure that email uses a distinct password. Even if an attacker captures a 5-digit login code tomorrow, they cannot sign in or hijack your 2SV slot. For related Telegram hardening, see our <a href="/social/how-to-secure-telegram-account-against-hackers">complete Telegram anti-hijack guide</a> and <a href="/social/telegram-business-bots-chat-folders-shared-links-spoofing-defense">spoofed Telegram support handle defense</a>.</li>
  <li><strong>2. Enable Local Passcode Lock (PIN / Biometrics):</strong> Inside <strong>Privacy and Security &rarr; Passcode Lock</strong>, enable a local device passcode with Face ID/fingerprint unlock and auto-lock set to 1–5 minutes. This prevents shoulder-surfers or unlocked device theft from opening your chats or reading chat <code>777000</code> OTPs.</li>
  <li><strong>3. Restrict Group/Channel Adds and Phone Number Visibility:</strong> Set <strong>Phone Number &rarr; Who can see my phone number</strong> to <strong>Nobody</strong> and <strong>Who can find me by my number</strong> to <strong>My Contacts</strong> (or Nobody if you rely on usernames). Set <strong>Invites (Groups &amp; Channels)</strong> to <strong>My Contacts</strong> so random TON airdrop spam bots cannot auto-drop you into scam channels. Also audit connected bots regularly—covered in our <a href="/social/telegram-bot-token-scams-malicious-authorization-security">Telegram bot authorization security teardown</a>.</li>
  <li><strong>4. Enable Sign-In Email &amp; Session Alerts:</strong> Where Telegram offers login email verification on your region/tier, enable it so login codes route via protected email alongside app alerts—and lock down your underlying SIM against porting attacks using our <a href="/how-to/sim-swap-scam-how-to-protect-your-phone-number-2026">SIM swap protection guide</a>.</li>
</ul>

<h2>How to Handle Hostile 2SV Lockouts and Genuine Account Freeze Appeals</h2>
<p>What if the worst has already happened—either an attacker locked you behind a hostile Cloud Password, or Telegram legitimately froze/limited your account after a hijacker spammed thousands of users with gift links?</p>
<ol>
  <li><strong>Recovering From a Hostile Cloud Password:</strong> On the login screen when prompted for the unknown Cloud Password, tap <strong>Forgot Password?</strong> If you still hold an authenticated session on another phone or desktop, use it to trigger <strong>Reset Account</strong> inside <em>Two-Step Verification</em>. Telegram starts a mandatory 7-day countdown before resetting the account; wait out the timer without letting the attacker cancel it, then immediately re-register and set your own Cloud Password first. Note that resetting an unrecoverable 2SV account wipes cloud chat history if no active session remains, which is why setting your own Cloud Password beforehand is non-negotiable.</li>
  <li><strong>Appealing a Genuine Frozen or Spam-Limited Account:</strong> Never trust random Telegram bots, X/Twitter replies, or paid account unban services—they are 100% recovery scams. If your account is actually frozen or restricted (you receive a notice that you can only message mutual contacts or your account status is frozen), open the official verified <strong><code>@SpamBot</code></strong> directly inside Telegram (look for the official blue verification checkmark), tap <strong>Start</strong>, and follow the built-in appeal prompt to explain calmly that your account was compromised via a gift phishing link, has now terminated all rogue sessions, and enabled Two-Step Verification.</li>
  <li><strong>Web &amp; Email Escalation for Login Blocks:</strong> If you cannot access Telegram at all due to phone number bans or persistent login errors, submit a concise report solely through Telegram's official support page (<code>telegram.org/support</code>) or the in-app help flow—never share your login codes with anyone claiming to expedite tickets.</li>
</ol>

<pre><code># 60-second Telegram security checkup:
Settings -&gt; Devices                 -&gt; Terminate unknown Web/Linux/Windows sessions
Settings -&gt; Privacy &amp; Security:
  -&gt; Two-Step Verification          -&gt; ON (strong Cloud Password + 2FA Recovery Email)
  -&gt; Passcode Lock                  -&gt; ON (auto-lock 1-5 mins + biometrics)
  -&gt; Phone Number                   -&gt; Visibility: Nobody | Discovery: My Contacts
  -&gt; Invites                        -&gt; My Contacts only
Official freeze/limit appeal ONLY via: @SpamBot (blue checkmark) or telegram.org/support</code></pre>
<p>Once your session list and Two-Step Verification Cloud Password are secured, audit <em>Settings &rarr; Privacy and Security &rarr; Groups &amp; Channels</em> to restrict random invitations to <strong>My Contacts</strong>, disable <em>Allow calling me</em> for unknown numbers, and alert close contacts immediately if the attacker already spammed your chat list before eviction so friends do not tap cloned gift links sent in your name.</p>""",
    },
]


def main():
    svg_errs = check_svg_limits(POSTS)
    meta_errs = check_meta_and_word_counts(POSTS)
    if svg_errs or meta_errs:
        sys.exit(1)
    save_batch(POSTS, PLANNED_ROUTES)
    print("ALL 5 SOCIAL POSTS (#782-#786) GENERATED AND SAVED CLEANLY.")


if __name__ == "__main__":
    main()
