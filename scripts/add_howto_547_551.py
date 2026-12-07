import json
import os
import re
import sys

sys.path.append(os.path.abspath("scripts"))
from rich_post_helper import save_batch, strip_tags, count_words


def check_svg_limits(posts):
    for p in posts:
        pid = p["id"]
        assert len(p["svg_badge"]) <= 22, f"{pid} svg_badge too long: {len(p['svg_badge'])}"
        assert len(p["svg_title_1"]) <= 38, f"{pid} svg_title_1 too long: {len(p['svg_title_1'])}"
        assert len(p["svg_title_2"]) <= 38, f"{pid} svg_title_2 too long: {len(p['svg_title_2'])}"
        assert len(p["svg_sub_1"]) <= 78, f"{pid} svg_sub_1 too long: {len(p['svg_sub_1'])}"
        assert len(p["svg_sub_2"]) <= 78, f"{pid} svg_sub_2 too long: {len(p['svg_sub_2'])}"
        assert len(p["svg_cards"]) == 3, f"{pid} svg_cards must be 3"
        for idx, c in enumerate(p["svg_cards"]):
            assert len(c["title"]) <= 18, f"{pid} card {idx} title too long: {len(c['title'])}"
            assert len(c["sub"]) <= 24, f"{pid} card {idx} sub too long: {len(c['sub'])}"
            for bk in ("b1", "b2", "b3"):
                assert len(c[bk]) <= 32, f"{pid} card {idx} {bk} too long: {len(c[bk])}"
        assert len(p["diagram_title"]) <= 65, f"{pid} diagram_title too long: {len(p['diagram_title'])}"
        assert len(p["diagram_subtitle"]) <= 95, f"{pid} diagram_subtitle too long: {len(p['diagram_subtitle'])}"
        assert len(p["diagram_takeaway"]) <= 95, f"{pid} diagram_takeaway too long: {len(p['diagram_takeaway'])}"
        assert len(p["diagram_steps"]) == 4, f"{pid} diagram_steps must be 4"
        for idx, s in enumerate(p["diagram_steps"]):
            assert len(s["title"]) <= 20, f"{pid} step {idx} title too long: {len(s['title'])}"
            assert len(s["line1"]) <= 29, f"{pid} step {idx} line1 too long: {len(s['line1'])}"
            assert len(s["line2"]) <= 29, f"{pid} step {idx} line2 too long: {len(s['line2'])}"
            assert len(s["metric"]) <= 25, f"{pid} step {idx} metric too long: {len(s['metric'])}"


def check_editorial_limits(posts):
    for p in posts:
        pid = p["id"]
        assert '"' not in p["title"], f"{pid} title contains double quote"
        assert '"' not in p["metaTitle"], f"{pid} metaTitle contains double quote"
        assert '"' not in p["metaDescription"], f"{pid} metaDescription contains double quote"
        assert len(p["metaTitle"]) <= 70, f"{pid} metaTitle > 70: {len(p['metaTitle'])}"
        assert 145 <= len(p["metaDescription"]) <= 160, (
            f"{pid} metaDescription length {len(p['metaDescription'])} not in 145-160"
        )
        ex_w = len(strip_tags(p["excerpt"]).split())
        desc_w = len(strip_tags(p["description"]).split())
        assert 90 <= ex_w <= 115, f"{pid} excerpt words {ex_w} not in 90-115"
        assert 90 <= desc_w <= 115, f"{pid} description words {desc_w} not in 90-115"
        m_first_p = re.search(r"<p[^>]*>([\s\S]*?)</p>", p["html"])
        first_p_w = len(strip_tags(m_first_p.group(1)).split()) if m_first_p else 0
        assert 90 <= first_p_w <= 120, f"{pid} first <p> words {first_p_w} not in 90-120"
        total_w = count_words(p["html"])
        assert total_w >= 1650, f"{pid} total html words {total_w} < 1650"


posts = [
    {
        "id": 547,
        "slug": "how-to-move-apps-to-private-space-android-15-hide-banking-apps",
        "title": "How to Set Up Android 15 Private Space to Hide Banking, UPI & Work Apps Safely (2026)",
        "metaTitle": "Set Up Android 15 Private Space: Hide Banking & UPI Apps (2026)",
        "metaDescription": "Set up Android 15 Private Space step by step to isolate banking, UPI, and work apps with a separate Google account, custom PIN, and hidden launcher tile.",
        "metaKeywords": "android 15 private space setup, hide banking apps android 15, move apps to private space, android private space upi otp, isolate apps android 15 pin, hide private space tile",
        "excerpt": "Handing your unlocked phone to a child, friend, or repair technician exposes banking apps, UPI wallets, and corporate authenticators unless they sit behind a true OS boundary. Android 15 Private Space creates an isolated secondary profile with its own Credential Encrypted keystore keys, separate Google account, independent lock PIN, and zero launcher visibility when locked. This step-by-step guide walks through creating Private Space, installing clean banking and UPI instances without cloning stale data, hiding the Private Space container from your app drawer, and navigating SMS OTP, autofill, and notification boundaries safely.",
        "description": "Learn how to configure Android 15 Private Space step by step to isolate UPI, banking, brokerage, and work apps behind an independent lock screen and separate filesystem encryption keys. This practical guide walks through creating the Private Space secondary profile, signing in with a dedicated Google account so Play Store downloads never leak, setting a distinct PIN or alternate fingerprint, hiding the Private Space tile completely from your app drawer, auditing isolation with ADB commands, and understanding why SMS OTP auto-read, autofill vaults, and Wear OS notifications stay intentionally blocked while locked.",
        "publishedAt": "2026-12-07T05:40:00.000Z",
        "updatedAt": "2026-12-07T05:40:00.000Z",
        "category": {"name": "How-To", "slug": "how-to"},
        "tags": ["Android 15", "Private Space", "Banking Security", "UPI Privacy", "App Isolation"],
        "author": {"name": "Aditya Yogi", "slug": "aditya-yogi"},
        "altImage": "Diagram illustrating Android 15 Private Space four-stage setup from profile creation and Google account separation to PIN locking and launcher hiding",
        "faq": [
            {
                "title": "Does moving an app to Android 15 Private Space transfer my existing chats and login session?",
                "description": "No. Android 15 does not physically move app data directories from your primary user (User 0) into the Private Space user profile because their Credential Encrypted (CE) storage keys are cryptographically separate. Installing an app inside Private Space creates a fresh instance inside the isolated profile, so you must sign in again and re-bind UPI SIM verification before uninstalling the copy on your main profile."
            },
            {
                "title": "Why do UPI apps inside Private Space fail to auto-read bank SMS OTPs?",
                "description": "SMS messages arrive in the primary user's telephony database by default and are not bridged into Private Space when the space is locked or restricted. For initial UPI device binding (which sends an encrypted outbound SMS from your SIM), keep SIM permissions allowed while Private Space is unlocked, or manually type 6-digit login OTPs from your main notification shade."
            },
            {
                "title": "Can I hide the Private Space container completely so nobody sees it at the bottom of my app drawer?",
                "description": "Yes. Unlock Private Space, tap the gear icon inside the Private Space header, select Hide Private Space, and enable Hide Private Space when it is locked. Once locked, the entire container disappears from your app drawer and you reveal it only by typing private space into the Pixel Launcher or supported OEM search bar."
            },
            {
                "title": "What happens to Private Space notifications and background sync when I lock my phone?",
                "description": "When Private Space is locked, Android halts the profile processes (am stop-user equivalent), meaning banking, email, or messaging apps inside Private Space cannot run background jobs, display notifications, appear in Recents, or surface in Android Sharesheet until you unlock the container again."
            },
            {
                "title": "How is Android 15 Private Space different from Samsung Secure Folder or third-party app lockers?",
                "description": "Third-party app lockers only draw an overlay on top of an unlocked app and leave files, notifications, and Play Store purchase history exposed. Android 15 Private Space uses native Linux multi-user isolation (USER_TYPE_PROFILE_PRIVATE) built directly into AOSP, while Samsung Secure Folder uses Samsung Knox containerization with an enterprise work-profile variant on One UI."
            }
        ],
        "svg_badge": "ANDROID 15 SECURITY",
        "svg_title_1": "Android 15 Private Space",
        "svg_title_2": "Isolate Banking & UPI Apps",
        "svg_sub_1": "Create a hardware-backed secondary user with an independent PIN, separate",
        "svg_sub_2": "Play Store account, and hidden app drawer tile to protect financial apps.",
        "svg_cards": [
            {
                "title": "Profile Isolation",
                "sub": "Separate CE/DE keys",
                "b1": "Dedicated Android user ID",
                "b2": "Separate Play Store account",
                "b3": "No shared media or contacts",
            },
            {
                "title": "Independent Lock",
                "sub": "Beyond screen PIN",
                "b1": "Unique PIN vs phone unlock",
                "b2": "Auto-lock on screen sleep",
                "b3": "Halts background processes",
            },
            {
                "title": "Stealth Drawer",
                "sub": "Zero visual footprint",
                "b1": "Hide tile when space locked",
                "b2": "Search private space to open",
                "b3": "Blocks Recents & Sharesheet",
            },
        ],
        "diagram_title": "Android 15 Private Space Isolation & Banking Setup Workflow",
        "diagram_subtitle": "How AOSP Private Profile keys, separate PIN lock, and launcher stealth isolate banking apps",
        "diagram_takeaway": "Use a unique PIN and alt Google account, then uninstall main-screen banking copies cleanly.",
        "diagram_steps": [
            {
                "title": "1. Create Profile",
                "line1": "Settings > Security > Private",
                "line2": "Allocate isolated CE keystore",
                "metric": "New Android User Profile",
            },
            {
                "title": "2. Bind Lock & ID",
                "line1": "Sign in alt Google account",
                "line2": "Set unique PIN + fingerprint",
                "metric": "Separate auth credential",
            },
            {
                "title": "3. Install & Verify",
                "line1": "Install banking & UPI apps",
                "line2": "Complete SIM SMS binding",
                "metric": "Purge main-screen clones",
            },
            {
                "title": "4. Hide & Auto-Lock",
                "line1": "Hide tile when locked ON",
                "line2": "Set lock timeout to 5 mins",
                "metric": "Zero drawer/Recents leak",
            },
        ],
        "html": """<p>Lending an unlocked Android smartphone to a family member, colleague, or repair technician creates an immediate financial risk if banking portals, UPI payment apps, password managers, and corporate authenticators live on your primary home screen. Introduced natively in Android 15, Private Space solves this without fragile overlay app lockers by spawning an isolated secondary user profile with separate filesystem encryption keys, an independent lock screen credential, and zero background leakage once locked. In this practical step-by-step guide, you will learn how to create Private Space properly, assign a dedicated Google account, migrate banking and UPI apps safely, hide the Private Space container from your app drawer, and handle SMS OTP and autofill limitations without breaking daily payments.</p>

<h2>Why Android 15 Private Space Beats Third-Party App Lockers</h2>
<p>Traditional app lockers from the Play Store rely on Android Accessibility Services or usage-stats polling to detect when you launch a target app and draw a PIN overlay window on top of it. Because the underlying app still runs inside your primary user space (User 0), its notifications still pop up on your lock screen, its thumbnails still appear in the Recents switcher, its APK appears in your main app list, and other apps with broad storage or Accessibility permissions can inspect screen content or metadata.</p>
<p>Android 15 Private Space operates at the OS framework and kernel boundary using a dedicated profile type (<code>android.os.usertype.profile.PRIVATE</code>). When you lock Private Space, Android unmounts its Credential Encrypted (CE) storage keys, terminates every running process inside that container, suppresses all notifications, and removes its apps from the Launcher, Recents, Sharesheet, and Settings app list. If you want a deep dive into the keystore cryptography and binder isolation behind this feature, read our technical breakdown of <a href="/tech/android-private-space-secondary-user-encryption-keys-isolation-explained">Android Private Space secondary user architecture and encryption keys</a>.</p>

<figure class="my-6">
  <img src="/posts/how-to-move-apps-to-private-space-android-15-hide-banking-apps-diagram.svg" alt="Four-stage diagram showing Android 15 Private Space setup: creating the isolated user profile, linking a separate Google account and PIN, installing and verifying banking apps, and hiding the launcher tile" width="1200" height="460" />
  <figcaption>End-to-end Android 15 Private Space hardening pipeline: isolating banking and UPI apps inside a cryptographically separate secondary profile.</figcaption>
</figure>

<h2>Pre-Flight Checklist Before Creating Private Space</h2>
<p>Before opening Settings, verify three platform prerequisites so you do not hit OEM blocks or lose access to an active UPI SIM binding:</p>
<ul>
  <li><strong>Confirm Android 15+ and Launcher Support:</strong> Pixel phones on Android 15+ support Private Space natively in Pixel Launcher. On third-party skins, verify whether your OEM preserves AOSP Private Space (for example, Nothing OS 3.0 and Motorola Hello UI keep it, whereas Samsung One UI steers users toward Knox-backed Secure Folder—compare both in our guide on <a href="/how-to/how-to-lock-individual-apps-fingerprint-samsung-secure-folder-xiaomi">locking individual Android apps with Samsung Secure Folder and Xiaomi App Lock</a>).</li>
  <li><strong>Check Google Account Policy:</strong> Private Space cannot be created if your primary profile is managed by an enterprise Mobile Device Management (MDM) controller or Google Family Link supervision. You also need either an existing secondary Google account or 2 minutes to create a burner/vault Google account for isolated Play Store downloads.</li>
  <li><strong>Keep Your Primary Banking SIM Active in Slot 1:</strong> Indian UPI apps (Google Pay, PhonePe, BHIM, HDFC, SBI YONO) perform silent outbound SMS verification when activated inside a fresh profile. Ensure your registered mobile number has active SMS balance or an unlimited SMS pack before deleting the main-screen app copy.</li>
</ul>

<h2>Step 1: Create and Initialize Private Space on Android 15</h2>
<p>Follow this exact path to provision the encrypted container and avoid tying it to your main unlock PIN:</p>
<ol>
  <li>Open <strong>Settings</strong> &gt; <strong>Security &amp; privacy</strong>.</li>
  <li>Scroll down to the Privacy section and tap <strong>Private space</strong>.</li>
  <li>Authenticate using your current device PIN, pattern, or fingerprint.</li>
  <li>Tap <strong>Set up</strong> on the introductory screen explaining profile isolation.</li>
  <li>When prompted to sign in to a Google account for Private Space, tap <strong>Sign in</strong> and enter a <em>separate</em> secondary Google account rather than your primary Gmail.</li>
</ol>

<div class="callout">
  <strong>Why a Separate Google Account Matters:</strong> If you sign in to Private Space with your main Google account, Play Store purchase history, app recommendations, Chrome sync tabs, and Google Drive auto-backups can still reveal which banking, crypto, or trading apps you installed inside the vault. A dedicated vault Google account keeps Play Store telemetry and backup snapshots cleanly separated.
</div>

<h2>Step 2: Configure an Independent Lock Screen PIN &amp; Auto-Lock Timer</h2>
<p>During setup, Android 15 asks whether you want to reuse your existing device screen lock or choose a new lock specifically for Private Space. Always choose <strong>Use new lock</strong>:</p>
<ol>
  <li>Select <strong>Choose new lock</strong> and choose <strong>PIN</strong> or <strong>Password</strong> (avoid predictable 4-digit patterns). Enter a strong 6-to-8 digit PIN or alphanumeric passphrase that is completely different from your main phone unlock PIN.</li>
  <li>Optionally enroll a secondary fingerprint (for example, your left ring finger instead of your primary thumb) so a coerced or casual main-finger unlock does not immediately open your financial apps.</li>
  <li>Once Private Space finishes provisioning, scroll to the very bottom of your app drawer, unlock the <strong>Private</strong> container, tap the <strong>Settings gear icon</strong> inside the container header, and set <strong>Lock private space automatically</strong> to <strong>Every time device locks</strong> or <strong>After 5 minutes of inactivity</strong> (never leave it on <em>Only after device restarts</em>).</li>
</ol>
<p>When traveling across borders or high-risk environments, pair this auto-lock behavior with full biometric suppression by following our guide on <a href="/how-to/how-to-enable-android-lockdown-mode-disable-biometrics-travel-border">enabling Android Lockdown Mode to disable biometrics</a>.</p>

<h2>Step 3: Install Banking, UPI, and 2FA Apps Inside Private Space</h2>
<p>Android 15 deliberately avoids "drag-and-drop" app data migration from your main profile to Private Space because User 0 data is encrypted under a different user key. Instead, install fresh instances inside the container and decommission the exposed main copies cleanly:</p>
<ol>
  <li>Scroll to the bottom of the app drawer, unlock <strong>Private</strong>, and tap the <strong>Install</strong> button (plus icon) or open the Play Store icon tagged with the small lock badge inside Private Space.</li>
  <li>Download your banking apps, UPI apps, brokerages, or hardware-token companion tools (see our roundup of <a href="/apps/best-two-factor-security-key-apps-android-yubikey-authenticator">secure hardware key and 2FA authenticator apps for Android</a>).</li>
  <li>Alternative quick method for apps already on your main screen: long-press the app icon on your main home screen or app drawer, tap <strong>Install in private</strong> (supported launchers), wait for the Play Store download inside the container, and sign in.</li>
  <li>Open each banking or UPI app inside Private Space while it remains unlocked, grant temporary SMS/Phone permissions for SIM binding, complete your debit card / MPIN / Aadhaar KYC checks, and confirm a small test balance inquiry works.</li>
  <li><strong>Critical Final Cleanup:</strong> Long-press the old banking app on your <em>main</em> profile and tap <strong>Uninstall</strong>. Leaving a duplicate logged-in copy on your main screen defeats the entire point of isolating Private Space.</li>
</ol>

<h2>Step 4: Hide the Private Space Tile From Your Launcher</h2>
<p>By default, a gray pill labeled <strong>Private</strong> sits permanently at the bottom of your app drawer, tipping off anyone scrolling through your phone that hidden apps exist. Android 15 lets you make the container completely invisible when locked:</p>
<ol>
  <li>Unlock Private Space at the bottom of the app drawer.</li>
  <li>Tap the <strong>Gear (Settings)</strong> icon inside the Private Space header box.</li>
  <li>Tap <strong>Hide Private space</strong> and toggle on <strong>Hide Private space when it's locked</strong>.</li>
  <li>Lock Private Space using the top-right lock icon inside the box. The container vanishes immediately from the app drawer.</li>
</ol>
<p>To reopen your hidden vault later, open your app drawer search bar and type <code>private space</code>. The hidden entry appears as a search result, prompts for your dedicated Private Space PIN or fingerprint, and reveals your banking apps until the next lock cycle.</p>

<h2>Verifying Isolation Status via ADB (Optional Technical Audit)</h2>
<p>Power users and security auditors can confirm that Private Space runs as a distinct Android user profile and verify its running state over USB debugging with <code>adb</code>:</p>
<pre><code>adb shell pm list users
# Example output:
# Users:
#   UserInfo{0:Owner:4c13} running
#   UserInfo{11:Private space:20001030}

adb shell cmd user list --all
adb shell dumpsys user | findstr /I "Private"</code></pre>
<p>Notice that when Private Space is locked, User 11 no longer shows the <code>running</code> flag—Android stops the user profile completely rather than leaving banking services resident in RAM. If you want to verify which packages reside solely inside User 11 versus User 0, run:</p>
<pre><code>adb shell pm list packages --user 11 -3</code></pre>
<p>Confirm your banking and UPI package names appear under User 11 and no longer appear under <code>adb shell pm list packages --user 0 -3</code>.</p>

<h2>Navigating OTPs, Autofill, and Wearables: What Breaks When Locked</h2>
<p>Because Private Space enforces strict cross-profile boundaries, several everyday conveniences behave differently. Review this comparison table before moving mission-critical apps so you are not caught off guard at a checkout counter:</p>

<table>
  <thead>
    <tr>
      <th>Feature / Interaction</th>
      <th>Main Profile (User 0)</th>
      <th>Private Space (Unlocked)</th>
      <th>Private Space (Locked)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>App Drawer &amp; Recents Visibility</strong></td>
      <td>Always visible</td>
      <td>Visible inside Private section</td>
      <td>Hidden from Recents &amp; optional Drawer stealth</td>
    </tr>
    <tr>
      <td><strong>Lock Screen Notifications</strong></td>
      <td>Shown per notification settings</td>
      <td>Shown with lock badge</td>
      <td>Completely suppressed &amp; processes stopped</td>
    </tr>
    <tr>
      <td><strong>SMS OTP Auto-Read</strong></td>
      <td>Automatic via SMS Retriever API</td>
      <td>Manual copy/paste from main SMS app</td>
      <td>Blocked; apps cannot run or read SMS</td>
    </tr>
    <tr>
      <td><strong>Password Manager Autofill</strong></td>
      <td>System autofill provider active</td>
      <td>Uses Private Space's own autofill app</td>
      <td>Unavailable</td>
    </tr>
    <tr>
      <td><strong>Gallery &amp; File Picker Access</strong></td>
      <td>Full main DCIM/Downloads access</td>
      <td>Isolated media store; explicit Share to export</td>
      <td>CE storage keys evicted; files unreadable</td>
    </tr>
    <tr>
      <td><strong>Smartwatch / Wear OS Sync</strong></td>
      <td>Full notification mirroring</td>
      <td>Limited/isolated per companion setup</td>
      <td>Zero alerts pushed to watch</td>
    </tr>
  </tbody>
</table>

<h3>How to Handle Password Managers and QR Scans Smoothly</h3>
<ul>
  <li><strong>Install a Secondary Autofill Vault Instance:</strong> Because Private Space cannot query your main profile's Bitwarden or KeePassDX provider, install Bitwarden or Proton Pass inside Private Space (or keep only your financial passwords in a separate KeePass database inside the container) and set it under Private Space's <em>Passwords, passkeys &amp; accounts</em> menu.</li>
  <li><strong>Use Quick-Launch Shortcuts Only While Unlocked:</strong> Never rely on widget shortcuts for Private Space apps—Android blocks home-screen widgets for Private Space by design.</li>
  <li><strong>Combine With Account-Level Financial Safeguards:</strong> Even with Private Space enabled, protect the underlying identity layer against SIM swap and KYC tampering by following our checklist on <a href="/how-to/how-to-protect-aadhaar-pan-bank-accounts-kyc-fraud-ckyc-freeze">protecting Aadhaar, PAN, and bank accounts against KYC fraud</a>.</li>
</ul>

<h2>How to Recover or Delete Private Space Safely</h2>
<p>If you forget your dedicated Private Space PIN, Android cannot recover it from your primary lock screen credential; you will have to delete and recreate the Private Space container. Go to <strong>Settings &gt; Security &amp; privacy &gt; Private space</strong>, authenticate with your main phone lock, tap <strong>Delete private space</strong>, and confirm. Deleting Private Space permanently wipes User 11's CE encryption keys and all app data inside it without touching your main profile's photos, WhatsApp chats, or contacts.</p>""",
    },
    {
        "id": 548,
        "slug": "how-to-fix-strict-nat-double-nat-router-cgnat-gaming-port-forwarding",
        "title": "How to Fix Double NAT, Strict NAT & CGNAT Port Forwarding Issues on Home Wi-Fi (2026)",
        "metaTitle": "Fix Double NAT, Strict NAT & CGNAT Port Forwarding Issues (2026)",
        "metaDescription": "Fix Strict NAT on PS5, Xbox, and home servers. Spot Double NAT vs 100.64.0.0/10 CGNAT via tracert, set ONT Bridge Mode, or bypass with IPv6 and Tailscale.",
        "metaKeywords": "fix double nat strict nat, cgnat port forwarding fix, ps5 xbox nat type 3 strict, ont bridge mode setup, 100.64.0.0/10 cgnat check, tailscale bypass cgnat",
        "excerpt": "Strict NAT (Type 3) on PlayStation or Xbox and broken router port forwarding usually stem from one of two hidden network layers: Double NAT inside your own home between an ISP modem-router and your personal Wi-Fi router, or Carrier-Grade NAT (CGNAT) upstream at your ISP. Port forwarding rules silently fail in both scenarios because unsolicited inbound packets never reach your LAN gateway. This diagnostic guide shows how to pinpoint Double NAT versus 100.64.0.0/10 CGNAT in sixty seconds using tracert and WAN IP checks, configure true ONT Bridge Mode or DMZ fallback, and bypass unfixable CGNAT cleanly with IPv6 or Tailscale.",
        "description": "Solve Strict NAT, Moderate NAT, and broken port forwarding for PS5, Xbox Series X, PC multiplayer lobbies, and self-hosted home labs. Learn how to distinguish local Double NAT from ISP Carrier-Grade NAT (CGNAT) using WAN IP verification and traceroute hop inspection across the 100.64.0.0/10 range. Step through converting an ISP ONT combo gateway into pure Bridge Mode with PPPoE passthrough, configuring a safe static-IP DMZ fallback when bridge settings are locked, enabling UPnP or manual port ranges properly, and deploying IPv6 or WireGuard mesh tunnels like Tailscale when your ISP refuses a public IPv4 address.",
        "publishedAt": "2026-12-07T05:30:00.000Z",
        "updatedAt": "2026-12-07T05:30:00.000Z",
        "category": {"name": "How-To", "slug": "how-to"},
        "tags": ["Double NAT", "Strict NAT", "CGNAT", "Port Forwarding", "PS5 Xbox Gaming"],
        "author": {"name": "Aditya Yogi", "slug": "aditya-yogi"},
        "altImage": "Four-step network troubleshooting diagram showing how to diagnose Double NAT vs CGNAT, enable ONT Bridge Mode or DMZ, and achieve Open NAT or Tailscale bypass",
        "faq": [
            {
                "title": "What is the fastest way to tell the difference between Double NAT and ISP CGNAT?",
                "description": "Log into your primary router's WAN status page and compare its WAN IPv4 address with the public IP shown on an external lookup tool like ifconfig.me. If your router WAN IP starts with 192.168.x.x, 10.x.x.x, or 172.16-31.x.x, you have local Double NAT (two routers behind each other). If your router WAN IP is in 100.64.0.0 through 100.127.255.255 or differs from your browser public IP despite a single router, your ISP has placed you behind Carrier-Grade NAT (CGNAT)."
            },
            {
                "title": "Why does enabling UPnP or forwarding ports still leave my PS5 or Xbox on Strict NAT?",
                "description": "Port forwarding and UPnP only instruct the router directly handling your console to open a port. If an upstream ISP ONT or CGNAT gateway sits in front of that router and lacks the matching mapping, incoming peer packets get dropped before they ever reach your console's router."
            },
            {
                "title": "Is putting my personal router into the ISP gateway's DMZ safe?",
                "description": "Yes, provided you put only your personal router's WAN IP in the ISP modem's DMZ—never put a Windows PC or NAS directly in the DMZ. Your personal router keeps its own SPI firewall, NAT table, and port rules active, so all LAN devices remain protected while avoiding double translation headaches."
            },
            {
                "title": "Can I forward ports if my fiber or 5G AirFiber ISP uses CGNAT?",
                "description": "No traditional IPv4 port forwarding rule on your home router can pierce ISP-level CGNAT because hundreds of subscribers share one public IPv4 address upstream. Your three solutions are requesting a public/static IPv4 add-on from your ISP, shifting services to native IPv6 (which bypasses NAT entirely), or running a mesh VPN such as Tailscale or Cloudflare Tunnel for self-hosted apps."
            },
            {
                "title": "Should I turn on both UPnP and manual Port Forwarding for the same game ports?",
                "description": "No. Combining manual port forwarding and UPnP for identical ports on many consumer routers causes state-table conflicts or port-mapping rejection. Use either clean manual static reservations + port rules for one console, or rely solely on UPnP when multiple consoles share one household."
            }
        ],
        "svg_badge": "NAT & PORT FORWARDING",
        "svg_title_1": "Fix Double NAT, Strict NAT",
        "svg_title_2": "& CGNAT Port Forwarding",
        "svg_sub_1": "Diagnose 192.168 vs 100.64.0.0/10 hops, configure ONT Bridge Mode or DMZ,",
        "svg_sub_2": "and unlock Open NAT for consoles or bypass ISP CGNAT with IPv6/Tailscale.",
        "svg_cards": [
            {
                "title": "Hop Diagnostics",
                "sub": "Double NAT vs CGNAT",
                "b1": "Compare WAN IP vs public IP",
                "b2": "Spot 100.64.0.0/10 CGNAT hop",
                "b3": "Check two RFC1918 hops",
            },
            {
                "title": "Local Fix: Bridge",
                "sub": "Eliminate router #2",
                "b1": "Set ISP ONT to Bridge Mode",
                "b2": "Move PPPoE to your router",
                "b3": "DMZ fallback if locked ONT",
            },
            {
                "title": "ISP CGNAT Bypass",
                "sub": "No public IPv4 needed",
                "b1": "Request ISP public IPv4",
                "b2": "Enable native IPv6 /64 PD",
                "b3": "Tailscale / WireGuard relay",
            },
        ],
        "diagram_title": "Double NAT vs CGNAT Diagnostic & Remediation Pipeline",
        "diagram_subtitle": "Pinpointing whether packet translation fails inside your home rack or upstream at the ISP edge",
        "diagram_takeaway": "Local Double NAT needs ONT Bridge; 100.64.0.0/10 CGNAT needs public IP, IPv6, or Tailscale.",
        "diagram_steps": [
            {
                "title": "1. Trace & Compare",
                "line1": "tracert 1.1.1.1 hop 1 & 2",
                "line2": "Check router WAN IP vs web IP",
                "metric": "Identify NAT layer count",
            },
            {
                "title": "2. Spot CGNAT Range",
                "line1": "100.64.0.0/10 = ISP CGNAT",
                "line2": "Two 192.168/10 = Double NAT",
                "metric": "Pick local vs ISP path",
            },
            {
                "title": "3. Flatten Local NAT",
                "line1": "ISP ONT Bridge + PPPoE auth",
                "line2": "Or static WAN IP into DMZ",
                "metric": "Single router owns WAN",
            },
            {
                "title": "4. Open NAT / Tunnel",
                "line1": "Enable UPnP or static ports",
                "line2": "Use IPv6 or Tailscale CGNAT",
                "metric": "NAT Type 2 / Open fixed",
            },
        ],
        "html": """<p>Seeing <strong>Strict NAT</strong> or <strong>NAT Type 3</strong> on a PlayStation 5, Xbox Series X, or Steam multiplayer lobby—or watching every self-hosted Jellyfin, Minecraft, or WireGuard port-forwarding rule silently time out—almost always points to layered address translation blocking unsolicited inbound packets. Most users waste hours toggling UPnP and rebooting consoles without realizing whether they are fighting local <strong>Double NAT</strong> between an ISP ONT modem-router and their personal Wi-Fi router, or upstream <strong>Carrier-Grade NAT (CGNAT)</strong> inside the ISP core network. In this guide, you will diagnose the exact layer in under two minutes, eliminate Double NAT using ONT Bridge Mode or a safe DMZ passthrough, and bypass unfixable CGNAT via IPv6 or Tailscale.</p>

<h2>Double NAT vs. CGNAT: Understanding Which Wall Is Blocking You</h2>
<p>Before changing any router setting, understand what is happening to your packets. Every consumer IPv4 router performs Network Address Translation (NAT) so dozens of LAN devices can share one WAN IP. Problems explode when <em>two</em> NAT layers stack in series:</p>
<ul>
  <li><strong>Local Double NAT:</strong> Your ISP installed a fiber ONT or cable modem with a built-in router (e.g., <code>192.168.1.1</code>), and you plugged your own ASUS, TP-Link, or UniFi router's WAN port into its LAN port (creating a second subnet like <code>192.168.50.1</code>). Both boxes run firewalls and NAT tables, breaking UPnP and doubling port translation.</li>
  <li><strong>ISP Carrier-Grade NAT (CGNAT):</strong> Even with a single home router, your ISP assigns your router a shared RFC 6598 private address from <code>100.64.0.0/10</code> (<code>100.64.0.0</code> to <code>100.127.255.255</code>) and translates thousands of homes behind one public IPv4 address at their regional POP. Read our deep dive on <a href="/tech/cgnat-carrier-grade-nat-ipv6-port-forwarding-limitations-explained">CGNAT limitations and why IPv4 port forwarding fails on fiber and 5G</a> for the full packet-level architecture.</li>
</ul>

<figure class="my-6">
  <img src="/posts/how-to-fix-strict-nat-double-nat-router-cgnat-gaming-port-forwarding-diagram.svg" alt="Diagnostic flowchart comparing local Double NAT detection and ONT Bridge Mode resolution against 100.64.0.0/10 ISP CGNAT bypass with IPv6 or Tailscale" width="1200" height="460" />
  <figcaption>How to distinguish local Double NAT from ISP Carrier-Grade NAT (CGNAT) and apply the exact architectural fix.</figcaption>
</figure>

<h2>Step 1: 60-Second Diagnostic Using Traceroute &amp; Router WAN IP</h2>
<p>Run this two-part test from a Windows PC or Mac connected to your primary gaming Wi-Fi or Ethernet switch:</p>
<pre><code># Windows CMD / PowerShell
tracert -d -h 5 1.1.1.1
curl.exe -s https://api.ipify.org

# macOS / Linux Terminal
traceroute -n -m 5 1.1.1.1
curl -s https://api.ipify.org</code></pre>
<p>Inspect the first three hops returned by <code>tracert</code> and compare your router's WAN IP (found in your router admin page under <em>Internet / WAN Status</em>) against the public IP returned by <code>api.ipify.org</code>:</p>

<table>
  <thead>
    <tr>
      <th>Traceroute Hop Pattern &amp; WAN IP</th>
      <th>Diagnosis</th>
      <th>Can Home Router Fix It?</th>
      <th>Correct Remediation</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Hop 1: <code>192.168.x.x</code>, Hop 2: public IP (matches <code>ipify</code>)</td>
      <td>Healthy Single NAT</td>
      <td>Yes</td>
      <td>Enable UPnP or forward specific console/app ports cleanly</td>
    </tr>
    <tr>
      <td>Hop 1: <code>192.168.50.1</code>, Hop 2: <code>192.168.1.1</code> (two RFC 1918 hops)</td>
      <td>Local Double NAT</td>
      <td>Yes</td>
      <td>Put ISP ONT in Bridge Mode, or place personal router in ONT DMZ</td>
    </tr>
    <tr>
      <td>Hop 2 or WAN IP in <code>100.64.0.0 – 100.127.255.255</code></td>
      <td>ISP CGNAT (RFC 6598)</td>
      <td>No (IPv4)</td>
      <td>Request ISP Public IPv4, switch to IPv6, or deploy Tailscale</td>
    </tr>
    <tr>
      <td>Router WAN IP is RFC 1918 AND Hop 3 is <code>100.64.x.x</code></td>
      <td>Triple NAT (Double NAT + CGNAT)</td>
      <td>Partial</td>
      <td>Bridge ONT first, then resolve CGNAT upstream</td>
    </tr>
  </tbody>
</table>

<h2>Step 2: Fix Local Double NAT With ONT Bridge Mode (Cleanest Method)</h2>
<p>If your traceroute revealed two private subnets in hops 1 and 2, eliminate the ISP ONT's routing stack so your personal router becomes the sole WAN gateway:</p>
<ol>
  <li><strong>Gather PPPoE / VLAN Credentials First:</strong> Before touching the ISP box, check your ISP welcome email or ONT WAN settings for your PPPoE username, password, and VLAN ID (common fiber ISPs use VLAN tagging such as VLAN 100, 101, or 1815).</li>
  <li><strong>Disable ISP ONT Wi-Fi Radios:</strong> Log into the ISP ONT admin panel (usually <code>192.168.1.1</code> or <code>192.168.0.1</code>) and turn off its 2.4 GHz and 5 GHz Wi-Fi radios so they do not interfere with your main router.</li>
  <li><strong>Switch WAN Connection to Bridge Mode:</strong> Navigate to <em>Network &gt; WAN &gt; Internet Connection</em> on the ONT, change <em>Mode</em> from <strong>Route / PPPoE</strong> to <strong>Bridge</strong>, bind it to LAN Port 1 (if asked), and save. Reboot the ONT.</li>
  <li><strong>Configure Your Personal Router WAN:</strong> Connect an Ethernet cable from ONT Port 1 to your personal router's blue <strong>WAN / Internet</strong> port. Open your personal router UI, enter your PPPoE credentials (or DHCP/Automatic IP if your ISP uses IPoE), and set the exact VLAN ID if required under <em>IPTV / LAN / VLAN</em>.</li>
</ol>
<p>Once connected, verify your personal router's WAN status now displays a real public IPv4 address matching <code>api.ipify.org</code>—or, if your ISP also uses CGNAT, at least a single <code>100.64.x.x</code> hop instead of three layers.</p>

<h2>Step 3: Safe DMZ Passthrough Fallback (When ISP Locks Bridge Mode)</h2>
<p>Many fiber and 5G gateways (such as locked ISP combo routers managed via TR-069) hide or disable Bridge Mode in firmware. You can still neutralize Double NAT cleanly using a router-to-router DMZ:</p>
<ol>
  <li>Log into the ISP gateway and turn off its Wi-Fi radios and UPnP.</li>
  <li>Check the DHCP client list on the ISP gateway and assign a <strong>DHCP Static Lease</strong> to your personal router's WAN MAC address—for example, <code>192.168.1.2</code>.</li>
  <li>Open <em>Security / NAT / Forwarding &gt; DMZ</em> on the ISP gateway, enable DMZ, and enter <code>192.168.1.2</code>.</li>
  <li>Reboot your personal router so it pulls <code>192.168.1.2</code>. All unsolicited inbound traffic now passes straight through the ISP gateway to your personal router's SPI firewall.</li>
</ol>

<div class="callout">
  <strong>Security Rule for DMZ:</strong> Never place a Windows PC, PlayStation, or NAS directly in an ISP DMZ—that exposes every listening SMB, RDP, or web port on that host to internet scanners. Always point the ISP DMZ exclusively at your personal router's WAN IP so your personal router firewall continues filtering traffic.
</div>

<h2>Step 4: Configure UPnP or Static Port Forwarding for Consoles &amp; Home Labs</h2>
<p>Once Double NAT is gone and you have a single public IPv4 WAN address, configure clean port mappings for gaming or self-hosting:</p>
<ul>
  <li><strong>Multi-Console Homes (Use UPnP):</strong> If two PCs or a PS5 and an Xbox play online simultaneously, static port forwarding can only point UDP 3074 to one machine. Assign static DHCP IPs to your consoles, ensure <strong>UPnP</strong> (and NAT-PMP/PCP if offered) is enabled on your single personal router, and keep manual port forwarding lists empty to avoid state-table conflicts.</li>
  <li><strong>Single-Console Strict Optimization (Manual Forwarding):</strong> If UPnP behaves inconsistently, turn UPnP off, bind your console to a static LAN IP (e.g., <code>192.168.50.120</code>), and create clean protocol-specific rules matching the table below.</li>
  <li><strong>Keep Ping Spikes Low Under Load:</strong> Achieving Open NAT does not stop bufferbloat lag when someone starts a 4K download. Pair your NAT cleanup with SQM QoS by reading our guide on <a href="/how-to/how-to-stop-router-bufferbloat-fix-gaming-ping-spikes-sqm">fixing router bufferbloat and gaming ping spikes with SQM</a>.</li>
</ul>

<table>
  <thead>
    <tr>
      <th>Platform / Service</th>
      <th>TCP Ports</th>
      <th>UDP Ports</th>
      <th>Critical Implementation Note</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>PlayStation 5 / PSN</strong></td>
      <td><code>3478–3480</code></td>
      <td><code>3074, 3478–3479</code></td>
      <td>Healthy console behind router reports <strong>NAT Type 2</strong></td>
    </tr>
    <tr>
      <td><strong>Xbox Series X|S</strong></td>
      <td><code>3074</code></td>
      <td><code>88, 500, 3074, 3544, 4500</code></td>
      <td>Set IPv6 Teredo filter disabled if Xbox uses IPv4 NAT</td>
    </tr>
    <tr>
      <td><strong>WireGuard Home VPN</strong></td>
      <td>None</td>
      <td><code>51820</code></td>
      <td>Never exposes TCP ports; silent to port scans</td>
    </tr>
    <tr>
      <td><strong>Minecraft Java / Bedrock</strong></td>
      <td><code>25565</code> (Java)</td>
      <td><code>19132</code> (Bedrock)</td>
      <td>Verify Windows Defender Firewall allows inbound LAN/Public</td>
    </tr>
  </tbody>
</table>

<h3>Watch Out for TR-069 Overrides &amp; PPPoE VLAN Tagging</h3>
<p>If your ISP uses remote TR-069 provisioning on fiber ONTs (common on Nokia, Huawei, ZTE, and Sercomm gateways), a firmware push or central reboot can occasionally overwrite Bridge Mode on Port 1 unless support binds the bridge profile on their OLT side. Whenever your personal router loses PPPoE authentication after an ISP outage, check whether the ONT reverted to Route mode—or keep your personal router's MAC address cloned on the WAN port so DHCP/PPPoE session handoffs match what the ISP radius server expects. When configuring PPPoE directly on your personal router, remember that PPPoE adds an 8-byte header inside Ethernet frames, lowering WAN MTU from <code>1500</code> to <code>1492</code> (set MSS clamping to <code>1452</code> on your router if HTTPS pages hang).</p>

<h2>Step 5: Bypassing ISP CGNAT (100.64.0.0/10) When You Cannot Port Forward</h2>
<p>If your <code>tracert</code> and WAN check prove your ISP places you behind <code>100.64.0.0/10</code> CGNAT, no router setting on Earth will open an inbound IPv4 port. You have three reliable solutions depending on whether you are gaming or self-hosting:</p>
<ol>
  <li><strong>Request Public Dynamic or Static IPv4 From Your ISP:</strong> Call your ISP's NOC or L2 support and specifically request opt-out of CGNAT for remote CCTV, work VPN, or console gaming. Many regional fiber ISPs provide a public dynamic IP free on request or offer a static IPv4 add-on for a small monthly fee.</li>
  <li><strong>Enable Native IPv6 Prefix Delegation:</strong> Modern peer-to-peer services, Xbox Live, and WireGuard endpoints work natively over IPv6 without NAT. On your router's IPv6 tab, enable <strong>Native / DHCPv6-PD</strong> and turn on IPv6 firewall allowance only for specific destination ports/hosts rather than exposing every LAN device. Learn how addressing and privacy extensions interact in our breakdown of <a href="/tech/ipv6-slaac-vs-dhcpv6-privacy-extensions-rfc8981-tracking-explained">IPv6 SLAAC vs. DHCPv6 and RFC 8981 privacy extensions</a>.</li>
  <li><strong>Use a WireGuard Mesh VPN for Self-Hosting &amp; Remote Play:</strong> If you are hosting <a href="/apps/best-self-hosted-cloud-drive-nextcloud-owncloud-ocis-filebrowser">a self-hosted Nextcloud or FileBrowser server</a> or accessing a home PC remotely behind CGNAT, install <strong>Tailscale</strong>, <strong>ZeroTier</strong>, or <strong>NetBird</strong>. These tools punch outbound UDP NAT-traversal tunnels (and fall back to encrypted DERP relays only if symmetric NAT blocks direct peer discovery) with zero open router ports. Compare the best options in our <a href="/apps/best-mesh-vpn-remote-access-apps-tailscale-zerotier-netbird">Tailscale vs. ZeroTier vs. NetBird mesh VPN comparison</a>.</li>
</ol>

<h2>Quick Verification Checklist After Applying Fixes</h2>
<p>After bridging your ONT or switching to a public IPv4/Tailscale path, run these three checks to confirm everything holds after a router reboot:</p>
<ul>
  <li><strong>Console Test:</strong> On PS5 go to <em>Settings &gt; Network &gt; Connection Status &gt; Test Internet Connection</em> and confirm <strong>NAT Type 2</strong> (never Type 1 unless plugged straight into a bridge without a router). On Xbox go to <em>Settings &gt; General &gt; Network settings</em> and verify <strong>NAT Type: Open</strong>.</li>
  <li><strong>Port Verification (Public IPv4 Only):</strong> Start the target application or game server first (ports appear closed unless actively listening), then check from an external cellular connection using <code>Test-NetConnection -ComputerName YOUR_PUBLIC_IP -Port 32400</code> in PowerShell.</li>
  <li><strong>Reboot Persistence:</strong> Power-cycle both the ONT and your router for 60 seconds and verify your router re-establishes PPPoE/DHCP automatically and preserves your static LAN reservations.</li>
</ul>""",
    },
    {
        "id": 549,
        "slug": "how-to-fix-slow-wifi-one-device-only-mtu-power-saving-driver",
        "title": "How to Fix Wi-Fi Slow on Only One Laptop or Phone While Other Devices Hit Full Speed (2026)",
        "metaTitle": "Fix Wi-Fi Slow on One Device Only: MTU, Power Plan & Drivers (2026)",
        "metaDescription": "Wi-Fi crawling on one laptop or phone while other devices hit full fiber speed? Fix Windows power saving, Intel AX200/210 settings, MTU fragmentation, and QoS.",
        "metaKeywords": "wifi slow on one device only, windows 11 slow wifi fix, intel ax200 ax210 slow wifi, ping -f -l mtu test, u-apsd wifi lag, wireless adapter power saving mode",
        "excerpt": "When every other phone and TV in your house hits 300 Mbps on fiber while your main Windows laptop struggles at 12 Mbps or stalls mid-download, the router and ISP are rarely to blame. Single-device Wi-Fi bottlenecks usually come from aggressive Windows Power Saving Mode throttling the wireless radio, broken U-APSD or 802.11ax settings on Intel AX200/AX210 adapters, PPPoE MTU packet fragmentation dropping frames, or per-client router QoS caps. This guide gives you exact PowerShell diagnostics, ping -f -l MTU testing, adapter property tweaks, and driver steps to restore full wireless throughput.",
        "description": "Troubleshoot and fix slow Wi-Fi affecting only one Windows 11 laptop, desktop, or smartphone while every other household device on the same router achieves full broadband speeds. Follow a systematic engineering checklist covering 2.4 GHz versus 5 GHz PHY link-rate verification in netsh, disabling Windows wireless power-saving throttling on battery and AC power, tuning Intel AX200/AX210 and MediaTek Wi-Fi 6 adapter properties like U-APSD and MIMO Power Save, running an exact ping -f -l MTU fragmentation test to cure PPPoE packet drops, clearing hidden VPN or SmartByte QoS filter drivers, and separating local radio limits from ISP caps using iPerf3.",
        "publishedAt": "2026-12-07T05:20:00.000Z",
        "updatedAt": "2026-12-07T05:20:00.000Z",
        "category": {"name": "How-To", "slug": "how-to"},
        "tags": ["Slow Wi-Fi", "Windows 11", "Intel AX210", "MTU Size", "Network Troubleshooting"],
        "author": {"name": "Deepak Singh", "slug": "deepak-singh"},
        "altImage": "Four-stage diagnostic diagram for fixing slow Wi-Fi on a single device: checking netsh link rate, disabling wireless power saving, testing MTU with ping -f -l, and tuning Intel AX200/210 drivers",
        "faq": [
            {
                "title": "Why does my Windows laptop show full Wi-Fi bars yet download at 5–15 Mbps while my phone gets 300 Mbps?",
                "description": "Signal bars only indicate RSSI strength on whichever band you happened to join. Your laptop may be stuck on a congested 20 MHz 2.4 GHz channel, throttled by Windows Maximum Power Saving mode on battery, suffering from MTU blackholing on PPPoE fiber, or hitting an outdated Intel/Realtek driver bug."
            },
            {
                "title": "What should I set my Windows MTU to if ping -f -l 1472 fails with Packet needs to be fragmented?",
                "description": "Start from 1472 and work downward until ping -f -l succeeds without fragmentation, then add 28 bytes for the IP and ICMP headers to find your true interface MTU. On PPPoE fiber lines, an optimal interface MTU is typically 1492 (largest unfragmented -l payload 1464) or 1480 (payload 1452)."
            },
            {
                "title": "Does disabling U-APSD Support on an Intel AX200 or AX210 Wi-Fi card hurt battery life?",
                "description": "Disabling U-APSD (Unscheduled Automatic Power Save Delivery) reduces battery life only marginally on modern laptops—usually less than 2–3% over a full charge—while immediately eliminating micro-stutters, ping spikes, and stalled TCP throughput caused by routers mishandling WMM power-save buffering."
            },
            {
                "title": "Could a VPN client or antivirus firewall still slow down my Wi-Fi even when disconnected?",
                "description": "Yes. Residual NDIS filter drivers from VPN split-tunneling software, killer/gaming network suites (like SmartByte, Killer Intelligence Center, or Lenovo Network Boost), and third-party security suites intercept every packet in kernel space and frequently cap throughput on one PC while leaving other household devices untouched."
            },
            {
                "title": "How do I test whether the slowdown is between my laptop and router rather than my ISP?",
                "description": "Run iPerf3 between your laptop and a second local machine wired to the router via Ethernet. If local Wi-Fi iPerf3 hits 400+ Mbps while internet speed tests stay at 15 Mbps, look at MTU, DNS, or per-device router QoS rather than your Wi-Fi radio hardware."
            }
        ],
        "svg_badge": "SINGLE-DEVICE WI-FI",
        "svg_title_1": "Fix Slow Wi-Fi on One",
        "svg_title_2": "Device: MTU, Power & Drivers",
        "svg_sub_1": "Other phones hit full fiber speed while one laptop crawls? Inspect netsh",
        "svg_sub_2": "link rate, disable Windows power throttling, test MTU, and tune AX200/210.",
        "svg_cards": [
            {
                "title": "Verify Link Rate",
                "sub": "2.4 GHz vs 5 GHz trap",
                "b1": "Run netsh wlan show interfaces",
                "b2": "Check Rx/Tx rate & band",
                "b3": "Force 5 GHz / 80 MHz width",
            },
            {
                "title": "Power & Adapter",
                "sub": "Stop radio throttling",
                "b1": "Set Max Performance on battery",
                "b2": "Disable U-APSD & MIMO PS",
                "b3": "Clean-install Intel/MTK driver",
            },
            {
                "title": "MTU & QoS Audit",
                "sub": "Cure packet drops",
                "b1": "Test ping -f -l 1472 to 1.1.1.1",
                "b2": "Match PPPoE 1492/1480 MTU",
                "b3": "Remove Killer/SmartByte QoS",
            },
        ],
        "diagram_title": "Single-Device Slow Wi-Fi Root-Cause & Remediation Workflow",
        "diagram_subtitle": "Isolating why one Windows PC or phone stalls while every other client saturates the same router",
        "diagram_takeaway": "Check 5 GHz link rate first, kill power-saving & bloat QoS, then match MTU via ping -f -l.",
        "diagram_steps": [
            {
                "title": "1. Check Link PHY",
                "line1": "netsh wlan show interfaces",
                "line2": "Verify 5/6 GHz & >400 Mbps",
                "metric": "Spot 2.4 GHz fallback",
            },
            {
                "title": "2. Kill Power Caps",
                "line1": "Wireless Adapter = Max Perf",
                "line2": "Disable U-APSD & Wake timers",
                "metric": "Stop radio sleep stalls",
            },
            {
                "title": "3. Test Path MTU",
                "line1": "ping -f -l 1472 1.1.1.1",
                "line2": "Adjust netsh MTU to 1492/1480",
                "metric": "Zero TCP fragmentation",
            },
            {
                "title": "4. Strip Bloat QoS",
                "line1": "Remove SmartByte/Killer QoS",
                "line2": "Check router MAC speed cap",
                "metric": "Full fiber speed restored",
            },
        ],
        "html": """<p>Few networking symptoms are more frustrating than running a speed test on your smartphone at 300 Mbps while your primary Windows 11 laptop sitting three feet away crawls at 8 Mbps or stalls halfway through routine downloads. Because every other device on the same SSID performs normally, rebooting your fiber ONT or calling your ISP rarely changes anything. Single-device Wi-Fi bottlenecks are almost always caused by local hardware negotiation, aggressive power-saving states on battery, Intel AX200/AX210 or MediaTek adapter misconfigurations, PPPoE MTU packet fragmentation, or per-client router QoS caps. Follow this structured diagnostic workflow to isolate and fix the exact bottleneck in minutes.</p>

<h2>Step 1: Inspect Your Actual Wi-Fi Band &amp; Link Speed (Don't Trust Signal Bars)</h2>
<p>Windows taskbar Wi-Fi bars reflect basic signal strength (RSSI), not modulation speed or frequency band. A laptop clinging to a crowded 20 MHz channel on 2.4 GHz will show four full bars yet top out around 30–50 Mbps in the real world. Run this command in PowerShell or Command Prompt to see what your radio actually negotiated:</p>
<pre><code>netsh wlan show interfaces</code></pre>
<p>Look carefully at four lines in the output:</p>
<ul>
  <li><strong>Radio type:</strong> Confirm it reads <code>802.11ax</code> (Wi-Fi 6) or <code>802.11ac</code> (Wi-Fi 5), not <code>802.11n</code>.</li>
  <li><strong>Band &amp; Channel:</strong> Channels 1–14 mean you are stuck on 2.4 GHz. Channels 36–165 indicate 5 GHz.</li>
  <li><strong>Receive rate / Transmit rate (Mbps):</strong> On healthy 5 GHz 80 MHz Wi-Fi 6, expect <code>600–1200 Mbps</code> nearby. If you see <code>72 Mbps</code> or <code>144 Mbps</code>, your laptop is stuck on narrow 20 MHz 2.4 GHz or a single spatial stream.</li>
</ul>
<p>If an Android phone is the slow single device instead of a laptop, inspect band steering and Bluetooth coexistence using our guides on <a href="/how-to/how-to-speed-up-slow-wifi-link-speed-android-channel-width">fixing slow Wi-Fi link speed on Android</a> and <a href="/how-to/how-to-fix-weak-wifi-bluetooth-interference-android">resolving Wi-Fi and Bluetooth interference</a>.</p>

<figure class="my-6">
  <img src="/posts/how-to-fix-slow-wifi-one-device-only-mtu-power-saving-driver-diagram.svg" alt="Diagnostic workflow diagram for single-device slow Wi-Fi showing netsh link speed verification, Windows wireless power plan adjustment, MTU ping -f -l testing, and router QoS cleanup" width="1200" height="460" />
  <figcaption>Systematic four-stage triage for fixing slow Wi-Fi isolated to a single Windows laptop or smartphone.</figcaption>
</figure>

<h2>Step 2: Disable Windows Wireless Adapter Power Saving Throttling</h2>
<p>Modern laptops running Modern Standby frequently throttle PCIe Wi-Fi cards down to low-power states even when plugged in, or lock into <em>Maximum Power Saving</em> whenever you unplug the charger. Unlock full radio power across both power states:</p>
<ol>
  <li>Open <strong>Control Panel</strong> &gt; <strong>Power Options</strong> &gt; <strong>Change plan settings</strong> &gt; <strong>Change advanced power settings</strong>.</li>
  <li>Expand <strong>Wireless Adapter Settings</strong> &gt; <strong>Power Saving Mode</strong>.</li>
  <li>Set both <strong>On battery</strong> and <strong>Plugged in</strong> to <strong>Maximum Performance</strong> (if your laptop hides this menu due to Modern Standby S0, use the <code>powercfg</code> commands below—and review <a href="/how-to/how-to-stop-windows-11-sleep-battery-drain-modern-standby-s0">fixing Windows 11 Modern Standby S0 power behavior</a>).</li>
</ol>
<pre><code># Expose hidden Wireless Adapter Power Saving settings or force Maximum Performance
powercfg /setdcvalueindex scheme_current 19cbb8fa-5279-450e-9fac-8a3d5fedd0c1 12bbebe6-58d6-4636-95bb-3217ef867c1a 0
powercfg /setacvalueindex scheme_current 19cbb8fa-5279-450e-9fac-8a3d5fedd0c1 12bbebe6-58d6-4636-95bb-3217ef867c1a 0
powercfg /setactive scheme_current</code></pre>
<p>Next, open <strong>Device Manager</strong> (<code>devmgmt.msc</code>), expand <strong>Network adapters</strong>, double-click your Wi-Fi adapter (e.g., Intel Wi-Fi 6E AX210, Realtek 8852CE, or MediaTek MT7921), open the <strong>Power Management</strong> tab, and uncheck <strong>Allow the computer to turn off this device to save power</strong>.</p>

<h2>Step 3: Tune Intel AX200/AX210, MediaTek &amp; Realtek Advanced Properties</h2>
<p>Default OEM driver profiles prioritize battery micro-sleeps and aggressive roaming over sustained throughput. In <strong>Device Manager</strong> &gt; your Wi-Fi card &gt; <strong>Advanced</strong> tab, adjust these specific properties:</p>

<table>
  <thead>
    <tr>
      <th>Adapter Property</th>
      <th>Recommended Value</th>
      <th>Why It Fixes Single-Device Slowdowns</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Preferred Band</strong></td>
      <td><code>3. Prefer 5GHz band</code> (or 6GHz)</td>
      <td>Stops sticky 2.4 GHz attachment after waking from sleep</td>
    </tr>
    <tr>
      <td><strong>Channel Width for 5GHz</strong></td>
      <td><code>Auto</code> (allow 80/160 MHz)</td>
      <td>Prevents 20 MHz ceiling (~144 Mbps max link)</td>
    </tr>
    <tr>
      <td><strong>U-APSD support</strong></td>
      <td><code>Disabled</code></td>
      <td>Cures router WMM power-save buffering bugs &amp; packet stalls</td>
    </tr>
    <tr>
      <td><strong>MIMO Power Save Mode</strong></td>
      <td><code>No SMPS</code></td>
      <td>Stops adapter from shutting down 2nd antenna chain to 1x1</td>
    </tr>
    <tr>
      <td><strong>Roaming Aggressiveness</strong></td>
      <td><code>2. Medium-Low</code> (or <code>1. Lowest</code>)</td>
      <td>Prevents constant background scanning drops on single-AP homes</td>
    </tr>
    <tr>
      <td><strong>802.11n/ac/ax Wireless Mode</strong></td>
      <td><code>802.11ax</code> (or highest listed)</td>
      <td>Ensures OFDMA and 1024-QAM remain enabled</td>
    </tr>
  </tbody>
</table>

<div class="callout">
  <strong>Driver Version Trap:</strong> Avoid relying blindly on OEM bloatware updaters that serve 2-year-old Wi-Fi drivers. For Intel AX200/AX201/AX210/BE200 cards, download the latest <strong>Intel PROSet/Wireless Wi-Fi Driver</strong> directly from Intel's Download Center. If a newly pushed Windows Update driver caused the slowdown, click <strong>Roll Back Driver</strong> inside Device Manager first to verify.
</div>

<h2>Step 4: Run a <code>ping -f -l</code> MTU Fragmentation Test</h2>
<p>If small web pages open normally while large files, Steam updates, or HTTPS uploads stall on just one computer, your adapter's MTU (Maximum Transmission Unit, default <code>1500</code> bytes) may exceed your ISP's PPPoE or VPN tunnel path MTU while ICMP "Fragmentation Needed" messages are silently dropped upstream. Test your exact path MTU using the Don't Fragment flag (<code>-f</code>):</p>
<pre><code># Standard Ethernet/Wi-Fi max ICMP payload (1472 + 28 IP/ICMP headers = 1500 MTU)
ping -f -l 1472 1.1.1.1

# If you see "Packet needs to be fragmented but DF set.", step down:
ping -f -l 1464 1.1.1.1   # Matches 1492 PPPoE MTU
ping -f -l 1452 1.1.1.1   # Matches 1480 PPPoE/VLAN MTU
ping -f -l 1420 1.1.1.1   # Matches common WireGuard/VPN overhead</code></pre>
<p>Find the highest <code>-l</code> payload that completes with 0% loss and add <code>28</code>. For example, if <code>1464</code> succeeds while <code>1465</code> fails, your optimal MTU is <code>1492</code>. Apply it cleanly to your Windows Wi-Fi interface:</p>
<pre><code># List interface names and current MTU
netsh interface ipv4 show subinterfaces

# Set exact MTU on the active Wi-Fi interface (replace "Wi-Fi" if named differently)
netsh interface ipv4 set subinterface "Wi-Fi" mtu=1492 store=persistent</code></pre>

<h2>Step 5: Purge Kernel Network Bloat, VPN Kill-Switches &amp; Router Per-Client QoS</h2>
<p>If link speed is 866+ Mbps, power plans are maxed, and MTU passes cleanly yet speed tests still hit an artificial ceiling on just that device, audit software and router-side caps:</p>
<ol>
  <li><strong>Uninstall OEM "Network Boosters":</strong> Apps such as <em>Dell SmartByte</em>, <em>Killer Intelligence Center</em>, <em>Lenovo Vantage Network Boost</em>, and <em>ASUS GameFirst</em> inject NDIS packet filters that frequently misclassify speed tests and throttle downloads to 10–25 Mbps. Uninstall them completely from <em>Settings &gt; Apps &gt; Installed apps</em>.</li>
  <li><strong>Reset Winsock &amp; TCP Auto-Tuning:</strong> Confirm Windows TCP window scaling was not disabled by an old optimizer script:
    <pre><code>netsh int tcp show global
# Ensure "Receive Window Auto-Tuning Level" says "normal"
netsh int tcp set global autotuninglevel=normal</code></pre>
  </li>
  <li><strong>Check Router Client Bandwidth Limits / Parental Controls:</strong> Log into your router's <em>Client List</em> or <em>QoS / Bandwidth Limiter</em> page. Many routers let someone accidentally toggle a 10 Mbps limit or "Low Priority" flag against a single laptop's MAC address—or the device's randomized MAC address landed in an untrusted guest bucket.</li>
  <li><strong>Benchmark Pure Local Wi-Fi vs. Internet With iPerf3:</strong> To prove whether the bottleneck lives between your laptop and router or between your PC and the outside internet, run a 10-second <code>iperf3</code> test against another machine plugged into the router via Gigabit Ethernet (covered in our <a href="/apps/best-dns-benchmark-speed-testing-apps-namebench-grc-dnsbench-netperf">network speed and packet loss diagnostic tools roundup</a>):
    <pre><code># On the Ethernet-wired PC (server):
iperf3 -s

# On the slow Wi-Fi laptop (client, 4 parallel TCP streams):
iperf3 -c 192.168.1.50 -P 4 -t 10</code></pre>
    If local <code>iperf3</code> hits 450–800 Mbps while internet tests stall at 15 Mbps, your Wi-Fi radio and drivers are healthy and the culprit is MTU clamping, per-device router QoS, or a lingering VPN filter driver. Understanding <a href="/tech/wi-fi-7-vs-wi-fi-6e-320mhz-mlo-latency-explained">how channel width and Multi-Link Operation govern Wi-Fi throughput</a> also helps verify whether your hardware is hitting its physical PHY ceiling.
  </li>
</ol>

<h2>PowerShell Audit: Inspect &amp; Tune Wi-Fi Adapter Properties Cleanly</h2>
<p>Instead of clicking through twenty dropdowns in Device Manager—or when managing multiple Windows 11 machines—you can inspect your active wireless card driver version, supported radio modes, and advanced registry properties directly from an elevated PowerShell session:</p>
<pre><code># Inspect driver version, supported 802.11 standards, and cipher capabilities
netsh wlan show drivers

# Dump all advanced adapter properties (Preferred Band, U-APSD, MIMO Power Save, Roaming)
Get-NetAdapterAdvancedProperty -Name "Wi-Fi" | Format-Table DisplayName, DisplayValue, RegistryKeyword

# Disable U-APSD power-save buffering and set Roaming Aggressiveness to Medium-Low via PowerShell
Set-NetAdapterAdvancedProperty -Name "Wi-Fi" -DisplayName "U-APSD support" -DisplayValue "Disabled" -ErrorAction SilentlyContinue
Set-NetAdapterAdvancedProperty -Name "Wi-Fi" -DisplayName "MIMO Power Save Mode" -DisplayValue "No SMPS" -ErrorAction SilentlyContinue</code></pre>
<p>If your laptop uses an older Intel Wireless-AC 9260/9560 or a budget Realtek 8821CE card paired with a brand-new Wi-Fi 6/6E router, check whether disabling <code>802.11ax</code> fallback or enabling <em>Mixed Mode Protection</em> on the router cures sudden single-client stalls. On Intel cards specifically, never install mismatched OEM software suites alongside generic Intel drivers; uninstall the Intel Wi-Fi entry from Device Manager (checking <em>Attempt to remove the driver for this device</em> only after saving the latest standalone <code>WiFi-23.x-Driver64-Win10-Win11.exe</code> installer locally), reboot, and run the clean Intel package.</p>

<h2>What If the Slow Single Device Is an iPhone or Android Phone?</h2>
<p>When one smartphone crawls on Wi-Fi while laptops and other phones run at full speed, three mobile-specific traps account for nearly every case:</p>
<ul>
  <li><strong>Randomized MAC / Private Wi-Fi Address Changes:</strong> Both iOS and Android generate a randomized MAC address per SSID by default. If your router relies on MAC-based QoS priority, parental schedules, or static IP reservations, toggling or rotating your MAC address can quietly dump that phone into a throttled "Unidentified / Guest" bandwidth bucket. On your trusted home SSID, switch <em>Private Wi-Fi Address</em> (iOS) or <em>Privacy &gt; Use device MAC</em> (Android) to fixed/device MAC and reboot the connection.</li>
  <li><strong>Low Data Mode &amp; Wi-Fi Assist / Adaptive Connectivity:</strong> On iPhone, open <em>Settings &gt; Wi-Fi &gt; (i) next to your network</em> and confirm <strong>Low Data Mode</strong> is off (it pauses background sync and limits streaming bitrates). On Pixel and Android phones, test disabling <strong>Adaptive Connectivity</strong> under <em>Settings &gt; Network &amp; internet</em> if the phone keeps bouncing down to 5G or stalling handshakes on dual-band networks.</li>
  <li><strong>2.4 GHz + Bluetooth Shared Antenna Contention:</strong> Budget and mid-range phones often share a single 2.4 GHz RF front-end between Wi-Fi and Bluetooth. Streaming Spotify to Bluetooth earbuds while sitting on a 2.4 GHz Wi-Fi SSID can slash Wi-Fi throughput by 40–60%. Moving that phone onto a dedicated 5 GHz SSID (or separating your router's 2.4 GHz and 5 GHz names temporarily to test) resolves antenna contention immediately.</li>
  <li><strong>Stale DHCP / DNS Lease on One Phone Only:</strong> Tap <em>Forget This Network</em> on the affected phone, reboot the phone's networking stack (toggle Airplane Mode for 15 seconds), rejoin 5 GHz Wi-Fi, and verify under network details that the phone received a valid IPv4 gateway and clean DNS server rather than an orphaned IPv6-only lease or broken ISP DNS forwarder.</li>
</ul>

<h2>Hardware Sanity Check: Loose M.2 Antenna Leads &amp; USB Dongle Traps</h2>
<p>If software tuning, MTU sizing, and driver resets all fail on one Windows laptop or desktop, inspect the physical layer. Laptops that were recently opened for an SSD or RAM upgrade frequently have a popped-off IPEX/MHF4 coax pigtail (Main or Aux antenna cable) on the M.2 Wi-Fi card, forcing the radio into single-stream 1x1 operation with severe packet loss. Desktop PCs using tiny nano USB Wi-Fi dongles plugged into rear motherboard ports suffer massive metal-chassis shielding and USB 3.0 2.4 GHz RF noise; moving the USB adapter to a front port or using a PCIe Wi-Fi card with an external magnetic antenna base restores full MIMO throughput instantly.</p>""",
    },
    {
        "id": 550,
        "slug": "how-to-stop-isp-dns-hijacking-throttling-encrypted-dns-windows-router",
        "title": "How to Test and Stop ISP DNS Hijacking & Throttling With Encrypted DoH/DoT (2026)",
        "metaTitle": "Stop ISP DNS Hijacking & Throttling: DoH & DoT Setup Guide (2026)",
        "metaDescription": "Test if your ISP intercepts port 53 DNS with nslookup, then stop hijacking and throttling using encrypted DoH on Windows 11, browsers, and router DoT.",
        "metaKeywords": "stop isp dns hijacking, test dns interception port 53, enable doh windows 11, setup dns over tls router, isp throttling fix encrypted dns, nslookup dns hijack test",
        "excerpt": "Even when you manually configure 1.1.1.1 or 8.8.8.8 in Windows or your router, many broadband and cellular ISPs silently intercept every outbound UDP/TCP port 53 query using transparent DNS proxies—logging your browsing domains, injecting NXDOMAIN search pages, or enforcing court/ISP blocks unevenly. This guide walks through deterministic nslookup and TCP port 53 diagnostics to prove whether transparent DNS hijacking is active on your line, then shows how to lock down name resolution using DNS over HTTPS (DoH) on Windows 11 and browsers alongside DNS over TLS (DoT) on routers and Android.",
        "description": "Detect and eliminate ISP transparent DNS hijacking, NXDOMAIN search redirection, and DNS-based throttling across Windows 11, desktop browsers, Android, and home Wi-Fi routers. Learn how to run deterministic nslookup and TEST-NET-1 port 53 probes that catch forced ISP resolver interception red-handed even when custom DNS IPs are configured. Step through enforcing strict Windows 11 DNS over HTTPS (DoH) with UDP fallback disabled, activating Chrome and Firefox Encrypted DNS, deploying router-wide DNS over TLS (DoT) on TCP port 853, intercepting hardcoded IoT DNS queries locally, and pairing DoH with Encrypted Client Hello (ECH) or WireGuard against SNI throttling.",
        "publishedAt": "2026-12-07T05:10:00.000Z",
        "updatedAt": "2026-12-07T05:10:00.000Z",
        "category": {"name": "How-To", "slug": "how-to"},
        "tags": ["Encrypted DNS", "DoH DoT", "ISP Privacy", "Windows 11", "Router Security"],
        "author": {"name": "Aditya Yogi", "slug": "aditya-yogi"},
        "altImage": "Diagram illustrating four stages to stop ISP DNS hijacking: testing transparent port 53 interception, enabling Windows 11 and browser DoH, deploying router DoT on port 853, and verifying leak immunity",
        "faq": [
            {
                "title": "How can I prove my ISP is hijacking port 53 even though I set my DNS to 1.1.1.1?",
                "description": "Run nslookup -type=txt whoami.ds.akahelp.net 1.1.1.1 or query an IP-only resolver check. If querying 1.1.1.1 returns your ISP's own ASN/resolver IP instead of Cloudflare's, or if querying a nonexistent random IP like 192.0.2.123 on port 53 still returns a fast DNS answer, your ISP is transparently intercepting UDP port 53."
            },
            {
                "title": "Should I use DNS over HTTPS (DoH) or DNS over TLS (DoT)?",
                "description": "Both encrypt your DNS lookups so your ISP cannot read or alter queries in transit. DoH wraps queries inside standard HTTPS port 443 traffic (making it much harder for strict firewalls or ISPs to block selectively), while DoT uses dedicated TCP port 853 and is widely supported natively on ASUS/OpenWrt routers and Android Private DNS."
            },
            {
                "title": "Does enabling DoH or DoT stop my ISP from throttling YouTube or Netflix streaming?",
                "description": "Encrypted DNS stops DNS-level blocking, NXDOMAIN redirects, and resolver poisoning, and prevents your ISP from steering you toward slower local cache servers via forged DNS replies. However, if your ISP throttles video streams via TLS SNI inspection or IP-based traffic shaping, you also need TLS Encrypted Client Hello (ECH) or a full WireGuard VPN."
            },
            {
                "title": "Why should I turn off Automatic fallback to unencrypted DNS in Windows 11?",
                "description": "Windows 11 lets you pick On (manual template) with an optional fallback toggle. If an ISP blocks port 853 or specific DoH bootstrap connections, leaving fallback enabled silently downgrades your PC back to plaintext UDP port 53 where interception resumes undetected."
            },
            {
                "title": "Do I need DoH in Chrome/Firefox if I already turned on DoH in Windows 11?",
                "description": "Enabling DoH at the Windows 11 OS level protects every desktop app on your system, including browsers set to Use OS DNS. Leaving browser-level DoH enabled as well adds an extra safeguard and enables faster HTTP/3 DNS lookups plus Encrypted Client Hello (ECH) support in Cloudflare-backed sites."
            }
        ],
        "svg_badge": "ENCRYPTED DNS LOCK",
        "svg_title_1": "Stop ISP DNS Hijacking",
        "svg_title_2": "& Port 53 Interception",
        "svg_sub_1": "Prove transparent port 53 tampering with nslookup, then lock down",
        "svg_sub_2": "Windows 11 DoH, router DoT (port 853), and browser ECH verification.",
        "svg_cards": [
            {
                "title": "Prove Hijacking",
                "sub": "Catch port 53 proxies",
                "b1": "Test whoami.ds.akahelp.net",
                "b2": "Query fake IP 192.0.2.123",
                "b3": "Detect ISP NXDOMAIN injects",
            },
            {
                "title": "OS & Browser DoH",
                "sub": "Port 443 encryption",
                "b1": "Windows 11 Strict DoH ON",
                "b2": "Disable plaintext fallback",
                "b3": "Chrome/Firefox Secure DNS",
            },
            {
                "title": "Router & Mobile",
                "sub": "Network-wide DoT/DoH",
                "b1": "Router DoT on TCP port 853",
                "b2": "Android Private DNS mode",
                "b3": "Verify on 1.1.1.1/help",
            },
        ],
        "diagram_title": "Stopping Transparent ISP DNS Interception With DoH & DoT",
        "diagram_subtitle": "Replacing hijackable UDP/53 queries with authenticated DoH (443) and DoT (853) encryption",
        "diagram_takeaway": "Plaintext 1.1.1.1 is hijacked on port 53; strict DoH or DoT authenticates the resolver.",
        "diagram_steps": [
            {
                "title": "1. Test Port 53",
                "line1": "Query fake DNS IP 192.0.2.123",
                "line2": "Compare ASN via akahelp.net",
                "metric": "Confirm ISP interception",
            },
            {
                "title": "2. Enable Win DoH",
                "line1": "Set 1.1.1.1 / 9.9.9.9 DoH",
                "line2": "Disable plaintext fallback",
                "metric": "All PC apps use HTTPS/443",
            },
            {
                "title": "3. Router DoT / DNS",
                "line1": "Enable WAN DoT on TCP 853",
                "line2": "Or run AdGuard Home / NextDNS",
                "metric": "Smart TVs & IoT protected",
            },
            {
                "title": "4. Audit Leaks & ECH",
                "line1": "Check 1.1.1.1/help & dnsleak",
                "line2": "Confirm no ISP ASN replies",
                "metric": "Zero port 53 exposure",
            },
        ],
        "html": """<p>Changing your Wi-Fi or Windows DNS server to <code>1.1.1.1</code> or <code>8.8.8.8</code> no longer guarantees your queries actually reach Cloudflare or Google. Across consumer fiber and cellular networks, ISPs routinely deploy transparent port 53 proxies that intercept outbound UDP and TCP DNS packets on the fly—silently answering queries from their own logging resolvers, redirecting mistyped URLs to ad portals, or throttling and blocking domains unevenly. In this guide, you will learn how to prove whether your ISP is hijacking plaintext DNS using deterministic <code>nslookup</code> tests, then deploy authenticated encrypted DNS via DoH on Windows 11 and browsers, plus DoT on routers and Android.</p>

<h2>How Transparent ISP DNS Hijacking Works (And Why Plain 1.1.1.1 Fails)</h2>
<p>Traditional DNS travels in cleartext over UDP port 53 without cryptographic authentication. Even if you type <code>1.1.1.1</code> into your router WAN tab, an ISP edge router running a simple destination-NAT firewall rule can grab every packet addressed to port 53 and redirect it to the ISP's internal DNS cluster. Your PC cannot tell the reply came from an impostor. To understand the cryptographic differences between DoH, DoT, DNSCrypt, and DNSSEC—plus what metadata remains visible in TLS handshakes—read our architecture deep dive on <a href="/tech/dns-over-https-doh-vs-dot-vs-dnscrypt-isp-snooping-explained">DoH vs. DoT vs. DNSCrypt and what your ISP still sees</a>.</p>

<figure class="my-6">
  <img src="/posts/how-to-stop-isp-dns-hijacking-throttling-encrypted-dns-windows-router-diagram.svg" alt="Four-step diagram showing port 53 interception testing, Windows 11 strict DoH setup, router DoT configuration on port 853, and leak verification" width="1200" height="460" />
  <figcaption>Moving from vulnerable plaintext port 53 resolution to authenticated DoH (TCP 443) and DoT (TCP 853).</figcaption>
</figure>

<h2>Step 1: Prove Whether Your ISP Is Intercepting Port 53</h2>
<p>Before changing anything, run two quick terminal checks in Windows PowerShell or macOS/Linux Terminal to catch transparent port 53 redirection red-handed:</p>

<h3>Test A: Query a Non-Existent Documentation IP on Port 53</h3>
<p>The IPv4 range <code>192.0.2.0/24</code> (TEST-NET-1) is reserved solely for documentation and is never routed on the public internet. No real DNS server lives at <code>192.0.2.123</code>:</p>
<pre><code>nslookup example.com 192.0.2.123</code></pre>
<p><strong>Expected clean result:</strong> <code>DNS request timed out.</code> If querying a fake IP returns a valid IP address for <code>example.com</code> in under 30 milliseconds, your ISP is undeniably intercepting and answering all outbound port 53 packets.</p>

<h3>Test B: Check Which Resolver ASN Actually Answers 1.1.1.1</h3>
<pre><code>nslookup -type=txt whoami.ds.akahelp.net 1.1.1.1</code></pre>
<p>Inspect the <code>"ns"</code> and <code>"ip"</code> TXT strings returned. If the resolver IP belongs to your ISP's netblock rather than Cloudflare's anycast edge, your custom <code>1.1.1.1</code> entry is being hijacked mid-flight.</p>

<h2>Step 2: Enable Strict DNS over HTTPS (DoH) on Windows 11</h2>
<p>Windows 11 includes a built-in DoH stub resolver that wraps every desktop app's DNS lookups inside standard TLS-encrypted HTTPS connections on TCP port 443. Follow these exact steps:</p>
<ol>
  <li>Open <strong>Settings</strong> &gt; <strong>Network &amp; internet</strong> &gt; select your active <strong>Wi-Fi</strong> or <strong>Ethernet</strong> connection &gt; click <strong>Hardware properties</strong>.</li>
  <li>Next to <strong>DNS server assignment</strong>, click <strong>Edit</strong> and switch from <em>Automatic (DHCP)</em> to <strong>Manual</strong>.</li>
  <li>Toggle <strong>IPv4</strong> to <strong>On</strong> and enter a DoH-capable resolver pair—for example, Cloudflare (<code>1.1.1.1</code> / <code>1.0.0.1</code>) or Quad9 malware-blocking (<code>9.9.9.9</code> / <code>149.112.112.112</code>).</li>
  <li>Under <strong>DNS over HTTPS</strong> for both primary and alternate fields, select <strong>On (manual template)</strong>. Windows auto-fills verified templates such as <code>https://cloudflare-dns.com/dns-query</code> or <code>https://dns.quad9.net/dns-query</code>.</li>
  <li><strong>Critical Step:</strong> Uncheck or turn <strong>Off</strong> <em>Fallback to plaintext</em> if exposed in your Windows 11 build (or enforce strict DoH via PowerShell below) so a dropped DoH packet never silently leaks over port 53.</li>
</ol>
<pre><code># Verify Windows 11 DoH templates and active adapter encryption state in elevated PowerShell
Get-DnsClientDohServerAddress | Format-Table ServerAddress, DohTemplate, AllowFallbackToUdp, AutoUpgrade

# Enforce strict DoH (no plaintext UDP fallback) for Cloudflare 1.1.1.1 and 1.0.0.1
Set-DnsClientDohServerAddress -ServerAddress 1.1.1.1 -DohTemplate "https://cloudflare-dns.com/dns-query" -AllowFallbackToUdp $False -AutoUpgrade $True
Set-DnsClientDohServerAddress -ServerAddress 1.0.0.1 -DohTemplate "https://cloudflare-dns.com/dns-query" -AllowFallbackToUdp $False -AutoUpgrade $True</code></pre>
<p>Flush your local DNS cache afterward using <code>ipconfig /flushdns</code> so stale ISP-injected entries clear immediately.</p>

<h2>Step 3: Lock Down Browser Secure DNS &amp; Encrypted Client Hello (ECH)</h2>
<p>Even with OS-level DoH active, configuring Secure DNS inside Chromium and Firefox gives you independent HTTP/3 resolution and unlocks TLS Encrypted Client Hello (ECH) on supported CDNs:</p>
<ul>
  <li><strong>Chrome / Edge / Brave:</strong> Open <code>chrome://settings/security</code> (or <code>edge://settings/privacy</code>), enable <strong>Use secure DNS</strong>, select <strong>With custom</strong>, and pick Cloudflare (1.1.1.1), Quad9, or a custom NextDNS/Control D endpoint URL.</li>
  <li><strong>Firefox / LibreWolf:</strong> Open <strong>Settings</strong> &gt; <strong>Privacy &amp; Security</strong> &gt; scroll to <strong>DNS over HTTPS</strong>, choose <strong>Max Protection</strong> (prevents silent fallback to ISP DNS), and select your trusted provider.</li>
</ul>
<p>Why does browser DoH matter for throttling? Traditional TLS 1.3 still reveals the target domain in the plaintext Server Name Indication (SNI) field during handshake setup. Combining browser DoH with TLS Encrypted Client Hello closes that final hostname leak—learn how it works in our <a href="/tech/quic-ech-encrypted-client-hello-tls-13-sni-privacy-explained">Encrypted Client Hello (ECH) and TLS 1.3 privacy teardown</a>.</p>

<h2>Step 4: Enable Network-Wide Encrypted DNS on Your Router &amp; Android</h2>
<p>Smart TVs, IoT cameras, PlayStation consoles, and guest phones cannot configure Windows DoH individually. Protect your entire LAN at the router or local resolver level:</p>

<table>
  <thead>
    <tr>
      <th>Deployment Method</th>
      <th>Protocol &amp; Port</th>
      <th>Devices Protected</th>
      <th>Setup Difficulty &amp; Notes</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Windows 11 Native DoH</strong></td>
      <td>DoH (TCP 443)</td>
      <td>Single Windows PC</td>
      <td>Easy; blends with HTTPS traffic, hard for ISPs to block</td>
    </tr>
    <tr>
      <td><strong>Router Native DoT (ASUS / OpenWrt / UniFi)</strong></td>
      <td>DoT (TCP 853)</td>
      <td>Entire LAN &amp; Smart TVs</td>
      <td>Moderate; requires router firmware with WAN DoT support</td>
    </tr>
    <tr>
      <td><strong>Pi-hole + Unbound / AdGuard Home</strong></td>
      <td>DoH / DoT / Recursive</td>
      <td>Entire LAN + Ad Blocking</td>
      <td>Intermediate; adds per-client query logs &amp; blocklists</td>
    </tr>
    <tr>
      <td><strong>Android Private DNS</strong></td>
      <td>DoT (TCP 853)</td>
      <td>Android Phone (Wi-Fi + 5G)</td>
      <td>Easy; protects cellular connections outside home</td>
    </tr>
  </tbody>
</table>

<h3>Router DoT Setup (ASUSWRT, OpenWrt, and Advanced Gateways)</h3>
<ol>
  <li>Log into your router admin page and open <strong>WAN</strong> &gt; <strong>Internet Connection</strong> (or <em>DHCP &amp; DNS</em>).</li>
  <li>Disable <strong>Connect to DNS Server automatically</strong> so your ISP's DHCP/PPPoE servers are ignored.</li>
  <li>Locate <strong>DNS Privacy Protocol</strong>, select <strong>DNS-over-TLS (DoT)</strong>, and enter an authenticated resolver hostname + IP pair—for example, IP <code>9.9.9.9</code> with TLS Hostname <code>dns.quad9.net</code>, or IP <code>1.1.1.1</code> with TLS Hostname <code>one.one.one.one</code>.</li>
  <li>If your ISP blocks port 853 or your router lacks DoT, deploy a lightweight local forwarder by following our guides on <a href="/how-to/how-to-set-up-pi-hole-network-wide-ad-blocker-home-router-dns">setting up Pi-hole network-wide DNS blocking</a> or comparing <a href="/apps/best-privacy-dns-parental-control-dashboard-apps-nextdns-controld-adguard-home">NextDNS vs. Control D vs. AdGuard Home</a>.</li>
</ol>
<p>On Android phones, protect both Wi-Fi and 5G cellular links by following our walkthrough on <a href="/how-to/how-to-enable-private-dns-block-mobile-ads-android">configuring Android Private DNS</a> (using hostnames like <code>one.one.one.one</code> or <code>dns.adguard-dns.com</code>).</p>

<h2>Step 5: Stop Hardcoded IoT Port 53 Leaks &amp; Verify Zero Interception</h2>
<p>Even after configuring router DoT, many smart TVs, Android TV sticks, and Chromecast units ignore DHCP-assigned DNS and hardcode outbound UDP port 53 packets directly to <code>8.8.8.8</code>—which your ISP's transparent proxy happily intercepts. On prosumer routers (OpenWrt, pfSense/OPNsense, UniFi, or ASUSWRT-Merlin), add two clean LAN safeguards:</p>
<ul>
  <li><strong>DNS Director / Port 53 Redirect:</strong> Create a NAT Port Forward rule on the LAN interface intercepting any outbound <code>TCP/UDP port 53</code> packet whose destination is <em>not</em> your router/Pi-hole IP and redirecting it locally to your encrypted DoT/DoH forwarder.</li>
  <li><strong>Verify Direct DoH Reachability From CLI:</strong> Confirm your ISP is not blocking Cloudflare or Quad9 DoH endpoints on port 443 using <code>curl</code>:
    <pre><code># Query example.com directly over HTTPS DoH using curl
curl.exe --doh-url https://cloudflare-dns.com/dns-query -I https://example.com

# Check if NXDOMAIN hijacking happens on nonexistent domains
nslookup nonexistent-test-domain-99182.invalid 1.1.1.1</code></pre>
    If querying an invalid domain returns a real IPv4 landing page belonging to an ad/search portal instead of <code>Non-existent domain</code> (NXDOMAIN), plaintext port 53 hijacking is active and strict DoH/DoT is mandatory.
  </li>
</ul>

<h2>Troubleshooting Captive Portals, Corporate VPNs &amp; Streaming Throttling</h2>
<p>Turning on strict DoH with zero plaintext fallback creates two edge cases worth knowing before you travel or connect to work:</p>
<ol>
  <li><strong>Hotel &amp; Airport Captive Portals Break With Strict DoH:</strong> Public Wi-Fi login pages rely on intercepting initial DNS or HTTP requests to redirect your browser to <code>10.x.x.x</code> or <code>portal.airport.wifi</code>. Because Windows 11 applies DoH settings <em>per network interface</em> (or per DNS IP), keep a secondary profile or temporarily switch that specific public Wi-Fi network's DNS assignment back to <em>Automatic (DHCP)</em> just long enough to complete captive portal login, then flip DoH back on—or use a WireGuard VPN afterward.</li>
  <li><strong>Corporate Split-Horizon Domains (<code>.corp</code> / <code>.internal</code>):</strong> Public DoH servers like <code>1.1.1.1</code> cannot resolve private intranet hostnames behind an office VPN. Modern Windows VPN clients inject interface-specific DNS routes cleanly; make sure your work VPN adapter uses the corporate DNS suffix rather than hardcoding DoH onto the virtual VPN NIC itself.</li>
  <li><strong>DNS Unblocking vs. True Bandwidth Throttling:</strong> Once DoH/DoT is active, visit <code>https://1.1.1.1/help</code> and verify <strong>Using DNS over HTTPS (DoH)</strong> reads <strong>Yes</strong>, and confirm DNSSEC enforcement on <code>https://dnssec-failed.org</code> (must fail with <code>SERVFAIL</code>). If streaming services like Netflix (<code>fast.com</code>) still buffer at 2 Mbps while generic speed tests hit 200 Mbps, your ISP is shaping traffic by destination IP/ASN or TLS SNI—not DNS—and requires either an MTU check on PPPoE lines or an encrypted WireGuard VPN tunnel to bypass traffic classification.</li>
</ol>

<h2>Choosing the Right Encrypted Resolver: Cloudflare vs. Quad9 vs. NextDNS</h2>
<p>Every DoH/DoT provider solves transparent port 53 tampering, yet they differ sharply on threat filtering, ECS geolocation accuracy, and logging policy. Pick the endpoint that matches your household needs:</p>
<ul>
  <li><strong>Cloudflare (<code>1.1.1.1</code> / <code>one.one.one.one</code>):</strong> Fastest global anycast latency in most regions, strict 24-hour non-identifying log purge, and intentionally omits EDNS Client Subnet (ECS) so content servers never see your approximate IP prefix. Use <code>1.1.1.2</code> (<code>security.cloudflare-dns.com</code>) if you want automatic malware blocking without parental filters.</li>
  <li><strong>Quad9 (<code>9.9.9.9</code> / <code>dns.quad9.net</code>):</strong> Swiss-operated non-profit resolver with strong threat-intelligence blocking against phishing and botnet C2 domains, DNSSEC validation enabled by default, and zero IP address logging. Avoid <code>9.9.9.10</code> if you want malware blocking active.</li>
  <li><strong>NextDNS &amp; Control D:</strong> Ideal when you want custom per-device profiles, tracker/telemetry blocking for Smart TVs, and live query logs showing whether an IoT appliance tried to bypass your local DNS—configured with a single DoT hostname like <code>abc123.dns.nextdns.io</code> or DoH endpoint URL.</li>
</ul>

<h2>Quick macOS &amp; Linux Verification Commands</h2>
<p>If your home includes a Mac or Linux workstation alongside Windows 11, keep an encrypted DNS profile active there too. On macOS Sequoia and Sonoma, install a signed <code>.mobileconfig</code> DoH/DoT profile from Quad9, Cloudflare, or NextDNS via <em>System Settings &gt; Privacy &amp; Security &gt; Profiles</em>, then confirm active encrypted resolvers in Terminal:</p>
<pre><code># macOS: inspect active DNS configuration and DoH/DoT scoped resolvers
scutil --dns | head -n 40

# Linux (systemd-resolved): verify DNSOverTLS=yes and DNSSEC status
resolvectl status</code></pre>""",
    },
    {
        "id": 551,
        "slug": "how-to-extend-wifi-range-ethernet-backhaul-ap-mode-vs-repeater",
        "title": "How to Turn an Old Router Into a Full-Speed Wired Access Point (AP Mode vs. Repeater)",
        "metaTitle": "Turn Old Router Into Wired Access Point: AP Mode vs Repeater (2026)",
        "metaDescription": "Stop losing 50% speed to Wi-Fi repeaters. Wire a spare router as a gigabit Access Point via Cat6 LAN-to-LAN backhaul, disable DHCP, and set channels 1/6/11.",
        "metaKeywords": "turn old router into access point, wired ethernet backhaul ap mode, ap mode vs wifi repeater speed, disable dhcp secondary router, lan to lan router wiring, non overlapping wifi channels 1 6 11",
        "excerpt": "Plugging a cheap wireless repeater halfway down a hallway almost always halves your bandwidth and doubles latency because a single-radio extender must receive and retransmit every packet on the same Wi-Fi channel. Repurposing an old spare gigabit router as a wired Access Point (AP) over Cat6 Ethernet backhaul delivers full fiber speeds and rock-solid ping in dead zones for zero hardware cost. This step-by-step guide compares wired AP Mode against wireless repeaters, shows exact LAN-to-LAN wiring vs. dedicated AP Mode, walks through disabling the secondary DHCP server to prevent Double NAT, and explains SSID roaming and non-overlapping 1/6/11 channel planning.",
        "description": "Transform an idle dual-band Wi-Fi router into a zero-bottleneck wired Access Point using Cat6 Ethernet backhaul instead of losing half your bandwidth to a wireless repeater. Follow exact configuration steps to switch into built-in AP Mode or manually convert any legacy router by assigning a static LAN management IP, disabling its DHCP server, and wiring LAN-to-LAN instead of WAN. Learn how to match SSID, WPA3/WPA2 security, and fast-roaming settings while separating 2.4 GHz onto non-overlapping channels 1, 6, and 11 and clean 5 GHz channels so phones roam smoothly across floors without dropping calls.",
        "publishedAt": "2026-12-07T05:00:00.000Z",
        "updatedAt": "2026-12-07T05:00:00.000Z",
        "category": {"name": "How-To", "slug": "how-to"},
        "tags": ["Access Point", "Ethernet Backhaul", "Wi-Fi Range", "Home Networking", "Router Setup"],
        "author": {"name": "Aditya Yogi", "slug": "aditya-yogi"},
        "altImage": "Diagram showing how to convert an old router into a wired Access Point via Cat6 LAN-to-LAN backhaul, disabling DHCP, and setting non-overlapping Wi-Fi channels 1, 6, and 11",
        "faq": [
            {
                "title": "Why do wireless Wi-Fi repeaters cut my internet speed by 50% or more?",
                "description": "Wi-Fi is half-duplex on any given radio channel—a radio cannot transmit and receive simultaneously on the same frequency. A basic single-band or dual-band repeater receives a frame from your main router and then must wait for airtime to retransmit that exact frame to your laptop, slashing effective throughput by at least half and adding jitter."
            },
            {
                "title": "Should I plug the Ethernet cable into the old router's WAN port or LAN port?",
                "description": "If your old router has a dedicated Access Point (AP) Mode toggle in firmware, follow its wizard (some routers bridge the WAN port into the LAN switch automatically in AP Mode). If you are manually converting a router without an AP Mode switch, disable its DHCP server and plug the Ethernet cable into one of its LAN ports (LAN-to-LAN), leaving the WAN port empty."
            },
            {
                "title": "Should my wired Access Point use the same Wi-Fi name (SSID) as my main router or a different one?",
                "description": "Use the exact same SSID, password, and WPA2/WPA3 security mode if you want phones and laptops to roam automatically as you move between rooms—provided you separate the radios onto different non-overlapping channels (like Channel 1 vs Channel 6). Use a distinct SSID only if you need to force stationary devices like a Smart TV onto a specific room's AP."
            },
            {
                "title": "What static IP should I give my secondary Access Point so it never conflicts with my main router?",
                "description": "Pick an IP inside your main router's subnet but outside its active DHCP pool. For example, if your main router is 192.168.1.1 and hands out DHCP leases from 192.168.1.10 to 192.168.1.250, assign 192.168.1.2 to the Access Point so you can always open its admin panel without IP collisions."
            },
            {
                "title": "Can an old 100 Mbps Fast Ethernet router still handle 300 Mbps fiber as an Access Point?",
                "description": "No. Check the Ethernet port specs on the spare router first. Legacy routers with 10/100 Mbps LAN ports physically cap all wired and wireless traffic at ~94 Mbps regardless of Wi-Fi speed ratings. Ensure the spare router has Gigabit (1000 Mbps) LAN ports before pulling Cat6 cable."
            }
        ],
        "svg_badge": "WIRED BACKHAUL AP",
        "svg_title_1": "Turn Old Router Into Full-",
        "svg_title_2": "Speed Wired Access Point",
        "svg_sub_1": "Skip 50% speed loss from repeaters: wire Cat6 LAN-to-LAN, kill secondary DHCP,",
        "svg_sub_2": "match SSID + WPA2/3, and separate channels 1/6/11 for clean home roaming.",
        "svg_cards": [
            {
                "title": "Prep & IP Plan",
                "sub": "Avoid DHCP conflicts",
                "b1": "Check Gigabit LAN port spec",
                "b2": "Reserve static IP (192.168.1.2)",
                "b3": "Disable secondary DHCP server",
            },
            {
                "title": "Cat6 LAN Wiring",
                "sub": "Full-duplex backhaul",
                "b1": "Connect LAN-to-LAN (skip WAN)",
                "b2": "Or toggle built-in AP Mode",
                "b3": "Verify 1000 Mbps link LED",
            },
            {
                "title": "RF & Roaming",
                "sub": "Zero co-channel clash",
                "b1": "Match SSID + password + WPA",
                "b2": "2.4 GHz: Ch 1 vs Ch 6/11",
                "b3": "5 GHz: Ch 36 vs Ch 149",
            },
        ],
        "diagram_title": "Wired Access Point Conversion vs. Repeater Architecture",
        "diagram_subtitle": "Replacing repeater airtime loss with full-duplex Cat6 backhaul and non-overlapping channels",
        "diagram_takeaway": "Disable DHCP on the spare router, wire Cat6 LAN-to-LAN, and split 1/6/11 & 5 GHz channels.",
        "diagram_steps": [
            {
                "title": "1. Isolate & Reset",
                "line1": "Factory reset spare router",
                "line2": "Connect PC to LAN port only",
                "metric": "Confirm Gigabit PHY ports",
            },
            {
                "title": "2. Static IP & DHCP",
                "line1": "Set LAN IP .1.2 static",
                "line2": "Disable DHCP server & UPnP",
                "metric": "Eliminate Double NAT risk",
            },
            {
                "title": "3. Tune SSID & RF",
                "line1": "Same SSID + WPA2/WPA3 key",
                "line2": "Set 2.4G Ch 6 / 5G Ch 149",
                "metric": "Zero co-channel clash",
            },
            {
                "title": "4. Cat6 Backhaul",
                "line1": "Wire Main LAN -> AP LAN port",
                "line2": "Test roaming & iPerf speed",
                "metric": "100% full-duplex fiber",
            },
        ],
        "html": """<p>Dead zones in back bedrooms, concrete stairwells, and second floors tempt millions of homeowners into buying cheap wall-plug Wi-Fi repeaters—only to discover that video calls still stutter and download speeds drop by half. Because wireless repeaters share half-duplex airtime on the same radio channel, they spend half their time listening and half retransmitting. Repurposing an idle spare router as a <strong>wired Access Point (AP)</strong> over Cat6 Ethernet backhaul delivers full fiber throughput, near-zero latency overhead, and clean subnet architecture without buying expensive mesh kits. Here is the exact step-by-step setup guide covering AP Mode, manual LAN-to-LAN conversion, DHCP disabling, and channel planning.</p>

<h2>Wired Access Point vs. Wireless Repeater vs. Mesh: Real Throughput Math</h2>
<p>Understanding why a $0 spare gigabit router wired with Cat6 beats a $70 plug-in repeater starts with RF duplex physics. Wi-Fi channels are half-duplex shared medium: only one radio in a collision domain can transmit at any microsecond. A repeater sitting halfway between your router and laptop must receive each packet wirelessly from the main router, wait for a clear airtime slot, and transmit it again to your phone—halving effective throughput even under ideal conditions and degrading rapidly with walls.</p>

<table>
  <thead>
    <tr>
      <th>Topology Option</th>
      <th>Backhaul Medium</th>
      <th>Speed Retention in Far Room</th>
      <th>Latency Penalty</th>
      <th>NAT / Subnet Risk</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Wireless Repeater / Extender</strong></td>
      <td>Shared 2.4/5 GHz Wi-Fi</td>
      <td>30%–50% of main speed</td>
      <td>+15 ms to +45 ms jitter</td>
      <td>Can create hidden NAT proxy</td>
    </tr>
    <tr>
      <td><strong>Dual-Band Wireless Mesh</strong></td>
      <td>Shared 5 GHz Wi-Fi</td>
      <td>45%–65% of main speed</td>
      <td>+5 ms to +20 ms</td>
      <td>Low (single controller)</td>
    </tr>
    <tr>
      <td><strong>Old Router via Ethernet AP Mode</strong></td>
      <td>Full-duplex Cat6 (1 Gbps)</td>
      <td>95%–100% of link speed</td>
      <td>&lt; 1 ms wired overhead</td>
      <td>Zero if DHCP disabled</td>
    </tr>
  </tbody>
</table>

<p>Before running cable, check the hardware sticker or specs of your spare router: confirm it has <strong>Gigabit (10/100/1000 Mbps)</strong> LAN ports and dual-band 802.11ac (Wi-Fi 5) or 802.11ax (Wi-Fi 6) radios. If your spare box is an ancient N300 router with 100 Mbps Fast Ethernet ports, it will bottleneck gigabit fiber—see our <a href="/tech/wifi-5-vs-wifi-6-vs-wifi-7-router-upgrade-worth-it">Wi-Fi 5 vs. Wi-Fi 6 vs. Wi-Fi 7 hardware comparison</a> before investing time in mounting it.</p>

<figure class="my-6">
  <img src="/posts/how-to-extend-wifi-range-ethernet-backhaul-ap-mode-vs-repeater-diagram.svg" alt="Four-step workflow for converting a spare router into a wired Access Point: isolating and resetting, setting a static management IP with DHCP off, configuring matching SSID and separate channels, and wiring Cat6 LAN-to-LAN" width="1200" height="460" />
  <figcaption>Converting an old router into a true Layer-2 wired Access Point with zero Double NAT and zero repeater speed penalty.</figcaption>
</figure>

<h2>Step 1: Prepare Your Main Router Subnet &amp; Cable Path</h2>
<p>Before touching the spare router, inspect your main router's LAN settings so both devices agree on IP addressing:</p>
<ol>
  <li>Log into your main router (e.g., <code>192.168.1.1</code>) and note its <strong>Subnet Mask</strong> (usually <code>255.255.255.0</code>) and <strong>DHCP IP Pool Range</strong> (for example, <code>192.168.1.10</code> to <code>192.168.1.254</code>).</li>
  <li>If the DHCP pool starts at <code>192.168.1.2</code>, adjust the starting pool address to <code>192.168.1.20</code> and save. That reserves <code>192.168.1.2</code> through <code>192.168.1.19</code> safely for wired Access Points, switches, or printers.</li>
  <li>Run a solid-copper Cat5e or Cat6 Ethernet cable (avoid flat CCA copper-clad aluminum cables over long runs) from any LAN port on your main router to the dead-zone room where the spare router will sit.</li>
</ol>

<h2>Step 2: Built-In AP Mode vs. Manual Conversion (Critical Choice)</h2>
<p>Do <strong>not</strong> plug the spare router into your main network yet—if both routers run DHCP servers simultaneously on the same wire, LAN clients will pull rogue leases and lose internet access. Instead, connect a laptop temporarily to the spare router alone via Ethernet:</p>
<ol>
  <li>Hold the spare router's hardware <strong>Reset</strong> pinhole for 10 seconds to clear old PPPoE logins, port rules, and static routes.</li>
  <li>Plug your laptop directly into LAN Port 1 of the spare router and open its default gateway IP (listed on the bottom label, e.g., <code>192.168.0.1</code> or <code>192.168.1.1</code>).</li>
</ol>

<h3>Option A: Router Has a Dedicated Access Point (AP) Mode Switch</h3>
<p>Modern ASUS, TP-Link Archer, Netgear, and GL.iNet routers include an explicit <strong>Operation Mode &gt; Access Point (AP) Mode</strong> toggle. Enabling it automatically disables NAT, firewall, and DHCP, converts the WAN port into a switched uplink port, and prompts you for a static management IP (set <code>192.168.1.2</code>, subnet <code>255.255.255.0</code>, gateway <code>192.168.1.1</code>). Follow its onscreen prompt regarding whether to use the WAN or LAN port.</p>

<h3>Option B: Manual Conversion (Works on Any Legacy Router)</h3>
<p>If your old ISP or budget router lacks an AP Mode button, convert it cleanly in three settings:</p>
<ol>
  <li><strong>Set a Static LAN Management IP:</strong> Go to <em>Network &gt; LAN</em> and change the spare router's LAN IP to <code>192.168.1.2</code> (inside your main router's subnet, outside its DHCP pool). Apply and reconnect at <code>http://192.168.1.2</code>.</li>
  <li><strong>Disable the DHCP Server:</strong> Open <em>DHCP Server</em> settings on the spare router, toggle <strong>DHCP Server</strong> to <strong>Disabled / Off</strong>, and save. Your main router must remain the sole DHCP authority on the network.</li>
  <li><strong>Disable Extras That Consume CPU:</strong> Turn off UPnP, SPI Firewall (if toggleable for LAN bridge), QoS, and DDNS on the spare router.</li>
</ol>

<div class="callout">
  <strong>Avoid the WAN Port Trap in Manual Mode:</strong> When converting manually without a built-in AP Mode toggle, <strong>never</strong> plug your Cat6 backhaul cable into the spare router's blue/yellow WAN port. Doing so triggers <a href="/how-to/how-to-fix-strict-nat-double-nat-router-cgnat-gaming-port-forwarding">Double NAT</a> and breaks local printing, AirPlay, and smart-home discovery. Always wire <strong>Main Router LAN &rarr; Spare Router LAN</strong>.
</div>

<h2>Step 3: Configure Matching SSIDs, WPA Security &amp; Non-Overlapping Channels</h2>
<p>Now configure the wireless radios on the spare Access Point (<code>192.168.1.2</code>) so devices roam cleanly without dragging down adjacent rooms:</p>
<ul>
  <li><strong>Match SSID, Password &amp; Security Mode:</strong> Set the exact same Wi-Fi network name, passphrase, and encryption standard (prefer <code>WPA2-PSK [AES]</code> or <code>WPA3/WPA2 Mixed</code>; avoid legacy TKIP). Review cryptographic differences in our guide on <a href="/tech/wpa3-sae-vs-wpa2-psk-wifi-security-krack-pmf-explained">WPA3-SAE vs. WPA2-PSK security</a>.</li>
  <li><strong>Separate 2.4 GHz Channels Strictly (1, 6, 11 Only):</strong> Only channels <strong>1</strong>, <strong>6</strong>, and <strong>11</strong> do not overlap in the 2.4 GHz band. Set your main router to Channel <strong>1</strong> (20 MHz width) and your wired AP to Channel <strong>6</strong> or <strong>11</strong> (20 MHz width). Never set 40 MHz on 2.4 GHz in apartments.</li>
  <li><strong>Separate 5 GHz Channels Cleanly:</strong> Put your main router on Channel <strong>36</strong> (80 MHz width) and your wired AP on Channel <strong>149</strong> (80 MHz width), or scan neighborhood congestion first using tools from our <a href="/apps/best-android-wifi-analyzer-channel-scanner-apps-wifiman-netspot-open-source">Wi-Fi channel analyzer and signal heatmapping guide</a>.</li>
  <li><strong>Tune Transmit Power (Optional Sticky-Client Fix):</strong> If your phone refuses to let go of the distant main router when walking into the AP room, reduce 2.4 GHz transmit power on both units from <em>High</em> to <em>Medium</em> so 5 GHz handoffs trigger earlier.</li>
</ul>

<h2>Step 4: Wire LAN-to-LAN Backhaul &amp; Verify Gigabit Roaming</h2>
<p>Unplug your setup laptop, plug the Cat6 backhaul cable from the main router's LAN port into <strong>LAN Port 1</strong> of the spare router (or WAN only if built-in AP Mode explicitly requests it), and power-cycle the spare router. Validate your installation with these concrete checks:</p>
<ol>
  <li><strong>Verify 1 Gbps Link Speed:</strong> Check the main router's port status page or link LEDs to confirm the backhaul port negotiated <code>1000 Mbps Full Duplex</code> rather than dropping to <code>100 Mbps</code> due to a single broken wire pair in a poorly crimped RJ45 keystone.</li>
  <li><strong>Confirm Single Subnet &amp; Zero Rogue DHCP:</strong> Walk next to the newly converted Access Point, reconnect your laptop to Wi-Fi, and run this PowerShell/CMD verification:
    <pre><code>ipconfig /all | findstr /I "IPv4 Subnet Gateway DHCP"
netsh wlan show interfaces | findstr /I "SSID BSSID Channel Signal Receive"</code></pre>
    Your <strong>Default Gateway</strong> and <strong>DHCP Server</strong> must both read <code>192.168.1.1</code> (your main router), never <code>192.168.1.2</code>, while the <code>BSSID</code> MAC address and <code>Channel</code> confirm you are actually associated with the spare Access Point's radio rather than clinging weakly to the distant main router.
  </li>
  <li><strong>Check Gaming Latency &amp; Bufferbloat:</strong> Run a speed test and confirm your far bedroom hits full fiber throughput without latency spikes; if uploads still raise ping across the house, configure SQM on the main gateway using our <a href="/how-to/how-to-stop-router-bufferbloat-fix-gaming-ping-spikes-sqm">router bufferbloat and SQM QoS setup guide</a>.</li>
</ol>

<h2>No Ethernet in the Walls? MoCA 2.5 vs. Powerline Alternatives</h2>
<p>If drilling or fishing Cat6 across concrete floors is impossible in a rented apartment, you do not have to settle for a 50%-speed wireless repeater:</p>
<ul>
  <li><strong>MoCA 2.5 Over Existing Coaxial Cable:</strong> If both rooms already have unused TV coaxial wall jacks connected to a central splitter, a pair of MoCA 2.5 adapters delivers up to 2.5 Gbps full-duplex backhaul with ~3 ms latency—behaving almost identically to Cat6 Ethernet into your converted AP.</li>
  <li><strong>Why Powerline Adapters Rarely Match Cat6:</strong> HomePlug AV2 powerline kits route signals over noisy household AC wiring across breakers and GFCI/AFCI circuits, frequently delivering only 40–120 Mbps real throughput despite "AV2000" box labels. Reserve powerline strictly for low-bandwidth smart-home hubs if neither Cat6 nor coax exists.</li>
</ul>

<h2>Mixed-Brand Roaming, 802.11k/v/r &amp; Guest Network Caveats</h2>
<p>Converting an old router into a wired Access Point gives you full Layer-2 speed, but keep two enterprise vs. consumer nuances in mind:</p>
<ul>
  <li><strong>Leave 802.11r (Fast BSS Transition) Off Across Different Brands:</strong> If your main router is TP-Link and your spare AP is ASUS or Netgear, leave proprietary "Smart Connect" or 802.11r fast-roaming toggles disabled on the spare unit. Mixed-vendor 802.11r key handshakes cause legacy printers, ESP32 smart plugs, and older laptops to fail authentication mid-roam. Standard matching SSID + identical WPA2-AES/WPA3 passphrase + non-overlapping channels already allows phones to roam cleanly whenever RSSI drops below roughly <code>-70 dBm</code>.</li>
  <li><strong>Avoid Enabling Guest Wi-Fi on a Dumb LAN-to-LAN AP:</strong> On many consumer routers running in manual LAN-to-LAN mode (without 802.1Q VLAN tagging on the trunk port), turning on a Guest SSID on the secondary AP either blocks internet access or fails to isolate guest devices from your main <code>192.168.1.0/24</code> LAN. Keep Guest Wi-Fi enabled only on the main router or upgrade to VLAN-aware APs (OpenWrt, UniFi, or Omada) if strict guest isolation is required across every floor.</li>
</ul>

<h2>Fixing 100 Mbps Backhaul Drops &amp; Optimal AP Placement</h2>
<p>If your new Access Point caps out near 94 Mbps despite gigabit hardware on both ends, inspect your Ethernet termination before blaming Wi-Fi settings. Gigabit Ethernet (1000BASE-T) requires all eight copper conductors (all four twisted pairs: pins 1–2, 3–6, 4–5, and 7–8) to terminate cleanly; a single loose punch-down on pin 4, 5, 7, or 8 forces auto-negotiation down to 100 Mbps Fast Ethernet (which only uses two pairs). Re-crimp the keystone jack using the <strong>T568B</strong> standard on both ends or swap in a factory-terminated Cat6 patch cord to test.</p>
<p>Finally, mount the converted Access Point high on a shelf or desk in the open—never inside a metal media cabinet or behind a thick television panel—and aim for moderate signal overlap between your primary router and secondary AP so roaming triggers smoothly without creating RF co-channel interference.</p>""",
    },
]


if __name__ == "__main__":
    with open(os.path.join("scripts", "planned_routes_50.json"), encoding="utf-8") as fp:
        planned_routes = json.load(fp)
    check_svg_limits(posts)
    check_editorial_limits(posts)
    save_batch(posts, planned_routes)
