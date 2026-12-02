import json
import os
import sys

sys.path.append(os.path.abspath("scripts"))
from rich_post_helper import save_batch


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


posts = [
    {
        "id": 372,
        "slug": "how-to-set-up-passkeys-google-apple-windows-yubikey-guide",
        "title": "How to Switch from Passwords to Passkeys Across Android, iPhone, and Windows (2026)",
        "metaTitle": "Switch from Passwords to Passkeys: Android, iPhone, Windows & YubiKey (2026)",
        "metaDescription": "Tired of password lockouts and phishing-prone SMS codes? Learn how to configure synced passkeys across Android, iPhone, Windows Hello, Bitwarden, and hardware YubiKeys cleanly.",
        "metaKeywords": "how to set up passkeys, passkeys android iphone windows sync, bitwarden passkey setup, yubikey fido2 passkey, replace passwords with passkeys 2026",
        "excerpt": "Passkeys sound effortless until you create one inside Apple Passwords, switch to a Windows PC or Android phone, and hit a wall. Here is how to design a cross-platform passkey strategy using Bitwarden/1Password, Google, Apple, Windows Hello, and backup YubiKeys so you never lock yourself out.",
        "description": "Complete practical guide to migrating from passwords to FIDO2/WebAuthn passkeys across Android, iOS, Windows 11, Bitwarden, and YubiKey security keys without ecosystem lock-in.",
        "publishedAt": "2026-12-02T06:30:00.000Z",
        "updatedAt": "2026-12-02T06:30:00.000Z",
        "category": {"name": "How-To", "slug": "how-to"},
        "tags": ["Passkeys", "FIDO2", "WebAuthn", "Security", "YubiKey"],
        "author": {"name": "Aditya Yogi", "slug": "aditya-yogi"},
        "altImage": "Diagram illustrating cross-platform Passkey FIDO2 architecture across Bitwarden, Apple/Google synced vaults, Windows Hello, and YubiKey backups",
        "faq": [
            {
                "title": "What happens if I lose my phone—do I lose access to all my passkey accounts?",
                "description": "No, provided you use synced passkeys (via Bitwarden, 1Password, Google Password Manager, or iCloud Keychain) AND register at least one secondary backup passkey (such as a spare YubiKey or a second trusted device). Synced passkeys automatically restore onto your new phone once you sign into your password manager or cloud vault."
            },
            {
                "title": "How do I use an iPhone passkey to log in on a Windows 11 PC?",
                "description": "Choose 'Use another device' or 'iPhone, iPad, or Android device' when the browser shows the WebAuthn prompt. Scan the QR code with your iPhone camera; your devices exchange a proximity Bluetooth Low Energy (BLE) handshake to prove you are physically next to the PC and sign the login challenge without transferring the private key."
            },
            {
                "title": "Should I delete my old password right after adding a passkey?",
                "description": "Not immediately on every website. Only a few services (like Microsoft Accounts or passwordless enterprise portals) let you delete the password completely once two passkeys are enrolled. On most sites (Google, Amazon, GitHub), keep a unique 20-character random password stored safely in your manager as a fallback, and replace weak SMS 2FA with FIDO2/TOTP."
            },
            {
                "title": "What is the difference between a device-bound passkey (YubiKey/Windows Hello) and a synced passkey?",
                "description": "A device-bound passkey never leaves the specific hardware TPM or YubiKey chip where it was generated—offering maximum resistance against cloud account compromise. A synced passkey encrypts the private key inside your end-to-end encrypted vault (iCloud Keychain, Google Password Manager, or Bitwarden) so every phone and laptop you own shares seamless logins."
            }
        ],
        "svg_badge": "PASSWORDLESS 2026",
        "svg_title_1": "Switch to Passkeys Cleanly",
        "svg_title_2": "Android, iOS, Win11 & YubiKey",
        "svg_sub_1": "Avoid single-ecosystem lock-in: configure synced cross-platform passkeys,",
        "svg_sub_2": "BLE QR sign-ins, Credential Manager APIs, and hardware YubiKey backups.",
        "svg_cards": [
            {
                "title": "Choose Vault",
                "sub": "Cross-OS vs native",
                "b1": "Bitwarden/1Password for mixed",
                "b2": "iCloud/Google for single OS",
                "b3": "Enable Android Cred Manager",
            },
            {
                "title": "Enroll Accounts",
                "sub": "Replace weak logins",
                "b1": "Google, Apple, GitHub, MS",
                "b2": "WhatsApp & banking portals",
                "b3": "Register 2+ backup passkeys",
            },
            {
                "title": "Hardware Anchor",
                "sub": "YubiKey & Win Hello",
                "b1": "Bind FIDO2 key to root email",
                "b2": "Store spare key off-site",
                "b3": "Test QR BLE cross-device",
            },
        ],
        "diagram_title": "Cross-Platform Passkey Sync & Hardware Recovery Architecture",
        "diagram_subtitle": "Preventing vendor lock-in when mixing Android, iPhone, Windows 11, and FIDO2 hardware keys",
        "diagram_takeaway": "Keep daily passkeys in a cross-OS vault (Bitwarden) and anchor root email with YubiKeys.",
        "diagram_steps": [
            {
                "title": "1. Pick Main Vault",
                "line1": "Bitwarden/1Password/Proton",
                "line2": "Sync Win, Mac, iOS & Android",
                "metric": "Zero OS ecosystem trap",
            },
            {
                "title": "2. Bind OS Providers",
                "line1": "Android Credential Manager",
                "line2": "iOS AutoFill Passwords toggle",
                "metric": "Native 1-tap biometric",
            },
            {
                "title": "3. Add Hardware Key",
                "line1": "Register 2 FIDO2 keys on root",
                "line2": "Email + Password Manager",
                "metric": "Phishing-proof recovery",
            },
            {
                "title": "4. Audit Fallbacks",
                "line1": "Test BLE QR login on new PC",
                "line2": "Remove vulnerable SMS 2FA",
                "metric": "Passwordless readiness",
            },
        ],
        "html": r"""
<p class="lead">Passkeys eliminate the two biggest causes of account takeovers—reused passwords and convincing phishing pages—by replacing typed secrets with cryptographic WebAuthn key pairs verified by your fingerprint or Face ID. For the underlying cryptography, see our <a href="/tech/passkeys-webauthn-fido2-cryptography-public-key-auth-explained">Passkeys, WebAuthn, and FIDO2 cryptography deep dive</a>.</p>

<p>In real-world mixed setups, however, people hit a frustrating wall: you create a passkey on an iPhone inside Apple Passwords, then sit down at your Windows 11 gaming PC or Android tablet and wonder why the login prompt cannot find it. Or worse, you create a single device-bound passkey inside Windows Hello, wipe your PC months later, and realize you locked yourself out. Here is how to roll out passkeys across Android, iPhone, Windows 11, and YubiKeys cleanly—with zero lock-in and bulletproof recovery.</p>

<h2>Step 1: Avoid Ecosystem Lock-In (Pick Your Passkey Architecture First)</h2>
<p>Before clicking <em>"Create a passkey"</em> on 30 websites, decide where your private keys will live. If you exclusively own Apple devices or exclusively use Chrome + Android, native OS vaults work fine. The moment you mix an iPhone with a Windows 11 desktop (or Android with a MacBook), a third-party cross-platform manager like <strong>Bitwarden</strong> or <strong>1Password</strong> saves endless headaches (compare open-source options in our <a href="/apps/best-open-source-passwordless-passkey-managers-bitwarden-keepassxc">Bitwarden vs. KeePassXC passkey manager guide</a>):</p>

<table>
  <thead>
    <tr>
      <th>Passkey Provider</th>
      <th>Synced Across Devices?</th>
      <th>Cross-Platform Support</th>
      <th>Recommended Role in 2026</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Bitwarden / 1Password / Proton Pass</strong></td>
      <td>Yes (E2EE Cloud Vault)</td>
      <td>Windows, macOS, Linux, iOS 17+, Android 14+</td>
      <td><strong>Best overall primary vault</strong> for mixed OS households</td>
    </tr>
    <tr>
      <td><strong>Apple Passwords (iCloud Keychain)</strong></td>
      <td>Yes (iCloud E2EE)</td>
      <td>iPhone, iPad, Mac (plus iCloud Passwords extension on Windows)</td>
      <td>Great if 100% Apple ecosystem</td>
    </tr>
    <tr>
      <td><strong>Google Password Manager</strong></td>
      <td>Yes (Google PIN/Screen Lock E2EE)</td>
      <td>Android + Chrome/Edge on Windows/Mac/iOS</td>
      <td>Great for Android + Chrome desktop users</td>
    </tr>
    <tr>
      <td><strong>Windows Hello (TPM 2.0)</strong></td>
      <td><strong>No</strong> (Device-bound to one PC)</td>
      <td>Single Windows 11 PC only</td>
      <td>Keep only as secondary backup key, never sole login</td>
    </tr>
    <tr>
      <td><strong>YubiKey 5 NFC / Bio (Hardware Key)</strong></td>
      <td><strong>No</strong> (Hardware-bound to physical key)</td>
      <td>USB-C / NFC across every OS &amp; browser</td>
      <td><strong>Mandatory root anchor</strong> for primary Email + Vault + Banking</td>
    </tr>
  </tbody>
</table>

<figure class="my-6"><img src="/posts/how-to-set-up-passkeys-google-apple-windows-yubikey-guide-diagram.svg" alt="Cross-platform passkey architecture diagram showing primary cloud vault, OS credential managers, and YubiKey recovery anchors" width="1200" height="460" /><figcaption>Resilient passkey architecture: route everyday site logins into a cross-OS synced manager while anchoring your root email and password manager with two physical FIDO2 hardware keys.</figcaption></figure>

<h2>Step 2: Configure Each Operating System Correctly</h2>
<p>Modern mobile and desktop OSes delegate passkey prompts through an official <strong>Credential Provider API</strong> so third-party vaults behave just like built-in Face ID or fingerprint popups:</p>

<h3>On Android (Android 14 / 15 / 16)</h3>
<ol>
  <li>Open <strong>Settings &gt; Passwords, passkeys &amp; accounts</strong> (on Samsung One UI: <strong>Settings &gt; Security and privacy &gt; More security settings &gt; Passwords, passkeys, and autofill</strong>).</li>
  <li>Under <strong>Preferred service</strong>, select <strong>Bitwarden</strong>, <strong>1Password</strong>, or <strong>Google</strong>—whichever synced vault you chose in Step 1.</li>
  <li>Inside Bitwarden or 1Password app settings, verify <strong>Autofill Services</strong> and <strong>Use Chrome / Brave Autofill</strong> are toggled ON so in-app WebViews and browsers call your chosen vault seamlessly.</li>
</ol>

<h3>On iPhone &amp; iPad (iOS 18 / 19+)</h3>
<ol>
  <li>Go to <strong>Settings &gt; General &gt; AutoFill &amp; Passwords</strong>.</li>
  <li>Toggle ON <strong>AutoFill Passwords and Passkeys</strong>.</li>
  <li>Under <strong>Allow Filling From</strong>, enable your third-party manager (e.g., Bitwarden/1Password) and optionally leave <em>Passwords</em> (Apple) enabled only if migrating old logins over time. If you prefer keeping new passkeys strictly inside Bitwarden, leave Apple Passwords unchecked under <em>Set Up Codes In</em> / default save target so new passkeys do not fragment across two apps.</li>
</ol>

<h3>On Windows 11 (23H2 / 24H2 / 25H2+)</h3>
<ol>
  <li>Windows 11 natively integrates <strong>Windows Hello</strong> (via PIN, fingerprint, or IR facial camera) and <strong>third-party passkey plugin APIs</strong> (1Password / Bitwarden desktop apps + browser extensions).</li>
  <li>Install the Bitwarden or 1Password browser extension in Chrome, Firefox, Edge, or Brave. When a website triggers a passkey popup, the extension intercepts <code>navigator.credentials.create()</code> and saves the passkey straight into your encrypted vault rather than trapping it in your motherboard's local TPM.</li>
  <li>If you <em>intentionally</em> want a hardware-bound Windows Hello passkey on your home desktop, click <em>Cancel</em> on the extension popup and choose <strong>Windows Hello or external security key</strong> in the native Windows Security prompt.</li>
</ol>

<h2>Step 3: Configure Your Hardware Backup Keys (YubiKey FIDO2)</h2>
<p>A subtle chicken-and-egg trap catches many people: if your synced passkeys live inside Bitwarden or Google Password Manager, how do you log into Bitwarden/Google on a brand-new phone after dropping your old one in a lake? Never rely solely on SMS recovery for your root vault!</p>

<ol>
  <li>Buy <strong>two FIDO2 hardware keys</strong> (such as two <strong>YubiKey 5C NFC</strong> or <strong>Security Key C NFC</strong> keys—see our <a href="/apps/best-two-factor-security-key-apps-android-yubikey-authenticator">YubiKey &amp; hardware key companion guide</a>). One sits on your keychain; the second stays locked in a safe drawer at home.</li>
  <li>Plug Key #1 into your PC or tap via NFC on your phone, and register it under <strong>Passkeys &amp; Security Keys</strong> on:
    <ul>
      <li>Your primary <strong>Password Manager</strong> (Bitwarden / 1Password)</li>
      <li>Your primary <strong>Google Account</strong> and <strong>Apple Account</strong></li>
      <li>Your <strong>GitHub</strong>, <strong>Microsoft</strong>, and primary banking/brokerage accounts</li>
    </ul>
  </li>
  <li>Immediately enroll <strong>Key #2</strong> as well, set a <strong>6+ character FIDO2 PIN</strong> inside Yubico Authenticator (<code>yubikey-manager</code>), and print out your account emergency recovery codes.</li>
</ol>

<h2>Step 4: Using Cross-Device QR Sign-In (When Your Vault Isn't Installed)</h2>
<p>Suppose you borrow a hotel business center PC or sit at a friend's computer where your password manager is not signed in. FIDO2 supports <strong>Hybrid Transport (caBLE)</strong>:</p>
<ol>
  <li>On the website login screen, click <strong>Sign in with a passkey</strong> and choose <strong>iPhone, iPad, or Android device</strong> (or <strong>Use a phone or tablet</strong>).</li>
  <li>Point your smartphone's camera at the QR code on screen.</li>
  <li>Ensure <strong>Bluetooth</strong> is turned on for both the computer and phone. Your phone verifies physical proximity over Bluetooth Low Energy (so a remote attacker cannot trick you into scanning a phishing QR code over email!), authenticates your fingerprint, and signs you in cleanly—without saving any credentials onto the borrowed computer.</li>
</ol>

<h2>Step 5: Essential Rollout Order &amp; Common Gotchas</h2>
<p>Start with high-value accounts first: <strong>1) Primary Email (Google/Proton/iCloud)</strong>, <strong>2) Password Manager</strong>, <strong>3) WhatsApp</strong> (learn how passkeys protect chat access in our <a href="/social/whatsapp-passkeys-encrypted-cloud-backups-64-digit-key-guide">WhatsApp passkeys &amp; encrypted backups guide</a>), <strong>4) Amazon / PayPal / Banking</strong>, and <strong>5) Social Media</strong>.</p>

<ul>
  <li><strong>Avoid Creating Duplicate Passkeys on the Same Account:</strong> Give every passkey a descriptive nickname during enrollment (e.g., <em>"Bitwarden Synced"</em>, <em>"YubiKey Everyday"</em>, <em>"YubiKey Drawer"</em>) so you know immediately which key to revoke if a device is ever lost or sold.</li>
  <li><strong>Chrome Incognito / Firefox Private Windows:</strong> Remember that browser extensions are disabled in Private/Incognito windows by default, meaning Bitwarden/1Password won't intercept passkeys there unless you check <em>Allow in Incognito</em>—otherwise the browser falls back to OS native Windows Hello or QR code login.</li>
  <li><strong>Never Delete Your Master Password &amp; Emergency Sheet:</strong> Your password manager still needs a strong, memorized master passphrase (plus a printed Emergency Sheet in a safe) because cloud vaults do not unlock purely with a passkey on every recovery path.</li>
</ul>

<h2>Step 6: Handling Legacy Passkeys Trapped in Apple or Google Vaults</h2>
<p>If you created passkeys inside Apple Passwords or Google Password Manager before adopting a cross-platform manager, note that FIDO2 passkey portability standards (CXP/CXF) are still rolling out unevenly across older app versions. The cleanest migration path takes five minutes:</p>
<ol>
  <li>Log into the affected website using your old Apple or Google passkey.</li>
  <li>Open the website's <strong>Security &gt; Passkeys</strong> menu, click <strong>Add a passkey</strong>, and let your Bitwarden or 1Password extension intercept and save the new synced passkey.</li>
  <li>Test logging out and signing back in with the new Bitwarden/1Password passkey.</li>
  <li>Once verified, delete the old single-ecosystem passkey from the website's security panel (and remove the stale entry from Apple Passwords / Google Password Manager) so browsers do not show two confusing prompts on every visit.</li>
</ol>

<h3>Work Laptop Restrictions (Windows Hello for Business vs. Personal Vaults)</h3>
<p>Many corporate Windows 11 laptops block third-party browser extensions or disable Bluetooth caBLE QR sign-in via Intune policy. Never save personal passkeys inside your company laptop's TPM Windows Hello container—if you leave the job or IT wipes the machine remotely, those device-bound keys vanish. Instead, keep your personal passkeys strictly inside your cross-OS vault (accessible via your phone over QR BLE if allowed, or via your personal smartphone/tablet) and use hardware YubiKeys for any shared personal-and-work developer accounts like GitHub.</p>

<h2>Final Passkey Migration Checklist</h2>
<ul>
  <li>Cross-OS passkey manager enabled as system Credential Provider on Android, iOS, and Windows/Mac browsers.</li>
  <li>At least two FIDO2 hardware keys enrolled on your password manager and primary email account.</li>
  <li>Every registered passkey clearly labeled with device/vault name so lost devices can be revoked surgical-style.</li>
  <li>Legacy SMS text-message 2FA disabled wherever the account supports FIDO2/Passkey + TOTP recovery.</li>
</ul>

<h3>Why Some Websites Still Ask for a Password During Sensitive Edits</h3>
<p>Even after setting up passkeys on Google, GitHub, or banking portals, do not be surprised if changing your primary recovery email or deleting a security key still triggers a legacy password prompt or TOTP code. Many identity providers classify passkeys as daily authentication factors while still requiring a second-tier check for destructive account-ownership edits until hardware-bound <em>User Verification (UV)</em> enforcement matures across all browsers. Storing your high-entropy master fallback password inside Bitwarden or KeePassXC keeps those edge-case flows smooth while still eliminating phishing risk on everyday sign-ins—and if you prefer 100% local offline vaults with zero cloud servers, KeePassXC 2.7.9+ also supports native browser passkey storage directly inside your encrypted <code>.kdbx</code> database file synced via Syncthing.</p>

<p>Finally, test one full recovery drill right after setup: sign into an incognito window on a secondary device using only your passkey (or YubiKey) so you confirm your backup paths actually work before an emergency phone loss ever happens.</p>
""",
    },
    {
        "id": 373,
        "slug": "how-to-fix-mac-spotlight-indexing-battery-drain-mds-stores-cpu",
        "title": "How to Fix Mac Spotlight mds_stores High CPU Usage and Battery Drain (2026)",
        "metaTitle": "Fix Mac Spotlight mds_stores High CPU & Battery Drain (2026)",
        "metaDescription": "MacBook fans spinning at 100% and battery draining in 2 hours because of mds_stores or mdworker_shared? Learn how to pinpoint looping folders with fs_usage, exclude build caches, and rebuild Spotlight cleanly.",
        "metaKeywords": "mds_stores high cpu mac, mdworker_shared battery drain, fix mac spotlight indexing loop, mdutil rebuild spotlight index, spotlight exclude node_modules external drive",
        "excerpt": "When mds_stores and mdworker_shared peg your Apple Silicon or Intel MacBook at 300% CPU for days after a macOS update or plugging in an external SSD, simply toggling Spotlight checkboxes rarely stops the loop. Here is how to catch the exact corrupted file stalling the indexer.",
        "description": "Diagnostic and remediation guide for macOS Spotlight mds_stores and mdworker_shared high CPU and battery drain, covering fs_usage file tracing, Privacy exclusions for dev folders/VMs, external NTFS/exFAT traps, and mdutil index rebuilds.",
        "publishedAt": "2026-12-02T06:45:00.000Z",
        "updatedAt": "2026-12-02T06:45:00.000Z",
        "category": {"name": "How-To", "slug": "how-to"},
        "tags": ["macOS", "Spotlight", "mds_stores", "Battery Drain", "Troubleshooting"],
        "author": {"name": "Aditya Yogi", "slug": "aditya-yogi"},
        "altImage": "Diagnostic workflow diagram for stopping macOS Spotlight mds_stores high CPU loops using fs_usage, Privacy exclusions, and mdutil resets",
        "faq": [
            {
                "title": "How long should mds_stores normally run at high CPU after a macOS update?",
                "description": "After a major macOS point update or migrating onto a new MacBook, Spotlight re-indexes changed system metadata and Photos/Mail embeddings for anywhere from 20 minutes to 3 hours (fastest while plugged into power). If mds_stores or mdworker_shared stays pinned above 80% CPU for more than 6–12 hours, a parser plugin is stuck in a crash-and-retry loop on a corrupt file or constantly mutating folder."
            },
            {
                "title": "Why does mdworker_shared spike CPU whenever I run Docker, Xcode, or npm?",
                "description": "Every time a compiler, node_modules install, Docker overlay, or Git checkout creates and deletes thousands of tiny files per second, macOS FSEvents notifies Spotlight to inspect every new file immediately. Adding your ~/Developer, ~/.docker, or VM image directories to Spotlight's Privacy exclusion list stops this constant indexing thrash."
            },
            {
                "title": "Is it safe to completely disable Spotlight with mdutil -a -i off?",
                "description": "Temporarily yes, for emergency cooling or battery preservation on a flight—but leaving Spotlight disabled globally also breaks macOS Mail search, Finder tag searches, Notes search, and Time Machine backup snapshots. Excluding problematic folders and rebuilding a clean index with mdutil -E is much better long-term."
            }
        ],
        "svg_badge": "MACOS CPU FIX",
        "svg_title_1": "Stop Spotlight CPU Loops",
        "svg_title_2": "Fix mds_stores Battery Drain",
        "svg_sub_1": "Pinpoint stuck mdworker_shared file parsers using fs_usage, exclude fast-",
        "svg_sub_2": "mutating dev/VM/cloud folders, and rebuild corrupt .Spotlight-V100 cleanly.",
        "svg_cards": [
            {
                "title": "Verify Loop",
                "sub": "Activity Monitor",
                "b1": "Check mds_stores > 100% CPU",
                "b2": "Spot mdworker_shared crashes",
                "b3": "Wait 2h if fresh OS update",
            },
            {
                "title": "Trace File Path",
                "sub": "fs_usage & lsof",
                "b1": "Watch live open() syscalls",
                "b2": "Catch corrupt PDF/mail/app",
                "b3": "Exclude external backup SSD",
            },
            {
                "title": "Prune & Rebuild",
                "sub": "Privacy + mdutil",
                "b1": "Add node_modules & VM disks",
                "b2": "Wipe .Spotlight-V100 store",
                "b3": "Confirm CPU drops < 1%",
            },
        ],
        "diagram_title": "macOS Spotlight mds_stores & mdworker_shared Loop Resolution",
        "diagram_subtitle": "How to stop runaway background indexing without breaking Finder or Mail search permanently",
        "diagram_takeaway": "Run sudo fs_usage to see the exact file mds_stores is choking on before wiping your index.",
        "diagram_steps": [
            {
                "title": "1. Confirm Thrash",
                "line1": "Activity Monitor > CPU tab",
                "line2": "Check mds_stores & Energy",
                "metric": "Sustained >80% CPU = Loop",
            },
            {
                "title": "2. Trace Culprit",
                "line1": "sudo fs_usage -w -f filesys",
                "line2": "Filter mds_stores / mdworker",
                "metric": "Reveal stuck folder/file",
            },
            {
                "title": "3. Exclude Traps",
                "line1": "System Settings > Spotlight",
                "line2": "Block VMs, dev & TM drives",
                "metric": "Cut 90% pointless I/O",
            },
            {
                "title": "4. Clean Rebuild",
                "line1": "sudo mdutil -E /",
                "line2": "Verify healthy idle < 1% CPU",
                "metric": "Restores 10h+ battery",
            },
        ],
        "html": r"""
<p class="lead">You unplug your MacBook Pro with a full charge, answer three emails, and glance at the menu bar in disbelief: the battery has dropped 28% in 45 minutes and the aluminum chassis is warm enough to brew espresso. Opening <strong>Activity Monitor</strong> reveals the classic macOS culprits—<strong><code>mds_stores</code></strong>, <strong><code>mds</code></strong>, and a swarm of <strong><code>mdworker_shared</code></strong> processes burning 250% to 400% CPU and hammering your internal SSD with gigabytes of writes.</p>

<p>Left unchecked, a stuck Spotlight loop destroys battery life and wastes NAND flash endurance (for context on SSD wear mechanics, see <a href="/tech/ssd-vs-nvme-vs-emmc-storage-differences-explained">SSD vs. NVMe architecture fundamentals</a>, and compare how Windows handles kernel resource leaks in <a href="/how-to/how-to-fix-windows-11-high-ram-memory-leak-non-paged-pool">Windows 11 Non-Paged Pool diagnostics</a>). Instead of wiping your entire index blindly or permanently crippling macOS search, trace the exact file causing the loop and fix the root cause in five minutes.</p>

<h2>Understanding Spotlight's Architecture: Why It Gets Stuck</h2>
<p>macOS Spotlight is split across three cooperating daemons:</p>
<ul>
  <li><strong><code>mds</code> (Metadata Server):</strong> The coordinator watching Apple File System (APFS) FSEvents for file changes.</li>
  <li><strong><code>mdworker_shared</code>:</strong> Sandboxed worker processes running format-specific importer plugins (<code>.mdimporter</code>) to parse text inside PDFs, Xcode projects, Microsoft Office files, Mail messages, and third-party apps.</li>
  <li><strong><code>mds_stores</code>:</strong> The database engine writing extracted tokens into the hidden <code>/.Spotlight-V100</code> directory on each volume.</li>
</ul>

<p>A runaway CPU/battery loop happens for one of three reasons: <strong>1)</strong> a corrupt PDF, mailbox attachment, or third-party <code>.mdimporter</code> plugin causes <code>mdworker_shared</code> to crash mid-parse and restart infinitely; <strong>2)</strong> a hyper-active folder (Docker images, <code>node_modules</code>, Parallels/UTM VMs, cloud sync temp caches) mutates thousands of files per minute; or <strong>3)</strong> an external exFAT/NTFS drive or Time Machine backup volume has a damaged index database.</p>

<figure class="my-6"><img src="/posts/how-to-fix-mac-spotlight-indexing-battery-drain-mds-stores-cpu-diagram.svg" alt="macOS Spotlight mds_stores high CPU diagnostic and resolution workflow" width="1200" height="460" /><figcaption>Spotlight CPU triage: confirm sustained thrashing in Activity Monitor, trace live filesystem syscalls via fs_usage to expose the stuck path, add Privacy exclusions, and trigger a clean index rebuild.</figcaption></figure>

<h2>Step 1: Pinpoint the Exact File or Folder Freezing Spotlight</h2>
<p>Before deleting indexes, spend 30 seconds watching what <code>mds_stores</code> and <code>mdworker_shared</code> are actually touching right now. Open <strong>Terminal</strong> and run:</p>

<pre><code>sudo fs_usage -w -f filesys mds_stores mdworker_shared | grep -E "open|stat|read" | head -n 40</code></pre>

<p>Watch the file paths scrolling past your screen (press <kbd>Ctrl</kbd> + <kbd>C</kbd> to stop). You will almost immediately spot one of these smoking guns:</p>
<ul>
  <li>The <strong>exact same corrupted PDF, <code>.eml</code> email, or <code>.dmg</code></strong> repeating dozens of times per second.</li>
  <li>A developer workspace like <code>/Users/you/Projects/.../node_modules/</code>, <code>target/debug/</code>, or <code>.venv/</code>.</li>
  <li>A cloud drive cache (OneDrive, Google Drive, Dropbox, or iCloud staging folders) or an external USB drive under <code>/Volumes/...</code>.</li>
</ul>

<p>Alternatively, run <code>lsof -c mdworker_shared</code> to list every file currently held open by Spotlight workers.</p>

<h2>Step 2: Exclude High-Churn Folders &amp; External Drives Properly</h2>
<p>Once you spot fast-mutating directories, tell Spotlight to stop indexing them permanently:</p>

<ol>
  <li>Open <strong>System Settings &gt; Spotlight</strong> (on macOS Sequoia/Tahoe, scroll to the bottom and click <strong>Search Privacy...</strong>; on older macOS Ventura/Sonoma, click <strong>Spotlight Privacy...</strong>).</li>
  <li>Click the <strong>+</strong> button (or drag folders directly into the window) and add:
    <ul>
      <li><strong>Virtual Machine Disks:</strong> <code>~/Virtual Machines</code>, <code>~/Parallels</code>, <code>~/Library/Containers/com.utmapp.UTM</code> (a single 60 GB VM file changes constantly on every guest boot!)</li>
      <li><strong>Developer Build Trees:</strong> Your top-level <code>~/Developer</code> or <code>~/Code</code> folder (or specific heavy directories—if you use Git/VS Code/ripgrep inside your editor anyway, you do not need Spotlight scanning 300,000 <code>node_modules</code> files).</li>
      <li><strong>Cloud / Scratch / Torrent Folders:</strong> Any active torrent download directory or raw video editing scratch disk.</li>
      <li><strong>External Drives &amp; Time Machine Volumes:</strong> Drag in external exFAT/NTFS SSDs unless you actively search them in Finder.</li>
    </ul>
  </li>
</ol>

<p><em>Pro Tip for Developers:</em> If you want Spotlight to keep indexing your source code while ignoring every <code>node_modules</code> or <code>target</code> folder across all projects, drop an empty hidden file named <code>.metadata_never_index</code> inside a directory—Spotlight skips any folder containing that marker file! (Never put <code>.metadata_never_index</code> in your root home folder, only inside build caches.)</p>

<h2>Step 3: Audit Third-Party <code>.mdimporter</code> Plugins &amp; Search Categories</h2>
<p>Third-party apps (Adobe Creative Cloud, Microsoft Office, old QuickLook/Sketch plugins, Kindle, or legacy audio tools) install custom Spotlight importers that frequently break after macOS upgrades. Check yours in Terminal:</p>

<pre><code>mdimport -L</code></pre>

<p>Inspect the third-party paths listed outside <code>/System/Library/Spotlight/</code>. If one matches an outdated app you noticed in <code>fs_usage</code> (or an app you uninstalled years ago), uninstall or update that app, or temporarily move its broken <code>.mdimporter</code> bundle out of <code>/Library/Spotlight/</code>.</p>

<p>Also trim noisy Spotlight categories under <strong>System Settings &gt; Spotlight</strong> (Search Results): uncheck categories you never query from Command+Space (such as <em>Siri Suggestions</em>, <em>Fonts</em>, <em>Tips</em>, or <em>Websites</em> if you only launch apps and files).</p>

<h2>Step 4: Force a Clean Spotlight Index Rebuild (<code>mdutil</code>)</h2>
<p>If <code>.Spotlight-V100</code> database corruption is keeping <code>mds_stores</code> spinning even after excluding bad folders, wipe the database cleanly and let macOS rebuild it once while plugged into AC power:</p>

<pre><code># 1. Temporarily turn off indexing on the main boot volume
sudo mdutil -i off /

# 2. Erase the corrupted Spotlight store and rebuild fresh
sudo mdutil -E /

# 3. Re-enable indexing cleanly
sudo mdutil -i on /

# 4. Verify status (should read "Indexing enabled.")
mdutil -s /</code></pre>

<p>Leave your MacBook plugged into its charger with the lid open for 30 to 90 minutes while the fresh index builds once. After completion, open Activity Monitor: <code>mds_stores</code> should drop to <strong>0.0% – 0.5% CPU</strong> at idle, and your battery runtime will return to normal.</p>

<h2>Step 5: Quick Comparison—When to Wait vs. When to Intervene</h2>
<table>
  <thead>
    <tr>
      <th>Scenario</th>
      <th>Normal Behavior?</th>
      <th>Recommended Action</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>High <code>mds_stores</code> for 1–3 hours right after a macOS update or Time Machine restore</td>
      <td><strong>Yes</strong> (Expected re-indexing)</td>
      <td>Leave plugged into power until finished</td>
    </tr>
    <tr>
      <td><code>mds_stores</code> + <code>mdworker_shared</code> stuck &gt;12 hours or draining battery on idle desktop</td>
      <td><strong>No</strong> (Looping on corrupt file or churn folder)</td>
      <td>Run <code>fs_usage</code> trace + add Privacy exclusions + <code>mdutil -E /</code></td>
    </tr>
    <tr>
      <td>Only spikes when plugging in an external USB/SD drive</td>
      <td><strong>Yes</strong> (Indexing external volume)</td>
      <td>Add external drive to Spotlight Privacy (or place <code>.metadata_never_index</code> on it)</td>
    </tr>
    <tr>
      <td>Disk space shrinking rapidly alongside <code>mds_stores</code> activity</td>
      <td>Check APFS snapshots &amp; system caches</td>
      <td>Audit disk space via <a href="/apps/best-disk-space-analyzer-duplicate-finder-apps-wiztree-czkawka">disk analyzer tools</a> (or see <a href="/how-to/how-to-fix-iphone-storage-system-data-bloated-clear-cache">APFS cache cleanup concepts</a>)</td>
    </tr>
  </tbody>
</table>

<h2>Emergency Travel Mode: Pause Spotlight on Battery Only</h2>
<p>Need maximum battery life on a 6-hour flight right now and do not have time to trace files? Pause Spotlight immediately with <code>sudo mdutil -a -i off</code> while on the plane, then run <code>sudo mdutil -a -i on</code> once you return to your desk and charger.</p>

<h2>Step 6: Special Cases—Apple Mail Loops, Photos Daemons &amp; Power Assertions</h2>
<p>Two common macOS scenarios masquerade as Spotlight bugs or trigger infinite <code>mdworker_shared</code> retries:</p>

<ul>
  <li><strong>Corrupt Apple Mail Envelope Index:</strong> If <code>fs_usage</code> shows <code>mdworker_shared</code> spinning endlessly inside <code>~/Library/Mail/V10/</code>, a single malformed email attachment or SQLite lock is crashing the Mail Spotlight importer. Quit Apple Mail, open <code>~/Library/Mail/V10/MailData/</code> in Finder (<kbd>Cmd</kbd> + <kbd>Shift</kbd> + <kbd>G</kbd>), move any files starting with <code>Envelope Index</code> onto your Desktop as a backup, and relaunch Mail—macOS cleanly rebuilds the Mail database in a few minutes and ends the loop.</li>
  <li><strong>Separating <code>mds_stores</code> from <code>photoanalysisd</code> / <code>mediaanalysisd</code>:</strong> After importing thousands of iPhone photos or upgrading macOS, Apple's on-device computer-vision daemons (<code>photoanalysisd</code> and <code>mediaanalysisd</code>) scan faces, objects, and Visual Look Up vectors. Unlike Spotlight, those daemons are supposed to throttle automatically on battery, though bugs occasionally keep them busy. Check what is actively blocking sleep in Terminal:
    <pre><code>pmset -g assertions</code></pre>
    Look under <em>PreventUserIdleSystemSleep</em> for stuck backup snapshots (<code>backupd</code>), Spotlight (<code>mds</code>), or cloud drive sync engines holding wake locks while your lid is closed.
  </li>
  <li><strong>Verify Real Power Draw Drop:</strong> Once your Spotlight rebuild finishes, run <code>top -o cpu -n 10</code> or watch Activity Monitor's <strong>Energy</strong> tab (12 hr Power column) over one workday—<code>mds_stores</code> and <code>mdworker_shared</code> should drop out of the top 15 energy consumers completely, restoring native 10–16 hour Apple Silicon battery endurance.</li>
</ul>

<h3>External Drives, NTFS Drivers &amp; Cloud File Provider Loops</h3>
<p>If <code>mds_stores</code> stays quiet all week until you plug in a USB-C external SSD, check its filesystem in <strong>Disk Utility</strong>. External drives formatted as <strong>exFAT</strong> or mounted via third-party <strong>NTFS</strong> drivers (Paragon/Tuxera) lack macOS APFS extended attribute performance and frequently confuse <code>mds_stores</code>, causing Spotlight to re-scan the entire external disk every single time you reconnect the cable. Unless you share the drive with Windows PCs, format Mac-only external SSDs as <strong>APFS (Encrypted)</strong>—or immediately drag external exFAT/NTFS drives into <strong>System Settings &gt; Spotlight &gt; Search Privacy</strong> and run <code>sudo mdutil -i off /Volumes/DriveName</code>.</p>

<p>Similarly, macOS's modern <strong>FileProvider</strong> architecture (used by Google Drive, OneDrive, Dropbox, and iCloud Drive under <code>~/Library/CloudStorage/</code>) exposes cloud placeholders that trigger <code>mdworker_shared</code> loops whenever a sync app repeatedly updates placeholder file attributes. If <code>fs_usage</code> points into <code>CloudStorage</code>, pause cloud sync temporarily, exclude scratch subtrees, or sign out and re-link the cloud provider client to clear stuck sync queues.</p>

<h3>Safe Verification Checklist After Fixing Spotlight</h3>
<ol>
  <li>Open Terminal and confirm <code>mdutil -s /</code> reports <code>Indexing enabled.</code> without repeating I/O errors.</li>
  <li>Check <strong>Activity Monitor &gt; Disk</strong> tab: confirm <code>mds_stores</code> <em>Bytes Written</em> has stabilized instead of climbing by tens of gigabytes per hour (which silently burns SSD write endurance).</li>
  <li>Test Command+Space search with two known local PDFs and an installed application—results should appear in under 200 milliseconds while CPU idle stays calm.</li>
  <li>If you use third-party launchers like <strong>Raycast</strong> or <strong>Alfred</strong>, remember they still query macOS's underlying Spotlight metadata index for file searches—so fixing <code>mds_stores</code> cleanly keeps your fast launcher responsive without draining your MacBook's battery on the go.</li>
</ol>
""",
    },
    {
        "id": 374,
        "slug": "how-to-block-smart-tv-acr-tracking-ads-lg-samsung-sony",
        "title": "How to Disable Smart TV ACR Tracking and Home Screen Ads on Samsung, LG & Google TV (2026)",
        "metaTitle": "Block Smart TV ACR Tracking & Home Ads: Samsung, LG & Google TV (2026)",
        "metaDescription": "Your Smart TV screenshots every HDMI frame—including gaming consoles and laptops—to sell viewing habits. Learn how to disable ACR tracking and block ad domains on Samsung Tizen, LG webOS, and Sony Google TV.",
        "metaKeywords": "disable smart tv acr tracking, turn off samsung viewing information services, lg live plus disable webos, google tv apps only mode, block smart tv ads pi-hole",
        "excerpt": "Even if you never open a single built-in streaming app and only plug in an Apple TV, PS5, or laptop over HDMI, most Smart TVs still run Automatic Content Recognition (ACR)—fingerprinting pixels on your screen to build ad profiles and inject sponsored banners. Here is how to shut it off.",
        "description": "Step-by-step privacy and ad-blocking guide for disabling ACR pixel fingerprinting, telemetry, and home screen sponsored banners on Samsung Tizen, LG webOS, and Sony/TCL Google TV, plus router/Pi-hole DNS blocklists.",
        "publishedAt": "2026-12-02T07:00:00.000Z",
        "updatedAt": "2026-12-02T07:00:00.000Z",
        "category": {"name": "How-To", "slug": "how-to"},
        "tags": ["Smart TV", "Privacy", "ACR Tracking", "Samsung Tizen", "LG webOS"],
        "author": {"name": "Deepak Singh", "slug": "deepak-singh"},
        "altImage": "Privacy lockdown diagram showing how Smart TV ACR pixel fingerprinting works and how to disable it across Tizen, webOS, Google TV, and DNS",
        "faq": [
            {
                "title": "What is Smart TV ACR (Automatic Content Recognition)?",
                "description": "ACR is background software built into Samsung, LG, Sony, Vizio, Hisense, and TCL TVs that captures pixel fingerprints or audio samples from whatever is playing on your screen—even over external HDMI inputs like cable boxes, PlayStations, or laptops—and matches them against a cloud database to log every show, commercial, and video game you watch for targeted advertising."
            },
            {
                "title": "Will turning off ACR or blocking TV ad domains break Netflix, YouTube, or firmware updates?",
                "description": "Disabling ACR ('Viewing Information Services' on Samsung or 'Live Plus' on LG) inside TV settings never breaks Netflix, YouTube, or HDMI ports. If you also block TV telemetry domains at the DNS/Pi-hole level, keep your TV brand's firmware CDN domain whitelisted or briefly bypass DNS once a year when checking for panel firmware fixes."
            },
            {
                "title": "If I use an Apple TV 4K or Nvidia Shield over HDMI, can I just disconnect my TV from Wi-Fi completely?",
                "description": "Yes—that is the single highest-privacy setup possible. Once your TV panel's initial firmware is updated and picture settings are calibrated, forgetting the Wi-Fi password (and unplugging Ethernet) turns your Smart TV into a pure, silent 4K monitor with zero ACR uploads and zero home-screen ads."
            }
        ],
        "svg_badge": "SMART TV PRIVACY",
        "svg_title_1": "Stop Smart TV ACR Spying",
        "svg_title_2": "Kill Telemetry & Home Ads",
        "svg_sub_1": "Disable pixel-fingerprinting ACR across Samsung Tizen, LG webOS, and",
        "svg_sub_2": "Sony/TCL Google TV—then lock down lingering ad telemetry at the DNS layer.",
        "svg_cards": [
            {
                "title": "Samsung Tizen",
                "sub": "Viewing Info & Ads",
                "b1": "Uncheck Viewing Info Services",
                "b2": "Disable Interest-Based Ads",
                "b3": "Revoke Samsung Privacy Terms",
            },
            {
                "title": "LG webOS",
                "sub": "Live Plus & Home Ads",
                "b1": "Turn OFF Live Plus (ACR)",
                "b2": "Disable Home Promotion / Ads",
                "b3": "Enable Limit Ad Tracking",
            },
            {
                "title": "Google & DNS",
                "sub": "Apps Only + Pi-hole",
                "b1": "Switch Google TV Apps Only",
                "b2": "Block ACR domains via Pi-hole",
                "b3": "Or go offline with Apple TV",
            },
        ],
        "diagram_title": "Smart TV ACR Pixel Fingerprinting & 3-Layer Ad/Tracker Lockdown",
        "diagram_subtitle": "Stopping screen-scraping across HDMI inputs without breaking streaming apps or calibration",
        "diagram_takeaway": "Disable vendor ACR first, switch to Apps-Only, then block telemetry at DNS or go offline.",
        "diagram_steps": [
            {
                "title": "1. Kill ACR Capture",
                "line1": "Off Viewing Info / Live Plus",
                "line2": "Stop HDMI frame sampling",
                "metric": "Zero pixel fingerprinting",
            },
            {
                "title": "2. Strip Home Ads",
                "line1": "LG Home Promotion Off",
                "line2": "Google TV Apps-Only Mode",
                "metric": "Clean ad-free launcher",
            },
            {
                "title": "3. Block at DNS",
                "line1": "Pi-hole / NextDNS rules",
                "line2": "Sinkhole samsungcloud / lg",
                "metric": "Stops silent telemetry",
            },
            {
                "title": "4. Air-Gap Option",
                "line1": "Disconnect TV Wi-Fi after",
                "line2": "Use Apple TV / Shield HDMI",
                "metric": "100% dumb 4K display",
            },
        ],
        "html": r"""
<p class="lead">Modern 4K OLED and Mini-LED televisions are heavily subsidized—meaning the sticker price stays artificially low because manufacturers monetize your living room continuously for years after purchase. The secret engine behind that monetization is <strong>ACR (Automatic Content Recognition)</strong>: software baked directly into your TV's video processor that samples frames and audio snippets from your screen, matches them against cloud databases, and sells your viewing habits to data brokers.</p>

<p>Even more alarming, ACR does not care whether you use the TV's built-in apps—it fingerprints pixels coming straight through <strong>HDMI 1, 2, 3, or 4</strong> from your PS5, cable box, or work laptop plugged in for a presentation. Follow these exact menu paths to disable ACR and clean up home-screen ads on Samsung Tizen, LG webOS, and Sony/TCL Google TV (for an OS comparison, see our <a href="/tech/google-tv-vs-samsung-tizen-vs-lg-webos-comparison">Google TV vs. Samsung Tizen vs. LG webOS breakdown</a>).</p>

<h2>1. Samsung Smart TV (Tizen OS): Disable Viewing Information Services</h2>
<p>Samsung obscures its ACR setting behind benign-sounding legal checkboxes presented during initial setup. Note that menu wording shifts slightly between 2023–2026 Tizen releases:</p>

<ol>
  <li>Press the <strong>Home</strong> button on your Samsung remote, navigate left to <strong>Settings &gt; All Settings</strong> (or <strong>Privacy Choices</strong> directly on newer Tizen home screens).</li>
  <li>Open <strong>General &amp; Privacy &gt; Terms &amp; Privacy</strong> (or <strong>Support &gt; Terms &amp; Policy</strong> on older models).</li>
  <li>Select <strong>Privacy Choices</strong> (wait 3–5 seconds for the remote terms page to load).</li>
  <li>Uncheck <strong>Viewing Information Services</strong>—this is Samsung's exact ACR pixel-fingerprinting toggle!</li>
  <li>Uncheck <strong>Interest-Based Advertisements</strong>, <strong>Samsung Account Privacy Notice</strong> (optional marketing), and <strong>Voice Recognition Services</strong> if you do not use Bixby.</li>
  <li>Click <strong>OK / Save</strong>.</li>
  <li><strong>Remove Home Screen Clutter:</strong> Go to <strong>All Settings &gt; General &amp; Privacy &gt; Start Screen Option</strong> and disable <strong>Autorun Smart Hub</strong> and <strong>Autorun Last App</strong> so your TV boots straight to your HDMI input instead of the ad-heavy Tizen launcher.</li>
</ol>

<figure class="my-6"><img src="/posts/how-to-block-smart-tv-acr-tracking-ads-lg-samsung-sony-diagram.svg" alt="Smart TV ACR tracking lockdown diagram across Samsung Tizen, LG webOS, Google TV, and Pi-hole DNS" width="1200" height="460" /><figcaption>Three-layer Smart TV privacy defense: disable OS-level ACR toggles (Viewing Info / Live Plus), strip launcher promotions, and sinkhole vendor telemetry domains at the router/Pi-hole layer.</figcaption></figure>

<h2>2. LG Smart TV (webOS 23 / 24 / 25): Turn Off Live Plus &amp; Home Ads</h2>
<p>LG calls its ACR fingerprinting engine <strong>Live Plus</strong>, and hides home-screen ad toggles across two separate submenus:</p>

<ol>
  <li>Press the <strong>Settings (gear)</strong> button on the LG Magic Remote and open <strong>All Settings (three dots / gear icon)</strong>.</li>
  <li>Navigate to <strong>General &gt; System &gt; Additional Settings</strong> (on older webOS versions: <em>General &gt; Additional Settings</em>).</li>
  <li>Turn <strong>OFF</strong> <strong>Live Plus</strong> (explicitly responsible for recognizing content on screen and HDMI).</li>
  <li>Still inside <strong>Additional Settings</strong>, open <strong>Home Settings</strong> and turn <strong>OFF</strong> <strong>Home Promotion</strong> and <strong>Content Recommendation</strong>. (On webOS 24+, also disable <strong>Screen Saver Promotion</strong> under <em>OLED Care / Screen Saver</em> so idle screens stop flashing ads!)</li>
  <li>Back in <strong>General &gt; System &gt; Additional Settings</strong>, open <strong>Advertisement</strong> and turn <strong>ON</strong> <strong>Limit Ad Tracking</strong>, then click <strong>Reset Ad ID</strong>.</li>
  <li>Go to <strong>Support &gt; Privacy &amp; Terms &gt; User Agreements</strong>, uncheck <strong>Viewing Information</strong>, <strong>Voice Information</strong>, and <strong>Interest-Based Cross-Device Advertising</strong>, then select <strong>Agree/Confirm</strong> (your declined boxes remain off).</li>
</ol>

<h2>3. Sony, TCL &amp; Hisense (Google TV / Android TV)</h2>
<p>Google TV bundles Google's own ad profiling alongside the TV hardware vendor's ACR (such as Samba Interactive TV on Sony/TCL or Hisense ACR):</p>

<ol>
  <li><strong>Disable Vendor ACR (Sony Bravia / Samba TV):</strong> Open <strong>Settings &gt; System &gt; About &gt; Legal information</strong> (or <strong>Privacy &gt; Samba Interactive TV</strong>) and disable <strong>Samba Interactive TV</strong> / <strong>Enhanced Viewing</strong>.</li>
  <li><strong>Lock Down Google Ad Tracking:</strong> Go to <strong>Settings &gt; Privacy &gt; Ads</strong>, click <strong>Delete advertising ID</strong> (or disable Personalized Ads), and under <strong>Usage &amp; Diagnostics</strong> toggle it <strong>OFF</strong>. (Mirrors the exact privacy principles in our <a href="/how-to/how-to-disable-targeted-ad-tracking-android-google-settings-2026">Android targeted ad tracking lockdown guide</a>.)</li>
  <li><strong>Eliminate Full-Width Home Screen Banner Ads (Apps Only Mode):</strong> Go to <strong>Settings &gt; Accounts &amp; Sign In</strong>, select your Google account, scroll down and toggle <strong>ON</strong> <strong>Apps only mode</strong>. Your Google TV home screen transforms instantly into a clean grid of your installed app icons with zero "Sponsored" movie carousels or autoplay trailers! (Note: Apps-only mode disables Google Assistant voice search on the launcher and hides the Watchlist tab.)</li>
  <li><strong>Alternative—Custom Clean Launcher (Projectivy Launcher):</strong> Install free <strong>Projectivy Launcher</strong> directly from the Google Play Store inside your Sony/TCL TV. It gives you a sleek, zero-ad, 4K customizable home screen while keeping voice search and Play Store updates intact.</li>
</ol>

<h2>Summary Cheat Sheet by Smart TV Platform</h2>
<table>
  <thead>
    <tr>
      <th>TV Brand / OS</th>
      <th>Exact ACR Name to Disable</th>
      <th>Home Screen Ad Setting</th>
      <th>Cleanest Alternative Setup</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Samsung (Tizen)</strong></td>
      <td><em>Viewing Information Services</em></td>
      <td>Disable <em>Autorun Smart Hub</em> &amp; <em>Interest-Based Ads</em></td>
      <td>Boot to last HDMI input + Pi-hole blocklist</td>
    </tr>
    <tr>
      <td><strong>LG (webOS)</strong></td>
      <td><em>Live Plus</em> + <em>Viewing Information</em> Agreement</td>
      <td>Disable <em>Home Promotion</em> &amp; <em>Screen Saver Promotion</em></td>
      <td>Power-on to Recent Input + Pi-hole blocklist</td>
    </tr>
    <tr>
      <td><strong>Sony / TCL (Google TV)</strong></td>
      <td><em>Samba Interactive TV</em> + <em>Usage &amp; Diagnostics</em></td>
      <td>Enable <em>Apps only mode</em></td>
      <td>Install <em>Projectivy Launcher</em> from Play Store</td>
    </tr>
  </tbody>
</table>

<h2>4. Layer 2 Defense: Block Smart TV Telemetry at the DNS Level (Pi-hole / NextDNS)</h2>
<p>Even with vendor ACR toggles turned off, packet captures consistently reveal Smart TVs still phoning home metrics, checking ad banners, and downloading promo thumbnails every few minutes. Setting up <a href="/how-to/how-to-set-up-pi-hole-network-wide-ad-blocker-home-router-dns">Pi-hole or AdGuard Home on your router</a>—or using a custom NextDNS profile pointed at the TV's static IP—silently blackholes these domains:</p>

<pre><code># Common Samsung / LG / Sony / Roku / Vizio ACR &amp; Ad Telemetry Domains (Verify before blocking updates)
samsungacr.com
log-ingestion.samsungacr.com
ads.samsung.com
samsungads.com
lgad.cjpowercast.com
ngfts.lge.com
us.ibs.lgappstv.com
us.ad.lgsmartad.com
samba.tv
config.samsungcloudsolution.com</code></pre>

<p><em>Warning on Firmware &amp; App Store Domains:</em> Do <strong>not</strong> block <code>otn.samsungcloudcdn.com</code> or <code>snu.lge.com</code> permanently if you want automatic panel firmware updates (OLED pixel-cleaning and HDMI 2.1 bug fixes). Block only the <code>acr</code> and <code>ad</code> subdomains, and verify with Pi-hole's Query Log that your streaming apps continue launching quickly.</p>

<h2>5. The Gold Standard: The "Dumb TV" Air-Gap + Streaming Box</h2>
<p>If your TV exists purely to display movies and console games (see our <a href="/how-to/how-to-fix-hdmi-no-signal-black-screen-refresh-rate-edid-handshake">HDMI handshake and refresh rate troubleshooting guide</a>), you can achieve 100% privacy permanently:</p>
<ol>
  <li>Connect the TV to Wi-Fi once on Day 1 to pull critical panel firmware updates and finish picture calibration.</li>
  <li>Plug an <strong>Apple TV 4K</strong> or <strong>Nvidia Shield TV</strong> (with Projectivy Launcher) into HDMI 2.1 eARC.</li>
  <li>Open your Smart TV's Network settings, click <strong>Forget Wi-Fi Network</strong>, and enable <strong>Power On to Last Used Input</strong>. Your TV now has zero internet path—making ACR uploads and home-screen banner ads physically impossible.</li>
</ol>

<h2>6. Bonus Platforms (Roku, Fire TV &amp; Vizio) + Verification Tips</h2>
<ul>
  <li><strong>Roku OS:</strong> Open <strong>Settings &gt; Privacy &gt; Smart TV Experience</strong> and uncheck <strong>Use info from TV inputs</strong> (Roku's ACR) and <strong>Enable auto notifications</strong>. Also go to <strong>Settings &gt; Privacy &gt; Advertising</strong> and check <strong>Limit ad tracking</strong>.</li>
  <li><strong>Amazon Fire TV:</strong> Go to <strong>Settings &gt; Preferences &gt; Privacy Settings</strong> and turn OFF <em>Device Usage Data</em>, <em>Collect App Usage Data</em>, and <em>Interest-based Ads</em>; under <strong>Preferences &gt; Featured Content</strong>, disable <em>Allow Video Autoplay</em> and <em>Allow Audio Autoplay</em> so giant banner ads stop blasting trailers on wake.</li>
  <li><strong>Vizio SmartCast:</strong> Open <strong>Menu &gt; Admin &amp; Privacy &gt; Viewing Data</strong> and toggle it <strong>OFF</strong> (if you previously accepted Vizio's ACR prompt, turning it off stops future pixel collection and clears the local ACR ID).</li>
  <li><strong>How to Verify DNS Blocking Didn't Break Time Sync:</strong> Some Samsung and LG TVs run a connectivity probe against a vendor endpoint before letting built-in Netflix or YouTube launch, throwing a false <em>"Network not connected"</em> banner if over-blocked. Watch Pi-hole's live <strong>Query Log</strong> filtered by your TV's IP right as you power the TV on: block <code>*acr*</code>, <code>*ads*</code>, and <code>*telemetry*</code> domains, while allowing core CDN/NTP endpoints like <code>time.samsungcloudsolution.com</code> or <code>*.cloudfront.net</code> so built-in apps stay snappy.</li>
</ul>

<h2>7. Hardware Microphone Switches &amp; Guest/IoT VLAN Isolation</h2>
<p>Many flagship OLED and Mini-LED TVs now include a far-field hands-free microphone built directly into the bottom bezel (not just the remote control) so you can shout <em>"Hey Google"</em> or <em>"Hi LG"</em> from across the room. On Sony, TCL, and newer LG/Samsung sets, look under the bottom center LED housing for a <strong>physical hardware microphone mute switch</strong>—sliding it off disconnects the bezel mic electrically (usually illuminating a subtle amber indicator LED). You can also disable voice permissions in Settings so voice assistants work only when you physically hold the mic button on the remote.</p>

<p>Finally, if your home router supports a <strong>Guest Wi-Fi network</strong> or dedicated <strong>IoT VLAN</strong> with <em>Client Isolation</em> enabled, place your Smart TV on that isolated SSID rather than your main home network. That prevents telemetry SDKs inside TV firmware from scanning your local LAN for printers, NAS boxes, laptops, and smart home devices while still letting you cast over standard cloud-relayed YouTube/Spotify queues—or enjoy full ad-free peace by disconnecting TV Wi-Fi entirely as outlined in Section 5.</p>

<h3>Quick Annual Audit (After Major TV Firmware Updates)</h3>
<p>Smart TV manufacturers occasionally push major OS updates (such as Tizen 8/9 or webOS 24/25) that present a fresh <em>Terms &amp; Privacy</em> wizard on boot. Never mash "Accept All"—scroll down to click <strong>More Details / Decline Optional Terms</strong> and re-verify that <em>Viewing Information Services</em> or <em>Live Plus</em> stayed unchecked after every major firmware upgrade.</p>
<p>Finally, if you buy a second-hand or open-box TV, perform a full <strong>Factory Reset</strong> first so any leftover advertising IDs or previous owner telemetry tokens are wiped before you decline ACR prompts on clean setup.</p>
""",
    },
    {
        "id": 375,
        "slug": "how-to-verify-sha256-checksum-windows-mac-linux-before-installing",
        "title": "How to Verify SHA-256 Checksums and PGP Signatures Before Running Downloaded Software (2026)",
        "metaTitle": "Verify SHA-256 Checksums & PGP Signatures Before Installing (2026)",
        "metaDescription": "Downloaded a Windows ISO, VeraCrypt, Tor Browser, or crypto wallet? Learn exact 1-line commands to verify SHA-256 hashes and PGP cryptographic signatures on Windows, macOS, and Linux.",
        "metaKeywords": "verify sha256 checksum windows 11, certutil get-filehash sha256, shasum -a 256 mac, gpg verify pgp signature software, check iso hash before installing",
        "excerpt": "Antivirus scanners catch yesterday's known malware, not a freshly compromised mirror serving a trojanized installer today. Checking a SHA-256 checksum takes five seconds with built-in OS commands—and pairing it with a PGP signature proves the file genuinely came from the developer.",
        "description": "Step-by-step security verification guide showing how to compute and compare SHA-256 checksums on Windows 11, macOS, and Linux, plus full PGP/GPG signature verification to defeat compromised download mirrors.",
        "publishedAt": "2026-12-02T07:15:00.000Z",
        "updatedAt": "2026-12-02T07:15:00.000Z",
        "category": {"name": "How-To", "slug": "how-to"},
        "tags": ["SHA-256", "PGP", "Cybersecurity", "Verification", "Open Source"],
        "author": {"name": "Aditya Yogi", "slug": "aditya-yogi"},
        "altImage": "Diagram contrasting SHA-256 integrity hash checking vs. PGP cryptographic signature verification before installing software",
        "faq": [
            {
                "title": "What is the difference between verifying a SHA-256 checksum and verifying a PGP signature?",
                "description": "A SHA-256 checksum proves file integrity—confirming the installer was not corrupted during download or swapped by a third-party CDN mirror. However, if an attacker hacks the project's website and replaces BOTH the installer and the published SHA-256 hash, the hash will still match! A PGP/GPG signature uses the developer's private signing key to cryptographically prove authenticity even if a web server is tampered with."
            },
            {
                "title": "Is a single character mismatch in a SHA-256 hash ever acceptable?",
                "description": "No—never! SHA-256 exhibits the avalanche effect: altering a single bit inside a 5 GB ISO file completely scrambles roughly 50% of the 64 hexadecimal output characters. (Note that uppercase vs. lowercase A–F letters in hex strings represent identical values, so ABC123 equals abc123, but any different digit or letter means the file is corrupted or tampered with.)"
            },
            {
                "title": "Do I need third-party apps on Windows 11 or macOS to check SHA-256 hashes?",
                "description": "No. Windows 11 includes PowerShell's Get-FileHash and Command Prompt's certutil.exe natively (plus modern Windows Terminal / PowerToys File Locksmith extensions). macOS includes shasum -a 256 natively, and Linux includes sha256sum out of the box."
            }
        ],
        "svg_badge": "SUPPLY CHAIN TRUST",
        "svg_title_1": "Verify Software Downloads",
        "svg_title_2": "SHA-256 & PGP Signatures",
        "svg_sub_1": "Confirm downloaded ISOs, wallets, and open-source installers are untouched",
        "svg_sub_2": "using built-in Windows, macOS, and Linux hash tools plus GPG key signing.",
        "svg_cards": [
            {
                "title": "Hash Integrity",
                "sub": "Built-in OS commands",
                "b1": "Win: Get-FileHash -Algo SHA256",
                "b2": "Mac: shasum -a 256 file",
                "b3": "Linux: sha256sum -c file",
            },
            {
                "title": "PGP Authenticity",
                "sub": "Defeat hacked sites",
                "b1": "Import dev public key first",
                "b2": "Verify key fingerprint",
                "b3": "Run gpg --verify .asc .exe",
            },
            {
                "title": "Safe Execution",
                "sub": "Zero-trust habits",
                "b1": "Reject 1-bit hash mismatches",
                "b2": "Check official Code Signing",
                "b3": "Avoid search-ad clone sites",
            },
        ],
        "diagram_title": "Two-Stage Software Verification: SHA-256 vs. PGP Signing",
        "diagram_subtitle": "Why checking a hash stops bad downloads, and why PGP stops hacked download servers",
        "diagram_takeaway": "Compare hashes case-insensitively with OS tools, and verify PGP .asc signatures on risky apps.",
        "diagram_steps": [
            {
                "title": "1. Grab Official Set",
                "line1": "Download installer + .sha256",
                "line2": "Grab .asc / .sig if offered",
                "metric": "Verify HTTPS domain URL",
            },
            {
                "title": "2. Compute SHA-256",
                "line1": "Get-FileHash / shasum /",
                "line2": "sha256sum exact 64-hex string",
                "metric": "Proves zero corruption",
            },
            {
                "title": "3. Verify PGP Key",
                "line1": "Confirm dev key fingerprint",
                "line2": "Run gpg --verify file.asc",
                "metric": "Look for 'Good signature'",
            },
            {
                "title": "4. Execute Safely",
                "line1": "Check OS Code Signing UI",
                "line2": "Install knowing bits match",
                "metric": "Supply chain verified",
            },
        ],
        "html": r"""
<p class="lead">Suppose you download a 4.5 GB Windows or Ubuntu ISO, VeraCrypt encryption software, KeePassXC, or a hardware crypto wallet installer. Even if your browser shows an HTTPS padlock and Windows Defender says "No threats found," two silent risks remain: a bad download mirror could corrupt three bytes and brick an OS install, or—worse—a malicious ad-clone site or compromised third-party mirror could slip a trojanized binary past signature-based antivirus.</p>

<p>Verifying a <strong>SHA-256 checksum</strong> takes five seconds using commands already built into Windows 11, macOS, and Linux. And for high-stakes software (password managers, OS images, Tor Browser, Bitcoin wallets), pairing SHA-256 with a <strong>PGP/GPG signature</strong> guarantees mathematical proof of authorship. (On Android, pair this habit with our <a href="/how-to/verify-apk-safe-before-installing-android">Android APK verification checklist</a> and <a href="/apps/best-package-installer-manager-apps-android-shizuku-obtainium">Obtainium GitHub release verifier</a>.)</p>

<h2>SHA-256 vs. PGP Signature: Know What Each One Proves</h2>
<ul>
  <li><strong>SHA-256 Checksum (Integrity):</strong> Passes your downloaded file through a one-way cryptographic hash function producing a unique 64-character hexadecimal fingerprint (e.g., <code>e3b0c44298fc1c149afbf4c8996fb924...</code>). Even changing a single comma in source code scrambles half the output characters completely. It proves your downloaded file matches the publisher's listed hash byte-for-byte.</li>
  <li><strong>PGP / GPG Signature (Authenticity):</strong> If hackers breach a project's web server and swap <em>both</em> the installer and the text file containing the SHA-256 hash, comparing the hash alone will fool you. A <code>.asc</code> or <code>.sig</code> PGP signature is signed offline with the developer's private cryptographic key—meaning you can detect tampering even if the web mirror itself was compromised. (Interested in how cryptography evolves against future threats? Read <a href="/tech/quantum-resistant-cryptography-mobile-kyber-dilithium">Post-Quantum Cryptography explained</a>.)</li>
</ul>

<figure class="my-6"><img src="/posts/how-to-verify-sha256-checksum-windows-mac-linux-before-installing-diagram.svg" alt="Two-stage software verification diagram contrasting SHA-256 hash matching with PGP signature validation" width="1200" height="460" /><figcaption>Software verification hierarchy: Stage 1 proves your file wasn't corrupted or swapped in transit via SHA-256; Stage 2 proves the developer's private key signed that exact release via GPG.</figcaption></figure>

<h2>Part 1: How to Check SHA-256 Checksums on Every OS (Zero Extra Apps)</h2>
<p>Open your terminal, navigate to your Downloads folder (or drag-and-drop the file straight into the terminal window so the OS types the full path automatically), and run the exact command for your system:</p>

<table>
  <thead>
    <tr>
      <th>Operating System</th>
      <th>Built-In Command</th>
      <th>Notes / Output Tip</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Windows 11 (PowerShell)</strong></td>
      <td><code>Get-FileHash .\installer.exe -Algorithm SHA256</code></td>
      <td>Also supports instant comparison: <code>(Get-FileHash .\file.iso).Hash -eq "EXPECTED_HASH"</code> (returns <code>True</code>/<code>False</code>!)</td>
    </tr>
    <tr>
      <td><strong>Windows 11 (Command Prompt)</strong></td>
      <td><code>certutil -hashfile installer.exe SHA256</code></td>
      <td>Outputs lowercase hex; spaces/case do not affect equality</td>
    </tr>
    <tr>
      <td><strong>macOS (Terminal)</strong></td>
      <td><code>shasum -a 256 ~/Downloads/installer.dmg</code></td>
      <td>Built into every Mac; or <code>openssl dgst -sha256 file</code></td>
    </tr>
    <tr>
      <td><strong>Linux (Ubuntu / Fedora / Arch)</strong></td>
      <td><code>sha256sum ~/Downloads/ubuntu.iso</code></td>
      <td>If you downloaded <code>SHA256SUMS</code>, run <code>sha256sum -c --ignore-missing SHA256SUMS</code></td>
    </tr>
  </tbody>
</table>

<h3>One-Line Automated Comparison (Eliminate Eyeball Mistakes)</h3>
<p>Humans are terrible at comparing 64 random hex characters by eye—an attacker only needs matching first and last four digits to trick a quick glance. Let your shell verify every single character automatically:</p>

<pre><code># Windows PowerShell (returns True or False cleanly)
(Get-FileHash "$HOME\Downloads\ubuntu-24.04-desktop-amd64.iso" -Algorithm SHA256).Hash -eq "PASTE_OFFICIAL_64_CHAR_HASH_HERE"

# macOS / Linux (returns "filename: OK" or "FAILED")
echo "PASTE_OFFICIAL_64_CHAR_HASH_HERE  filename.dmg" | shasum -a 256 -c -</code></pre>

<p><em>Warning on Legacy Hashes:</em> Never trust <strong>MD5</strong> or <strong>SHA-1</strong> checksums alone for security validation—both algorithms have practical collision vulnerabilities. Always demand <strong>SHA-256</strong> or <strong>SHA-512</strong>.</p>

<h2>Part 2: How to Verify PGP / GPG Signatures (Gold Standard)</h2>
<p>When a project (like Linux ISOs, VeraCrypt, KeePassXC, Signal Desktop, or Mullvad VPN) provides a <code>.asc</code> or <code>.sig</code> signature file alongside the download, take 60 extra seconds to verify it:</p>

<h3>Step 1: Install GnuPG (If Not Already Present)</h3>
<ul>
  <li><strong>Windows:</strong> Install <strong>Gpg4win</strong> (<code>winget install GnuPG.Gpg4win</code>).</li>
  <li><strong>macOS:</strong> <code>brew install gnupg</code> (via Homebrew) or install GPG Suite.</li>
  <li><strong>Linux:</strong> <code>gpg</code> is preinstalled on nearly every distribution.</li>
</ul>

<h3>Step 2: Import and Verify the Developer's Public Key</h3>
<p>Download the developer's public key (often named <code>signing-key.asc</code> or listed via keyserver/fingerprint on their official docs or GitHub profile—ideally cross-checked from two independent sources, like their website and GitHub repo):</p>

<pre><code># Import the developer's public signing key
gpg --import developer-signing-key.asc

# Inspect its fingerprint and compare character-for-character with official docs
gpg --fingerprint</code></pre>

<h3>Step 3: Verify the Installer or <code>SHA256SUMS</code> File</h3>
<p>Run <code>gpg --verify</code> pointing to the detached signature file first, followed by the installer (or omit the second filename if both sit in the same folder with matching names like <code>installer.exe.asc</code> and <code>installer.exe</code>):</p>

<pre><code>gpg --verify VeraCrypt_Setup_x64.exe.msi.sig VeraCrypt_Setup_x64.exe.msi</code></pre>

<p>What to look for in the output:</p>
<ul>
  <li><strong>GOOD:</strong> <code>gpg: Good signature from "VeraCrypt Team &lt;...&gt;"</code> followed by matching <code>Primary key fingerprint: ...</code>. (You may see a harmless warning reading <em>"This key is not certified with a trusted signature!"</em>—that simply means you have not manually marked the key as ultimately trusted in your local keyring. As long as the printed <strong>Primary key fingerprint</strong> matches the official developer fingerprint, the signature is cryptographically valid!)</li>
  <li><strong>DANGER:</strong> <code>gpg: BAD signature</code>—stop immediately, delete the file, and investigate how it got modified (never execute it; review <a href="/how-to/how-to-spot-phishing-email-avoid-scams-2026">phishing and fake download red flags</a>).</li>
</ul>

<h2>Part 3: Bonus Check—Built-In OS Code Signing (Authenticode &amp; Gatekeeper)</h2>
<p>For commercial closed-source apps on Windows and macOS that do not publish SHA-256 hashes or PGP keys, verify the vendor's embedded cryptographic code-signing certificate before clicking Next:</p>
<ul>
  <li><strong>Windows 11:</strong> Right-click the <code>.exe</code> or <code>.msi</code> &gt; <strong>Properties &gt; Digital Signatures</strong> tab &gt; select the signature &gt; click <strong>Details</strong>. It must read <em>"This digital signature is OK"</em> and name the exact expected corporation (or run <code>Get-AuthenticodeSignature .\setup.exe</code> in PowerShell).</li>
  <li><strong>macOS:</strong> Run <code>codesign -dv --verbose=4 /Applications/AppName.app</code> and <code>spctl -a -vvv -t install /Applications/AppName.app</code> in Terminal to confirm Apple Notarization and valid Developer ID Team Identifier.</li>
</ul>

<h2>Part 4: Real-World Walkthrough—Verifying a Linux ISO or Windows 11 ISO</h2>
<p>Here is how the complete workflow looks on a real 4+ GB OS download so you never build a bootable USB from corrupted bits:</p>

<ol>
  <li><strong>Ubuntu / Linux Mint ISOs:</strong> Download three files from the official mirror into one folder: the <code>.iso</code> file, <code>SHA256SUMS</code>, and <code>SHA256SUMS.gpg</code>. First verify the PGP signature on the checksum manifest itself:
    <pre><code>gpg --keyid-format long --verify SHA256SUMS.gpg SHA256SUMS</code></pre>
    If GPG says <em>No public key</em>, fetch the exact key ID printed in that error message (e.g., <code>gpg --keyserver hkps://keyserver.ubuntu.com --recv-keys 843938DF228D22F7B3742BC0D94AA3F0EFE21092</code>), cross-check the fingerprint on Ubuntu's official verification webpage, and re-run <code>--verify</code>. Once GPG reports <strong>Good signature</strong>, check the ISO against that now-trusted manifest:
    <pre><code>sha256sum -c --ignore-missing SHA256SUMS</code></pre>
  </li>
  <li><strong>Official Windows 11 ISO:</strong> Microsoft publishes SHA-256 checksums right below the <em>Download Windows 11 Disk Image (ISO)</em> selector after choosing your language (e.g., English International). Run <code>Get-FileHash .\Win11_24H2_English_x64.iso -Algorithm SHA256</code> in PowerShell and compare against the hash displayed on <code>microsoft.com</code>.</li>
  <li><strong>GUI Convenience on Windows 11:</strong> If you check hashes often and want a fast right-click menu without opening Terminal, install open-source <strong>7-Zip</strong>—right-clicking any file gives you <strong>CRC SHA &gt; SHA-256</strong> directly in File Explorer.</li>
</ol>

<h2>Part 5: Why Valid Files Sometimes Show a False Hash Mismatch</h2>
<p>Before panicking that a file is trojanized, rule out these four harmless mismatches:</p>
<ul>
  <li><strong>Checking the Archive vs. the Extracted File:</strong> If a developer publishes the SHA-256 hash for <code>tool-v2.1-win64.zip</code>, extracting it and hashing <code>tool.exe</code> inside will never match. Always verify the exact container file listed next to the checksum.</li>
  <li><strong>Different Language or Architecture Builds:</strong> Windows 11 <em>English (United States)</em> and <em>English International</em> ISOs have completely different SHA-256 hashes, as do ARM64 vs. x64 installers.</li>
  <li><strong>Interrupted Browser Downloads:</strong> If a large ISO stopped at 99.8% due to Wi-Fi sleep and resumed imperfectly, its size may look right while its hash fails. Re-download via BitTorrent (torrent clients automatically verify SHA-1/SHA-256 chunk hashes on every piece) or <code>curl -L -O</code>.</li>
  <li><strong>Trailing Spaces or Newlines When Pasting:</strong> When automating PowerShell string comparisons, double-check you did not paste an invisible trailing space inside the quotes, and keep your eyes sharp for search-engine sponsored ad clone domains (like <code>0bs-project.com</code> instead of <code>obsproject.com</code>)—even a valid hash published <em>on a phishing clone domain</em> is worthless!</li>
</ul>

<h2>Part 6: Modern Alternatives—<code>minisign</code> &amp; GitHub Build Attestations</h2>
<p>While GPG/PGP remains the universal standard for Linux distributions and security suites, newer open-source projects increasingly ship lightweight <strong>Minisign</strong> (<code>.minisig</code>) signatures or cryptographic <strong>GitHub Artifact Attestations</strong> (Sigstore/SLSA provenance) because PGP key management can feel clunky:</p>
<ul>
  <li><strong>Minisign Verification:</strong> Used by projects like DNSCrypt-proxy, Zig, and several security utilities—verification is a single 1-line command requiring no keyservers:
    <pre><code>minisign -Vm tool-release.zip -P &lt;OFFICIAL_PUBLIC_KEY_STRING&gt;</code></pre>
  </li>
  <li><strong>GitHub CLI Artifact Attestation:</strong> When downloading binaries from modern open-source GitHub Releases that publish SLSA build provenance, you can verify both that the file wasn't modified AND that it was compiled directly by the project's official GitHub Actions workflow rather than a compromised maintainer laptop:
    <pre><code>gh attestation verify ./downloaded-binary.tar.gz --owner &lt;org-or-user&gt;</code></pre>
  </li>
</ul>

<h3>30-Second Pre-Install Safety Checklist</h3>
<ol>
  <li>Confirm you downloaded from the bookmarked official domain (never a sponsored search ad).</li>
  <li>Compute the file's SHA-256 hash locally and automate exact string comparison.</li>
  <li>Verify the <code>.asc</code>/<code>.sig</code> PGP signature (or OS Authenticode/Gatekeeper signature) before double-clicking any installer with admin rights.</li>
  <li>Delete superseded <code>.exe</code>/<code>.dmg</code> installers after verifying and installing, or store only verified releases inside a clean software folder so an old unpatched installer never gets launched accidentally months later.</li>
</ol>

<p>Once checksum verification becomes muscle memory—taking less time than waiting for a Windows Defender full scan—you immunize yourself against silent download corruption, hijacked CDN mirrors, and supply-chain tampering across every computer you own. Bookmark the official checksum and PGP key pages of your most-used open-source utilities (7-Zip, KeePassXC, VeraCrypt, Rufus, Signal) so you never have to trust search-engine result links blindly when setting up a fresh PC. Remember also that you can drag any downloaded installer directly into an open PowerShell, Terminal, or Linux shell window to populate its full escaped path instantly without typing long directory names.</p>
""",
    },
    {
        "id": 376,
        "slug": "how-to-fix-hdmi-no-signal-black-screen-refresh-rate-edid-handshake",
        "title": "How to Fix 'HDMI No Signal' Black Screens: EDID Handshakes, Cable Bandwidth & HDCP Reset (2026)",
        "metaTitle": "Fix 'HDMI No Signal' Black Screens: EDID, Bandwidth & HDCP (2026)",
        "metaDescription": "Monitor or 4K TV flashing 'HDMI No Signal' or randomly cutting to black at 120Hz/144Hz? Fix EDID handshakes, HDCP 2.2 resets, Ultra High Speed cable limits, and Windows GPU driver locks.",
        "metaKeywords": "hdmi no signal black screen fix, edid handshake reset hdmi, 4k 120hz black screen flickering, hdcp handshake failed tv, gpu display driver reset win ctrl shift b",
        "excerpt": "When your PC is clearly powered on or your PS5 works on one TV yet flashes 'No Signal' or drops to black for 3 seconds mid-game on another, your HDMI port is rarely dead. You are hitting a failed EDID capability handshake, HDCP copy-protection desync, or TMDS/FRL cable bandwidth cliff.",
        "description": "Engineering troubleshooting guide for fixing HDMI 'No Signal' errors and intermittent black-screen dropouts across Windows PCs, consoles, AV receivers, and 4K/120Hz TVs using EDID power drains, CRU overrides, Ultra High Speed FRL cable verification, and HDCP resets.",
        "publishedAt": "2026-12-02T07:30:00.000Z",
        "updatedAt": "2026-12-02T07:30:00.000Z",
        "category": {"name": "How-To", "slug": "how-to"},
        "tags": ["HDMI", "EDID", "4K 120Hz", "Display Troubleshooting", "HDCP"],
        "author": {"name": "Aditya Yogi", "slug": "aditya-yogi"},
        "altImage": "Diagram illustrating the HDMI link negotiation sequence across HPD 5V, EDID read, HDCP authentication, and high-bandwidth TMDS/FRL training",
        "faq": [
            {
                "title": "Why does my screen say 'HDMI No Signal' at 4K 120Hz, yet work fine at 1080p 60Hz?",
                "description": "4K at 120Hz with HDR requires 32–48 Gbps of Fixed Rate Link (FRL) bandwidth—more than double old HDMI 2.0's 18 Gbps ceiling. Old, uncertified, or overly long (>3m) passive copper HDMI cables suffer high-frequency signal attenuation, causing link training to collapse into 'No Signal' or brief 3-second black screens whenever VRR or HDR activates."
            },
            {
                "title": "What does pressing Win + Ctrl + Shift + B do on Windows 11?",
                "description": "Pressing Win + Ctrl + Shift + B forces Windows to immediately flush and restart the graphics display driver stack (DWM and GPU kernel display path) and re-read monitor EDID tables without rebooting your PC. You will hear a short beep and the screen will blink as the HDMI handshake restarts."
            },
            {
                "title": "Why did my monitor stop detecting HDMI right after a power blink or sleep cycle?",
                "description": "Monitors, TVs, and AV receivers cache EDID and HDCP keys inside an always-on microcontroller powered even in standby. Static or a brief power brownout wedges that controller. Unplugging BOTH the monitor/TV and PC from AC wall power for 60 seconds forces a cold EDID/HDCP controller reset."
            }
        ],
        "svg_badge": "DISPLAY HANDSHAKE",
        "svg_title_1": "Fix HDMI 'No Signal' Screens",
        "svg_title_2": "EDID, HDCP & 48Gbps Bandwidth",
        "svg_sub_1": "Stop random blackouts, wake-from-sleep lockouts, and 4K 120Hz dropouts",
        "svg_sub_2": "with cold EDID resets, GPU driver restarts, CRU fixes, and FRL cables.",
        "svg_cards": [
            {
                "title": "Cold EDID Reset",
                "sub": "Drain HPD & HDCP",
                "b1": "Unplug TV + PC AC 60 sec",
                "b2": "Win+Ctrl+Shift+B GPU reset",
                "b3": "Toggle HDMI Deep Color/2.1",
            },
            {
                "title": "Cable Bandwidth",
                "sub": "18 vs 48 Gbps FRL",
                "b1": "Swap to Ultra High Speed",
                "b2": "Bypass long AVR / switches",
                "b3": "Drop 12-bit to 10-bit 4:2:2",
            },
            {
                "title": "OS & Mode Lock",
                "sub": "Blind recovery",
                "b1": "Fix out-of-range refresh",
                "b2": "Boot Safe Mode / Low Res",
                "b3": "Verify DisplayPort vs HDMI",
            },
        ],
        "diagram_title": "HDMI Link Negotiation Pipeline & Black Screen Failure Points",
        "diagram_subtitle": "How Hot Plug Detect, EDID capability tables, HDCP keys, and FRL link training cause 'No Signal'",
        "diagram_takeaway": "Separate 48G FRL cable dropouts from wedged EDID/HDCP chips before blaming your GPU or TV.",
        "diagram_steps": [
            {
                "title": "1. HPD 5V Sense",
                "line1": "Source sends 5V on Pin 18",
                "line2": "Display pulls Pin 19 HPD high",
                "metric": "Detects physical plug",
            },
            {
                "title": "2. EDID Read (I2C)",
                "line1": "GPU reads resolution table",
                "line2": "Wedged TV chip = Blank EDID",
                "metric": "Cold AC drain fixes lock",
            },
            {
                "title": "3. TMDS / FRL Train",
                "line1": "Negotiates 18 or 48 Gbps",
                "line2": "Weak cable drops 4K120/HDR",
                "metric": "Needs Certified 48G cable",
            },
            {
                "title": "4. HDCP Auth",
                "line1": "Encrypts DRM video stream",
                "line2": "Bad AVR/splitter kills sync",
                "metric": "Stable lock achieved",
            },
        ],
        "html": r"""
<p class="lead">Nothing spikes blood pressure faster than connecting a freshly built PC, gaming laptop, or PS5 to a monitor or 4K TV only to stare at a floating <strong>"HDMI No Signal"</strong> box—or worse, watching the screen flash black for 3 seconds every ten minutes right in the middle of a boss fight. When your PC fans are spinning normally and the monitor's power LED is glowing, physical port failure is rarely the culprit.</p>

<p>Every HDMI connection must survive a fragile four-stage electrical and cryptographic handshake before a single pixel illuminates. Knowing which stage failed lets you fix black screens in minutes instead of endlessly buying new cables or resetting Windows.</p>

<h2>The 4-Stage HDMI Handshake (And Why Each Stage Fails)</h2>
<ol>
  <li><strong>Hot Plug Detect (HPD, Pin 18 &amp; 19):</strong> Your GPU sends 5V down Pin 18; the monitor replies by pulling Pin 19 high to announce it is awake. Deep-sleep bugs on monitors frequently drop HPD during Windows sleep/wake cycles.</li>
  <li><strong>EDID Read (I&sup2;C DDC Bus):</strong> Your GPU queries the display's <strong>Extended Display Identification Data (EDID)</strong> ROM to learn supported resolutions, refresh rates, and audio formats (helpful when diagnosing downstream <a href="/how-to/how-to-fix-audio-video-sync-delay-bluetooth-tv-soundbar-lip-sync">HDMI eARC audio/lip-sync issues</a> too).</li>
  <li><strong>TMDS / FRL Link Training:</strong> HDMI 2.0 uses TMDS (up to 18 Gbps), while HDMI 2.1 switches to <strong>Fixed Rate Link (FRL)</strong> up to 48 Gbps. If a cable's high-frequency eye diagram degrades, link training fails and your display flashes <em>No Signal</em> or drops randomly.</li>
  <li><strong>HDCP 1.4 / 2.2 / 2.3 Encryption:</strong> Streaming apps and consoles verify DRM keys down the entire chain—including any soundbar or AV receiver sitting in the middle.</li>
</ol>

<figure class="my-6"><img src="/posts/how-to-fix-hdmi-no-signal-black-screen-refresh-rate-edid-handshake-diagram.svg" alt="HDMI link negotiation pipeline diagram showing HPD 5V, EDID read, FRL training, and HDCP verification" width="1200" height="460" /><figcaption>Anatomy of an HDMI blackout: a 60-second AC power drain resets wedged EDID/HDCP microcontrollers, while certified 48 Gbps Ultra High Speed cables cure FRL link-training drops at 4K 120Hz.</figcaption></figure>

<h2>Step 1: Execute a 60-Second Cold EDID &amp; HDCP Drain</h2>
<p>Smart TVs and modern gaming monitors never fully power down when you press the remote's power button—their HDMI logic board stays powered in standby so CEC and wake-on-input keep working. If a static zap or sleep bug wedged the EDID/HDCP chip, turning the TV off/on with the remote does nothing.</p>

<ol>
  <li>Unplug the <strong>monitor or TV AC power cord</strong> from the wall outlet (not just off via remote).</li>
  <li>Unplug the HDMI cable from both ends, and shut down your PC/console.</li>
  <li>Wait a full <strong>60 seconds</strong> (press and hold the monitor's physical power button for 10 seconds to bleed capacitor charge).</li>
  <li>Plug the HDMI cable firmly back into the <strong>same</strong> dedicated HDMI 2.1 port, reconnect wall power to the TV/monitor first, turn the display ON to that exact HDMI input, and <em>then</em> power on the PC/console.</li>
</ol>

<h2>Step 2: Instant Windows GPU Driver &amp; Out-of-Range Recovery</h2>
<p>If your PC boots cleanly through the BIOS/Windows logo and then goes black right at the login screen, Windows saved an unsupported refresh rate (e.g., trying to push 144Hz or 10-bit RGB over a port/cable that only supports 60Hz) or a wedged GPU driver:</p>

<ul>
  <li><strong>1-Second Live Reset:</strong> Press <kbd>Win</kbd> + <kbd>Ctrl</kbd> + <kbd>Shift</kbd> + <kbd>B</kbd>. Windows restarts the GPU display pipeline immediately and re-polls EDID without closing your open work.</li>
  <li><strong>Out-of-Range Resolution Rescue:</strong> If the screen stays black after login, force Windows into Safe Mode / Low-Resolution Video Mode (640&times;480) by holding <kbd>Shift</kbd> while restarting (or interrupting boot 3 times to trigger WinRE &rarr; <strong>Troubleshoot &gt; Advanced options &gt; Startup Settings &gt; Enable low-resolution video</strong>), then drop your refresh rate down to 60Hz inside <strong>Settings &gt; System &gt; Display &gt; Advanced display</strong>.</li>
  <li><strong>Check Output Port Priority:</strong> On desktop PCs with both a motherboard HDMI port and a dedicated NVIDIA/AMD graphics card, always plug the HDMI cable into the <strong>lower horizontal GPU bracket</strong>—motherboard ports are disabled automatically on many CPUs without integrated graphics (or when dGPU-only mode is set in BIOS).</li>
</ul>

<h2>Step 3: Fix 4K 120Hz / 144Hz Flicker &amp; Cable Bandwidth Cliffs</h2>
<p>If your screen works smoothly on the desktop at 60Hz, then drops to black the instant you launch a game at 120Hz, enable HDR, or turn on G-Sync/FreeSync, your HDMI link is hitting a physical bandwidth or TV-port-setting wall:</p>

<table>
  <thead>
    <tr>
      <th>Target Resolution &amp; Color</th>
      <th>Required Bandwidth</th>
      <th>Minimum Cable &amp; Port Spec</th>
      <th>TV Setting That Unlocks Full Speed</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>1080p 60Hz / 1440p 60Hz</strong></td>
      <td>~4.5 – 9 Gbps</td>
      <td>High Speed HDMI (1.4 / 2.0)</td>
      <td>Standard HDMI mode works</td>
    </tr>
    <tr>
      <td><strong>4K 60Hz 10-bit HDR (4:4:4)</strong></td>
      <td>~18 Gbps (TMDS Max)</td>
      <td>Premium High Speed (18 Gbps)</td>
      <td>Enable <strong>HDMI Ultra HD Deep Color</strong> (LG) / <strong>Input Signal Plus</strong> (Samsung) / <strong>Enhanced Format</strong> (Sony)</td>
    </tr>
    <tr>
      <td><strong>4K 120Hz / 144Hz VRR + HDR</strong></td>
      <td>32 – 48 Gbps (FRL)</td>
      <td><strong>Certified Ultra High Speed HDMI 2.1</strong> (with holographic QR label; max 3m passive copper or active fiber AOC for &gt;3m)</td>
      <td>Enable TV <em>Enhanced Format (VRR)</em> or <em>Game Optimizer</em> on an explicit HDMI 2.1 port (many TVs only wire 2 of 4 ports for 48 Gbps!)</td>
    </tr>
  </tbody>
</table>

<p><strong>Crucial TV Menu Trap:</strong> Almost every 4K TV ships with its HDMI ports throttled to legacy HDMI 1.4 compatibility out of the box! Open your TV's External Input settings and turn ON <strong>Input Signal Plus</strong> (Samsung), <strong>HDMI Deep Color</strong> (LG), or <strong>HDMI Signal Format &rarr; Enhanced</strong> (Sony/TCL/Hisense) on the exact port you plugged in—or toggle it OFF temporarily if troubleshooting a stubborn old laptop that chokes on HDMI 2.1 EDID blocks.</p>

<p>Also inspect any <strong>USB-C to HDMI adapter</strong> you use on laptops: cheap dongles convert DisplayPort Alt Mode into HDMI 2.0 (often lacking VRR or failing 4K 120Hz cleanly—read our <a href="/tech/displayport-alt-mode-usb4-thunderbolt-5-bandwidth-explained">DisplayPort Alt Mode &amp; USB4 bandwidth guide</a> and <a href="/tech/hdr10-plus-vs-dolby-vision-metadata-nits-tone-mapping-explained">HDR metadata signaling overview</a>).</p>

<h2>Step 4: Isolate AV Receivers, Soundbars &amp; HDCP Dropouts</h2>
<p>Routing a PS5 or RTX GPU <em>through</em> a 5-year-old soundbar or HDMI matrix switch before reaching your TV injects a second HDCP repeater and caps bandwidth to the weakest link in the chain:</p>

<ol>
  <li>Plug your PC or console <strong>directly into the TV's HDMI 2.1 port</strong>, and run audio back to the soundbar/AVR via the TV's dedicated <strong>HDMI eARC</strong> port instead.</li>
  <li>If a PS5 flashes black only when opening Netflix or Disney+, open PS5 <strong>Settings &gt; System &gt; HDMI</strong> and test toggling <strong>Enable HDCP</strong> (only disable for non-streaming gameplay testing, as Netflix requires HDCP on), or lower <strong>4K Video Transfer Rate</strong> from <em>Automatic</em> to <code>-1</code> or <code>-2</code> to step down chroma subsampling when cables struggle.</li>
  <li>On Windows PCs with multiple monitors where DisplayPort monitors wake up fine while an HDMI TV goes missing, check <strong>NVIDIA Control Panel &gt; Change resolution</strong> and switch Output Color Depth from <strong>12 bpc</strong> down to <strong>10 bpc</strong> or <strong>8 bpc</strong> (no consumer OLED/LCD panel natively displays 12-bit color anyway, and 12 bpc wastes 20% extra cable headroom).</li>
</ol>

<h2>Step 5: Nuclear Fix for Corrupt EDID Overrides on Windows (CRU)</h2>
<p>If Windows persists in pushing a corrupted refresh timing even after swapping cables, download free <strong>Custom Resolution Utility (CRU)</strong>, run <code>reset-all.exe</code> included in the zip folder as Administrator, and run <code>restart64.exe</code>. That purges every cached EDID override registry entry Windows accumulated from past monitors and forces a clean fresh read from your display.</p>

<h2>Step 6: MacBook M-Series, Linux &amp; Multi-Monitor Quirks</h2>
<ul>
  <li><strong>MacBook USB-C to HDMI 2.1 Adapter Caps:</strong> Apple Silicon Macs with built-in HDMI 2.1 (14-inch/16-inch M2 Pro/Max, M3, M4) drive 4K 120Hz/240Hz natively. Older Macs or USB-C-only Air models relying on third-party USB-C-to-HDMI dongles often suffer blank screens upon waking from clamshell sleep because the dongle's DP-to-HDMI converter chip loses link training. Look for adapters using modern VMM7100/PS196 converter firmware, or prefer direct <strong>USB-C to DisplayPort</strong> cables on desktop monitors (zero protocol translation required).</li>
  <li><strong>Early HDMI 2.1 Display/GPU Firmware Bugs:</strong> First-generation HDMI 2.1 monitors, LG/Samsung TVs, and NVIDIA RTX 30/40/50 or AMD RX 7000 GPUs occasionally ship with FRL handshake bugs at 120Hz+ VRR. Check your monitor/TV support page for a USB firmware update and update your GPU's DisplayPort/HDMI firmware tool if provided by NVIDIA/AMD.</li>
  <li><strong>60-Second Rapid Triage Checklist:</strong> 1) Confirm monitor input menu actually matches the physical port (HDMI 1 vs HDMI 2); 2) Test a short (&le;2m) Ultra High Speed cable bypassing all AVRs/switches; 3) Press <kbd>Win</kbd>+<kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>B</kbd>; 4) Pull AC wall power on both display and PC for 60 seconds; 5) Enable TV <em>Deep Color / Input Signal Plus</em>.</li>
</ul>

<h3>Distinguishing VRR Flicker From Full HDMI Blackouts</h3>
<p>If your OLED or VA monitor dims subtly or pulses brightness on loading screens without actually losing signal or showing an <em>"HDMI No Signal"</em> banner, that is <strong>VRR (Variable Refresh Rate) gamma flicker</strong> caused by sharp framerate swings between 30 fps and 120 fps—not an HDMI cable failure. In contrast, a 2-to-4-second total black screen followed by an HDMI input banner in the top corner (e.g., <em>"HDMI 1 &bull; 3840&times;2160 HDR"</em>) is a confirmed <strong>link-training dropout or HDCP renegotiation</strong>. Drop cable length under 3 meters, bypass unpowered HDMI splitters, or test DisplayPort 1.4/2.1 on desktop monitors where possible.</p>

<h3>Linux X11 / Wayland Blind Recovery</h3>
<p>On Linux desktops (Ubuntu, Fedora, SteamOS desktop mode) when an external TV handshake hangs after resume from suspend, switch to a virtual TTY (<kbd>Ctrl</kbd> + <kbd>Alt</kbd> + <kbd>F3</kbd>), log in, and cycle the output via <code>xrandr</code> (X11) or inspect active connectors via <code>drm_info</code> / <code>kscreen-doctor -o</code> (KDE Wayland):</p>
<pre><code>DISPLAY=:0 xrandr --output HDMI-A-1 --off &amp;&amp; sleep 2 &amp;&amp; DISPLAY=:0 xrandr --output HDMI-A-1 --auto</code></pre>
<p>Cycling the output forces the DRM kernel module to re-read EDID cleanly without rebooting your desktop session.</p>
""",
    },
]

if __name__ == "__main__":
    check_svg_limits(posts)
    with open("scripts/planned_routes_80.json", encoding="utf-8") as fp:
        planned_routes = json.load(fp)
    save_batch(posts, valid_new_routes=planned_routes)
