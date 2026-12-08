import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rich_post_helper import save_batch, strip_tags, count_words

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(os.path.join(ROOT, "scripts", "planned_routes_60_howto_apps.json"), encoding="utf-8") as fp:
    PLANNED_ROUTES = json.load(fp)

CATEGORY = {"name": "Apps", "slug": "apps"}
ADITYA = {"name": "Aditya Yogi", "slug": "aditya-yogi"}
DEEPAK = {"name": "Deepak Singh", "slug": "deepak-singh"}


def check_svg_limits(posts):
    errs = []
    for p in posts:
        pid = p["id"]
        if len(p["svg_badge"]) > 22: errs.append(f"{pid} svg_badge: {len(p['svg_badge'])}")
        if len(p["svg_title_1"]) > 38: errs.append(f"{pid} svg_title_1: {len(p['svg_title_1'])}")
        if len(p["svg_title_2"]) > 38: errs.append(f"{pid} svg_title_2: {len(p['svg_title_2'])}")
        if len(p["svg_sub_1"]) > 78: errs.append(f"{pid} svg_sub_1: {len(p['svg_sub_1'])}")
        if len(p["svg_sub_2"]) > 78: errs.append(f"{pid} svg_sub_2: {len(p['svg_sub_2'])}")
        assert len(p["svg_cards"]) == 3
        for idx, c in enumerate(p["svg_cards"]):
            if len(c["title"]) > 18: errs.append(f"{pid} card {idx} title '{c['title']}': {len(c['title'])}")
            if len(c["sub"]) > 24: errs.append(f"{pid} card {idx} sub '{c['sub']}': {len(c['sub'])}")
            for bk in ("b1", "b2", "b3"):
                if len(c[bk]) > 32: errs.append(f"{pid} card {idx} {bk} '{c[bk]}': {len(c[bk])}")
        if len(p["diagram_title"]) > 65: errs.append(f"{pid} diagram_title: {len(p['diagram_title'])}")
        if len(p["diagram_subtitle"]) > 95: errs.append(f"{pid} diagram_subtitle: {len(p['diagram_subtitle'])}")
        if len(p["diagram_takeaway"]) > 95: errs.append(f"{pid} diagram_takeaway: {len(p['diagram_takeaway'])}")
        assert len(p["diagram_steps"]) == 4
        for idx, s in enumerate(p["diagram_steps"]):
            if len(s["title"]) > 20: errs.append(f"{pid} step {idx} title '{s['title']}': {len(s['title'])}")
            if len(s["line1"]) > 29: errs.append(f"{pid} step {idx} line1 '{s['line1']}': {len(s['line1'])}")
            if len(s["line2"]) > 29: errs.append(f"{pid} step {idx} line2 '{s['line2']}': {len(s['line2'])}")
            if len(s["metric"]) > 25: errs.append(f"{pid} step {idx} metric '{s['metric']}': {len(s['metric'])}")
    if errs:
        print("SVG ERRORS:\n" + "\n".join(errs))
    return errs


def check_meta_and_word_counts(posts):
    errs = []
    for p in posts:
        pid = p["id"]
        if '"' in p["title"]: errs.append(f"{pid} title contains double quotes")
        if '"' in p["metaTitle"]: errs.append(f"{pid} metaTitle contains double quotes")
        if '"' in p["metaDescription"]: errs.append(f"{pid} metaDescription contains double quotes")
        if not (50 <= len(p["metaTitle"]) <= 68): errs.append(f"{pid} metaTitle len {len(p['metaTitle'])} out of 50-68")
        if not (145 <= len(p["metaDescription"]) <= 160): errs.append(f"{pid} metaDescription len {len(p['metaDescription'])} out of 145-160")
        desc_w = len(strip_tags(p["description"]).split())
        exc_w = len(strip_tags(p["excerpt"]).split())
        m_first_p = re.search(r"<p[^>]*>([\s\S]*?)</p>", p["html"])
        first_p_w = len(strip_tags(m_first_p.group(1)).split()) if m_first_p else 0
        total_w = count_words(p["html"])
        print(f"Pre-check #{pid}: desc={desc_w}w, excerpt={exc_w}w, first_p={first_p_w}w, total={total_w}w, metaTitle={len(p['metaTitle'])}c, metaDesc={len(p['metaDescription'])}c")
        if not (90 <= desc_w <= 105): errs.append(f"{pid} description words {desc_w} out of 90-105")
        if not (90 <= exc_w <= 105): errs.append(f"{pid} excerpt words {exc_w} out of 90-105")
        if not (90 <= first_p_w <= 115): errs.append(f"{pid} first <p> words {first_p_w} out of 90-115")
        if total_w < 1660: errs.append(f"{pid} total html words {total_w} < 1660")
    if errs:
        print("META/WORD ERRORS:\n" + "\n".join(errs))
    return errs


POSTS = [
    {
        "id": 657,
        "slug": "best-open-source-sms-dialer-contacts-apps-fossify-phone-messages",
        "title": "Best Open-Source SMS, Dialer & Contacts Apps for Android: Fossify Suite vs QUIK SMS vs Emerald Dialer (2026)",
        "metaTitle": "Best Open-Source SMS, Dialer & Contacts Apps: Fossify vs QUIK",
        "metaDescription": "Replace telemetry-heavy stock dialers and RCS-locked SMS clients. Compare Fossify Phone, Messages, Contacts, QUIK SMS, and Emerald Dialer with VCF backup steps.",
        "metaKeywords": "open source sms app android, fossify phone messages contacts, quik sms qksms fork, emerald dialer android, replace google messages rcs, offline vcf contacts backup, android default dialer role, local sms spam blocking",
        "description": "Replace carrier bloatware dialers, ad-laden caller ID apps, and RCS-locked Google Messages with lightweight open-source Android communication tools. This hands-on guide compares Fossify Phone, Fossify Messages, Fossify Contacts, QUIK SMS (the active QKSMS fork), and Emerald Dialer across zero-internet permission audits, dual-SIM slot routing, offline VCF address book exports without Google Contacts cloud sync, local regex and blocklist spam filtering, and Android Default Role Manager behavior. Includes ADB commands to deregister RCS cleanly before switching, MMS APN fallback rules, and backup verification steps so you never miss OTP texts or dual-SIM calls.",
        "excerpt": "Stock Android dialers and Google Messages increasingly bundle cloud caller-ID telemetry, Gemini prompts, and proprietary RCS Jibe endpoints that complicate phone migrations. Switching to audited open-source tools puts call logs, SMS threads, and your address book back under local storage control. We compare Fossify Phone, Fossify Messages, Fossify Contacts, QUIK SMS, and Emerald Dialer across dual-SIM selection, offline VCF exports, local spam blocklists, and MMS/RCS fallback caveats. You also get exact Default Role Manager settings and ADB inspection checks so replacing OEM communication apps stays reliable for banking OTPs, dual-SIM routing, and offline backups.",
        "publishedAt": "2026-12-08T04:45:00.000Z",
        "updatedAt": "2026-12-08T04:45:00.000Z",
        "category": CATEGORY,
        "tags": ["Fossify", "QUIK SMS", "Emerald Dialer", "Android Privacy", "Open Source", "SMS"],
        "author": ADITYA,
        "altImage": "Four-stage open-source Android telephony migration pipeline covering RCS deregistration, VCF local contacts export, Default Role assignment, and local blocklist filtering",
        "svg_badge": "PRIVACY TELEPHONY",
        "svg_title_1": "Open-Source Dialer, SMS",
        "svg_title_2": "& Contacts Apps for Android",
        "svg_sub_1": "Compare Fossify Phone, Messages, Contacts, QUIK SMS, and Emerald Dialer",
        "svg_sub_2": "across dual-SIM routing, offline VCF backups, and zero-tracker permissions.",
        "svg_cards": [
            {
                "title": "Fossify Suite",
                "sub": "Phone, SMS & Contacts",
                "b1": "Zero INTERNET permission",
                "b2": "Offline .vcf & local blocklist",
                "b3": "Material You & dual-SIM slots",
            },
            {
                "title": "QUIK SMS",
                "sub": "Active QKSMS Fork",
                "b1": "Scheduled texts & backup JSON",
                "b2": "Delayed send & quick reply",
                "b3": "Custom per-thread alerts",
            },
            {
                "title": "Emerald Dialer",
                "sub": "Lightweight T9 Dialer",
                "b1": "Minimal APK under 2 MB",
                "b2": "Fast T9 contact lookup",
                "b3": "Zero ads or cloud lookup",
            },
        ],
        "diagram_title": "Migrating to Open-Source Android Dialer, SMS & Contacts",
        "diagram_subtitle": "Safe sequence to avoid RCS message blackholing, lost contacts, and broken dual-SIM routing",
        "diagram_steps": [
            {
                "title": "1. RCS & Contacts",
                "line1": "Disable RCS chats first,",
                "line2": "export local .vcf card",
                "metric": "Zero Missing Texts",
            },
            {
                "title": "2. Role Assignment",
                "line1": "Set Default Phone & SMS",
                "line2": "in Android Role Manager",
                "metric": "OTP & Call Routing OK",
            },
            {
                "title": "3. Dual-SIM & MMS",
                "line1": "Bind SIM1/SIM2 defaults,",
                "line2": "verify carrier MMS APN",
                "metric": "Clean Dual-SIM Split",
            },
            {
                "title": "4. Local Filtering",
                "line1": "Import prefix blocklists,",
                "line2": "schedule local backups",
                "metric": "Zero Cloud Telemetry",
            },
        ],
        "diagram_takeaway": "Disable RCS in Google Messages before changing default SMS apps or incoming texts may stall.",
        "faq": [
            {
                "title": "Will switching from Google Messages to Fossify Messages or QUIK SMS break incoming texts?",
                "description": "Standard SMS and MMS continue working immediately, but RCS chats will fail silently if your number stays registered on Google Jibe servers. Open Google Messages, go to Settings > RCS chats, toggle RCS chats off, wait 10 minutes for carrier/Jibe deregistration, and only then assign Fossify Messages or QUIK SMS as your default SMS app."
            },
            {
                "title": "Can Fossify Contacts store contacts locally without syncing to a Google Account?",
                "description": "Yes. Inside Fossify Contacts, tap Settings > Show private contacts or create entries explicitly under the Phone-only (local SQLite) storage source instead of your Google Account. You can export the entire address book to an offline .vcf (vCard 3.0/4.0) file anytime and move it via USB or Syncthing."
            },
            {
                "title": "Why does Fossify Phone not have built-in cloud spam caller ID like Truecaller?",
                "description": "Fossify Phone intentionally omits the android.permission.INTERNET manifest flag so it physically cannot upload your incoming call metadata or contacts to remote servers. Instead, spam blocking relies on local exact-number and wildcard prefix blocklists, or pairing with an offline local database tool like Yet Another Call Blocker."
            },
            {
                "title": "What is the difference between QKSMS and QUIK SMS?",
                "description": "The original QKSMS repository stopped receiving active maintenance after 2021 and struggled with newer Android 13–15 scoped storage and notification permissions. QUIK SMS is an actively maintained community fork that targets modern Android SDKs, restores reliable MMS handling, adds backup/restore improvements, and keeps the GPLv3 open-source license."
            },
            {
                "title": "Can I use Fossify Messages with dual-SIM phones for work and personal numbers?",
                "description": "Yes. Both Fossify Phone and Fossify Messages read Android's SubscriptionManager APIs, displaying a SIM1/SIM2 switcher directly inside the compose bar and dial pad. You can also bind a default SIM per contact or choose Ask every time in Android Settings > Network & internet > SIMs."
            }
        ],
        "html": r"""
<p class="lead">OEM dialers, carrier messaging clients, and Google Messages bundle far more background machinery than plain calling and texting require—ranging from cloud caller-ID lookups and promotional RCS ads to Gemini reply suggestions and contact graph uploads. Replacing them with audited open-source Android apps restores local control over your call history, SMS inbox, and address book without ads or hidden telemetry. In this technical comparison, we evaluate <strong>Fossify Phone</strong>, <strong>Fossify Messages</strong>, <strong>Fossify Contacts</strong>, <strong>QUIK SMS</strong>, and <strong>Emerald Dialer</strong> across zero-internet permission profiles, dual-SIM routing, offline VCF exports, local spam filtering, and critical RCS deregistration caveats.</p>

<h2>1. Why Stock Dialers &amp; Google Messages Create Privacy and Lock-In Risks</h2>
<p>Most users assume the Phone and Messages icons preinstalled on a smartphone are passive utilities. On modern Android builds—especially Xiaomi HyperOS, Realme UI, Samsung One UI, and Pixel stock ROMs—those apps sit at the intersection of sensitive metadata: every incoming OTP, bank alert, call duration, and contact relationship.</p>
<ul>
  <li><strong>Cloud Caller-ID &amp; Directory Harvesting:</strong> Many OEM dialers integrate third-party lookup APIs (such as Hiya or regional directories) that transmit incoming phone numbers in real time to label unknown callers. Meanwhile, popular Play Store replacements often upload entire contact lists, a pattern explored in our guide on <a href="/how-to/how-to-unlist-number-from-truecaller-permanently-2026">removing your number from Truecaller directories</a>.</li>
  <li><strong>Google Messages RCS Coupling:</strong> Google Messages routes Rich Communication Services through Google Jibe servers rather than plain SS7/IMS SMS gateways. If you uninstall or switch away from Google Messages without turning RCS off first, contacts messaging you from RCS-enabled phones may see delivered-to-server receipts while your new SMS app receives nothing.</li>
  <li><strong>Promotional RCS &amp; Carrier Spam Surfaces:</strong> Businesses increasingly abuse verified RCS sender IDs to push rich-card promotions directly into your inbox, prompting users to seek <a href="/how-to/how-to-stop-rcs-spam-promotional-flash-sms-messages-android-india">ways to block RCS promotional spam and flash SMS popups</a>.</li>
  <li><strong>Google Contacts Silent Sync:</strong> By default, Android saves newly created numbers into your primary Google Account rather than the device's local SQLite contact provider, mirroring personal relationships to cloud servers automatically.</li>
</ul>

<figure class="my-6 diagram-figure">
  <img src="/posts/best-open-source-sms-dialer-contacts-apps-fossify-phone-messages-diagram.svg" alt="Four-stage open-source Android telephony migration pipeline covering RCS deregistration, VCF local contacts export, Default Role assignment, and local blocklist filtering" width="1200" height="460" />
  <figcaption>Recommended four-stage migration from stock Google/OEM communication apps to Fossify and QUIK SMS without losing RCS threads or dual-SIM defaults.</figcaption>
</figure>

<h2>2. Fossify Phone, Fossify Contacts &amp; Fossify Messages: The Zero-Internet Stack</h2>
<p>Born as the community-maintained continuation of the Simple Mobile Tools suite after its acquisition by an ad-tech company, the <strong>Fossify</strong> suite offers clean Kotlin/Material You apps released under GPLv3 on F-Droid, GitHub, and Obtainium. Most importantly, Fossify Phone, Fossify Contacts, and Fossify Messages omit the <code>android.permission.INTERNET</code> permission completely from their manifests.</p>

<h3>Fossify Phone: Dialer, Call History &amp; Local Blocking</h3>
<p>Fossify Phone provides fast T9 dialing, configurable dialpad haptic feedback, speed-dial slots, and call-log grouping without ever touching a network socket. Dual-SIM devices get explicit SIM 1 / SIM 2 call buttons or an on-tap picker, plus per-contact SIM preference support when paired with Fossify Contacts.</p>
<p>Its built-in blocker handles exact numbers, hidden/private numbers, and prefix patterns (for example, blocking entire telemarketing ranges like <code>+91140*</code>), rejecting calls silently before the ringtone fires. Note that on Android 10+, call screening relies on Android's <code>CallScreeningService</code> role rather than legacy broadcast interception, so make sure Fossify Phone is granted both the Default Phone app and Default Caller ID &amp; Spam app roles if you want unified call rejection.</p>

<h3>Fossify Contacts: Device-Local Storage &amp; Clean VCF Backups</h3>
<p>Fossify Contacts reads Android's system <code>ContactsContract</code> database while also offering an isolated <strong>Phone storage (not visible to other apps)</strong> option inside <strong>Settings &gt; Show private contacts</strong>. That split is crucial: apps like WhatsApp or Telegram request <code>READ_CONTACTS</code> to upload your entire address book, whereas contacts stored in Fossify's private database remain invisible to third-party social apps while still working inside Fossify Phone and Fossify Messages.</p>
<p>For backups, tap the three-dot menu &gt; <strong>Export contacts to a .vcf file</strong>. Standard vCard 3.0/4.0 files preserve multiple phone numbers, emails, birthdays, and notes cleanly, letting you pair local backups with <a href="/apps/best-private-calendar-contacts-sync-apps-etebase-proton-calendar-tuta">self-hosted CardDAV or EteSync tools</a> instead of Google cloud sync.</p>

<h3>Fossify Messages: Fast SMS/MMS Without RCS Complexity</h3>
<p>Fossify Messages focuses strictly on carrier SMS and MMS. It supports dual-SIM thread switching, scheduled messages, pinned conversations, archive folders, keyword-based SMS blocking, and plain JSON message backups. Because it implements zero RCS stack, it never stalls on carrier verification loops—a common headache covered in our guide on <a href="/how-to/how-to-fix-android-rcs-stuck-setting-up-verifying-number">fixing Google Messages RCS stuck on verifying number</a>—and never renders ad-filled promotional RCS carousels.</p>

<h2>3. QUIK SMS: The Active QKSMS Fork for Power Texting</h2>
<p>While Fossify Messages keeps the feature set lean, <strong>QUIK SMS</strong> (forked from the beloved but stalled QKSMS codebase) targets users who live inside SMS all day and want granular customization without trackers. Like Fossify, QUIK SMS is open-source (GPLv3), available on F-Droid, and includes zero analytics SDKs.</p>
<ul>
  <li><strong>Delayed Sending Window:</strong> Configure a 3-to-5 second cancellation buffer after hitting Send—ideal for catching typos or selecting the wrong SIM card on dual-SIM handsets before the SMS hits the modem.</li>
  <li><strong>Per-Contact Themes, Ringtones &amp; Notification Overrides:</strong> Assign distinct accent colors and vibration patterns to banking alerts, family threads, or on-call pager SMS gateways.</li>
  <li><strong>Scheduled Messages &amp; Quick-Reply Popups:</strong> Compose replies directly from the notification shade or floating reply dialog without losing focus in your current app.</li>
  <li><strong>Better MMS Group Threading:</strong> QUIK SMS includes refined carrier MMSC user-agent handling and automatic image compression presets (300 KB, 600 KB, 1 MB) so group MMS photos do not bounce on strict MVNO gateways.</li>
</ul>
<p>Compared to Fossify Messages, QUIK SMS offers richer thread styling and delayed-send ergonomics, while Fossify wins on tight integration with Fossify Contacts' private local database and uniform Material You UI across Phone, Contacts, and Calendar.</p>

<h2>4. Emerald Dialer: Ultra-Minimalist T9 Calling Under 2 MB</h2>
<p>If even Fossify Phone feels heavier than you need on an older LineageOS handset, e-ink phone, or de-Googled work profile, <strong>Emerald Dialer</strong> is one of the smallest open-source dialers on F-Droid. Written in clean Java/Android SDK primitives without Jetpack Compose bloat, the APK weighs under 2 MB and cold-launches almost instantaneously.</p>
<p>Emerald Dialer keeps things deliberately focused: a snappy T9 search bar over your system contacts, recent call logs, and basic SIM selection. Its trade-off is feature depth—it lacks Fossify Phone's wildcard prefix blocker, private hidden contact integration, and in-call screen customization. Pair Emerald Dialer with Android's built-in carrier blocking or a dedicated standalone blocker if you receive heavy spam volume.</p>

<h2>5. Feature &amp; Permission Comparison Table</h2>
<table>
  <thead>
    <tr>
      <th>App</th>
      <th>Primary Role</th>
      <th>Internet Permission</th>
      <th>Dual-SIM Control</th>
      <th>Backup Format</th>
      <th>Key Caveat</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Fossify Phone</strong></td>
      <td>Dialer &amp; Call Log</td>
      <td>None (Zero network)</td>
      <td>SIM1/SIM2 buttons &amp; per-contact</td>
      <td>Settings JSON + blocked CSV</td>
      <td>No cloud caller-ID lookup; local lists only</td>
    </tr>
    <tr>
      <td><strong>Fossify Messages</strong></td>
      <td>SMS / MMS Client</td>
      <td>None (MMS via system)</td>
      <td>Per-thread &amp; compose switcher</td>
      <td>Local JSON export/import</td>
      <td>SMS/MMS only; no RCS or Signal-style E2EE</td>
    </tr>
    <tr>
      <td><strong>Fossify Contacts</strong></td>
      <td>Address Book</td>
      <td>None (Zero network)</td>
      <td>Stores SIM preference field</td>
      <td>Standard <code>.vcf</code> (vCard)</td>
      <td>Private contacts hidden from WhatsApp/Signal</td>
    </tr>
    <tr>
      <td><strong>QUIK SMS</strong></td>
      <td>Power SMS / MMS</td>
      <td>None (MMS via system)</td>
      <td>Compose SIM toggle + thread tag</td>
      <td>JSON backup file</td>
      <td>Uses standard Android Contacts provider only</td>
    </tr>
    <tr>
      <td><strong>Emerald Dialer</strong></td>
      <td>Minimal T9 Dialer</td>
      <td>None (Zero network)</td>
      <td>Uses system SIM prompt</td>
      <td>Relies on system call log</td>
      <td>No built-in wildcard spam blocker</td>
    </tr>
  </tbody>
</table>

<h2>6. Critical Step Before Switching: Deregister RCS &amp; Audit Android Roles</h2>
<p>Do not uninstall or freeze Google Messages before completing the RCS handoff. If you swap default SMS apps while RCS remains active on Google's Jibe backend, senders using Google Messages will continue attempting encrypted/RCS delivery instead of falling back to plain SMS—causing missed texts for days.</p>

<h3>Step-by-Step Safe Cutover Workflow</h3>
<ol>
  <li><strong>Turn Off RCS Chats Inside Google Messages:</strong> Open Google Messages &gt; tap your profile icon &gt; <strong>Messages settings &gt; RCS chats</strong> &gt; toggle <strong>Turn on RCS chats</strong> OFF. Wait 5–10 minutes on mobile data or Wi-Fi so the deregistration packet completes. (If you already wiped the old phone, use Google's web deregistration form.)</li>
  <li><strong>Export Existing Contacts to Offline VCF:</strong> Before disabling Google Contacts sync, open Contacts &gt; <strong>Fix &amp; manage &gt; Export to file</strong> to save a master <code>contacts.vcf</code> file, then import it into Fossify Contacts under Device/Private storage.</li>
  <li><strong>Assign Default Roles Cleanly:</strong> Navigate to <strong>Settings &gt; Apps &gt; Default apps</strong> (Android Role Manager). Set <strong>Phone app</strong> to Fossify Phone (or Emerald Dialer) and <strong>SMS app</strong> to Fossify Messages (or QUIK SMS).</li>
  <li><strong>Verify Role Bindings &amp; Permissions via ADB (Optional Power Check):</strong> Confirm no hidden carrier package still holds default telephony roles or unwanted background permissions:</li>
</ol>

<pre><code># Verify active Default Phone and Default SMS role holders via ADB
adb shell cmd role get-role-holders android.app.role.DIALER
adb shell cmd role get-role-holders android.app.role.SMS

# Verify Fossify Phone &amp; Contacts have zero granted network/location runtime noise
adb shell dumpsys package org.fossify.phone | findstr /I "permission"
adb shell dumpsys package org.fossify.messages | findstr /I "permission"</code></pre>

<div class="callout">
  <strong>MMS &amp; Dual-SIM Data Caveat:</strong> Unlike OTT chat apps such as <a href="/apps/best-encrypted-messaging-apps-signal-vs-session-vs-simplex">Signal or SimpleX</a>, carrier MMS photo messages require an active cellular data session and a valid MMSC URL inside your carrier APN profile. On dual-SIM phones where SIM 1 handles mobile data and SIM 2 receives an MMS, enable <strong>Mobile data during calls / Auto data switching</strong> or <strong>MMS messages &gt; Send/receive when mobile data is off</strong> in your SIM settings if your carrier supports temporary MMS APN fallback.
</div>

<h2>7. Local Spam Blocking Without Uploading Your Call Graph</h2>
<p>Giving up Truecaller or Google's spam filter does not mean surrendering to robocalls. Combine three local-first layers:</p>
<ul>
  <li><strong>Carrier Network DND:</strong> Register your SIM on your telecom provider's Do Not Disturb registry (such as India's TRAI 1909 DND categories) so telemarketers are blocked at the MSC/IMS switch before packets reach your phone.</li>
  <li><strong>Wildcard Prefix Rules in Fossify Phone:</strong> Open Fossify Phone &gt; <strong>Settings &gt; Manage blocked numbers &gt; Add</strong> and enter known telemarketing prefixes using trailing asterisks (for example <code>+91140*</code> or regional VoIP ranges) plus toggle <strong>Block calls from hidden numbers</strong>.</li>
  <li><strong>Keyword Rules in Fossify Messages / QUIK SMS:</strong> Block repetitive loan, casino, and promotional SMS headers by exact alphanumeric sender ID (such as <code>AD-LOANXX</code>) without touching genuine 6-digit bank OTPs.</li>
</ul>

<h2>8. Which Open-Source Stack Should You Install?</h2>
<ul>
  <li><strong>Install the Full Fossify Trio (Phone + Messages + Contacts)</strong> if you want a cohesive, zero-internet-permission Material You suite with private local contacts, offline <code>.vcf</code> exports, and wildcard prefix call blocking.</li>
  <li><strong>Pair Fossify Phone + Fossify Contacts with QUIK SMS</strong> if you rely heavily on SMS/MMS daily and want delayed sending, floating quick replies, and custom per-contact alert rules.</li>
  <li><strong>Choose Emerald Dialer</strong> if you run a minimalist de-Googled device or older hardware and want a sub-2 MB T9 dialer that stays completely out of your way.</li>
</ul>
""",
    },
    {
        "id": 658,
        "slug": "best-android-stopwatch-pomodoro-interval-timer-apps-no-ads",
        "title": "Best Ad-Free Android Stopwatch, Pomodoro & Interval Timer Apps: Goodtime vs OpenHIIT vs Fossify Clock vs Multi Timer (2026)",
        "metaTitle": "Ad-Free Android Pomodoro & Interval Timers: Goodtime vs OpenHIIT",
        "metaDescription": "Stop Android timers from pausing under Doze or blasting full-screen ads. Compare Goodtime, OpenHIIT, Fossify Clock, and Multi Timer with Exact Alarm setup.",
        "metaKeywords": "ad free pomodoro timer android, goodtime productivity timer, openhiit tabata emom app, fossify clock android, multi timer foss android, schedule exact alarm android, android doze timer delayed, dnd auto toggle pomodoro",
        "description": "Free Play Store stopwatch, Pomodoro, and HIIT interval apps frequently inject full-screen video ads between workout sets, burn battery with sloppy foreground wake-locks, or miss alarms completely when Android Doze throttles background jobs. This technical guide compares Goodtime Productivity Timer, OpenHIIT, Fossify Clock, and Multi Timer FOSS across exact alarm reliability, Do Not Disturb automation, Tabata and EMOM audio cues, and zero-tracker builds. We also explain Android 14 and 15 SCHEDULE_EXACT_ALARM restrictions, OEM battery optimization exemptions, and ADB checks so your study blocks and workout intervals ring precisely on the second.",
        "excerpt": "Nothing ruins a deep-work Pomodoro sprint or high-intensity Tabata round faster than an ad-supported timer app blasting video popups or silently failing to ring because Android Doze froze its background service. Choosing audited open-source, ad-free timers eliminates tracker SDKs while giving you deterministic alarm scheduling. We compare Goodtime Productivity Timer, OpenHIIT, Fossify Clock, and Multi Timer FOSS across wake-lock efficiency, automatic DND toggling, custom Tabata and EMOM interval sound cues, and multi-timer layouts. You will also learn how Android's SCHEDULE_EXACT_ALARM permission and OEM battery exemptions keep timers accurate down to the second.",
        "publishedAt": "2026-12-08T04:35:00.000Z",
        "updatedAt": "2026-12-08T04:35:00.000Z",
        "category": CATEGORY,
        "tags": ["Goodtime", "OpenHIIT", "Fossify Clock", "Pomodoro", "HIIT Timer", "Android"],
        "author": ADITYA,
        "altImage": "Four-stage reliable Android timer architecture showing SCHEDULE_EXACT_ALARM permissions, battery exemption, DND automation, and zero-ad foreground execution",
        "svg_badge": "ZERO-AD TIMERS",
        "svg_title_1": "Ad-Free Android Pomodoro,",
        "svg_title_2": "Stopwatch & Interval Timers",
        "svg_sub_1": "Compare Goodtime, OpenHIIT, Fossify Clock, and Multi Timer FOSS across",
        "svg_sub_2": "Exact Alarm permissions, DND toggles, Tabata/EMOM cues, and Doze immunity.",
        "svg_cards": [
            {
                "title": "Goodtime Timer",
                "sub": "Pomodoro + DND Toggle",
                "b1": "Auto Do Not Disturb per sprint",
                "b2": "Minimalist OLED dark layout",
                "b3": "CSV session stats & AMOLED",
            },
            {
                "title": "OpenHIIT",
                "sub": "Tabata & EMOM Intervals",
                "b1": "Custom work/rest beep cues",
                "b2": "No ads between workout sets",
                "b3": "Zero network or analytics",
            },
            {
                "title": "Fossify & Multi",
                "sub": "Clock + Parallel Timers",
                "b1": "Stopwatch laps & alarm clock",
                "b2": "Multiple simultaneous timers",
                "b3": "Reliable Exact Alarm APIs",
            },
        ],
        "diagram_title": "Eliminating Android Doze Delay in Pomodoro & Interval Timers",
        "diagram_subtitle": "How Exact Alarm APIs, DND Policy access, and battery exemptions prevent missed timer alerts",
        "diagram_steps": [
            {
                "title": "1. Exact Alarms",
                "line1": "Grant Alarms & reminders",
                "line2": "(SCHEDULE_EXACT_ALARM)",
                "metric": "Zero 5-Min Doze Drift",
            },
            {
                "title": "2. Power Policy",
                "line1": "Set Unrestricted battery",
                "line2": "to bypass OEM task killers",
                "metric": "MIUI/OneUI Safe",
            },
            {
                "title": "3. Focus & Audio",
                "line1": "Enable DND policy toggle",
                "line2": "and choose alarm stream",
                "metric": "Rings Over Silent Mode",
            },
            {
                "title": "4. Clean Execution",
                "line1": "Use Foreground Service",
                "line2": "not full-screen wake-lock",
                "metric": "Minimal Battery Drain",
            },
        ],
        "diagram_takeaway": "Grant SCHEDULE_EXACT_ALARM plus Unrestricted battery mode so Doze never delays timer bells.",
        "faq": [
            {
                "title": "Why do Android Pomodoro and workout timers sometimes ring 2 to 5 minutes late?",
                "description": "Modern Android puts the CPU into deep Doze maintenance windows when the screen turns off. Timer apps that rely on inexact alarms or standard WorkManager jobs get deferred until the next maintenance window unless they hold SCHEDULE_EXACT_ALARM or USE_EXACT_ALARM privileges and run an active foreground service notification."
            },
            {
                "title": "Does Goodtime Productivity Timer automatically enable Do Not Disturb?",
                "description": "Yes. Once you grant Goodtime Notification Policy access in Android Settings > Apps > Special app access > Do Not Disturb access, it automatically silences incoming pings during each 25-minute focus block and restores your previous ringer state when the break begins."
            },
            {
                "title": "Which open-source Android timer works best for Tabata, EMOM, and HIIT circuits?",
                "description": "OpenHIIT is purpose-built for interval training. It lets you chain warm-up, work, rest, and cooldown phases with distinct countdown audio tones that duck background music smoothly instead of pausing your Spotify or AntennaPod workout playlist."
            },
            {
                "title": "What is the difference between Fossify Clock and Multi Timer FOSS?",
                "description": "Fossify Clock is a full stock Clock replacement offering world clocks, morning alarms, stopwatch with lap splits, and a standard single/list countdown timer. Multi Timer FOSS specializes in running and labeling multiple parallel timers simultaneously on one grid—ideal for cooking, lab benchmarks, or board games."
            },
            {
                "title": "How do I prevent Xiaomi, Realme, or Samsung from killing my timer mid-session?",
                "description": "On aggressive OEM skins, open App info > Battery usage and switch from Optimized to Unrestricted. On Xiaomi HyperOS or Realme UI, also enable Autostart and lock the timer app in the Recents switcher so the system memory killer does not purge its foreground service."
            }
        ],
        "html": r"""
<p class="lead">Open the Google Play Store for a simple Pomodoro timer, HIIT interval app, or kitchen stopwatch, and the top results are bloated with ad SDKs, subscription paywalls, and background location trackers—some even playing 30-second video ads right between workout sets. Worse, poorly coded timers either drain your battery with permanent screen-on wake-locks or silently miss bells because Android Doze throttles their background threads. In this guide, we compare four ad-free, open-source Android timers—<strong>Goodtime Productivity Timer</strong>, <strong>OpenHIIT</strong>, <strong>Fossify Clock</strong>, and <strong>Multi Timer</strong>—and show how to configure Exact Alarm permissions and DND automation so every bell fires on the second.</p>

<h2>1. Why Android Timer Apps Fail (or Drain Battery) Under Doze</h2>
<p>Writing a countdown clock on Android looks trivial until the user locks the screen. Once the display powers down, Android's power-management daemon transitions the device through Light Doze and Deep Doze states, suspending standard timers, Java <code>Handler</code> loops, and network syncs to preserve standby battery. Understanding how apps work around this explains why some timers stay rock-solid while others ruin your intervals:</p>
<ul>
  <li><strong>Sloppy <code>PARTIAL_WAKE_LOCK</code> Abuse:</strong> Cheap ad-supported timers simply pin the CPU awake continuously until the countdown hits zero. That keeps timers accurate, but leaves your Snapdragon or Tensor SoC burning unnecessary milliwatts in your pocket during a 50-minute study block.</li>
  <li><strong>Inexact Background Alarms:</strong> On Android 12+, Google restricted <code>SCHEDULE_EXACT_ALARM</code>. Apps using standard <code>AlarmManager.set()</code> without exact alarm scheduling get batched into Doze maintenance windows—meaning your 25-minute Pomodoro bell can ring 4 minutes late, just like the delayed push alerts detailed in our guide to <a href="/how-to/how-to-fix-android-notifications-delayed-until-unlocking-doze-fcm-fix">fixing Android notifications delayed by Doze</a>.</li>
  <li><strong>Clean Architecture (Exact Alarms + Foreground Service):</strong> Well-engineered open-source timers register an exact RTC wake-up interrupt via <code>AlarmManager.setExactAndAllowWhileIdle()</code> (or <code>setAlarmClock()</code>) paired with a lightweight ongoing foreground notification when active, letting the CPU sleep safely between intervals while guaranteeing sub-second alert accuracy.</li>
</ul>

<figure class="my-6 diagram-figure">
  <img src="/posts/best-android-stopwatch-pomodoro-interval-timer-apps-no-ads-diagram.svg" alt="Four-stage reliable Android timer architecture showing SCHEDULE_EXACT_ALARM permissions, battery exemption, DND automation, and zero-ad foreground execution" width="1200" height="460" />
  <figcaption>How to keep open-source Android timers accurate to the second: Exact Alarm scheduling, OEM battery exemptions, Notification Policy DND hooks, and clean audio stream routing.</figcaption>
</figure>

<h2>2. Goodtime Productivity Timer: Focused Pomodoro With Auto-DND</h2>
<p><strong>Goodtime</strong> is a minimalist, open-source Pomodoro and deep-work timer designed specifically to eliminate visual clutter. Instead of gamified trees, streak guilts, or cloud accounts, Goodtime opens directly to a crisp numeric countdown on an OLED-black canvas.</p>
<ul>
  <li><strong>Automatic Do Not Disturb Switching:</strong> Grant Goodtime Notification Policy access once, and every time you start a focus block, Android enters DND automatically—suppressing chat banners and vibration noise—then restores normal notifications as soon as the break starts.</li>
  <li><strong>AMOLED Burn-In Protection &amp; Gesture Controls:</strong> Goodtime slowly shifts timer digits slightly to protect OLED panels if you keep your phone propped on a desk stand, and supports simple tap/swipe gestures to pause, add +1 minute, or skip breaks.</li>
  <li><strong>Session Statistics &amp; CSV Export:</strong> Track completed focus sessions per custom label (e.g., Coding, Reading, Exam Prep) locally on-device with clean CSV export, making it a lightweight mobile companion to desktop trackers covered in our <a href="/apps/best-cross-platform-pomodoro-time-tracking-apps-super-productivity-activitywatch">open-source Pomodoro and deep-work desktop apps</a> guide.</li>
  <li><strong>Note on Editions:</strong> The core F-Droid / FOSS build (<em>Goodtime</em>) is completely free and ad-free. A newer Play Store rewrite (<em>Goodtime 2</em>) adds optional paid themes while keeping the core timer ad-free—stick to the F-Droid or GitHub release if you want pure FOSS packaging.</li>
</ul>

<h2>3. OpenHIIT: Clean Tabata, EMOM &amp; Custom Workout Intervals</h2>
<p>Pomodoro apps break down the moment you try to use them in a gym: you do not want to unlock your phone every 40 seconds to restart a rest timer. <strong>OpenHIIT</strong> solves this cleanly for Tabata, EMOM (Every Minute on the Minute), kettlebell circuits, and stretch routines without a single ad banner or fitness-cloud login.</p>
<ul>
  <li><strong>Multi-Phase Interval Builder:</strong> Define independent durations and round counts for Warm-up, Work, Rest, and Cooldown phases, saved as reusable workout presets stored locally on your phone.</li>
  <li><strong>Audio Ducking Instead of Music Pauses:</strong> A common flaw in bad interval apps is grabbing exclusive Android <code>AudioFocus</code>, which stops your music or podcast player dead on every beep. OpenHIIT uses transient ducking audio cues—briefly lowering your music volume by 50% for the 3-2-1 countdown beeps and restoring full volume immediately.</li>
  <li><strong>Text-to-Speech Phase Announcements (Optional):</strong> Use Android's local offline TTS engine to announce the next exercise name cleanly without staring at the screen between sets.</li>
</ul>

<h2>4. Fossify Clock: Reliable Stopwatch, Laps, Alarms &amp; Countdown</h2>
<p>Many users keep Google Clock or a carrier clock app purely out of habit, unaware that vendor clock apps on budget devices often bundle analytics or lack clean Material You theming. <strong>Fossify Clock</strong> (GPLv3, zero internet permission) replaces the stock clock entirely with four rock-solid modules:</p>
<ul>
  <li><strong>High-Precision Stopwatch &amp; Lap Splits:</strong> Records millisecond-resolution elapsed time and individual lap deltas, displaying fastest and slowest laps clearly with one-tap copy/export for track sprints or lab timings.</li>
  <li><strong>Independent Alarm &amp; Timer Audio Routing:</strong> Uses Android's dedicated <code>USAGE_ALARM</code> stream so timers still ring even when your phone's media or ringer volume is muted—crucial if you keep notifications silenced at work.</li>
  <li><strong>Multi-Timer List Support:</strong> Create named countdown timers (e.g., Steep Tea 4m, Laundry 45m, Parking Meter 90m) that persist neatly across restarts with zero background ad services.</li>
</ul>

<h2>5. Multi Timer (FOSS / Material): Parallel Grid Timers for Kitchen &amp; Lab</h2>
<p>When you need four simultaneous countdowns visible on one screen without scrolling—such as cooking multiple dishes, running lab hardware stress intervals, or timing tabletop game turns—standard single-screen clock apps feel cramped. Open-source multi-timer implementations like <strong>Multi Timer</strong> (or <em>Timer</em> / <em>Kitchen Timer</em> FOSS builds on F-Droid) display parallel color-coded cards in a responsive grid.</p>
<p>Each card operates independently with custom labels, vibration-only toggles, quick +30s/+1m bump buttons, and optional stopwatch-after-zero overrun counting so you can see exactly how many seconds past zero a timer expired.</p>

<h2>6. Technical Comparison of Ad-Free Android Timers</h2>
<table>
  <thead>
    <tr>
      <th>App</th>
      <th>Best Use Case</th>
      <th>Network / Ads</th>
      <th>DND Auto-Toggle</th>
      <th>Audio Focus / Stream</th>
      <th>Key Advantage</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Goodtime</strong></td>
      <td>Pomodoro &amp; Study Sprints</td>
      <td>Zero ads / Zero trackers</td>
      <td>Yes (Automatic per block)</td>
      <td>Alarm or Notification stream</td>
      <td>AMOLED minimal UI + CSV focus stats</td>
    </tr>
    <tr>
      <td><strong>OpenHIIT</strong></td>
      <td>Tabata, HIIT &amp; EMOM</td>
      <td>Zero ads / Zero network</td>
      <td>Optional via system DND</td>
      <td>Audio ducking (keeps music on)</td>
      <td>3-2-1 interval cues + custom workout presets</td>
    </tr>
    <tr>
      <td><strong>Fossify Clock</strong></td>
      <td>Daily Alarms &amp; Stopwatch</td>
      <td>Zero internet permission</td>
      <td>N/A (Respects system DND)</td>
      <td>Dedicated <code>USAGE_ALARM</code></td>
      <td>Milliseconds lap splits + full Clock suite</td>
    </tr>
    <tr>
      <td><strong>Multi Timer FOSS</strong></td>
      <td>Parallel Lab / Kitchen Timers</td>
      <td>Zero ads / Zero trackers</td>
      <td>No</td>
      <td>Custom ringtone / vibrate</td>
      <td>Simultaneous grid cards + overrun count</td>
    </tr>
  </tbody>
</table>

<h3>Audio Stream Selection &amp; Bluetooth Delay Caveats</h3>
<p>When training outdoors with wireless earbuds or studying at a desk with Bluetooth speakers, notice which Android audio stream your timer uses. Timers routed through <code>STREAM_MUSIC</code> obey your media volume slider and may drop the first 200 milliseconds of a short beep while Bluetooth A2DP exits low-power sniff mode. Timers routed through <code>STREAM_ALARM</code> ring reliably even when media and notification sliders are muted—ideal for Goodtime breaks and Fossify Clock countdowns—while OpenHIIT's transient ducking keeps Bluetooth A2DP links warm during active playlists so 3-2-1 interval cues never clip.</p>

<h2>7. Mandatory Android Setup: Exact Alarms, Battery Exemptions &amp; DND</h2>
<p>Even the cleanest open-source timer will miss intervals on Xiaomi HyperOS, Samsung One UI, Oppo ColorOS, or Android 14/15 if system permissions block background wake-ups. Starting with Android 14, Google shifted <code>SCHEDULE_EXACT_ALARM</code> to denied-by-default for non-calendar apps unless the package qualifies for <code>USE_EXACT_ALARM</code> (reserved strictly for primary alarm clocks like Fossify Clock). Apply this three-step checklist right after installing any productivity or interval timer:</p>

<h3>Step 1: Verify Exact Alarm Permission</h3>
<p>Open <strong>Settings &gt; Apps &gt; [Timer App] &gt; Alarms &amp; reminders</strong> (or <strong>Settings &gt; Apps &gt; Special app access &gt; Alarms &amp; reminders</strong>) and toggle <strong>Allow setting alarms and reminders</strong> ON. Without this toggle, <code>AlarmManager</code> silently falls back to inexact batching or throws a <code>SecurityException</code> on Android 14+ when scheduling a 25-minute break transition.</p>

<h3>Step 2: Set Battery Usage to Unrestricted &amp; Disable Aggressive OEM Killers</h3>
<p>Prevent Android's App Standby Buckets and aggressive OEM RAM killers from terminating the foreground timer service mid-workout. Go to <strong>App info &gt; Battery &gt; Unrestricted</strong>. On Xiaomi HyperOS, Poco, and Realme devices, also open <strong>App info &gt; Autostart</strong> and toggle it ON, then lock the timer card inside the Recents screen so MIUI/ColorOS's background cleaner skips the process during long 50-minute sprints. For deeper troubleshooting on aggressive vendor power managers, see our walkthrough on <a href="/how-to/stop-android-apps-running-background-battery-drain">controlling Android background battery policies safely</a>.</p>

<h3>Step 3: Configure DND &amp; Notification Channels</h3>
<p>For Goodtime, grant <strong>Do Not Disturb access</strong> under Special app access, and double-check your <a href="/how-to/how-to-manage-android-notification-channels-priority-dnd-bypass">Android notification channel priority rules</a> so urgent family calls can still break through DND if needed while social apps stay muted. Power users can also verify exact alarm and battery whitelist states directly via ADB:</p>

<pre><code># Confirm battery optimization whitelist (deviceidle) for Goodtime &amp; OpenHIIT
adb shell dumpsys deviceidle whitelist

# Add an open-source timer to Doze exemption via ADB if OEM UI hides it
adb shell dumpsys deviceidle whitelist +com.apps.adrcotfas.goodtime

# Inspect pending exact alarms scheduled in AlarmManager
adb shell dumpsys alarm | findstr /I "goodtime fossify openhiit"

# Confirm no runaway partial wake-locks are pinning the CPU awake
adb shell dumpsys power | findstr /I "PARTIAL_WAKE_LOCK"</code></pre>

<p>If <code>adb shell dumpsys power</code> shows an old Play Store timer holding a continuous <code>PARTIAL_WAKE_LOCK</code> with screen-off durations matching your entire Pomodoro block, uninstall it immediately—modern Android timers should schedule a single RTC wake-up alarm and update notification chronometers via Android's native <code>setUsesChronometer(true)</code> widget without keeping CPU cores awake.</p>

<div class="callout">
  <strong>Focus Pairing Tip:</strong> If you still catch yourself picking up your phone and closing Goodtime early during study blocks, combine your timer with strict app blocking from our <a href="/apps/best-screen-time-app-blocker-focus-apps-android-digital-wellbeing">best strict Android app blockers and focus tools</a> guide so distracting apps remain locked until the sprint finishes.
</div>

<h2>8. Which Ad-Free Timer Fits Your Routine?</h2>
<ul>
  <li><strong>Pick Goodtime Productivity Timer</strong> if you work in structured 25/50-minute study or coding blocks and want automatic Do Not Disturb toggling without gamified bloat.</li>
  <li><strong>Pick OpenHIIT</strong> if you train with Tabata, EMOM, or timed circuit rounds and refuse to let ad-supported fitness apps pause your music or track your workouts.</li>
  <li><strong>Pick Fossify Clock</strong> if you want one zero-internet-permission replacement for Google Clock covering morning alarms, millisecond stopwatch laps, and standard countdowns.</li>
  <li><strong>Pick Multi Timer FOSS</strong> if you regularly juggle three or more simultaneous timers on screen at once.</li>
</ul>
""",
    },
    {
        "id": 659,
        "slug": "best-free-unit-currency-scientific-calculator-apps-android-numworks-unitto",
        "title": "Best Free Unit, Currency & Scientific Calculator Apps for Android: Unitto vs NumWorks vs OpenCalc vs Qalculate (2026)",
        "metaTitle": "Best Ad-Free Android Calculators: Unitto vs NumWorks vs OpenCalc",
        "metaDescription": "Ditch adware Play Store calculators demanding location trackers. Compare Unitto, NumWorks, OpenCalc, and Qalculate on precision and offline currency cache.",
        "metaKeywords": "unitto calculator android, numworks graphing calculator android, opencalc open source calculator, qalculate android alternative, offline currency converter ecb, scientific calculator no ads android, floating point precision calculator, adware calculator trackers",
        "description": "Free Play Store unit converters and scientific calculators routinely bundle ad networks, Firebase analytics, and suspicious location or storage permissions just to do basic math. This guide evaluates privacy-respecting open-source alternatives for Android: Unitto for Material You unit and offline ECB currency conversions, NumWorks (Epsilon) for exam-grade graphing and Python scripting, OpenCalc for ultra-clean everyday scientific arithmetic, and Qalculate! / GeoGebra workflows for symbolic algebra and dimensional unit math. We explain IEEE-754 floating-point precision pitfalls, Frankfurter/ECB currency rate caching, expression history, and why offline calculators never need GPS trackers or ad identifiers.",
        "excerpt": "Searching for a unit converter or scientific calculator on Google Play surfaces dozens of clones packed with banner ads, interstitial popups, and tracker SDKs requesting coarse location or advertising IDs. Audited open-source calculators deliver faster cold startup, exact arbitrary-precision arithmetic, and zero telemetry. We compare Unitto, NumWorks Graphing Calculator, OpenCalc, and Qalculate! / GeoGebra options across IEEE-754 precision handling, offline European Central Bank (ECB) currency rate caching, expression history drawers, MicroPython scripting, and 2D graphing modes—giving students, engineers, and travelers clear recommendations grounded in real math accuracy and zero-tracker privacy.",
        "publishedAt": "2026-12-08T04:25:00.000Z",
        "updatedAt": "2026-12-08T04:25:00.000Z",
        "category": CATEGORY,
        "tags": ["Unitto", "NumWorks", "OpenCalc", "Qalculate", "Calculator", "Android"],
        "author": DEEPAK,
        "altImage": "Four-stage open-source Android calculator comparison highlighting BigDecimal precision, offline ECB/Frankfurter rate caching, graphing engines, and tracker blocking",
        "svg_badge": "PRECISION MATH APPS",
        "svg_title_1": "Ad-Free Scientific, Unit",
        "svg_title_2": "& Currency Calculators",
        "svg_sub_1": "Compare Unitto, NumWorks, OpenCalc, and Qalculate! across BigDecimal",
        "svg_sub_2": "precision, offline ECB currency caching, graphing, and zero ad trackers.",
        "svg_cards": [
            {
                "title": "Unitto",
                "sub": "Units + Offline Currency",
                "b1": "Material You + 600+ units",
                "b2": "Caches ECB/Frankfurter rates",
                "b3": "BigDecimal math + date diffs",
            },
            {
                "title": "NumWorks",
                "sub": "Graphing + Python REPL",
                "b1": "Exact Epsilon firmware engine",
                "b2": "2D plotting, stats & solver",
                "b3": "MicroPython script editor",
            },
            {
                "title": "OpenCalc & Qalc",
                "sub": "Daily + Symbolic Math",
                "b1": "OpenCalc: zero net access",
                "b2": "Qalculate!: dimensional units",
                "b3": "Full expression tape history",
            },
        ],
        "diagram_title": "Evaluating Privacy & Precision in Android Calculators",
        "diagram_subtitle": "Arbitrary-precision engines, cached FX feeds, and stripped permissions vs ad-funded clones",
        "diagram_steps": [
            {
                "title": "1. Math Precision",
                "line1": "Use BigDecimal / GMP",
                "line2": "to avoid binary 0.1+0.2 bugs",
                "metric": "Exact Decimal Results",
            },
            {
                "title": "2. Offline FX Cache",
                "line1": "Fetch ECB rates once,",
                "line2": "compute conversions offline",
                "metric": "Travel-Ready Caching",
            },
            {
                "title": "3. Graphing & CAS",
                "line1": "Run Epsilon/Qalculate!",
                "line2": "engines locally on-device",
                "metric": "Zero Cloud Solvers",
            },
            {
                "title": "4. Permission Lock",
                "line1": "Audit manifests for zero",
                "line2": "AdID, GPS, or telemetry SDKs",
                "metric": "100% Tracker-Free",
            },
        ],
        "diagram_takeaway": "Choose BigDecimal-backed FOSS calculators and cached ECB rates over ad-supported clones.",
        "faq": [
            {
                "title": "Why do so many free Play Store calculator apps ask for location or network permissions?",
                "description": "Basic arithmetic requires zero network access. Commercial free calculators embed ad mediation SDKs (AdMob, AppLovin, Unity Ads) and analytics libraries that request coarse location, Wi-Fi state, and Android Advertising IDs solely to serve targeted ads and profile users."
            },
            {
                "title": "Does Unitto's currency converter work on airplanes or without mobile data?",
                "description": "Yes. Unitto downloads exchange rates from the open Frankfurter API (backed by European Central Bank reference rates) when online and caches the latest rate table inside local app storage. You can convert currencies completely offline during flights, with clear timestamps showing when rates were last refreshed."
            },
            {
                "title": "What makes NumWorks different from GeoGebra or standard scientific calculators?",
                "description": "NumWorks for Android runs the exact open-source Epsilon OS firmware used on physical NumWorks graphing calculators. It provides a distraction-free exam-style interface with function graphing, probability distributions, regression analysis, equation solving, and an embedded MicroPython interpreter—completely free and ad-free."
            },
            {
                "title": "Why do cheap calculators sometimes show 0.30000000000000004 for 0.1 + 0.2?",
                "description": "That artifact occurs when an app computes financial or decimal inputs using raw 64-bit IEEE-754 binary floating-point numbers (double) without arbitrary-precision rounding. Open-source apps like Unitto and OpenCalc use Java BigDecimal or specialized exact-real arithmetic libraries to eliminate binary rounding drift."
            },
            {
                "title": "Can I run Qalculate! natively on Android?",
                "description": "Qalculate! does not ship an official first-party APK on Play Store, though community Termux builds (libqalculate / qalc CLI) and third-party Android frontends wrap its C++ library cleanly. If you want native touch-first dimensional math and unit-aware equations without Termux, Unitto handles most daily unit expressions while GeoGebra handles interactive geometry."
            }
        ],
        "html": r"""
<p class="lead">Calculator and unit converter apps should be the simplest, cleanest utilities on your phone—yet searching Google Play turns up dozens of ad-riddled clones requesting Advertising IDs, coarse location, and background network sockets just to divide two numbers or convert kilometers to miles. Worse, sloppy calculators built on raw binary floats introduce subtle rounding errors while charging subscriptions for basic expression history. In this deep dive, we compare <strong>Unitto</strong>, <strong>NumWorks Graphing Calculator</strong>, <strong>OpenCalc</strong>, and <strong>Qalculate! / GeoGebra</strong> across IEEE-754 vs arbitrary-precision math, offline European Central Bank (ECB) currency caching, graphing modes, and zero-tracker Android permissions.</p>

<h2>1. Why Ad-Supported Calculators Demand Invasive Trackers</h2>
<p>Performing trigonometry, currency multiplication, or unit scaling requires zero cloud computation; modern mid-range mobile SoCs execute millions of floating-point operations per millisecond locally. When a free calculator app declares <code>ACCESS_COARSE_LOCATION</code>, <code>ACCESS_WIFI_STATE</code>, and multiple ad-network receivers in its <code>AndroidManifest.xml</code>, those permissions exist exclusively for ad mediation and user profiling.</p>
<p>Even more frustrating for students and engineers, ad-heavy calculator apps often delay launch by 2 to 3 seconds while initializing remote ad SDKs—precisely when you just want to calculate a quick tip, resistor value, or exchange rate at a checkout counter. Moving to open-source utilities from F-Droid or verified GitHub releases eliminates startup lag, disables telemetry completely, and aligns cleanly with <a href="/how-to/how-to-disable-targeted-ad-tracking-android-google-settings-2026">disabling targeted Android ad tracking</a>.</p>

<figure class="my-6 diagram-figure">
  <img src="/posts/best-free-unit-currency-scientific-calculator-apps-android-numworks-unitto-diagram.svg" alt="Four-stage open-source Android calculator comparison highlighting BigDecimal precision, offline ECB/Frankfurter rate caching, graphing engines, and tracker blocking" width="1200" height="460" />
  <figcaption>Technical checklist for evaluating mobile calculators: decimal precision engines, local FX rate caching, offline graphing/CAS capabilities, and strict permission boundaries.</figcaption>
</figure>

<h2>2. Unitto: Material You Unit &amp; Offline Currency Converter</h2>
<p><strong>Unitto</strong> (open-source GPLv3, available on F-Droid and Google Play) has become the benchmark Android utility for combining a scientific calculator, 600+ unit conversions, date interval math, and offline currency exchange inside a fast Material You interface.</p>
<ul>
  <li><strong>Arbitrary-Precision <code>BigDecimal</code> Arithmetic:</strong> Instead of exposing binary IEEE-754 artifacts like <code>0.1 + 0.2 = 0.30000000000000004</code>, Unitto evaluates expressions using Kotlin/Java <code>BigDecimal</code> with configurable decimal precision and clean formatting (grouped separators, scientific notation thresholds, or fraction approximations).</li>
  <li><strong>Offline ECB / Frankfurter Currency Caching:</strong> Rather than scraping sketchy ad-funded forex feeds or requiring a constant connection, Unitto pulls reference rates from the open Frankfurter API (sourced from the European Central Bank) and caches the dataset locally on your device. While traveling without roaming data, conversions keep working seamlessly with a visible cache timestamp.</li>
  <li><strong>Specialized Modules Without Bloat:</strong> Beyond standard SI/imperial conversions (pressure, torque, data bandwidth, fuel economy, cooking volume), Unitto includes a Date Calculator (adding days or finding exact calendar differences), Time Zone converter, Body Mass / health ratios, and a customizable Expression History drawer.</li>
</ul>
<p>Note that Unitto does declare <code>INTERNET</code> solely to refresh currency rates when you open the Currency tab; if you never convert currencies, you can block its network access entirely using a local firewall from our <a href="/apps/best-firewall-apps-android-block-internet-per-app">Android per-app firewall apps comparison</a> and every other unit and calculator screen remains 100% functional.</p>

<h2>3. NumWorks Graphing Calculator (Epsilon): True Graphing &amp; Python REPL</h2>
<p>For engineering students, calculus coursework, and data plotting, basic scientific apps fall short quickly. <strong>NumWorks</strong> ships the exact same open-source <strong>Epsilon</strong> firmware on Android that powers its physical handheld graphing calculators—with zero ads, zero paywalled pro features, and full offline execution.</p>
<ul>
  <li><strong>Dedicated Graphing &amp; Regression Engine:</strong> Plot multiple Cartesian, polar, and parametric functions simultaneously, trace intersections, find roots and local extrema, compute definite integrals, and fit linear/quadratic/exponential regressions over tabular datasets.</li>
  <li><strong>On-Device MicroPython Script Editor:</strong> Unlike consumer calculators that stop at basic button taps, NumWorks includes an interactive Python console and script editor right inside the app, letting you write quick numerical methods, test formulas, or import <code>math</code> and <code>turtle</code> modules offline.</li>
  <li><strong>Exact Symbolic Fractions &amp; Matrices:</strong> Expressions display in textbook-style 2D formatting (stacked fractions, radicals, matrices, and sigma summation) while keeping exact fractional answers alongside decimal approximations.</li>
</ul>
<p>The main trade-off is ergonomics: NumWorks mirrors a physical 1:1 handheld keypad layout, which feels fantastic for graphing and Python but takes more taps for quick one-handed grocery math than OpenCalc or Unitto.</p>

<h2>4. OpenCalc: Cleanest Everyday &amp; Scientific Replacement</h2>
<p>If your goal is simply replacing a cluttered OEM calculator with a fast, distraction-free daily driver, <strong>OpenCalc</strong> (GPLv3, F-Droid) hits the sweet spot. Its binary APK is tiny, it requests <strong>zero internet permissions</strong>, and it opens straight to a crisp Material You keypad.</p>
<ul>
  <li><strong>Swipe-Down Expression History:</strong> Pull down from the display panel to review, tap, and reuse previous calculations cleanly without losing your current input line.</li>
  <li><strong>Scientific Drawer &amp; Angle Modes:</strong> Expand the side/top panel for trigonometric functions, logarithms, factorials, powers, and instant Degree/Radian switching.</li>
  <li><strong>Zero Background Overhead:</strong> OpenCalc spawns no background services, schedules no telemetry jobs, and preserves exact operator precedence across nested parentheses.</li>
</ul>

<h2>5. Qalculate! &amp; GeoGebra: Symbolic Algebra and Dimensional Math</h2>
<p>When neither a mobile keypad nor a handheld emulator is enough—for example, solving multi-variable equations symbolically, factoring polynomials, or evaluating mixed physical expressions like <code>(150 N * 4 m) / 12 s to W</code>—two heavyweights deserve attention:</p>
<ul>
  <li><strong>Qalculate! (via Termux <code>qalc</code> or Desktop Companion):</strong> Qalculate! is widely regarded as the most capable open-source dimensional calculator on Linux and Windows. While there is no official first-party Android Play Store release, power users running <a href="/apps/best-open-source-android-apps-f-droid">essential F-Droid developer tools</a> frequently install <code>qalculate</code> inside Termux to get instant command-line symbolic algebra, unit propagation, and currency math in under 20 MB.</li>
  <li><strong>GeoGebra Graphing / Calculator Suite:</strong> GeoGebra offers a polished native Android touch interface for interactive 2D/3D geometry, CAS symbolic manipulation, sliders, and vector calculus. Note that while GeoGebra is free for students without video ad popups, parts of its newer codebase use non-open commercial licensing and include optional cloud worksheet sync—use it offline when you need 3D surface plots that NumWorks does not render.</li>
</ul>

<h2>6. Precision, Currency &amp; Privacy Comparison Table</h2>
<table>
  <thead>
    <tr>
      <th>App</th>
      <th>Primary Strength</th>
      <th>Network Permission</th>
      <th>Precision Engine</th>
      <th>Graphing / Scripting</th>
      <th>Offline Currency</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Unitto</strong></td>
      <td>Units, Currency &amp; Calc</td>
      <td>Optional (ECB/Frankfurter only)</td>
      <td><code>BigDecimal</code> configurable</td>
      <td>No graphing</td>
      <td>Yes (Cached ECB rates)</td>
    </tr>
    <tr>
      <td><strong>NumWorks</strong></td>
      <td>Exam Graphing &amp; Python</td>
      <td>None required offline</td>
      <td>Epsilon exact + double</td>
      <td>2D Grapher + MicroPython</td>
      <td>No</td>
    </tr>
    <tr>
      <td><strong>OpenCalc</strong></td>
      <td>Fast Daily Scientific</td>
      <td>None (Zero internet)</td>
      <td><code>BigDecimal</code> / exact parser</td>
      <td>No graphing</td>
      <td>No</td>
    </tr>
    <tr>
      <td><strong>Qalculate! (<code>qalc</code>)</strong></td>
      <td>Symbolic &amp; Physical Units</td>
      <td>Optional (FX fetch via CLI)</td>
      <td>GMP / MPFR arbitrary precision</td>
      <td>Symbolic CAS + plots (desktop)</td>
      <td>Yes (Cached CLI rates)</td>
    </tr>
    <tr>
      <td><strong>GeoGebra</strong></td>
      <td>3D Geometry &amp; Sliders</td>
      <td>Optional (Cloud worksheets)</td>
      <td>CAS + floating engine</td>
      <td>Full 2D/3D interactive</td>
      <td>No</td>
    </tr>
  </tbody>
</table>

<h3>Unitto's Offline Converter Groups &amp; Custom Expression Chaining</h3>
<p>Unlike single-purpose forex apps, Unitto evaluates full arithmetic expressions directly inside the unit input field—letting you type <code>(12.5 + 3.25) * 2</code> in kilometers or US gallons and view converted metric/imperial outputs instantaneously without hopping back to the calculator screen. You can also pin favorite unit pairs (such as kWh to MJ, PSI to Bar, or Mbps to MB/s) and toggle binary vs. SI data prefixes (<code>MiB</code> vs <code>MB</code>) accurately, avoiding the 1,000 vs 1,024 storage math confusion common on generic converter sites.</p>

<h2>7. Why IEEE-754 Binary Floats Break Financial Math (and How FOSS Solves It)</h2>
<p>Most ad-supported calculators parse user inputs straight into JavaScript or Java 64-bit IEEE-754 <code>double</code> primitives. Because base-10 decimals like <code>0.1</code> and <code>0.2</code> have repeating binary representations in base-2 hardware registers, intermediate rounding accumulates silently—causing tax multipliers, GST splits, and iterative unit conversions to drift into outputs like <code>0.30000000000000004</code> or <code>19.999999999999996</code>.</p>
<p>By contrast, <strong>Unitto</strong> and <strong>OpenCalc</strong> route arithmetic through <code>BigDecimal</code> (or arbitrary-precision rational layers), storing base-10 mantissas exactly and applying deterministic half-even or half-up rounding only at your chosen display precision. Meanwhile, <strong>Qalculate!</strong> relies on GNU MPFR and GMP C libraries for arbitrary-precision floating-point and symbolic fraction reduction—keeping <code>sqrt(8)</code> exact as <code>2*sqrt(2)</code> until you explicitly request a 50-digit decimal expansion.</p>

<h3>NumWorks MicroPython Scripting for Engineering Courses</h3>
<p>Beyond standard graphing, NumWorks exposes the <code>math</code>, <code>cmath</code>, and <code>matplotlib</code>-compatible plotting primitives directly inside its offline Python tab. Engineering students can save small numerical scripts—such as voltage divider tolerance sweeps or Newton-Raphson root finders—right on-device without carrying a laptop or installing heavy IDE toolchains:</p>

<pre><code>import math

def parallel_resistors(r1, r2):
    return (r1 * r2) / (r1 + r2)

# Verify standard E24 resistor pair offline inside NumWorks Python
print("R_eq =", round(parallel_resistors(4700, 10000), 2), "ohms")</code></pre>

<p>For engineering teams and students collaborating on problem sets, NumWorks also saves scripts cleanly to local device storage and mirrors its exact calculator layout on desktop web emulators, ensuring formulas behave identically between Android homework prep and physical exam hardware.</p>

<h2>8. Avoiding Precision Traps &amp; Auditing Installed Math Apps</h2>
<p>Even with a clean open-source calculator, applying three quick engineering habits prevents subtle unit or currency mistakes:</p>
<ol>
  <li><strong>Never Mix Radians and Degrees Silently:</strong> Always verify the <code>DEG</code> / <code>RAD</code> indicator before evaluating <code>sin()</code>, <code>cos()</code>, or complex phasors in OpenCalc or NumWorks, especially after clearing app state.</li>
  <li><strong>Check ECB Rate Staleness Before Large Transfers:</strong> Frankfurter updates European Central Bank reference rates once per European banking business day around 16:00 CET. Cached offline rates inside Unitto are ideal for travel budgeting and expense estimates, but verify live card/FX spreads before executing bank wires.</li>
  <li><strong>Audit Any Existing Calculator App Permissions via ADB:</strong> Curious whether your current Play Store calculator is talking to ad servers or reading device identifiers? Run a quick manifest and connection audit over ADB, or inspect Termux <code>qalc</code> dimensional units directly:</li>
</ol>

<pre><code># Inspect granted permissions on Unitto or OpenCalc
adb shell dumpsys package com.sadellie.unitto | findstr /I "permission"
adb shell dumpsys package com.darkempire78.opencalculator | findstr /I "permission"

# Verify Qalculate! dimensional math inside Termux (if installed)
pkg install libqalculate
qalc "120 km/h to m/s"
qalc "(250 USD + 180 EUR) to INR"</code></pre>

<div class="callout">
  <strong>Student Study Stack Tip:</strong> Pairing NumWorks or Unitto with offline reference tools creates an airplane-ready exam toolkit. Check our guide on <a href="/apps/best-offline-reference-knowledge-apps-android">offline Android reference and knowledge apps</a> and <a href="/apps/best-spaced-repetition-flashcard-apps-anki-remnote-mochi-study">Anki FSRS flashcard workflows</a> to keep formulas and practice decks accessible without mobile data.
</div>

<h2>9. Which Calculator Belongs on Your Home Screen?</h2>
<ul>
  <li><strong>Install Unitto</strong> as your primary everyday calculator and travel converter if you want Material You speed, accurate <code>BigDecimal</code> math, 600+ physical and computing units, and cached offline ECB exchange rates.</li>
  <li><strong>Install OpenCalc</strong> if you strictly want a zero-internet-permission scientific calculator with clean swipe-down expression history and zero background services.</li>
  <li><strong>Install NumWorks</strong> alongside your daily calculator whenever you need 2D function plotting, probability distributions, equation solving, or an on-device MicroPython console.</li>
</ul>
""",
    },
    {
        "id": 660,
        "slug": "best-open-source-qr-barcode-scanner-generator-apps-android-no-trackers",
        "title": "Best Open-Source QR & Barcode Scanner Apps for Android Without Ads or Quishing Risks: Binary Eye vs SecScanQR vs SECUSO (2026)",
        "metaTitle": "Best Open-Source QR & Barcode Scanners for Android (No Trackers)",
        "metaDescription": "Avoid Play Store QR scanner adware and quishing traps. Compare Binary Eye, SecScanQR, WeaselDev Scanner, and SECUSO with UPI/URL inspection and Wi-Fi WPA3 QR.",
        "metaKeywords": "open source qr scanner android, binary eye qr app, secscanqr android, privacy friendly qr scanner secuso, quishing qr code phishing protection, inspect upi qr code before paying, generate wifi wpa3 qr offline, safe barcode scanner no ads",
        "description": "Free Play Store QR code scanners are notorious for full-screen ad redirects, subscription traps, and silent tracking SDKs—while blindly auto-opening scanned links exposes users to quishing attacks and malicious UPI payment URIs. This technical guide compares Binary Eye, SecScanQR, QR & Barcode Scanner by WeaselDev, and Privacy Friendly QR Scanner by SECUSO across ZXing decoding speed, raw payload inspection before launching links, offline Wi-Fi WPA3/SAE and vCard QR generation, and EPC banking barcodes. Learn how to inspect upi://pay versus intent:// URIs safely and generate offline QR codes without uploading Wi-Fi credentials.",
        "excerpt": "Scanning a restaurant menu, parcel barcode, or merchant payment sticker should never trigger a full-screen ad redirect or blind browser launch into a phishing trap. Many popular Play Store QR apps monetize users through invasive tracking SDKs, AdMob interstitials, and reckless auto-open defaults. We compare four audited open-source Android scanners—Binary Eye, SecScanQR, WeaselDev QR & Barcode Scanner, and SECUSO Privacy Friendly QR Scanner—across payload preview safety, ZXing decoding accuracy, offline Wi-Fi WPA3 and vCard generation, and zero-tracker permissions so you can verify upi://pay, https://, and intent:// URIs before tapping open.",
        "publishedAt": "2026-12-08T04:15:00.000Z",
        "updatedAt": "2026-12-08T04:15:00.000Z",
        "category": CATEGORY,
        "tags": ["Binary Eye", "SecScanQR", "SECUSO", "QR Scanner", "Quishing", "Android Security"],
        "author": ADITYA,
        "altImage": "Four-stage safe QR decoding pipeline showing raw ZXing payload capture, URI scheme inspection for upi and intent links, offline Wi-Fi WPA3 generation, and zero-ad execution",
        "svg_badge": "SAFE QR DECODING",
        "svg_title_1": "Open-Source QR & Barcode",
        "svg_title_2": "Scanners With Zero Trackers",
        "svg_sub_1": "Compare Binary Eye, SecScanQR, WeaselDev, and SECUSO Privacy Friendly",
        "svg_sub_2": "for raw URI inspection against quishing, UPI spoofs, and offline Wi-Fi QR.",
        "svg_cards": [
            {
                "title": "Binary Eye",
                "sub": "Fast ZXing + Generator",
                "b1": "Decodes 1D/2D & inverted QR",
                "b2": "Shows raw text before opening",
                "b3": "Creates SVG/PNG Wi-Fi & EPC",
            },
            {
                "title": "SecScanQR",
                "sub": "Local History & Formats",
                "b1": "Zero internet permission",
                "b2": "Built-in QR generator suite",
                "b3": "No auto-redirect URL launch",
            },
            {
                "title": "WeaselDev & SECUSO",
                "sub": "Strict Privacy Scanners",
                "b1": "Flags lookalike & risky URIs",
                "b2": "Product & ISBN barcode lookup",
                "b3": "Audited university / FOSS code",
            },
        ],
        "diagram_title": "Defending Against Quishing & Adware in Android QR Scanners",
        "diagram_subtitle": "Inspecting decoded URI schemes, UPI parameters, and Wi-Fi payloads locally before OS dispatch",
        "diagram_steps": [
            {
                "title": "1. Offline Decode",
                "line1": "Parse frame via local",
                "line2": "ZXing without cloud ML APIs",
                "metric": "Zero Camera Upload",
            },
            {
                "title": "2. Raw URI Audit",
                "line1": "Disable auto-open; check",
                "line2": "https:// vs upi:// vs intent",
                "metric": "Blocks Blind Phishing",
            },
            {
                "title": "3. Scheme Verify",
                "line1": "Check punycode domains,",
                "line2": "UPI pa/am/mode parameters",
                "metric": "Stops Payment Spoofs",
            },
            {
                "title": "4. Safe Dispatch",
                "line1": "Open verified target or",
                "line2": "generate local WPA3/vCard QR",
                "metric": "Zero Ad Redirects",
            },
        ],
        "diagram_takeaway": "Disable auto-open URLs and inspect raw decoded upi://pay or https:// strings before tapping.",
        "faq": [
            {
                "title": "Why are so many free Play Store QR code scanner apps considered dangerous?",
                "description": "Because Android already includes basic QR scanning inside the Camera tile, many standalone Play Store QR apps target non-technical users with aggressive full-screen ad redirects, hidden weekly subscriptions, or Trojanized updates that request unnecessary Accessibility, contacts, or overlay permissions."
            },
            {
                "title": "What is quishing and how do open-source QR scanners help prevent it?",
                "description": "Quishing (QR phishing) uses malicious stickers or emailed QR codes to hide shortened phishing domains, Punycode lookalike URLs, malicious Android intent:// URIs, or rigged upi://pay strings with pre-filled amounts. Open-source scanners like Binary Eye and SECUSO display the full raw payload first instead of auto-launching your browser or payment app immediately."
            },
            {
                "title": "Can Binary Eye generate Wi-Fi WPA3 and SEPA EPC payment QR codes completely offline?",
                "description": "Yes. Binary Eye includes an offline encoder that constructs WIFI:T:SAE;S:...;P:...;; payloads for WPA3 networks, vCard contact blocks, and European EPC/SEPA giro QR codes locally on your device, with PNG and vector SVG export options."
            },
            {
                "title": "What is the difference between Binary Eye and Privacy Friendly QR Scanner (SECUSO)?",
                "description": "Binary Eye focuses on maximum format coverage (QR, Aztec, DataMatrix, PDF417, EAN/UPC), fast inverted-color decoding, and rich SVG/PNG code generation. SECUSO Privacy Friendly QR Scanner emphasizes strict educational security warnings—explicitly alerting users when a QR code attempts to trigger a phone call, SMS, or external domain."
            },
            {
                "title": "Why not just use Google Lens or the built-in OEM camera scanner?",
                "description": "Google Lens sends visual frames and recognized payloads through Google services and struggles with specialized industrial formats (DataMatrix, Aztec, inverted codes, or offline SVG generation). Dedicated zero-internet FOSS scanners keep every frame local and give you copyable raw hex/text inspection."
            }
        ],
        "html": r"""
<p class="lead">Standalone QR code scanner apps are one of the most abused categories on the Google Play Store—historically plagued by adware overlays, sneaky weekly subscriptions, and reckless auto-redirect behaviors that dump users straight onto phishing pages. Worse, modern quishing attacks exploit stickers pasted over parking meters, fake KYC alerts, and tampered merchant <code>upi://pay</code> codes that execute before you even read the destination. In this technical guide, we compare four zero-tracker, open-source Android scanners—<strong>Binary Eye</strong>, <strong>SecScanQR</strong>, <strong>QR &amp; Barcode Scanner (WeaselDev)</strong>, and <strong>Privacy Friendly QR Scanner (SECUSO)</strong>—covering raw payload inspection, UPI vs intent URI safety, and offline WPA3/vCard QR generation.</p>

<h2>1. The Two Dangers of Bad QR Scanners: Adware &amp; Quishing</h2>
<p>A QR matrix is nothing more than binary-encoded text—often a web URL, a Wi-Fi credential string, a vCard contact, or a payment URI. Yet two distinct threats turn routine scanning into a security risk:</p>
<ul>
  <li><strong>Play Store Ad-Redirect Scanners:</strong> Many top-ranking ad-funded QR apps intercept every scan through an internal WebView wrapper or interstitial ad funnel, injecting affiliate parameters or displaying deceptive Continue buttons that trigger browser downloads. Others bundle proprietary barcode SDKs or Google ML Kit unbundled modules that download binary blobs over Play Services while bundling ad-mediation trackers. Always audit permissions and verify packages carefully, following best practices in our <a href="/how-to/verify-apk-safe-before-installing-android">guide to verifying Android APKs safely</a>.</li>
  <li><strong>Blind Auto-Open &amp; Quishing (QR Phishing):</strong> Scanners that immediately invoke Android's <code>ACTION_VIEW</code> intent without pausing to show the raw decoded text strip away your last line of defense. Attackers exploit that speed using URL shorteners, Unicode Punycode domains (e.g., <code>xn--...</code>), custom <code>intent://</code> deep links, or tampered UPI payment strings.</li>
  <li><strong>Camera &amp; Clipboard Overreach:</strong> Legitimate QR utilities only require <code>CAMERA</code> (plus optional <code>VIBRATE</code> and temporary file picker access if saving generated PNG/SVG graphics). When a scanner requests <code>READ_CONTACTS</code>, <code>ACCESS_FINE_LOCATION</code>, or <code>SYSTEM_ALERT_WINDOW</code>, its business model is data harvesting rather than barcode decoding.</li>
</ul>

<figure class="my-6 diagram-figure">
  <img src="/posts/best-open-source-qr-barcode-scanner-generator-apps-android-no-trackers-diagram.svg" alt="Four-stage safe QR decoding pipeline showing raw ZXing payload capture, URI scheme inspection for upi and intent links, offline Wi-Fi WPA3 generation, and zero-ad execution" width="1200" height="460" />
  <figcaption>Safe QR inspection workflow: decode locally via ZXing, block blind auto-launch, audit upi:// and intent:// payloads, and generate offline WPA3/vCard codes.</figcaption>
</figure>

<h2>2. Binary Eye: Fastest ZXing Scanner + Offline SVG/PNG Generator</h2>
<p>Developed by Markus Fisch under the Unlicense/open-source model and available via F-Droid and GitHub, <strong>Binary Eye</strong> is widely considered the gold-standard power QR and barcode utility on Android. Built around the battle-tested ZXing C++ / core decoder, it declares <strong>zero internet permission</strong> and zero analytics.</p>
<ul>
  <li><strong>Broad 1D/2D &amp; Inverted Matrix Support:</strong> Decodes standard QR, Micro QR, Aztec (train/boarding passes), DataMatrix (electronics &amp; medicine), PDF417 (driver's licenses), and EAN/UPC/Code-128 retail barcodes—including white-on-black inverted codes that trip up basic camera apps.</li>
  <li><strong>Raw Payload Inspection Before Dispatch:</strong> Every scan halts on a clean inspection screen displaying the exact decoded string, format metadata, error correction level, and raw bytes before you decide whether to copy, share, or open in a browser.</li>
  <li><strong>Offline Generator With SVG Export:</strong> Create crisp QR codes from plain text, URLs, contacts, Wi-Fi credentials, or European SEPA EPC payment payloads, then export lossless vector <code>.svg</code> or high-DPI <code>.png</code> files straight to local storage.</li>
</ul>

<h2>3. SecScanQR: Zero-Network Scanner With Clean Local History</h2>
<p>If you want a simpler interface than Binary Eye's developer-centric metadata views while preserving strict offline guarantees, <strong>SecScanQR</strong> (GPLv3, F-Droid) provides a fast camera viewfinder, local SQLite scan history, and an integrated QR generator without requesting network access.</p>
<p>SecScanQR never auto-opens scanned links by default; it presents the decoded type (URL, Text, Wi-Fi, Contact, Geo) and waits for explicit confirmation. Its local history lets you revisit previously scanned boarding passes or serial numbers offline—and purge entries individually anytime.</p>

<h2>4. QR &amp; Barcode Scanner (WeaselDev) &amp; SECUSO Privacy Friendly QR Scanner</h2>
<p>Two additional audited FOSS options cover specialized security and shopping workflows:</p>
<ul>
  <li><strong>QR &amp; Barcode Scanner (WeaselDev):</strong> Available on F-Droid and Play Store without ad SDKs, this scanner shines for retail EAN/ISBN barcodes and multi-format scanning. Like Binary Eye, it displays complete decoded strings safely and lets you customize search engines (such as DuckDuckGo or OpenFoodFacts) rather than forcing Google Shopping lookups.</li>
  <li><strong>Privacy Friendly QR Scanner (SECUSO):</strong> Created by the SECUSO security research group at TU Darmstadt, this app treats every scan as untrusted input. It displays color-coded domain highlights and explicit security warnings whenever a QR code attempts to initiate a phone call (<code>tel:</code>), compose an SMS (<code>smsto:</code>), or open an external URL—making it ideal for less technical family members who need unmistakable phishing guardrails.</li>
</ul>

<h2>5. Open-Source QR Scanner Comparison Table</h2>
<table>
  <thead>
    <tr>
      <th>App</th>
      <th>Internet Permission</th>
      <th>Auto-Open Protection</th>
      <th>Offline QR Generation</th>
      <th>Supported Formats</th>
      <th>Standout Feature</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Binary Eye</strong></td>
      <td>None (Zero network)</td>
      <td>Always previews raw text</td>
      <td>PNG &amp; vector SVG</td>
      <td>QR, Aztec, DataMatrix, PDF417, 1D</td>
      <td>Inverted codes + raw byte/EC inspection</td>
    </tr>
    <tr>
      <td><strong>SecScanQR</strong></td>
      <td>None (Zero network)</td>
      <td>Manual tap required</td>
      <td>PNG local export</td>
      <td>QR, EAN, UPC, Code 39/128</td>
      <td>Clean local scan history + simple UI</td>
    </tr>
    <tr>
      <td><strong>WeaselDev Scanner</strong></td>
      <td>None (Zero network)</td>
      <td>Manual preview screen</td>
      <td>Standard QR generator</td>
      <td>QR, DataMatrix, Aztec, EAN/ISBN</td>
      <td>Privacy search &amp; OpenFoodFacts hooks</td>
    </tr>
    <tr>
      <td><strong>SECUSO QR Scanner</strong></td>
      <td>None (Zero network)</td>
      <td>Explicit security prompt</td>
      <td>Basic text/URL/contact</td>
      <td>QR, Aztec, DataMatrix, EAN</td>
      <td>Domain highlighting &amp; tel/sms warnings</td>
    </tr>
  </tbody>
</table>

<h2>6. How to Inspect Malicious <code>upi://pay</code>, <code>intent://</code> &amp; Phishing URLs</h2>
<p>Before tapping <strong>Open</strong> on any scanned QR code—especially stickers in public spaces, courier receipts, or payment requests sent over WhatsApp—read the raw payload string inside Binary Eye or SECUSO:</p>
<ol>
  <li><strong>Audit Every <code>upi://pay</code> Query Parameter:</strong> A legitimate static merchant QR code begins with <code>upi://pay?pa=merchant@bank&amp;pn=StoreName&amp;cu=INR</code>. Inspect four critical keys carefully: <code>pa</code> (payee VPA handle—verify it matches the merchant, not a random personal mobile number), <code>pn</code> (payee display name), <code>am</code> (pre-filled locked amount—attackers inject large fixed amounts hoping you tap PIN blindly), and <code>mode</code> / <code>sign</code>. Never scan a QR code sent by a stranger claiming you will <em>receive</em> a refund or prize; UPI QR codes initiate outbound debits only.</li>
  <li><strong>Reject Unsolicited <code>intent://</code> &amp; <code>market://</code> Payloads:</strong> Attackers craft <code>intent://...#Intent;scheme=...;package=...;end</code> strings to force-launch specific app activities, bypass browser Safe Browsing filters, or trigger Play Store / sideloaded APK downloaders. If a restaurant table or parking meter decodes to an <code>intent://</code> scheme instead of a clean <code>https://</code> domain, close it immediately.</li>
  <li><strong>Check Punycode, Open Redirects &amp; Lookalike Domains:</strong> If an <code>https://</code> URL contains <code>xn--</code> Punycode homographs, suspicious query chains like <code>?redirect=https://...</code>, or shortened links pretending to be a bank or utility portal, do not open it. If you accidentally opened a suspicious link, follow our immediate containment steps for <a href="/how-to/what-to-do-if-you-clicked-suspicious-phishing-link-android">securing Android after clicking a phishing link</a>.</li>
</ol>

<h3>EPC / SEPA Giro &amp; Industrial Barcode Auditing</h3>
<p>Binary Eye also handles structured European <strong>EPC (European Payments Council)</strong> giro QR codes (<code>BCD\n002\n1\nSCT...</code>) offline without bank telemetry, and exposes raw GS1 FNC1 control bytes inside pharmaceutical DataMatrix or logistics Code-128 labels. Power users can also verify via ADB that their chosen scanner declares zero internet or tracking permissions:</p>

<pre><code># Confirm Binary Eye or SecScanQR requests zero INTERNET permission
adb shell dumpsys package de.markusfisch.android.binaryeye | findstr /I "permission"
adb shell dumpsys package de.t_dankworth.secscanqr | findstr /I "permission"</code></pre>

<h3>Decoding Saved Gallery Screenshots Without Granting Full Media Access</h3>
<p>Attackers increasingly distribute phishing QR codes via WhatsApp screenshots, PDF invoices, and email attachments rather than physical stickers. With Binary Eye or SecScanQR, you never need to point a second phone at your screen or grant blanket <code>READ_MEDIA_IMAGES</code> permission to random gallery cleaners. Simply share the suspicious image directly from your gallery viewer into Binary Eye using Android's standard Share sheet, or tap the image-import icon (which uses Android's privacy-preserving Photo Picker so the scanner only sees that single chosen image) to extract and audit the embedded URL safely.</p>

<h3>Choosing QR Error Correction Levels (L, M, Q, H) When Generating Offline Codes</h3>
<p>When generating Wi-Fi WPA3 cards or vCard badges inside Binary Eye for printing or laminating, pay attention to the Reed-Solomon error correction level:</p>
<ul>
  <li><strong>Level L (7% recovery) &amp; Level M (15% recovery):</strong> Produce sparser, less dense QR grids that scan faster from a distance on low-resolution laptop webcams or budget phone cameras—ideal for long Wi-Fi passphrases or detailed vCards.</li>
  <li><strong>Level Q (25% recovery) &amp; Level H (30% recovery):</strong> Survive scratches, water smudges, or corner creases on laminated shop signs and router labels, at the cost of denser modules that require sharp focus when printed small.</li>
</ul>

<h2>7. Generating Offline Wi-Fi WPA3, vCard &amp; EPC QR Codes Safely</h2>
<p>Never paste your home Wi-Fi password into random web-based QR code generators—those sites frequently log SSID/password pairs server-side. Generating Wi-Fi QR cards inside Binary Eye or SecScanQR keeps everything in RAM. To build a guest Wi-Fi QR that supports modern <a href="/tech/wpa3-sae-vs-wpa2-psk-wifi-security-krack-pmf-explained">WPA3-SAE Dragonfly routers</a> as well as WPA2 devices, format the payload carefully:</p>

<pre><code># Standard WPA2-PSK Wi-Fi QR payload
WIFI:T:WPA;S:HomeGuestNetwork;P:StrongPassphrase2026!;H:false;;

# Modern WPA3-SAE Wi-Fi QR payload (Android 10+ &amp; iOS 13+)
WIFI:T:SAE;S:HomeGuest6GHz;P:LongWPA3Passphrase!;H:false;;

# Offline vCard 3.0 Contact QR payload
BEGIN:VCARD
VERSION:3.0
N:Sharma;Aarav;;;
FN:Aarav Sharma
TEL;TYPE=CELL:+919800000000
EMAIL:aarav@example.org
END:VCARD</code></pre>

<p>If your phone already has a saved Wi-Fi profile and you simply want to share it offline without typing the password manually, you can also view or generate it natively using the steps in our <a href="/how-to/see-saved-wifi-password-android-without-root-2026">saved Android Wi-Fi password guide</a>.</p>

<div class="callout">
  <strong>Clean Installation Path:</strong> Install Binary Eye or SecScanQR directly from F-Droid or via <a href="/apps/best-package-installer-manager-apps-android-shizuku-obtainium">Obtainium GitHub release tracking</a> so you receive signed updates directly from the developer without ad-supported Play Store clones slipping into search results.
</div>

<h3>Checking Default QR Handlers in Android System Settings</h3>
<p>Note that many OEM camera apps (Pixel Camera, Samsung Camera, HyperOS Camera) include a built-in QR chip in the viewfinder that bypasses Binary Eye unless disabled. For sensitive scans—such as unfamiliar payment stickers, courier labels, or WhatsApp screenshot attachments—leave your camera's auto-QR popup off or launch Binary Eye / SecScanQR directly from a home-screen shortcut or Quick Settings tile so every payload passes through raw URI inspection first.</p>

<h2>8. Which Open-Source QR Scanner Should You Choose?</h2>
<ul>
  <li><strong>Choose Binary Eye</strong> if you want the fastest multi-format scanner (including inverted QR, Aztec, and DataMatrix), full raw metadata inspection, and lossless SVG/PNG offline QR creation.</li>
  <li><strong>Choose SecScanQR</strong> if you prefer a lightweight daily scanner with searchable local history and zero visual complexity.</li>
  <li><strong>Choose SECUSO Privacy Friendly QR Scanner</strong> for parents, kids, or shared devices where clear visual phishing warnings before launching calls, SMS, or URLs matter most.</li>
</ul>
""",
    },
    {
        "id": 661,
        "slug": "best-android-voice-memo-speech-notes-apps-fossify-voice-recorder-futo",
        "title": "Best Offline Android Voice Memo & Speech-to-Text Apps: FUTO Voice Input vs Whisper Board vs Fossify Voice Recorder vs axet Audio Recorder (2026)",
        "metaTitle": "Best Offline Android Voice Notes & Whisper Apps: FUTO vs Fossify",
        "metaDescription": "Dictate and record memos without Google cloud uploads. Compare FUTO Voice Input, Whisper Board, Fossify Voice Recorder, and axet Audio Recorder on OPUS & RAM.",
        "metaKeywords": "futo voice input android, fossify voice recorder, whisper board android offline, audio recorder axet android, offline whisper tiny vs base ram, opus vs m4a voice memo bitrate, android scoped storage voice recorder, local speech to text android",
        "description": "Default Android voice keyboards and cloud memo apps stream your spoken thoughts to remote Google or vendor servers for transcription, raising privacy risks and failing completely in dead zones. This technical guide compares four local-first Android voice tools: FUTO Voice Input for system-wide offline Whisper dictation inside any app, Whisper Board for dedicated local audio-to-text notes, Fossify Voice Recorder for clean zero-network M4A/OGG captures, and Audio Recorder (axet) for low-level OGG/OPUS/FLAC encoding with silence skipping. Covers OPUS versus M4A bitrate math, Snapdragon/Dimensity Whisper Tiny vs Base RAM tradeoffs, and Android scoped storage workflows.",
        "excerpt": "Dictating quick reminders, meeting notes, or interview audio on Android usually triggers a silent trade: Google Voice Typing and proprietary cloud recorders send raw microphone audio over the network to transcribe speech. Moving to open-source, on-device voice tools keeps sensitive recordings strictly on your flash storage while working seamlessly offline. We compare FUTO Voice Input, Whisper Board, Fossify Voice Recorder, and Audio Recorder (axet) across OPUS and M4A bitrate efficiency, silence skipping, Android scoped storage permissions, and real-world Whisper Tiny versus Base speed and RAM usage on Snapdragon and Dimensity processors.",
        "publishedAt": "2026-12-08T04:05:00.000Z",
        "updatedAt": "2026-12-08T04:05:00.000Z",
        "category": CATEGORY,
        "tags": ["FUTO Voice Input", "Fossify Voice Recorder", "Whisper", "OPUS", "Offline Speech", "Android"],
        "author": ADITYA,
        "altImage": "Four-stage offline Android voice recording and Whisper transcription pipeline covering mic capture, OPUS/M4A encoding, on-device Whisper inference, and Markdown note export",
        "svg_badge": "OFFLINE VOICE & STT",
        "svg_title_1": "Offline Android Voice Memo",
        "svg_title_2": "& Speech-to-Text Apps",
        "svg_sub_1": "Compare FUTO Voice Input, Whisper Board, Fossify Voice Recorder, and axet",
        "svg_sub_2": "across OPUS/M4A bitrates, silence skip, and Whisper Tiny vs Base RAM loads.",
        "svg_cards": [
            {
                "title": "FUTO Voice Input",
                "sub": "System-Wide Whisper IME",
                "b1": "Works inside any Android app",
                "b2": "Offline Tiny/Small Whisper",
                "b3": "Zero cloud audio uploads",
            },
            {
                "title": "Whisper Board",
                "sub": "Local STT Note Pad",
                "b1": "Record & transcribe in-app",
                "b2": "Export Markdown or plain text",
                "b3": "Offline GGML/ONNX models",
            },
            {
                "title": "Fossify & axet",
                "sub": "Pure Local Recorders",
                "b1": "Fossify: zero net + M4A/OGG",
                "b2": "axet: OPUS/FLAC + silence skip",
                "b3": "Scoped storage clean saves",
            },
        ],
        "diagram_title": "Local-First Android Voice Recording & Whisper Pipeline",
        "diagram_subtitle": "Balancing OPUS/M4A storage efficiency, scoped storage access, and on-device Whisper RAM budgets",
        "diagram_steps": [
            {
                "title": "1. Mic Capture",
                "line1": "16kHz-48kHz PCM via",
                "line2": "RECORD_AUDIO (zero net)",
                "metric": "Zero Cloud Stream",
            },
            {
                "title": "2. Codec & Skip",
                "line1": "Encode 32-64kbps OPUS/M4A",
                "line2": "with optional silence skip",
                "metric": "~14 MB / Hour Audio",
            },
            {
                "title": "3. Whisper Local",
                "line1": "Run Tiny (39M) or Base",
                "line2": "(74M) on ARM NEON/Vulkan",
                "metric": "150-500 MB Peak RAM",
            },
            {
                "title": "4. Note Export",
                "line1": "Inject via IME or save",
                "line2": "to scoped Documents/Notes",
                "metric": "100% Private Notes",
            },
        ],
        "diagram_takeaway": "Pair FUTO Voice Input (Tiny/Base) for live dictation with Fossify or axet OPUS for long memos.",
        "faq": [
            {
                "title": "Does FUTO Voice Input work inside WhatsApp, Signal, Obsidian, and Termux?",
                "description": "Yes. FUTO Voice Input registers as an Android Input Method Editor (IME) voice service, meaning you can invoke it from the keyboard globe/mic key inside any Android app—or integrate it directly inside FUTO Keyboard or FlorisBoard/HeliBoard—with 100% offline Whisper inference."
            },
            {
                "title": "How much RAM and storage do Whisper Tiny vs Base models use on Android?",
                "description": "Quantized Whisper Tiny (39M parameters) occupies roughly 45 to 75 MB on disk and peaks around 180 to 250 MB of RAM during inference, running faster than real time even on budget Snapdragon 6-series or Dimensity 6000 chips. Whisper Base (74M parameters) uses roughly 85 to 145 MB on disk and 300 to 480 MB of RAM while cutting word error rates noticeably on technical terms and accents."
            },
            {
                "title": "Should I record voice memos in OPUS, OGG, M4A (AAC), or WAV?",
                "description": "For spoken voice memos, OPUS at 32–48 kbps delivers crystal-clear speech in roughly 14–22 MB per hour, outperforming 128 kbps MP3. Choose M4A (AAC) at 64–96 kbps if you need universal playback on iPhones and macOS Finder without extra codecs, and reserve uncompressed WAV/FLAC only for music or field mastering."
            },
            {
                "title": "Why does axet Audio Recorder require Storage Access Framework (SAF) folder selection?",
                "description": "Android 11+ scoped storage restricts arbitrary filesystem writes outside app sandboxes. Audio Recorder (axet) uses Android's Storage Access Framework so you explicitly pick a folder (such as Recordings/Memos) where your OGG/OPUS/FLAC files survive even if the app is uninstalled."
            },
            {
                "title": "What is the difference between Fossify Voice Recorder and Whisper Board?",
                "description": "Fossify Voice Recorder is strictly a lightweight, zero-internet-permission audio recorder capturing M4A/OGG/MP3 files with waveform previews and a home-screen widget. Whisper Board bundles on-device Whisper speech-to-text models specifically to capture voice notes and turn them into editable, exportable text memos offline."
            }
        ],
        "html": r"""
<p class="lead">Using Google's default voice typing or cloud-synced memo recorders means streaming raw microphone audio—private thoughts, client calls, medical reminders, and passwords spoken aloud—over cellular networks to remote transcription clusters. When connectivity drops in subways or rural areas, cloud dictation stalls completely. Switching to on-device Android speech tools gives you instant, private transcription and clean audio captures without remote servers. Here, we compare <strong>FUTO Voice Input</strong>, <strong>Whisper Board</strong>, <strong>Fossify Voice Recorder</strong>, and <strong>Audio Recorder (axet)</strong> across <code>OPUS</code> vs <code>M4A</code> bitrate efficiency, silence skipping, scoped storage permissions, and Whisper Tiny versus Base speeds on Snapdragon and Dimensity phones.</p>

<h2>1. Cloud Dictation vs. On-Device Whisper Architecture</h2>
<p>Traditional Android speech-to-text works by opening a persistent HTTPS/gRPC audio stream inside Google Services, streaming 16 kHz PCM chunks to server-side ASR (Automatic Speech Recognition) models, and returning interim text packets. Even when Android downloads a tiny offline pack, telemetry and fallback network calls frequently remain active inside proprietary keyboards.</p>
<p>Modern ARMv8/ARMv9 smartphone SoCs—equipped with FP16/dot-product NEON instructions and fast LPDDR5 RAM—now run quantized OpenAI <strong>Whisper</strong> (or whisper.cpp GGML/ONNX) models entirely inside local memory. If you pair a local voice input engine with an <a href="/apps/best-open-source-keyboard-apps-android-no-internet">open-source Android keyboard with zero internet permission</a>, not a single spoken syllable leaves your phone.</p>

<figure class="my-6 diagram-figure">
  <img src="/posts/best-android-voice-memo-speech-notes-apps-fossify-voice-recorder-futo-diagram.svg" alt="Four-stage offline Android voice recording and Whisper transcription pipeline covering mic capture, OPUS/M4A encoding, on-device Whisper inference, and Markdown note export" width="1200" height="460" />
  <figcaption>On-device Android voice workflow: zero-network mic capture, compact OPUS/M4A storage with silence skipping, local Whisper inference, and clean text export.</figcaption>
</figure>

<h2>2. FUTO Voice Input: System-Wide Offline Whisper Inside Any App</h2>
<p>Built by the independent FUTO organization (source-available, audited, zero ads, and offline-first), <strong>FUTO Voice Input</strong> solves the biggest limitation of standalone transcription apps: it acts as a system-wide Android voice IME.</p>
<ul>
  <li><strong>Dictate Directly Into Any Text Field:</strong> Tap the microphone switch on FUTO Keyboard, HeliBoard, or Android's IME switcher inside Signal, Obsidian, WhatsApp, or Firefox, and FUTO Voice Input captures your speech, runs local Whisper inference, and inserts punctuated text directly at the cursor.</li>
  <li><strong>Automatic Punctuation &amp; Multi-Language Support:</strong> Unlike older PocketSphinx offline engines that spit out unpunctuated run-on words, Whisper models infer commas, periods, question marks, and mixed technical vocabulary naturally.</li>
  <li><strong>Hardware Acceleration &amp; Model Selection:</strong> You can pick compact English-only or multilingual Whisper Tiny/Base/Small packs inside FUTO settings, balancing accuracy against inference latency depending on your phone's SoC. (For desktop and long-form batch audio workflows, see our <a href="/apps/best-voice-transcription-whisper-apps-offline-speech-to-text">offline Whisper AI transcription guide</a>.)</li>
</ul>

<h2>3. Whisper Board: Dedicated Speech-to-Text Note Pad</h2>
<p>Where FUTO Voice Input focuses on live keyboard dictation into other apps, <strong>Whisper Board</strong> is a dedicated local-first speech note pad built around whisper.cpp. It works best when you want to ramble for three minutes during a walk, keep the audio clip attached, and transcribe it cleanly in one pass.</p>
<ul>
  <li><strong>Audio + Transcript Pairing:</strong> Record clips directly inside the app (or share an existing <code>.wav</code>/<code>.m4a</code> voice note to it) and inspect the resulting text block right alongside playback controls.</li>
  <li><strong>Clean Markdown &amp; PKM Export:</strong> Copy or share finished transcripts straight into local knowledge vaults—a smooth workflow if you use tools from our <a href="/apps/best-markdown-knowledge-base-apps-android-obsidian-logseq">Obsidian, Logseq, and Markor Markdown notes guide</a>.</li>
  <li><strong>Zero Account Lock-In:</strong> Models download once into app-private storage; afterward, airplane mode works identically to full Wi-Fi.</li>
</ul>

<h2>4. Fossify Voice Recorder: Minimal Zero-Internet Audio Capture</h2>
<p>Sometimes you do not need AI transcription at all—you want an ultra-reliable recorder for lectures, interviews, or song ideas that boots in half a second and never touches the internet. <strong>Fossify Voice Recorder</strong> (GPLv3, F-Droid) omits <code>INTERNET</code> permissions completely and delivers clean Material You ergonomics.</p>
<ul>
  <li><strong>Clean Formats &amp; Bitrates:</strong> Captures standard <code>.m4a</code> (AAC), <code>.ogg</code>, or <code>.mp3</code> with selectable sample rates and bitrates, ensuring instant playback across Windows, macOS, and iPhones without codec headaches.</li>
  <li><strong>Home Screen One-Tap Widget:</strong> Drop a 1x1 record widget onto your launcher to start capturing within 1 second from unlock.</li>
  <li><strong>Scoped Storage Compliant:</strong> Saves recordings cleanly into Android's standard <code>Music/Recordings</code> or a chosen SAF folder, avoiding hidden app-private lock-ins.</li>
</ul>

<h2>5. Audio Recorder (axet): OPUS Compression, Silence Skip &amp; Raw Control</h2>
<p>Maintained by developer <em>axet</em> on F-Droid and GitLab, <strong>Audio Recorder</strong> is the Swiss Army knife for long-duration captures—such as multi-hour university lectures, sleep/snore checks, or field interviews where storage and battery matter.</p>
<ul>
  <li><strong>Native OPUS &amp; FLAC Encoding:</strong> Unlike basic recorders limited to AAC, axet encodes directly to <code>.opus</code>, <code>.ogg</code> (Vorbis), <code>.flac</code>, or <code>.wav</code>. Speech encoded in OPUS at 32 kbps sounds cleaner than 96 kbps MP3 while consuming only ~14.4 MB per hour.</li>
  <li><strong>Hardware-Friendly Silence Skipping:</strong> Enable threshold-based silence skipping so dead air between speakers pauses file writes automatically—turning a 3-hour meeting into 48 minutes of dense, reviewable speech.</li>
  <li><strong>Explicit Scoped Storage (SAF) Selection:</strong> During initial setup, choose an external folder via Android's Storage Access Framework (<code>SAF</code>) so recordings land in a Syncthing-watched directory for automatic PC backup.</li>
</ul>

<h2>6. Voice Memo &amp; Offline Speech Comparison Table</h2>
<table>
  <thead>
    <tr>
      <th>App</th>
      <th>Primary Role</th>
      <th>Codecs / Models</th>
      <th>Silence Skip</th>
      <th>Network Access</th>
      <th>Best Hardware Fit</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>FUTO Voice Input</strong></td>
      <td>System-wide voice IME</td>
      <td>Whisper Tiny / Base / Small</td>
      <td>Auto VAD endpointing</td>
      <td>Optional model download only</td>
      <td>Any 4GB+ RAM phone (Tiny/Base)</td>
    </tr>
    <tr>
      <td><strong>Whisper Board</strong></td>
      <td>Offline audio-to-text notes</td>
      <td>GGML Whisper models</td>
      <td>VAD trim supported</td>
      <td>Optional model download only</td>
      <td>6GB+ RAM for smooth Base/Small</td>
    </tr>
    <tr>
      <td><strong>Fossify Voice Recorder</strong></td>
      <td>Simple zero-net recorder</td>
      <td>M4A (AAC), OGG, MP3</td>
      <td>No</td>
      <td>None (Zero permission)</td>
      <td>Runs smoothly on any Android</td>
    </tr>
    <tr>
      <td><strong>Audio Recorder (axet)</strong></td>
      <td>Power long-form recorder</td>
      <td>OPUS, OGG, FLAC, WAV, M4A</td>
      <td>Yes (dB threshold)</td>
      <td>None (Zero permission)</td>
      <td>Ideal for 3+ hour lecture captures</td>
    </tr>
  </tbody>
</table>

<h3>Integrating FUTO Voice Input With HeliBoard, FlorisBoard &amp; Stock Keyboards</h3>
<p>You do not have to abandon your favorite open-source keyboard to gain offline Whisper dictation. After installing FUTO Voice Input, open <strong>Android Settings &gt; System &gt; Keyboard &gt; On-screen keyboard</strong> and enable <strong>FUTO Voice Input</strong>. Inside HeliBoard or FlorisBoard, map the microphone or toolbar voice action to Android's Voice Input subtype—tapping the mic key hands audio capture straight to FUTO's local Whisper engine, displays a live waveform overlay, and commits the finalized string directly back into your active text box without switching apps.</p>

<h2>7. OPUS vs. M4A Bitrate Math &amp; Whisper Tiny vs. Base Benchmarks</h2>
<p>Choosing the right codec and Whisper model prevents sluggish transcriptions, Whisper silence hallucinations, and bloated storage folders:</p>
<ul>
  <li><strong><code>OPUS</code> (32–48 kbps) vs. <code>M4A/AAC</code> (64–96 kbps):</strong> OPUS switches dynamically between its SILK speech layer and CELT music layer, preserving crisp consonant intelligibility at 32 kbps (~14.4 MB/hour). Use <code>OPUS</code> in axet for long personal archives and lecture recordings; use <code>M4A</code> in Fossify Voice Recorder at 64–96 kbps (~29–43 MB/hour) when emailing clips to iPhone or corporate Windows colleagues who lack OPUS associations. If you edit recordings later, check our <a href="/apps/best-audio-editor-voice-recorder-apps-android-lossless">lossless Android audio editors guide</a>.</li>
  <li><strong>Whisper Tiny (39M) vs. Base (74M) on Snapdragon &amp; Dimensity:</strong> On mid-range chips like Snapdragon 7s Gen 2 or MediaTek Dimensity 7200, quantized (Q5_0 / Q8_0) <strong>Whisper Tiny</strong> consumes roughly 180–250 MB of RAM and transcribes a 20-second voice clip in ~1.2–2.0 seconds—virtually instantaneous for chat replies. <strong>Whisper Base</strong> uses ~320–480 MB of RAM and takes ~2.5–4.5 seconds for the same 20-second clip, noticeably reducing misheard proper nouns and regional accents. Reserve <strong>Small (244M)</strong> (800 MB–1.2 GB RAM) for 8 GB+ phones processing pre-recorded notes where accuracy beats speed.</li>
  <li><strong>Preventing Silence Hallucinations With VAD:</strong> Raw Whisper decoders can output phantom phrases like <em>Thank you for watching</em> during long silent pauses. Both FUTO Voice Input and Whisper Board mitigate this with Voice Activity Detection (VAD) energy gates that strip silent frames before feeding 30-second Mel-spectrogram windows into the encoder.</li>
</ul>

<h3>Whisper Input Sampling &amp; Background Noise Tips</h3>
<p>Because Whisper neural encoders expect clean 16 kHz mono PCM frames, holding your phone 15–20 cm from your mouth or plugging in a basic wired USB-C lavalier microphone cuts background wind and traffic artifacts dramatically—reducing inference errors on Tiny and Base models without needing larger Small or Medium weights. Avoid aggressive Bluetooth HFP (Hands-Free Profile) narrowband 8 kHz mics when recording long voice memos; Android's internal bottom MEMS microphone yields noticeably sharper sibilants for local Whisper transcription.</p>

<h2>8. Scoped Storage, Mic Privacy Indicators &amp; Diagnostic Checks</h2>
<p>On Android 12–15, any background or foreground recording activates the green microphone privacy pill in the status bar. If your voice recorder captures dead silence or fails to save files after a system update, verify two OS policies:</p>
<ol>
  <li><strong>Check System Mic Access &amp; App Op Permissions:</strong> Confirm the system-wide Microphone quick-setting tile is enabled and review our walkthrough on <a href="/how-to/how-to-fix-android-microphone-not-working-calls-voice-notes-lint-mic-access">fixing Android microphone access and lint/sensor blocks</a>.</li>
  <li><strong>Re-Grant Scoped Storage Tree URI:</strong> If axet or Fossify throws a write error after moving folders, open app settings and re-pick the destination folder via the Android document picker so Android refreshes the persisted <code>MANAGE_DOCUMENTS</code> URI grant.</li>
</ol>

<pre><code># Verify microphone runtime permission and active IME services via ADB
adb shell ime list -s
adb shell appops get org.fossify.voicerecorder RECORD_AUDIO

# Convert an axet .opus archive to 16kHz mono WAV locally (via Termux ffmpeg) for Whisper batching
ffmpeg -i memo_lecture.opus -ar 16000 -ac 1 -c:a pcm_s16le memo_16k.wav</code></pre>

<div class="callout">
  <strong>Battery &amp; Local Sync Tip for Long Captures:</strong> During multi-hour lectures in Fossify Voice Recorder or axet Audio Recorder, set the app's battery mode to <strong>Unrestricted</strong> so OEM memory managers do not kill the recording service mid-session when the screen stays off for 90 minutes. Point your chosen Scoped Storage output directory to a folder synced locally over Wi-Fi via Syncthing so your Linux, Windows, or Mac workstation receives compressed <code>.opus</code> or <code>.m4a</code> files automatically—letting you archive lectures or run larger desktop Whisper Medium/Large-v3 passes without ever uploading personal recordings to third-party cloud transcription servers.
</div>

<h2>9. Which Offline Voice Setup Fits Your Workflow?</h2>
<ul>
  <li><strong>Install FUTO Voice Input</strong> if you want fast, private speech-to-text across every messaging, email, and note app on your phone without touching Google servers—especially when paired with HeliBoard or FUTO Keyboard.</li>
  <li><strong>Install Whisper Board</strong> if you prefer recording dedicated thought memos offline, keeping the original audio clip attached, and exporting clean transcribed paragraphs to Markdown vaults.</li>
  <li><strong>Install Fossify Voice Recorder</strong> for a zero-internet, half-second M4A capture widget, or choose <strong>Audio Recorder (axet)</strong> if you need high-efficiency OPUS bitrates, FLAC archiving, and dB-threshold silence skipping for multi-hour recordings.</li>
</ul>
""",
    },
]


if __name__ == "__main__":
    svg_errs = check_svg_limits(POSTS)
    meta_errs = check_meta_and_word_counts(POSTS)
    if svg_errs or meta_errs:
        sys.exit(1)
    save_batch(POSTS, PLANNED_ROUTES)
