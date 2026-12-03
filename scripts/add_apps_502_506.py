import json
import os
import re
import sys

sys.path.append(os.path.abspath("scripts"))
from rich_post_helper import save_batch

with open("scripts/planned_routes_30.json", encoding="utf-8") as fp:
    planned_routes = json.load(fp)


def check_svg_limits(posts):
    errors = []
    for p in posts:
        w = len(re.sub(r"<[^>]*>", " ", p["html"]).split())
        print(f"Pre-check #{p['id']}: {w} words")
        pid = p["id"]
        if len(p["svg_badge"]) > 22: errors.append(f"{pid} svg_badge: {len(p['svg_badge'])}")
        if len(p["svg_title_1"]) > 38: errors.append(f"{pid} svg_title_1: {len(p['svg_title_1'])}")
        if len(p["svg_title_2"]) > 38: errors.append(f"{pid} svg_title_2: {len(p['svg_title_2'])}")
        if len(p["svg_sub_1"]) > 78: errors.append(f"{pid} svg_sub_1: {len(p['svg_sub_1'])}")
        if len(p["svg_sub_2"]) > 78: errors.append(f"{pid} svg_sub_2: {len(p['svg_sub_2'])}")
        for idx, c in enumerate(p["svg_cards"]):
            if len(c["title"]) > 18: errors.append(f"{pid} card {idx} title: {len(c['title'])}")
            if len(c["sub"]) > 24: errors.append(f"{pid} card {idx} sub: {len(c['sub'])}")
            for bk in ("b1", "b2", "b3"):
                if len(c[bk]) > 32: errors.append(f"{pid} card {idx} {bk}: {len(c[bk])}")
        if len(p["diagram_title"]) > 65: errors.append(f"{pid} diagram_title: {len(p['diagram_title'])}")
        if len(p["diagram_subtitle"]) > 95: errors.append(f"{pid} diagram_subtitle: {len(p['diagram_subtitle'])}")
        if len(p["diagram_takeaway"]) > 95: errors.append(f"{pid} diagram_takeaway: {len(p['diagram_takeaway'])}")
        for idx, s in enumerate(p["diagram_steps"]):
            if len(s["title"]) > 20: errors.append(f"{pid} step {idx} title: {len(s['title'])}")
            if len(s["line1"]) > 29: errors.append(f"{pid} step {idx} line1: {len(s['line1'])}")
            if len(s["line2"]) > 29: errors.append(f"{pid} step {idx} line2: {len(s['line2'])}")
            if len(s["metric"]) > 25: errors.append(f"{pid} step {idx} metric: {len(s['metric'])}")
    if errors:
        raise AssertionError("SVG limit errors:\n" + "\n".join(errors))


posts = [
    {
        "id": 502,
        "slug": "best-open-source-finance-split-bill-apps-spliit-splitwise-alternatives",
        "title": "Best Free Splitwise Alternatives Without Daily Limits or Ads: Spliit, Cospend & Tricount Privacy Audit (2026)",
        "metaTitle": "Best Free Splitwise Alternatives Without Ads or Daily Limits (2026)",
        "metaDescription": "Replace Splitwise's daily expense cap and Tricount's mandatory account tracking with Spliit, Nextcloud Cospend + MoneyBuster, and I Hate Money. Full privacy audit and Docker setup.",
        "metaKeywords": "spliit vs splitwise, best free splitwise alternatives 2026, nextcloud cospend moneybuster, tricount privacy audit, open source bill splitting app, self hosted expense splitter",
        "excerpt": "Splitwise's 3-expense daily cap and 10-second ad delays break group travel and roommate budgets, while Tricount now pushes mandatory logins and fintech cross-selling. Spliit, Cospend, and I Hate Money solve group debt math cleanly with zero limits.",
        "description": "Technical comparison and privacy audit of Splitwise and Tricount alternatives in 2026, covering Spliit, Nextcloud Cospend with MoneyBuster, and I Hate Money.",
        "publishedAt": "2026-12-03T04:00:00.000Z",
        "updatedAt": "2026-12-03T04:00:00.000Z",
        "category": {"name": "Apps", "slug": "apps"},
        "tags": ["Open Source", "Personal Finance", "Splitwise Alternative", "Self-Hosted", "Privacy"],
        "author": {"name": "Aditya Yogi", "slug": "aditya-yogi"},
        "altImage": "Architecture diagram comparing Spliit, Cospend, and Splitwise group debt simplification and privacy boundaries",
        "svg_badge": "FINANCE APPS 2026",
        "svg_title_1": "Splitwise Alternatives Audited",
        "svg_title_2": "Spliit vs Cospend vs Tricount",
        "svg_sub_1": "Eliminate daily entry caps, ad timers, and mandatory fintech sign-ups",
        "svg_sub_2": "with open-source ledgers, offline mobile sync, and clean CSV exports.",
        "svg_cards": [
            {
                "title": "Spliit",
                "sub": "No-Login Web & Docker",
                "b1": "MIT Next.js + PostgreSQL",
                "b2": "Shareable URL, zero sign-up",
                "b3": "Unlimited entries & receipts",
            },
            {
                "title": "Cospend + Client",
                "sub": "Offline Mobile & Sync",
                "b1": "Nextcloud app + MoneyBuster",
                "b2": "Active member date ranges",
                "b3": "Works offline, syncs later",
            },
            {
                "title": "Zero Ad Quotas",
                "sub": "Clean Debt Graph",
                "b1": "No 10-second ad interstitials",
                "b2": "Greedy min-transfer settling",
                "b3": "Full CSV & JSON ownership",
            },
        ],
        "diagram_title": "Private Group Expense Splitting Pipeline (Spliit & Cospend)",
        "diagram_subtitle": "How open-source splitters replace ad-driven servers with local math and minimal transfers",
        "diagram_takeaway": "Group bill math needs a shared ledger and greedy net-balance solver, not bank telemetry.",
        "diagram_steps": [
            {
                "title": "1. Zero-Login Entry",
                "line1": "Open group URL or local",
                "line2": "MoneyBuster offline cache",
                "metric": "0 Mandatory Logins",
            },
            {
                "title": "2. Weighted Split",
                "line1": "Equal, shares, % or exact",
                "line2": "with member active dates",
                "metric": "Multi-Currency Ready",
            },
            {
                "title": "3. Net Balance Graph",
                "line1": "Compute per-person sum",
                "line2": "and match top debtor/creditor",
                "metric": "N-1 Max Transfers",
            },
            {
                "title": "4. Export & Settle",
                "line1": "Settle via UPI/bank transfer",
                "line2": "and archive CSV/JSON dump",
                "metric": "100% Data Portability",
            },
        ],
        "faq": [
            {
                "title": "Is Spliit really free with no daily expense limit?",
                "description": "Yes. Spliit is MIT-licensed open-source software. Both the official community-hosted spliit.app instance and self-hosted Docker deployments impose zero daily expense limits, zero ad countdowns, and zero mandatory user accounts."
            },
            {
                "title": "What happens if someone guesses my Spliit group link?",
                "description": "Spliit generates a high-entropy random group ID (such as a 21-character nanoid) rather than sequential numbers. Anyone with the exact URL can view and edit the group, which makes onboarding effortless for trips, though highly sensitive household ledgers belong on a password-protected Cospend/Nextcloud instance or self-hosted Spliit behind authentication."
            },
            {
                "title": "Can I migrate my existing groups and balances out of Splitwise?",
                "description": "Yes. Open each active Splitwise group on the web dashboard, choose Export as Spreadsheet (.csv), and record either the final simplified net balances as an opening balance entry in Spliit/Cospend or import the CSV directly into Spliit's experimental importer or Cospend's CSV import tool."
            },
            {
                "title": "Why do privacy advocates warn against Tricount in 2026?",
                "description": "Following its acquisition by European neobank bunq, newer Tricount releases require creating an account before participating in shared groups and embed banking upsells and analytics SDKs, stripping away the anonymous zero-account simplicity that originally made Tricount popular."
            }
        ],
        "html": """
<p>Splitting rent, utility bills, or a five-day road trip used to take thirty seconds: log the dinner receipt, divide by four, and settle up at the end of the month. Over the last two years, however, the two largest consumer bill-splitting apps turned basic arithmetic into a friction-filled upsell funnel. Splitwise now caps free accounts at a handful of daily expenses—often blocking a travel group mid-afternoon right when someone tries to log fuel, toll booths, and lunch—while injecting ten-second countdown ads before every entry. Meanwhile, Tricount shifted under bunq ownership toward mandatory user accounts, fintech cross-promotions, and third-party tracking SDKs.</p>

<p>Nothing in group expense splitting justifies subscription rent or telemetry harvesting. Under the hood, shared expense apps perform two trivial operations: storing a ledger of weighted transactions and running a greedy net-balance solver that reduces circular IOUs into at most <em>N &minus; 1</em> final bank or UPI transfers. Moving your group ledger to open-source tools like <strong>Spliit</strong>, <strong>Nextcloud Cospend + MoneyBuster</strong>, or <strong>I Hate Money</strong> eliminates daily caps permanently and gives you full ownership of your financial history.</p>

<figure class="my-6"><img src="/posts/best-open-source-finance-split-bill-apps-spliit-splitwise-alternatives-diagram.svg" alt="Four-stage group bill splitting workflow showing zero-account entry, weighted splits, greedy debt simplification, and CSV export" width="1200" height="460" /><figcaption>How open-source splitters calculate minimum-transfer settlements without mandatory user accounts, daily entry quotas, or ad-tech trackers.</figcaption></figure>

<h2>1. Privacy &amp; Friction Audit: Why Splitwise &amp; Tricount Broke Trust</h2>
<p>Before installing a replacement, it helps to examine what went wrong in the mainstream options so you do not trade one lock-in trap for another:</p>
<ul>
  <li><strong>Splitwise Free Tier Quotas:</strong> Restricting free users to roughly 3–4 logged expenses per 24-hour rolling window breaks real-world group vacations. A single day with breakfast, metro tickets, museum entry, coffee, and dinner hits the wall, forcing one person to track receipts in Apple Notes until midnight or pay a recurring monthly subscription just to do addition.</li>
  <li><strong>Ad Delays &amp; Receipt OCR Paywalls:</strong> Even within the daily quota, Splitwise forces countdown overlays before saving transactions and locks itemized receipt scanning and currency conversion behind Splitwise Pro.</li>
  <li><strong>Tricount Account Wall &amp; Telemetry:</strong> Historically, Tricount's killer feature was sending a plain link to friends who had no app account. Newer builds push account creation, store behavioral analytics tied to your email/phone, and promote bunq financial cards directly inside trip screens.</li>
  <li><strong>Zero Bank-SMS Scraping Needed:</strong> Unlike shady expense trackers on the Play Store that demand invasive <code>READ_SMS</code> or notification permissions, group splitters only need manual amounts or optional photo receipts—making them far safer than ad-supported <a href="/apps/best-budget-expense-tracker-apps-india-no-sms-permission">expense trackers that spy on your bank SMS</a>.</li>
</ul>

<h2>2. Spliit: The Best Zero-Friction Splitwise Replacement</h2>
<p><strong>Spliit</strong> (MIT license, built with Next.js, TypeScript, Prisma, and PostgreSQL) replicates Splitwise's cleanest workflows without requiring any group member to register an account, verify an email, or install a proprietary binary.</p>

<h3>Why Spliit Wins for Trips &amp; Casual Groups</h3>
<ul>
  <li><strong>Shareable Cryptographic URL:</strong> Creating a group generates a unique unguessable URL (e.g., <code>https://spliit.app/groups/x9K2m...</code>). Drop that link in your WhatsApp or Signal trip chat, and everyone can immediately add expenses from any mobile browser or install it as a Progressive Web App (PWA) on iOS and Android home screens.</li>
  <li><strong>Flexible Split Modes:</strong> Divide bills equally, by exact currency amounts, by percentages, or by uneven shares (for example, assigning 2 shares to a couple sharing a hotel room and 1 share to solo travelers, or excluding a vegetarian friend from a steakhouse line item).</li>
  <li><strong>Local-First Receipt Photos &amp; Categories:</strong> Attach receipt photos (stored on S3-compatible object storage or local disk on self-hosted instances) and categorize spending across lodging, transport, groceries, and dining.</li>
  <li><strong>Automated Debt Simplification:</strong> Spliit computes net balances across all participants and proposes the minimum number of reimbursement transfers rather than making everyone pay everyone else separately.</li>
  <li><strong>Splitwise Import &amp; CSV Export:</strong> Export any group cleanly to CSV or JSON at any time, or migrate active Splitwise spreadsheets without starting from scratch.</li>
</ul>

<h3>Self-Hosting Spliit with Docker Compose</h3>
<p>While the public <code>spliit.app</code> instance is free and open-source, families or privacy-conscious roommate groups can run their own private instance on a $5 VPS or home mini-PC in two minutes:</p>
<pre><code>services:
  postgres:
    image: postgres:16-alpine
    restart: unless-stopped
    environment:
      POSTGRES_USER: spliit
      POSTGRES_PASSWORD: change_this_strong_password
      POSTGRES_DB: spliit
    volumes:
      - spliit_pgdata:/var/lib/postgresql/data

  spliit:
    image: ghcr.io/spliit-app/spliit:latest
    restart: unless-stopped
    depends_on:
      - postgres
    ports:
      - "3000:3000"
    environment:
      POSTGRES_PRISMA_URL: "postgresql://spliit:change_this_strong_password@postgres:5432/spliit"
      POSTGRES_URL_NON_POOLING: "postgresql://spliit:change_this_strong_password@postgres:5432/spliit"

volumes:
  spliit_pgdata:</code></pre>
<p>Put this container behind Caddy, Nginx, or a private mesh tunnel—our walkthrough on <a href="/apps/best-mesh-vpn-remote-access-apps-tailscale-zerotier-netbird">Tailscale, ZeroTier, and NetBird mesh VPNs</a> shows how roommates can access home-hosted web apps securely without exposing ports to the public internet.</p>

<h2>3. Nextcloud Cospend + MoneyBuster: Best Offline Mobile &amp; Roommate Ledger</h2>
<p>If Spliit's web-first model has one weakness, it is hiking trips or international flights where everyone lacks mobile data for 48 hours. When offline mobile entry matters most, pair <strong>Cospend</strong> (an AGPLv3 Nextcloud app) with <strong>MoneyBuster</strong> (an open-source Android client available on F-Droid and Google Play).</p>

<h3>Standout Engineering Features in Cospend</h3>
<ul>
  <li><strong>Offline-First Android Queue:</strong> MoneyBuster stores every project locally on your phone using SQLite. Add expenses in airplane mode on a mountain trail or subway; the moment you regain Wi-Fi, MoneyBuster synchronizes deltas against your Nextcloud server with zero conflicts.</li>
  <li><strong>Member Active/Inactive Date Ranges:</strong> Crucial for long-term shared apartments. If a fourth roommate moves in on June 15 and another moves out August 1, Cospend scopes recurring and shared bills strictly to active dates without forcing you to archive the project and start over.</li>
  <li><strong>Recurring Bills &amp; Repeating Intervals:</strong> Automate monthly rent, fiber internet, or streaming bundles on a fixed day of the month so nobody forgets to log fixed household overhead.</li>
  <li><strong>Multi-Currency Conversion:</strong> Log expenses in Euros, Yen, or INR within the same project using automatic or custom exchange rates settled back into your home currency.</li>
  <li><strong>Zero Public Link Exposure:</strong> Access can be locked behind Nextcloud user authentication or password-protected project tokens, making it far stronger for sensitive multi-year household finances.</li>
</ul>
<p>If you already run Nextcloud for file sync—see our comparison of <a href="/apps/best-open-source-cloud-sync-apps-android-syncthing-nextcloud">Syncthing vs Nextcloud decentralized file sync</a>—installing Cospend takes one click inside Nextcloud's <em>Apps &rarr; Organization</em> catalog. Even without Nextcloud, MoneyBuster also supports standalone local-only projects or syncing against an <strong>I Hate Money</strong> backend.</p>

<h2>4. I Hate Money &amp; Settle Up: Minimalist &amp; Hybrid Options</h2>
<ul>
  <li><strong>I Hate Money (BSD-3-Clause, Python/Flask):</strong> One of the oldest self-hosted web splitters, built specifically for dead-simple roommate pots. You enter a project name, private code, and email, then share the project link and passcode. It pairs cleanly with MoneyBuster on Android, though its web UI lacks Spliit's modern receipt uploads and split-by-percentage polish.</li>
  <li><strong>Settle Up (Freemium, Closed Source):</strong> If your non-technical friends refuse anything without native iOS and Android Play Store polish and you do not want to self-host, Settle Up imposes no harsh 3-expense daily limit like Splitwise. However, it remains proprietary software with paid tiers for receipt attachments and recurring transactions, making Spliit or Cospend superior if privacy and open-source longevity matter.</li>
</ul>

<h2>Comparison Matrix: Splitwise Alternatives (2026)</h2>
<table>
  <thead>
    <tr>
      <th>App</th>
      <th>License &amp; Model</th>
      <th>Mandatory Account?</th>
      <th>Daily Expense Limit</th>
      <th>Offline Mobile App</th>
      <th>Self-Hostable?</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Spliit</strong></td>
      <td>MIT Open Source</td>
      <td>No (URL-based)</td>
      <td>Unlimited</td>
      <td>PWA (online sync)</td>
      <td>Yes (Docker / Next.js)</td>
    </tr>
    <tr>
      <td><strong>Cospend + MoneyBuster</strong></td>
      <td>AGPLv3 Open Source</td>
      <td>Optional (Nextcloud / PIN)</td>
      <td>Unlimited</td>
      <td>Yes (native Android)</td>
      <td>Yes (Nextcloud app)</td>
    </tr>
    <tr>
      <td><strong>I Hate Money</strong></td>
      <td>BSD-3-Clause FOSS</td>
      <td>No (project code)</td>
      <td>Unlimited</td>
      <td>Via MoneyBuster</td>
      <td>Yes (Docker / Python)</td>
    </tr>
    <tr>
      <td><strong>Tricount</strong></td>
      <td>Proprietary (bunq)</td>
      <td>Yes (newer versions)</td>
      <td>Unlimited (ads/upsells)</td>
      <td>Yes (iOS &amp; Android)</td>
      <td>No</td>
    </tr>
    <tr>
      <td><strong>Splitwise (Free)</strong></td>
      <td>Proprietary</td>
      <td>Yes (email/phone)</td>
      <td>Yes (~3–4/day + ad wait)</td>
      <td>Yes (throttled)</td>
      <td>No</td>
    </tr>
  </tbody>
</table>

<h2>How Debt Simplification Math Works (And When to Turn It Off)</h2>
<p>Suppose Alice pays $90 for groceries, Bob pays $30 for fuel, and Charlie pays $0 across a three-person weekend. Average share is $40 each. Alice is owed +$50, Bob is owed &minus;$10, and Charlie owes &minus;$40. Instead of Charlie paying Alice $13.33 and Bob $10 while Bob pays Alice $30 (three transfers), a greedy debt-simplification pass matches the largest net debtor (Charlie, &minus;$40) with the largest net creditor (Alice, +$50), then settles Bob's &minus;$10 directly to Alice—reducing three transfers to two.</p>

<p>There is one important edge case: in large friend groups of 8–12 people where two people never directly split anything (for example, Alice paid Bob's flight ticket while Charlie shared a hotel with Dave), aggressive debt simplification can ask Dave to reimburse Alice even though they never interacted. Both Spliit and Cospend compute clean net settlements, so let your group decide upfront whether to settle via simplified global transfers or keep side-expenses in separate sub-groups.</p>

<h2>Step-by-Step: Migrating Off Splitwise Without Losing History</h2>
<ol>
  <li><strong>Freeze New Entries:</strong> Agree in your group chat to stop logging new expenses in Splitwise after today's date.</li>
  <li><strong>Export Group CSVs:</strong> Log into Splitwise on a desktop browser (not the mobile app, which hides bulk export), open each active group, click the gear icon, and select <strong>Export as spreadsheet (.csv)</strong>. Keep those CSV files in your local archive.</li>
  <li><strong>Carry Over Net Balances Cleanly:</strong> Instead of re-typing 400 old transactions, note each member's current simplified balance from Splitwise (e.g., "Rahul owes Priya ₹1,450"). In your new Spliit or Cospend group, add a single opening adjustment expense titled <em>"Opening Balance from Splitwise"</em> paid by the creditor(s) so everyone starts with exact continuity.</li>
  <li><strong>Feed Your Personal Budget:</strong> Once your group settles up via bank transfer or UPI, log only your personal share inside an offline personal ledger like <a href="/apps/best-budget-finance-apps-android-actual-budget-firefly">Actual Budget or Cashew</a> rather than treating a group splitter as a lifetime net-worth tracker.</li>
  <li><strong>Install via F-Droid for Android:</strong> If choosing MoneyBuster, grab it from F-Droid alongside the other vetted tools in our <a href="/apps/best-open-source-android-apps-f-droid">essential F-Droid open-source apps guide</a> so automatic signature verification protects every update.</li>
</ol>

<h2>Security &amp; Threat Model Checklist</h2>
<ul>
  <li><strong>Never Put Sensitive Passwords or Bank Account Numbers in Expense Notes:</strong> URL-based apps like Spliit rely on capability URLs—anyone who forwards the browser link can read every title and note inside that group.</li>
  <li><strong>Use Self-Hosted Auth for Roommate Leases:</strong> If your household ledger tracks rent deposits, utility account numbers, or multi-year shared assets, deploy Nextcloud Cospend behind user accounts and HTTPS rather than an anonymous public URL.</li>
  <li><strong>Back Up Your Ledger Monthly:</strong> Schedule a weekly PostgreSQL dump (`pg_dump`) for self-hosted Spliit or download the CSV export once a month after settling bills so no cloud outage or VPS expiration can erase a dispute record.</li>
</ul>
""",
    },
    {
        "id": 503,
        "slug": "best-self-hosted-home-inventory-warranty-apps-homebox-grocy",
        "title": "Best Home Inventory & Appliance Warranty Tracker Apps: Homebox vs Grocy vs Sortly Privacy Guide (2026)",
        "metaTitle": "Homebox vs Grocy vs Sortly: Home Inventory & Warranty Apps (2026)",
        "metaDescription": "Stop paying Sortly $29/month or risking privacy leaks with home asset photos. Compare Homebox, Grocy, and Snipe-IT for appliance warranties, QR bin labels, and insurance CSV exports.",
        "metaKeywords": "homebox vs grocy, self hosted home inventory app, appliance warranty tracker open source, sortly privacy alternative, homebox docker setup, household asset qr labels",
        "excerpt": "Cloud inventory apps cap free accounts at 100 items and hold photos of your serial numbers, receipts, and valuables on remote servers. Homebox and Grocy run locally in lightweight containers with QR bin labels, warranty alerts, and instant insurance exports.",
        "description": "Practical guide to private self-hosted home inventory and warranty tracking apps in 2026: Homebox, Grocy, Snipe-IT, and why Sortly's cloud lock-in falls short.",
        "publishedAt": "2026-12-03T04:30:00.000Z",
        "updatedAt": "2026-12-03T04:30:00.000Z",
        "category": {"name": "Apps", "slug": "apps"},
        "tags": ["Self-Hosted", "Home Inventory", "Homebox", "Grocy", "Privacy"],
        "author": {"name": "Aditya Yogi", "slug": "aditya-yogi"},
        "altImage": "Home inventory architecture showing Homebox location trees, QR storage bin labels, warranty PDF vaults, and encrypted backups",
        "svg_badge": "HOME INVENTORY 2026",
        "svg_title_1": "Private Home Inventory Trackers",
        "svg_title_2": "Homebox vs Grocy vs Sortly",
        "svg_sub_1": "Catalog appliance serial numbers, PDF invoices, and storage bins locally",
        "svg_sub_2": "with QR label printing, warranty expiration alerts, and zero cloud lock-in.",
        "svg_cards": [
            {
                "title": "Homebox",
                "sub": "Assets & Warranties",
                "b1": "MIT Go binary (~40MB RAM)",
                "b2": "Serials, manuals & PDF receipts",
                "b3": "QR labels & insurance CSV dump",
            },
            {
                "title": "Grocy",
                "sub": "Pantry & Consumables",
                "b1": "MIT PHP/SQLite home ERP",
                "b2": "Best-before & stock tracking",
                "b3": "Chores, recipes & batteries",
            },
            {
                "title": "Local Ownership",
                "sub": "No Item-Count Tax",
                "b1": "No Sortly 100-item ceiling",
                "b2": "Photos stay on home NAS/PC",
                "b3": "3-2-1 encrypted backup ready",
            },
        ],
        "diagram_title": "Homebox Asset, Warranty & Insurance Backup Workflow",
        "diagram_subtitle": "Catalog valuables and storage bins locally without uploading receipts to cloud SaaS",
        "diagram_takeaway": "Keep serial numbers and home-asset photos local and backed up off-site via encryption.",
        "diagram_steps": [
            {
                "title": "1. Location Tree",
                "line1": "Define Home -> Room -> Shelf",
                "line2": "and print bin QR stickers",
                "metric": "Nested Hierarchy",
            },
            {
                "title": "2. Asset & Serials",
                "line1": "Snap item photo, model ID,",
                "line2": "purchase price & serial no.",
                "metric": "Zero Item Caps",
            },
            {
                "title": "3. Warranty Vault",
                "line1": "Attach clean PDF invoice",
                "line2": "and set expiry alert date",
                "metric": "Instant Claim Proof",
            },
            {
                "title": "4. Encrypted Backup",
                "line1": "Export CSV + snapshot SQLite",
                "line2": "to encrypted off-site drive",
                "metric": "Disaster Proof",
            },
        ],
        "faq": [
            {
                "title": "What is the difference between Homebox and Grocy?",
                "description": "Homebox is built for durable household possessions—appliances, electronics, tools, serial numbers, warranties, and storage tote organization. Grocy is a household ERP built for consumables—groceries, expiration dates, shopping lists, chores, and meal planning. Many self-hosters run both side by side."
            },
            {
                "title": "Which Homebox repository is actively maintained in 2026?",
                "description": "After the original hay-kot/homebox project paused, development continued under the community-maintained sysadminsmedia/homebox fork (image: ghcr.io/sysadminsmedia/homebox:latest), which preserves database compatibility while adding bug fixes and feature updates."
            },
            {
                "title": "Why shouldn't I store my home inventory in a free cloud app like Sortly?",
                "description": "A home inventory literally lists every high-value laptop, camera lens, watch, and serial number inside your house along with photos and room locations. Storing that blueprint on a vendor's server creates breach exposure, and Sortly's free plan caps entries at 100 items before charging $29+/month."
            },
            {
                "title": "How do I protect my Homebox inventory if my house suffers a fire or flood?",
                "description": "Local storage alone fails if the NAS sits in the same room as the insured belongings. Schedule automated encrypted off-site backups of your Homebox SQLite database and uploaded PDF receipts to an encrypted cloud bucket or remote friend's NAS using Restic or Kopia."
            }
        ],
        "html": """
<p>Nobody thinks seriously about home inventory until one of two emergencies hits: a washing machine compressor fails at month 23 of a 24-month warranty and nobody can find the invoice PDF, or a burst pipe forces an insurance adjuster to ask for an itemized list of everything in the basement storage room. Searching five years of Gmail receipts and blurry phone galleries under stress costs thousands of dollars in denied claims.</p>

<p>Commercial inventory apps promise to fix this, yet their business models clash sharply with household privacy. Popular cloud tools like <strong>Sortly</strong> lock free accounts at roughly 100 items—barely enough for one kitchen and desk setup—before demanding $29 to $49 per month for basic QR labels and multi-user access. Worse, uploading high-resolution photos of your cameras, jewelry, serial numbers, and home layout to a third-party SaaS server creates an unnecessary privacy target. Self-hosted open-source trackers like <strong>Homebox</strong> and <strong>Grocy</strong> solve both problems in under 50 MB of RAM.</p>

<figure class="my-6"><img src="/posts/best-self-hosted-home-inventory-warranty-apps-homebox-grocy-diagram.svg" alt="Four-step Homebox home inventory workflow from location tree and QR labels to warranty PDFs and encrypted off-site backups" width="1200" height="460" /><figcaption>Structuring durable household assets, storage bins, and warranty PDFs locally with encrypted off-site disaster backups.</figcaption></figure>

<h2>1. Homebox: Purpose-Built for Appliances, Warranties &amp; Insurance</h2>
<p><strong>Homebox</strong> (MIT license, Go backend + Vue/Nuxt frontend, actively maintained at <code>sysadminsmedia/homebox</code>) was designed from day one specifically for homeowners, renters, and electronics hobbyists rather than corporate IT departments. Because it compiles into a single static Go binary backed by SQLite, it idles at ~35–45 MB of RAM on a Raspberry Pi, old ThinkCentre mini-PC, or Unraid/TrueNAS box.</p>

<h3>Core Features That Matter in Real Life</h3>
<ul>
  <li><strong>Hierarchical Locations:</strong> Model your actual house topology—<code>Main House &rarr; Garage &rarr; Steel Rack B &rarr; Clear Tote #4</code>. When you need a spare DisplayPort cable or winter camping stove six months later, searching the item tells you the exact bin number.</li>
  <li><strong>Dedicated Warranty &amp; Purchase Fields:</strong> Every item records purchase date, purchase price, vendor name, manufacturer, model number, serial number, warranty expiration date, and lifetime warranty flags. One filter view surfaces every appliance expiring within the next 60 days.</li>
  <li><strong>Attachments for Invoices &amp; Manuals:</strong> Store the original tax invoice PDF alongside the manufacturer service manual PDF directly inside the item record. Scan paper receipts cleanly on your phone first using our guide to <a href="/apps/best-document-scanner-apps-android-camscanner-alternatives">watermark-free Android document scanners</a> so every page stays legible without bloated 15 MB camera JPEGs.</li>
  <li><strong>Built-In QR &amp; Label Generator:</strong> Homebox assigns unique asset IDs and prints clean QR labels you can stick onto storage bins or inside cabinet doors. Scanning the sticker with any phone camera opens that exact container or item in your browser.</li>
  <li><strong>One-Click CSV Export:</strong> Export your complete asset table with replacement values and serial numbers for insurance agents or estate planning.</li>
</ul>

<h3>Deploying Homebox with Docker Compose</h3>
<p>Create a dedicated directory (e.g., <code>/opt/homebox</code>) and deploy the community-maintained image with persistent storage:</p>
<pre><code>services:
  homebox:
    image: ghcr.io/sysadminsmedia/homebox:latest
    container_name: homebox
    restart: unless-stopped
    environment:
      - HBOX_LOG_LEVEL=info
      - HBOX_LOG_FORMAT=text
      - HBOX_WEB_MAX_UPLOAD_SIZE=25
      - HBOX_OPTIONS_ALLOW_REGISTRATION=false
    volumes:
      - ./homebox-data:/data
    ports:
      - "3100:7745"</code></pre>
<p>Notice <code>HBOX_OPTIONS_ALLOW_REGISTRATION=false</code>: create your family admin account on first boot, then flip registration to <code>false</code> (or manage users internally) so nobody else on your LAN can register accounts. For remote access while shopping at a hardware store—checking whether you already own a 10mm socket or verifying a fridge filter model—connect back home over a private WireGuard overlay rather than opening port 7745 to the internet; see our <a href="/apps/best-mesh-vpn-remote-access-apps-tailscale-zerotier-netbird">Tailscale vs ZeroTier vs NetBird remote access guide</a>.</p>

<h2>2. Grocy: Best for Pantry Consumables, Expiration Dates &amp; Chores</h2>
<p><strong>Grocy</strong> (MIT license, PHP + SQLite) is frequently recommended alongside Homebox, which confuses newcomers until they see the difference in scope. Grocy is an <strong>ERP (Enterprise Resource Planning) system for consumables</strong>—items you buy repeatedly, consume partially, and restock.</p>

<h3>Where Grocy Shines</h3>
<ul>
  <li><strong>Barcode Pantry &amp; Freezer Tracking:</strong> Scan grocery UPC/EAN barcodes with your phone camera (via Grocy's web barcode scanner or companion Android app <em>Grocy Android</em>) to track milk cartons, frozen meats, coffee beans, and medication expiration dates.</li>
  <li><strong>Min-Stock Shopping Lists:</strong> Set minimum quantities for dishwasher pods, AA batteries, or printer paper; when stock drops below threshold, Grocy pushes items automatically onto your shopping list.</li>
  <li><strong>Chores &amp; Battery Maintenance Cycles:</strong> Track recurring home maintenance tasks that warranties actually require—such as replacing HVAC filters every 90 days, descaling an espresso machine every 200 cycles, or recharging stored camera batteries every 6 months.</li>
</ul>
<p><strong>Why Grocy Is Weak for Insurance Inventories:</strong> Grocy's <em>Equipment</em> module lets you attach PDF manuals, yet it lacks nested storage-bin hierarchies, replacement-cost valuation summaries, purchase-receipt galleries, and clean serial-number insurance exports. Use <strong>Homebox</strong> for durable assets and warranties, and add <strong>Grocy</strong> only if you genuinely want barcode-level pantry and chore automation.</p>

<h2>3. Snipe-IT, Sortly &amp; Paperless-ngx: Honest Alternatives Compared</h2>
<ul>
  <li><strong>Snipe-IT (AGPLv3):</strong> Exceptional open-source IT Asset Management (ITAM) software for companies tracking 500 employee laptops, software licenses, and check-in/check-out signatures. For a home, however, Snipe-IT's enterprise terminology (Departments, Companies, EULA acceptance, Asset Models vs Assets) adds heavy data-entry friction.</li>
  <li><strong>Sortly (Proprietary SaaS):</strong> Polished mobile onboarding and offline scanning, yet cripplingly expensive once you cross 100 items. More importantly, exporting photos and structured folders cleanly if you cancel a subscription takes careful manual verification.</li>
  <li><strong>Paperless-ngx + Photo Archive:</strong> If you primarily want full-text searchable PDFs of every tax bill, warranty certificate, and appliance receipt, Paperless-ngx handles automated OCR extraordinarily well—though it does not map physical storage bins or room valuations like Homebox.</li>
</ul>

<h2>Comparison Matrix: Home Inventory &amp; Warranty Trackers (2026)</h2>
<table>
  <thead>
    <tr>
      <th>App</th>
      <th>Best Use Case</th>
      <th>License &amp; Cost</th>
      <th>Warranty &amp; Serial Fields</th>
      <th>QR Labels</th>
      <th>Storage &amp; Privacy</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Homebox</strong></td>
      <td>Durable assets, bins &amp; insurance</td>
      <td>MIT (100% Free)</td>
      <td>Native (price, serial, expiry)</td>
      <td>Yes (built-in)</td>
      <td>Local SQLite + files</td>
    </tr>
    <tr>
      <td><strong>Grocy</strong></td>
      <td>Pantry, expiration &amp; home chores</td>
      <td>MIT (100% Free)</td>
      <td>Basic equipment manuals</td>
      <td>Grocycodes / EAN</td>
      <td>Local SQLite</td>
    </tr>
    <tr>
      <td><strong>Snipe-IT</strong></td>
      <td>IT labs, homelab hardware &amp; offices</td>
      <td>AGPLv3 (Free self-host)</td>
      <td>Detailed ITAM auditing</td>
      <td>Yes (customizable)</td>
      <td>Local MySQL/MariaDB</td>
    </tr>
    <tr>
      <td><strong>Sortly Free</strong></td>
      <td>Small quick visual lists (&lt;100 items)</td>
      <td>Proprietary ($29+/mo paid)</td>
      <td>Custom fields (paid tiers)</td>
      <td>Paid tiers</td>
      <td>Vendor cloud servers</td>
    </tr>
  </tbody>
</table>

<h2>Practical Cataloging Playbook: Avoiding Inventory Burnout</h2>
<p>Most people abandon home inventory apps because they start by trying to barcode every screwdriver and coffee mug on day one. Follow a priority-tiered rollout instead:</p>
<ol>
  <li><strong>Tier 1 (High-Value &amp; Active Warranties — Weekend 1):</strong> Log only items worth over $150 or carrying active manufacturer warranties: laptops, phones, monitors, TVs, washing machine, refrigerator, cameras, power tools, and bicycles. Photograph the serial-number sticker on the back of each appliance before pushing the fridge back against the wall!</li>
  <li><strong>Tier 2 (Storage Bins Only — Weekend 2):</strong> Do not catalog individual holiday ornaments or spare USB cables. Label opaque plastic totes <code>BIN-01</code> through <code>BIN-15</code> with Homebox QR stickers, snap one wide photo of the open bin before closing the lid, and paste a quick bullet list ("HDMI cables, USB-C hubs, Ethernet patch cords") in the bin item's notes.</li>
  <li><strong>Tier 3 (New Purchases Only — Ongoing):</strong> Make a five-minute habit of adding big electronics to Homebox the same evening you unbox them, while the digital invoice is still open in your browser.</li>
</ol>

<h2>The Most Important Step: Disaster-Proof Off-Site Backups</h2>
<p>Think through the failure mode of self-hosting: if your home suffers a theft or fire, both your insured possessions and the mini-PC sitting in your closet could be destroyed simultaneously. A local Homebox database only protects you during an insurance claim if an encrypted copy lives off-site.</p>

<p>Never copy a live SQLite database blindly with `cp` while Homebox is writing transactions. Instead, run SQLite's safe online backup command or stop the container briefly, then ship the snapshot + `/data/uploads` folder off-site using client-side encryption:</p>
<pre><code># 1. Create a consistent SQLite snapshot without corrupting WAL journals
sqlite3 /opt/homebox/homebox-data/homebox.db ".backup '/opt/homebox/homebox-backup.db'"

# 2. Push encrypted, deduplicated snapshot + attachments to Backblaze B2 / remote SFTP
restic -r sftp:backupuser@remote-nas:/srv/backups/homebox backup /opt/homebox/homebox-backup.db /opt/homebox/homebox-data/uploads</code></pre>
<p>If you need help choosing between Restic, Kopia, and Rclone for client-side encrypted backups, check our complete benchmark in <a href="/apps/best-automated-backup-sync-tools-rclone-restic-kopia-windows-linux">encrypted cloud and NAS backup tools compared</a>. Likewise, if you already manage a private photo archive in <a href="/apps/best-self-hosted-photo-backup-apps-immich-ente-photoprism">Immich or Ente Photos</a>, keeping clean compressed asset photos inside Homebox ensures your insurance proof stays organized separately from 40,000 family vacation shots.</p>

<h2>Reverse Proxy, Mobile Quick-Capture &amp; Photo Storage Sizing</h2>
<p>When self-hosting Homebox for a household, usability on smartphones determines whether family members actually log new purchases or ignore the system. Configure a reverse proxy like Caddy or Nginx Proxy Manager on your LAN with automatic HTTPS (using a local domain such as <code>inventory.home.arpa</code> or a Tailscale MagicDNS hostname) so you can tap <strong>Add to Home Screen</strong> on iOS Safari or Android Chrome to install Homebox as a clean standalone Progressive Web App.</p>

<p>Watch your image upload sizes early. Modern smartphone cameras save 6–12 MB HEIC or 48MP JPEGs per shot. Uploading five uncompressed serial-number photos per appliance across 250 items balloons your backup directory beyond 8 GB for zero extra legibility. Inside Homebox's environment configuration, set <code>HBOX_WEB_MAX_UPLOAD_SIZE=15</code> and either use your phone's 12MP standard lens or run a fast local resize/document scan before attaching invoices—leaving crisp, readable barcodes and model tags at roughly 300–600 KB per image.</p>

<h2>What Insurance Adjusters Actually Require During a Claim</h2>
<p>Building a home inventory is wasted effort if it misses the three fields claims adjusters ask for after theft, fire, or water damage:</p>
<ul>
  <li><strong>Exact Model &amp; Serial Number (Not Just "Samsung TV"):</strong> "65-inch OLED" lets an insurer substitute the cheapest clearance model on the market. Recording <code>QN65S90CAFXZA</code> plus a photo of the rear chassis sticker forces like-kind-and-quality replacement valuation.</li>
  <li><strong>Proof of Ownership &amp; Date Acquired:</strong> Attach the PDF tax invoice, credit-card order confirmation, or a wide photo showing the appliance installed in your home. Homebox lets you store multiple attachments per item so the PDF receipt and physical sticker photo sit side by side.</li>
  <li><strong>Purchase Price &amp; Replacement Cost Separation:</strong> Store what you paid alongside current replacement cost notes in Homebox's custom/notes fields, then verify your annual CSV export opens cleanly in LibreOffice Calc with totals intact.</li>
</ul>

<h2>Running Homebox and Grocy Side by Side</h2>
<p>If your household decides to run both tools—Homebox for durable hardware/warranties and Grocy for kitchen stock and HVAC filter schedules—keep them on separate SQLite volumes on the same mini-PC or Raspberry Pi. Homebox exposes a clean REST API, while Grocy integrates directly with Home Assistant via its custom integration so dashboard tablets in your hallway can flash a reminder when refrigerator water filters or smoke-detector batteries hit their replacement interval.</p>
""",
    },
    {
        "id": 504,
        "slug": "best-open-source-clipboard-history-managers-windows-mac-linux-ditto-maccy-copyq",
        "title": "Best Desktop Clipboard Managers With Search & Encryption: CopyQ, Ditto & Maccy (2026)",
        "metaTitle": "Best Desktop Clipboard Managers: CopyQ vs Ditto vs Maccy (2026)",
        "metaDescription": "Stop losing copied snippets or leaking passwords into plaintext OS clipboard logs. Compare CopyQ, Ditto, Maccy, and cliphist across search speed, encryption, Wayland, and concealed password exclusions.",
        "metaKeywords": "best open source clipboard manager 2026, copyq vs ditto, maccy macos clipboard manager, windows 11 clipboard privacy risk, keepassxc clipboard exclusion, wayland cliphist",
        "excerpt": "Default OS clipboards either forget your last copy immediately or sync sensitive snippets to vendor clouds. CopyQ, Ditto, and Maccy deliver instant fuzzy search, GPG/AES protection, and automatic password-manager exclusions.",
        "description": "Technical guide to the best open-source desktop clipboard managers for Windows, macOS, and Linux in 2026, covering CopyQ, Ditto, Maccy, cliphist, and clipboard secret hygiene.",
        "publishedAt": "2026-12-03T05:00:00.000Z",
        "updatedAt": "2026-12-03T05:00:00.000Z",
        "category": {"name": "Apps", "slug": "apps"},
        "tags": ["Clipboard Manager", "Open Source", "Windows", "macOS", "Linux", "Security"],
        "author": {"name": "Deepak Singh", "slug": "deepak-singh"},
        "altImage": "Desktop clipboard pipeline diagram showing concealed secret filtering, searchable local database, and encrypted tab storage",
        "svg_badge": "CLIPBOARD TOOLS 2026",
        "svg_title_1": "Encrypted Desktop Clipboards",
        "svg_title_2": "CopyQ vs Ditto vs Maccy",
        "svg_sub_1": "Search months of text, code, and images locally in milliseconds while",
        "svg_sub_2": "blocking password managers and cloud sync from leaking plaintext secrets.",
        "svg_cards": [
            {
                "title": "CopyQ",
                "sub": "Cross-Platform Power",
                "b1": "GPLv3 Win / Mac / Linux",
                "b2": "GPG-encrypted sensitive tabs",
                "b3": "Custom JS scripts & regex",
            },
            {
                "title": "Ditto",
                "sub": "Native Windows Speed",
                "b1": "C++ Win32 SQLite engine",
                "b2": "AES LAN peer paste sync",
                "b3": "Excludes KeePass/Bitwarden",
            },
            {
                "title": "Maccy",
                "sub": "Lightweight macOS",
                "b1": "MIT native Swift menu app",
                "b2": "Honors ConcealedType flag",
                "b3": "Instant fuzzy keyboard search",
            },
        ],
        "diagram_title": "Secure Desktop Clipboard Capture & Secret Filtering Pipeline",
        "diagram_subtitle": "How CopyQ, Ditto, and Maccy index snippets fast while dropping concealed password copies",
        "diagram_takeaway": "Always configure password-manager MIME exclusions and disable OS cloud clipboard sync.",
        "diagram_steps": [
            {
                "title": "1. Clipboard Event",
                "line1": "User presses Ctrl+C / Cmd+C",
                "line2": "OS emits format & MIME flags",
                "metric": "TEXT / RTF / PNG",
            },
            {
                "title": "2. Secret Gatekeeper",
                "line1": "Check ConcealedType flag &",
                "line2": "excluded password-app list",
                "metric": "Drop Secrets Early",
            },
            {
                "title": "3. Local Index DB",
                "line1": "Store snippet in SQLite or",
                "line2": "GPG-encrypted CopyQ tab",
                "metric": "<5ms Fuzzy Search",
            },
            {
                "title": "4. Plaintext Paste",
                "line1": "Hotkey popup pastes raw text",
                "line2": "or image with 0 cloud hops",
                "metric": "100% Local History",
            },
        ],
        "faq": [
            {
                "title": "Do clipboard managers save passwords copied from Bitwarden or KeePassXC?",
                "description": "They will—unless the manager respects OS secret hints. Modern password managers tag copied passwords with ConcealedType on macOS, ExcludeClipboardContentFromMonitorProcessing on Windows, and x-kde-passwordManagerHint on Linux. Maccy, Ditto, and CopyQ honor these flags when properly enabled, and you should also add your password manager executable to the ignore list."
            },
            {
                "title": "Is Windows 11 built-in clipboard history (Win+V) safe to use?",
                "description": "Windows 11 Win+V is convenient if you strictly leave 'Clipboard history across your devices' turned OFF. However, it only keeps roughly 25 items, lacks regex/persistent history across reboots unless pinned, and offers far weaker filtering controls than Ditto or CopyQ."
            },
            {
                "title": "Which open-source clipboard manager works best on Linux Wayland?",
                "description": "CopyQ supports Wayland compositors (including KDE Plasma and GNOME via data-control/extension workarounds), while wl-clipboard paired with cliphist (plus fuzzel/wofi/rofi) is the fastest native stack for Sway, Hyprland, and minimalist Wayland setups."
            },
            {
                "title": "Can CopyQ actually encrypt stored clipboard tabs?",
                "description": "Yes. CopyQ includes a built-in Encryption plugin powered by GnuPG (GPG) that lets you password-protect specific tabs—ideal for storing reusable client IDs, SSH flags, or API test tokens without leaving them in readable plaintext."
            }
        ],
        "html": """
<p>Every developer, writer, and sysadmin knows the sinking feeling of copying a stack trace, overwriting the clipboard two seconds later with a Slack link, and losing twenty minutes of work—or discovering that a desktop clipboard history utility quietly logged their master banking password into an unencrypted SQLite file in <code>%AppData%</code>. Built-in OS clipboards do not solve this cleanly: macOS still ships no native multi-item clipboard history at all, while Windows 11's <code>Win+V</code> caps volatile history around 25 entries and nudges users toward Microsoft account cloud sync.</p>

<p>Switching to a dedicated open-source clipboard manager—<strong>CopyQ</strong>, <strong>Ditto</strong>, or <strong>Maccy</strong>—gives you instantaneous fuzzy search across thousands of text snippets, HTML blocks, and screenshots while staying strictly local. Equally important, modern open-source managers understand OS security markers so copied passwords never touch your disk.</p>

<figure class="my-6"><img src="/posts/best-open-source-clipboard-history-managers-windows-mac-linux-ditto-maccy-copyq-diagram.svg" alt="Secure clipboard manager architecture showing clipboard event capture, concealed password gatekeeping, local SQLite/GPG indexing, and clean paste" width="1200" height="460" /><figcaption>How open-source clipboard tools index thousands of snippets locally while dropping concealed password-manager entries before disk write.</figcaption></figure>

<h2>1. How Clipboard Secret Exclusions Actually Work</h2>
<p>Before installing any clipboard utility, understand the single biggest security hazard of clipboard managers: <strong>plaintext persistence</strong>. Whenever you copy a password from a vault, the OS notifies every running clipboard listener. Mature desktop ecosystems solve this with standardized exclusion metadata:</p>
<ul>
  <li><strong>Windows (<code>ExcludeClipboardContentFromMonitorProcessing</code> &amp; <code>CanIncludeInClipboardHistory</code>):</strong> Password managers like KeePassXC and Bitwarden set these Win32 clipboard formats alongside each copied secret so compliant listeners skip recording it.</li>
  <li><strong>macOS (<code>org.nspasteboard.ConcealedType</code> &amp; <code>TransientType</code>):</strong> Defined by the nspasteboard.org convention, these UTIs tell clipboard apps that the payload is confidential or ephemeral.</li>
  <li><strong>Linux X11 / Wayland (<code>x-kde-passwordManagerHint</code>):</strong> Set by KeePassXC and KDE apps with value <code>secret</code> so compliant managers drop the selection immediately.</li>
</ul>
<p>Never rely on a third-party app's defaults blindly. After installing any clipboard manager, always run a 10-second verification test by copying a dummy secret from your <a href="/apps/best-open-source-passwordless-passkey-managers-bitwarden-keepassxc">Bitwarden or KeePassXC password vault</a> and confirming it does <em>not</em> appear in your clipboard history popup.</p>

<h2>2. CopyQ: The Cross-Platform Powerhouse With GPG Encryption</h2>
<p><strong>CopyQ</strong> (GPLv3) runs natively on Windows, macOS, and Linux (both X11 and Wayland) and remains the deepest programmable clipboard manager ever written. If you organize work across multiple projects, CopyQ lets you move beyond a single chronological list into structured, keyboard-driven tabs.</p>

<h3>Key Capabilities in CopyQ</h3>
<ul>
  <li><strong>Tabbed Workspaces &amp; Tagging:</strong> Maintain a rolling <em>clipboard</em> tab alongside permanent reference tabs for SQL snippets, Markdown templates, or test addresses.</li>
  <li><strong>GnuPG Tab Encryption:</strong> Under <em>File &rarr; Preferences &rarr; Items &rarr; Encryption</em>, enable the Encryption plugin (requires GnuPG installed on your system). Any tab marked as encrypted is locked with your GPG key and unreadable on disk without your passphrase.</li>
  <li><strong>Custom Automation Scripts:</strong> CopyQ embeds an ECMAScript (JavaScript) engine. You can trigger rules automatically on copy—for instance, stripping tracking query parameters (<code>?utm_source=...</code>, <code>?si=...</code>) from copied URLs before pasting, or reformatting JSON arrays on a shortcut.</li>
  <li><strong>Built-In Secret Filtering:</strong> Configure global ignore rules via <em>File &rarr; Preferences &rarr; History</em> or add a custom command matching window titles/MIME types such as <code>x-kde-passwordManagerHint</code>.</li>
</ul>

<h2>3. Ditto: Fastest Native Windows Clipboard Manager</h2>
<p>If you live exclusively on Windows 10 or Windows 11 and want an ultra-lightweight native C++ utility that consumes under 15 MB of RAM and opens in a single frame, <strong>Ditto</strong> (GPLv3) is the gold standard. It stores items in a local SQLite database (<code>Ditto.db</code>) and supports full portable installation on a USB stick.</p>

<h3>Why Windows Power Users Prefer Ditto</h3>
<ul>
  <li><strong>Instant Substring &amp; Fuzzy Search:</strong> Press <code>Ctrl+`</code> (customizable), type three characters from a terminal command you copied four days ago, and hit Enter to paste either formatted text or Shift+Enter for stripped plain text.</li>
  <li><strong>Sticky Clips &amp; Groups:</strong> Pin frequently used boilerplate paragraphs, email signatures, or support replies at the top of your list so they never age out when your history hits 5,000 items.</li>
  <li><strong>Encrypted Peer-to-Peer LAN Sync:</strong> Unlike cloud sync, Ditto can send copied clips directly over your local Wi-Fi/LAN to another Windows PC running Ditto using a shared encryption password—zero intermediate servers required.</li>
  <li><strong>Windows Secret Exclusions:</strong> In <em>Options &rarr; General &rarr; Advanced &rarr; Exclude</em>, verify that Ditto respects Windows' exclude flags and explicitly add executables like <code>KeePassXC.exe;Bitwarden.exe</code> under <em>Exclude applications</em> for defense in depth.</li>
</ul>

<h2>4. Maccy: Cleanest Open-Source Clipboard Manager for macOS</h2>
<p>macOS commercial clipboard apps often demand $10–$30 licenses or bloated Electron wrappers that eat 300 MB of RAM just to watch plain text. <strong>Maccy</strong> (MIT license, written in pure Swift) stays tiny in your menu bar, respects macOS dark mode and native accessibility speed, and focuses entirely on keyboard-first retrieval.</p>

<h3>Maccy Strengths on Apple Silicon &amp; Intel Macs</h3>
<ul>
  <li><strong>Zero-Click Keyboard Flow:</strong> Trigger with <code>Shift+Command+C</code>, type to filter, and press <code>Return</code> to paste immediately into the active app—or <code>Option+Return</code> to paste without source formatting.</li>
  <li><strong>Strict ConcealedType Support:</strong> Out of the box, Maccy ignores <code>org.nspasteboard.ConcealedType</code>, <code>AutoGeneratedType</code>, and <code>TransientType</code>, plus lets you toggle specific ignored apps (such as Keychain Access or Terminal password prompts) under <em>Settings &rarr; Ignore</em>.</li>
  <li><strong>Free Direct GitHub Build:</strong> Maccy is 100% open source on GitHub (and installable via <code>brew install --cask maccy</code>); buying it on the Mac App Store is purely an optional way to tip the maintainer.</li>
</ul>

<h2>5. Linux Wayland Stack: wl-clipboard + cliphist</h2>
<p>On Wayland compositors like Sway, Hyprland, and river, legacy X11 clipboard daemons cannot read background selections reliably due to Wayland's security isolation. Instead of fighting XWayland bridges, pair <code>wl-paste</code> with <strong>cliphist</strong> (BSD-3-Clause, Go binary) and your favorite launcher (<code>fuzzel</code>, <code>rofi</code>, or <code>wofi</code>):</p>
<pre><code># Start background watcher in your compositor config (ignores empty/password hints via script)
wl-paste --type text --watch cliphist store
wl-paste --type image --watch cliphist store

# Bind Super+V to fuzzy-search and copy back to clipboard
cliphist list | fuzzel --dmenu | cliphist decode | wl-copy</code></pre>
<p>This minimalist Unix pipeline supports both text and PNG screenshots with sub-millisecond startup and keeps the history database strictly inside <code>~/.cache/cliphist/db</code>.</p>

<h2>Comparison Matrix: Desktop Clipboard Managers (2026)</h2>
<table>
  <thead>
    <tr>
      <th>App</th>
      <th>Platforms</th>
      <th>License</th>
      <th>Storage &amp; Encryption</th>
      <th>Secret Exclusion</th>
      <th>Best For</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>CopyQ</strong></td>
      <td>Win, macOS, Linux</td>
      <td>GPLv3</td>
      <td>Local files + optional GPG tabs</td>
      <td>MIME + window rules</td>
      <td>Scripting, tabs &amp; Linux/cross-OS</td>
    </tr>
    <tr>
      <td><strong>Ditto</strong></td>
      <td>Windows 10 / 11</td>
      <td>GPLv3</td>
      <td>Local SQLite + AES LAN sync</td>
      <td>Win32 flags + app list</td>
      <td>Fast native Windows search</td>
    </tr>
    <tr>
      <td><strong>Maccy</strong></td>
      <td>macOS</td>
      <td>MIT</td>
      <td>Local CoreData/SQLite</td>
      <td>nspasteboard ConcealedType</td>
      <td>Minimalist macOS keyboard flow</td>
    </tr>
    <tr>
      <td><strong>cliphist</strong></td>
      <td>Linux (Wayland)</td>
      <td>BSD-3-Clause</td>
      <td>Local BoltDB</td>
      <td>Filter wrapper script</td>
      <td>Sway / Hyprland / wlroots</td>
    </tr>
    <tr>
      <td><strong>Windows Win+V</strong></td>
      <td>Windows 11</td>
      <td>Proprietary</td>
      <td>Volatile / MS Cloud (optional)</td>
      <td>Win32 flags</td>
      <td>Basic 25-item built-in fallback</td>
    </tr>
  </tbody>
</table>

<h2>Hardening &amp; Cross-Device Sync Checklist</h2>
<ol>
  <li><strong>Turn Off Cloud Clipboard Sync First:</strong> On Windows 11, go to <em>Settings &rarr; System &rarr; Clipboard</em> and toggle <strong>Clipboard history across your devices</strong> to <strong>Off</strong> before relying on Ditto or CopyQ.</li>
  <li><strong>Cap History Retention Sensibly:</strong> Retaining 500 to 2,000 items (or auto-expiring entries older than 30 days) keeps search crisp and limits old PII lingering on disk.</li>
  <li><strong>Use Local Peer Tools for Phone-to-PC Handoff:</strong> Never install random cloud keyboard or clipboard sync extensions to move links to your phone. Send clipboard snippets across your home Wi-Fi cleanly using <a href="/apps/best-cross-platform-clipboard-file-drop-apps-localsend-kde-connect">LocalSend or KDE Connect</a>, and review our <a href="/apps/best-clipboard-manager-apps-android-cross-device">Android cross-device clipboard guide</a> for mobile-side isolation.</li>
  <li><strong>Pair With Tiling &amp; Launcher Shortcuts:</strong> Mapping Ditto or CopyQ alongside window zones in <a href="/apps/best-split-screen-window-tiling-managers-windows-powertoys-fancyzones-komorebi">PowerToys FancyZones or GlazeWM</a> turns side-by-side coding and research into an effortless keyboard workflow.</li>
</ol>

<h2>Automating Clean URLs &amp; Plaintext Paste With CopyQ Commands</h2>
<p>Beyond simple history recall, CopyQ eliminates repetitive formatting chores when copying from browsers, PDFs, and spreadsheets. When you copy a link from social feeds or e-commerce listings, browsers often pack tracking query strings (<code>?utm_source=...</code>, <code>fbclid</code>, <code>gclid</code>, <code>si=</code>) alongside rich HTML styling. Adding a lightweight CopyQ custom command under <em>Commands &rarr; Add &rarr; Automatic</em> cleans links automatically the moment they hit your clipboard:</p>
<pre><code>[Command]
Name=Strip Tracking Query Params
Automatic=true
Input=text/plain
Command="
  copyq:
  var txt = str(input());
  if (/^https?:\\/\\//i.test(txt)) {
    var cleaned = txt.replace(/([?&amp;])(utm_[^=&amp;]+|fbclid|gclid|igshid|si)=[^&amp;]*/gi, '')
                     .replace(/\\?&amp;/, '?')
                     .replace(/[?&amp;]$/, '');
    if (cleaned !== txt) copy(cleaned);
  }"</code></pre>
<p>Equally useful for writers and developers is configuring a secondary global shortcut (such as <code>Ctrl+Shift+V</code> in CopyQ or <code>Shift+Enter</code> inside Ditto's popup) that strips <code>text/html</code> and <code>text/rtf</code> MIME payloads so pasted paragraphs inherit the destination document's font, size, and dark-mode background instead of dragging dark-gray web CSS into Word or Slack.</p>

<h2>Forensic Cleanup: Why Deleting a Clip Isn't Always Immediate</h2>
<p>Database-backed managers like Ditto (<code>Ditto.db</code>) and Maccy store clips inside SQLite. When you delete an accidentally captured API token or private snippet inside the GUI, SQLite marks those database pages as reusable free blocks rather than zeroing the underlying bytes immediately—meaning a string search on the raw <code>.db</code> file can still surface deleted text until overwritten or vacuumed.</p>
<ul>
  <li><strong>Run Periodic SQLite Vacuuming:</strong> In Ditto, open <em>Options &rarr; General &rarr; Compact and Repair Database</em> (or run <code>sqlite3 Ditto.db "VACUUM;"</code> while Ditto is closed) after clearing sensitive items to rebuild the file cleanly without old free-page remnants.</li>
  <li><strong>Use Volatile Secret Timers in Password Managers:</strong> Configure Bitwarden or KeePassXC to clear the active OS clipboard automatically after 12–20 seconds so even active RAM holds secrets only briefly.</li>
  <li><strong>Disable OS Telemetry &amp; Suggest Features:</strong> Ensure Windows 11's <em>Suggested actions</em> and third-party keyboard cloud backups stay disabled so clipboard hooks never double as keystroke or snippet loggers.</li>
</ul>

<h2>Choosing the Right Manager for Multi-Monitor &amp; VM Workflows</h2>
<p>Virtual machine and remote-desktop users often hit subtle clipboard sync bugs when host and guest clipboard managers compete over the same selection loop. If you run Linux inside VirtualBox, VMware, or WSL2 on a Windows host, keep Ditto active on the Windows host while setting a short 50-item volatile limit inside the Linux guest—or disable bi-directional clipboard sync on untrusted sandbox VMs entirely so a compromised guest browser cannot read sensitive snippets sitting on your host clipboard.</p>

<p>For single-OS focus: pick <strong>Ditto</strong> on Windows if you want instant sub-15 MB Win32 speed and AES LAN sync; pick <strong>Maccy</strong> on macOS for zero-bloat Swift speed and strict <code>ConcealedType</code> hygiene; and choose <strong>CopyQ</strong> whenever you work across Linux, Windows, and macOS or need GPG-encrypted tabs and JavaScript link sanitization.</p>
""",
    },
    {
        "id": 505,
        "slug": "best-offline-podcast-transcription-rss-player-apps-antennapod-podverse",
        "title": "Best Privacy-First Podcast Players Without Ad Insertion or Tracking: AntennaPod, Podverse & Pocket Casts (2026)",
        "metaTitle": "Privacy-First Podcast Players: AntennaPod vs Podverse vs Pocket Casts (2026)",
        "metaDescription": "Escape Spotify's ad profiling and RSS tracking redirects. Compare AntennaPod, Podverse, Pocket Casts, and Kasts for direct RSS polling, Podcasting 2.0 transcripts, OPML portability, and offline Whisper playback.",
        "metaKeywords": "antennapod vs podverse, privacy podcast player android 2026, pocket casts privacy audit, podcast dynamic ad insertion tracking, podcasting 2.0 transcript tag, offline podcast transcription",
        "excerpt": "Mainstream podcast apps turn your listening queue into an ad-targeting profile via server-side feed proxies and tracking redirects. AntennaPod and Podverse preserve direct RSS freedom, Podcasting 2.0 transcripts, and clean OPML backups.",
        "description": "In-depth comparison of privacy-respecting podcast apps in 2026: AntennaPod, Podverse, Pocket Casts, and Kasts across RSS directness, DAI tracking, transcripts, and sync.",
        "publishedAt": "2026-12-03T05:30:00.000Z",
        "updatedAt": "2026-12-03T05:30:00.000Z",
        "category": {"name": "Apps", "slug": "apps"},
        "tags": ["Podcasts", "Open Source", "AntennaPod", "Privacy", "RSS"],
        "author": {"name": "Aditya Yogi", "slug": "aditya-yogi"},
        "altImage": "Podcast RSS privacy architecture comparing direct AntennaPod feed fetches against server-proxied telemetry players",
        "svg_badge": "PODCAST APPS 2026",
        "svg_title_1": "Private RSS Podcast Players",
        "svg_title_2": "AntennaPod vs Podverse",
        "svg_sub_1": "Poll open RSS feeds directly without behavioral listening profiles,",
        "svg_sub_2": "unlock Podcasting 2.0 transcripts, and keep portable OPML exports.",
        "svg_cards": [
            {
                "title": "AntennaPod",
                "sub": "Android FOSS Standard",
                "b1": "GPLv3, zero telemetry SDKs",
                "b2": "Direct RSS & Nextcloud sync",
                "b3": "Silence trim & OPML backup",
            },
            {
                "title": "Podverse",
                "sub": "Cross-Platform 2.0",
                "b1": "AGPLv3 Android/iOS/Web",
                "b2": "Clips, chapters & transcripts",
                "b3": "Self-hostable sync server",
            },
            {
                "title": "RSS Sovereignty",
                "sub": "Beat Ad Profiling",
                "b1": "No walled-garden exclusives",
                "b2": "Strip Podtrac/Chartable hops",
                "b3": "Pair with local Whisper AI",
            },
        ],
        "diagram_title": "Direct RSS Podcast Architecture vs Cloud-Proxied Ad Profiling",
        "diagram_subtitle": "How direct open-source clients protect listening history and strip redirect trackers",
        "diagram_takeaway": "Direct RSS polling + OPML ownership keeps your subscription graph out of ad-tech databases.",
        "diagram_steps": [
            {
                "title": "1. OPML Subscription",
                "line1": "Import standard XML feed",
                "line2": "list with zero account lock",
                "metric": "100% Portable List",
            },
            {
                "title": "2. Direct Feed Fetch",
                "line1": "Device polls publisher RSS",
                "line2": "without middleman profiles",
                "metric": "No Cloud History DB",
            },
            {
                "title": "3. Tracker DNS Block",
                "line1": "DNS filter blocks Podtrac,",
                "line2": "Chartable & ad beacons",
                "metric": "Cleaner Audio Fetch",
            },
            {
                "title": "4. Local Transcripts",
                "line1": "Read podcast:transcript",
                "line2": "or run local Whisper model",
                "metric": "Searchable Episodes",
            },
        ],
        "faq": [
            {
                "title": "Does AntennaPod collect any listening history or crash analytics?",
                "description": "No. AntennaPod is 100% GPLv3 open-source software with zero ad networks, zero analytics SDKs, and no developer servers logging what you subscribe to. Feed refreshes go directly from your device (or via your VPN) to the publisher's RSS host."
            },
            {
                "title": "Why can I still hear dynamic ads in an open-source podcast player?",
                "description": "Dynamic Ad Insertion (DAI) happens server-side on the audio CDN (like Megaphone or Acast) right when your player requests the MP3 file, splicing ads into the audio stream itself. While no client can strip baked-in server audio automatically, blocking ad-attribution domains via DNS stops cross-app tracking pixels."
            },
            {
                "title": "How does Pocket Casts compare on privacy if its mobile apps are open source?",
                "description": "Pocket Casts open-sourced its Android and iOS clients under MPL-2.0, which lets anyone audit the app code. However, Pocket Casts relies on proprietary backend servers to poll RSS feeds and sync your queue, meaning their cloud knows your subscriptions—unlike AntennaPod's purely direct RSS model."
            },
            {
                "title": "How can I transcribe podcasts offline when a show lacks Podcasting 2.0 transcripts?",
                "description": "Download the episode's MP3 or M4A file locally in AntennaPod (or save it via Downloads), then run it through an offline Whisper transcription app on your phone or PC to generate searchable SRT/TXT transcripts completely privately."
            }
        ],
        "html": """
<p>Podcasting started as one of the web's purest open protocols: an XML RSS feed pointing to standard MP3 audio files that anyone could subscribe to without creating an account. Over the past few years, however, major streaming platforms wrapped podcasts inside proprietary walled gardens and ad-tech pipelines. When you listen inside Spotify or ad-funded mobile apps, every pause, skip, scrub-back, and listening timestamp feeds behavioral profiling engines—while audio CDNs stitch Dynamic Ad Insertion (DAI) spots tailored to your home IP address.</p>

<p>Switching to a privacy-first open-source player restores control over your listening graph. <strong>AntennaPod</strong>, <strong>Podverse</strong>, and (with clear server-side caveats) <strong>Pocket Casts</strong> keep your subscriptions portable via standard OPML files, support modern Podcasting 2.0 <code>&lt;podcast:transcript&gt;</code> tags, and avoid turning your commute into an ad-broker telemetry stream.</p>

<figure class="my-6"><img src="/posts/best-offline-podcast-transcription-rss-player-apps-antennapod-podverse-diagram.svg" alt="Podcast RSS architecture comparing direct AntennaPod polling, DNS tracker filtering, and offline transcript generation" width="1200" height="460" /><figcaption>Direct RSS polling paired with DNS tracker blocking and offline transcripts eliminates centralized listening telemetry.</figcaption></figure>

<h2>1. How Podcast Tracking &amp; Dynamic Ad Insertion Work</h2>
<p>Even if you ditch Spotify, podcasts themselves often embed two tracking layers inside public RSS feeds:</p>
<ul>
  <li><strong>Prefix Redirect Trackers:</strong> Look at the raw <code>&lt;enclosure url="..."&gt;</code> inside a podcast RSS XML file. Many commercial shows wrap the real MP3 link behind analytics prefixes like <code>chtbl.com</code> (Chartable), <code>pdst.fm</code> (Podsights), or <code>dts.podtrac.com</code>. When your player fetches the episode, your IP address and User-Agent hit those ad-measurement brokers first before redirecting to the audio host—allowing cross-show household correlation.</li>
  <li><strong>Server-Side Dynamic Ad Insertion (DAI):</strong> Hosting platforms such as Megaphone, Art19, and Acast generate customized MP3 files on the fly per HTTP request, splicing regional pre-roll and mid-roll ads directly into the downloaded audio stream based on your IP geolocation and time of day.</li>
</ul>
<p>While no podcast player can strip audio ads stitched server-side into a single MP3 stream (other than offering a fast +30s skip button), your choice of player determines whether a third-party app company also logs every show you subscribe to, search for, and finish—and whether you can route downloads cleanly behind a VPN or DNS filter.</p>

<h2>2. AntennaPod: The Gold Standard Privacy Player on Android</h2>
<p><strong>AntennaPod</strong> (GPLv3, available on F-Droid and Google Play) is the reference implementation for private, tracker-free podcast listening on Android. There are no accounts required, no recommendation algorithms pushing sponsored shows, and zero analytics dependencies in the APK.</p>

<h3>Standout Engineering &amp; Playback Features</h3>
<ul>
  <li><strong>Direct Device-to-Publisher Polling:</strong> AntennaPod fetches RSS feeds straight from the show's server rather than routing your subscription list through a central aggregator proxy.</li>
  <li><strong>Smart Auto-Download &amp; Cache Cleanup:</strong> Configure Wi-Fi-only prefetching, cap maximum cached episodes per feed (e.g., keep only the newest 3 unplayed episodes), and auto-delete files immediately after completion so podcasts never silently fill 15 GB of phone storage.</li>
  <li><strong>Podcasting 2.0 Support:</strong> Displays structured chapter markers, embedded show notes, funding links, and native <code>&lt;podcast:transcript&gt;</code> captions when published in the feed.</li>
  <li><strong>Audio Polish Without Bloat:</strong> Variable playback speed (0.5x–3.0x), silence skipping, mono downmix for single-earbud listening, and customizable hardware/Android Auto skip intervals (+30s / &minus;10s).</li>
  <li><strong>Nextcloud gpodder-sync Integration:</strong> Need episode progress synced between two Android devices or a Linux desktop? Connect AntennaPod to your own Nextcloud server running the <em>Podcast</em> / <em>gpodder-sync</em> app—completely free of third-party cloud lock-in.</li>
</ul>
<p>For deeper audio-engine comparisons across high-bitrate podcasts and audiobooks, see our earlier roundup of <a href="/apps/best-podcast-apps-android-audiophiles">Android podcast players for audiophiles</a> and <a href="/apps/best-audiobook-player-apps-android-offline-m4b">offline M4B audiobook players</a>.</p>

<h2>3. Podverse: Best Open-Source Cross-Platform &amp; Transcript Experience</h2>
<p>If you bounce constantly between Android, iPhone, iPad, and a desktop browser—something AntennaPod does not natively solve without external desktop apps—<strong>Podverse</strong> (AGPLv3) fills the gap cleanly.</p>

<h3>Why Podverse Stands Out in 2026</h3>
<ul>
  <li><strong>True Multi-Platform Parity:</strong> Native apps for Android and iOS paired with a clean web/PWA interface that keeps your queue, playback position, and highlights synchronized.</li>
  <li><strong>First-Class Podcasting 2.0 Transcripts &amp; Clips:</strong> Podverse highlights spoken transcript lines in sync with audio playback and lets you tap any sentence to jump straight to that timestamp. You can also bookmark or share exact timestamped audio clips with notes.</li>
  <li><strong>Self-Hostable Architecture:</strong> Advanced users can audit or self-host the Podverse server stack, or use the community server with minimal data footprint.</li>
</ul>

<h2>4. Pocket Casts &amp; Kasts: Nuanced Trade-Offs</h2>
<ul>
  <li><strong>Pocket Casts (MPL-2.0 Clients, Proprietary Cloud Backend):</strong> Pocket Casts open-sourced its Android and iOS mobile apps, letting privacy auditors verify the client binary. Its Trim Silence algorithm, Volume Boost, Apple Watch/Wear OS apps, and Windows/macOS desktop clients remain remarkably polished. However, Pocket Casts' servers act as a middleman that caches RSS feeds and stores your listening queue when signed into sync—making it a <em>convenience-first</em> open-client choice rather than a zero-server privacy choice like AntennaPod.</li>
  <li><strong>Kasts (GPLv3, KDE Plasma / Linux / Android):</strong> Built in C++/Qt/Kirigami by the KDE community, Kasts excels on Linux laptops, Steam Deck, and Plasma Mobile, syncing cleanly with Nextcloud gpodder-sync just like AntennaPod.</li>
</ul>

<h2>Comparison Matrix: Privacy-First Podcast Players (2026)</h2>
<table>
  <thead>
    <tr>
      <th>App</th>
      <th>Platforms</th>
      <th>License</th>
      <th>Direct RSS Fetch?</th>
      <th>Transcripts (2.0)</th>
      <th>Cross-Device Sync</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>AntennaPod</strong></td>
      <td>Android</td>
      <td>GPLv3 (FOSS)</td>
      <td>Yes (zero proxy)</td>
      <td>Yes (native tag)</td>
      <td>Nextcloud / gpodder.net / OPML</td>
    </tr>
    <tr>
      <td><strong>Podverse</strong></td>
      <td>Android, iOS, Web</td>
      <td>AGPLv3 (FOSS)</td>
      <td>Hybrid / self-host</td>
      <td>Yes (synced UI)</td>
      <td>Podverse account / self-hosted</td>
    </tr>
    <tr>
      <td><strong>Pocket Casts</strong></td>
      <td>Android, iOS, Web, Desktop</td>
      <td>MPL-2.0 client / SaaS</td>
      <td>No (server-cached)</td>
      <td>Limited</td>
      <td>Pocket Casts Cloud</td>
    </tr>
    <tr>
      <td><strong>Kasts</strong></td>
      <td>Linux, Windows, Android</td>
      <td>GPLv3 (FOSS)</td>
      <td>Yes</td>
      <td>Basic chapters</td>
      <td>Nextcloud gpodder-sync</td>
    </tr>
    <tr>
      <td><strong>Spotify</strong></td>
      <td>All</td>
      <td>Proprietary</td>
      <td>No (walled garden)</td>
      <td>Auto-generated (cloud)</td>
      <td>Spotify account (tracked)</td>
    </tr>
  </tbody>
</table>

<h2>Offline Whisper Transcription Workflow for Shows Without Transcripts</h2>
<p>Only a fraction of older or independent podcasts currently publish <code>&lt;podcast:transcript&gt;</code> SRT/VTT files in their RSS feeds. If you research interviews, lectures, or technical podcasts and want full-text search without uploading audio to cloud AI APIs, run an offline speech-to-text pipeline:</p>
<ol>
  <li><strong>Download the Episode Locally:</strong> In AntennaPod, open the episode and tap Download (or share/export the media file to your Downloads folder / PC).</li>
  <li><strong>Run Whisper Locally:</strong> On desktop, use <code>whisper.cpp</code> or an offline GUI tool to generate a timestamped <code>.srt</code> or <code>.txt</code> transcript in under two minutes per hour of audio on modern CPUs/GPUs—check our tested list of <a href="/apps/best-voice-transcription-whisper-apps-offline-speech-to-text">offline Whisper AI transcription apps</a> for zero-upload phone and PC setups.</li>
  <li><strong>Archive Your Notes:</strong> Drop key quotes alongside timestamps into your personal knowledge vault so interviews stay searchable years later, just as you organize written articles in <a href="/apps/best-rss-feed-reader-apps-android-self-hosted-sync">self-hosted RSS feed readers like FreshRSS or Miniflux</a>.</li>
</ol>

<h2>Five-Minute Podcast Privacy Hardening Checklist</h2>
<ul>
  <li><strong>Export Your OPML Monthly:</strong> In AntennaPod, go to <em>Settings &rarr; Synchronization / Import-Export &rarr; OPML Export</em> and save the tiny XML file to your synced backup folder. You will never lose 80 carefully curated feeds again.</li>
  <li><strong>Enable Private DNS Filtering:</strong> Blocking known podcast attribution domains (`chtbl.com`, `pdst.fm`, `dts.podtrac.com`) via NextDNS, AdGuard Home, or RethinkDNS prevents cross-show analytics beacons—be aware that occasionally a feed wrapping audio behind a strict tracking redirect will fail to download until temporarily bypassed or swapped to the publisher's direct feed URL.</li>
  <li><strong>Disable Personalized Discovery Feeds:</strong> Stick to direct RSS URLs, Podcast Index (`podcastindex.org`), or manual OPML sharing rather than algorithmic "For You" carousels.</li>
</ul>

<h2>Inspecting Podcast XML Feeds for Tracking Wrappers &amp; 2.0 Tags</h2>
<p>If you want to verify whether a favorite show wraps its audio behind measurement brokers or supports open Podcasting 2.0 transcripts, open its RSS URL in any browser or fetch the first 80 lines with <code>curl</code>. Look closely at the <code>&lt;enclosure&gt;</code> and <code>&lt;podcast:*&gt;</code> elements:</p>
<pre><code>&lt;item&gt;
  &lt;title&gt;Episode 142: Kernel Memory Isolation&lt;/title&gt;
  &lt;enclosure url="https://dts.podtrac.com/redirect.mp3/cdn.example.org/ep142.mp3"
             length="48291042" type="audio/mpeg" /&gt;
  &lt;podcast:transcript url="https://cdn.example.org/ep142.vtt" type="text/vtt" /&gt;
  &lt;podcast:chapters url="https://cdn.example.org/ep142.json" type="application/json+chapters" /&gt;
&lt;/item&gt;</code></pre>
<p>In that snippet, the <code>podcast:transcript</code> and <code>podcast:chapters</code> tags work offline inside AntennaPod and Podverse with zero third-party API calls. Meanwhile, the <code>dts.podtrac.com/redirect.mp3/</code> wrapper tells you the publisher routes downloads through an attribution proxy. If your strict DNS blocklist blocks <code>podtrac.com</code> and causes a download error, you can either whitelist that single tracker domain temporarily or search Podcast Index for an alternate direct publisher feed.</p>

<h2>Batch Offline Transcription Command With whisper.cpp</h2>
<p>For researchers and students archiving long technical interviews locally on Windows, macOS, or Linux, pairing AntennaPod downloads with <code>whisper.cpp</code> produces clean, searchable SRT subtitles without paying per-minute cloud transcription fees:</p>
<pre><code># Convert downloaded podcast MP3/M4A to 16kHz mono WAV and transcribe locally
ffmpeg -i episode142.mp3 -ar 16000 -ac 1 -c:a pcm_s16le episode142.wav
./whisper-cli -m models/ggml-base.en.bin -f episode142.wav -osrt -otxt</code></pre>
<p>The <code>ggml-base.en</code> or <code>ggml-small.en</code> model runs faster than real-time on standard laptop CPUs, keeps confidential research or paid Patreon private-feed episodes 100% offline, and outputs both clean plain text for note-taking and timestamped <code>.srt</code> subtitles you can grep across hundreds of archived episodes.</p>

<h2>Fixing Android Background Sync &amp; Storage Bloat Traps</h2>
<p>New AntennaPod users occasionally notice two operational quirks on aggressive OEM Android skins (Xiaomi HyperOS, Samsung One UI, Realme UI): missed overnight auto-downloads and silent storage creep. To fix both permanently:</p>
<ul>
  <li><strong>Exempt AntennaPod From Deep Sleep:</strong> Set <em>Settings &rarr; Apps &rarr; AntennaPod &rarr; Battery &rarr; Unrestricted</em> so Android's Doze scheduler allows scheduled 5:00 AM Wi-Fi feed refreshes before your morning commute.</li>
  <li><strong>Enforce Episode Cache Limits:</strong> Under <em>Settings &rarr; Downloads &rarr; Auto Download</em>, enable <strong>Episode Cache = 10 to 20</strong> and turn on <strong>Delete After Playback</strong> (with a 1-hour grace period if you occasionally rewind finished shows).</li>
</ul>

<h2>Handling Private Patreon Feeds &amp; Chapter Navigation</h2>
<p>Paid supporter podcasts (such as Patreon, Memberful, or Supercast private RSS URLs) embed a personal authentication token directly inside the RSS URL. That makes your choice of podcast player even more critical: entering a tokenized private feed into a cloud-proxied app means the app vendor's servers gain a live copy of your paid feed credential. In <strong>AntennaPod</strong> or <strong>Kasts</strong>, private RSS URLs stay strictly on your device—just tap <em>Add Podcast &rarr; Add RSS address</em>, paste the tokenized link, and remember never to share raw OPML backups publicly without redacting private feed URLs first.</p>

<p>For long technical or history shows exceeding two hours, verify that your player supports embedded ID3/MP4 chapters and JSON <code>&lt;podcast:chapters&gt;</code> files. AntennaPod renders chapter artwork and timestamps cleanly on the player drawer and on Android Auto head units, letting you skip sponsor segments or jump directly to the Q&amp;A section without taking your eyes off the road.</p>
""",
    },
    {
        "id": 506,
        "slug": "best-android-file-manager-apps-smb-sftp-material-files-mixplorer",
        "title": "Best Android File Managers With SMB, SFTP & Archive Support: Material Files vs MiXplorer vs Amaze (2026)",
        "metaTitle": "Best Android File Managers (SMB, SFTP & Archives): Material Files vs MiXplorer (2026)",
        "metaDescription": "Compare Material Files, MiXplorer, Amaze, and Fossify File Manager for SMBv3 NAS mounting, Ed25519 SFTP streaming, 7z/RAR archives, and Android/data Scoped Storage access.",
        "metaKeywords": "material files vs mixplorer, best android file manager smb sftp 2026, amaze file manager review, android scoped storage android data access, stream smb video vlc mpv android",
        "excerpt": "Default OEM file apps choke on NAS shares, SFTP keys, and split archives while Play Store clones pack adware. Material Files and MiXplorer handle SMBv3, SFTP streaming, and Android Scoped Storage cleanly.",
        "description": "Technical comparison of Android file managers supporting SMBv2/v3, SFTP, WebDAV, and archives in 2026: Material Files, MiXplorer, Amaze, and Fossify File Manager.",
        "publishedAt": "2026-12-03T06:00:00.000Z",
        "updatedAt": "2026-12-03T06:00:00.000Z",
        "category": {"name": "Apps", "slug": "apps"},
        "tags": ["Android", "File Manager", "SMB", "SFTP", "Material Files", "Open Source"],
        "author": {"name": "Aditya Yogi", "slug": "aditya-yogi"},
        "altImage": "Android file manager architecture illustrating SMBv3 and SFTP DocumentProvider mounts streaming directly to local media players",
        "svg_badge": "ANDROID FILES 2026",
        "svg_title_1": "Android NAS & File Managers",
        "svg_title_2": "Material Files vs MiXplorer",
        "svg_sub_1": "Mount Windows SMBv3 shares and Linux SFTP servers cleanly over LAN,",
        "svg_sub_2": "stream 4K videos without pre-downloading, and extract encrypted archives.",
        "svg_cards": [
            {
                "title": "Material Files",
                "sub": "FOSS Material You",
                "b1": "GPLv3, zero ads or trackers",
                "b2": "SMBv2/3, SFTP, FTP & WebDAV",
                "b3": "SAF DocumentProvider bridge",
            },
            {
                "title": "MiXplorer",
                "sub": "Dual-Pane Powerhouse",
                "b1": "Free XDA / Paid Play Silver",
                "b2": "Tabs, batch regex & SQLite",
                "b3": "Built-in media & PDF addons",
            },
            {
                "title": "Amaze & Fossify",
                "sub": "Targeted FOSS Picks",
                "b1": "Amaze: basic SMB/SFTP plugins",
                "b2": "Fossify: offline-only hygiene",
                "b3": "Zero cleaner/adware bloat",
            },
        ],
        "diagram_title": "How Android File Managers Bridge SMBv3/SFTP & Scoped Storage",
        "diagram_subtitle": "Using SAF DocumentProviders and local HTTP loopback streams so apps open NAS files directly",
        "diagram_takeaway": "Use Material Files for auditable FOSS SMBv3/SFTP mounts and system-wide SAF integration.",
        "diagram_steps": [
            {
                "title": "1. Scoped Storage",
                "line1": "Grant All Files Access or",
                "line2": "Shizuku for Android/data",
                "metric": "API 30+ Scoped Bypass",
            },
            {
                "title": "2. Network Handshake",
                "line1": "Connect Windows SMBv3 (445)",
                "line2": "or Linux SFTP (Ed25519 key)",
                "metric": "Encrypted LAN / VPN",
            },
            {
                "title": "3. SAF / HTTP Bridge",
                "line1": "Expose remote share via SAF",
                "line2": "or local loopback stream URL",
                "metric": "Zero Pre-Download",
            },
            {
                "title": "4. Stream or Extract",
                "line1": "Play 4K MKV in MPV/VLC or",
                "line2": "extract AES-256 7z/ZIP fast",
                "metric": "Full Archive Control",
            },
        ],
        "faq": [
            {
                "title": "Is Material Files completely open source and safe?",
                "description": "Yes. Material Files is GPLv3 open-source software by Zhang Hai, available on both F-Droid and Google Play with zero ads, zero tracking libraries, and only the network permissions required for SMB/SFTP/FTP transfers."
            },
            {
                "title": "Why can't Material Files or MiXplorer open Android/data on Android 14/15/16 easily?",
                "description": "Google tightened Scoped Storage restrictions in Android 11+ and further restricted SAF access to Android/data and Android/obb in Android 13–15. Using Shizuku (wireless ADB elevation) inside MiXplorer or Material Files—or opening AOSP's hidden Files system document picker—restores legitimate access without root."
            },
            {
                "title": "Can I stream a 10 GB movie from my PC to Android without copying it to phone storage first?",
                "description": "Yes. Both Material Files and MiXplorer spin up a temporary local loopback HTTP stream (or Android content provider) when you tap a video on an SMBv3 or SFTP share, letting MPV or VLC buffer and seek smoothly over Wi-Fi."
            },
            {
                "title": "Why isn't MiXplorer on F-Droid?",
                "description": "MiXplorer is proprietary freeware distributed officially via XDA Forums (with optional paid Silver bundle on Google Play), not open source. Users who require publicly auditable source code should choose Material Files, Amaze, or Fossify File Manager."
            }
        ],
        "html": """
<p>Every Android phone ships with a basic file browser—usually Google's simplified <em>Files</em> app or an OEM wrapper—and almost all of them hit a wall the moment you do real technical work. Try mounting a Windows shared folder over SMBv3, connecting to a Linux home server with an Ed25519 SFTP key, inspecting an encrypted <code>.7z</code> archive, or navigating inside <code>Android/data</code>, and stock file managers give up. Worse, searching the Play Store surfaces dozens of ES File Explorer descendants packed with fake RAM boosters, ad overlays, and undisclosed telemetry.</p>

<p>Picking the right Android file manager comes down to two distinct engineering requirements: <strong>network protocol depth</strong> (SMBv2/v3, SFTP, WebDAV, and direct streaming) and <strong>Scoped Storage navigation</strong> without root. Across F-Droid and XDA, <strong>Material Files</strong>, <strong>MiXplorer</strong>, <strong>Amaze</strong>, and <strong>Fossify File Manager</strong> cover every legitimate workflow cleanly.</p>

<figure class="my-6"><img src="/posts/best-android-file-manager-apps-smb-sftp-material-files-mixplorer-diagram.svg" alt="Android file manager architecture diagram showing Scoped Storage permissions, SMBv3/SFTP network handshakes, SAF bridges, and direct media streaming" width="1200" height="460" /><figcaption>How modern Android file managers handle API 30+ Scoped Storage while streaming SMBv3 and SFTP NAS shares directly into media players.</figcaption></figure>

<h2>1. Material Files: Best Open-Source All-Rounder (SMBv3, SFTP &amp; SAF)</h2>
<p><strong>Material Files</strong> (GPLv3, available on F-Droid and Google Play) proves that an open-source utility can outperform commercial apps in both UI polish and low-level Linux correctness. Built with clean Material You theming and zero trackers, it packs features most users never realize exist until they need them:</p>
<ul>
  <li><strong>Modern SMBv2/SMBv3 &amp; SFTP Support:</strong> Unlike aging apps stuck on insecure SMBv1 (which Windows 11 and TrueNAS disable by default), Material Files negotiates SMBv2/v3 cleanly and supports password or SSH private-key authentication over SFTP, alongside FTP/FTPS and WebDAV.</li>
  <li><strong>Android Storage Access Framework (SAF) DocumentProvider:</strong> This is Material Files' killer architectural advantage. Because it registers as a system SAF provider, <em>other</em> Android apps—like text editors, PDF viewers, or backup tools—can use Android's standard file picker to open and save files directly onto your SFTP server or Windows NAS share as if it were local storage.</li>
  <li><strong>Direct Loopback Video Streaming:</strong> Tap an MKV or MP4 inside a remote SMB/SFTP share, choose <a href="/apps/best-open-source-video-players-android-vlc-mpv-just-player">MPV or VLC for Android</a>, and Material Files streams the file over a local content/HTTP bridge with instant timeline scrubbing and zero storage duplication.</li>
  <li><strong>Built-In FTP Server &amp; Linux Metadata:</strong> Turn your phone into a temporary local FTP server in one tap to pull photos onto a laptop browser, or inspect root/system partitions cleanly with octal permissions and symbolic links preserved.</li>
</ul>

<h2>2. MiXplorer: The Dual-Pane Power-User Swiss-Army Knife</h2>
<p>For over a decade, XDA's <strong>MiXplorer</strong> (free APK on XDA Forums, or paid <em>MiXplorer Silver</em> bundle on Google Play with add-ons pre-packaged) has remained the deepest feature-for-feature file manager ever built for Android. Its only trade-off is that it is <strong>closed-source proprietary software</strong>—so strict open-source purists prefer Material Files, while power users needing sheer capability swear by MiXplorer.</p>

<h3>Capabilities You Won't Find Elsewhere</h3>
<ul>
  <li><strong>Dual-Pane Landscape &amp; Tabbed Workflow:</strong> Drag files between two independent tabs (e.g., local <code>Downloads</code> on the left, Synology SMB share on the right) with background task queuing, pause/resume, and SHA-256 hash verification inside File Properties.</li>
  <li><strong>Regex Batch Renaming &amp; Embedded Editors:</strong> Rename 400 camera files using pattern rules, edit JSON/YAML/shell scripts with syntax highlighting, or inspect local app SQLite databases directly (when rooted or inside accessible folders).</li>
  <li><strong>Massive Protocol &amp; Archive Coverage:</strong> Supports SMBv2/v3, SFTP, WebDAV, 15+ cloud drives, and—via optional add-ons—extracts/creates AES-encrypted 7z, RAR5, TAR.XZ, and split multi-part archives.</li>
  <li><strong>Local HTTP/FTP/SMB Share Server:</strong> Host an instant web file browser or WebDAV server directly from your phone over Wi-Fi.</li>
</ul>

<h2>3. Amaze File Manager &amp; Fossify File Manager: Focused FOSS Alternatives</h2>
<ul>
  <li><strong>Amaze File Manager (GPLv3):</strong> Long-standing open-source dual-panel file browser with Material UI, app manager, and basic SMB/SFTP/FTP support (network protocols require its optional open-source Cloud plugin). Reliable, though Material Files feels noticeably snappier on massive directories and modern Android releases.</li>
  <li><strong>Fossify File Manager (GPLv3):</strong> Born from the community fork of Simple Mobile Tools, Fossify strips out <em>all</em> internet permissions entirely. If you strictly manage local photos, SD cards, and USB-C OTG thumb drives—and want cryptographic assurance that your file browser can never touch a network socket—Fossify is ideal.</li>
</ul>

<h2>Comparison Matrix: Best Android File Managers (2026)</h2>
<table>
  <thead>
    <tr>
      <th>App</th>
      <th>License &amp; Source</th>
      <th>SMBv2/v3 &amp; SFTP</th>
      <th>Archives (7z/RAR/ZIP)</th>
      <th>SAF Provider?</th>
      <th>Best For</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Material Files</strong></td>
      <td>GPLv3 (FOSS)</td>
      <td>Yes (native + SSH keys)</td>
      <td>Extract 7z/zip/tar/rar</td>
      <td>Yes (system-wide)</td>
      <td>Best everyday &amp; NAS FOSS app</td>
    </tr>
    <tr>
      <td><strong>MiXplorer</strong></td>
      <td>Proprietary (XDA/Play)</td>
      <td>Yes (SMB/SFTP/Cloud)</td>
      <td>Create &amp; extract (7z/RAR5)</td>
      <td>Partial (internal bridge)</td>
      <td>Dual-pane power users &amp; editors</td>
    </tr>
    <tr>
      <td><strong>Amaze</strong></td>
      <td>GPLv3 (FOSS)</td>
      <td>Via FOSS Cloud plugin</td>
      <td>ZIP / TAR / RAR extract</td>
      <td>No</td>
      <td>Classic open-source explorer</td>
    </tr>
    <tr>
      <td><strong>Fossify File Manager</strong></td>
      <td>GPLv3 (FOSS)</td>
      <td>No (zero internet perm)</td>
      <td>ZIP compress/extract</td>
      <td>No</td>
      <td>Offline local &amp; USB OTG hygiene</td>
    </tr>
    <tr>
      <td><strong>Files by Google</strong></td>
      <td>Proprietary</td>
      <td>No</td>
      <td>ZIP extract only</td>
      <td>No</td>
      <td>Basic user cleanup only</td>
    </tr>
  </tbody>
</table>

<h2>Navigating Android Scoped Storage (<code>Android/data</code> &amp; <code>Android/obb</code>)</h2>
<p>Since Android 11—and even more aggressively in Android 14, 15, and 16—apps holding standard <code>MANAGE_EXTERNAL_STORAGE</code> are still blocked from reading other apps' private folders under <code>/sdcard/Android/data</code>. If you legitimately need to back up emulator save files or mod assets without root, follow one of two clean paths:</p>
<ol>
  <li><strong>Shizuku Wireless ADB Bridge:</strong> Pair <a href="/apps/best-package-installer-manager-apps-android-shizuku-obtainium">Shizuku via Wireless Debugging</a> inside Developer Options, then grant Material Files or MiXplorer permission through Shizuku. Both apps can then read and copy inside <code>Android/data</code> using ADB-level shell privileges without unlocking your bootloader.</li>
  <li><strong>AOSP System Files Shortcut:</strong> Some launchers and Material Files' "External storage" prompt invoke Android's built-in hidden <code>com.android.documentsui</code> picker, which retains system privilege to browse <code>Android/data</code> in split windows.</li>
</ol>

<h2>Step-by-Step: Mounting a Windows or Linux Share Cleanly</h2>
<p>To stream media or move backups reliably over Wi-Fi without exposing fragile FTP plaintext credentials:</p>
<ul>
  <li><strong>For Windows 11 PCs (SMBv3):</strong> Enable file sharing on your target folder, verify Network Profile is set to <em>Private</em>, and note your PC's LAN IP (<code>ipconfig</code>). In Material Files, tap the menu &rarr; <em>Add storage &rarr; SMB server</em>, enter the IP and your local Windows username/password (or dedicated non-admin share account—never a blank password, which Windows blocks by default).</li>
  <li><strong>For Linux / TrueNAS / Homelab (SFTP):</strong> Prefer SSH key authentication over passwords. Generate an Ed25519 key pair on your PC, add the public key to <code>~/.ssh/authorized_keys</code>, copy the private key securely to your phone, and import it directly inside Material Files' <em>Add storage &rarr; SFTP server</em> dialog.</li>
  <li><strong>For Heavy Encrypted Archives or Multi-Gigabyte Phone Transfers:</strong> If you frequently extract multi-gigabyte password-protected RAR5/7z bundles, pair Material Files with our tested picks in <a href="/apps/best-open-source-archive-zip-extractor-apps-7zip-peazip-zarchiver">7-Zip, PeaZip, and ZArchiver</a>; and when moving 20 GB video shoots ad-hoc between a friend's laptop and your phone without configuring shares, follow our <a href="/apps/how-to-transfer-large-files-android-pc-wirelessly-fast">fast wireless Android-to-PC transfer guide</a>.</li>
</ul>

<h2>Troubleshooting Windows 11 SMBv3 Errors &amp; Slow LAN Speeds</h2>
<p>Nine out of ten "Connection Refused" or "Logon Failure" errors when connecting Android file managers to a Windows 11 desktop come from three predictable settings:</p>
<ol>
  <li><strong>Insecure Guest Logons Blocked by Default:</strong> Windows 11 24H2 enforces SMB signing and blocks unauthenticated guest shares. Do not rely on "Everyone / No Password" shares; create a dedicated standard Windows user (e.g., <code>nas_share</code>) with a strong password and grant it Read or Read/Write permission on the shared folder's <em>Sharing &rarr; Advanced Sharing &rarr; Permissions</em> tab and NTFS <em>Security</em> tab.</li>
  <li><strong>Windows Firewall Blocking Port 445 on Public Wi-Fi:</strong> If Windows classified your home router as a <em>Public Network</em>, inbound TCP port 445 is dropped silently. Open <em>Settings &rarr; Network &amp; internet &rarr; Wi-Fi / Ethernet</em> and switch the profile to <strong>Private network</strong>.</li>
  <li><strong>Dynamic DHCP IP Changes Breaking Bookmarks:</strong> Reserve a static LAN IP for your PC or NAS inside your router's DHCP table (or use mDNS/hostname resolution where supported) so Material Files bookmarks keep working after router reboots.</li>
</ol>

<h2>Transfer Speed Benchmarks &amp; Archive Security Hygiene</h2>
<p>If an SMB copy crawls at 8 MB/s when your Wi-Fi router advertises Gigabit speeds, check whether your phone dropped onto the 2.4 GHz band or whether your PC is double-hopping over a commercial VPN without split tunneling. On clean 5 GHz Wi-Fi 6 (80 MHz channel) to a wired Gigabit NAS, Material Files and MiXplorer routinely sustain <strong>45–85 MB/s over SMBv3</strong>—more than fast enough to seek 60 Mbps 4K Blu-ray remuxes smoothly and twice as fast as USB 2.0 OTG ports found on budget phones.</p>

<p>When archiving sensitive tax folders or backups before uploading them over SMB/SFTP, remember that standard ZIP encryption (ZipCrypto) is trivially crackable in seconds. Always choose <strong>AES-256 encryption</strong>—or better yet, create a <code>.7z</code> archive with <strong>Encrypt file names</strong> enabled (equivalent to <code>-mhe=on</code>) in MiXplorer or 7-Zip so even file listings inside the archive stay opaque. Finally, review file manager permissions once a quarter: an offline local manager like Fossify needs zero network access, while network-capable managers like Material Files never need Accessibility, Contacts, or Background Location permissions.</p>

<h2>Practical Recommendation: Which Android File Manager Should You Install?</h2>
<ul>
  <li><strong>Best Default for 90% of Users (Material Files):</strong> Install Material Files from F-Droid or Google Play if you want clean Material You aesthetics, auditable GPLv3 source code, modern SMBv3/SFTP NAS mounting, and system-wide SAF DocumentProvider integration so any app can open remote files.</li>
  <li><strong>Best for Power-User Dual-Pane Work (MiXplorer):</strong> Grab MiXplorer from the official XDA thread (or MiXplorer Silver on Google Play) if you constantly batch-rename raw camera folders with regex, inspect SQLite/JSON configs, or create split encrypted 7z/RAR5 archives on the go.</li>
  <li><strong>Best for Zero-Network Offline Devices (Fossify File Manager):</strong> Use Fossify on dedicated offline tablets, dashcam microSD workflows, or privacy-hardened secondary profiles where no app should even hold the <code>INTERNET</code> permission.</li>
</ul>
""",
    },
]

check_svg_limits(posts)
save_batch(posts, valid_new_routes=planned_routes)
