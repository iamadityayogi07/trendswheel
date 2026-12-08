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
        if len(p["metaTitle"]) > 70: errs.append(f"{pid} metaTitle too long: {len(p['metaTitle'])}")
        if not (145 <= len(p["metaDescription"]) <= 160): errs.append(f"{pid} metaDescription len {len(p['metaDescription'])}")
        desc_w = len(strip_tags(p["description"]).split())
        exc_w = len(strip_tags(p["excerpt"]).split())
        m_first_p = re.search(r"<p[^>]*>([\s\S]*?)</p>", p["html"])
        first_p_w = len(strip_tags(m_first_p.group(1)).split()) if m_first_p else 0
        total_w = count_words(p["html"])
        print(f"Pre-check #{pid}: desc={desc_w}w, excerpt={exc_w}w, first_p={first_p_w}w, total={total_w}w, metaTitle={len(p['metaTitle'])}c, metaDesc={len(p['metaDescription'])}c")
        if not (90 <= desc_w <= 115): errs.append(f"{pid} description words {desc_w} out of 90-115")
        if not (90 <= exc_w <= 115): errs.append(f"{pid} excerpt words {exc_w} out of 90-115")
        if not (90 <= first_p_w <= 120): errs.append(f"{pid} first <p> words {first_p_w} out of 90-120")
        if total_w < 1650: errs.append(f"{pid} total html words {total_w} < 1650")
    if errs:
        print("META/WORD ERRORS:\n" + "\n".join(errs))
    return errs


POSTS = [
    {
        "id": 652,
        "slug": "best-open-source-notion-alternatives-self-hosted-appflowy-outline-anytype",
        "title": "Best Free Open-Source Notion Alternatives With Offline Local-First Databases: Anytype vs AppFlowy vs Outline vs SiYuan (2026)",
        "metaTitle": "Anytype vs AppFlowy vs Outline vs SiYuan: Open-Source Notion (2026)",
        "metaDescription": "Replace Notion without cloud lock-in or AI upsell bloat. Compare Anytype CRDT encryption, AppFlowy Rust/SQLite, Outline Postgres Docker, and SiYuan exports.",
        "metaKeywords": "open source notion alternatives, anytype vs appflowy vs outline vs siyuan, self hosted notion alternative docker, local first crdt workspace, siyuan markdown export, appflowy cloud docker compose, outline wiki postgres redis, notion offline database alternative",
        "description": "Compare the strongest open-source Notion alternatives that eliminate proprietary cloud lock-in, mandatory online sign-ins, and aggressive Notion AI upsell banners. This technical evaluation examines Anytype for zero-knowledge CRDT object graphs and peer-to-peer sync, AppFlowy for Rust-backed local SQLite storage with optional AppFlowy Cloud Docker hosting, Outline for fast PostgreSQL and Redis team wikis behind OIDC SSO, and SiYuan for offline-first SQLite block referencing with clean Markdown export fidelity. Includes Docker Compose manifests, backup node commands, RAM benchmarks, and export integrity tests so your structured notes, relational tables, and knowledge bases remain readable forever.",
        "excerpt": "Notion stores your structured notes, relational databases, and wikis behind proprietary cloud APIs that degrade completely offline and push constant AI subscription prompts. Switching to an open-source local-first workspace puts your blocks back into verifiable SQLite files, encrypted CRDT graphs, or self-hosted PostgreSQL containers you actually control. We benchmark Anytype, AppFlowy, Outline, and SiYuan across offline database responsiveness, Markdown export fidelity, Docker Compose memory footprint, real-time conflict resolution, and self-hosted sync options so individuals and engineering teams can choose the exact Notion replacement that matches their privacy and collaboration needs.",
        "publishedAt": "2026-12-08T05:35:00.000Z",
        "updatedAt": "2026-12-08T05:35:00.000Z",
        "category": CATEGORY,
        "tags": ["Anytype", "AppFlowy", "Outline", "SiYuan", "Self-Hosted", "Local-First"],
        "author": ADITYA,
        "altImage": "Four-stage open-source Notion replacement architecture comparing local SQLite and CRDT storage, self-hosted sync engines, Markdown portability, and multi-device editing",
        "svg_badge": "LOCAL-FIRST WIKI",
        "svg_title_1": "Open-Source Notion Alternatives",
        "svg_title_2": "Without Cloud Lock-In or AI Bloat",
        "svg_sub_1": "Compare Anytype CRDT encryption, AppFlowy Rust/SQLite, Outline team wikis,",
        "svg_sub_2": "and SiYuan block databases across offline speed, Docker RAM, and exports.",
        "svg_cards": [
            {
                "title": "Anytype",
                "sub": "CRDT Encrypted Graph",
                "b1": "Local-first P2P IPFS/CRDT sync",
                "b2": "Typed Objects, Sets & Relations",
                "b3": "Zero-knowledge Ed25519 keys",
            },
            {
                "title": "AppFlowy & SiYuan",
                "sub": "Local SQLite Engines",
                "b1": "Rust + Flutter or Go block DB",
                "b2": "Offline Kanban & grid tables",
                "b3": "Clean Markdown + JSON backups",
            },
            {
                "title": "Outline",
                "sub": "Team Wiki on Docker",
                "b1": "PostgreSQL + Redis + S3 store",
                "b2": "OIDC/SAML SSO & instant search",
                "b3": "Native CommonMark round-trip",
            },
        ],
        "diagram_title": "Local-First & Self-Hosted Notion Alternative Architecture",
        "diagram_subtitle": "Comparing CRDT/SQLite storage, self-hosted sync relays, and Markdown export pipelines",
        "diagram_steps": [
            {
                "title": "1. Storage Engine",
                "line1": "Local SQLite WAL, CRDT",
                "line2": "object store, or Postgres",
                "metric": "Zero Cloud Dependency",
            },
            {
                "title": "2. Sync & Conflict",
                "line1": "Anysync P2P nodes, WebDAV",
                "line2": "S3 chunks, or Yjs OT/CRDT",
                "metric": "Offline Merge Safety",
            },
            {
                "title": "3. Auth & Privacy",
                "line1": "Client-side E2EE keys or",
                "line2": "self-hosted OIDC / Authentik",
                "metric": "Zero AI Upsell Bloat",
            },
            {
                "title": "4. Exit & Export",
                "line1": "Verify standard Markdown,",
                "line2": "YAML frontmatter & assets",
                "metric": "100% Portable Data",
            },
        ],
        "diagram_takeaway": "Use Anytype or SiYuan for encrypted offline notes, AppFlowy for UI, Outline for team wikis.",
        "faq": [
            {
                "title": "Which open-source Notion alternative preserves relational databases best offline?",
                "description": "AppFlowy and Anytype handle relational views best offline, though they model them differently. AppFlowy replicates Notion's Grid, Board, and Calendar views directly atop a local Rust and SQLite core, while Anytype uses typed Objects, Relations, and filtered Sets backed by a local CRDT store. SiYuan focuses on block-level SQLite indexing and attribute views (database tables) that work completely offline and export cleanly."
            },
            {
                "title": "Can Outline work completely offline like Obsidian or Anytype?",
                "description": "No. Outline is a client-server web application built on Node.js, PostgreSQL, Redis, and S3-compatible object storage. While your browser caches active tabs temporarily, Outline requires connectivity to your self-hosted server (or LAN/VPN) to create documents, index full-text search, and persist edits. It is designed to replace Notion for engineering teams, not offline single-player note-taking."
            },
            {
                "title": "Why does Markdown export fidelity matter when leaving Notion?",
                "description": "Notion wraps pages in proprietary block JSON and often outputs broken UUID filenames, stripped callouts, and mangled CSV database relations when exported. SiYuan and Outline preserve clean CommonMark Markdown with intact relative image links, while Anytype exports Markdown alongside Protobuf/JSON snapshots so relational properties are never silently dropped."
            },
            {
                "title": "How much RAM does self-hosting AppFlowy Cloud vs Outline vs SiYuan require?",
                "description": "SiYuan's Docker container is the lightest at roughly 120 to 250 MB of RAM because it runs a single Go/Electron-free web binary backed by SQLite. Outline requires around 600 to 900 MB total across its Node app, PostgreSQL, Redis, and MinIO containers. Full AppFlowy Cloud (GoTrue auth, Postgres, Redis, MinIO, AI/worker services) typically demands 1.5 to 2.5 GB of RAM on a VPS."
            },
            {
                "title": "Does Anytype force you to use their paid cloud backup nodes?",
                "description": "No. Anytype gives you 1 GB of free encrypted backup on its hosted nodes, syncs directly over your local Wi-Fi LAN between desktop and phone without touching external servers, and publishes its official any-sync-dockercompose stack so you can run private headless sync and file nodes on your own Linux server."
            }
        ],
        "html": r"""
<p class="lead">Notion revolutionized team wikis and personal dashboards, yet its cloud-only architecture breaks the moment your Wi-Fi drops, locks relational tables behind proprietary APIs, and injects persistent AI upsell prompts across every empty line. Replacing it with a true local-first or self-hosted workspace restores sub-millisecond typing latency, deterministic backups, and long-term ownership of your writing. In this deep architectural breakdown, we compare <strong>Anytype</strong>, <strong>AppFlowy</strong>, <strong>Outline</strong>, and <strong>SiYuan</strong> across CRDT conflict resolution, PostgreSQL versus SQLite storage engines, Markdown export fidelity, and exact Docker Compose footprints so you can migrate off Notion without losing structured data.</p>

<h2>1. The Hidden Cost of Cloud-Only Workspaces (and What Replaces Them)</h2>
<p>When you type a slash command inside Notion, your client does not simply write bytes to an NVMe SSD. It dispatches transaction deltas to remote servers, queues optimistic state updates in IndexedDB, and requires online authentication tokens to render linked databases. If a vendor changes pricing tiers, suffers an outage, or flags an account, your entire second brain becomes read-only—or unreachable.</p>
<p>Open-source alternatives solve this problem using two distinct architectural philosophies. Understanding the split between <strong>local-first CRDT/SQLite apps</strong> and <strong>self-hosted client-server wikis</strong> prevents you from deploying the wrong stack:</p>
<ul>
  <li><strong>Local-First Desktop &amp; Mobile Apps (Anytype, AppFlowy, SiYuan):</strong> Your laptop and phone hold the complete database locally inside SQLite or an encrypted peer-to-peer object store. Edits commit to disk in under a millisecond even on an airplane, and synchronization happens asynchronously via <a href="/tech/crdt-conflict-free-replicated-data-types-local-first-sync-explained">Conflict-Free Replicated Data Types (CRDTs)</a>, WebDAV, S3, or self-hosted sync relays.</li>
  <li><strong>Self-Hosted Team Web Wikis (Outline, AppFlowy Cloud):</strong> A centralized Docker stack powered by PostgreSQL, Redis, and S3 object storage serves collaborative browser tabs over WebSockets. You gain instant company-wide search, granular RBAC permissions, and OIDC single sign-on, trading pure offline autonomy for fast team onboarding.</li>
</ul>

<figure class="my-6">
  <img src="/posts/best-open-source-notion-alternatives-self-hosted-appflowy-outline-anytype-diagram.svg" alt="Four-stage open-source Notion replacement architecture comparing local SQLite and CRDT storage, self-hosted sync engines, Markdown portability, and multi-device editing" width="1200" height="460" />
  <figcaption>Architectural comparison of local SQLite/CRDT storage engines, self-hosted Docker sync relays, authentication models, and lossless Markdown export pipelines.</figcaption>
</figure>

<h2>2. Anytype: Zero-Knowledge CRDT Object Graph &amp; Self-Hosted Sync</h2>
<p><strong>Anytype</strong> rejects Notion's rigid page-tree hierarchy in favor of a local-first, peer-to-peer graph built on Go (<code>anytype-heart</code>) and a custom CRDT protocol called <strong>any-sync</strong>. Every note, task, PDF, or contact is an <em>Object</em> with typed <em>Relations</em> (tags, dates, status, select lists), and you assemble Notion-style tables or Kanban boards using dynamic <em>Sets</em> and <em>Collections</em>.</p>

<h3>Why Anytype Excels on Privacy &amp; Offline Speed</h3>
<ul>
  <li><strong>Client-side cryptographic ownership:</strong> Your vault generates an Ed25519/BIP39 12-word recovery phrase locally. All objects and attached files are encrypted on-device before leaving your machine—meaning even if you use Anytype's hosted backup nodes, the server sees only opaque ciphertext.</li>
  <li><strong>Zero-server LAN peer-to-peer sync:</strong> When your laptop and Android/iOS phone share the same home Wi-Fi or Tailscale subnet, Anytype clients discover each other over mDNS/QUIC and synchronize deltas directly without touching external cloud servers.</li>
  <li><strong>Self-hosted <code>any-sync</code> coordinator:</strong> For remote sync across cellular networks, you can deploy Anytype's official <code>any-sync-dockercompose</code> stack (coordinator, consensus, tree, and MinIO/S3 filenode) on a $5 VPS and swap the client network configuration JSON inside desktop settings.</li>
</ul>

<pre><code># Deploy your own private Anytype any-sync node on Ubuntu/Debian
git clone https://github.com/anyproto/any-sync-dockercompose.git
cd any-sync-dockercompose
cp .env.override.example .env.override
# Edit EXTERNAL_LISTEN_HOSTS to your server IP or Tailscale domain
make start

# Export generated client network config for Desktop/Mobile import:
cat etc/client.yml</code></pre>

<div class="callout">
  <strong>Anytype Trade-off to Know:</strong> Anytype is <em>source-available</em> (Any Source Available License 1.0) rather than pure OSI-approved GPL/MIT, and its shared multiplayer permissions are oriented toward small trusted spaces rather than 200-person enterprise RBAC wikis. Also, because objects are stored in Protobuf/BadgerDB structures locally, you rely on Anytype's built-in Markdown or Protobuf exporter rather than editing raw <code>.md</code> files directly in VS Code like you would with <a href="/apps/best-markdown-knowledge-base-apps-android-obsidian-logseq">Obsidian or Logseq</a>.
</div>

<h2>3. AppFlowy: Rust-Powered Notion UI Parity &amp; Optional Docker Cloud</h2>
<p>If your muscle memory demands Notion's exact block editor, slash menus, inline database grids, Kanban boards, and calendar views—without Electron memory bloat—<strong>AppFlowy</strong> is the closest structural clone. Written in Flutter for cross-platform UI rendering and Rust (<code>appflowy-core</code>) for local persistence, AppFlowy keeps idle RAM significantly lower than Electron wrappers while writing directly to a local RocksDB/SQLite store on disk.</p>

<h3>Local Mode vs. Self-Hosted AppFlowy Cloud</h3>
<ul>
  <li><strong>Pure offline local mode:</strong> You can launch AppFlowy desktop completely offline with zero account creation. Databases, multi-select tags, checklists, and embedded images stay inside a local folder you can back up via Restic, Syncthing, or your <a href="/apps/best-self-hosted-cloud-drive-nextcloud-owncloud-ocis-filebrowser">self-hosted Nextcloud or Seafile drive</a>.</li>
  <li><strong>Self-hosted AppFlowy Cloud:</strong> When you need cross-device sync or guest sharing, AppFlowy publishes an AGPLv3 Docker Compose stack bundling PostgreSQL (with <code>pgvector</code>), Redis, GoTrue authentication, MinIO object storage, and the Rust backend. Unlike Notion, AI plugins in self-hosted AppFlowy can be left disabled or pointed strictly to a local Ollama endpoint—zero forced SaaS AI upsells.</li>
</ul>

<pre><code># Verify AppFlowy local data directory on Linux/macOS before snapshot backups
ls -lh ~/.local/share/appflowy/   # Linux
ls -lh ~/Library/Application\ Support/com.appflowy.AppFlowy/  # macOS

# Minimal check of AppFlowy Cloud container footprint after startup
docker stats --no-stream --format "table {{.Name}}\t{{.MemUsage}}\t{{.CPUPerc}}"</code></pre>

<h2>4. SiYuan: High-Speed SQLite Block Graph &amp; Unmatched Export Fidelity</h2>
<p><strong>SiYuan</strong> is an underappreciated powerhouse licensed under AGPLv3 that treats every single paragraph, heading, and list item as an addressable block indexed inside an embedded SQLite engine. While Notion slows down on documents exceeding 5,000 blocks, SiYuan queries backlinks, embeds live block transclusions, and renders SQL-backed Attribute Views (relational tables) instantaneously from local NVMe storage—making a huge difference once you understand <a href="/tech/sqlite-wal-mode-mvcc-concurrency-vs-client-server-databases-explained">how SQLite WAL mode handles concurrent reads and writes</a>.</p>

<h3>Why Technical Writers Love SiYuan</h3>
<ul>
  <li><strong>Cleanest CommonMark &amp; asset export:</strong> SiYuan stores notes locally as structured JSON alongside an indexed SQLite cache, and exports entire notebooks to standard <code>.md</code> files with cleanly resolved <code>assets/</code> relative paths—avoiding Notion's infamous 32-character hex UUID suffixes appended to every filename and folder.</li>
  <li><strong>Tiny Docker web-server footprint:</strong> Unlike AppFlowy Cloud's multi-container microservices, SiYuan's official Docker image (<code>b3log/siyuan</code>) runs as a single 150 MB container serving the full desktop-grade UI in any browser. Sync between desktop, Android, and iOS works natively over S3-compatible storage (MinIO, Backblaze B2, Cloudflare R2) or WebDAV with optional end-to-end AES encryption.</li>
</ul>

<pre><code># Lean single-container SiYuan Docker Compose with S3/WebDAV sync ready
services:
  siyuan:
    image: b3log/siyuan:latest
    container_name: siyuan
    command: ['--workspace=/siyuan/workspace/', '--accessAuthCode=${SIYUAN_AUTH_CODE}']
    ports:
      - "6806:6806"
    volumes:
      - ./siyuan_workspace:/siyuan/workspace
    environment:
      - PUID=1000
      - PGID=1000
      - TZ=UTC
    restart: unless-stopped</code></pre>

<h2>5. Outline: The Best Self-Hosted Team Wiki for Engineering Organizations</h2>
<p>If your primary use case is an internal engineering handbook, onboarding wiki, or RFC repository shared by 5 to 500 teammates, local-first CRDT apps are often harder to administer than a clean web wiki. <strong>Outline</strong> (BSL 1.1, converting to Apache 2.0) delivers the fastest, cleanest collaborative wiki experience you can host on a single Linux VM.</p>
<p>Outline uses <strong>ProseMirror + Yjs</strong> for real-time multiplayer editing, indexes every document inside PostgreSQL full-text search, stores uploaded screenshots in MinIO/S3, and delegates login cleanly to Keycloak, Authentik, Google Workspace, or GitHub OAuth via OpenID Connect. Every page is natively backed by clean Markdown—meaning copying a section out of Outline or calling its REST API returns pure Markdown without scraping HTML soup.</p>

<pre><code># Core services in a production Outline self-hosted Docker Compose stack
services:
  outline:
    image: docker.getoutline.com/outlinewiki/outline:latest
    depends_on: [postgres, redis]
    ports:
      - "3000:3000"
    env_file: ./.env
    environment:
      - PGSSLMODE=disable
      - FILE_STORAGE=local # Or s3 with MinIO/R2 credentials
      - FORCE_HTTPS=true
  postgres:
    image: postgres:16-alpine
    volumes:
      - ./pgdata:/var/lib/postgresql/data
  redis:
    image: redis:7-alpine
    volumes:
      - ./redisdata:/data</code></pre>

<h2>6. Technical Comparison: Anytype vs AppFlowy vs SiYuan vs Outline</h2>
<table>
  <thead>
    <tr>
      <th>Architecture Dimension</th>
      <th>Anytype</th>
      <th>AppFlowy</th>
      <th>SiYuan</th>
      <th>Outline</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Storage Backend</strong></td>
      <td>Local CRDT + BadgerDB / Protobuf</td>
      <td>Local Rust SQLite / RocksDB (+ Postgres Cloud)</td>
      <td>Local JSON + SQLite FTS/Attribute Index</td>
      <td>PostgreSQL + Redis + S3/Local Disk</td>
    </tr>
    <tr>
      <td><strong>True Offline Editing</strong></td>
      <td>Full offline (desktop &amp; mobile)</td>
      <td>Full offline (desktop &amp; mobile)</td>
      <td>Full offline (desktop, mobile &amp; browser cache)</td>
      <td>Online server required (brief tab cache only)</td>
    </tr>
    <tr>
      <td><strong>Relational Databases</strong></td>
      <td>Object Types, Relations &amp; Sets (Strong)</td>
      <td>Notion-style Grid, Board &amp; Calendar (Strongest)</td>
      <td>SQL Attribute Views &amp; Block Embeds (Medium)</td>
      <td>Nested docs &amp; tables only (No Notion DBs)</td>
    </tr>
    <tr>
      <td><strong>Self-Hosted Server RAM</strong></td>
      <td>~500–800 MB (<code>any-sync</code> + MinIO)</td>
      <td>~1.5–2.5 GB (Full AppFlowy Cloud stack)</td>
      <td>~150–250 MB (Single Go binary container)</td>
      <td>~600–900 MB (Node + Postgres + Redis)</td>
    </tr>
    <tr>
      <td><strong>Markdown Export Fidelity</strong></td>
      <td>Good (Markdown + Protobuf asset bundle)</td>
      <td>Good (Markdown + CSV for grid tables)</td>
      <td>Excellent (Clean CommonMark + relative assets)</td>
      <td>Native (1:1 CommonMark API &amp; ZIP export)</td>
    </tr>
    <tr>
      <td><strong>AI Bloat / Upsell</strong></td>
      <td>Zero forced AI prompts</td>
      <td>Optional (Disable or point to local Ollama)</td>
      <td>Optional bring-your-own-key (off by default)</td>
      <td>Zero forced AI prompts</td>
    </tr>
  </tbody>
</table>

<h2>7. Migrating From Notion Without Breaking Relations or Assets</h2>
<p>Before deleting your Notion workspace, export carefully so embedded images and database relations survive the transition:</p>
<ol>
  <li><strong>Export as Markdown &amp; CSV (Never HTML/PDF):</strong> Inside Notion go to <em>Settings &amp; members &rarr; Settings &rarr; Export all workspace content</em>, choose <strong>Markdown &amp; CSV</strong>, enable <strong>Include subpages</strong>, and select <strong>Create folders for subpages</strong>.</li>
  <li><strong>Strip Notion's 32-character hex UUID hashes:</strong> Notion appends strings like <code>Engineering Roadmap 9f4c2a1b... .md</code> to every file and folder. AppFlowy and Anytype provide dedicated Notion ZIP importers that map CSV properties back into typed columns automatically; if importing into Outline or SiYuan, keep a quick backup ZIP before running any bulk rename script so relative image links stay intact.</li>
  <li><strong>Pair structured tasks properly:</strong> If half your Notion usage was actually sprint tickets or bug boards, consider keeping long-form docs in Outline/SiYuan while moving execution boards into a dedicated <a href="/apps/best-self-hosted-kanban-project-management-apps-vikunja-planka-plane">self-hosted Kanban tool like Vikunja, Planka, or Plane</a>.</li>
</ol>

<h2>8. Which Open-Source Notion Alternative Should You Deploy?</h2>
<ul>
  <li><strong>Choose Anytype</strong> if end-to-end encryption, mobile-to-desktop peer-to-peer sync over Wi-Fi, and object-based personal knowledge graphs matter more than enterprise team permissions.</li>
  <li><strong>Choose AppFlowy</strong> if you want Notion's exact slash-command UI, Kanban boards, and relational grid tables running natively in Rust without paying per-seat fees or seeing AI upsells.</li>
  <li><strong>Choose SiYuan</strong> if you live in bidirectional block links, want rock-solid CommonMark export fidelity, and want a lightweight 150 MB Docker + S3 sync stack.</li>
  <li><strong>Choose Outline</strong> if you need a fast, multi-user company wiki with Authentik/Google OIDC login and instant full-text search across thousands of engineering docs.</li>
</ul>
""",
    },
    {
        "id": 653,
        "slug": "best-self-hosted-kanban-project-management-apps-vikunja-planka-plane",
        "title": "Best Free Open-Source Trello & Jira Alternatives for Freelancers & Engineering Teams: Planka vs Vikunja vs Plane Self-Hosted (2026)",
        "metaTitle": "Planka vs Vikunja vs Plane: Self-Hosted Kanban & Jira (2026)",
        "metaDescription": "Ditch Trello limits and pricey Jira seats. Compare Planka, Vikunja CalDAV tasks, and Plane self-hosted by Docker RAM footprint, issue relations, and speed.",
        "metaKeywords": "planka vs vikunja vs plane, self hosted trello alternative docker, open source jira alternative self hosted, vikunja caldav sync, plane self hosted ram requirements, planka kanban docker compose, open source project management self hosted",
        "description": "Replace restrictive Trello free-tier limits and bloated Jira per-seat subscriptions with fast self-hosted Kanban and issue tracking stacks on your own Linux VPS or homelab. This architecture guide benchmarks Planka for snappy single-board Trello simplicity, Vikunja for CalDAV-synchronized GTD task lists and Gantt charts, and Plane Self-Hosted for full GitHub-linked sprint cycles, sub-issues, and blocking relations. We dissect exact Docker Compose RAM footprints from 110 MB to 3.8 GB, PostgreSQL and Redis dependencies, Caddy WebSocket reverse-proxy rules, automated database backup scripts, and Trello JSON migration pitfalls so solo freelancers and engineering teams can choose the right project tracker without overprovisioning VPS hardware.",
        "excerpt": "Trello caps workspace collaborators on free plans while Jira charges escalating per-seat fees and buries simple sprint boards under sluggish configuration menus. Self-hosting an open-source Kanban or issue tracker gives your freelance practice or engineering team full database ownership, snappy keyboard workflows, and zero sudden paywalls. We compare Planka, Vikunja, and Plane across real Docker Compose RAM consumption, CalDAV task synchronization with mobile calendars, GitHub and GitLab issue relations, WebSocket proxy requirements, and backup complexity so you do not deploy a 4 GB enterprise microservices stack when a 200 MB Go or Node container solves the job cleanly.",
        "publishedAt": "2026-12-08T05:25:00.000Z",
        "updatedAt": "2026-12-08T05:25:00.000Z",
        "category": CATEGORY,
        "tags": ["Planka", "Vikunja", "Plane", "Kanban", "Self-Hosted", "Project Management"],
        "author": ADITYA,
        "altImage": "Four-stage self-hosted Kanban and issue tracker selection pipeline comparing Planka, Vikunja, and Plane Docker footprints, CalDAV sync, and PostgreSQL backups",
        "svg_badge": "KANBAN & ISSUES",
        "svg_title_1": "Planka vs Vikunja vs Plane:",
        "svg_title_2": "Self-Hosted Trello & Jira Replacements",
        "svg_sub_1": "Benchmark Docker RAM footprints, CalDAV mobile task sync, issue relations,",
        "svg_sub_2": "and PostgreSQL backup pipelines for freelancers and engineering teams.",
        "svg_cards": [
            {
                "title": "Planka",
                "sub": "Pure Trello Simplicity",
                "b1": "Real-time WebSocket Kanban UI",
                "b2": "Lean Node + Postgres (~220 MB)",
                "b3": "Zero sprint/backlog clutter",
            },
            {
                "title": "Vikunja",
                "sub": "CalDAV + GTD + Kanban",
                "b1": "Go + SQLite/Postgres (~110 MB)",
                "b2": "Native CalDAV mobile task sync",
                "b3": "List, Gantt, Table & Board views",
            },
            {
                "title": "Plane",
                "sub": "Linear & Jira Rival",
                "b1": "Cycles, Modules & Sub-issues",
                "b2": "GitHub/GitLab PR state sync",
                "b3": "Needs ~2.5-4 GB Docker RAM",
            },
        ],
        "diagram_title": "Right-Sizing Self-Hosted Kanban & Issue Trackers",
        "diagram_subtitle": "Matching team complexity and VPS memory budgets across Vikunja, Planka, and Plane",
        "diagram_steps": [
            {
                "title": "1. Scope Audit",
                "line1": "Solo GTD tasks, visual",
                "line2": "boards, or sprint cycles?",
                "metric": "Avoid Over-Engineering",
            },
            {
                "title": "2. Stack Sizing",
                "line1": "Vikunja ~110 MB, Planka",
                "line2": "~220 MB, Plane ~3 GB RAM",
                "metric": "Right-Sized VPS Cost",
            },
            {
                "title": "3. Sync & Hooks",
                "line1": "Enable CalDAV mobile sync,",
                "line2": "OIDC SSO & Git webhooks",
                "metric": "Zero Manual Updates",
            },
            {
                "title": "4. Pg_dump Backups",
                "line1": "Snapshot Postgres DB +",
                "line2": "attachment volumes nightly",
                "metric": "RPO Under 24 Hours",
            },
        ],
        "diagram_takeaway": "Run Vikunja for CalDAV tasks, Planka for visual boards, and Plane for engineering sprints.",
        "faq": [
            {
                "title": "Can Vikunja sync tasks directly with Tasks.org on Android or Apple Reminders?",
                "description": "Yes, via Vikunja's built-in CalDAV server endpoint (/dav/principals/). However, there are two important caveats: Vikunja's CalDAV interface is best suited for due dates, priorities, and completion states inside a project list rather than complex multi-column Kanban transitions, and you should verify whether your client expects VTODO support (Tasks.org and Thunderbird support VTODO cleanly, while Google Calendar does not)."
            },
            {
                "title": "Why does Plane Self-Hosted use so much more RAM than Planka or Vikunja?",
                "description": "Planka runs a compact Sails/Node.js backend with PostgreSQL, and Vikunja compiles to a single Go binary. Plane Community Edition is a full microservices suite running Next.js frontend containers, Django/Gunicorn API workers, Celery background queues, Redis, RabbitMQ, PostgreSQL, and MinIO object storage—pushing baseline idle RAM between 2.2 GB and 3.8 GB."
            },
            {
                "title": "Does Planka support task dependencies, recurring tasks, or time tracking?",
                "description": "Out of the box, Planka intentionally mirrors classic Trello: lists, cards, labels, checklists, due dates, file attachments, and real-time card comments. It does not natively enforce blocking issue relations or recurring cron tasks. If you need blocking/blocked-by relationships or Gantt timelines, choose Vikunja or Plane instead."
            },
            {
                "title": "Is Plane Community Edition completely free for unlimited engineering team members?",
                "description": "Yes. Plane Community Edition is AGPLv3-licensed and supports unlimited workspaces, projects, cycles, modules, and team seats on your own server. Plane reserves enterprise features such as SAML SSO, workspace-wide audit logs, and custom role matrices for its paid commercial editions."
            }
        ],
        "html": r"""
<p class="lead">Trello's aggressive free-tier collaborator caps and Jira's escalating per-seat subscriptions push many freelancers and software teams toward self-hosted alternatives—only for admins to get burned by heavyweight microservices stacks that devour 4 GB of VPS RAM just to move three cards across a board. Choosing between <strong>Planka</strong>, <strong>Vikunja</strong>, and <strong>Plane Self-Hosted</strong> comes down to matching your daily workflow mechanics—real-time Trello Kanban boards, CalDAV mobile task sync, or GitHub-linked engineering sprint cycles—to realistic Docker resource limits. This guide benchmarks all three across RAM footprints, PostgreSQL and Redis dependencies, issue relations, reverse-proxy WebSocket setup, and production Docker Compose deployments.</p>

<h2>1. Three Distinct Project Models: Pick the Complexity You Actually Use</h2>
<p>Before pulling container images onto your server, map your daily work against three architectural tiers. Deploying an engineering sprint tracker for freelance client deliverables adds friction you will stop updating within two weeks; conversely, forcing 40 microservices bugs onto a flat Trello board creates invisible dependencies.</p>
<ul>
  <li><strong>Visual Kanban Boards (Planka):</strong> Designed strictly for drag-and-drop columns, rich card descriptions, checklists, file attachments, and live WebSocket updates across teammates. Zero sprint velocity charts, zero story points.</li>
  <li><strong>GTD Tasks + Multi-View Projects (Vikunja):</strong> Bridges personal to-do lists and lightweight team boards. Every project toggles cleanly between List, Kanban, Gantt chart, and Table views while exposing CalDAV endpoints for mobile task apps.</li>
  <li><strong>Linear &amp; Jira Engineering Suites (Plane):</strong> Built around software lifecycles—backlog triage, time-boxed Cycles (sprints), Modules (epics), parent/sub-issue hierarchies, blocking relations, and automated GitHub/GitLab pull-request state transitions.</li>
</ul>

<figure class="my-6">
  <img src="/posts/best-self-hosted-kanban-project-management-apps-vikunja-planka-plane-diagram.svg" alt="Four-stage self-hosted Kanban and issue tracker selection pipeline comparing Planka, Vikunja, and Plane Docker footprints, CalDAV sync, and PostgreSQL backups" width="1200" height="460" />
  <figcaption>Sizing self-hosted project management stacks by workflow scope, container RAM requirements, CalDAV/Git integrations, and nightly PostgreSQL snapshot rules.</figcaption>
</figure>

<h2>2. Planka: The Snappiest Open-Source Trello Replacement</h2>
<p><strong>Planka</strong> (AGPLv3) replicates everything people loved about early Trello without Power-Up paywalls, workspace seat limits, or sluggish client rendering. Built with React/Redux on the frontend and Node.js + PostgreSQL on the backend, Planka updates card drags, label changes, and Markdown comments across open browser tabs instantaneously over WebSockets.</p>

<h3>Where Planka Shines (and Where It Stops)</h3>
<ul>
  <li><strong>Tiny resource footprint:</strong> A running Planka instance plus PostgreSQL 16 consumes roughly <strong>180–260 MB of RAM</strong> idle—easily fitting on a $4/month ARM VPS or alongside existing containers in <a href="/apps/best-free-docker-desktop-alternatives-podman-orbstack-colima-rancher">Podman or Docker</a>.</li>
  <li><strong>OIDC SSO &amp; clean Markdown cards:</strong> Planka supports OpenID Connect out of the box (Authentik, Keycloak, Google), per-board member roles, card timers/due dates, and drag-and-drop image previews.</li>
  <li><strong>Intentional simplicity limits:</strong> There are no cross-board dependency graphs, no recurring task automations, and no native CalDAV sync. If you work as a designer, agency, or small ops team managing client pipelines, that restraint is a feature rather than a bug.</li>
</ul>

<pre><code># Lean Planka + PostgreSQL 16 Docker Compose (binds cleanly behind Caddy/Nginx)
services:
  planka:
    image: ghcr.io/plankanban/planka:latest
    restart: on-failure
    ports:
      - "127.0.0.1:3005:1337"
    volumes:
      - ./user-avatars:/app/public/user-avatars
      - ./project-background-images:/app/public/project-background-images
      - ./attachments:/app/private/attachments
    environment:
      - BASE_URL=https://boards.yourdomain.com
      - DATABASE_URL=postgresql://postgres:${PG_PASS}@postgres/planka
      - SECRET_KEY=${PLANKA_SECRET_64HEX}
    depends_on:
      postgres:
        condition: service_healthy

  postgres:
    image: postgres:16-alpine
    restart: on-failure
    volumes:
      - ./db-data:/var/lib/postgresql/data
    environment:
      - POSTGRES_DB=planka
      - POSTGRES_PASSWORD=${PG_PASS}
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U postgres -d planka"]
      interval: 10s
      timeout: 5s
      retries: 5</code></pre>

<h2>3. Vikunja: CalDAV Sync, Gantt Timelines &amp; 110 MB Go Efficiency</h2>
<p><strong>Vikunja</strong> (AGPLv3) compiles its entire API server into a single Go binary paired with a modern Vue.js frontend. For freelancers juggling client deliverables alongside personal errands—or small teams wanting Todoist speed plus Kanban boards—Vikunja hits a sweet spot that neither Planka nor Plane covers.</p>

<h3>Technical Capabilities That Separate Vikunja</h3>
<ul>
  <li><strong>Single-container SQLite or Postgres deployment:</strong> For 1–10 users, Vikunja runs straight off embedded SQLite with zero external database containers, idling around <strong>90–140 MB of RAM</strong>. Scaling up simply swaps the environment variable to PostgreSQL or MariaDB plus Redis.</li>
  <li><strong>Native CalDAV (<code>VTODO</code>) synchronization:</strong> Vikunja exposes a CalDAV endpoint so your tasks sync bidirectionally with Thunderbird Tasks on desktop and privacy-first clients like Tasks.org from our <a href="/apps/best-android-productivity-widget-calendar-apps-fossify-etimeline-business">Android calendar and tasks widget guide</a>. You can capture a task on your phone lock screen offline and watch it appear inside your Vikunja Kanban bucket once reconnected.</li>
  <li><strong>Issue relations &amp; Gantt views:</strong> Unlike Planka, Vikunja supports typed relations (<em>blocking</em>, <em>blocked by</em>, <em>related</em>, <em>duplicate</em>, <em>subtask</em>), recurring tasks, saved filter views across projects, and native Trello/Todoist/Microsoft To Do importers.</li>
</ul>

<div class="callout">
  <strong>CalDAV Reality Check:</strong> CalDAV stores standard <code>VTODO</code> items, which lack native multi-column Kanban bucket metadata. When syncing with Tasks.org, map each Vikunja project to a list cleanly, and keep complex board-column transitions inside the Vikunja web UI or mobile PWA so bucket positions stay intact.
</div>

<h2>4. Plane Self-Hosted: True Jira &amp; Linear Parity (With Real RAM Costs)</h2>
<p>When an engineering team outgrows flat Kanban boards, <strong>Plane</strong> (AGPLv3 Community Edition) delivers the crisp keyboard-driven UX of Linear combined with Jira's structural rigor. Instead of forcing engineers through 12 modal dialogs to log a bug, Plane uses fast command palettes (<code>Cmd/Ctrl + K</code>), inline state toggles, and clean Markdown issue descriptions.</p>

<h3>Why Engineering Teams Pick Plane Over Jira</h3>
<ul>
  <li><strong>Cycles, Modules &amp; Intake triage:</strong> Group work into active 2-week Cycles with automated burndown charts, organize cross-sprint features into Modules, and route external user bug reports into an Intake queue before promoting them to engineering backlogs.</li>
  <li><strong>Deep issue relations &amp; Git hooks:</strong> Link parent/sub-issues, mark blocking dependencies, attach <a href="/apps/best-open-source-git-gui-clients-windows-mac-linux-gitbutler-lazygit-fork">Git branch and PR references</a>, and automate issue state changes when pull requests merge on GitHub or self-hosted GitLab.</li>
  <li><strong>Heavyweight microservices footprint:</strong> Unlike Vikunja's single Go container, Plane deploys separate containers for <code>web</code>, <code>space</code>, <code>api</code>, <code>worker</code>, <code>beat-worker</code>, <code>migrator</code>, <code>postgres</code>, <code>redis</code>, <code>rabbitmq</code>, and <code>minio</code>. Expect <strong>2.2 GB to 3.8 GB of RAM</strong> in production—do not try squeezing Plane onto a 1 GB free-tier cloud instance without severe swap thrashing.</li>
</ul>

<pre><code># Official Plane Community Edition quick installer &amp; safe RAM check
mkdir -p ~/plane-selfhost &amp;&amp; cd ~/plane-selfhost
curl -fsSL https://prime.plane.so/install/ | sh

# Verify all 10+ Plane microservices settled cleanly without OOM restarts
docker ps --format "table {{.Names}}\t{{.Status}}\t{{.Ports}}"
free -h</code></pre>

<h2>5. Complete Comparison: Planka vs Vikunja vs Plane Self-Hosted</h2>
<table>
  <thead>
    <tr>
      <th>Feature / Requirement</th>
      <th>Planka</th>
      <th>Vikunja</th>
      <th>Plane (Community Edition)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Best Target Audience</strong></td>
      <td>Freelancers, Agencies, Small Teams</td>
      <td>Solo Devs, Power Users, Small Teams</td>
      <td>Software &amp; Product Engineering Teams</td>
    </tr>
    <tr>
      <td><strong>Backend Stack</strong></td>
      <td>Node.js (Sails) + PostgreSQL</td>
      <td>Go Binary + SQLite / PostgreSQL</td>
      <td>Django + Next.js + Celery + RabbitMQ + MinIO</td>
    </tr>
    <tr>
      <td><strong>Idle RAM Footprint</strong></td>
      <td>~180–260 MB</td>
      <td>~90–140 MB (SQLite) / ~200 MB (PG)</td>
      <td>~2.2–3.8 GB across full stack</td>
    </tr>
    <tr>
      <td><strong>Views Available</strong></td>
      <td>Kanban Board only</td>
      <td>List, Kanban, Gantt, Table</td>
      <td>List, Kanban, Calendar, Spreadsheet, Gantt</td>
    </tr>
    <tr>
      <td><strong>Issue Relations &amp; Sub-tasks</strong></td>
      <td>Checklists inside cards only</td>
      <td>Subtasks, Blocking, Related, Duplicates</td>
      <td>Full Parent/Sub-issues, Cycles &amp; Modules</td>
    </tr>
    <tr>
      <td><strong>CalDAV Mobile Sync</strong></td>
      <td>No</td>
      <td>Yes (Built-in CalDAV VTODO endpoint)</td>
      <td>No (Web/PWA &amp; REST API/Webhooks)</td>
    </tr>
    <tr>
      <td><strong>Docs &amp; Wiki Pairing</strong></td>
      <td>Pair with <a href="/apps/best-open-source-notion-alternatives-self-hosted-appflowy-outline-anytype">Outline or SiYuan</a></td>
      <td>Pair with Outline or Nextcloud</td>
      <td>Built-in Pages (Basic wiki docs inside projects)</td>
    </tr>
  </tbody>
</table>

<h2>6. Reverse Proxy, WebSocket Upgrades &amp; OIDC Authentication Setup</h2>
<p>All three project trackers rely heavily on persistent connections or clean header forwarding to behave snappily behind HTTPS. If you deploy Planka or Plane behind Nginx without WebSocket upgrade headers, dragging a card across columns triggers silent UI desyncs until you manually refresh the browser tab.</p>
<p><strong>Caddy</strong> handles WebSocket upgrades automatically without manual header stanzas, while Nginx requires explicit <code>Upgrade</code> and <code>Connection</code> directives alongside generous client upload limits so engineers can attach log archives or screen recordings to tickets:</p>

<pre><code># Nginx reverse proxy snippet for Planka / Plane WebSockets &amp; 50MB attachments
server {
    server_name boards.yourdomain.com;
    client_max_body_size 50M;

    location / {
        proxy_pass http://127.0.0.1:3005;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_set_header Host $host;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}</code></pre>

<p>For teams of three or more people, avoid maintaining separate passwords inside each container. Both Planka and Vikunja support OpenID Connect (OIDC) natively through environment variables—letting you connect Authentik, Keycloak, Google Workspace, or GitHub SSO so revoking an employee or contractor's access immediately locks out their Kanban boards as well.</p>

<h2>7. Migrating From Trello &amp; Jira Without Losing Attachment History</h2>
<p>Leaving cloud SaaS cleanly requires exporting structured JSON rather than flat CSV spreadsheets—otherwise comment threads, checklist order, and label color mappings get mangled:</p>
<ol>
  <li><strong>Export Trello boards as JSON:</strong> Open your Trello board menu, choose <em>Print and export &rarr; Export as JSON</em>. Vikunja includes a native Trello importer that maps lists into buckets, preserves due dates and labels, and pulls remote Trello attachment URLs while your source board remains active—do not delete the Trello board until attachment downloads complete locally. Planka also supports community JSON import scripts that recreate columns, card descriptions, and checklists directly over its REST API.</li>
  <li><strong>Clean Jira CSV exports before importing into Plane:</strong> Jira's CSV exporter flattens parent-child epic links into custom text columns and strips rich formatting into Jira wiki markup. Map statuses (<code>To Do</code>, <code>In Progress</code>, <code>In Review</code>, <code>Done</code>) cleanly inside Plane's built-in Jira/GitHub/Linear importer API, and verify assignee email addresses match existing Plane workspace members before triggering bulk imports so historical sprint tickets do not get assigned to orphaned placeholder users.</li>
</ol>

<h2>8. Automated Backups &amp; Freelance Invoicing Workflow Integration</h2>
<p>Self-hosting project management means a corrupted Docker volume or botched upgrade costs you active client history if you skip automated backups. Schedule a daily cron script that runs an atomic <code>pg_dump</code> alongside an incremental Restic/rsync copy of uploaded card attachments—never copy raw running PostgreSQL data directories without stopping the container or using <code>pg_dump</code>.</p>

<pre><code># Nightly atomic PostgreSQL backup script for Planka or Vikunja
#!/usr/bin/env bash
set -euo pipefail
STAMP=$(date +%F)
BACKUP_DIR="/srv/backups/kanban/${STAMP}"
mkdir -p "${BACKUP_DIR}"

docker exec kanban-postgres-1 pg_dump -U postgres -Fc planka &gt; "${BACKUP_DIR}/planka.dump"
tar -czf "${BACKUP_DIR}/attachments.tar.gz" /srv/docker/planka/attachments
find /srv/backups/kanban -maxdepth 1 -mtime +14 -exec rm -rf {} +</code></pre>

<p>For solo consultants, pairing Vikunja or Planka with a <a href="/apps/best-open-source-invoice-freelance-billing-apps-invoiceninja-crater-solidinvoice">self-hosted invoicing app like Invoice Ninja or Crater</a> keeps every billable milestone and client board cleanly separated from SaaS platforms that mine project metadata or hike per-seat rates every renewal cycle.</p>

<h2>9. Final Selection Guide</h2>
<ul>
  <li><strong>Pick Planka</strong> if you want zero configuration overhead, sub-250 MB memory usage, and pure Trello-style visual clarity for client or editorial pipelines.</li>
  <li><strong>Pick Vikunja</strong> if you want one lightweight 110 MB Go container that handles recurring personal tasks, mobile CalDAV sync, Gantt schedules, and shared team boards simultaneously.</li>
  <li><strong>Pick Plane Self-Hosted</strong> if you have 4+ GB of server RAM and need real sprint Cycles, parent/sub-issues, blocking dependencies, and automated GitHub/GitLab workflow triggers.</li>
</ul>
""",
    },
    {
        "id": 654,
        "slug": "best-self-hosted-forms-survey-booking-apps-cal-com-heyform-ohmyform",
        "title": "Best Open-Source Calendly, Typeform & Google Forms Alternatives Without Per-Seat Fees: Cal.com Self-Hosted vs Formbricks vs HeyForm (2026)",
        "metaTitle": "Cal.com vs Formbricks vs HeyForm: Open-Source Forms & Booking (2026)",
        "metaDescription": "Cut Calendly and Typeform per-seat fees and keep PII on your own server. Compare Cal.com self-hosted, Formbricks, HeyForm, and CryptPad Forms on Docker.",
        "metaKeywords": "cal.com self hosted docker, formbricks vs heyform, open source typeform alternative, calendly open source alternative self hosted, cryptpad forms encrypted, caldav calendar lock prevention, gdpr compliant self hosted forms",
        "description": "Eliminate escalating Calendly, Typeform, and Jotform per-seat subscriptions while keeping sensitive respondent PII and client scheduling metadata strictly on your own Linux VPS or private servers. This engineering comparison breaks down Cal.com Self-Hosted for multi-calendar scheduling and CalDAV race-condition lock prevention, Formbricks for privacy-first conditional logic surveys and in-app micro-polls, HeyForm for polished Typeform-style conversational intake flows, and CryptPad Forms for zero-knowledge client-side encrypted questionnaires. Includes exact Docker Compose manifests, PostgreSQL versus MongoDB storage trade-offs, DKIM-verified SMTP transactional mail validation, reverse-proxy rate limiting, and GDPR data-retention purge scripts for agencies, SaaS founders, and homelab operators.",
        "excerpt": "Cloud booking widgets and conversational form builders lock conditional logic, webhook automation, file uploads, and custom branding behind $20 to $90 monthly per-seat tiers while routing customer emails and booking calendars through third-party SaaS databases. Self-hosting open-source scheduling and survey tools puts every form submission, CalDAV availability lookup, webhook payload, and GDPR purge rule directly under your domain. We evaluate Cal.com Self-Hosted, Formbricks, HeyForm, and CryptPad Forms across container RAM usage, CalDAV double-booking prevention, conditional branching logic, transactional SMTP reliability, and zero-knowledge browser encryption so you can build an independent client intake stack without recurring SaaS subscriptions.",
        "publishedAt": "2026-12-08T05:15:00.000Z",
        "updatedAt": "2026-12-08T05:15:00.000Z",
        "category": CATEGORY,
        "tags": ["Cal.com", "Formbricks", "HeyForm", "CryptPad", "Self-Hosted", "GDPR"],
        "author": DEEPAK,
        "altImage": "Four-stage self-hosted booking and survey stack showing CalDAV availability checks, conditional form logic, PostgreSQL PII storage, and webhook/SMTP delivery",
        "svg_badge": "BOOKING & FORMS",
        "svg_title_1": "Self-Hosted Calendly & Typeform",
        "svg_title_2": "Without Per-Seat SaaS Fees",
        "svg_sub_1": "Deploy Cal.com booking, Formbricks conditional surveys, HeyForm intake,",
        "svg_sub_2": "and zero-knowledge CryptPad Forms with strict GDPR PII ownership.",
        "svg_cards": [
            {
                "title": "Cal.com",
                "sub": "Open-Source Scheduling",
                "b1": "CalDAV, Google & O365 checks",
                "b2": "Atomic slot locks stop clashes",
                "b3": "Next.js + Postgres (~1.2 GB)",
            },
            {
                "title": "Formbricks/HeyForm",
                "sub": "Typeform Alternatives",
                "b1": "Multi-step conditional branching",
                "b2": "Webhooks to CRM/n8n/Kanban",
                "b3": "Custom domain & zero branding",
            },
            {
                "title": "CryptPad Forms",
                "sub": "Zero-Knowledge Surveys",
                "b1": "Browser E2EE before upload",
                "b2": "Server never reads answers",
                "b3": "Ideal for HR & sensitive PII",
            },
        ],
        "diagram_title": "Self-Hosted Client Intake, Scheduling & PII Control Pipeline",
        "diagram_subtitle": "Preventing double-bookings and centralizing GDPR-compliant form submissions on your own domain",
        "diagram_steps": [
            {
                "title": "1. Public Intake",
                "line1": "Serve Cal.com or HeyForm",
                "line2": "under book.yourdomain.com",
                "metric": "Zero SaaS Branding",
            },
            {
                "title": "2. Logic & Locks",
                "line1": "Evaluate branching rules &",
                "line2": "serializable DB slot locks",
                "metric": "Zero Double-Bookings",
            },
            {
                "title": "3. Encrypted PII",
                "line1": "Store responses in local",
                "line2": "Postgres or E2EE CryptPad",
                "metric": "Full GDPR Ownership",
            },
            {
                "title": "4. Automations",
                "line1": "Fire signed webhooks &",
                "line2": "DKIM-verified SMTP invites",
                "metric": "99%+ Inbox Delivery",
            },
        ],
        "diagram_takeaway": "Deploy Cal.com for booking, Formbricks/HeyForm for logic, CryptPad for zero-knowledge PII.",
        "faq": [
            {
                "title": "How does Cal.com Self-Hosted prevent double-bookings across CalDAV and Google Calendar?",
                "description": "Cal.com queries all linked calendars (CalDAV, Apple iCloud, Google, Office 365) in real time when rendering slots, and wraps the final booking insertion inside a PostgreSQL transaction checking overlapping startTime and endTime windows on the host user. As long as your external CalDAV server propagates new events quickly and your Cal.com database is not bypassed, concurrent clicks on the same slot fail cleanly with a slot-unavailable error instead of creating two invites."
            },
            {
                "title": "Is Cal.com Self-Hosted completely free, or are some features paywalled?",
                "description": "Cal.com's core repository is AGPLv3 and free to self-host for individual scheduling, CalDAV sync, round-robin routing, and webhooks. However, Cal.com reserves certain enterprise modules—such as organization-wide white-labeling, advanced SAML SSO, and specific enterprise team workflows—under its commercial EE license key. Check the EE_LICENSE environment limits before promising enterprise org features to clients."
            },
            {
                "title": "What is the difference between Formbricks and HeyForm for replacing Typeform?",
                "description": "HeyForm is purpose-built as a classic standalone conversational form and Typeform clone backed by MongoDB and Redis—great for client onboarding, lead capture, and multi-page conditional intake forms. Formbricks runs on PostgreSQL and excels at both standalone link surveys and embedded in-app product micro-surveys triggered by user events inside SaaS dashboards."
            },
            {
                "title": "Why choose CryptPad Forms over Google Forms or Formbricks for sensitive HR or medical intake?",
                "description": "In Google Forms, Formbricks, and HeyForm, the server operator (or database admin) can query plaintext form responses directly inside PostgreSQL or MongoDB. CryptPad Forms encrypts both the survey questions and every submitted response inside the respondent's browser before transmitting blobs to the server, giving you true zero-knowledge protection for whistleblowing, HR feedback, or confidential clinical forms."
            },
            {
                "title": "Why do self-hosted Cal.com calendar invites land in spam folders?",
                "description": "Sending ICS calendar invitations directly from a home IP or misconfigured VPS fails SPF, DKIM, and DMARC checks at Gmail and Outlook. Always route transactional emails from Cal.com, Formbricks, and HeyForm through an authenticated SMTP relay (Postmark, Amazon SES, Brevo, or Mailgun) with verified DKIM keys on your sending subdomain."
            }
        ],
        "html": r"""
<p class="lead">Paying $15 per seat for Calendly and another $50 per month for Typeform just to unlock conditional branching, custom domains, file uploads, and webhook exports drains cash fast—while routing every client's name, email, and availability through third-party SaaS servers. Self-hosting open-source alternatives gives agencies, freelancers, and product teams full ownership of sensitive personally identifiable information (PII) under their own domain. In this deployment guide, we compare <strong>Cal.com Self-Hosted</strong>, <strong>Formbricks</strong>, <strong>HeyForm</strong>, and <strong>CryptPad Forms</strong> across CalDAV double-booking lock prevention, conditional logic engines, PostgreSQL versus MongoDB footprints, reverse-proxy anti-spam rate limiting, and transactional SMTP deliverability.</p>

<h2>1. Why Self-Host Booking &amp; Form Stacks? (PII, Branding &amp; Cost)</h2>
<p>Forms and scheduling links sit at the very front door of your business. Every lead intake form captures emails, budgets, phone numbers, and free-text notes; every calendar booking reveals who your company meets and when. Keeping those stacks on third-party clouds creates three recurring headaches:</p>
<ul>
  <li><strong>Feature-gated basics:</strong> Removing "Powered by Typeform" badges, adding file-upload fields, or triggering a webhook to your <a href="/apps/best-self-hosted-kanban-project-management-apps-vikunja-planka-plane">self-hosted Kanban board</a> often forces upgrades to $49–$99/month tiers.</li>
  <li><strong>Cross-border GDPR &amp; data-residency friction:</strong> Storing European or regulated client intake data inside a vendor's multi-tenant US cloud complicates data processing agreements (DPAs). Hosting Formbricks or HeyForm on an EU or local VPS keeps rows inside a single PostgreSQL or MongoDB volume you control.</li>
  <li><strong>Vendor lock-in on historical submissions:</strong> Exporting 5,000 closed survey responses later often strips upload attachments or breaks question IDs unless you own the underlying SQL/NoSQL tables directly.</li>
</ul>

<figure class="my-6">
  <img src="/posts/best-self-hosted-forms-survey-booking-apps-cal-com-heyform-ohmyform-diagram.svg" alt="Four-stage self-hosted booking and survey stack showing CalDAV availability checks, conditional form logic, PostgreSQL PII storage, and webhook/SMTP delivery" width="1200" height="460" />
  <figcaption>End-to-end architecture for self-hosted booking and survey pipelines: custom-domain TLS termination, CalDAV lock prevention, encrypted PII storage, and DKIM-signed SMTP delivery.</figcaption>
</figure>

<h2>2. Cal.com Self-Hosted: Calendly Replacement &amp; CalDAV Lock Prevention</h2>
<p><strong>Cal.com</strong> (core AGPLv3) is the undisputed open-source leader for replacing Calendly. Built with Next.js, Prisma, and PostgreSQL, it supports buffer times, daily booking caps, paid Stripe appointments, collective team scheduling, and direct integration with Jitsi Meet or self-hosted video rooms.</p>

<h3>How CalDAV Sync &amp; Race-Condition Locks Prevent Double-Bookings</h3>
<p>A common fear when switching away from Google Calendar + Calendly is double-booking—especially if you use privacy-respecting <a href="/apps/best-private-calendar-contacts-sync-apps-etebase-proton-calendar-tuta">CalDAV servers like Radicale, Nextcloud Calendar, or Baïkal</a>. Cal.com mitigates slot collisions through two layers:</p>
<ul>
  <li><strong>Live <code>REPORT</code> Free/Busy Queries:</strong> Whenever a guest loads your booking link, Cal.com executes live CalDAV <code>calendar-query</code> lookups (and caches short TTL windows where configured) across every connected calendar so busy blocks created five seconds ago on your phone disappear from public view.</li>
  <li><strong>Database-Level Overlap Checks:</strong> If two clients click <code>10:30 AM Tuesday</code> at the exact same millisecond, Cal.com checks overlapping <code>startTime</code> and <code>endTime</code> intervals inside PostgreSQL before committing the booking record and dispatching the <code>.ics</code> invite.</li>
</ul>

<div class="callout">
  <strong>Self-Hosting Sizing Warning:</strong> Cal.com is a large Next.js monorepo. Building the Docker image from source on a 2 GB VPS will fail with Node heap OOM errors. Always pull pre-built official images (<code>calcom/cal.com</code>) or run on a host with at least <strong>2 GB–4 GB RAM</strong> (idle footprint sits around 900 MB–1.4 GB with PostgreSQL). Also ensure <code>NEXTAUTH_SECRET</code> and <code>CALENDSO_ENCRYPTION_KEY</code> (32-byte base64/hex) are persisted—losing the encryption key invalidates stored OAuth and CalDAV credentials.
</div>

<pre><code># Generate secure cryptographic keys before launching Cal.com Self-Hosted
openssl rand -base64 32   # Use for NEXTAUTH_SECRET
openssl rand -hex 16      # 32-char key for CALENDSO_ENCRYPTION_KEY

# Key environment variables in cal.com .env for CalDAV + reliable SMTP
NEXT_PUBLIC_WEBAPP_URL=https://book.yourdomain.com
DATABASE_URL=postgresql://postgres:STRONG_PASS@cal-db:5432/calendso
EMAIL_FROM=bookings@yourdomain.com
EMAIL_SERVER_HOST=smtp.eu.mailgun.org
EMAIL_SERVER_PORT=587
EMAIL_SERVER_USER=postmaster@mg.yourdomain.com
EMAIL_SERVER_PASSWORD=YOUR_SMTP_KEY</code></pre>

<h2>3. Formbricks: Privacy-First Conditional Surveys &amp; In-App Micro-Polls</h2>
<p><strong>Formbricks</strong> (AGPLv3) shines for product teams, SaaS builders, and agencies who need both shareable Typeform-style link surveys and targeted in-app micro-surveys (NPS, churn feedback, feature validation) backed by clean PostgreSQL tables. Understanding <a href="/tech/sqlite-wal-mode-mvcc-concurrency-vs-client-server-databases-explained">client-server PostgreSQL concurrency versus embedded SQLite</a> explains why Formbricks scales cleanly under concurrent webhook spikes.</p>

<h3>Why Formbricks Stands Out for Engineering &amp; Product Teams</h3>
<ul>
  <li><strong>Granular conditional logic &amp; hidden fields:</strong> Branch respondents dynamically based on previous answers, pre-fill UTM tags, plan tiers, or user IDs via URL query parameters, and skip irrelevant sections without writing custom client-side JavaScript.</li>
  <li><strong>No-code link surveys + in-app SDK triggers:</strong> Beyond standalone Typeform-style survey links, embedding Formbricks' lightweight JS snippet lets you launch targeted micro-polls inside your web app (e.g., triggering a two-question UX survey right after an export completes) while disabling IP-address logging for strict GDPR compliance.</li>
  <li><strong>Signed webhooks &amp; native integrations:</strong> Trigger instant JSON payloads to n8n, Slack, Notion/Outline, or <a href="/apps/best-open-source-invoice-freelance-billing-apps-invoiceninja-crater-solidinvoice">Invoice Ninja</a> the moment a client finishes an onboarding questionnaire.</li>
  <li><strong>Clean Docker stack:</strong> Runs smoothly on a single Next.js container + PostgreSQL (with optional Redis/S3 for uploads), idling around <strong>450–700 MB RAM</strong>.</li>
</ul>

<pre><code># Minimal Formbricks self-hosted Docker Compose configuration
services:
  formbricks:
    image: ghcr.io/formbricks/formbricks:latest
    restart: unless-stopped
    ports:
      - "127.0.0.1:3002:3000"
    depends_on:
      - postgres
    environment:
      - WEBAPP_URL=https://surveys.yourdomain.com
      - NEXTAUTH_URL=https://surveys.yourdomain.com
      - DATABASE_URL=postgresql://postgres:${PG_PASS}@postgres:5432/formbricks
      - NEXTAUTH_SECRET=${FB_NEXTAUTH_SECRET}
      - ENCRYPTION_KEY=${FB_ENC_KEY_32HEX}
      - CRON_SECRET=${FB_CRON_SECRET}
  postgres:
    image: pgvector/pgvector:pg16
    volumes:
      - ./fb-pgdata:/var/lib/postgresql/data
    environment:
      - POSTGRES_DB=formbricks
      - POSTGRES_PASSWORD=${PG_PASS}</code></pre>

<h2>4. HeyForm &amp; OhMyForm: Classic Typeform Clones for Client Intake</h2>
<p>If you do not need in-app SDK triggers and strictly want a slick, one-question-at-a-time conversational form builder replacing Typeform or Google Forms, <strong>HeyForm</strong> (GNU GPLv3, modern successor to OhMyForm's spirit after OhMyForm slowed maintenance) delivers one of the cleanest drag-and-drop editors available self-hosted.</p>
<ul>
  <li><strong>Conversational UX &amp; custom themes:</strong> Supports keyboard-driven navigation (<code>Enter</code> to advance), conditional jump logic, custom CSS styling, file uploads, and Stripe payment blocks with zero "Powered by" footer clutter.</li>
  <li><strong>Stack differences to note:</strong> Unlike Formbricks' PostgreSQL foundation, HeyForm runs on Node.js + <strong>MongoDB</strong> + <strong>Redis</strong> (~500–800 MB RAM total). If your homelab already runs MongoDB for other apps, HeyForm slots right in; if you standardize strictly on PostgreSQL for backups, Formbricks is easier to maintain.</li>
</ul>

<h2>5. CryptPad Forms: Zero-Knowledge Encrypted Questionnaires</h2>
<p>Sometimes self-hosting is still not private enough if a server administrator or cloud snapshot could expose plaintext survey answers—think anonymous employee whistleblower forms, medical intake, academic ethics reviews, or sensitive legal questionnaires. <strong>CryptPad</strong> (AGPLv3) includes a dedicated <strong>Forms</strong> application where every question, option, and submitted response is encrypted inside the respondent's browser using client-side keys embedded in the URL hash fragment (<code>#key</code>) before touching your server.</p>
<p>Because the URL fragment after <code>#</code> is never transmitted in HTTP requests to Nginx, Caddy, or Node.js access logs, even a compromised VPS or subpoenaed disk snapshot yields unreadable ciphertext blobs. CryptPad's Docker footprint is remarkably light (~300–450 MB RAM, file-blob based without needing Postgres or MongoDB), and supports conditional section visibility, guest read-only links, and clean CSV/JSON decryption right inside the organizer's browser. Remember one operational catch: if you lose the pad URL and its encryption key, zero-knowledge design means no database admin can recover those answers.</p>

<pre><code># Lean CryptPad Docker deployment with dedicated sandbox origin domain
services:
  cryptpad:
    image: cryptpad/cryptpad:version-2025.3.0
    container_name: cryptpad
    environment:
      - CPAD_MAIN_DOMAIN=https://pad.yourdomain.com
      - CPAD_SANDBOX_DOMAIN=https://sandbox.yourdomain.com
      - CPAD_CONF=/cryptpad/config/config.js
    volumes:
      - ./cryptpad-blob:/cryptpad/blob
      - ./cryptpad-data:/cryptpad/data
    ports:
      - "127.0.0.1:3003:3000"
      - "127.0.0.1:3004:3001"
    restart: unless-stopped</code></pre>

<p>Notice the mandatory second domain (<code>CPAD_SANDBOX_DOMAIN</code>): CryptPad isolates untrusted rich-text rendering and form previews on a separate origin so cross-site scripting inside one document cannot access encryption keys stored in your primary domain's browser LocalStorage.</p>

<h2>6. Feature &amp; Stack Comparison: Cal.com vs Formbricks vs HeyForm vs CryptPad</h2>
<table>
  <thead>
    <tr>
      <th>Evaluation Criteria</th>
      <th>Cal.com Self-Hosted</th>
      <th>Formbricks</th>
      <th>HeyForm</th>
      <th>CryptPad Forms</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Primary Job</strong></td>
      <td>Calendar Booking &amp; Routing</td>
      <td>Surveys, Logic &amp; Micro-Polls</td>
      <td>Conversational Intake Forms</td>
      <td>Zero-Knowledge E2EE Surveys</td>
    </tr>
    <tr>
      <td><strong>Database Engine</strong></td>
      <td>PostgreSQL</td>
      <td>PostgreSQL</td>
      <td>MongoDB + Redis</td>
      <td>Encrypted flat blobs (no SQL)</td>
    </tr>
    <tr>
      <td><strong>Typical Idle RAM</strong></td>
      <td>~900 MB – 1.4 GB</td>
      <td>~450 – 700 MB</td>
      <td>~500 – 800 MB</td>
      <td>~300 – 450 MB</td>
    </tr>
    <tr>
      <td><strong>Conditional Logic</strong></td>
      <td>Routing forms &amp; custom questions</td>
      <td>Multi-branch jump logic</td>
      <td>Full conditional jump rules</td>
      <td>Basic conditional visibility</td>
    </tr>
    <tr>
      <td><strong>Server-Side E2EE PII</strong></td>
      <td>No (DB encrypts OAuth tokens only)</td>
      <td>No (Standard SQL at-rest disk enc)</td>
      <td>No (Standard DB disk enc)</td>
      <td>Yes (True browser-side E2EE)</td>
    </tr>
    <tr>
      <td><strong>Monitoring &amp; Uptime</strong></td>
      <td>Track on <a href="/apps/best-open-source-dashboards-homelab-startpage-homepage-homarr-heimdall">Homepage / Homarr</a></td>
      <td>Track /health endpoint</td>
      <td>Track /status endpoint</td>
      <td>Monitor Nginx /api/config</td>
    </tr>
  </tbody>
</table>

<h2>7. CalDAV Timezone Pitfalls, Webhook Signing &amp; Production Hardening</h2>
<p>Deploying scheduling and public form endpoints on the open internet introduces edge cases that rarely show up during local localhost testing. Address these four engineering details before pointing client traffic at your instance:</p>
<ul>
  <li><strong>IANA Timezone &amp; DST Consistency:</strong> Always run your Docker containers with <code>TZ=UTC</code> and store timestamps in PostgreSQL as <code>timestamptz</code>, letting Cal.com render local slots dynamically from the guest's browser IANA timezone (e.g., <code>Asia/Kolkata</code> or <code>America/New_York</code>). Mixing local server timezones inside CalDAV <code>VEVENT</code> blocks causes one-hour drift across Daylight Saving Time transitions.</li>
  <li><strong>Verify Signed Webhooks (HMAC-SHA256):</strong> Both Cal.com and Formbricks allow configuring a webhook signing secret. When forwarding submissions into your CRM or self-hosted n8n automation engine, verify the <code>X-Cal-Signature-256</code> or webhook HMAC header before mutating customer records so forged POST requests cannot inject fake bookings.</li>
  <li><strong>Standardize Database Backups Across Postgres vs. MongoDB:</strong> Formbricks and Cal.com both standardize cleanly on PostgreSQL (<code>pg_dump</code>), whereas HeyForm uses MongoDB (<code>mongodump</code>). If you already manage PostgreSQL for your homelab or agency, keeping Formbricks + Cal.com on a single backed-up Postgres cluster simplifies disaster recovery testing significantly.</li>
</ul>

<pre><code># Verify DKIM, SPF &amp; DMARC DNS records before going live with Cal.com invites
dig +short TXT mail._domainkey.yourdomain.com
dig +short TXT yourdomain.com | grep -i spf
dig +short TXT _dmarc.yourdomain.com

# Nginx rate-limit zone protecting public form POST endpoints against bot floods
limit_req_zone $binary_remote_addr zone=form_post:10m rate=10r/m;
location ~ ^/(api/v1/client|api/book) {
    limit_req zone=form_post burst=5 nodelay;
    proxy_pass http://127.0.0.1:3002;
}</code></pre>

<h2>8. Production Hardening Checklist (SMTP, Rate Limits &amp; GDPR Purges)</h2>
<ol>
  <li><strong>Configure DKIM, SPF, and DMARC on a dedicated subdomain:</strong> Use <code>mail.yourdomain.com</code> via Amazon SES, Postmark, or Brevo for Cal.com <code>.ics</code> invitations and Formbricks email notifications—never send mail directly from residential or raw VPS port 25.</li>
  <li><strong>Rate-limit public POST endpoints in Caddy/Nginx:</strong> Public form and booking URLs are magnets for spam bots. Add Cloudflare Turnstile or Altcha (privacy-friendly PoW) where supported, plus reverse-proxy rate limiting (e.g., 10 POST requests per minute per IP) to protect your database from flood submissions.</li>
  <li><strong>Automate PII retention schedules:</strong> Set a quarterly SQL purge or webhook archive job to delete old respondent IPs and stale form payloads once imported into your CRM, honoring GDPR data-minimization rules automatically.</li>
</ol>

<h2>9. Quick Selection Summary</h2>
<ul>
  <li><strong>Pick Cal.com Self-Hosted</strong> if scheduling calls, multi-calendar CalDAV conflict checks, and custom booking links are your primary workflow.</li>
  <li><strong>Pick Formbricks or HeyForm</strong> for conditional intake flows, webhook automations, and clean Typeform-level conversion rates without per-seat pricing.</li>
  <li><strong>Pick CryptPad Forms</strong> whenever client or employee responses must stay end-to-end encrypted away from server administrators.</li>
</ul>
""",
    },
    {
        "id": 655,
        "slug": "best-self-hosted-remote-support-teamviewer-alternatives-rustdesk-meshcentral",
        "title": "Best Free TeamViewer & AnyDesk Alternatives Without False Commercial Use 5-Minute Timeouts: Self-Hosted RustDesk vs MeshCentral vs HopToDesk (2026)",
        "metaTitle": "RustDesk vs MeshCentral vs HopToDesk: TeamViewer Alternatives (2026)",
        "metaDescription": "Stop TeamViewer 5-minute commercial timeouts. Deploy self-hosted RustDesk hbbs/hbbr relays, MeshCentral RMM, or HopToDesk with E2EE key verification.",
        "metaKeywords": "rustdesk self hosted hbbs hbbr, teamviewer commercial use detected fix alternative, meshcentral vs rustdesk, hoptodesk vs rustdesk, anydesk alternative self hosted, rustdesk docker compose relay, open source remote desktop support",
        "description": "Escape TeamViewer's frustrating 5-minute Commercial use detected session lockouts and AnyDesk connection throttling by hosting your own private remote support infrastructure on a lightweight Linux VPS. This hands-on engineering guide compares self-hosted RustDesk (hbbs rendezvous and hbbr relay servers) against MeshCentral for zero-install browser RMM administration and HopToDesk for lightweight cross-platform screen sharing. Learn exact Docker Compose configurations, UDP port 21116 NAT hole-punching mechanics, mandatory id_ed25519.pub key enforcement to block unauthorized relay freeloading, Linux Wayland PipeWire permissions, macOS TCC privacy prompts, and head-to-head codec performance across Windows, macOS, Linux, and Android unattended remote control.",
        "excerpt": "Nothing kills a weekend family tech-support call faster than TeamViewer abruptly terminating your session after five minutes with a false commercial-use popup, or AnyDesk nagging personal users behind escalating paywalls and connection countdowns. Moving to open-source remote desktop tools gives you unlimited session duration, crisp hardware-accelerated streaming, and cryptographic verification that nobody else can hijack your relay server bandwidth. We compare self-hosted RustDesk hbbs/hbbr Docker relays, MeshCentral multi-OS fleet management, and HopToDesk across NAT hole punching, Ed25519 public-key enforcement, Wayland compatibility, and mobile unattended support so you own your remote support pipeline end to end.",
        "publishedAt": "2026-12-08T05:05:00.000Z",
        "updatedAt": "2026-12-08T05:05:00.000Z",
        "category": CATEGORY,
        "tags": ["RustDesk", "MeshCentral", "HopToDesk", "Remote Support", "Self-Hosted", "TeamViewer"],
        "author": ADITYA,
        "altImage": "Four-stage self-hosted RustDesk and MeshCentral remote support architecture showing NAT hole punching, hbbs/hbbr relay fallback, Ed25519 key verification, and unattended screen control",
        "svg_badge": "REMOTE SUPPORT",
        "svg_title_1": "TeamViewer & AnyDesk Replacements",
        "svg_title_2": "Without 5-Minute Session Timeouts",
        "svg_sub_1": "Deploy private RustDesk hbbs/hbbr relays, MeshCentral RMM, or HopToDesk",
        "svg_sub_2": "with UDP NAT hole punching and enforced Ed25519 relay key verification.",
        "svg_cards": [
            {
                "title": "RustDesk Relay",
                "sub": "hbbs + hbbr Self-Hosted",
                "b1": "Rust P2P + TCP/UDP hole punch",
                "b2": "Enforce id_ed25519.pub (-k _)",
                "b3": "~40 MB RAM on any Linux VPS",
            },
            {
                "title": "MeshCentral",
                "sub": "Browser RMM & Fleet Ops",
                "b1": "Manage 100+ PCs via WebSocket",
                "b2": "Intel AMT out-of-band KVM",
                "b3": "Remote terminal, files & RDP",
            },
            {
                "title": "HopToDesk",
                "sub": "Zero-Config P2P Client",
                "b1": "RustDesk fork with public relays",
                "b2": "E2EE encrypted chat & files",
                "b3": "No account required for use",
            },
        ],
        "diagram_title": "Self-Hosted Remote Support: Hole Punching & Relay Security",
        "diagram_subtitle": "How RustDesk hbbs/hbbr and MeshCentral traverse NAT with verified Ed25519 encryption",
        "diagram_steps": [
            {
                "title": "1. Rendezvous",
                "line1": "Both peers register IDs to",
                "line2": "hbbs on UDP/TCP 21116",
                "metric": "Zero Central SaaS",
            },
            {
                "title": "2. NAT Punch",
                "line1": "Attempt direct P2P UDP",
                "line2": "hole punch across firewalls",
                "metric": "< 15ms LAN/P2P Hop",
            },
            {
                "title": "3. Key Check",
                "line1": "Verify id_ed25519.pub &",
                "line2": "E2EE session fingerprint",
                "metric": "Blocks Open Relay Abuse",
            },
            {
                "title": "4. Relay Fallback",
                "line1": "If symmetric NAT blocks P2P",
                "line2": "proxy stream via hbbr 21117",
                "metric": "Unlimited Session Time",
            },
        ],
        "diagram_takeaway": "Run RustDesk hbbs/hbbr with -k _ so strangers cannot freeload on your VPS relay bandwidth.",
        "faq": [
            {
                "title": "Why does TeamViewer trigger 'Commercial use detected' on free personal accounts?",
                "description": "TeamViewer uses heuristics that inspect connection frequency, session durations, OS server editions (such as connecting to Windows Server or Linux headless VMs), VPN/CGNAT IP blocks, and multiple remote endpoints. Once flagged, sessions are throttled to 5-minute cutoffs with cooldown timers. Self-hosting RustDesk or MeshCentral removes all third-party heuristic policing permanently."
            },
            {
                "title": "What do RustDesk's hbbs and hbbr servers actually do?",
                "description": "hbbs (RustDesk ID/Rendezvous Server) tracks online device IDs and coordinates UDP hole punching so two peers can connect directly peer-to-peer. hbbr (RustDesk Relay Server) steps in only when strict corporate firewalls or symmetric CGNAT prevent direct P2P traversal, proxying end-to-end encrypted video frames across port 21117."
            },
            {
                "title": "Why is the '-k _' flag critical when running RustDesk hbbs and hbbr?",
                "description": "Without the -k _ (mandatory public key check) flag, anyone on the internet who discovers your VPS IP address can configure their RustDesk client to freeload off your relay bandwidth. Passing -k _ forces both hbbs and hbbr to reject every client that lacks your unique id_ed25519.pub key string."
            },
            {
                "title": "When should I choose MeshCentral over RustDesk?",
                "description": "Choose RustDesk when you want ad-hoc visual support for family, clients, or Android phones where users give you a 9-digit ID and temporary password—just like TeamViewer. Choose MeshCentral when you manage an ongoing fleet of 10 to 1,000+ unattended Windows/Linux machines and want browser-based terminal shells, file managers, event logs, and Intel AMT BIOS-level remote control."
            },
            {
                "title": "Can I use RustDesk without opening firewall ports on a public VPS?",
                "description": "Yes, if both you and the remote machine are inside the same Tailscale, NetBird, or WireGuard mesh VPN, you can connect directly by IP address (Direct IP Access) inside RustDesk with zero public relay server required. For helping non-technical relatives who do not run a VPN, a $4 VPS running hbbs/hbbr is far smoother."
            }
        ],
        "html": r"""
<p class="lead">Few software frustrations match TeamViewer abruptly severing a family troubleshooting call at the five-minute mark with a false <em>Commercial use detected</em> lockout, or AnyDesk nagging personal users behind escalating connection timers. Deploying your own self-hosted remote support relay eliminates arbitrary session caps, removes third-party telemetry, and keeps every video frame end-to-end encrypted on hardware you control. In this technical guide, we compare <strong>self-hosted RustDesk (<code>hbbs</code>/<code>hbbr</code>)</strong>, <strong>MeshCentral</strong>, and <strong>HopToDesk</strong> across UDP NAT hole punching, mandatory Ed25519 relay key verification, Linux Wayland and macOS TCC permissions, Docker host networking pitfalls, and unattended Android or Windows fleet administration.</p>

<h2>1. Why Free Cloud Remote Support Tools Inevitably Lock You Out</h2>
<p>Commercial remote-access vendors pay enormous bandwidth bills whenever clients fall back to central relay servers, so they deploy aggressive automated heuristics to force free users onto $30–$60/month plans. Connecting across a VPN, helping more than three relatives' PCs, or remoting into a homelab running Windows Pro triggers algorithmic "commercial suspicion" flags with slow manual appeal forms.</p>
<p>Open-source self-hosted stacks flip that economics upside down. A tiny <strong>512 MB Linux VPS</strong> running RustDesk's Rust binaries uses less than 40 MB of RAM idle and coordinates direct peer-to-peer connections for free—falling back to your private relay only when strict firewalls block direct UDP traffic.</p>

<figure class="my-6">
  <img src="/posts/best-self-hosted-remote-support-teamviewer-alternatives-rustdesk-meshcentral-diagram.svg" alt="Four-stage self-hosted RustDesk and MeshCentral remote support architecture showing NAT hole punching, hbbs/hbbr relay fallback, Ed25519 key verification, and unattended screen control" width="1200" height="460" />
  <figcaption>How RustDesk hbbs/hbbr coordinates NAT hole punching, enforces Ed25519 public key authentication, and proxies encrypted frames when symmetric NAT blocks direct P2P.</figcaption>
</figure>

<h2>2. Self-Hosted RustDesk (hbbs &amp; hbbr): The Drop-In TeamViewer Replacement</h2>
<p><strong>RustDesk</strong> (AGPLv3) gives non-technical family members and enterprise helpdesk users alike the exact workflow they already know: launch a lightweight binary, read out a 9-digit ID plus one-time password (or save an unattended permanent password), and take instant mouse/keyboard control with clipboard sync and file transfer. For mobile targets, see our dedicated guide to <a href="/apps/best-remote-desktop-apps-android-rustdesk-moonlight">RustDesk and Moonlight on Android</a>.</p>

<h3>Understanding NAT Hole Punching vs. Relay Fallback</h3>
<p>RustDesk separates control signaling from video streaming across two small binaries:</p>
<ul>
  <li><strong><code>hbbs</code> (ID/Rendezvous Server — TCP 21115, 21116, 21118; UDP 21116):</strong> Registers online client IDs and performs STUN-like <a href="/tech/tailscale-derp-nat-hole-punching-udp-coordination-servers-explained">UDP NAT hole punching</a>. When both home routers use friendly endpoint-independent NAT, traffic jumps directly between your laptop and the remote PC—your VPS relays zero video bytes.</li>
  <li><strong><code>hbbr</code> (Relay Server — TCP 21117, 21119):</strong> When carrier-grade NAT (CGNAT) or corporate stateful firewalls drop UDP hole punches (covered in our <a href="/how-to/how-to-fix-strict-nat-double-nat-router-cgnat-gaming-port-forwarding">Double NAT &amp; CGNAT troubleshooting guide</a>), peers fall back seamlessly to <code>hbbr</code>, which forwards end-to-end encrypted VP8/VP9/AV1/H.264 frames using NaCl/libsodium encryption.</li>
</ul>

<h3>Production Docker Compose With Mandatory Key Verification (<code>-k _</code>)</h3>
<p>Never run an open RustDesk relay without enforcing public-key verification; otherwise internet scanners will discover your port 21116 and pump someone else's traffic through your VPS quota. Adding <code>-k _</code> generates <code>id_ed25519</code> and <code>id_ed25519.pub</code> inside <code>./data</code> and rejects unauthorized peers:</p>

<pre><code># docker-compose.yml for private RustDesk hbbs + hbbr relay
services:
  hbbs:
    container_name: rustdesk-hbbs
    image: rustdesk/rustdesk-server:latest
    command: hbbs -r relay.yourdomain.com:21117 -k _
    volumes:
      - ./data:/root
    network_mode: "host"
    depends_on:
      - hbbr
    restart: unless-stopped

  hbbr:
    container_name: rustdesk-hbbr
    image: rustdesk/rustdesk-server:latest
    command: hbbr -k _
    volumes:
      - ./data:/root
    network_mode: "host"
    restart: unless-stopped</code></pre>

<pre><code># Open exact UFW firewall rules on your Linux VPS
sudo ufw allow 21115:21119/tcp
sudo ufw allow 21116/udp

# Grab your public key to paste into every RustDesk client (Settings -&gt; Network -&gt; Key)
cat ./data/id_ed25519.pub</code></pre>

<div class="callout">
  <strong>Pro Client Distribution Tip:</strong> You can embed your server hostname and <code>id_ed25519.pub</code> key directly inside the Windows executable filename using RustDesk's naming convention (<code>rustdesk-host=relay.yourdomain.com,key=YOUR_PUB_KEY.exe</code>) or export a pre-configured portable client so relatives simply double-click once without typing network settings.
</div>

<h2>3. MeshCentral: Browser-Based RMM &amp; Unattended Fleet Administration</h2>
<p>While RustDesk wins on ad-hoc visual screen support, <strong>MeshCentral</strong> (Apache 2.0, Node.js) is an extraordinary open-source Remote Monitoring and Management (RMM) server built for sysadmins, MSPs, and multi-PC homelabs. Once you install the tiny MeshAgent service on managed Windows, macOS, or Linux systems, every device checks into your server over persistent TLS WebSockets.</p>

<h3>Capabilities That Beat Traditional Remote Desktop Apps</h3>
<ul>
  <li><strong>Zero-client browser administration:</strong> Open your MeshCentral web portal from any Chromebook, tablet, or workstation and immediately launch full remote desktop, raw PowerShell/Bash terminals, SFTP file transfers, or Windows Event Viewer diagnostics without installing local viewer binaries.</li>
  <li><strong>Intel AMT out-of-band hardware KVM:</strong> On business desktops with Intel vPro/AMT (ThinkCentre, OptiPlex, EliteDesk), MeshCentral talks directly to the motherboard management engine—letting you enter BIOS setup, mount remote boot ISOs, and power-cycle crashed OS kernels even when Windows refuses to boot.</li>
  <li><strong>Wake-on-LAN relay integration:</strong> Because an always-on agent on one LAN machine can broadcast magic packets to sleeping neighbors, MeshCentral pairs smoothly with our <a href="/how-to/how-to-enable-wake-on-lan-remote-boot-pc-over-internet">remote Wake-on-LAN setup guide</a>.</li>
</ul>

<pre><code># Minimal MeshCentral Docker Compose (TLS via reverse proxy or built-in Let's Encrypt)
services:
  meshcentral:
    image: ghcr.io/ylianst/meshcentral:latest
    container_name: meshcentral
    restart: unless-stopped
    ports:
      - "127.0.0.1:8086:443"
    environment:
      - HOSTNAME=rmm.yourdomain.com
      - REVERSE_PROXY=172.17.0.1
      - REVERSE_PROXY_TLS_PORT=443
      - ALLOW_NEW_ACCOUNTS=false
    volumes:
      - ./meshcentral-data:/opt/meshcentral/meshcentral-data
      - ./meshcentral-files:/opt/meshcentral/meshcentral-user_files</code></pre>

<h2>4. HopToDesk, Mesh VPN Direct-IP &amp; Hardware KVM Fallback</h2>
<p>If you want a zero-setup client immediately without spinning up a VPS right away, <strong>HopToDesk</strong> (a clean fork derived from earlier RustDesk codebases) provides free public rendezvous/relay servers with end-to-end encryption, remote file transfer, and zero account requirements or 5-minute timeouts. However, because public relays remain outside your control and HopToDesk lags upstream RustDesk on newer Wayland capture, multi-monitor switching, and AV1/hardware codec improvements, self-hosted RustDesk remains superior long-term.</p>
<p>Alternatively, if you strictly support your own workstations rather than external clients, pairing a <a href="/apps/best-mesh-vpn-remote-access-apps-tailscale-zerotier-netbird">mesh VPN like Tailscale, ZeroTier, or NetBird</a> with native RDP, VNC, or RustDesk Direct IP Access eliminates relay servers altogether. On Windows Pro hosts, native RDP over Tailscale delivers crisp 60 FPS vector text rendering and local printer forwarding with zero third-party server ports exposed to the internet.</p>
<p>Keep in mind one physical limit of software-only remote tools: if a remote workstation freezes before the OS network stack initializes—for example, waiting at a BitLocker recovery prompt or failing a kernel update—neither RustDesk nor MeshCentral's OS agent can respond unless the machine supports Intel AMT out-of-band KVM or has an external IP KVM device like JetKVM or PiKVM attached to its HDMI and USB ports.</p>

<h2>5. Comparison: RustDesk Self-Hosted vs MeshCentral vs HopToDesk</h2>
<table>
  <thead>
    <tr>
      <th>Comparison Metric</th>
      <th>RustDesk (Self-Hosted)</th>
      <th>MeshCentral</th>
      <th>HopToDesk</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Primary Use Case</strong></td>
      <td>Ad-hoc Helpdesk &amp; Family Support</td>
      <td>Managed Fleet RMM &amp; Unattended Ops</td>
      <td>Zero-Setup Free P2P Screen Sharing</td>
    </tr>
    <tr>
      <td><strong>Server RAM Usage</strong></td>
      <td>~25–45 MB (Rust <code>hbbs</code>+<code>hbbr</code>)</td>
      <td>~150–300 MB (Node.js + NeDB/Mongo)</td>
      <td>None (Uses vendor public relays)</td>
    </tr>
    <tr>
      <td><strong>Viewer App Required?</strong></td>
      <td>Yes (Native Rust/Flutter client or Web)</td>
      <td>No (100% browser WebSocket UI)</td>
      <td>Yes (Native desktop/mobile client)</td>
    </tr>
    <tr>
      <td><strong>Relay Bandwidth Control</strong></td>
      <td>Full (<code>-k _</code> Ed25519 key lock)</td>
      <td>Full (TLS agent certs + 2FA)</td>
      <td>Vendor-hosted shared servers</td>
    </tr>
    <tr>
      <td><strong>Android Unattended Control</strong></td>
      <td>Strong (Accessibility + MediaProjection)</td>
      <td>Limited Android agent features</td>
      <td>Basic mobile screen sharing</td>
    </tr>
    <tr>
      <td><strong>Linux Wayland Support</strong></td>
      <td>Good (PipeWire / XDG Portal)</td>
      <td>X11 strong; Wayland improving</td>
      <td>Primarily X11 (lags upstream)</td>
    </tr>
  </tbody>
</table>

<h2>6. OS-Specific Gotchas: Wayland, macOS TCC &amp; Docker Bridge NAT</h2>
<p>Even with a perfectly healthy <code>hbbs</code>/<code>hbbr</code> relay, operating system security sandboxes frequently cause black screens or blocked mouse clicks unless configured intentionally:</p>
<ul>
  <li><strong>Docker <code>network_mode: "host"</code> vs. Bridge Mapping:</strong> Notice our Compose file uses <code>network_mode: "host"</code> on Linux. If you map ports using Docker's default userland bridge instead, Docker's NAT proxy can rewrite source UDP ports or mask real client IP addresses from <code>hbbs</code>, breaking direct P2P hole punching and forcing every session unnecessarily through <code>hbbr</code> relay bandwidth.</li>
  <li><strong>Linux Wayland Screen Capture &amp; Unattended Login:</strong> Modern Ubuntu, Fedora, and Debian desktops default to Wayland rather than X11. RustDesk captures Wayland displays via <code>xdg-desktop-portal</code> and PipeWire, which prompts for interactive screen-sharing approval unless persistent restore tokens are supported by your compositor—and GDM login screens often stay inaccessible until a user logs in unless X11 is enabled for headless workstations.</li>
  <li><strong>macOS Privacy &amp; Security (TCC) Entitlements:</strong> When helping someone on macOS Sequoia or Sonoma, Apple blocks screen pixels and synthetic mouse clicks until the local user manually flips three switches under <em>System Settings &rarr; Privacy &amp; Security</em>: <strong>Screen &amp; System Audio Recording</strong>, <strong>Accessibility</strong>, and <strong>Full Disk Access</strong> (for file transfers).</li>
</ul>

<pre><code># Verify active RustDesk relay sockets and P2P handshake ports on your Linux VPS
ss -tulnp | grep -E '2111[5-9]'

# Inspect RustDesk server logs to confirm public-key (-k _) enforcement is rejecting unauthorized IDs
docker logs --tail 50 rustdesk-hbbs
docker logs --tail 50 rustdesk-hbbr</code></pre>

<h2>7. Tuning Video Codecs &amp; Bandwidth on Slow Broadband</h2>
<p>When supporting a family PC over a modest 5 Mbps upload link, default uncompressed screen settings cause choppy mouse lag. Inside RustDesk's toolbar during an active session, switch <strong>Image Quality</strong> from <em>Best</em> to <em>Balanced</em> and test <strong>VP9</strong> or hardware-accelerated <strong>H.264/H.265</strong> (when both GPUs support QuickSync or NVENC) versus software AV1. Lowering screen capture FPS from 60 to 30 FPS on non-gaming support sessions slices <code>hbbr</code> relay bandwidth nearly in half while keeping crisp text readability for terminal windows and system dialogs.</p>

<h2>8. E2EE Key Verification &amp; Unattended Security Best Practices</h2>
<p>Owning the relay server gives you control over bandwidth and availability, yet endpoint security still depends on disciplined client configuration—especially when leaving unattended access enabled on family or business computers:</p>
<ol>
  <li><strong>Verify session security fingerprints verbally:</strong> Even with <code>-k _</code> active on your relay, confirm that RustDesk's green shield / E2EE verification icon appears before entering admin passwords on a client machine.</li>
  <li><strong>Disable easy one-click unattended access on family PCs:</strong> When helping relatives, enable <em>One-time password only</em> or require explicit local <em>Accept</em> confirmation unless managing your own headless homelab server.</li>
  <li><strong>Lock down MeshCentral admin accounts with hardware WebAuthn/TOTP:</strong> Because MeshCentral holds root/SYSTEM shell access to every enrolled machine, immediately set <code>ALLOW_NEW_ACCOUNTS=false</code> after creating your admin user and enforce TOTP or FIDO2 2FA in <code>config.json</code>.</li>
  <li><strong>Enable IP allowlisting or fail2ban on VPS ports if fixed:</strong> While public family support requires open UDP/TCP 21115–21119 access, internal corporate helpdesks can restrict <code>hbbs</code>/<code>hbbr</code> ingress strictly to office static IPs or WireGuard exit nodes, dropping automated internet vulnerability scanners before they even touch the Rust daemon.</li>
  <li><strong>Monitor VPS relay bandwidth anomalies:</strong> Pair your support server with lightweight monitoring or a homelab status card so unexpected traffic spikes from misconfigured or leaked client keys show up immediately.</li>
</ol>
""",
    },
    {
        "id": 656,
        "slug": "best-open-source-dashboards-homelab-startpage-homepage-homarr-heimdall",
        "title": "Best Self-Hosted Homelab Dashboards & Clean Browser Startpages: Homepage vs Homarr vs Glance vs Heimdall (2026)",
        "metaTitle": "Homepage vs Homarr vs Glance vs Heimdall: Homelab Dashboards (2026)",
        "metaDescription": "Organize self-hosted apps without leaking API keys. Compare Homepage YAML widgets, Homarr GUI drag-and-drop, Glance RSS feeds, and Docker socket proxy rules.",
        "metaKeywords": "homepage vs homarr vs heimdall, self hosted homelab dashboard, glance dashboard docker, docker socket proxy security homelab, homepage yaml widgets docker, homarr docker compose, best self hosted browser startpage",
        "description": "Compare the best open-source homelab dashboards and fast browser startpages so you can unify Docker container stats, Jellyfin playback, AdGuard metrics, and daily bookmarks without exposing dangerous root privileges. This engineering guide contrasts Homepage for declarative Git-backed YAML widgets and label auto-discovery, Homarr for zero-YAML drag-and-drop GUI editing and calendar integration, Glance for ultra-lightweight RSS/weather/server feeds, and Heimdall for simple PHP bookmark tiles. Includes a hardened Docker Compose configuration using Tecnativa's read-only docker-socket-proxy to protect your host daemon from privilege escalation, Caddy reverse-proxy authentication rules, and server-side API key protection.",
        "excerpt": "Once your home server grows past five Docker containers, remembering random IP addresses and port numbers becomes tedious—yet picking the wrong dashboard turns your browser new-tab page into a sluggish JavaScript mess or exposes the root Docker socket unnecessarily. We compare Homepage, Homarr, Glance, and Heimdall across declarative YAML workflows versus drag-and-drop GUI setup, widget ecosystem depth, idle RAM usage, and Docker socket security. Learn how to deploy Tecnativa's read-only docker-socket-proxy so your dashboard displays live container health, media streams, and NAS metrics without giving any web container unrestricted root access to your Linux host.",
        "publishedAt": "2026-12-08T04:55:00.000Z",
        "updatedAt": "2026-12-08T04:55:00.000Z",
        "category": CATEGORY,
        "tags": ["Homepage", "Homarr", "Glance", "Heimdall", "Homelab", "Docker"],
        "author": ADITYA,
        "altImage": "Four-stage homelab dashboard security architecture using a read-only Docker socket proxy, server-side API widget fetching, reverse proxy auth, and browser startpage rendering",
        "svg_badge": "HOMELAB DASHBOARD",
        "svg_title_1": "Homepage vs Homarr vs Glance:",
        "svg_title_2": "Secure Homelab Dashboards & Startpages",
        "svg_sub_1": "Compare declarative YAML widgets, drag-and-drop GUI boards, and ultra-fast",
        "svg_sub_2": "Go startpages with read-only Docker socket proxy security.",
        "svg_cards": [
            {
                "title": "Homepage",
                "sub": "YAML & Git-Friendly",
                "b1": "100+ native service widgets",
                "b2": "Auto-discovers Docker labels",
                "b3": "Server-side API key proxy",
            },
            {
                "title": "Homarr",
                "sub": "Zero-YAML GUI Board",
                "b1": "Drag-and-drop grid builder",
                "b2": "Arr/Media calendar & downloads",
                "b3": "Built-in auth & multi-board RBAC",
            },
            {
                "title": "Glance & Heimdall",
                "sub": "Fast Startpage Engines",
                "b1": "Glance: ~25 MB Go RSS + stats",
                "b2": "Heimdall: Simple PHP tiles",
                "b3": "Sub-50ms browser new-tab load",
            },
        ],
        "diagram_title": "Hardened Homelab Dashboard & Read-Only Socket Proxy Flow",
        "diagram_subtitle": "Preventing Docker root escapes and browser API-key leaks across Homepage, Homarr, and Glance",
        "diagram_steps": [
            {
                "title": "1. Socket Proxy",
                "line1": "Mount /var/run/docker.sock",
                "line2": "only in read-only proxy",
                "metric": "Blocks POST/Exec Escape",
            },
            {
                "title": "2. Server Fetch",
                "line1": "Dashboard queries Proxmox,",
                "line2": "Jellyfin & AdGuard backend",
                "metric": "Hides API Tokens",
            },
            {
                "title": "3. Auth Boundary",
                "line1": "Protect dashboard via VPN",
                "line2": "or Authentik/Caddy auth",
                "metric": "Zero Public Exposure",
            },
            {
                "title": "4. Fast Startpage",
                "line1": "Render clean status tiles,",
                "line2": "RSS & health in browser",
                "metric": "< 80ms First Paint",
            },
        ],
        "diagram_takeaway": "Never mount /var/run/docker.sock directly—route read-only queries via docker-socket-proxy.",
        "faq": [
            {
                "title": "Why is mounting /var/run/docker.sock directly into Homepage or Homarr dangerous?",
                "description": "Access to the Unix Docker socket grants effective root control over the host machine—any process inside that container could spin up a privileged container mounting the host root filesystem (/). Routing requests through Tecnativa's docker-socket-proxy with CONTAINERS=1 and POST=0 restricts the dashboard strictly to read-only GET inspections."
            },
            {
                "title": "Does Homepage leak my Plex, Proxmox, or AdGuard API keys to the browser?",
                "description": "No. Unlike purely static client-side HTML startpages that require baking API tokens into browser JavaScript, Homepage runs a Next.js backend that proxies all widget API calls server-side. Your browser receives only the formatted metrics (such as active streams or blocked DNS queries), never your secret API keys."
            },
            {
                "title": "Should I pick Homepage or Homarr if I share my homelab dashboard with family?",
                "description": "Homarr is usually easier for households or multi-user labs because it provides built-in login accounts, multiple user-specific boards, and visual drag-and-drop editing without SSHing into a server to tweak YAML files. Homepage shines for solo sysadmins who want Git-versioned YAML configs and Docker label auto-discovery."
            },
            {
                "title": "What makes Glance different from Homepage and Heimdall?",
                "description": "Glance compiles to a single lightweight Go binary consuming roughly 20 to 35 MB of RAM and treats your dashboard as a daily command-center startpage—combining clean service links, RSS feeds, Hacker News/Reddit digests, weather, and Docker container metrics in one fast server-rendered page without heavy client-side JavaScript bundles."
            },
            {
                "title": "Can a homelab dashboard replace dedicated uptime monitoring like Uptime Kuma?",
                "description": "No. Dashboards show live point-in-time status dots when you open your browser tab, whereas tools like Uptime Kuma or Beszel actively poll endpoints in the background 24/7 and dispatch Pushover, Discord, or Ntfy alerts when a service crashes at 3 AM. In fact, Homepage and Glance natively embed your Uptime Kuma summary widget right on the startpage."
            }
        ],
        "html": r"""
<p class="lead">Once your home server grows past five containers, memorizing raw LAN IP addresses and arbitrary port numbers gets old fast—yet installing the wrong dashboard turns your browser startpage into a sluggish JavaScript bundle or quietly hands a web container root-equivalent access to your Docker daemon. Picking between <strong>Homepage</strong>, <strong>Homarr</strong>, <strong>Glance</strong>, and <strong>Heimdall</strong> depends on whether you prefer Git-friendly YAML widgets, zero-code GUI editing, or a sub-30 MB Go startpage. In this architectural guide, we benchmark all four dashboards and demonstrate how to isolate API keys and lock down <code>/var/run/docker.sock</code> with a read-only proxy.</p>

<h2>1. Two Security Mistakes Homelabbers Make With Dashboards</h2>
<p>Before comparing UI aesthetics, fix the two most common security blunders in home-server startpages:</p>
<ul>
  <li><strong>Direct Docker Socket Mounting (<code>/var/run/docker.sock:/var/run/docker.sock</code>):</strong> Mounting the host Docker socket directly into a web-facing container is functionally identical to giving that container passwordless <code>root</code> on your Linux server. Even a read-only <code>:ro</code> bind flag on a Unix socket does <em>not</em> block HTTP <code>POST</code> requests to the Docker API! Always insert a read-only <code>docker-socket-proxy</code> in between.</li>
  <li><strong>Exposing Service Dashboards Publicly Without Auth:</strong> Your startpage maps your entire internal topology (Proxmox, TrueNAS, Portainer, <a href="/apps/best-media-server-apps-jellyfin-plex-kodi-home-streaming">Jellyfin</a>, <a href="/apps/best-self-hosted-remote-support-teamviewer-alternatives-rustdesk-meshcentral">RustDesk/MeshCentral</a>) and often displays hardware load or download queues. Keep dashboards strictly behind <a href="/how-to/how-to-set-up-wireguard-vpn-at-home-router-access-lan-securely">your home WireGuard VPN</a> or an Authentik/Authelia forward-auth proxy.</li>
</ul>

<figure class="my-6">
  <img src="/posts/best-open-source-dashboards-homelab-startpage-homepage-homarr-heimdall-diagram.svg" alt="Four-stage homelab dashboard security architecture using a read-only Docker socket proxy, server-side API widget fetching, reverse proxy auth, and browser startpage rendering" width="1200" height="460" />
  <figcaption>Defense-in-depth homelab dashboard flow: isolating /var/run/docker.sock inside a read-only socket proxy, fetching service APIs server-side, and enforcing VPN or SSO boundaries.</figcaption>
</figure>

<h2>2. Homepage: Declarative YAML Widgets &amp; Docker Label Auto-Discovery</h2>
<p><strong>Homepage</strong> (GPLv3, Next.js) has become the gold standard for technical homelabbers because it stays blazingly fast, stores every tile and widget inside clean Git-trackable YAML files (<code>services.yaml</code>, <code>widgets.yaml</code>, <code>bookmarks.yaml</code>), and proxies over 100 service APIs strictly server-side so secret tokens never reach browser DevTools.</p>

<h3>Why Sysadmins Choose Homepage</h3>
<ul>
  <li><strong>Rich native service widgets:</strong> Display live AdGuard Home DNS block percentages, Jellyfin active streams, qBittorrent transfer speeds, Proxmox CPU/RAM gauges, and <a href="/apps/best-open-source-network-uptime-status-dashboard-apps-uptime-kuma-beszel">Uptime Kuma / Beszel health alerts</a> cleanly inside each service tile.</li>
  <li><strong>Zero-edit Docker label discovery:</strong> Add <code>homepage.group</code>, <code>homepage.name</code>, and <code>homepage.href</code> labels directly onto your other containers' Compose files, and Homepage updates its grid automatically whenever you spin up new apps in <a href="/apps/best-free-docker-desktop-alternatives-podman-orbstack-colima-rancher">Docker or Podman</a>.</li>
  <li><strong>Strict host-header validation:</strong> Set <code>HOMEPAGE_ALLOWED_HOSTS</code> cleanly in Compose so DNS-rebinding attacks cannot hijack local queries.</li>
</ul>

<pre><code># Hardened Homepage + Read-Only Docker Socket Proxy Compose
services:
  socket-proxy:
    image: lscr.io/linuxserver/socket-proxy:latest
    container_name: homepage-socket-proxy
    environment:
      - CONTAINERS=1
      - IMAGES=1
      - INFO=1
      - POST=0   # Crucial: blocks container creation/exec via HTTP POST
    volumes:
      - /var/run/docker.sock:/var/run/docker.sock:ro
    networks:
      - proxy_net
    restart: unless-stopped

  homepage:
    image: ghcr.io/gethomepage/homepage:latest
    container_name: homepage
    depends_on: [socket-proxy]
    ports:
      - "127.0.0.1:3000:3000"
    volumes:
      - ./config:/app/config
    environment:
      - PUID=1000
      - PGID=1000
      - HOMEPAGE_ALLOWED_HOSTS=home.lan,dash.yourdomain.internal
    networks:
      - proxy_net
    restart: unless-stopped

networks:
  proxy_net:
    internal: true   # Socket proxy needs zero internet access</code></pre>

<pre><code># Inside ./config/docker.yaml (point Homepage to the proxy, never raw socket)
my-docker:
  host: socket-proxy
  port: 2375</code></pre>

<h2>3. Homarr: Zero-YAML Drag-and-Drop GUI &amp; Household Multi-User Boards</h2>
<p>If editing indentation-sensitive YAML files feels tedious—or if non-technical family members need their own clean board of Jellyfin, Immich, and Home Assistant links—<strong>Homarr</strong> (Apache 2.0) eliminates text configuration completely. Everything happens inside an intuitive drag-and-drop grid editor right in the browser.</p>
<ul>
  <li><strong>Built-in authentication &amp; multiple boards:</strong> Create separate dashboards for admin infrastructure versus family media apps, complete with role-based permissions and OIDC SSO integration.</li>
  <li><strong>Interactive media &amp; calendar widgets:</strong> Homarr's native calendar widget aggregates upcoming Sonarr/Radarr releases alongside media request queues, torrent stats, and Pi-hole toggles (allowing one-click DNS blocking pauses directly from your startpage).</li>
  <li><strong>Resource cost:</strong> Expect roughly <strong>250–450 MB of RAM</strong> depending on enabled integrations and SQLite/Redis state—slightly heavier than Homepage's ~130–200 MB footprint, yet still effortless on any Raspberry Pi 4/5 or mini PC.</li>
</ul>

<h2>4. Glance: Ultra-Fast Go Startpage With RSS, Weather &amp; Server Feeds</h2>
<p>Most homelab dashboards feel sterile—they show 20 service buttons you already have in browser bookmarks. <strong>Glance</strong> (AGPLv3) reimagines the self-hosted dashboard as a genuine everyday <strong>browser new-tab startpage</strong> written in Go, bundling custom homelab status monitors alongside curated RSS feeds, Reddit/Hacker News/GitHub release trackers, weather forecasts, and market tickers in a clean multi-column terminal aesthetic.</p>
<ul>
  <li><strong>Shockingly tiny footprint:</strong> A single Go binary container consumes <strong>20 to 35 MB of RAM</strong> and renders pure server-side HTML in milliseconds without heavy React hydration delays.</li>
  <li><strong>Modular YAML layouts:</strong> Define separate pages (<em>Home</em>, <em>Homelab</em>, <em>News</em>), embed Uptime Kuma or Docker container health cards right next to your favorite technical blogs, and point Chrome/Firefox/LibreWolf new-tab extensions directly to Glance.</li>
</ul>

<pre><code># Minimal Glance startpage Docker Compose (~25 MB RAM)
services:
  glance:
    image: glanceapp/glance:latest
    container_name: glance
    ports:
      - "127.0.0.1:8080:8080"
    volumes:
      - ./config:/app/config
      - ./assets:/app/assets
    restart: unless-stopped</code></pre>

<pre><code># Sample ./config/glance.yml combining system telemetry, bookmarks &amp; RSS
pages:
  - name: Home
    columns:
      - size: small
        widgets:
          - type: monitor
            cache: 1m
            title: Core Services
            sites:
              - title: Jellyfin
                url: https://media.home.arpa
              - title: AdGuard DNS
                url: https://dns.home.arpa
                allow-insecure: true
      - size: full
        widgets:
          - type: rss
            limit: 8
            feeds:
              - url: https://lwn.net/headlines/rss
                title: LWN Linux News</code></pre>

<h2>5. Heimdall: Minimalist PHP Application Launcher (and When to Skip It)</h2>
<p><strong>Heimdall</strong> (MIT) was one of the earliest popular homelab startpages, built on PHP/Laravel + SQLite. Adding bookmarks takes seconds via its web GUI, and its "Enhanced Apps" system fetches basic badge counters (e.g., Pi-hole blocked percentage or Portainer container count) for dozens of classic apps.</p>
<p>However, Heimdall lacks Docker auto-discovery, offers very limited grid customization compared to Homarr, and ships much slower widget updates than Homepage or Glance. Its single-page icon layout becomes cramped once you surpass 25 containers, and because it has no Docker socket integration, you must update ports and URLs manually whenever containers migrate between hosts. Unless you specifically want an ultra-simple icon launcher for a tiny NAS with zero YAML editing, Homepage, Homarr, or Glance have largely surpassed Heimdall in 2026.</p>

<h2>6. Managing Secrets Cleanly With Environment Variables &amp; Git</h2>
<p>If you choose Homepage or Glance for Git-versioned infrastructure-as-code, never commit raw Jellyfin, Proxmox, or TrueNAS API tokens inside <code>services.yaml</code> or <code>glance.yml</code>. Both tools support safe environment-variable interpolation directly inside YAML strings:</p>
<ul>
  <li><strong>Homepage <code>HOMEPAGE_VAR_*</code> interpolation:</strong> Prefix any secret in your Compose <code>.env</code> file with <code>HOMEPAGE_VAR_</code> (or <code>HOMEPAGE_FILE_</code> for Docker Swarm secrets) and reference <code>{{HOMEPAGE_VAR_PROXMOX_SECRET}}</code> inside <code>services.yaml</code>. You can safely push your entire layout repository to GitHub while keeping <code>.env</code> strictly on your server.</li>
  <li><strong>Glance <code>${SECRET_NAME}</code> expansion:</strong> Glance expands environment variables inside <code>glance.yml</code> using standard <code>${VAR}</code> syntax, allowing identical clean separation between layout code and credentials.</li>
</ul>

<pre><code># Safe Homepage services.yaml snippet using .env variable substitution
- Infrastructure:
    - Proxmox VE:
        icon: proxmox.png
        href: https://pve.home.arpa:8006
        widget:
          type: proxmox
          url: https://pve.home.arpa:8006
          username: root@pam!homepage
          password: {{HOMEPAGE_VAR_PROXMOX_TOKEN}}</code></pre>

<h2>7. Reverse-Proxy TLS, Forward-Auth &amp; Local DNS Hairpin Cleanup</h2>
<p>Even a hardened socket proxy should sit behind clean local DNS and TLS rather than raw HTTP IP ports. Mapping <code>http://192.168.1.50:3000</code> inside browser bookmarks leaks passwords on untrusted Wi-Fi if you tunnel over split-DNS, and forces mixed-content warnings when embedding widgets.</p>
<ul>
  <li><strong>Bind dashboards to <code>127.0.0.1</code> only:</strong> Notice every Compose snippet above uses <code>127.0.0.1:PORT:PORT</code> rather than <code>0.0.0.0</code>. That prevents bypassing your reverse proxy firewall even when UFW or Docker's iptables chains rewrite public rules.</li>
  <li><strong>Split-horizon DNS with AdGuard Home or Pi-hole:</strong> Point wildcard <code>*.home.arpa</code> or <code>*.lab.yourdomain.com</code> DNS rewrites at your Caddy/Nginx reverse proxy LAN IP (and Tailscale/WireGuard IP when away), so your dashboard links resolve identically from your living room couch or a hotel Wi-Fi connection.</li>
  <li><strong>Add Forward Auth for WAN-accessible dashboards:</strong> If you expose Homarr or Homepage externally rather than purely over VPN, wrap the virtual host in Caddy/Traefik forward authentication backed by Authelia or Authentik with hardware passkeys enabled.</li>
</ul>

<pre><code># Caddyfile routing Homepage privately behind LAN/VPN IP allowlists
dash.home.arpa {
    @blocked not remote_ip 192.168.1.0/24 100.64.0.0/10 10.8.0.0/24
    respond @blocked 403
    reverse_proxy 127.0.0.1:3000
}</code></pre>

<h2>8. Feature Comparison: Homepage vs Homarr vs Glance vs Heimdall</h2>
<table>
  <thead>
    <tr>
      <th>Dashboard Feature</th>
      <th>Homepage</th>
      <th>Homarr</th>
      <th>Glance</th>
      <th>Heimdall</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Configuration Style</strong></td>
      <td>YAML + Docker Labels</td>
      <td>100% Browser Drag-and-Drop GUI</td>
      <td>YAML (Page &amp; Widget Grid)</td>
      <td>Web GUI List</td>
    </tr>
    <tr>
      <td><strong>Runtime &amp; Idle RAM</strong></td>
      <td>Next.js (~130–200 MB)</td>
      <td>Node/Next (~250–450 MB)</td>
      <td>Go Binary (~20–35 MB)</td>
      <td>PHP/Nginx (~90–140 MB)</td>
    </tr>
    <tr>
      <td><strong>Service API Widgets</strong></td>
      <td>100+ built-in (Deepest)</td>
      <td>60+ interactive + Media Calendar</td>
      <td>Docker, Uptime, Custom APIs</td>
      <td>Basic Enhanced App badges</td>
    </tr>
    <tr>
      <td><strong>Multi-User Auth / RBAC</strong></td>
      <td>Use Caddy/Authentik proxy</td>
      <td>Built-in Accounts &amp; OIDC</td>
      <td>Use Caddy/Authentik proxy</td>
      <td>Basic single-user PIN/Login</td>
    </tr>
    <tr>
      <td><strong>Daily Startpage Content</strong></td>
      <td>Bookmarks &amp; Search bar</td>
      <td>Bookmarks &amp; Weather/Date</td>
      <td>RSS, Weather, Reddit, Releases</td>
      <td>Bookmarks &amp; Search bar</td>
    </tr>
    <tr>
      <td><strong>Socket Proxy Support</strong></td>
      <td>Native (<code>docker.yaml</code>)</td>
      <td>Supported via TCP host env</td>
      <td>Supported via Docker host URL</td>
      <td>None (No Docker inspection)</td>
    </tr>
  </tbody>
</table>

<h2>9. Making Your Dashboard Your Actual Browser New-Tab Startpage</h2>
<p>Many homelab dashboards end up abandoned because users forget to open them. Once your TLS domain resolves cleanly over LAN and WireGuard, set it as your default browser homepage and new-tab URL: Firefox and LibreWolf support custom startup pages natively (plus lightweight open-source extensions like <em>Custom New Tab Page</em> for new tabs), while Chromium browsers can point a minimal open-source new-tab redirector directly to <code>https://dash.home.arpa</code> so every <code>Ctrl+T</code> opens your live server telemetry in under 80 milliseconds.</p>
<p>If your browser opens offline on a flight or outside VPN coverage, pair your startpage with a fast fallback timeout or configure AdGuard Home/Tailscale MagicDNS cleanly so browsers fail gracefully to local bookmarks instead of hanging on 30-second TCP timeouts. Keeping lightweight local SVG icons cached directly inside Homepage or Glance also prevents broken favicons when upstream external icon CDNs are unreachable.</p>

<h2>10. Which Homelab Dashboard Belongs on Your Startpage?</h2>
<ul>
  <li><strong>Choose Homepage</strong> if you manage 10+ Docker services, love version-controlling clean YAML files in Git, and want deep server-side widgets for Proxmox, Arr suites, and TrueNAS without leaking API tokens.</li>
  <li><strong>Choose Homarr</strong> if you prefer dragging tiles visually in a browser, want built-in login accounts for family members, or love interactive media release calendars.</li>
  <li><strong>Choose Glance</strong> if you want a sub-35 MB Go startpage that replaces cluttered browser news portals with fast RSS feeds, weather, and clean homelab status cards every time you open a new tab.</li>
  <li><strong>Choose Heimdall</strong> only if you want a dead-simple legacy PHP launcher with zero YAML configuration and do not require Docker container auto-discovery or granular metrics.</li>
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
