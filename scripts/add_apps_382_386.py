import json
import os
import sys

sys.path.append(os.path.abspath("scripts"))
from rich_post_helper import save_batch

with open("scripts/planned_routes_80.json", encoding="utf-8") as fp:
    planned_routes = json.load(fp)


def check_svg_limits(posts):
    import re
    for p in posts:
        w = len(re.sub(r"<[^>]*>", " ", p["html"]).split())
        print(f"Pre-check #{p['id']}: {w} words")
    for p in posts:
        pid = p["id"]
        assert len(p["svg_badge"]) <= 22, f"{pid} svg_badge too long: {len(p['svg_badge'])}"
        assert len(p["svg_title_1"]) <= 38, f"{pid} svg_title_1 too long: {len(p['svg_title_1'])}"
        assert len(p["svg_title_2"]) <= 38, f"{pid} svg_title_2 too long: {len(p['svg_title_2'])}"
        assert len(p["svg_sub_1"]) <= 78, f"{pid} svg_sub_1 too long: {len(p['svg_sub_1'])}"
        assert len(p["svg_sub_2"]) <= 78, f"{pid} svg_sub_2 too long: {len(p['svg_sub_2'])}"
        assert len(p["svg_cards"]) == 3
        for idx, c in enumerate(p["svg_cards"]):
            assert len(c["title"]) <= 18, f"{pid} card {idx} title: {len(c['title'])}"
            assert len(c["sub"]) <= 24, f"{pid} card {idx} sub: {len(c['sub'])}"
            for bk in ("b1", "b2", "b3"):
                assert len(c[bk]) <= 32, f"{pid} card {idx} {bk}: {len(c[bk])}"
        assert len(p["diagram_title"]) <= 65, f"{pid} diagram_title: {len(p['diagram_title'])}"
        assert len(p["diagram_subtitle"]) <= 95, f"{pid} diagram_subtitle: {len(p['diagram_subtitle'])}"
        assert len(p["diagram_takeaway"]) <= 95, f"{pid} diagram_takeaway: {len(p['diagram_takeaway'])}"
        assert len(p["diagram_steps"]) == 4
        for idx, s in enumerate(p["diagram_steps"]):
            assert len(s["title"]) <= 20, f"{pid} step {idx} title: {len(s['title'])}"
            assert len(s["line1"]) <= 29, f"{pid} step {idx} line1: {len(s['line1'])}"
            assert len(s["line2"]) <= 29, f"{pid} step {idx} line2: {len(s['line2'])}"
            assert len(s["metric"]) <= 25, f"{pid} step {idx} metric: {len(s['metric'])}"


posts = [
    {
        "id": 382,
        "slug": "best-self-hosted-photo-backup-apps-immich-ente-photoprism",
        "title": "Best Private Google Photos Alternatives: Immich vs Ente Photos vs PhotoPrism (2026)",
        "metaTitle": "Immich vs Ente Photos vs PhotoPrism: Best Private Photo Backups (2026)",
        "metaDescription": "Replace Google Photos without losing AI search or mobile auto-sync. Compare Immich, Ente Photos, and PhotoPrism across E2EE, hardware requirements, and Google Takeout migration.",
        "metaKeywords": "immich vs ente vs photoprism, self hosted google photos alternative, private photo backup app, immich docker setup, ente photos end to end encryption",
        "excerpt": "Google Photos caps free storage at 15 GB and runs server-side AI indexing over unencrypted user libraries. Explore how Immich, Ente Photos, and PhotoPrism stack up on mobile background upload reliability, zero-knowledge cryptography, facial recognition, and Takeout migration.",
        "description": "In-depth architectural comparison of Immich, Ente Photos, and PhotoPrism for private mobile photo and video backup in 2026, covering database engines, client-side encryption, ML search, and NAS hardware sizing.",
        "publishedAt": "2026-12-01T10:15:00.000Z",
        "updatedAt": "2026-12-01T10:15:00.000Z",
        "category": {"name": "Apps", "slug": "apps"},
        "tags": ["Self-Hosted", "Privacy", "Photo Backup", "Immich", "Open Source"],
        "author": {"name": "Aditya Yogi", "slug": "aditya-yogi"},
        "altImage": "Comparison infographic of Immich, Ente Photos, and PhotoPrism private photo backup architectures",
        "svg_badge": "PHOTO BACKUP 2026",
        "svg_title_1": "Private Photo Cloud",
        "svg_title_2": "Immich vs Ente vs PhotoPrism",
        "svg_sub_1": "Self-hosted and end-to-end encrypted mobile photo libraries compared",
        "svg_sub_2": "across background sync, CLIP vector search, hardware needs, and backups.",
        "svg_cards": [
            {
                "title": "Immich",
                "sub": "Google Photos Clone",
                "b1": "Docker + Postgres vectors",
                "b2": "CLIP & face clustering ML",
                "b3": "Fast native timeline sync",
            },
            {
                "title": "Ente Photos",
                "sub": "True Zero-Knowledge",
                "b1": "XChaCha20 client E2EE",
                "b2": "Argon2id key derivation",
                "b3": "Cloud or Museum self-host",
            },
            {
                "title": "PhotoPrism",
                "sub": "Folder-First Archive",
                "b1": "Read-only originals tree",
                "b2": "Go + MariaDB + TensorFlow",
                "b3": "Needs WebDAV for phone sync",
            },
        ],
        "diagram_title": "Private Photo Backup Pipeline: Mobile to Encrypted Archive",
        "diagram_subtitle": "How modern Google Photos alternatives handle ingestion, indexing, and off-site redundancy",
        "diagram_steps": [
            {
                "title": "Mobile Ingestion",
                "line1": "WorkManager / iOS BGTask",
                "line2": "hashes DCIM before upload",
                "metric": "SHA-1 / Blake3 Dedup",
            },
            {
                "title": "Crypto & Transport",
                "line1": "TLS upload or client-side",
                "line2": "XChaCha20 payload sealing",
                "metric": "Zero-Trust or E2EE",
            },
            {
                "title": "Index & Transcode",
                "line1": "FFmpeg VAAPI proxies and",
                "line2": "CLIP / InsightFace vectors",
                "metric": "WebP + Vector Index",
            },
            {
                "title": "3-2-1 Redundancy",
                "line1": "Restic / ZFS snapshots to",
                "line2": "off-site NAS or B2 bucket",
                "metric": "Immutable Recovery",
            },
        ],
        "diagram_takeaway": "Immich leads on speed; Ente leads on E2EE; PhotoPrism excels on existing NAS folder trees.",
        "faq": [
            {
                "title": "Is Immich encrypted end-to-end like Ente Photos?",
                "description": "No. Immich protects data in transit via HTTPS/TLS and relies on your server disk encryption (such as LUKS or ZFS native encryption) at rest. Whoever controls the Immich host machine can inspect thumbnails and database tables, whereas Ente encrypts every photo, video, and EXIF tag on your phone before transmission."
            },
            {
                "title": "How do I migrate from Google Photos without losing photo dates?",
                "description": "Google Takeout strips certain timestamps into separate .json sidecar files. Tools like immich-go or exiftool merge those JSON timestamps back into the image EXIF headers during import so your chronological timeline stays intact."
            },
            {
                "title": "Can I run Immich or PhotoPrism on a Raspberry Pi 4?",
                "description": "You can run the web and upload servers on a Raspberry Pi 4 or 5 with 4 GB to 8 GB RAM, but running initial facial recognition and CLIP indexing on 50,000+ photos directly on an ARM SBC will take days. Immich allows offloading the machine-learning container temporarily to a desktop GPU over your LAN."
            },
            {
                "title": "Which app has the most reliable iOS and Android background auto-upload?",
                "description": "Immich and Ente Photos both ship dedicated native mobile apps with hash-based deduplication, foreground sync notifications on Android, and iOS background task scheduling. PhotoPrism lacks a first-party upload app and relies on third-party WebDAV tools like PhotoSync."
            }
        ],
        "html": """
<p>Every smartphone user eventually hits the same wall: Google Photos fills its shared 15 GB Google One quota, prompts for a recurring monthly subscription, and silently runs server-side computer vision over unencrypted family archives. Worse, if an automated compliance flag ever locks your Google account, your entire multi-year photo history disappears behind an appeals form. Moving to a private, self-hosted or zero-knowledge photo platform eliminates recurring storage rent and restores ownership of your raw originals—provided you pick an architecture whose mobile sync, search indexing, and backup model actually match your hardware.</p>

<p>In 2026, three platforms dominate private photo management: <strong>Immich</strong>, <strong>Ente Photos</strong>, and <strong>PhotoPrism</strong>. Although all three replace the Google Photos timeline, they are engineered around radically different threat models and storage philosophies. Choosing the wrong one leads to broken folder structures, stalled iOS background uploads, or an underpowered NAS choking on machine-learning containers.</p>

<figure class="my-6"><img src="/posts/best-self-hosted-photo-backup-apps-immich-ente-photoprism-diagram.svg" alt="Private photo backup pipeline comparing mobile ingestion, encryption, indexing, and 3-2-1 backups" width="1200" height="460" /><figcaption>Architectural stages of a resilient private photo backup system from phone DCIM hashing to off-site snapshots.</figcaption></figure>

<h2>1. Immich: High-Speed Self-Hosted Google Photos Replacement</h2>
<p><strong>Immich</strong> (AGPLv3) has rapidly become the benchmark for self-hosted photo libraries because it treats mobile responsiveness as a first-class engineering problem rather than an afterthought. The server stack runs cleanly via Docker Compose across four cooperating services: <code>immich-server</code> (TypeScript/NestJS API and background job workers), <code>immich-machine-learning</code> (Python ONNX Runtime), <strong>Redis/Valkey</strong> for job queues, and <strong>PostgreSQL</strong> paired with vector indexing extensions (<code>pgvecto.rs</code> / <code>VectorChord</code>) for sub-second semantic search.</p>

<h3>Why Immich Feels Faster Than Legacy Self-Hosted Galleries</h3>
<ul>
  <li><strong>Hash-First Deduplication:</strong> Before uploading a 40 MB RAW photo or 4K HEVC clip, the Android and iOS apps compute a SHA-1 checksum locally and check against the server index. Re-scans after reinstalling the app do not duplicate files.</li>
  <li><strong>Dual-Resolution Proxies:</strong> Immich generates tiny WebP thumbnails for grid scrolling alongside transcoded 1080p H.264/HEVC video previews using hardware acceleration (Intel QuickSync <code>/dev/dri</code>, VAAPI, or NVIDIA NVENC). Scrubbing a timeline of 80,000 items feels instantaneous even over cellular LTE.</li>
  <li><strong>Remote Machine Learning Offloading:</strong> Initial facial clustering (InsightFace) and natural-language CLIP search ("red car in rain") tax low-power NAS CPUs. Immich lets you spin up the <code>immich-machine-learning</code> container on a gaming PC with a GPU during the first import, point the server URL to it over LAN, and shut the PC down afterward.</li>
  <li><strong>External Libraries:</strong> If you already organize photos in <code>/mnt/nas/Photos/YYYY/MM</code>, you can mount that directory read-only as an External Library instead of forcing Immich to copy everything into its internal upload tree.</li>
</ul>

<p><strong>The Privacy Trade-off:</strong> Immich is <em>private by self-hosting</em>, not end-to-end encrypted. The server holds decryption keys to serve thumbnails, run CLIP inference, and share public album links. Anyone with root access to your home server or VPS can read the library unless you encrypt the underlying block device with LUKS or ZFS encryption.</p>

<h2>2. Ente Photos: True End-to-End Encrypted Architecture</h2>
<p>If your threat model includes untrusted VPS providers, shared family servers, or cloud storage buckets where even the server administrator must remain blind to your photos, <strong>Ente Photos</strong> (AGPLv3) is the gold standard. Unlike Immich, Ente performs cryptographic operations inside the mobile and desktop client apps before a single byte leaves your device.</p>

<h3>Inside Ente's Cryptographic Model</h3>
<ul>
  <li><strong>Client-Side Key Hierarchy:</strong> Your password feeds into <code>Argon2id</code> to derive a Key Encryption Key (KEK), which unlocks a master key stored encrypted on the server. Each album receives its own random key, and each individual photo or video is encrypted with <strong>XChaCha20-Poly1305</strong> authenticated encryption.</li>
  <li><strong>Encrypted EXIF &amp; Thumbnails:</strong> Ente generates thumbnails locally on your phone, encrypts them separately, and encrypts GPS coordinates, filenames, and timestamps. Server logs see only opaque binary blobs.</li>
  <li><strong>On-Device Machine Learning:</strong> Ente recently introduced local CLIP semantic search and face recognition that run inside the desktop and mobile clients, storing encrypted embeddings so the server still cannot identify faces.</li>
  <li><strong>Managed Cloud vs. Self-Hosted Museum:</strong> You can pay for Ente's managed multi-region storage (backed by erasure-coded European and US object stores) or self-host the open-source Go backend (<code>museum</code>) backed by PostgreSQL and any S3-compatible bucket such as MinIO or Garage.</li>
</ul>

<p>For users comparing zero-knowledge storage providers for documents alongside photos, see our breakdown of <a href="/apps/best-cloud-storage-apps-zero-knowledge-encryption">zero-knowledge encrypted cloud storage apps</a>.</p>

<h2>3. PhotoPrism: The Curated NAS Archive for Existing Folders</h2>
<p><strong>PhotoPrism</strong> (AGPLv3, written in Go) takes a deliberate archive-first approach. It assumes your photos already live on a NAS or are synced via dedicated tools like <a href="/apps/best-open-source-cloud-sync-apps-android-syncthing-nextcloud">Syncthing or Nextcloud</a>. Rather than trying to manage phone-side background queues itself, PhotoPrism mounts an <code>originals</code> directory, indexes EXIF/XMP metadata into MariaDB or SQLite, generates sidecar YAML files so edits survive database rebuilds, and runs TensorFlow object classification locally.</p>

<p>Its strengths lie in meticulous metadata hygiene: Live Photo pairing, RAW-to-JPEG conversion via Darktable or RawTherapee hooks, perceptual hashing for near-duplicate stacking, and clean WebDAV endpoints. However, PhotoPrism has no official first-party mobile backup app; Android and iOS users typically pair it with PhotoSync (paid for full features) or Syncthing. Additionally, multi-user account separation requires the paid Essentials/Plus sponsorship tier, whereas Immich supports unlimited multi-user libraries out of the box.</p>

<h2>Side-by-Side Technical Comparison</h2>
<table>
  <thead>
    <tr>
      <th>Feature / Dimension</th>
      <th>Immich</th>
      <th>Ente Photos (Self-Hosted / Cloud)</th>
      <th>PhotoPrism</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Encryption Model</strong></td>
      <td>TLS in transit; host disk encryption at rest</td>
      <td>True client-side E2EE (XChaCha20-Poly1305)</td>
      <td>TLS in transit; host disk encryption at rest</td>
    </tr>
    <tr>
      <td><strong>Database &amp; Stack</strong></td>
      <td>NestJS, PostgreSQL + VectorChord, Redis, Python ML</td>
      <td>Go (<code>museum</code>), PostgreSQL, S3/MinIO object store</td>
      <td>Go, MariaDB or SQLite, TensorFlow C++</td>
    </tr>
    <tr>
      <td><strong>Mobile Auto-Sync</strong></td>
      <td>Native Android &amp; iOS apps (hash dedup, background)</td>
      <td>Native Android &amp; iOS apps (encrypted chunk upload)</td>
      <td>Third-party only (PhotoSync, Syncthing, WebDAV)</td>
    </tr>
    <tr>
      <td><strong>AI Face &amp; Semantic Search</strong></td>
      <td>InsightFace + CLIP (server or remote GPU)</td>
      <td>On-device ML embeddings (encrypted sync)</td>
      <td>TensorFlow object/scene tags + face recognition</td>
    </tr>
    <tr>
      <td><strong>Multi-User Family Libraries</strong></td>
      <td>Free, native partner sharing &amp; isolated accounts</td>
      <td>Free E2EE shared albums &amp; family plans</td>
      <td>Restricted to paid subscription tiers</td>
    </tr>
    <tr>
      <td><strong>Minimum Recommended RAM</strong></td>
      <td>4 GB (8 GB+ recommended with ML)</td>
      <td>2 GB server (heavy crypto runs on clients)</td>
      <td>4 GB (swap required on 2 GB SBCs)</td>
    </tr>
  </tbody>
</table>

<h2>Step-by-Step: Migrating from Google Photos Without Losing Metadata</h2>
<p>The biggest trap when leaving Google Photos is using Google Takeout blindly. Takeout splits edited photos, strips GPS or capture dates from WhatsApp-saved JPEGs into companion <code>.json</code> files, and duplicates bursts across "Year" and "Album" folders. Follow this verified workflow before deleting anything from Google:</p>

<ol>
  <li><strong>Export via Google Takeout:</strong> Select only <em>Google Photos</em>, choose <code>.zip</code> or <code>.tgz</code> archives in 50 GB chunks (smaller 2 GB splits create unnecessary split-metadata edge cases where a photo lands in chunk 3 while its JSON lands in chunk 4).</li>
  <li><strong>For Immich Users — Use <code>immich-go</code>:</strong> Download the open-source Go CLI <code>immich-go</code>, generate an API key inside Immich under <code>Account Settings &gt; API Keys</code>, and run:
    <pre><code>immich-go upload from-google-photos --server=https://photos.yourdomain.lan --api-key=YOUR_KEY takeout-*.zip</code></pre>
    <code>immich-go</code> reads the Takeout archives directly without extracting 200 GB of temp files, reconciles every JSON timestamp and GPS tag, preserves album memberships, and skips duplicates automatically.</li>
  <li><strong>For Ente or PhotoPrism — Pre-Clean EXIF Dates:</strong> Use Ente Desktop's built-in Google Takeout importer (which reads the JSON sidecars in memory before encrypting), or run <code>exiftool</code> to write JSON <code>photoTakenTime</code> back into image headers before importing into PhotoPrism.</li>
  <li><strong>Audit EXIF Before Public Sharing:</strong> Remember that your private archive preserves precise latitude and longitude. Before posting exported images publicly, pass them through one of the <a href="/apps/best-metadata-exif-scrubber-apps-strip-photo-location-android-ios">best EXIF metadata scrubber apps</a> to avoid leaking home coordinates.</li>
</ol>

<h2>Networking &amp; 3-2-1 Backup Checklist for Self-Hosters</h2>
<p>Running a self-hosted photo server on a single hard drive without backups is worse than leaving photos on Google—one dead NVMe drive or accidental <code>docker volume rm</code> wipes everything. Harden your deployment with these three practices:</p>
<ul>
  <li><strong>Avoid Exposing Raw Ports to the Public Internet:</strong> Instead of opening port 2283 on your home router, keep Immich or PhotoPrism bound to your LAN and connect remotely over an encrypted WireGuard tunnel using one of the <a href="/apps/best-mesh-vpn-remote-access-apps-tailscale-zerotier-netbird">best mesh VPN apps like Tailscale or NetBird</a>. Immich's mobile app supports dual-endpoint switching, automatically using your local <code>192.168.x.x</code> IP at home and your Tailscale MagicDNS URL away from home.</li>
  <li><strong>Back Up Both the Originals and the Database:</strong> With Immich, losing your PostgreSQL database means losing albums, user accounts, and face tags even if your <code>library/</code> folder survives. Schedule daily <code>pg_dumpall</code> exports alongside encrypted off-site backups via Restic or Borg to Backblaze B2 or a relative's NAS.</li>
  <li><strong>Keep a Local Device Viewer Ready:</strong> When inspecting local DCIM folders on Android without touching the network, pair your backup workflow with a fast <a href="/apps/best-gallery-apps-android-simple-fast-no-cloud">offline Android gallery app</a>, and review how Google Photos handles partner sharing and face grouping in our <a href="/social/google-photos-partner-sharing-face-grouping-ai-privacy-audit">Google Photos privacy audit</a>.</li>
</ul>

<h2>Hardware Sizing &amp; Mobile Background Sync Realities</h2>
<p>Before deploying a home server, size your hardware around initial ingestion rather than steady-state browsing. Steady-state web timeline serving takes under 512 MB of RAM, whereas initial ML indexing of 50,000 RAW and HEIC photos spikes CPU and memory sharply:</p>
<ul>
  <li><strong>Entry SBC (Raspberry Pi 5, 8 GB RAM):</strong> Handles uploads and timeline browsing comfortably, but keep swap enabled and expect initial CLIP and InsightFace indexing to run overnight or offload the ML container temporarily to a desktop GPU.</li>
  <li><strong>Sweet-Spot Home Server (Intel N100 / Core i3 mini-PC, 16 GB RAM, 1 TB NVMe + HDD mirror):</strong> Intel QuickSync accelerates 4K HEVC/10-bit video proxy transcoding at under 15W idle draw, keeping thumbnails snappy for an entire household.</li>
  <li><strong>Mobile OS Background Upload Limits:</strong> On iOS, Apple suspends background apps aggressively; both Immich and Ente register <code>BGProcessingTask</code> background jobs that execute best overnight while plugged into power and Wi-Fi. On Android, aggressive OEM task killers (Xiaomi HyperOS, Oppo ColorOS, Samsung Sleeping Apps) silently terminate WorkManager upload workers unless you set the photo app's battery mode to <strong>Unrestricted</strong> and disable adaptive battery throttling.</li>
</ul>

<h2>Which One Should You Choose?</h2>
<p><strong>Choose Immich</strong> if you run a Linux mini-PC, Unraid/TrueNAS box, or home server and want the closest drop-in replacement for Google Photos with effortless family sharing, rapid timeline scrolling, and smart AI search. <strong>Choose Ente Photos</strong> if you refuse to trust any server administrator—or if you want zero-maintenance, mathematically verified end-to-end encryption without managing Docker volumes and PostgreSQL upgrades yourself. <strong>Choose PhotoPrism</strong> if your photos already live inside a carefully curated NAS folder hierarchy that you never want an app to reorganize, and you are comfortable pairing it with Syncthing or PhotoSync for mobile uploads.</p>
"""
    },
    {
        "id": 383,
        "slug": "best-offline-ocr-text-extraction-apps-android-windows-privacy",
        "title": "Best Offline OCR Apps to Extract Text from PDFs & Screenshots Without Cloud Uploads (2026)",
        "metaTitle": "Best Offline OCR Apps for Windows & Android: Private Text Extraction (2026)",
        "metaDescription": "Stop uploading sensitive PDFs, IDs, and screenshots to online OCR converters. Compare PowerToys Text Extractor, NormCap, OCRmyPDF, and offline Tesseract apps on Android and Windows.",
        "metaKeywords": "best offline ocr app, powertoys text extractor, ocrmypdf tutorial, normcap ocr, offline ocr android no internet",
        "excerpt": "Free web-based OCR tools and cloud scanners routinely upload bank statements, tax PDFs, and identity cards to third-party servers. Here is how to run fast, accurate Optical Character Recognition completely offline using WinRT, Tesseract 5 LSTM, and OCRmyPDF.",
        "description": "Technical evaluation of the best offline OCR applications for Windows, Linux, macOS, and Android in 2026, covering PowerToys Text Extractor, NormCap, OCRmyPDF, NAPS2, and zero-permission Android Tesseract apps.",
        "publishedAt": "2026-12-01T11:00:00.000Z",
        "updatedAt": "2026-12-01T11:00:00.000Z",
        "category": {"name": "Apps", "slug": "apps"},
        "tags": ["OCR", "Privacy", "Windows", "Android Apps", "Open Source"],
        "author": {"name": "Aditya Yogi", "slug": "aditya-yogi"},
        "altImage": "Diagram illustrating offline OCR text extraction pipeline with WinRT and Tesseract 5 LSTM",
        "svg_badge": "OFFLINE OCR 2026",
        "svg_title_1": "Local OCR Engines",
        "svg_title_2": "Zero-Cloud Text Extraction",
        "svg_sub_1": "Extract searchable text from scanned PDFs, screenshots, and receipts",
        "svg_sub_2": "on Windows, Linux, and Android without uploading sensitive files.",
        "svg_cards": [
            {
                "title": "PowerToys OCR",
                "sub": "Instant Screen Snip",
                "b1": "Win + Shift + T hotkey",
                "b2": "Uses Windows WinRT engine",
                "b3": "Zero internet telemetry",
            },
            {
                "title": "NormCap",
                "sub": "Cross-Platform FOSS",
                "b1": "Tesseract 5 LSTM backend",
                "b2": "Windows, macOS & Linux",
                "b3": "Smart URL & email parsing",
            },
            {
                "title": "OCRmyPDF",
                "sub": "Batch PDF Archiver",
                "b1": "Adds invisible text layer",
                "b2": "Auto-deskew & noise clean",
                "b3": "Outputs PDF/A archive",
            },
        ],
        "diagram_title": "Local OCR Pipeline: From Raw Pixels to Searchable UTF-8 Text",
        "diagram_subtitle": "How offline OCR engines pre-process noisy scans before running neural character recognition",
        "diagram_steps": [
            {
                "title": "Pre-Processing",
                "line1": "Grayscale, Otsu binarization",
                "line2": "and 300 DPI upscaling",
                "metric": "Leptonica / ImageMagick",
            },
            {
                "title": "Layout Analysis",
                "line1": "Deskew angle correction and",
                "line2": "multi-column block boxing",
                "metric": "PSM Segmentation",
            },
            {
                "title": "Neural Inference",
                "line1": "Local LSTM or WinRT ONNX",
                "line2": "decodes glyph sequences",
                "metric": "100% Air-Gapped CPU/NPU",
            },
            {
                "title": "Output Layer",
                "line1": "Clipboard UTF-8 text or",
                "line2": "hOCR invisible PDF layer",
                "metric": "Searchable PDF/A",
            },
        ],
        "diagram_takeaway": "Image pre-processing (deskew + 300 DPI) affects offline OCR accuracy more than model size.",
        "faq": [
            {
                "title": "Does Microsoft PowerToys Text Extractor send screenshots to the cloud?",
                "description": "No. PowerToys Text Extractor invokes the local Windows.Media.Ocr WinRT API built directly into Windows 10 and Windows 11. Recognition happens in local RAM using offline language packs installed on your PC."
            },
            {
                "title": "Why is Tesseract OCR inaccurate on small phone screenshots?",
                "description": "Tesseract is calibrated for 300 DPI printed pages where capital letters are roughly 30 to 35 pixels tall. Low-resolution 72-96 DPI web screenshots often trigger character merges unless the app upscales the region 2x-3x before passing it to Tesseract."
            },
            {
                "title": "How do I make an entire 100-page scanned PDF searchable offline?",
                "description": "Use OCRmyPDF on desktop or NAPS2's built-in Tesseract OCR export. OCRmyPDF runs Leptonica pre-processing and embeds an invisible hOCR text layer directly underneath the original scanned page images, preserving layout while enabling Ctrl+F search."
            },
            {
                "title": "Which Android OCR apps work with zero internet permission?",
                "description": "Text Fairy (classic Tesseract wrapper) and open-source document scanners on F-Droid such as OpenScan or OSS Document Scanner run completely offline. Always inspect the app's Play Store or F-Droid manifest to verify whether it uses Google ML Kit bundled models versus cloud vision endpoints."
            }
        ],
        "html": """
<p>Every time you paste a screenshot of a software error, a scanned lease agreement, or a bank statement into a "Free Online OCR" website, you hand unencrypted copies of sensitive documents to an unknown server—often one funded by data brokers or ad networks. Even mainstream mobile apps like CamScanner or cloud-backed Google Lens pipelines ship image frames off-device when internet access is available. Fortunately, modern CPU and NPU hardware makes <strong>100% offline Optical Character Recognition (OCR)</strong> faster, cleaner, and far more private than web converters.</p>

<p>Understanding why some offline OCR tools produce garbled nonsense while others read faint receipts cleanly comes down to two pieces of architecture: <strong>image pre-processing</strong> (binarization, deskewing, and DPI normalization) and the <strong>recognition engine</strong> (Tesseract 5 LSTM, Windows WinRT OCR, PaddleOCR, or Apple Vision). Below are the most capable offline OCR apps across Windows, Linux, macOS, and Android, along with exact configuration tweaks to maximize accuracy.</p>

<figure class="my-6"><img src="/posts/best-offline-ocr-text-extraction-apps-android-windows-privacy-diagram.svg" alt="Offline OCR processing pipeline showing pre-processing, layout segmentation, neural inference, and PDF/A output" width="1200" height="460" /><figcaption>How offline OCR engines transform noisy screenshots and skewed scans into clean UTF-8 text or searchable PDF/A layers.</figcaption></figure>

<h2>1. Microsoft PowerToys Text Extractor (Windows 10/11)</h2>
<p>If you use Windows and only need to copy text out of unselectable UI dialogs, YouTube frames, or locked PDFs, <strong>PowerToys Text Extractor</strong> (MIT license, open source) is the fastest workflow available. Instead of shipping a massive third-party OCR runtime, PowerToys hooks directly into the native <code>Windows.Media.Ocr</code> WinRT engine bundled inside Windows.</p>

<h3>How It Works &amp; Language Pack Setup</h3>
<ul>
  <li><strong>Zero-Click Trigger:</strong> Press <code>Win + Shift + T</code>, drag a rectangle across any region of your monitor, and the recognized text lands instantly in your Windows clipboard.</li>
  <li><strong>100% Local Execution:</strong> Recognition runs entirely inside local memory with zero network calls. Notice that if you need Hindi, German, Japanese, or Arabic OCR, the language will not appear in PowerToys until you install its offline Windows OCR pack via PowerShell (<code>Add-WindowsCapability -Online -Name Language.OCR~~~hi-IN~0.0.1.0</code>) or <em>Settings &gt; Time &amp; language &gt; Language &amp; region</em>.</li>
  <li><strong>Table Mode Tip:</strong> In the overlay toolbar that appears after hitting <code>Win + Shift + T</code>, toggle <strong>Text Capture Mode</strong> between single-line, multi-line, and table-formatted output so spreadsheet columns paste cleanly with tab delimiters.</li>
</ul>

<h2>2. NormCap: Cross-Platform Open-Source Screen OCR</h2>
<p>Linux and macOS users—as well as Windows users who want finer control over character heuristics—should install <strong>NormCap</strong> (GPLv3). Built with Python/Qt and powered by <strong>Tesseract 5's LSTM neural engine</strong>, NormCap replicates the instant region-capture workflow across X11, Wayland, macOS, and Windows.</p>

<h3>Why NormCap Beats Generic Tesseract GUIs</h3>
<ul>
  <li><strong>Automatic Upscaling &amp; Padding:</strong> Tesseract 5 degrades rapidly on tiny 11px UI fonts. NormCap automatically upscales your screen snip and adds white padding borders around the text before invoking Tesseract, dramatically cutting missed punctuation.</li>
  <li><strong>Heuristic Output Modes:</strong> NormCap parses what you captured—automatically stripping artificial line breaks inside paragraphs, or extracting only valid email addresses and URLs when switched to parsing mode.</li>
  <li><strong>Multi-Language Stacks:</strong> Drop extra <code>.traineddata</code> files from the official <code>tessdata_best</code> repository into NormCap's config directory to recognize mixed-script technical documents offline.</li>
</ul>

<h2>3. OCRmyPDF &amp; NAPS2: Turning Scanned PDFs into Searchable Archives</h2>
<p>Screen snips solve short captures, but what about a 120-page scanned contract or medical dossier? Copying text page-by-page wastes hours. You want an automated pipeline that keeps the original visual scan intact while embedding an invisible, selectable UTF-8 text layer underneath every word.</p>

<p><strong>OCRmyPDF</strong> (MPL-2.0) is the undisputed industry standard for batch PDF OCR on Windows (via WSL or Chocolatey), macOS (Homebrew), and Linux. Rather than calling Tesseract naively, OCRmyPDF orchestrates <code>Ghostscript</code>, <code>Leptonica</code>, <code>unpaper</code>, and Tesseract across all CPU cores simultaneously:</p>

<pre><code>ocrmypdf --deskew --clean --rotate-pages --language eng+deu --optimize 1 scanned_contract.pdf searchable_contract.pdf</code></pre>

<ul>
  <li><strong><code>--deskew</code> and <code>--rotate-pages</code>:</strong> Detects rotated pages (90/180/270 degrees) and straightens crooked flatbed scans before recognition.</li>
  <li><strong><code>--clean</code>:</strong> Uses <code>unpaper</code> to erase scanner border shadows and speckling while keeping the underlying original image untouched in the final PDF (use <code>--clean-final</code> only if you want cleaned pages saved visually).</li>
  <li><strong>PDF/A Compliance:</strong> By default, OCRmyPDF outputs archival <code>PDF/A-2b</code> files, ensuring fonts and color profiles remain readable decades from now.</li>
</ul>

<p>Prefer a point-and-click desktop GUI on Windows or macOS? <strong>NAPS2 (Not Another PDF Scanner 2)</strong> wraps Tesseract 5 inside a clean scanning and batch-import interface. You can drag existing image folders or flat PDFs into NAPS2, click <em>OCR</em>, select your downloaded language packs, and export searchable PDFs without touching a terminal. Once searchable, open and annotate those files locally using one of the <a href="/apps/best-open-source-pdf-annotation-editor-apps-pc-mobile">best open-source PDF editors and annotators</a>.</p>

<h2>4. Offline Android OCR: Text Fairy, OSS Document Scanner &amp; On-Device ML</h2>
<p>Mobile OCR is notorious for hidden network permissions. Many Play Store "image to text" utilities are thin WebViews wrapping paid cloud APIs. On Android, stick to tools whose recognition models live inside the APK or local app storage:</p>
<ul>
  <li><strong>Text Fairy (Tesseract on Android):</strong> Despite its dated Material design, Text Fairy performs offline Tesseract recognition across 50+ downloadable language models, lets you manually adjust column cropping boxes before scanning, and never uploads images to an external server.</li>
  <li><strong>OSS Document Scanner / OpenScan:</strong> Available via F-Droid and GitHub, these open-source scanners combine perspective-correction edge detection with offline Tesseract/on-device text extraction—ideal alternatives to ad-laden cloud apps covered in our guide to <a href="/apps/best-document-scanner-apps-android-camscanner-alternatives">CamScanner alternatives for Android</a> and <a href="/apps/best-pdf-reader-and-scanner-apps-android-no-watermark">watermark-free PDF scanner apps</a>.</li>
  <li><strong>Built-In On-Device ML (Pixel / Samsung / iOS Live Text):</strong> Modern Android phones with dedicated NPUs execute quantized vision models locally via hardware accelerators—learn how mobile silicon accelerates this in our breakdown of <a href="/tech/npu-tops-explained-on-device-ai-inference-gemini-nano">NPU TOPS and on-device AI inference</a>. Just verify in your gallery app that "Cloud Search" or "Web Visual Lookup" toggles are off if you are scanning confidential IDs.</li>
</ul>

<h2>Comparison of Top Offline OCR Tools</h2>
<table>
  <thead>
    <tr>
      <th>Tool</th>
      <th>Platforms</th>
      <th>OCR Engine</th>
      <th>Best Use Case</th>
      <th>License &amp; Cost</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>PowerToys Text Extractor</strong></td>
      <td>Windows 10 / 11</td>
      <td>Windows.Media.Ocr (WinRT)</td>
      <td>Instant screen region text copy</td>
      <td>MIT (Free, Open Source)</td>
    </tr>
    <tr>
      <td><strong>NormCap</strong></td>
      <td>Windows, macOS, Linux</td>
      <td>Tesseract 5 LSTM</td>
      <td>Cross-platform screenshot &amp; URL capture</td>
      <td>GPLv3 (Free, Open Source)</td>
    </tr>
    <tr>
      <td><strong>OCRmyPDF</strong></td>
      <td>Linux, macOS, Windows (CLI)</td>
      <td>Tesseract 5 + Leptonica</td>
      <td>Batch searchable PDF/A archiving</td>
      <td>MPL-2.0 (Free, Open Source)</td>
    </tr>
    <tr>
      <td><strong>NAPS2</strong></td>
      <td>Windows, macOS, Linux</td>
      <td>Tesseract 5</td>
      <td>GUI flatbed scanning &amp; PDF OCR</td>
      <td>GPLv2 (Free, Open Source)</td>
    </tr>
    <tr>
      <td><strong>Text Fairy</strong></td>
      <td>Android</td>
      <td>Tesseract (On-Device)</td>
      <td>Offline receipt &amp; book page OCR</td>
      <td>Free (Offline models)</td>
    </tr>
  </tbody>
</table>

<h2>4 Engineering Tweaks to Double Offline OCR Accuracy</h2>
<p>If offline OCR misreads numbers like <code>0</code> vs <code>O</code> or drops decimal points, the problem is almost never the neural network—it is input quality. Apply these fixes before blaming the app:</p>
<ol>
  <li><strong>Normalize to 300 DPI:</strong> Scans captured at 150 DPI blur serif edges; scans at 600+ DPI slow Tesseract down without improving character recognition. Re-sample pages to 300 DPI grayscale.</li>
  <li><strong>Switch from <code>tessdata_fast</code> to <code>tessdata_best</code>:</strong> Linux distros often bundle <code>tessdata_fast</code> integer-quantized models by default. Replacing <code>eng.traineddata</code> with the floating-point <code>tessdata_best</code> file noticeably improves accuracy on dense tables and italic fonts.</li>
  <li><strong>Specify Page Segmentation Mode (<code>--psm</code>):</strong> When running Tesseract directly on a single line or license plate, pass <code>--psm 7</code> (single text line) instead of the default automatic layout analyzer, which wastes effort hunting for multi-column articles.</li>
  <li><strong>Keep Lighting Flat on Phone Photos:</strong> Shadows cast across paper defeat simple global thresholding. Use a perspective-warping document scanner with adaptive contrast enhancement before running OCR.</li>
</ol>

<h2>Privacy Audit Checklist: Verifying "Offline" Claims Before Trusting an OCR App</h2>
<p>Many desktop and mobile utilities advertise "offline mode" while quietly sending telemetry payloads, crash screenshots, or document metadata whenever Wi-Fi is active. Before feeding medical bills, tax filings, or government IDs into any OCR utility, verify its isolation using three concrete checks:</p>
<ul>
  <li><strong>Inspect Android Manifest Permissions:</strong> On Android, install an app info viewer or check F-Droid's permission block. A genuine offline OCR app such as Text Fairy requires camera/storage access—it does <em>not</em> need <code>android.permission.INTERNET</code>, background location, or phone state read access.</li>
  <li><strong>Verify Google ML Kit Bundling vs. Thin Cloud Clients:</strong> Google's ML Kit offers both a <em>bundled</em> on-device text recognizer (~20 MB inside the APK) and an unbundled Play Services download model. Neither uploads photos to Google Cloud Vision, whereas apps that advertise "handwriting + 100-language instant AI scan" for under 5 MB almost always ship compressed JPEG frames to an external REST endpoint.</li>
  <li><strong>Firewall Test on Windows &amp; Linux:</strong> When testing unfamiliar Windows OCR tools, block the executable's outbound traffic in Windows Defender Firewall (or monitor sockets with <a href="/apps/best-bandwidth-monitor-glasswire-alternatives-portmaster-opensnitch">Portmaster or OpenSnitch</a>). Truly local engines like PowerToys Text Extractor, NormCap, and OCRmyPDF continue working identically in Airplane Mode.</li>
</ul>

<h2>Handling Mixed Scripts, Tables &amp; Handwritten Notes Offline</h2>
<p>Plain printed English paragraphs are trivial for modern LSTM models, but real-world paperwork rarely behaves nicely. Multi-column invoices, bilingual certificates (such as English plus Hindi/Devanagari or Arabic), and faint thermal-paper receipts expose the edge cases of local engines:</p>
<ul>
  <li><strong>Multi-Language Chaining in Tesseract:</strong> Pass languages joined by a plus sign—for example <code>-l eng+hin</code> in OCRmyPDF or select multiple packs inside NormCap's settings menu. Keep the primary script first so Tesseract weights character priors accurately.</li>
  <li><strong>Spreadsheet &amp; Invoice Extraction:</strong> Plain OCR destroys column alignment by reading across rows blindly. PowerToys Text Extractor's <em>Table mode</em> preserves horizontal tab stops when pasting directly into Excel or LibreOffice Calc, while NAPS2 paired with TSV hOCR output keeps bounding-box coordinates intact for structured parsing.</li>
  <li><strong>Handwriting Limitations:</strong> Tesseract 5 LSTM excels on clean printed typography and falls behind on cursive handwriting. For handwritten lecture notes or whiteboard photos on macOS/iOS, Apple's local VisionKit framework (built into Preview and Photos Live Text) runs offline neural handwriting models on the Apple Neural Engine without leaving your device. On Windows and Linux, consider pairing local pre-processing with a dedicated local vision model only when printed OCR is insufficient.</li>
</ul>
"""
    },
    {
        "id": 384,
        "slug": "best-cross-platform-clipboard-file-drop-apps-localsend-kde-connect",
        "title": "Best Local Network File & Clipboard Sharing Apps: LocalSend vs KDE Connect vs PairDrop (2026)",
        "metaTitle": "LocalSend vs KDE Connect vs PairDrop: Best Local File & Clipboard Sync (2026)",
        "metaDescription": "Stop emailing files to yourself or compressing photos through WhatsApp. Compare LocalSend, KDE Connect, and PairDrop across LAN speed, TLS security, clipboard sync, and firewall setup.",
        "metaKeywords": "localsend vs kde connect, pairdrop file sharing, local network file transfer app, cross platform airdrop alternative, wireless clipboard sync android windows",
        "excerpt": "Using WhatsApp, Telegram, or Google Drive just to move a file from your phone to the laptop sitting inches away wastes WAN bandwidth, compresses images, and leaves copies on corporate servers. Compare LocalSend, KDE Connect, and PairDrop for encrypted LAN transfers.",
        "description": "Detailed comparison of LocalSend, KDE Connect, and PairDrop for cross-platform local file drops and clipboard synchronization across Android, iOS, Windows, macOS, and Linux.",
        "publishedAt": "2026-12-01T11:45:00.000Z",
        "updatedAt": "2026-12-01T11:45:00.000Z",
        "category": {"name": "Apps", "slug": "apps"},
        "tags": ["File Transfer", "LocalSend", "KDE Connect", "Clipboard", "Cross-Platform"],
        "author": {"name": "Aditya Yogi", "slug": "aditya-yogi"},
        "altImage": "Comparison of LocalSend, KDE Connect, and PairDrop local network file and clipboard transfer protocols",
        "svg_badge": "LAN TRANSFER 2026",
        "svg_title_1": "Cross-Platform LAN Drop",
        "svg_title_2": "LocalSend vs KDE Connect",
        "svg_sub_1": "Move gigabytes of uncompressed media and sync clipboards over Wi-Fi",
        "svg_sub_2": "using TLS encryption without cloud relays, cables, or account logins.",
        "svg_cards": [
            {
                "title": "LocalSend",
                "sub": "Universal AirDrop",
                "b1": "HTTPS port 53317 over LAN",
                "b2": "UDP multicast discovery",
                "b3": "Android, iOS, Win, Mac, Linux",
            },
            {
                "title": "KDE Connect",
                "sub": "Deep OS Integration",
                "b1": "Bidirectional clipboard sync",
                "b2": "SFTP filesystem & remote pad",
                "b3": "TLS over TCP port 1716+",
            },
            {
                "title": "PairDrop",
                "sub": "Zero-Install Browser",
                "b1": "WebRTC peer data channels",
                "b2": "Room codes cross NAT/VLANs",
                "b3": "Self-hostable Docker server",
            },
        ],
        "diagram_title": "Local Network Transfer Mechanics: Discovery to TLS Stream",
        "diagram_subtitle": "How LAN file-drop apps bypass internet servers and avoid AP-isolation failures",
        "diagram_steps": [
            {
                "title": "Peer Discovery",
                "line1": "UDP multicast 224.0.0.167",
                "line2": "or mDNS announces presence",
                "metric": "Zero Cloud Lookup",
            },
            {
                "title": "TLS Handshake",
                "line1": "Self-signed certificate",
                "line2": "pinned via device PIN/hash",
                "metric": "Encrypted LAN Socket",
            },
            {
                "title": "Direct Stream",
                "line1": "HTTP/2 POST or WebRTC",
                "line2": "saturates Wi-Fi 6/7 link",
                "metric": "60-140 MB/s Typical",
            },
            {
                "title": "Storage Commit",
                "line1": "Original hash & filename",
                "line2": "written with zero re-encode",
                "metric": "Bit-Perfect Media",
            },
        ],
        "diagram_takeaway": "LocalSend wins for one-tap drops; KDE Connect wins for continuous clipboard and OS control.",
        "faq": [
            {
                "title": "Why does LocalSend or KDE Connect fail to find my phone on the same Wi-Fi?",
                "description": "Most failures come from three culprits: Windows Firewall blocking private/public discovery ports (53317 for LocalSend, 1714-1764 for KDE Connect), one device sitting on a guest Wi-Fi SSID with AP Isolation enabled, or a VPN client routing local LAN traffic away from the subnet."
            },
            {
                "title": "Does LocalSend work without internet access?",
                "description": "Yes. LocalSend uses local UDP multicast (224.0.0.167:53317) or HTTP subnet scanning and transfers files directly over HTTPS on your local router or phone mobile hotspot with zero internet connection."
            },
            {
                "title": "Can KDE Connect still sync Android clipboards on Android 13, 14, and 15?",
                "description": "Google restricted background clipboard reading starting in Android 10. On Android 13-15, KDE Connect cannot read your clipboard silently in the background unless you tap its Quick Settings tile / notification Send Clipboard button, or grant READ_LOGS permission via ADB."
            },
            {
                "title": "Is PairDrop safe for sensitive documents on public Wi-Fi?",
                "description": "PairDrop uses WebRTC DTLS encryption peer-to-peer between browsers, so the signaling server never sees file contents. However, on untrusted coffee-shop Wi-Fi, you should verify the peer name and avoid auto-accepting transfers, or pair over a WireGuard mesh VPN."
            }
        ],
        "html": """
<p>Millions of people still move screenshots, tax PDFs, and 4K videos between their phone and laptop by messaging themselves on WhatsApp, Telegram, or Slack. That habit is terrible on three counts: messaging platforms silently re-encode and downscale photos, every byte makes a round-trip across your ISP's upload bottleneck to a corporate datacenter, and confidential documents linger in cloud chat histories.</p>

<p>Local-network transfer tools solve this cleanly by streaming encrypted bytes straight across your Wi-Fi router or mobile hotspot at 50 MB/s to 140 MB/s—often faster than a USB 2.0 cable. Yet each major open-source contender—<strong>LocalSend</strong>, <strong>KDE Connect</strong>, and <strong>PairDrop</strong>—solves a slightly different problem. Knowing how their discovery protocols, clipboard permissions, and NAT workarounds operate saves you from staring at an empty "Searching for devices..." screen.</p>

<figure class="my-6"><img src="/posts/best-cross-platform-clipboard-file-drop-apps-localsend-kde-connect-diagram.svg" alt="Local network file transfer workflow from UDP multicast discovery through TLS handshake to bit-perfect storage" width="1200" height="460" /><figcaption>End-to-end mechanics of LAN-first file and clipboard tools without cloud storage relays.</figcaption></figure>

<h2>1. LocalSend: The Purest Cross-Platform AirDrop Replacement</h2>
<p><strong>LocalSend</strong> (MIT license, Flutter + Rust core) has surged ahead as the default recommendation for moving files between Android, iOS, Windows, macOS, and Linux. It demands zero accounts, zero background daemon bloat when closed, and zero internet access.</p>

<h3>Protocol Mechanics &amp; Real-World Speed</h3>
<ul>
  <li><strong>Dual Discovery Engine:</strong> By default, LocalSend broadcasts presence via UDP multicast on <code>224.0.0.167:53317</code>. If your router drops multicast packets (common on enterprise or mesh Wi-Fi nodes), its built-in <em>HTTP Subnet Scan</em> sweeps your local <code>/24</code> subnet over TCP port 53317 as a fallback.</li>
  <li><strong>Encrypted Direct REST API:</strong> Files transfer directly over HTTPS using TLS with dynamically generated self-signed certificates verified by a cryptographic fingerprint.</li>
  <li><strong>Folder &amp; Text Drops:</strong> Beyond single files, LocalSend transfers nested folder hierarchies intact and sends quick text snippets straight to the receiving device's clipboard.</li>
  <li><strong>Quick Save &amp; PIN Lock:</strong> In trusted home setups, enabling <em>Quick Save</em> accepts files from known devices automatically without a confirmation tap, or enforces a 4-digit PIN prompt for unattended laptops.</li>
</ul>

<p>For throughput benchmarks and router channel setup, pair this with our walkthrough on <a href="/apps/how-to-transfer-large-files-android-pc-wirelessly-fast">transferring large files between Android and PC wirelessly</a>.</p>

<h2>2. KDE Connect: Continuous Clipboard &amp; Deep OS Integration</h2>
<p>Whereas LocalSend behaves like a walkie-talkie you open when you want to drop a file, <strong>KDE Connect</strong> (GPLv2) is an always-on nervous system linking your phone and desktop. Despite the name, it runs smoothly on Windows, macOS, Android, and every Linux desktop environment (GNOME users can install the native <em>GSConnect</em> shell extension instead of the Qt app).</p>

<h3>What KDE Connect Does That LocalSend Doesn't</h3>
<ul>
  <li><strong>True Bidirectional Clipboard Sync:</strong> Copy a 2FA code or URL on your Windows PC and immediately paste it on Android. (Note the Android 10+ OS restriction explained below.)</li>
  <li><strong>SFTP Phone Filesystem Mounting:</strong> Browse your Android phone's internal storage directly inside Windows Explorer or Linux Dolphin over SSH/SFTP without plugging in a cable.</li>
  <li><strong>Unified Notifications &amp; Media Control:</strong> Reply to SMS or WhatsApp messages from your desktop toast notifications, pause Spotify on your PC automatically when your phone rings, and use your phone touchscreen as a wireless mouse/presenter touchpad.</li>
  <li><strong>Remote Commands:</strong> Define custom bash or PowerShell triggers on your PC (such as locking the screen or running a backup script) launched by a single tap on your phone.</li>
</ul>

<h3>Solving the Android 13–15 Background Clipboard Restriction</h3>
<p>Since Android 10, Google blocks background apps from reading the system clipboard unless they hold focus. Consequently, copying text on Android no longer auto-pushes to KDE Connect silently by default. You have two clean workarounds:</p>
<ol>
  <li><strong>No-ADB Method:</strong> Use the <em>Send Clipboard</em> Quick Settings tile in Android's notification shade whenever you want to push a copied secret to your PC.</li>
  <li><strong>ADB Power-User Method:</strong> Grant KDE Connect <code>READ_LOGS</code> and <code>SYSTEM_ALERT_WINDOW</code> permissions via USB debugging—or explore dedicated solutions in our guide to <a href="/apps/best-clipboard-manager-apps-android-cross-device">cross-device clipboard managers for Android</a>.</li>
</ol>

<h2>3. PairDrop: Zero-Install Browser Drops Across VLANs</h2>
<p>What if you need to pull photos onto a locked-down work laptop or a friend's iPad where installing LocalSend or KDE Connect is impossible? <strong>PairDrop</strong> (GPLv3, fork of Snapdrop) runs entirely inside any modern Chromium, Firefox, or Safari tab.</p>

<ul>
  <li><strong>WebRTC Data Channels:</strong> Once the lightweight signaling server introduces two browsers on the same public IP, the actual file bytes stream peer-to-peer over encrypted WebRTC DTLS channels rather than passing through the PairDrop web server.</li>
  <li><strong>Public Room Codes for Separate Networks:</strong> Unlike LocalSend, PairDrop lets two devices on completely different networks (say, 5G cellular and office Wi-Fi) join a temporary 6-character paired room or scan a QR code to establish a direct WebRTC tunnel.</li>
  <li><strong>Self-Hostable via Docker:</strong> Security-conscious teams can spin up their own PairDrop container in 30 seconds with optional TURN relay credentials for strict corporate NATs.</li>
</ul>

<h2>Comparison Matrix: LocalSend vs KDE Connect vs PairDrop</h2>
<table>
  <thead>
    <tr>
      <th>Feature</th>
      <th>LocalSend</th>
      <th>KDE Connect</th>
      <th>PairDrop</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Installation Required</strong></td>
      <td>Native app on all devices</td>
      <td>Native app (GSConnect on GNOME)</td>
      <td>None (Browser only; optional PWA)</td>
    </tr>
    <tr>
      <td><strong>Transport Protocol</strong></td>
      <td>HTTPS over LAN (TCP/UDP 53317)</td>
      <td>TLS TCP 1714–1764 + SFTP</td>
      <td>WebRTC DTLS + WebSocket signaling</td>
    </tr>
    <tr>
      <td><strong>Works Totally Offline (No WAN)</strong></td>
      <td>Yes (pure LAN / hotspot)</td>
      <td>Yes (pure LAN / hotspot)</td>
      <td>Only if self-hosted on LAN</td>
    </tr>
    <tr>
      <td><strong>Continuous Clipboard Sync</strong></td>
      <td>Manual text send only</td>
      <td>Yes (automatic PC-to-phone)</td>
      <td>Manual text drop</td>
    </tr>
    <tr>
      <td><strong>iOS Support</strong></td>
      <td>Full native app (excellent)</td>
      <td>Limited (iOS sandboxing limits)</td>
      <td>Full Safari support</td>
    </tr>
    <tr>
      <td><strong>Cross-Subnet / Remote Drop</strong></td>
      <td>Requires VPN (e.g., Tailscale)</td>
      <td>Supports static IP / VPN pairing</td>
      <td>Built-in paired room codes</td>
    </tr>
  </tbody>
</table>

<h2>Troubleshooting Discovery Failures: Firewall, VPN &amp; Wi-Fi Fixes</h2>
<p>When two devices sit side-by-side yet refuse to see each other, run through this four-point network checklist:</p>
<ol>
  <li><strong>Check Windows Network Profile:</strong> Windows defaults new Wi-Fi networks to <em>Public</em>, which blocks inbound UDP multicast and TCP ports 53317 / 1716. Switch your home SSID to <em>Private network</em> in <em>Settings &gt; Network &amp; internet &gt; Wi-Fi properties</em>, and verify an inbound Windows Defender Firewall rule allows LocalSend or <code>kdeconnectd.exe</code>.</li>
  <li><strong>Disable Client / AP Isolation on Router:</strong> Guest Wi-Fi networks and hotel hotspots enable "AP Isolation" (or Client Isolation) so connected devices cannot reach each other's local IPs. On your phone, turning on your mobile hotspot and connecting the laptop to it immediately bypasses router isolation.</li>
  <li><strong>Enable LAN Access in Your VPN:</strong> WireGuard, Mullvad, or Proton VPN with strict kill-switches drop RFC1918 local traffic (<code>192.168.0.0/16</code>) unless "Allow LAN traffic" or split tunneling is checked. If you frequently drop files remotely between home and office, pair KDE Connect or LocalSend over one of the <a href="/apps/best-mesh-vpn-remote-access-apps-tailscale-zerotier-netbird">best mesh VPN apps like Tailscale or ZeroTier</a>.</li>
  <li><strong>Prefer 5 GHz or 6 GHz Bands:</strong> Transferring a 4 GB video over congested 2.4 GHz Wi-Fi caps out near 8–12 MB/s, whereas a clean 80 MHz channel on Wi-Fi 6/7 easily clears 80+ MB/s—see our deep dive into <a href="/tech/wi-fi-7-vs-wi-fi-6e-320mhz-mlo-latency-explained">Wi-Fi 7 vs Wi-Fi 6E channel bandwidth and latency</a>.</li>
</ol>

<h2>Security &amp; Threat Modeling on Shared Networks</h2>
<p>Moving files locally skips cloud servers, yet shared home networks, university dorms, and office VLANs introduce local threat surfaces you should explicitly lock down:</p>
<ul>
  <li><strong>Verify TLS Fingerprints Once During Pairing:</strong> KDE Connect enforces explicit cryptographic pairing using SHA-256 certificate fingerprints displayed on both screens. LocalSend uses ephemeral or persistent self-signed TLS certificates—enable <em>Require PIN</em> under LocalSend's Receive settings if you sit on a crowded coworking Wi-Fi network so strangers cannot spam unsolicited popups onto your screen.</li>
  <li><strong>Avoid Unencrypted Legacy HTTP Drops:</strong> Older LAN utilities and simple <code>python3 -m http.server</code> one-liners transmit filenames and payloads in plaintext across the wireless medium. On open or WPA2-PSK shared routers, anyone on the same broadcast domain can sniff unencrypted transfers; LocalSend, KDE Connect, and PairDrop all enforce TLS/DTLS encryption in transit.</li>
  <li><strong>Disable Auto-Accept on Untrusted SSIDs:</strong> LocalSend's <em>Quick Save from Favorites</em> mode lets you whitelist only specific paired device fingerprints rather than enabling blanket auto-save for every peer on the subnet.</li>
</ul>

<h2>Special Workflows: Headless Linux Servers, Steam Deck &amp; Syncthing</h2>
<p>What if one endpoint is a headless terminal, a Steam Deck in Gaming Mode, or a Raspberry Pi without a GUI? LocalSend ships an official CLI mode and lightweight Linux Flatpak/AppImage packages, while KDE Connect exposes <code>kdeconnect-cli --share file.zip -d DEVICE_ID</code> for scripted drops straight from bash pipelines. For multi-gigabyte folder trees that need continuous two-way reconciliation (such as Obsidian vaults or camera roll archives) rather than ad-hoc one-time drops, step up to <a href="/apps/best-open-source-cloud-sync-apps-android-syncthing-nextcloud">Syncthing's peer-to-peer block-level sync</a> instead of manually pushing folders every evening.</p>

<h2>Which Tool Belongs in Your Daily Stack?</h2>
<p>Keep <strong>LocalSend</strong> installed on every phone, tablet, and laptop you own for frictionless, one-tap photo, APK, and folder drops across Android, iOS, Windows, macOS, and Linux. Add <strong>KDE Connect</strong> if you use Android alongside Windows or Linux and want always-on clipboard sharing, SMS notifications, and remote media controls. Bookmark <strong>PairDrop</strong> as your zero-install escape hatch whenever you sit down at a guest computer or locked-down terminal where installing native binaries is off-limits.</p>

<h2>Battery Impact &amp; Background Daemon Checklist</h2>
<p>Unlike cloud drive clients that constantly watch filesystem journals and re-upload temporary cache edits, well-configured LAN transfer apps draw negligible battery when idle—provided you avoid a couple of common misconfigurations:</p>
<ul>
  <li><strong>Close LocalSend Server Mode When Unused on Battery:</strong> LocalSend only listens on port 53317 while open or minimized to tray. Leaving its Android foreground receiver active all day on unstable public Wi-Fi wakes the Wi-Fi radio periodically; close the app once your drop finishes.</li>
  <li><strong>Exempt KDE Connect from Aggressive OEM Sleep Only on Trusted SSIDs:</strong> On Samsung One UI or Pixel Android, KDE Connect maintains a lightweight persistent socket when paired with your workstation. Restricting it on cellular networks while allowing unrestricted background execution on home Wi-Fi keeps clipboard sync instant without hurting standby drain.</li>
  <li><strong>Prefer Direct USB-C Tethering for 50 GB+ Backups:</strong> When migrating an entire 80 GB DCIM archive or Steam folder, even Wi-Fi 6 hits thermal throttling on mobile radios. Switch to USB-C 3.2 Gen 2 or RNDIS USB tethering—LocalSend and KDE Connect automatically bind to the wired USB network interface at multi-gigabit speeds with zero wireless packet loss.</li>
</ul>
"""
    },
    {
        "id": 385,
        "slug": "best-screen-recorder-apps-android-internal-audio-no-watermark",
        "title": "Best Free Screen Recorder Apps for Android with Internal Audio & Zero Watermarks (2026)",
        "metaTitle": "Best Android Screen Recorders: Internal Audio & No Watermark (2026)",
        "metaDescription": "Capture crisp 60fps gameplay and app demos with clean internal audio and zero watermarks. Compare built-in Android recorders, ScreenCam, Kimcy929, and scrcpy PC capture.",
        "metaKeywords": "best screen recorder android no watermark, android screen recorder internal audio, screencam f-droid, scrcpy record android screen audio, media projection audio playback capture",
        "excerpt": "Most Play Store screen recorders bury 1080p capture behind watermarks, ad overlays, and sketchy analytics SDKs. Learn how Android's AudioPlaybackCapture API works—and compare the cleanest built-in, open-source, and zero-overhead USB capture tools.",
        "description": "Technical guide to watermark-free Android screen recording with internal audio in 2026, covering MediaProjection permissions, DRM FLAG_SECURE limits, ScreenCam, Kimcy929 Screen Recorder, and scrcpy.",
        "publishedAt": "2026-12-01T12:30:00.000Z",
        "updatedAt": "2026-12-01T12:30:00.000Z",
        "category": {"name": "Apps", "slug": "apps"},
        "tags": ["Android Apps", "Screen Recorder", "Open Source", "Audio", "scrcpy"],
        "author": {"name": "Deepak Singh", "slug": "deepak-singh"},
        "altImage": "Android screen recording architecture showing MediaProjection, AudioPlaybackCapture, and hardware MediaCodec",
        "svg_badge": "SCREEN RECORD 2026",
        "svg_title_1": "Android Screen Capture",
        "svg_title_2": "Internal Audio & Zero Watermark",
        "svg_sub_1": "Capture crisp 60fps gameplay and tutorials without ad-ware overlays",
        "svg_sub_2": "using MediaProjection, F-Droid ScreenCam, and lossless scrcpy streams.",
        "svg_cards": [
            {
                "title": "OEM Built-In",
                "sub": "AOSP / OneUI / Pixel",
                "b1": "System privileged audio hook",
                "b2": "Zero extra APK bloat",
                "b3": "Works on Android 11–16",
            },
            {
                "title": "ScreenCam",
                "sub": "F-Droid Open Source",
                "b1": "Zero ads or trackers",
                "b2": "No internet permission",
                "b3": "Custom bitrate & FPS tuning",
            },
            {
                "title": "scrcpy (PC)",
                "sub": "Zero Phone Overhead",
                "b1": "H.265 + Opus audio over USB",
                "b2": "Records straight to PC SSD",
                "b3": "Eliminates phone throttling",
            },
        ],
        "diagram_title": "Android Screen & Internal Audio Capture Architecture",
        "diagram_subtitle": "How Android 10+ isolates SurfaceFlinger video buffers and AudioPlaybackCapture streams",
        "diagram_steps": [
            {
                "title": "SurfaceFlinger",
                "line1": "MediaProjection mirrors",
                "line2": "display to VirtualDisplay",
                "metric": "60-120fps Hardware",
            },
            {
                "title": "Audio Playback Hook",
                "line1": "AudioPlaybackCapture grabs",
                "line2": "USAGE_MEDIA & GAME PCM",
                "metric": "Android 10+ Policy",
            },
            {
                "title": "MediaCodec Encode",
                "line1": "Hardware DSP encodes H.264",
                "line2": "or HEVC + AAC/Opus audio",
                "metric": "12-24 Mbps Target",
            },
            {
                "title": "MP4 / MKV Muxer",
                "line1": "Synchronizes PTS timestamps",
                "line2": "to UFS storage or ADB pipe",
                "metric": "Zero Watermark File",
            },
        ],
        "diagram_takeaway": "Silent internal audio is usually an app manifest policy, not a screen recorder bug.",
        "faq": [
            {
                "title": "Why does internal audio go silent when recording certain games or streaming apps?",
                "description": "Starting in Android 10, apps can opt out of AudioPlaybackCapture by setting android:allowAudioPlaybackCapture=\"false\" in their manifest. Apps like Spotify, Netflix, and some competitive games set this flag (alongside FLAG_SECURE for video), forcing third-party recorders to record silence."
            },
            {
                "title": "Do I need a third-party screen recorder if my phone already has one in Quick Settings?",
                "description": "For 80% of users, no. Built-in recorders on Google Pixel, Samsung One UI, OnePlus OxygenOS, and Xiaomi HyperOS hold system-level CAPTURE_AUDIO_OUTPUT privileges, require zero extra storage permissions, and output clean watermark-free MP4 files."
            },
            {
                "title": "How do I record heavy mobile games at 60fps without frame drops or overheating?",
                "description": "Plug your phone into a Windows, Mac, or Linux computer and run scrcpy over ADB. Because scrcpy pipes the hardware encoder directly over USB to your PC's NVMe drive, your phone skips disk write I/O and local audio muxing overhead."
            },
            {
                "title": "Which open-source Android screen recorder has zero internet permission?",
                "description": "ScreenCam (available on F-Droid) is completely open source, free of watermarks, and lacks the android.permission.INTERNET permission entirely, making network telemetry impossible."
            }
        ],
        "html": """
<p>Search "free screen recorder" on Google Play and you immediately walk into a minefield of clones wrapped in intrusive interstitial ads, persistent floating bubbles, fake "RAM booster" upsells, and corner watermarks that only vanish after a weekly subscription. Worse, many of these utilities demand broad storage and accessibility permissions while streaming usage analytics to ad networks.</p>

<p>The irony is that Android already ships hardware-accelerated screen and internal audio capture APIs directly inside the operating system. Once you understand how Android's <strong>MediaProjection</strong> and <strong>AudioPlaybackCapture</strong> frameworks work—and when a desktop-tethered tool like <code>scrcpy</code> beats every on-device app—you can capture razor-sharp 60fps footage with clean internal stereo audio and zero watermarks.</p>

<figure class="my-6"><img src="/posts/best-screen-recorder-apps-android-internal-audio-no-watermark-diagram.svg" alt="Android MediaProjection and AudioPlaybackCapture pipeline feeding hardware MediaCodec encoder" width="1200" height="460" /><figcaption>How Android captures screen frames via VirtualDisplay and internal PCM audio before hardware H.264/HEVC encoding.</figcaption></figure>

<h2>Why Internal Audio Fails in Some Apps (And Why Root Isn't Usually Needed)</h2>
<p>Before Android 10, third-party apps could not capture internal system audio without root access because Android lacked a public loopback API; recorders literally had to listen through your phone's speaker using the microphone. Android 10 introduced <code>AudioPlaybackCaptureConfiguration</code>, allowing any recorder granted <code>MediaProjection</code> consent to capture internal audio streams tagged as <code>USAGE_MEDIA</code>, <code>USAGE_GAME</code>, or <code>USAGE_UNKNOWN</code>.</p>

<p>However, Android enforces two strict privacy guardrails at the OS level:</p>
<ul>
  <li><strong>Opt-Out Manifest Flag:</strong> Any app developer targeting Android 10+ can add <code>android:allowAudioPlaybackCapture="false"</code> to their app manifest. Banking apps, voice-call apps, Spotify, and DRM streaming platforms routinely enable this flag—causing third-party screen recorders to produce completely silent video for those apps.</li>
  <li><strong>Video <code>FLAG_SECURE</code>:</strong> Apps displaying DRM video (Netflix, Prime Video) or sensitive OTP/wallet screens mark their window surface secure, which turns the captured <code>VirtualDisplay</code> frames solid black regardless of which Play Store recorder you install.</li>
</ul>

<h2>1. Built-In System Screen Recorders (Pixel, Samsung One UI, OxygenOS)</h2>
<p>Before installing anything new, check your Quick Settings tiles by swiping down twice from the status bar and tapping the edit pencil icon. Every major Android 11–16 build now ships a native system recorder with zero watermarks:</p>
<ul>
  <li><strong>Google Pixel / Stock AOSP:</strong> Offers <em>Device audio</em>, <em>Microphone</em>, or <em>Device audio and microphone</em> simultaneously, plus <em>Single app</em> capture mode (introduced in Android 14/15) so incoming WhatsApp notifications never photobomb your recording.</li>
  <li><strong>Samsung One UI:</strong> Lets you set video resolution up to 1080p, toggle selfie cam picture-in-picture, and choose <em>Media sounds</em> vs <em>Media sounds and mic</em>. Because Samsung's recorder carries system-signature privileges, it captures audio cleanly in certain games that block third-party Play Store recorders.</li>
  <li><strong>Xiaomi HyperOS / OnePlus OxygenOS:</strong> Expose fine-grained frame rate locks (up to 60fps or 90fps) and bitrate sliders directly inside the floating pill settings.</li>
</ul>

<p>The main limitation of OEM built-in recorders is minimal codec tuning—most lock you into 8-bit H.264 with variable frame rate (VFR), which can cause audio drift when imported into desktop editors like DaVinci Resolve or Premiere Pro.</p>

<h2>2. ScreenCam (F-Droid): The Cleanest Open-Source On-Device Recorder</h2>
<p>If your custom ROM or stripped-down Android device lacks a native recorder—or if you want exact control over video bitrate, audio sample rate, and filename templates without ads—install <strong>ScreenCam</strong> (GPLv3) from F-Droid. (For safer sideloading practices, see our roundup of <a href="/apps/best-open-source-android-apps-f-droid">essential open-source apps on F-Droid</a>.)</p>

<ul>
  <li><strong>Zero Network Permissions:</strong> ScreenCam contains no analytics SDKs, no ad frameworks, and does not even request internet access in its Android manifest.</li>
  <li><strong>Granular Encoder Settings:</strong> Manually select 1080p or native display resolution, target frame rates (30/60fps), video bitrates from 4 Mbps to 24 Mbps, and H.264 vs HEVC encoding.</li>
  <li><strong>Pause/Resume via Notification:</strong> Clean persistent controls allow pausing mid-tutorial without stitching multiple clips together afterward.</li>
</ul>

<h2>3. Kimcy929 Screen Recorder (No Ads): Minimalist Power Features</h2>
<p>Among Play Store utilities that avoid predatory subscription traps, <strong>Screen Recorder - No Ads</strong> by developer <em>Kimcy929</em> stands out as a lightweight, watermark-free workhorse. Unlike ScreenCam, it includes built-in conveniences designed specifically for mobile tutorial creators:</p>
<ul>
  <li><strong>Magic Button Mode:</strong> Hides the floating overlay completely and maps invisible tap/long-press gestures in a chosen corner to start, pause, or stop capture.</li>
  <li><strong>Internal Audio + Mic + Facecam:</strong> Supports Android 10+ internal audio mixing alongside a resizable front-camera overlay, basic post-recording trimming, and GIF export.</li>
  <li><strong>Custom Encoder &amp; Orientation Lock:</strong> Prevents annoying aspect-ratio flips when switching between portrait menus and landscape games.</li>
</ul>

<h2>4. scrcpy (Windows / macOS / Linux): Zero-Lag Pro Capture Over USB</h2>
<p>If you record long mobile gaming sessions, software walkthroughs, or UI animations, recording directly on the phone forces your SoC to play the game, run the compositor, encode 1080p60 video, and write heavily to UFS flash simultaneously—triggering thermal throttling within 10 minutes. Review our guide on <a href="/how-to/fix-android-phone-overheating-while-charging-gaming">stopping phone overheating while gaming</a> to see why thermal headroom matters.</p>

<p><strong>scrcpy</strong> (Apache 2.0, developed by Genymobile) solves this completely by streaming the phone's hardware encoder output over USB (or Wi-Fi ADB) straight to your computer's SSD with <strong>audio forwarding built in</strong> (Android 11+):</p>

<pre><code>scrcpy --video-codec=h265 --video-bit-rate=16M --max-fps=60 --audio-codec=opus --record=gameplay_demo.mkv</code></pre>

<ul>
  <li><strong>Matroska (<code>.mkv</code>) Crash Safety:</strong> Recording to <code>.mkv</code> instead of <code>.mp4</code> ensures that if your USB cable disconnects mid-session, the video written up to that second remains completely playable rather than corrupting the MP4 MOOV atom.</li>
  <li><strong>No On-Screen Floating Icons:</strong> Your PC handles the start/stop controls and storage, leaving the phone screen 100% uncluttered.</li>
  <li><strong>Higher Codec Efficiency:</strong> Selecting <code>h265</code> cuts file size nearly in half at the same visual sharpness compared to H.264—check our technical comparison of <a href="/tech/av1-vs-hevc-h265-vs-vvc-video-codec-compression-hardware-decode">HEVC vs AV1 hardware video codecs</a> for playback compatibility details.</li>
</ul>

<h2>Comparison Table: Best Watermark-Free Android Recorders</h2>
<table>
  <thead>
    <tr>
      <th>Recorder</th>
      <th>Watermark / Ads</th>
      <th>Internal Audio</th>
      <th>Max Codec &amp; Control</th>
      <th>Best For</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>OEM Built-In Recorder</strong></td>
      <td>None / None</td>
      <td>Yes (System privileged)</td>
      <td>H.264, basic quality presets</td>
      <td>Quick app demos &amp; single-app privacy</td>
    </tr>
    <tr>
      <td><strong>ScreenCam (F-Droid)</strong></td>
      <td>None / None (FOSS)</td>
      <td>Yes (Android 10+ API)</td>
      <td>H.264/HEVC, custom bitrate &amp; FPS</td>
      <td>Strict offline privacy &amp; custom ROMs</td>
    </tr>
    <tr>
      <td><strong>Kimcy929 Screen Recorder</strong></td>
      <td>None / None</td>
      <td>Yes (Android 10+ API)</td>
      <td>H.264, trim tool, Magic Button</td>
      <td>Tutorials with facecam &amp; quick edits</td>
    </tr>
    <tr>
      <td><strong>scrcpy (PC Tethered)</strong></td>
      <td>None / None (FOSS)</td>
      <td>Yes (Android 11+ Opus/AAC)</td>
      <td>H.264/H.265/AV1, 20+ Mbps to PC</td>
      <td>60fps gaming &amp; long tutorials</td>
    </tr>
  </tbody>
</table>

<h2>Recommended Settings for Crisp Text vs. Fast-Motion Gameplay</h2>
<p>Setting a blind "maximum" bitrate bloats file sizes unnecessarily while low bitrates turn UI text blurry. Use these two tested profiles:</p>
<ol>
  <li><strong>App Tutorials &amp; UI Walkthroughs:</strong> Set resolution to 1080p (or native width), <strong>30 fps</strong>, and <strong>8–10 Mbps</strong> H.264. UI screens contain mostly static pixels that compress cleanly; 30fps cuts encoder heat in half. If you want to narrate afterward with studio clarity, record clean voiceover separately using one of the <a href="/apps/best-audio-editor-voice-recorder-apps-android-lossless">best lossless voice recorder apps for Android</a>.</li>
  <li><strong>Fast-Motion 3D Gaming:</strong> Lock <strong>60 fps</strong>, bump bitrate to <strong>16–24 Mbps</strong> (or 14 Mbps HEVC), and disable battery-saver frame limiters. Whenever possible, capture via <code>scrcpy</code> to preserve peak GPU clocks on your phone.</li>
</ol>

<h2>Fixing Variable Frame Rate (VFR) Audio Drift in Video Editors</h2>
<p>Even with a watermark-free recorder, Android screen captures frequently exhibit a subtle editing headache: audio gradually slipping out of sync with video inside DaVinci Resolve, Kdenlive, or Premiere Pro. That happens because Android's <code>SurfaceFlinger</code> only emits a new frame when pixels change—so a static screen drops to 2 fps while scrolling jumps to 60 fps, producing a <strong>Variable Frame Rate (VFR)</strong> MP4 container.</p>

<p>Before dropping mobile captures onto an editing timeline, transcode or remux to Constant Frame Rate (CFR) using FFmpeg in one line:</p>
<pre><code>ffmpeg -i screen_capture.mp4 -vf "fps=60" -c:v libx264 -crf 16 -preset fast -c:a aac -b:a 192k fixed_cfr.mp4</code></pre>
<p>This guarantees frame-accurate cuts and prevents voiceover desync over 20-minute tutorials.</p>

<h2>Dual-Audio Mixing: Balancing Game Sound &amp; Commentary</h2>
<p>Android's <code>AudioPlaybackCapture</code> captures system media at whatever volume your phone is playing—if you turn down your phone speaker because a game is too loud, your recorded internal track drops with it on some OEM builds, or clips horribly if boosted. Worse, mixing microphone speech directly into a single stereo track leaves you unable to duck background music in post-production.</p>
<ul>
  <li><strong>Keep Media Volume at 70–80%:</strong> Use wired USB-C headphones or Bluetooth buds in monitor mode so internal game sound does not bleed back into your phone's bottom microphone.</li>
  <li><strong>Record Voiceover on a Second Channel:</strong> For serious tutorials, capture internal-only audio inside ScreenCam or <code>scrcpy</code> while recording your voice into a lapel mic or secondary phone, then align via a quick hand-clap sync spike at the start of the clip.</li>
  <li><strong>Handle Bluetooth Call Audio Quirks:</strong> Remember that opening Discord or an in-game voice lobby switches Bluetooth headsets into low-bandwidth HFP/SCO profile, degrading internal audio to 16 kHz mono. Plug in wired earphones whenever capturing multiplayer comms cleanly.</li>
</ul>

<h2>Privacy Hygiene Before Publishing Screen Captures</h2>
<p>Screen recordings routinely leak far more than intended: incoming OTP SMS banners, personal email addresses in app switchers, clipboard paste previews, or saved Wi-Fi names. Before tapping Record on any Android device, enable <strong>Do Not Disturb (DND)</strong>, turn off Android's <em>Show touches</em> or sensitive notification previews on the lock screen, and use Android 14/15's <strong>Single App recording</strong> mode whenever available so accidentally swiping home renders a blank privacy curtain instead of exposing your home screen widgets.</p>

<h2>Storage Write Speeds &amp; 4 GB File-Split Traps</h2>
<p>Older Android recorders imposed a rigid 4 GB file limit inherited from 32-bit FAT32/EXT4 media muxer counters—causing long 1080p60 recordings to silently split or crash right at the 25-minute mark. Modern Android 11+ MediaMuxer builds support 64-bit MP4 offsets, yet budget phones with slower <strong>eMMC 5.1</strong> flash storage still drop frames during sustained 20 Mbps writes alongside game asset loading.</p>
<ul>
  <li><strong>Check Internal Free Space Headroom:</strong> Keep at least 10 GB free on UFS storage; TLC NAND write caches shrink sharply past 85% drive fullness, causing sudden 2-second stutters in your recorded video.</li>
  <li><strong>Wireless ADB <code>scrcpy</code> When Cable-Free Matters:</strong> Run <code>adb tcpip 5555</code> or pair via Android Developer Options' <em>Wireless debugging</em>, then launch <code>scrcpy --record=session.mkv</code> over 5 GHz Wi-Fi. Your phone stays untethered in your hands while your PC handles storage and zero-watermark muxing.</li>
</ul>
"""
    },
    {
        "id": 386,
        "slug": "best-open-source-pdf-annotation-editor-apps-pc-mobile",
        "title": "Best Free & Open-Source PDF Editors and Annotators Without Adobe Subscriptions (2026)",
        "metaTitle": "Best Free & Open-Source PDF Editors Without Adobe Subscriptions (2026)",
        "metaDescription": "Ditch $20/month Acrobat subscriptions and sketchy web PDF sites. Compare Stirling-PDF, Xournal++, Okular, LibreOffice Draw, and PDFgear for editing, signing, and true redaction.",
        "metaKeywords": "best open source pdf editor, stirling pdf self hosted, xournal++ pdf annotation, okular digital signature, free adobe acrobat alternative offline",
        "excerpt": "Paying monthly fees just to merge pages, highlight textbooks, sign contracts, or redact sensitive numbers is unnecessary—and uploading private PDFs to random web converters is a security risk. Here are the best offline and open-source PDF editors across PC and mobile.",
        "description": "Technical guide to the best free and open-source PDF editors, annotators, and manipulation tools in 2026, covering Stirling-PDF, Xournal++, Okular, PDF Arranger, LibreOffice Draw, and Saber.",
        "publishedAt": "2026-12-01T13:15:00.000Z",
        "updatedAt": "2026-12-01T13:15:00.000Z",
        "category": {"name": "Apps", "slug": "apps"},
        "tags": ["PDF Editor", "Open Source", "Productivity", "Privacy", "Stirling-PDF"],
        "author": {"name": "Aditya Yogi", "slug": "aditya-yogi"},
        "altImage": "Workflow diagram comparing open-source PDF editing pipelines for annotation, vector edits, and true redaction",
        "svg_badge": "PDF EDITORS 2026",
        "svg_title_1": "Adobe-Free PDF Tools",
        "svg_title_2": "Open-Source Edit & Annotate",
        "svg_sub_1": "Merge, annotate, sign, OCR, and securely redact PDFs locally on PC",
        "svg_sub_2": "and mobile without cloud uploads or recurring Acrobat subscriptions.",
        "svg_cards": [
            {
                "title": "Stirling-PDF",
                "sub": "Local Web Toolkit",
                "b1": "50+ merge, split & OCR ops",
                "b2": "Docker / desktop local app",
                "b3": "True text-stripping redaction",
            },
            {
                "title": "Xournal++",
                "sub": "Stylus & Ink Pro",
                "b1": "Pressure-sensitive Wacom ink",
                "b2": "LaTeX math & vector export",
                "b3": "Zero lag on huge textbooks",
            },
            {
                "title": "Okular / Draw",
                "sub": "Sign & Layout Edits",
                "b1": "PKCS#12 crypto signatures",
                "b2": "XFDF standard annotations",
                "b3": "Direct object editing in Draw",
            },
        ],
        "diagram_title": "PDF Workflow Routing: Pick the Right Engine per Task",
        "diagram_subtitle": "PDF is a fixed vector layout format—different edits require specialized open-source engines",
        "diagram_steps": [
            {
                "title": "Page Operations",
                "line1": "Merge, split, compress, or",
                "line2": "strip PDF permissions",
                "metric": "Stirling-PDF / QPDF",
            },
            {
                "title": "Ink & Markup",
                "line1": "Stylus handwriting, shapes,",
                "line2": "and LaTeX margin notes",
                "metric": "Xournal++ / Saber",
            },
            {
                "title": "Crypto Signatures",
                "line1": "PKCS#12 certificate sign",
                "line2": "and XFDF form filling",
                "metric": "Okular (Poppler)",
            },
            {
                "title": "True Redaction",
                "line1": "Burn masked regions or",
                "line2": "delete underlying glyphs",
                "metric": "Zero Hidden Text Leaks",
            },
        ],
        "diagram_takeaway": "Drawing a black box over text does not redact a PDF—always strip or rasterize masked regions.",
        "faq": [
            {
                "title": "Why is true text editing in PDFs harder than editing a Word document?",
                "description": "PDF is a print-ready vector page description format, not a reflowable document format. Characters are positioned at exact X/Y coordinates. Tools like LibreOffice Draw or PDFgear reconstruct text boxes approximately, which works well for fixing typos or prices, whereas heavy layout rewrites belong in the original DOCX or Markdown source."
            },
            {
                "title": "Is drawing a black rectangle over text in a PDF safe for redacting sensitive data?",
                "description": "No! Placing a black shape annotation over an account number or Aadhaar ID only hides it visually—anyone can still select, copy-paste, or search the underlying text stream. Always use a true redaction tool like Stirling-PDF's manual redact/auto-redact or rasterize the page cleanly."
            },
            {
                "title": "Does Stirling-PDF work completely offline without Docker?",
                "description": "Yes. While Stirling-PDF became famous as a self-hosted Docker container, the project now ships native desktop installers for Windows and macOS that run the local server transparently inside an embedded browser window with zero external uploads."
            },
            {
                "title": "What is the best completely free PDF annotator for Android tablets with a stylus?",
                "description": "Saber (open source, available on F-Droid and Play Store) and Xournal++ Mobile / MJ PDF provide clean, distraction-free PDF annotation without Adobe account prompts or cloud sync lock-in."
            }
        ],
        "html": """
<p>Adobe Acrobat Pro costs upwards of $20 per month simply to rearrange PDF pages, fill non-interactive forms, sign a contract, or black out an account number. When users refuse to pay that subscription tax, they usually fall into an even worse trap: dragging sensitive tax returns, offer letters, or legal NDAs onto ad-supported "iLovePDF" style web tools that process documents on remote servers.</p>

<p>The reason no single free tool replicates 100% of Acrobat's toolbar in one lightweight binary is architectural: a PDF is not a word-processing file. Under the hood, a PDF is a stack of fixed-coordinate vector drawing commands, embedded font subsets, and optional form/annotation streams. Splitting your workflow across specialized <strong>free and open-source tools</strong>—each engineered for one part of the PDF specification—gives you faster performance, stronger privacy, and zero subscription lock-in.</p>

<figure class="my-6"><img src="/posts/best-open-source-pdf-annotation-editor-apps-pc-mobile-diagram.svg" alt="Decision diagram showing open-source PDF tools mapped to page operations, stylus markup, signing, and redaction" width="1200" height="460" /><figcaption>Matching open-source PDF engines to the four distinct PDF tasks: page structure, stylus markup, digital signing, and secure redaction.</figcaption></figure>

<h2>1. Stirling-PDF: The Local Swiss-Army Knife (Desktop &amp; Self-Hosted)</h2>
<p><strong>Stirling-PDF</strong> (GPLv3) is the closest open-source replacement for the entire Acrobat utility suite. Originally built as a Docker container backed by Java, Apache PDFBox, LibreOffice, and Tesseract, it now also ships standalone desktop apps for Windows and macOS so non-technical users get a native offline experience with zero terminal setup.</p>

<h3>Standout Capabilities Running 100% Locally</h3>
<ul>
  <li><strong>50+ Document Operations:</strong> Split by chapter or page count, merge drag-and-drop batches, compress bloated 80 MB scans down to 3 MB, rotate individual pages, and convert Office files or HTML to PDF locally.</li>
  <li><strong>Built-In Offline OCR:</strong> Calls Tesseract/OCRmyPDF internally to add searchable text layers to image-only scans—see our dedicated guide to <a href="/apps/best-offline-ocr-text-extraction-apps-android-windows-privacy">offline OCR text extraction apps</a> for language-pack tuning.</li>
  <li><strong>Automated &amp; Manual Redaction:</strong> Unlike basic viewers that merely paint a black box over text, Stirling-PDF supports regex-based auto-redaction (for SSNs, phone numbers, or email patterns) and cleanly removes underlying text objects or flattens sensitive regions so deleted strings cannot be recovered with Ctrl+F.</li>
  <li><strong>Zero Telemetry Mode:</strong> Running the local executable or a home Docker container guarantees your confidential contracts never leave localhost.</li>
</ul>

<h2>2. Xournal++: Best Open-Source PDF Annotator for Stylus &amp; Notes</h2>
<p>If your daily workflow involves marking up academic papers, grading student assignments, or annotating 800-page engineering textbooks with a Wacom tablet, Surface Pen, or ThinkPad stylus, <strong>Xournal++</strong> (GPLv2, C++/GTK) is unmatched. Available on Windows, macOS, and Linux, it renders massive PDFs smoothly without bloating RAM.</p>

<ul>
  <li><strong>True Vector Ink Overlay:</strong> Pen strokes, highlighter passes, and geometric shapes sit in an editable <code>.xopp</code> layer above the immutable PDF background. When you finish, export as a clean vector PDF where every handwritten note remains razor-sharp at 400% zoom.</li>
  <li><strong>Pressure Sensitivity &amp; Palm Rejection:</strong> Native Windows Ink and Linux XInput2 support delivers zero-lag calligraphy, stroke stabilization, and one-button stylus eraser switching.</li>
  <li><strong>Inline LaTeX Equation Editor:</strong> Type LaTeX expressions directly into margin callouts and render them as crisp vector equations right beside textbook diagrams.</li>
</ul>

<h2>3. Okular &amp; PDF Arranger: Cryptographic Signing &amp; Fast Reordering</h2>
<p>For reviewing contracts, filling AcroForms, and applying verifiable digital signatures, KDE's <strong>Okular</strong> (GPLv2, built on the Poppler rendering engine) runs natively on Linux and Windows (via the Microsoft Store or Winget). Unlike browser PDF viewers that break complex tax forms or strip form scripts, Okular preserves standard XFDF annotations and lets you cryptographically sign PDFs using local <strong>PKCS#12 (<code>.p12</code> / <code>.pfx</code>)</strong> certificates or hardware smartcards.</p>

<p>When you only need to delete blank pages, reorder slides, or crop wide margins before printing, installing a 500 MB suite is overkill. <strong>PDF Arranger</strong> (GPLv3, Python/pikepdf wrapper over <code>QPDF</code>) opens instantaneously, displays crisp page thumbnails, lets you drag pages across multiple files, and saves the new PDF losslessly without re-compressing embedded images.</p>

<h2>4. LibreOffice Draw &amp; PDFgear: Direct Text &amp; Typo Edits</h2>
<p>What if you lost the original Word file and desperately need to fix a typo, swap a logo, or update an invoice date inside an existing PDF?</p>
<ul>
  <li><strong>LibreOffice Draw (MPL-2.0, 100% Open Source):</strong> Opening a PDF in LibreOffice Draw converts every text line and vector path into editable objects. It excels at surgical edits—fixing a misspelled name, deleting a watermark graphic, or shifting table columns—provided the exact font (or a close metric match) is installed on your machine.</li>
  <li><strong>PDFgear (Freeware, Closed Source):</strong> If LibreOffice Draw scrambles a complex magazine layout during import, PDFgear offers impressive Adobe-style inline paragraph reflowing and form creation completely free of watermarks on Windows, macOS, and iOS. Because PDFgear is proprietary freeware rather than open source, block its network access in your firewall or verify its offline toggle when editing confidential contracts.</li>
</ul>

<h2>5. Best Mobile PDF Annotators (Android &amp; iOS)</h2>
<p>On mobile devices, avoid bloated "all-in-one" scanners that inject promotional cover pages. Pair a dedicated local reader/annotator with clean offline utilities:</p>
<ul>
  <li><strong>Saber (Android / iOS / Linux, GPLv3):</strong> Built specifically for handwritten tablet notes and PDF markup, Saber supports dark-mode paper inversion (turning blinding white textbook PDFs into eye-friendly dark backgrounds without ruining ink colors) and optional end-to-end encrypted sync.</li>
  <li><strong>KOReader (Android / E-Ink, AGPLv3):</strong> The gold standard for reading dense two-column academic PDFs on smaller screens thanks to intelligent panel-zoom reflow and margin cropping—explored further in our <a href="/apps/best-e-book-comic-reader-apps-android-koreader-mihon">KOReader and mobile reader guide</a>.</li>
  <li><strong>MJ PDF (Android, GPLv3):</strong> A fast, zero-telemetry open-source PDF viewer built on Pdfium with smooth pinch-zoom and zero network permissions, complementing our roundup of <a href="/apps/best-pdf-reader-and-scanner-apps-android-no-watermark">watermark-free Android PDF scanners</a>.</li>
</ul>

<h2>Comparison Matrix: Open-Source &amp; Free PDF Editors</h2>
<table>
  <thead>
    <tr>
      <th>App</th>
      <th>Primary Strength</th>
      <th>License</th>
      <th>Platforms</th>
      <th>Safe Redaction?</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Stirling-PDF</strong></td>
      <td>Merge, split, compress, OCR, redact</td>
      <td>GPLv3 (FOSS)</td>
      <td>Win, Mac, Linux, Docker</td>
      <td>Yes (strips text objects)</td>
    </tr>
    <tr>
      <td><strong>Xournal++</strong></td>
      <td>Stylus annotation, diagrams, LaTeX</td>
      <td>GPLv2 (FOSS)</td>
      <td>Win, Mac, Linux</td>
      <td>No (visual overlay only)</td>
    </tr>
    <tr>
      <td><strong>Okular</strong></td>
      <td>Reviewing, forms, PKCS#12 signing</td>
      <td>GPLv2 (FOSS)</td>
      <td>Linux, Win, macOS</td>
      <td>No</td>
    </tr>
    <tr>
      <td><strong>PDF Arranger</strong></td>
      <td>Fast visual page sorting &amp; cropping</td>
      <td>GPLv3 (FOSS)</td>
      <td>Win, Linux, macOS</td>
      <td>N/A (page-level deletion)</td>
    </tr>
    <tr>
      <td><strong>LibreOffice Draw</strong></td>
      <td>Direct text typo &amp; vector edits</td>
      <td>MPL-2.0 (FOSS)</td>
      <td>Win, Mac, Linux</td>
      <td>Yes if text box deleted</td>
    </tr>
    <tr>
      <td><strong>Saber</strong></td>
      <td>Tablet stylus PDF markup &amp; dark mode</td>
      <td>GPLv3 (FOSS)</td>
      <td>Android, iOS, Desktop</td>
      <td>No</td>
    </tr>
  </tbody>
</table>

<h2>Critical Security Warning: Never "Redact" with Highlighters or Shapes</h2>
<p>Every year, journalists and court clerks accidentally leak classified names and bank numbers because they drew a black rectangle over sensitive lines in Preview, Xournal++, or Word and hit Save. In PDF syntax, annotations and shapes sit in a separate drawing layer <em>on top</em> of the original character stream. Anyone opening the file can simply drag their cursor across the black bar, copy, and paste the hidden string into Notepad.</p>

<p>To redact safely: use <strong>Stirling-PDF's Redact tool</strong>, delete the actual text frame in LibreOffice Draw, or export the masked pages to high-DPI PNG images and re-pack them into a fresh PDF (taking care to scrub document properties too—just as you would run photos through <a href="/apps/best-metadata-exif-scrubber-apps-strip-photo-location-android-ios">metadata scrubber apps</a> before publishing). Finally, verify your finished file by pressing <code>Ctrl+F</code> and searching for the redacted word—if zero matches return and cursor selection skips the blacked-out zone, your redaction held.</p>

<h2>Command-Line Powerhouse: QPDF for Lossless Decryption &amp; Page Surgery</h2>
<p>Beyond GUI suites, installing <strong>QPDF</strong> (Apache-2.0) gives you instant, scriptable control over thousands of PDFs without touching heavy graphical editors. QPDF parses the structural cross-reference table of a PDF rather than re-rasterizing pages, so fonts, vector graphics, and hyperlinks stay 100% lossless:</p>
<pre><code># Extract pages 1-5 and 12 from a huge report into a clean new PDF
qpdf textbook.pdf --pages . 1-5,12 -- summary_extract.pdf

# Strip owner "copy/print restriction" flags cleanly when you own the file
qpdf --decrypt locked_statement.pdf unlocked_statement.pdf</code></pre>
<p>Notice that "owner password" restrictions in bank statements or utility bills (which disable printing or copying while letting anyone open the file) are merely advisory metadata flags respected by compliant viewers—<code>qpdf --decrypt</code> removes them instantly when no user open-password is required.</p>

<h2>Scrubbing Hidden PDF Author &amp; Software Metadata</h2>
<p>Even after redacting text inside a PDF, the document info dictionary and embedded XMP XML stream often preserve your Windows username, company name, software version, and creation timestamps. Before sending resumes, whistleblower documents, or anonymized reports externally, inspect and wipe metadata with <code>exiftool</code> or Stirling-PDF's <em>Metadata</em> cleaner:</p>
<pre><code>exiftool -all:all= clean_report.pdf
qpdf --linearize clean_report.pdf final_report.pdf</code></pre>
<p>Running <code>qpdf --linearize</code> afterward physically rewrites the PDF object graph rather than leaving deleted metadata inside incremental revision tails—closing a classic forensic leak where older PDF properties remain recoverable inside raw file bytes.</p>

<h2>Recommended Open-Source PDF Stack by Role</h2>
<ul>
  <li><strong>Students &amp; Researchers:</strong> Pair <strong>Xournal++</strong> (desktop stylus markup) or <strong>Saber</strong> (tablet) with <strong>KOReader</strong> on mobile for dense two-column papers.</li>
  <li><strong>Office &amp; Legal Workflows:</strong> Install <strong>Stirling-PDF</strong> (local desktop or Docker) for merging, compression, OCR, and verified redaction alongside <strong>Okular</strong> for cryptographic PKCS#12 contract signing.</li>
  <li><strong>Writers &amp; Technical Authors:</strong> Author long-form documents in clean Markdown and export cleanly to PDF—see our comparison of <a href="/apps/best-markdown-writing-distraction-free-apps-typora-zettlr-ia-writer">distraction-free Markdown editors</a> so you rarely need to fight fixed PDF coordinates in the first place.</li>
</ul>

<h2>Batch Compression Without Turning Text Blurry</h2>
<p>One of the most common mistakes when shrinking oversized 50 MB PDFs for email or government portals is running blind JPEG rasterization, which turns crisp vector fonts into jagged pixels. Inside Stirling-PDF's <em>Compress PDF</em> module (or Ghostscript CLI), preserve vector text streams while downsampling only embedded raster photos to 150 DPI JPEG/JBIG2:</p>
<pre><code>gs -sDEVICE=pdfwrite -dCompatibilityLevel=1.5 -dPDFSETTINGS=/ebook -dNOPAUSE -dQUIET -dBATCH -sOutputFile=compressed.pdf oversized.pdf</code></pre>
<p>The <code>/ebook</code> preset compresses embedded bitmap images to 150 DPI while leaving vector fonts, hyperlinks, and CAD line drawings completely sharp—frequently cutting scan-heavy PDFs by 75% without hurting readability. For archival print masters that require lossless high-resolution photography, swap <code>/ebook</code> for <code>/printer</code> (300 DPI) and compare final file size before archiving or emailing.</p>
"""
    },
]

check_svg_limits(posts)
save_batch(posts, valid_new_routes=planned_routes)
