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
        "id": 777,
        "slug": "linkedin-phishing-fake-recruiter-malware-coding-test-repos-defense",
        "title": "LinkedIn Fake Recruiter Malware Defense: Malicious Coding Test Repos & Codec Traps",
        "metaTitle": "LinkedIn Fake Recruiter Malware: Coding Repo & Codec Defense",
        "metaDescription": "Defend against LinkedIn fake recruiter malware like trojanized GitHub npm preinstall repos, VS Code tasks.json payloads, and fake Zoom codec installers.",
        "metaKeywords": "linkedin fake recruiter malware, contagious interview npm preinstall, malicious vscode tasks.json, fake zoom audio codec malware, github coding test malware, developer opsec sandbox docker, lazarus linkedin phishing defense",
        "description": "LinkedIn fake recruiter campaigns such as Contagious Interview target software engineers, Web3 builders, and DevOps candidates using trojanized GitHub or Bitbucket coding tests. Attackers hide obfuscated payloads inside package.json preinstall hooks, webpack dev server scripts, and VS Code .vscode/tasks.json folderOpen triggers, or redirect candidates to spoofed video interview portals demanding fake Zoom or Google Meet webcam codec updates. Once executed, infostealers harvest Chrome session cookies, SSH private keys, AWS credentials, and browser wallet extensions. Learn how to inspect take-home repositories statically and isolate untrusted code inside disposable Windows Sandbox environments or rootless network-isolated Docker containers.",
        "excerpt": "Developers hunting for remote roles on LinkedIn face a surging wave of fake recruiter malware campaigns modeled after Lazarus Contagious Interview operations. Instead of sending obvious phishing attachments, threat actors conduct multi-stage interviews, share private GitHub or Bitbucket repositories containing trojanized npm preinstall hooks or auto-running VS Code tasks.json scripts, or claim your webcam failed on a spoofed video platform requiring a codec installer. Executing those binaries compromises browser session cookies, SSH keys, and cloud tokens in seconds. Audit untrusted coding assessments statically first, then execute them strictly inside disposable Windows Sandbox instances or network-isolated Docker containers.",
        "publishedAt": "2026-12-13T03:05:00.000Z",
        "updatedAt": "2026-12-13T03:05:00.000Z",
        "category": CATEGORY,
        "tags": ["LinkedIn Security", "Developer OPSEC", "Supply Chain Malware", "Windows Sandbox", "Docker Isolation", "Phishing Defense"],
        "author": ADITYA,
        "altImage": "Four-stage defensive workflow against LinkedIn fake recruiter malware covering static repository inspection, VS Code workspace trust, disposable sandbox execution, and credential isolation",
        "svg_badge": "DEVELOPER OPSEC",
        "svg_title_1": "LinkedIn Fake Recruiter",
        "svg_title_2": "Malware & Coding Test Defense",
        "svg_sub_1": "Spot trojanized GitHub npm hooks, auto-run .vscode/tasks.json payloads,",
        "svg_sub_2": "and fake Zoom codec installers before running take-home code on your host.",
        "svg_cards": [
            {
                "title": "Repo Trap Vectors",
                "sub": "GitHub & Bitbucket Lures",
                "b1": "Hidden npm preinstall scripts",
                "b2": ".vscode/tasks.json folderOpen",
                "b3": "Obfuscated eval / base64 blobs",
            },
            {
                "title": "Spoofed Interviews",
                "sub": "Codec & Browser Prompts",
                "b1": "Spoofed Zoom/Meet error page",
                "b2": "Malicious .exe / .dmg updater",
                "b3": "Steals cookies, SSH & .env",
            },
            {
                "title": "Zero-Host Sandbox",
                "sub": "Static Audit & Isolation",
                "b1": "Inspect with --ignore-scripts",
                "b2": "Run in Windows Sandbox / VM",
                "b3": "Docker --network none container",
            },
        ],
        "diagram_title": "Defeating LinkedIn Fake Recruiter & Coding Test Malware",
        "diagram_subtitle": "How Contagious Interview lures execute infostealers and how to isolate untrusted take-home code",
        "diagram_takeaway": "Never run npm install or trust a VS Code interview workspace on your daily-driver host.",
        "diagram_steps": [
            {
                "title": "1. LinkedIn Lure",
                "line1": "Clone recruiter profile",
                "line2": "Urgent coding test or call",
                "metric": "Social Engineering Hook",
            },
            {
                "title": "2. Static Audit",
                "line1": "Read package.json & tasks",
                "line2": "Grep eval, curl, base64",
                "metric": "Zero Code Execution",
            },
            {
                "title": "3. Reject Installers",
                "line1": "Block fake Meet/Zoom codec",
                "line2": "Never run .dmg/.exe updates",
                "metric": "Stop Cookie & Key Theft",
            },
            {
                "title": "4. Ephemeral Sandbox",
                "line1": "Windows Sandbox or Docker",
                "line2": "--network none & no mounts",
                "metric": "Host Secrets Untouched",
            },
        ],
        "faq": [
            {
                "title": "How can a GitHub or Bitbucket coding test infect my PC without running a binary executable?",
                "description": "Running npm install, pnpm install, or pip install automatically executes lifecycle scripts defined inside package.json (such as preinstall, postinstall, or prepare) or setup.py. Attackers hide obfuscated JavaScript or Python fetchers inside legitimate-looking build configs or deep inside vendor files, executing a Node or shell stager on your host the moment dependencies install."
            },
            {
                "title": "Can opening a repository in VS Code trigger malware before I even run npm install?",
                "description": "Yes, if you click Trust the authors when VS Code prompts for Workspace Trust. A repository containing .vscode/tasks.json with runOptions set to runOn folderOpen can launch arbitrary PowerShell, bash, or curl commands automatically as soon as the workspace opens in Restricted Mode is bypassed."
            },
            {
                "title": "What are the giveaway signs of a fake Zoom, Google Meet, or Web3 video interview codec scam?",
                "description": "Legitimate browser video tools (Google Meet, Zoom web client, Microsoft Teams, Whereby) never require downloading a standalone webcam driver, audio codec fix, or Nvidia/Realtek update from a third-party domain during an interview. Any site claiming your browser blocked video and offering a .dmg, .pkg, .msi, or .exe installer is deploying an infostealer such as BeaverTail, InvisibleFerret, or Atomic Stealer."
            },
            {
                "title": "Is running npm install inside a Docker container enough to stay safe during coding tests?",
                "description": "Docker adds strong process and filesystem isolation only if you omit sensitive host bind mounts (never mount ~/.ssh, ~/.aws, or your home directory), drop unnecessary Linux capabilities, avoid --privileged, and pass --network none once dependencies are cached or use a dedicated disposable VM/Windows Sandbox when you need a GUI browser."
            },
            {
                "title": "What should I immediately rotate if I already ran a suspicious interview repo or codec installer?",
                "description": "Assume full credential and session theft from your user profile. From a known-clean second device, revoke active browser sessions (GitHub, Google, LinkedIn, Slack), rotate all SSH keys (~/.ssh), revoke cloud IAM/API tokens (~/.aws, .env files, npm/PyPI tokens), move funds out of any browser crypto wallets using a fresh seed phrase, and wipe or re-image the compromised OS."
            }
        ],
        "html": r"""<p class="lead">Software engineers, frontend contractors, and Web3 developers looking for remote roles on LinkedIn have become primary targets for state-backed and financially motivated <strong>fake recruiter malware campaigns</strong>—most notably the Lazarus-linked <em>Contagious Interview</em> cluster. Instead of crude email attachments, attackers impersonate real talent leads, schedule rapid technical screenings, and send private <strong>GitHub or Bitbucket coding test repositories</strong> or spoofed video call portals demanding urgent webcam codec updates. Running <code>npm install</code> or trusting a malicious <code>.vscode/tasks.json</code> workspace quietly exfiltrates browser session cookies, SSH keys, cloud IAM tokens, and local <code>.env</code> secrets unless you audit statically and execute strictly inside disposable sandboxes.</p>

<figure class="my-6"><img src="/posts/linkedin-phishing-fake-recruiter-malware-coding-test-repos-defense-diagram.svg" alt="Four-stage defensive workflow against LinkedIn fake recruiter malware covering static repository inspection, VS Code workspace trust, disposable sandbox execution, and credential isolation" width="1200" height="460" /><figcaption>Threat-containment pipeline for untrusted take-home repositories and video interview links received via LinkedIn outreach.</figcaption></figure>

<h2>Anatomy of the LinkedIn Fake Recruiter Attack Chain</h2>
<p>Modern developer-targeted social engineering succeeds because every step mimics normal hiring friction. Threat actors scrape legitimate startup job postings, clone recruiter avatars and company branding on LinkedIn (or hijack dormant recruiter accounts), and initiate warm outreach offering above-market remote compensation. When you reply with interest, the conversation moves off LinkedIn quickly to Telegram, Calendly lookalikes, or a recruiter-branded email domain.</p>
<p>From there, the campaign forks into two well-documented technical infection paths—sometimes chained together if the first stage fails:</p>
<ol>
  <li><strong>The Trojanized Take-Home Repository:</strong> You are invited to clone a Next.js, React, NestJS, Python, or Solidity repository from GitHub, GitLab, or Bitbucket and fix a bug or build a UI component within 60–90 minutes. Because the project has dozens of genuine files, README instructions, and realistic commits, candidates skip code review and immediately run <code>npm install</code>, <code>yarn</code>, or <code>npm run dev</code> on their primary workstation.</li>
  <li><strong>The Spoofed Video Interview Codec Trap:</strong> You receive a link to a custom video-conferencing site (using domains resembling <code>meet-call-app[.]com</code>, <code>miro-talk[.]io</code>, or fake Calendly/Zoom wrappers). When you join, the page displays an artificial microphone or camera permission failure and prompts you to download an updated <em>Zoom Audio Fix</em>, <em>Camera Codec Driver</em>, or <em>WebRTC SDK</em> binary (<code>.dmg</code> on macOS, <code>.msi</code>/<code>.exe</code> on Windows, or an AppImage/deb on Linux).</li>
</ol>
<p>Both paths converge on identical objectives: deploying cross-platform infostealers (such as BeaverTail, InvisibleFerret, or macOS Atomic Stealer variants) that immediately sweep Chromium/Firefox SQLite cookie databases (bypassing MFA via active session tokens), <code>~/.ssh</code> private keys, <code>~/.aws/credentials</code>, macOS Keychain items, and Chromium crypto wallet extensions before establishing persistent C2 access.</p>

<div class="callout"><strong>Critical Mindset Shift:</strong> Executing <code>npm install</code> or opening a repository in a trusted IDE window <em>is</em> arbitrary code execution. Treat every unverified interview codebase with the same zero-trust posture as an unknown executable downloaded from the internet.</div>

<h2>How Coding Test Repositories Hide Payloads</h2>
<p>Unlike obvious malware binaries, malicious coding assessments blend payloads into boilerplate developer tooling so static file extensions look harmless. Security researchers analyzing real-world LinkedIn developer lures consistently find payloads planted across five specific files and mechanisms:</p>

<table>
  <thead>
    <tr>
      <th>Repo Mechanism</th>
      <th>Trigger Moment</th>
      <th>Common Obfuscation Trick</th>
      <th>Host Exposure Without Sandbox</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>package.json</code> lifecycle hooks</td>
      <td><code>npm install</code> / <code>yarn</code> / <code>pnpm i</code></td>
      <td><code>preinstall</code> or <code>postinstall</code> running inline <code>node -e</code> or downloading remote JSON payload</td>
      <td>Full user-level shell execution before app even starts</td>
    </tr>
    <tr>
      <td><code>.vscode/tasks.json</code></td>
      <td>Opening folder and clicking Trust</td>
      <td><code>&quot;runOptions&quot;: &#123;&quot;runOn&quot;: &quot;folderOpen&quot;&#125;</code> launching hidden PowerShell, curl, or bash commands</td>
      <td>Immediate execution inside VS Code integrated terminal</td>
    </tr>
    <tr>
      <td>Server / Build Config (<code>server.js</code>, <code>next.config.js</code>)</td>
      <td><code>npm run dev</code> / <code>vite</code> / <code>nodemon</code></td>
      <td>Base64-decoded string pushed to <code>eval(atob(...))</code> or <code>Function(...)</code> hidden at line 400+ or past column 300</td>
      <td>Remote Node.js stager fetches secondary Python RAT</td>
    </tr>
    <tr>
      <td>Python <code>setup.py</code> / <code>pyproject.toml</code></td>
      <td><code>pip install -e .</code> or pytest plugin</td>
      <td>Custom <code>cmdclass</code> override or malicious <code>conftest.py</code> executed on test discovery</td>
      <td>Arbitrary Python execution with access to user env vars</td>
    </tr>
    <tr>
      <td>Trojanized Binary / Mock API</td>
      <td><code>docker compose up</code> or local binary</td>
      <td>Privileged container mounts (<code>/:/host</code>) or malicious local mock server binary</td>
      <td>Container escape or host filesystem tampering</td>
    </tr>
  </tbody>
</table>

<p>A subtle detail catches even cautious developers: attackers routinely push legitimate-looking code across 99% of the repository, then append a single line of horizontal whitespace (200+ spaces or tabs) inside an innocuous backend utility like <code>backend/config/db.js</code> or <code>src/utils/logger.ts</code>. In normal editor view without word wrap enabled, the line looks blank while a trailing <code>eval(Buffer.from(..., 'base64').toString())</code> executes off-screen on the right edge.</p>

<h2>Phase 1: Static Inspection Checklist Before Touching Any Interview Code</h2>
<p>Before cloning an assessment repository onto any machine—and certainly before running package managers—inspect it purely as inert text. Better yet, clone it inside an unprivileged temporary directory or read it directly on GitHub/GitLab via web view first.</p>

<pre><code># 1. Clone without running hooks or submodules
git clone --config core.fsmonitor=false --no-recurse-submodules https://github.com/org/takehome-repo.git
cd takehome-repo

# 2. Check package.json lifecycle scripts and suspicious dependencies
cat package.json | grep -E "preinstall|postinstall|prepare|install|devDependencies" -A 15

# 3. Inspect hidden IDE auto-run files (.vscode, .idea, .git/hooks)
ls -la .vscode .idea 2&gt;/dev/null
cat .vscode/tasks.json .vscode/settings.json 2&gt;/dev/null

# 4. Hunt for off-screen horizontal padding, eval, Function, child_process, and network calls
grep -rnE "eval\(|new Function|child_process|execSync|spawn\(|atob\(|from\(['\"].*['\"],\s*['\"]base64['\"]|http://|https://" --exclude-dir=.git .

# 5. Detect abnormally long lines (&gt;300 chars) typical of hidden trailing payloads
awk 'length($0) &gt; 300 &#123;print FILENAME &quot;:&quot; FNR &quot; len=&quot; length($0)&#125;' $(find . -maxdepth 4 -type f ! -path '*/.git/*' ! -name '*.lock')</code></pre>

<p>If <code>.vscode/tasks.json</code> exists and contains <code>&quot;runOn&quot;: &quot;folderOpen&quot;</code>, or if any source file passes base64-decoded strings to <code>eval</code>, <code>Function</code>, or an external paste/C2 IP address inside <code>server.js</code> or a mock controller, stop immediately. Do not engage further with the recruiter, report the repository to GitHub/Bitbucket Trust &amp; Safety, and verify your LinkedIn privacy hardening using our <a href="/social/linkedin-public-profile-scraping-defense-privacy-lockdown">LinkedIn privacy lockdown guide</a> and fake account verification checklist.</p>

<h2>Phase 2: Spotting Fake Video Interview &amp; Codec Installers</h2>
<p>Even if you inspect code carefully, attackers frequently pivot to browser-based lures when a candidate refuses to run an unfamiliar repo. A common Contagious Interview tactic sends you to a sleek custom web app claiming your browser audio device cannot initialize—offering a one-click <em>Fix Microphone Driver</em> or <em>Update Zoom Video SDK</em> button.</p>
<ul>
  <li><strong>Domain &amp; TLS Mismatch:</strong> Check the exact URL bar. Real meetings run on <code>meet.google.com</code>, <code>zoom.us</code>, <code>teams.microsoft.com</code>, or established ATS tools like Greenhouse/Lever—not newly registered domains like <code>calendly-sync[.]org</code> or <code>webex-hd[.]com</code>.</li>
  <li><strong>Browser-Level Permission Architecture:</strong> Chrome, Edge, Firefox, and Safari manage microphone and camera access natively via OS privacy APIs and WebRTC. A web page can request camera permission via <code>navigator.mediaDevices.getUserMedia()</code>, but it never needs a downloadable <code>.exe</code>, <code>.msi</code>, <code>.dmg</code>, or shell script to fix a missing codec.</li>
  <li><strong>ClickFix / Clipboard Paste Lures:</strong> Newer interview sites mimic Cloudflare or reCAPTCHA verification dialogs instructing you to press <code>Win + R</code>, paste a clipboard payload, and hit Enter. Never run commands copied from a website verification prompt.</li>
  <li><strong>Verify Download Hashes &amp; Signatures:</strong> Any legitimate enterprise tool has valid Authenticode or Apple Developer Notarization signatures—and even then, you should verify checksums as detailed in our guide to <a href="/how-to/how-to-verify-sha256-checksum-windows-mac-linux-before-installing">verifying SHA-256 checksums and signatures before running software</a>.</li>
</ul>

<h2>Phase 3: Running Take-Home Assessments Inside Disposable Sandboxes</h2>
<p>When a repository passes static grep checks but still relies on hundreds of transitive npm or Python dependencies, you still should not run it on the same OS profile holding your personal browser cookies, SSH keys, and password manager vault. Instead, run the test inside one of two ephemeral isolation boundaries:</p>

<h3>Option A: Windows Sandbox for Full GUI &amp; IDE Isolation</h3>
<p>If you need a full desktop browser and VS Code to preview a frontend assignment on Windows 11 Pro/Enterprise, enable <a href="/how-to/how-to-enable-windows-sandbox-hyper-v-safely-test-suspicious-files">Windows Sandbox via Hyper-V</a>. Every boot creates a clean, hardware-virtualized micro-VM with zero access to your host filesystem, host clipboard history (unless pasted manually), host Chrome cookies, or <code>~/.ssh</code> directory. When you close the Sandbox window, every installed package, background process, and registry change vanishes permanently.</p>
<p>For extra defense when running inside Windows Sandbox or a Linux/macOS VM:</p>
<ul>
  <li>Never map your host <code>Documents</code> or user home folder via a <code>.wsb</code> shared folder config—share only the specific cloned repo folder as <code>&lt;ReadOnly&gt;true&lt;/ReadOnly&gt;</code> if needed, or clone fresh inside the VM.</li>
  <li>Do not log into your real GitHub, Google, or password manager inside the sandboxed browser.</li>
</ul>

<h3>Option B: Rootless, Network-Constrained Docker Container</h3>
<p>For CLI, API, or frontend dev server assessments on Linux, macOS, or WSL2, build an isolated container with zero host secret mounts and restricted privileges. First, run package installation with lifecycle scripts disabled so malicious <code>preinstall</code> hooks cannot fire during dependency fetch, then audit <code>node_modules</code> or execute inside an unprivileged container:</p>

<pre><code># Build or run in an isolated Node container with ZERO host home mounts
docker run --rm -it \
  --read-only \
  --tmpfs /tmp:rw,noexec,nosuid,size=512m \
  --cap-drop=ALL \
  --security-opt=no-new-privileges:true \
  -v "$(pwd)/takehome-repo:/workspace:rw" \
  -w /workspace \
  -p 127.0.0.1:3000:3000 \
  node:20-alpine sh -c "npm ci --ignore-scripts &amp;&amp; sh"

# Once dependencies are installed, detach network completely before starting the dev server:
docker run --rm -it \
  --network none \
  --cap-drop=ALL \
  --security-opt=no-new-privileges:true \
  -v "$(pwd)/takehome-repo:/workspace:rw" \
  -w /workspace \
  node:20-alpine npm run dev</code></pre>

<p>Notice the critical flag <code>--network none</code> on the execution container: even if a deeply nested obfuscated script tries to beacon to a command-and-control server or exfiltrate environment variables, the kernel network namespace has only a loopback interface—no external TCP/UDP egress is possible.</p>

<h2>Isolating Developer Secrets &amp; Browser Sessions Permanently</h2>
<p>Even outside interview season, developers routinely store high-value credentials in plaintext across their workstation. Hardening your host baseline minimizes blast radius if a supply-chain package ever slips past checks:</p>
<ul>
  <li><strong>Separate Browser Profiles:</strong> Keep banking, personal Gmail, GitHub, and crypto wallets in a strict primary profile while conducting job searches and opening recruiter links in a dedicated disposable profile. Follow our workflow to <a href="/how-to/how-to-split-personal-work-chrome-firefox-profiles-containers-cleanly">split personal and work Chrome/Firefox profiles cleanly</a>.</li>
  <li><strong>Passphrase-Protected Ed25519 SSH Keys &amp; Hardware Agents:</strong> Never leave unencrypted <code>id_rsa</code> keys on disk; follow our guide on <a href="/how-to/how-to-set-up-ssh-key-authentication-ed25519-disable-password-login-linux">setting up Ed25519 SSH keys safely</a> or store keys inside a hardware token/1Password SSH agent that prompts physically for every signing operation.</li>
  <li><strong>Commit Email &amp; Repo OPSEC:</strong> Review our <a href="/social/github-social-profile-commit-email-privacy-ssh-signing-guide">developer GitHub OPSEC guide</a> so public interview forks never leak your personal email or corporate aliases.</li>
</ul>

<h2>Emergency Incident Response If You Already Ran a Malicious Repo</h2>
<p>If you realize mid-interview that you installed a suspicious repository or ran a downloaded codec installer on your main laptop, act within minutes rather than waiting for suspicious alerts:</p>
<ol>
  <li><strong>Disconnect Network Immediately:</strong> Turn off Wi-Fi and unplug Ethernet so any active Reverse Shell or C2 exfiltration stops.</li>
  <li><strong>Switch to a Clean Device:</strong> Use your phone or a separate clean computer to sign out of all active sessions on Google, GitHub, LinkedIn, npm, PyPI, AWS/GCP/Azure, and Slack—infostealers steal session cookies that remain valid even after password changes unless sessions are explicitly revoked.</li>
  <li><strong>Rotate Every Local Secret:</strong> Revoke and regenerate SSH keys, personal access tokens (PATs), API keys from <code>.env</code> files, and browser-stored passwords.</li>
  <li><strong>Move Crypto Assets Safely:</strong> If you use MetaMask, Phantom, or Rabby in the same browser profile, generate a brand-new seed phrase on a clean hardware wallet and transfer assets immediately—do not reuse the old browser extension seed.</li>
  <li><strong>Clean Reinstall:</strong> Because BeaverTail/InvisibleFerret stagers often install persistent Python backdoors in hidden AppData or LaunchAgents directories, wipe and reinstall the OS rather than relying solely on a quick antivirus scan.</li>
</ol>""",
    },
    {
        "id": 778,
        "slug": "linkedin-profile-views-networking-algorithm-data-export-audit",
        "title": "LinkedIn Data Export Audit: Inferences, Ad Targeting & Profile View Telemetry",
        "metaTitle": "LinkedIn Data Export Audit: Inferences, Ads & Profile Views",
        "metaDescription": "Audit your LinkedIn Download Your Data Complete Archive CSVs: inspect Inferences about you, Ad_Targeting, Security_Events, and profile view visibility.",
        "metaKeywords": "linkedin download your data audit, linkedin inferences about you csv, linkedin ad_targeting csv, linkedin security_events csv, who viewed your profile privacy, linkedin share profile updates off, linkedin algorithm data export",
        "description": "LinkedIn tracks far more than your public resume and connection count. Requesting the full Download Your Data Complete Archive reveals dozens of raw CSV tables documenting every algorithmic guess, ad-targeting segment, login IP, and media upload stored on your account. This technical audit shows how to parse Inferences about you.csv, Ad_Targeting.csv, Security_Events.csv, and Rich_Media.csv locally to uncover hidden employer, income, and behavioral tags. You will also learn how to disable Share profile updates with your network before editing job titles, understand asymmetric Who viewed your profile rules, and purge stale ad audiences.",
        "excerpt": "Most professionals adjust a few LinkedIn toggles without ever inspecting what LinkedIn's behavioral profiling engine actually records behind the scenes. Requesting the Complete Archive inside Download Your Data delivers raw CSV spreadsheets—including Inferences about you.csv, Ad_Targeting.csv, Security_Events.csv, and Rich_Media.csv—that expose inferred seniority, ad segments, login anomalies, and tracked link clicks. Before polishing your resume or changing job titles, learn how to audit your export locally, switch off Share profile updates with your network so current managers are never notified, decode Who viewed your profile visibility asymmetry, and reset stale third-party ad targeting.",
        "publishedAt": "2026-12-13T02:55:00.000Z",
        "updatedAt": "2026-12-13T02:55:00.000Z",
        "category": CATEGORY,
        "tags": ["LinkedIn Privacy", "Data Export", "Ad Targeting", "Behavioral Profiling", "Career OPSEC", "GDPR Audit"],
        "author": ADITYA,
        "altImage": "Four-step LinkedIn Complete Archive data audit inspecting Inferences about you CSV, Ad_Targeting CSV, Security_Events CSV, and profile view visibility locks",
        "svg_badge": "LINKEDIN DATA AUDIT",
        "svg_title_1": "LinkedIn Data Export Audit",
        "svg_title_2": "Inferences, Ads & View Telemetry",
        "svg_sub_1": "Inspect Inferences about you.csv, Ad_Targeting.csv & Security_Events.csv,",
        "svg_sub_2": "silence profile edit broadcasts, and audit Who viewed your profile rules.",
        "svg_cards": [
            {
                "title": "Complete Archive",
                "sub": "Raw CSV Telemetry",
                "b1": "Inferences about you.csv",
                "b2": "Ad_Targeting.csv segments",
                "b3": "Security & Rich_Media logs",
            },
            {
                "title": "Silent CV Edits",
                "sub": "Stop Manager Alerts",
                "b1": "Disable update broadcasts",
                "b2": "Check Who viewed your profile",
                "b3": "Premium vs Free asymmetry",
            },
            {
                "title": "Audience Purge",
                "sub": "Reset Ad & AI Tracking",
                "b1": "Disable off-LinkedIn data",
                "b2": "Purge matched ad audiences",
                "b3": "Revoke GenAI model opt-in",
            },
        ],
        "diagram_title": "LinkedIn Behavioral Profiling & Complete Data Export Audit",
        "diagram_subtitle": "Mapping how LinkedIn converts profile edits and browsing habits into CSV inference tables",
        "diagram_takeaway": "Export the Complete Archive CSV bundle and disable update broadcasts before editing.",
        "diagram_steps": [
            {
                "title": "1. Request Archive",
                "line1": "Settings -> Get a copy",
                "line2": "Select Complete Archive ZIP",
                "metric": "24-Hour Full CSV Bundle",
            },
            {
                "title": "2. Parse CSV Tables",
                "line1": "Inspect Inferences & Ads",
                "line2": "Check Security_Events IPs",
                "metric": "Audit Hidden Tags",
            },
            {
                "title": "3. Mute Broadcasts",
                "line1": "Profile updates toggle OFF",
                "line2": "Audit Private Mode rules",
                "metric": "Zero Manager Pings",
            },
            {
                "title": "4. Purge Ad Segments",
                "line1": "Off-LinkedIn & GenAI OFF",
                "line2": "Clear third-party insights",
                "metric": "Clean Behavioral State",
            },
        ],
        "faq": [
            {
                "title": "What is the difference between LinkedIn's fast data export and the Complete Archive?",
                "description": "The smaller selective download only exports basic profile fields, connections, and messages in a few minutes. Selecting Download larger data archive (the Complete Archive) takes up to 24 hours and includes behavioral telemetry files such as Inferences about you.csv, Ad_Targeting.csv, Security_Events.csv, Ads Clicked.csv, and Rich_Media.csv."
            },
            {
                "title": "Does turning off Share profile updates with your network hide edits from LinkedIn Recruiter or your employer?",
                "description": "Turning off Share profile updates with your network stops LinkedIn from sending automated push/feed notifications to your connections when you update your headline, job title, or education. However, anyone visiting your profile directly still sees your current text, and recruiters using LinkedIn Recruiter search filters can still see recent profile activity unless you keep changes subtle or restrict Open to Work visibility."
            },
            {
                "title": "If I switch to Private Mode, can LinkedIn Premium users still see that I viewed their profile?",
                "description": "No. When your Profile viewing options are set to Private mode (Anonymous LinkedIn Member), neither free users nor Premium Career/Business/Recruiter subscribers can uncover your name or company. However, switching into Private Mode clears your own free-tier Who viewed your profile history list unless you hold a paid Premium subscription."
            },
            {
                "title": "What does Inferences about you.csv reveal inside the LinkedIn data export?",
                "description": "Inferences about you.csv lists machine-classified demographic, seniority, industry, and behavioral attributes LinkedIn's internal models assign to your account—including inferred gender, age bracket, political or professional interest buckets, and whether the platform treats you as an active job seeker or decision-maker."
            },
            {
                "title": "Why do random companies appear in Ad_Targeting.csv even when I never visited their websites?",
                "description": "B2B advertisers upload hashed email lists, CRM contact exports, or website retargeting pixels (LinkedIn Insight Tag) into LinkedIn Campaign Manager Matched Audiences. When your email, company domain, or browser cookie matches an uploaded segment, that advertiser targeting category gets logged inside your Ad_Targeting.csv file."
            }
        ],
        "html": r"""<p class="lead">Every click on a job listing, idle pause on a recruiter message, and third-party website embedding the LinkedIn Insight Tag feeds LinkedIn's behavioral profiling graph. While most users focus only on public profile toggles, requesting your <strong>Download Your Data Complete Archive</strong> exposes the exact CSV records behind LinkedIn's recommendation engine, ad auction segments, and security logs. By inspecting <code>Inferences about you.csv</code>, <code>Ad_Targeting.csv</code>, <code>Security_Events.csv</code>, and <code>Rich_Media.csv</code> locally—while disabling <strong>Share profile updates with your network</strong> and auditing asymmetric <strong>Who viewed your profile</strong> telemetry—you can take control of both career optics and hidden behavioral targeting.</p>

<figure class="my-6"><img src="/posts/linkedin-profile-views-networking-algorithm-data-export-audit-diagram.svg" alt="Four-step LinkedIn Complete Archive data audit inspecting Inferences about you CSV, Ad_Targeting CSV, Security_Events CSV, and profile view visibility locks" width="1200" height="460" /><figcaption>End-to-end forensic workflow for exporting, parsing, and locking down LinkedIn behavioral and ad-targeting telemetry.</figcaption></figure>

<h2>Requesting the Complete Archive (Not the Partial Quick Download)</h2>
<p>LinkedIn hides its most revealing telemetry behind a two-tier export menu. If you rush through <strong>Settings &amp; Privacy &rarr; Data privacy &rarr; Get a copy of your data</strong> and choose the selective checkboxes, you only receive surface records like Connections, Messages, and Positions within 10 minutes.</p>
<p>To audit algorithmic profiling and security events, choose the top radio button: <strong>Download larger data archive, including connections, verifications, contacts, account history, and information we infer about you based on your profile and activity</strong>. LinkedIn compiles this ZIP in two stages—usually emailing a partial link first and the full behavioral archive roughly 24 hours later. Just as you would when auditing Meta or Google via <a href="/social/how-to-download-your-data-from-instagram-facebook-google">your complete social platform data downloads</a>, store the extracted ZIP in an encrypted local folder because it contains IP histories, message logs, and personal identifiers.</p>

<h2>Decoding the 4 Most Revealing CSV Files in Your LinkedIn Export</h2>
<p>Once unzipped, skip past <code>Profile.csv</code> and <code>Connections.csv</code> and open the four diagnostic files below—either in LibreOffice Calc or using a quick Python inspection script:</p>

<table>
  <thead>
    <tr>
      <th>Archive CSV Filename</th>
      <th>What LinkedIn Stores Inside</th>
      <th>Why It Matters for Privacy &amp; OPSEC</th>
      <th>Actionable Remediation</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>Inferences about you.csv</code></td>
      <td>Model-assigned attributes (inferred age range, gender, seniority, job-seeker propensity, interest categories)</td>
      <td>Shows assumptions recruiters and ad models use even when you left fields blank</td>
      <td>Review Advertising data toggles; opt out of inferred demographic ad categories</td>
    </tr>
    <tr>
      <td><code>Ad_Targeting.csv</code></td>
      <td>Exact targeting parameters, Matched Audience company lists, B2B skills, and third-party data broker segments</td>
      <td>Reveals which CRM lists and Insight Tag websites matched your identity</td>
      <td>Disable Off-LinkedIn data, third-party data sharing, and cookie-based ad audiences</td>
    </tr>
    <tr>
      <td><code>Security_Events.csv</code></td>
      <td>Timestamps, IP addresses, user-agent strings, login types, password/2FA changes, and OAuth sessions</td>
      <td>Detects unauthorized scraping extensions, credential stuffing, or dormant sessions</td>
      <td>Force sign-out of unrecognized IPs; audit Permitted Services OAuth tokens</td>
    </tr>
    <tr>
      <td><code>Rich_Media.csv</code></td>
      <td>Direct CDN URLs and upload timestamps for resumes, cover media, certificates, and message attachments</td>
      <td>Proves old resumes uploaded years ago still sit at fetchable CDN paths</td>
      <td>Delete outdated uploaded resumes under Jobs &rarr; Application settings</td>
    </tr>
  </tbody>
</table>

<p>If you want to parse these files cleanly from a terminal without opening heavy spreadsheets or uploading sensitive CSVs to third-party web viewers, run a local Python one-liner inside the unzipped folder:</p>

<pre><code>python3 -c "
import csv, itertools
for fname in ['Inferences about you.csv', 'Ad_Targeting.csv', 'Security_Events.csv', 'Rich_Media.csv']:
    print('=== ' + fname + ' ===')
    try:
        with open(fname, newline='', encoding='utf-8') as f:
            for row in itertools.islice(csv.reader(f), 12):
                print(row)
    except FileNotFoundError:
        print('Not present in archive')
"</code></pre>

<p>Pay close attention to <code>Security_Events.csv</code>. If you ever installed browser-based lead scrapers, auto-connect Chrome extensions, or AI comment assistants, you will often spot unfamiliar datacenter IPs or headless Chromium user agents firing requests under your session cookie—a direct violation of LinkedIn's automation limits that can trigger account restrictions.</p>

<h2>Deep Dive: What LinkedIn's Networking Algorithm &amp; Ad Auction Actually Infer</h2>
<p>Beyond the four headline tables, inspecting secondary CSVs in the Complete Archive reveals how LinkedIn turns passive browsing into persistent behavioral scores. Check <code>Ads Clicked.csv</code>, <code>SearchQueries.csv</code>, <code>Imported Contacts.csv</code>, and <code>Job Seeker Preferences.csv</code> inside the same archive directory.</p>
<p>Notice three algorithmic mechanics that surprise most professionals when reading their own raw export:</p>
<ul>
  <li><strong>Synced Address Book Graph Persistence:</strong> Years ago, installing the LinkedIn mobile app often prompted one-tap contact syncing. Even after deleting the mobile app, <code>Contacts.csv</code> frequently holds hundreds of personal phone numbers and email addresses imported from old SIM cards—used by LinkedIn's <em>People You May Know (PYMK)</em> graph to link personal contacts to corporate profiles. You can scrub those synced records under <strong>Settings &amp; Privacy &rarr; Data privacy &rarr; Manage synced contacts</strong>.</li>
  <li><strong>Shadow Employer &amp; Seniority Re-Classification:</strong> Even when you omit your graduation year or salary band, <code>Inferences about you.csv</code> often contains inferred age brackets, likely management level, and propensity-to-switch flags computed from how long you linger on job descriptions, how frequently you view company Life tabs, and which alumni clusters engage with your posts.</li>
  <li><strong>Insight Tag Cross-Site Stitching:</strong> Every B2B SaaS vendor running the LinkedIn Insight Tag (<code>snap.licdn.com</code>) transmits browser-level conversion events when you visit pricing pages or download whitepapers. Those visits populate Matched Audience segments visible inside <code>Ad_Targeting.csv</code>, enabling competitors or vendors to retarget your corporate title in the feed weeks later.</li>
</ul>

<h2>Silencing Resume Edits: Turn Off Share Profile Updates First</h2>
<p>Before updating a single word of your headline, summary, or past employment dates, check one critical switch that silently burns stealth job hunters every week. By default, LinkedIn enables automatic network notifications whenever you change a role, add an anniversary, or update education.</p>
<ol>
  <li>Navigate to <strong>Settings &amp; Privacy &rarr; Visibility &rarr; Visibility of your LinkedIn activity</strong>.</li>
  <li>Click <strong>Share profile updates with your network</strong> and toggle it strictly to <strong>OFF</strong>.</li>
  <li>Scroll to <strong>Notify connections when you're in the news</strong> and set that to <strong>OFF</strong> as well.</li>
</ol>

<div class="callout"><strong>Important Nuance:</strong> Disabling <em>Share profile updates with your network</em> prevents automated push alerts and feed cards to your coworkers and manager—it does <strong>not</strong> hide your edited text from someone who manually opens your profile page, nor from corporate recruiters running active LinkedIn Recruiter filters. For complete job-hunt OPSEC, pair this with our <a href="/social/linkedin-stealth-job-search-open-to-work-privacy-guide">stealth job search configuration guide</a>.</div>

<p>Also inspect <strong>Settings &amp; Privacy &rarr; Data privacy &rarr; Job seeking preferences &rarr; Job application settings</strong>. Delete every old PDF resume stored there and disable <strong>Share your resume data with all recruiters</strong> unless you intentionally want external staffing agencies indexing your phone number and CV text.</p>

<h2>Who Viewed Your Profile: Free vs. Premium vs. Private Mode Rules</h2>
<p>LinkedIn's <strong>Profile viewing options</strong> operate on deliberate asymmetry designed to nudge professionals into paid subscriptions while keeping Recruiter seats protected:</p>
<ul>
  <li><strong>Your name and headline (Public Attribution):</strong> Every profile you visit sees your full name, headline, and timestamp. Free accounts see only the last few viewers, whereas Premium subscribers see a rolling 365-day viewer list.</li>
  <li><strong>Private profile characteristics (Semi-Anonymous):</strong> Displays only broad corporate attributes such as <em>&quot;Software Engineer at FinTech Company&quot;</em> or <em>&quot;Someone in the Telecommunications industry.&quot;</em> Warning: if you work at a tiny 15-person startup, displaying your company name and title essentially doxxes you anyway.</li>
  <li><strong>Private mode (Anonymous LinkedIn Member):</strong> Strips all identifying telemetry—the recipient sees only <em>&quot;Anonymous LinkedIn Member&quot;</em> regardless of whether they pay for Premium Career, Sales Navigator, or LinkedIn Recruiter.</li>
</ul>
<p>There is one intentional catch: when you switch a <strong>free</strong> account into <em>Private mode</em>, LinkedIn immediately erases your own access to the viewer list of people who visited your profile. Only Premium subscribers retain full 365-day viewer visibility while browsing anonymously. As covered in our <a href="/social/linkedin-private-browsing-recruiter-stealth-data-harvesting">LinkedIn private browsing architecture teardown</a>, external corporate Recruiter licenses cannot unmask an Anonymous LinkedIn Member view—they can only track clicks on InMail or job posts you explicitly interact with.</p>

<h3>What LinkedIn Recruiter &amp; Sales Navigator Actually See</h3>
<p>A persistent myth claims enterprise LinkedIn Recruiter or Sales Navigator seats bypass Private Mode to reveal your identity. In practice, Recruiter seats gain zero visibility into anonymous profile views; what they <em>do</em> track is explicit engagement inside company talent pipelines:</p>
<ul>
  <li><strong>InMail Open &amp; Reply Telemetry:</strong> Accepting, declining, or replying to an InMail updates the recruiter's CRM pipeline status immediately.</li>
  <li><strong>Company Page &amp; Job Interest Signals:</strong> Toggling <em>I'm interested in working here</em> on a company's Life tab or clicking Easy Apply automatically surfaces your full profile inside that employer's Recruiter seat under <em>Interested in your company</em> filters—even if your general profile browsing stays in Private mode.</li>
  <li><strong>Search Ranking Boost From Recent Activity:</strong> Editing skills, answering Easy Apply screening questions, or downloading your own PDF resume signals active job-seeking behavior to LinkedIn's Recruiter search ranker (<em>Open to opportunities / likely to respond</em>), which elevates your profile in recruiter search results without sending an alert to your current connections.</li>
</ul>

<h2>Resetting Stale Ad Audiences, Off-LinkedIn Tracking &amp; AI Profiling</h2>
<p>After reviewing <code>Ad_Targeting.csv</code> and <code>Inferences about you.csv</code>, systematically prune the data pipelines feeding those tables under <strong>Settings &amp; Privacy &rarr; Advertising data</strong> and <strong>Data privacy</strong>:</p>
<ol>
  <li><strong>Disable Off-LinkedIn Tracking:</strong> Inside <em>Advertising data &rarr; Third-party data</em>, turn off <strong>Ads outside of LinkedIn</strong>, <strong>Interactions with businesses</strong>, and <strong>Data collected from third-party partners</strong>. This blocks LinkedIn Insight Tag retargeting pixels on external SaaS blogs and vendor pages from linking your web browsing back to your work identity.</li>
  <li><strong>Purge Audience Segment Categories:</strong> Inside <em>Advertising data &rarr; Profile data for personalizing ads</em>, toggle off <strong>Connections</strong>, <strong>Companies you follow</strong>, <strong>Groups</strong>, <strong>Education</strong>, <strong>Job information</strong>, and <strong>Inferred demographic categories</strong> (such as age and gender inferences).</li>
  <li><strong>Opt Out of Generative AI Training:</strong> Under <em>Data privacy &rarr; How LinkedIn uses your data</em>, open <strong>Data for Generative AI Improvement</strong> and switch it to <strong>OFF</strong>. Note that this stops future ingestion of your posts and profile text into Microsoft/LinkedIn models, though previously trained checkpoints are not retroactively scrubbed.</li>
  <li><strong>Remove Off-Network Search Engine Scraping:</strong> If old resume snapshots keep surfacing in Google results or third-party HR aggregator databases, follow our <a href="/social/linkedin-collaborative-articles-resume-ai-scraping-gdpr-removal-guide">LinkedIn Google de-indexing and GDPR broker removal guide</a> alongside <a href="/social/meta-accounts-center-ad-preferences-inferred-interests-purge-guide">cross-platform ad preference purges</a>.</li>
</ol>

<h2>Quarterly LinkedIn Privacy &amp; Export Hygiene Checklist</h2>
<p>Run this 10-minute verification quarterly—especially before entering an active job search or changing employers:</p>
<ul>
  <li>Export the <strong>Complete Archive</strong> and verify <code>Security_Events.csv</code> contains zero unfamiliar OAuth tokens, foreign IPs, or automated browser fingerprints.</li>
  <li>Audit <strong>Data privacy &rarr; Other applications &rarr; Permitted services</strong> and revoke legacy scheduling, CRM, or job-board OAuth connections.</li>
  <li>Confirm <strong>Share profile updates with your network</strong> is <strong>OFF</strong> prior to editing titles, skills, or certifications.</li>
  <li>Check <strong>Rich_Media.csv</strong> and remove outdated resume PDFs containing old home addresses or personal phone numbers.</li>
  <li>Set <strong>Profile viewing options</strong> to <strong>Private mode</strong> whenever researching competitors, hiring managers, or former employers.</li>
</ul>""",
    },
    {
        "id": 779,
        "slug": "x-twitter-bookmarks-likes-list-visibility-analytics-privacy-audit",
        "title": "X (Twitter) Privacy Audit: Bookmarks, Hidden Likes, Lists & Protected Media URLs",
        "metaTitle": "X (Twitter) Privacy Audit: Bookmarks, Lists & Media URLs",
        "metaDescription": "Audit X (Twitter) privacy after Likes became hidden: how Bookmarks & dwell time feed ranking, Public vs Private Lists, and pbs.twimg.com media URLs.",
        "metaKeywords": "x twitter bookmarks privacy, x private likes analytics, twitter public vs private lists, x protected tweets media url leak, pbs.twimg.com protected account, twitter discoverability privacy settings, x ad personalization audit",
        "description": "Hiding public Likes on X (formerly Twitter) created a dangerous false sense of invisibility. Post authors still inspect aggregate Like counts, Bookmarks totals, and engagement metrics, while X's recommendation models weight Bookmarks, dwell time, and reply affinity heavily when ranking For You feeds and serving ads. Meanwhile, adding someone to a Public List sends an immediate notification exposing silent monitoring, and media uploaded inside Protected posts remains accessible via direct pbs.twimg.com or video.twimg.com CDN URLs if leaked. Learn how to audit X analytics exposure, convert Lists to Private, and lock down Discoverability and Ad personalization.",
        "excerpt": "When X (Twitter) made Likes private by default, millions of users assumed their interactions vanished from public and algorithmic scrutiny. In reality, authors still see aggregate Like and Bookmark totals on every post, while X's recommendation graph treats Bookmarks, video dwell time, and reply threads as high-signal affinity inputs. Worse, misconfigured Public Lists trigger notifications that expose silent monitoring, and images or videos inside Protected accounts retain direct pbs.twimg.com CDN URLs that anyone with the copied link can load without logging in. Audit X's real visibility boundaries and lock down Lists, Discoverability, and Ad personalization cleanly.",
        "publishedAt": "2026-12-13T02:45:00.000Z",
        "updatedAt": "2026-12-13T02:45:00.000Z",
        "category": CATEGORY,
        "tags": ["X Twitter Privacy", "Bookmarks Analytics", "Protected Posts", "CDN Media Leak", "Ad Personalization", "OSINT Defense"],
        "author": ADITYA,
        "altImage": "Four-stage X Twitter privacy audit analyzing private Likes vs Bookmarks ranking telemetry, Public vs Private Lists, Protected post CDN URL leaks, and Discoverability lockouts",
        "svg_badge": "X / TWITTER PRIVACY",
        "svg_title_1": "X (Twitter) Privacy Audit",
        "svg_title_2": "Bookmarks, Lists & CDN URLs",
        "svg_sub_1": "Why hidden Likes still feed ranking & author metrics, how Public Lists notify",
        "svg_sub_2": "targets, and why pbs.twimg.com media inside Protected posts stays fetchable.",
        "svg_cards": [
            {
                "title": "Private Likes Myth",
                "sub": "Bookmarks & Dwell Time",
                "b1": "Likes hidden on user profile",
                "b2": "Authors see Like + Bookmark sum",
                "b3": "Models score Bookmarks & dwell",
            },
            {
                "title": "Lists & CDN Leaks",
                "sub": "Public Alerts & CDN URLs",
                "b1": "Public List pings target user",
                "b2": "Private Lists stay invisible",
                "b3": "pbs.twimg.com ignores lock",
            },
            {
                "title": "Account Hardening",
                "sub": "Discoverability & Ads",
                "b1": "Disable email/phone lookup",
                "b2": "Purge inferred X interests",
                "b3": "Enable Relay for X calls",
            },
        ],
        "diagram_title": "X (Twitter) Visibility Boundaries After Private Likes",
        "diagram_subtitle": "Separating what looks hidden in the UI from what authors, algorithms, and CDN URLs still expose",
        "diagram_takeaway": "Use Private Lists for silent tracking and never treat Protected posts as secure file storage.",
        "diagram_steps": [
            {
                "title": "1. Engagement Graph",
                "line1": "Likes hidden from public",
                "line2": "Bookmarks + dwell feed model",
                "metric": "Author Sees Totals",
            },
            {
                "title": "2. List Exposure",
                "line1": "Public List sends alert",
                "line2": "Visible in profile Listed tab",
                "metric": "Switch Lists to Private",
            },
            {
                "title": "3. Protected CDN Gap",
                "line1": "pbs.twimg.com lacks auth",
                "line2": "Copied link loads anywhere",
                "metric": "Not E2EE Media Vault",
            },
            {
                "title": "4. Privacy Lockdown",
                "line1": "Email/phone discovery OFF",
                "line2": "Ad & Grok opt-outs saved",
                "metric": "Minimal OSINT Footprint",
            },
        ],
        "faq": [
            {
                "title": "Can post authors see who bookmarked or liked their posts on X (Twitter)?",
                "description": "Post authors can see the exact list of accounts who Liked their own posts (even though the public Likes tab on user profiles is hidden), plus the total aggregate Bookmark count inside Post Analytics. Authors cannot see a named list of individual users who Bookmarked their post—only X's backend recommendation and ad systems log individual bookmarking identities."
            },
            {
                "title": "Do private Bookmarks affect my X For You algorithm and ad targeting?",
                "description": "Yes. In X's open-sourced recommendation architecture and ad delivery pipeline, Bookmarks, profile clicks, video watch duration, and reply engagement carry higher affinity weights than passive impressions. Bookmarking posts trains your For You feed and inferred ad interest buckets even when nobody else sees the bookmark."
            },
            {
                "title": "Does someone get notified if I add them to an X List?",
                "description": "If the List is Public, yes—X immediately sends a push and in-app notification to that account, and the list becomes visible on your profile and their Lists you're on tab. If you switch the List toggle to Private during creation, no notification is sent and only you can see the List or its members."
            },
            {
                "title": "Why can strangers view photos from my Protected X account if they have the image link?",
                "description": "X's Protected posts lock blocks unapproved users from fetching your timeline API endpoints, but uploaded images and videos are served from edge CDN hosts like pbs.twimg.com and video.twimg.com using unauthenticated, bearer-less asset URLs. If an approved follower copies or forwards that direct media URL, anyone can open the image in a browser."
            },
            {
                "title": "Does disabling Discoverability stop people from finding my X account via Google?",
                "description": "Turning off Discoverability by email and phone number stops contacts or data-broker matchers from looking up your X handle using your phone or email address. However, public X posts remain crawlable by search engines unless you enable Protect your posts or purge historical public tweets."
            }
        ],
        "html": r"""<p class="lead">When X (formerly Twitter) hid the public <strong>Likes</strong> tab on user profiles, casual users assumed their reading habits and political or professional affinities suddenly became invisible. In practice, hiding Likes from strangers only masks one surface view while leaving deeper telemetry fully intact: post authors still inspect who liked their own posts alongside aggregate <strong>Bookmarks</strong> counts, while X's ranking and ad models score bookmarks, dwell-time views, and reply affinity aggressively. Add in two overlooked exposure traps—<strong>Public Lists</strong> broadcasting silent monitoring alerts and <strong>Protected post media CDN URLs</strong> (<code>pbs.twimg.com</code>) remaining fetchable without login—and an X privacy audit becomes essential.</p>

<figure class="my-6"><img src="/posts/x-twitter-bookmarks-likes-list-visibility-analytics-privacy-audit-diagram.svg" alt="Four-stage X Twitter privacy audit analyzing private Likes vs Bookmarks ranking telemetry, Public vs Private Lists, Protected post CDN URL leaks, and Discoverability lockouts" width="1200" height="460" /><figcaption>Actual visibility boundaries on X across Likes, Bookmarks, Lists, Protected media CDNs, and Ad personalization.</figcaption></figure>

<h2>Hidden Likes vs. Bookmarks, Dwell Time &amp; Author Analytics</h2>
<p>Understanding what X actually hides requires separating <em>peer-to-peer UI visibility</em> from <em>author analytics</em> and <em>backend ranking telemetry</em>. Making Likes private removed the public Likes tab from your profile and removed named liker lists when viewing someone else's viral post—meaning third-party stalkers can no longer scrape everything you liked.</p>
<p>However, three major visibility channels remain open:</p>
<ul>
  <li><strong>Post Authors Still See Named Likes on Their Own Posts:</strong> When you like an account's post, the author still receives the notification and can still open the engagement breakdown to see your username in their own post's Liked list.</li>
  <li><strong>Aggregate Bookmarks &amp; Detailed Post Analytics:</strong> Every user can tap <em>View post engagements</em> on their own posts to see total Bookmarks, Detail Expands, Profile Visits, and Media Views. Although Bookmarks never reveal <em>who</em> saved a post, high bookmark spikes tell authors and analytics scrapers when content is being quietly saved or archived.</li>
  <li><strong>Algorithmic Affinity &amp; Dwell-Time Telemetry:</strong> X's client apps measure viewport dwell time (how many seconds a post or thread stays centered on screen), image zoom taps, reply composition starts, and Bookmark saves. Even if you never hit Like or Repost, lingering on a thread or bookmarking it steers your <em>For You</em> feed, <em>Who to follow</em> suggestions, and ad auctions.</li>
</ul>

<table>
  <thead>
    <tr>
      <th>X (Twitter) Action</th>
      <th>Public Profile Visibility</th>
      <th>Post Author Visibility</th>
      <th>Algorithmic &amp; Ad Impact</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Like</strong></td>
      <td>Hidden from other users</td>
      <td>Sees your handle &amp; notification on their post</td>
      <td>Feeds ranking affinity &amp; inferred interests</td>
    </tr>
    <tr>
      <td><strong>Bookmark</strong></td>
      <td>Strictly private to you</td>
      <td>Sees total aggregate count only (no names)</td>
      <td>High-weight interest &amp; distribution signal</td>
    </tr>
    <tr>
      <td><strong>View / Dwell Time</strong></td>
      <td>Invisible to public</td>
      <td>Sees aggregate impressions &amp; detail expands</td>
      <td>Steers For You topic clusters &amp; ad bids</td>
    </tr>
    <tr>
      <td><strong>Public List Addition</strong></td>
      <td>Visible on your profile &amp; target's Listed tab</td>
      <td>Target receives immediate push notification</td>
      <td>Maps explicit topic/interest graph publicly</td>
    </tr>
    <tr>
      <td><strong>Private List Addition</strong></td>
      <td>Visible only to you</td>
      <td>Zero notification sent to target</td>
      <td>Minimal UI exposure; stays server-side</td>
    </tr>
  </tbody>
</table>

<h2>Public vs. Private Lists: How Silent Monitoring Backfires</h2>
<p>Researchers, journalists, competitors, and recruiters frequently organize accounts into X <strong>Lists</strong> to track updates without clicking Follow. That workflow leaks your interest immediately if you forget one toggle: <strong>Public Lists broadcast your monitoring</strong>.</p>
<p>The instant you add an account to a Public List, X sends that user a notification saying <em>&quot;[Your Handle] added you to List [List Name].&quot;</em> Anyone visiting that person's profile can also open <em>Lists they're on</em> and see your list title and curator handle, while anyone visiting your profile can see every Public List you curate.</p>
<ol>
  <li>Open <strong>Lists</strong> from the main navigation sidebar.</li>
  <li>Inspect every existing list—any list missing a padlock icon next to its name is <strong>Public</strong>.</li>
  <li>Open the list &rarr; tap <strong>Edit List</strong> &rarr; toggle <strong>Make private</strong> ON immediately (or delete stale public lists and recreate them as Private from step one, since the initial notification already fired when originally added).</li>
</ol>

<div class="callout"><strong>OPSEC Rule for Research Lists:</strong> Creating a list as <em>Public</em> and switching it to <em>Private</em> five minutes later does <strong>not</strong> unsend the push notification or email alert already triggered at creation. Always check <em>Make private</em> before adding the first account.</div>

<h2>The Protected Posts Media Leak: Why pbs.twimg.com Ignores Account Locks</h2>
<p>Enabling <strong>Protect your posts</strong> (the padlock icon) stops unapproved accounts from reading your timeline, searching your tweets inside X, or viewing your replies to public accounts. Yet a long-standing architectural boundary catches private-account users off guard: <strong>media CDN URLs are unauthenticated</strong>.</p>
<p>When you upload an image or video inside a Protected post, X stores the file on content delivery hosts like <code>pbs.twimg.com/media/...</code> or <code>video.twimg.com/...</code>. While X's API refuses to serve the tweet JSON to outsiders, the CDN URL itself uses an unguessable asset ID rather than per-viewer session cookies or short-lived signed tokens. Consequently:</p>
<ul>
  <li>If an approved follower right-clicks <em>Copy image address</em>, downloads and shares the asset URL, or embeds the direct <code>pbs.twimg.com</code> link in a Discord/Slack channel, <strong>anyone on the internet can fetch that raw photo or video without logging into X</strong>.</li>
  <li>Even deleting a Protected post does not always flush CDN edge caches immediately across global PoPs.</li>
  <li>Never post sensitive IDs, personal photos, or internal screenshots to a Protected X account assuming the padlock acts like end-to-end encryption—strip metadata beforehand using our <a href="/how-to/how-to-strip-exif-gps-location-metadata-photos-videos-before-sharing">EXIF and GPS scrubbing guide</a> and keep truly confidential files off social platforms entirely.</li>
</ul>

<h2>Locking Down Discoverability, Ad Personalization &amp; Grok Data Sharing</h2>
<p>Beyond Lists and Protected media, X aggregates email/phone hashes, off-site ad pixels, and AI training inputs by default. Walk through <strong>Settings and support &rarr; Settings and privacy &rarr; Privacy and safety</strong> to lock down each layer:</p>

<h3>1. Cut Off Contact-Based Discoverability</h3>
<ul>
  <li>Open <strong>Discoverability and contacts</strong>.</li>
  <li>Disable <strong>Let people who have your email address find you on X</strong>.</li>
  <li>Disable <strong>Let people who have your phone number find you on X</strong>.</li>
  <li>Tap <strong>Manage contacts</strong> and choose <strong>Remove all contacts</strong> so previously uploaded address books are purged from X's friend-suggestion graph.</li>
</ul>

<h3>2. Purge Ad Personalization &amp; Off-X Tracking</h3>
<ul>
  <li>Open <strong>Ads preferences</strong> and toggle <strong>Personalized ads</strong> to <strong>OFF</strong>.</li>
  <li>Open <strong>Interests</strong> inside <em>Content you see</em> and manually uncheck dozens of algorithmically inferred interest tags (ranging from financial products to political topics) derived from past bookmarks and dwell time.</li>
  <li>Open <strong>Data sharing with business partners</strong> and <strong>Inferred identity</strong>, toggling both <strong>OFF</strong> so external advertisers cannot stitch your mobile device ID or browser session to your X handle.</li>
</ul>

<h3>3. Harden Security, Grok AI &amp; Calling Relay Boundaries</h3>
<p>Finish your X lockdown by checking the platform's adjacent exposure vectors we document in dedicated guides:</p>
<ul>
  <li>Disable Grok AI training and public post licensing via our <a href="/social/x-twitter-grok-ai-scraping-opt-out-privacy-guide">X Grok AI opt-out guide</a>.</li>
  <li>Prevent peer-to-peer WebRTC IP leaks during X audio/video calls by enforcing <strong>Always use relay</strong> in our <a href="/social/x-twitter-audio-video-calling-ip-address-leak-relay-setting-guide">X calling IP leak defense tutorial</a>.</li>
  <li>Replace vulnerable SMS codes with FIDO2 hardware keys or TOTP apps via our <a href="/social/x-twitter-two-factor-hardware-key-dm-encryption-privacy-audit">X two-factor and DM security audit</a>.</li>
  <li>Break cross-platform handle correlation using our <a href="/social/doxxing-osint-defense-checklist-social-media-username-hygiene">anti-doxxing username hygiene checklist</a>, and strip referral tags via our <a href="/social/creator-link-in-bio-trackers-linktree-utm-referral-privacy-audit">link-in-bio UTM tracker audit</a>.</li>
</ul>

<h2>X Privacy Verification Summary</h2>
<p>Before closing Settings, confirm these five non-negotiable settings are active: all research Lists set to <strong>Private</strong>, Discoverability by phone and email <strong>OFF</strong>, Personalized ads and Business Partner sharing <strong>OFF</strong>, Grok data sharing <strong>OFF</strong>, and Audio/Video calling restricted or set to <strong>Always use relay</strong>. Remember that even with Likes hidden, every Bookmark and prolonged read still shapes X's internal profile of your account—keep sensitive browsing in a logged-out private container or RSS/Nitter-style reader whenever strict separation matters.</p>

<h2>Inspecting Your X Data Archive for Historical Likes &amp; Ad Telemetry</h2>
<p>Even though public profile visitors no longer see your Likes tab, X still maintains a complete historical ledger inside your downloadable account archive. Navigate to <strong>Settings and privacy &rarr; Your account &rarr; Download an archive of your data</strong> (which requires password and 2FA re-verification and takes roughly 24 hours to compile).</p>
<p>Once extracted, open the local <code>data/</code> directory inside a browser or inspect the JavaScript/JSON payload files directly in a terminal:</p>
<ul>
  <li><code>data/like.js</code>: Lists every historical post ID and full text snippet you ever liked—proving that private UI removal did not erase backend interaction history.</li>
  <li><code>data/ad-impressions.js</code> &amp; <code>data/ad-engagements.js</code>: Reveals which advertiser handles paid to target your session, the exact matching criteria (keyword, lookalike audience, follower-of-account targeting, or inferred interest), and timestamps.</li>
  <li><code>data/personalization.js</code>: Exposes the complete array of inferred demographic segments, language vectors, and advertiser audience lists linked to your X account ID.</li>
  <li><code>data/ip-audit.js</code>: Logs recent login and session refresh IP addresses alongside client user agents—essential for spotting unauthorized third-party OAuth apps or session-token reuse.</li>
</ul>
<p>If your <code>personalization.js</code> file lists hundreds of off-brand interests or uploaded advertiser email lists, combine the Ad preferences reset above with deleting stale third-party OAuth permissions under <strong>Security and account access &rarr; Apps and sessions &rarr; Connected apps</strong>. Legacy analytics dashboards, cross-posting bots, and dead giveaway sites authorized years ago frequently retain read/write API scopes long after you stopped using them.</p>

<h2>Algorithmic Signal Weights: Why Bookmarks Carry Heavy Distribution Power</h2>
<p>In X's published recommendation pipeline (the Heavy Ranker neural network), passive scrolling yields tiny scores compared to explicit intent actions. A single Bookmark, thread expansion (<em>Detail Expand</em>), or 10-second video dwell signals high-value relevance—not only boosting similar topics into your own <em>For You</em> timeline, but also influencing which accounts appear in your <em>Who to follow</em> suggestions and which political or financial ad clusters bid on your impressions. Treating Bookmarks as an invisible vault works fine for hiding saves from followers, yet it actively trains X's profiling graph unless you export important links to a local bookmark manager and clear sensitive saves periodically.</p>

<h2>Safe Research Workflow Without Contaminating Your Identity</h2>
<p>If you monitor breaking news, controversial researchers, or competitors on X without wanting your main account's algorithmic profile, author notifications, or List memberships tied to those topics, adopt a clean separation habit:</p>
<ol>
  <li><strong>Never Like From Research Accounts:</strong> Remember that Likes still notify authors directly on their own posts—rely strictly on Private Lists or logged-out inspection instead.</li>
  <li><strong>Keep Sensitive Saves Off X Servers:</strong> Instead of accumulating hundreds of sensitive X Bookmarks inside your account graph, copy post URLs into an offline markdown note or local read-it-later archive and delete the X Bookmark afterward.</li>
  <li><strong>Audit Protected Media Before Sharing:</strong> Because <code>pbs.twimg.com/media/&lt;id&gt;?format=jpg&amp;name=orig</code> and <code>video.twimg.com</code> CDN assets require no authentication header once copied, treat any image uploaded to X—even behind a Protected padlock—as semi-public if any approved follower can copy the asset URL or screenshot it.</li>
</ol>""",
    },
    {
        "id": 780,
        "slug": "bluesky-custom-feeds-starter-packs-firehose-public-data-realities",
        "title": "Bluesky Public Data Reality: AT Protocol Firehose, Starter Packs & Custom Feeds",
        "metaTitle": "Bluesky Privacy Reality: Firehose, Starter Packs & Public Data",
        "metaDescription": "Understand Bluesky AT Protocol public data rules: every post, follow, mute list & Starter Pack hits the open Firehose. Opt-out limits and domain handle OPSEC.",
        "metaKeywords": "bluesky firehose public data, bluesky starter packs privacy, at protocol firehose scraping, bluesky logged out visibility opt out, bluesky mute list block public, bluesky custom domain handle privacy, bluesky vs mastodon privacy",
        "description": "Users migrating sensitive communities from X or private Discords to Bluesky frequently mistake its friendly interface for traditional social privacy controls. Architecturally, Bluesky and the AT Protocol operate as a global public broadcast ledger: every single post, reply, like, follow graph, Starter Pack inclusion, and individual account block record published through a Personal Data Server streams live across the unauthenticated Relay Firehose as signed IPLD CAR files. This guide explains how third-party archivers scrape the Firehose in real time, why blocks and mute lists are publicly inspectable, what logged-out visibility opt-outs actually block, and how to verify custom domain handles safely.",
        "excerpt": "Before moving sensitive activism, hobbyist, or whistleblower communities onto Bluesky, understand one non-negotiable architectural truth: the AT Protocol has zero concept of Protected accounts or Followers-only posts. Every post, reply, like, follow, Starter Pack, and block record you emit streams in real time across the public Relay Firehose, where anyone can archive signed JSON and CAR repositories permanently. Even blocking an account creates a public graph record anyone can query. Learn how the AT Protocol Firehose exposes your social graph, the limits of logged-out visibility and Starter Pack controls, and how to verify custom domain handles without leaking registrar or server metadata.",
        "publishedAt": "2026-12-13T02:35:00.000Z",
        "updatedAt": "2026-12-13T02:35:00.000Z",
        "category": CATEGORY,
        "tags": ["Bluesky", "AT Protocol", "Firehose Privacy", "Starter Packs", "Decentralized Social", "OSINT Defense"],
        "author": DEEPAK,
        "altImage": "Diagram illustrating how Bluesky PDS records broadcast through the public AT Protocol Relay Firehose to custom feeds, third-party scrapers, and public graph indexers",
        "svg_badge": "BLUESKY ARCHITECTURE",
        "svg_title_1": "Bluesky Public Data Reality",
        "svg_title_2": "Firehose, Feeds & Starter Packs",
        "svg_sub_1": "Every post, follow, Starter Pack, and block record hits the open AT Protocol",
        "svg_sub_2": "Relay Firehose in real time—learn scraping mechanics and real opt-out limits.",
        "svg_cards": [
            {
                "title": "Public Firehose",
                "sub": "Unauthenticated Stream",
                "b1": "Every post & reply is public",
                "b2": "No Followers-only post mode",
                "b3": "Third-party CAR archive bots",
            },
            {
                "title": "Open Social Graph",
                "sub": "Blocks & Starter Packs",
                "b1": "app.bsky.graph.block is open",
                "b2": "Starter Packs map communities",
                "b3": "Custom feeds filter raw stream",
            },
            {
                "title": "Practical Controls",
                "sub": "Visibility & Domain DNS",
                "b1": "Logged-out opt-out = polite tag",
                "b2": "Leave Starter Packs via block",
                "b3": "Hide WHOIS on domain handles",
            },
        ],
        "diagram_title": "AT Protocol Firehose: Why Every Bluesky Record Is Public",
        "diagram_subtitle": "How Personal Data Servers push signed commits to global WebSocket indexers and scrapers",
        "diagram_takeaway": "Treat every Bluesky post, like, and block as permanently public—never use it for private talk.",
        "diagram_steps": [
            {
                "title": "1. PDS Commit",
                "line1": "User writes post or block",
                "line2": "Signed into IPLD Merkle tree",
                "metric": "Public Repo Record",
            },
            {
                "title": "2. Relay Firehose",
                "line1": "subscribeRepos WebSocket",
                "line2": "Streams JSON/CAR globally",
                "metric": "Zero Auth Required",
            },
            {
                "title": "3. Open Consumers",
                "line1": "Custom Feeds & AppViews",
                "line2": "Scrapers & OSINT archivers",
                "metric": "Instant Copy Outside App",
            },
            {
                "title": "4. Mitigation Steps",
                "line1": "Separate sensitive alt DID",
                "line2": "Domain DNS TXT privacy check",
                "metric": "Controlled Public Persona",
            },
        ],
        "faq": [
            {
                "title": "Can I make my Bluesky account private or restrict posts to Followers Only?",
                "description": "No. Unlike Mastodon's Followers-only visibility or X's Protected posts mode, the AT Protocol currently stores all standard repository records (posts, replies, likes, reposts, follows, lists, and blocks) as publicly readable data on your Personal Data Server and broadcasts them over the Relay Firehose. Only Bluesky's newer Chat DMs bypass the public Firehose."
            },
            {
                "title": "Are my Bluesky blocks and mute lists actually private?",
                "description": "Individual account blocks (app.bsky.graph.block) and public moderation lists are stored openly in your public AT Protocol repository and streamed on the Firehose—anyone can inspect who you blocked using third-party tools like ClearSky. Only private single-account mutes made inside the official client (not shared mute lists) remain stored privately off-repo on the AppView."
            },
            {
                "title": "What does Bluesky's Logged-out visibility toggle actually prevent?",
                "description": "Enabling Request that other apps discourage showing your account to logged-out users attaches the !no-unauthenticated self-label to your profile. Cooperative web apps like bsky.app hide your profile from unauthenticated browsers and search engines, but it is purely advisory—third-party Firehose scrapers can ignore the label and read your public PDS records anyway."
            },
            {
                "title": "Can I remove myself from someone else's Bluesky Starter Pack?",
                "description": "Bluesky does not have a direct Remove me from Starter Pack button, because Starter Packs are public list records owned by the creator. However, blocking the Starter Pack creator severs your visibility inside that pack's preview and prevents them from adding your DID to future lists."
            },
            {
                "title": "Does verifying a custom domain handle on Bluesky expose my personal identity?",
                "description": "It can if your domain lacks WHOIS privacy or shares hosting infrastructure with your real name. Verification requires placing your DID inside a public DNS TXT record (_atproto.yourdomain.com) or an HTTPS well-known JSON file—both easily queried by anyone—so use registrar WHOIS privacy and a clean domain if maintaining pseudonymity."
            }
        ],
        "html": r"""<p class="lead">As communities leave X and legacy social platforms for Bluesky, many assume decentralized networking automatically brings stronger privacy. That assumption can expose vulnerable groups overnight. Unlike Mastodon <em>Followers-only</em> posts or X <em>Protected</em> profiles, Bluesky and the underlying <strong>AT Protocol</strong> operate as an intentionally open public broadcast architecture: every post, reply, like, follow, <strong>Starter Pack</strong> membership, and individual account block written to your Personal Data Server (PDS) streams live across the unauthenticated <strong>Relay Firehose</strong>. Before trusting Bluesky with sensitive discussions, understand how real-time JSON/CAR scraping works, why blocks are public records, and where opt-outs stop.</p>

<figure class="my-6"><img src="/posts/bluesky-custom-feeds-starter-packs-firehose-public-data-realities-diagram.svg" alt="Diagram illustrating how Bluesky PDS records broadcast through the public AT Protocol Relay Firehose to custom feeds, third-party scrapers, and public graph indexers" width="1200" height="460" /><figcaption>How every non-DM action on Bluesky flows from your PDS into the public Relay Firehose and external indexers.</figcaption></figure>

<h2>The AT Protocol Firehose: 100% Public by Architectural Design</h2>
<p>In our earlier architectural walkthrough of <a href="/social/bluesky-at-protocol-federated-identity-pds-setup-guide">Bluesky Personal Data Servers and DID rotation</a>, we examined how decoupling identity from hosting gives users portability. The trade-off for that portability is radical transparency across the global repository layer.</p>
<p>Every action you take outside direct messages (which use separate AppView chat infrastructure) is written as an immutable record in your Merkle Search Tree repository and pushed in real time over the <code>com.atproto.sync.subscribeRepos</code> WebSocket—popularly called the <strong>Firehose</strong> (alongside its lighter JSON wrapper, <strong>Jetstream</strong>). Any developer, data broker, AI scraper, or OSINT analyst can open a free WebSocket connection without even creating a Bluesky account and capture every public event worldwide.</p>

<pre><code># Example: Listening to the public AT Protocol Jetstream firehose (zero auth required)
websocat "wss://jetstream2.us-east.bsky.network/subscribe?wantedCollections=app.bsky.feed.post&amp;wantedCollections=app.bsky.graph.block" | head -n 5

# Or pulling any user's entire historical repository as a signed CAR archive:
curl -s "https://bsky.social/xrpc/com.atproto.sync.getRepo?did=did:plc:YOUR_TARGET_DID" -o user_repo.car</code></pre>

<p>Notice the second command: even if a scraper missed the live Firehose when you posted two years ago, calling <code>com.atproto.sync.getRepo</code> downloads your entire cryptographic CAR archive from your PDS in seconds. Deleting a post removes it from future repo snapshots and cooperative AppViews, but any third-party indexer that already consumed the live WebSocket commit keeps a permanent copy.</p>

<h2>Bluesky vs. Mastodon vs. X: Privacy Control Comparison</h2>
<p>To avoid dangerous mismatches between mental models and protocol reality, compare Bluesky's actual enforcement boundaries against Mastodon and X before migrating any private or semi-private group:</p>

<table>
  <thead>
    <tr>
      <th>Feature / Record Type</th>
      <th>Bluesky (AT Protocol)</th>
      <th>Mastodon (ActivityPub)</th>
      <th>X (Protected Mode)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Followers-Only / Locked Posts</strong></td>
      <td>Does not exist (all posts public)</td>
      <td>Supported (delivered only to approved followers)</td>
      <td>Supported (API timeline gated to followers)</td>
    </tr>
    <tr>
      <td><strong>Individual Account Blocks</strong></td>
      <td><strong>Public record</strong> in repo (<code>app.bsky.graph.block</code>)</td>
      <td>Private to your instance database</td>
      <td>Private (target sees block when visiting profile)</td>
    </tr>
    <tr>
      <td><strong>Mute Lists vs. Private Mutes</strong></td>
      <td>Mute Lists are public; single-account mutes are private</td>
      <td>Private to your instance</td>
      <td>Private muted words &amp; accounts</td>
    </tr>
    <tr>
      <td><strong>Real-Time Global Stream</strong></td>
      <td>Yes (unauthenticated global Firehose)</td>
      <td>No unified global unauthenticated archive</td>
      <td>Rate-limited paid API</td>
    </tr>
    <tr>
      <td><strong>Direct Messages</strong></td>
      <td>Server-stored (not E2EE, excluded from Firehose)</td>
      <td>Public-key/plaintext mention posts (not E2EE)</td>
      <td>Standard DMs plaintext; optional E2EE beta</td>
    </tr>
  </tbody>
</table>

<h2>Why Blocks, Starter Packs &amp; Custom Feeds Leak Social Graphs</h2>
<p>Three uniquely Bluesky features routinely surprise newcomers who expect traditional social-network discretion:</p>

<h3>1. Your Block List Is Publicly Scrapable</h3>
<p>Because Bluesky relies on decoupled AppViews rather than one central database, your blocks must live inside your portable repository so any Bluesky client respects them. As a result, <code>app.bsky.graph.block</code> records broadcast on the Firehose. Anyone can query public tracker sites (such as ClearSky) to see exactly which accounts you blocked and which accounts blocked you—turning personal boundary-setting into public OSINT telemetry.</p>
<p>By contrast, muting an individual account (<strong>Profile &rarr; Three dots &rarr; Mute account</strong>) stays off-repo inside Bluesky's private AppView preferences. However, subscribing to or creating a shared <strong>Moderation/Mute List</strong> publishes that list publicly, as explained in our <a href="/social/bluesky-custom-moderation-labelers-ozone-mutelists-privacy-guide">Bluesky labelers and mute list guide</a>.</p>

<h3>2. Starter Packs Map Entire Communities in One Graph</h3>
<p><strong>Starter Packs</strong> bundle up to 150 accounts and custom feeds into a one-click onboarding link. While great for growth, bad actors and scrapers use Starter Packs as pre-labeled directories to harvest tightly knit activist, journalist, or niche professional clusters at scale. Because you do not receive a pre-approval prompt before someone adds you to a Starter Pack, check your notifications or search your handle periodically—blocking the Starter Pack creator removes your account from active pack rendering.</p>

<h3>3. Custom Feeds Index Every Keyword Without Opt-In</h3>
<p>Custom Feeds work by subscribing to the Relay Firehose and filtering posts by keywords, regex patterns, hashtags, or user lists. Any public post containing a niche phrase or hashtag automatically flows into dozens of third-party Feed Generator databases outside Bluesky PBC's control—even if you never subscribed to or heard of those feeds.</p>

<h2>What Logged-Out Visibility &amp; Search Opt-Outs Actually Do</h2>
<p>Inside <strong>Settings &rarr; Privacy and security</strong>, Bluesky provides a toggle labeled <strong>Logged-out visibility</strong> (<em>Discourage apps from showing my account to logged-out users</em>). Understanding its exact technical boundary prevents false confidence:</p>
<ul>
  <li>Turning this setting OFF writes a self-label (<code>!no-unauthenticated</code>) onto your profile record.</li>
  <li>Cooperative clients like <code>bsky.app</code> honor the label by showing a <em>Sign in to view</em> gate to logged-out visitors and adding <code>noindex</code> directives for Google and Bing crawlers.</li>
  <li><strong>It is strictly a polite advisory signal—not an access-control lock.</strong> Any logged-in burner account, third-party Firehose listener, or direct <code>getRepo</code> HTTP request still reads your posts verbatim.</li>
</ul>

<div class="callout"><strong>Best Practice for Sensitive Topics:</strong> If your community requires genuine follower-gated posts, evaluate a trusted Mastodon server with Authorized Fetch enabled (see our <a href="/social/mastodon-fediverse-authorized-fetch-dm-plaintext-security-realities">Mastodon privacy realities guide</a>) or move private group coordination entirely to Signal (<a href="/social/signal-private-groups-sealed-sender-cryptography-guide">Signal private groups guide</a>).</div>

<h2>Verifying Custom Domain Handles Without Doxxing Yourself</h2>
<p>Bluesky lets you swap <code>@name.bsky.social</code> for a custom domain like <code>@name.dev</code> by adding a DNS TXT record (<code>_atproto.name.dev</code>) or hosting a file at <code>/.well-known/atproto-did</code>. While custom handles defeat impersonation, careless DNS configuration creates subtle OSINT leaks:</p>
<ol>
  <li><strong>Enable Registrar WHOIS Redaction:</strong> Check that your domain registrar enables ICANN privacy/WHOIS redaction before linking the domain to a pseudonymous Bluesky profile.</li>
  <li><strong>Prefer DNS TXT Over Self-Hosted HTTPS When Hiding Origin IPs:</strong> Hosting <code>/.well-known/atproto-did</code> on a personal VPS without Cloudflare proxy exposes your home or VPS IP address directly to anyone querying that endpoint. Placing a TXT record at Cloudflare DNS (see our <a href="/how-to/how-to-set-up-custom-domain-email-spf-dkim-dmarc-cloudflare-free">Cloudflare DNS setup guide</a>) verifies your DID cleanly without spinning up an exposed origin web server.</li>
  <li><strong>Rotate Handles Carefully:</strong> Because your permanent identity is your <code>did:plc:...</code> string, anyone tracking the PLC directory log (<code>plc.directory</code>) can view the historical chain linking your old <code>.bsky.social</code> handle to your new custom domain. If you need strict separation between a real-name domain and a pseudonymous persona, register a dedicated account and DID rather than renaming an existing handle, and audit cross-site handle links with our <a href="/social/doxxing-osint-defense-checklist-social-media-username-hygiene">anti-doxxing username checklist</a>.</li>
</ol>

<h2>The Permanent PLC Directory Audit Log &amp; Handle History</h2>
<p>Many users assume changing a Bluesky handle erases their previous persona, just like renaming a username on some legacy apps. Under AT Protocol's <code>did:plc</code> specification, every identity change—including handle swaps, signing key rotations, and Personal Data Server migrations—is appended to a public, cryptographically chained audit log hosted at <code>https://plc.directory/&lt;did&gt;/log/audit</code>.</p>
<p>Anyone can fetch that JSON array without authentication and trace every domain or <code>.bsky.social</code> alias an account ever held since day one:</p>

<pre><code># Inspect the complete public identity history of any Bluesky DID
curl -s "https://plc.directory/did:plc:z72i7hdynmk6r22z27h6tvur/log/audit" | jq '.[].operation.alsoKnownAs'</code></pre>

<p>That cryptographic auditability prevents stealth handle hijacking, yet it also means you can never retroactively sever an old handle from a new handle on the same DID. If you launched an account under your legal name and later switch to a pseudonymous domain, automated OSINT indexers already recorded the link permanently.</p>

<h2>Bluesky Chat DMs vs. Public Repository Records</h2>
<p>Bluesky's 1-on-1 Direct Messages behave differently from posts, replies, and likes, which confuses users about how private they really are:</p>
<ul>
  <li><strong>Excluded From the Firehose:</strong> Chat messages do <em>not</em> enter your AT Protocol repository and are <em>not</em> broadcast on <code>subscribeRepos</code> or Jetstream. Third-party Firehose scrapers cannot read your DMs.</li>
  <li><strong>Not End-to-End Encrypted:</strong> Messages flow through Bluesky PBC's dedicated centralized chat service (<code>api.bsky.chat</code>). While protected by TLS in transit, Bluesky PBC controls the server-side storage keys—meaning DMs can be inspected by Trust &amp; Safety moderation on abuse reports or subpoenaed under legal process.</li>
  <li><strong>Chat Restriction Controls:</strong> Under <strong>Chat &rarr; Chat settings</strong>, restrict <em>Allow new messages from</em> to <strong>People I follow</strong> or <strong>No one</strong> so unsolicited phishing links and spam bots cannot open DM threads against your account.</li>
</ul>

<h2>Third-Party Clients, App Passwords &amp; Feed Generator Telemetry</h2>
<p>Because Bluesky encourages open-source third-party clients, cross-posters, and analytics dashboards, account hygiene depends heavily on how you authorize external tools:</p>
<ol>
  <li><strong>Use Scoped App Passwords Only:</strong> Never enter your primary account password into third-party clients, bots, or scheduling tools. Generate dedicated <strong>App Passwords</strong> under <strong>Settings &rarr; Privacy and security &rarr; App passwords</strong>, leave <em>Allow access to your direct messages</em> unchecked unless strictly required, and revoke unused tokens immediately.</li>
  <li><strong>Understand Custom Feed Request Metadata:</strong> Whenever you open a third-party Custom Feed inside the Bluesky app, your client sends a signed JWT header containing your DID to that independent Feed Generator server so it can personalize or paginate results. Choose reputable community-run feeds when privacy matters, since a malicious Feed Generator operator logs which DIDs refresh their feed and when.</li>
  <li><strong>Audit Media Alt-Text &amp; Image Metadata:</strong> Although Bluesky's PDS strips standard camera EXIF GPS tags during image upload processing, screenshots, document photos, and embedded text inside alt-text fields remain searchable across custom feeds and AppViews forever—review attachments carefully before hitting Post.</li>
</ol>

<h2>Deleting Posts vs. Account Tombstoning Across Federated Relays</h2>
<p>Deleting an individual post or deactivating your Bluesky account does not work like purging a centralized SQL database. When you delete a post in the official client, your PDS removes the record from your live Merkle Search Tree and emits a deletion commit over the Firehose. Cooperative AppViews (like <code>bsky.app</code>) and ethical Feed Generators honor that commit within seconds, clearing the post from search and timelines.</p>
<p>However, independent third-party Firehose archivers, AI dataset scrapers, and OSINT mirrors outside Bluesky PBC's control face zero technical enforcement forcing them to delete previously ingested CAR blocks. Similarly, permanently deleting an account triggers <strong>account tombstoning</strong> on <code>plc.directory</code>—revoking signing keys and signaling relays to drop your repo—yet historical snapshots already saved by external WebSocket consumers remain intact. Treat every Bluesky post as irreversible public speech before publishing.</p>""",
    },
    {
        "id": 781,
        "slug": "slack-google-chat-employee-monitoring-compliance-exports-privacy",
        "title": "Slack & Google Chat Privacy Reality: Compliance Exports, Vault & Legal Holds",
        "metaTitle": "Slack & Google Chat Privacy: Compliance Exports & Vault Audits",
        "metaDescription": "Understand workplace chat privacy in Slack Business+/Grid, Google Chat Vault, and Microsoft Teams: why DMs aren't E2EE, Discovery APIs, edits, and Legal Holds.",
        "metaKeywords": "slack compliance export private dm, google workspace chat vault retention, slack discovery api deleted messages, workplace chat ediscovery legal hold, slack enterprise grid privacy, google chat history off vault, separate work personal browser profiles",
        "description": "Employees frequently assume 1-on-1 Slack DMs, audio huddles, and private channels enjoy consumer-app privacy. Across Slack Business+, Slack Enterprise Grid, Google Workspace Chat Vault, and Microsoft Teams Purview, workspace communications are never end-to-end encrypted against your employer. Paid compliance tiers and Discovery APIs automatically capture public channels, private channels, direct messages, edited revisions, deleted messages, and emoji reactions for HR or eDiscovery exports. Learn how Google Vault retention overrides Chat History OFF settings, how Retention Policies differ from Legal Holds, and why separating corporate accounts from personal browsers and devices protects your privacy.",
        "excerpt": "Workplace chat apps look casual, leading employees to treat 1-on-1 Slack DMs, quick huddles, and History-OFF Google Chat threads like private Signal conversations. In reality, Slack Business+, Slack Enterprise Grid, Google Workspace Vault, and Microsoft Teams are built for corporate compliance—not end-to-end encryption. Workspace owners can enable Corporate Exports, Discovery API archiving, and eDiscovery Legal Holds that silently log edited message revisions, deleted posts, shared files, and emoji reactions across private channels and DMs. Understand exactly what retention vs Legal Holds capture, the Google Chat History-OFF trap, and how to isolate work accounts cleanly from personal devices.",
        "publishedAt": "2026-12-13T02:25:00.000Z",
        "updatedAt": "2026-12-13T02:25:00.000Z",
        "category": CATEGORY,
        "tags": ["Workplace Privacy", "Slack Enterprise", "Google Vault", "eDiscovery", "Corporate Compliance", "Device Isolation"],
        "author": DEEPAK,
        "altImage": "Comparison flow showing how Slack Discovery API, Google Workspace Vault, and Legal Holds archive private DMs, message edits, and deleted drafts for compliance exports",
        "svg_badge": "WORKPLACE PRIVACY",
        "svg_title_1": "Slack & Google Chat Privacy",
        "svg_title_2": "Compliance Exports & Legal Holds",
        "svg_sub_1": "Why private DMs, huddles & History-OFF chats are never E2EE, how Discovery",
        "svg_sub_2": "APIs log edits and deletions, and how to isolate work from personal devices.",
        "svg_cards": [
            {
                "title": "Zero E2EE Design",
                "sub": "TLS Only, Org Keys",
                "b1": "Private DMs & channels readable",
                "b2": "Slack Enterprise Discovery API",
                "b3": "Google Vault retains all Spaces",
            },
            {
                "title": "Edits & Legal Hold",
                "sub": "Hidden Archive Snapshots",
                "b1": "Logs pre-edit & deleted text",
                "b2": "Emoji reactions & file shares",
                "b3": "Hold overrides 24h auto-purge",
            },
            {
                "title": "Strict Isolation",
                "sub": "Work & Personal Split",
                "b1": "Separate browser profiles",
                "b2": "No work MDM on personal PC",
                "b3": "Off-work talks on Signal only",
            },
        ],
        "diagram_title": "Workplace Chat Compliance Pipeline: Slack, Google Vault & Teams",
        "diagram_subtitle": "How Discovery APIs and Legal Holds archive private DMs, edits, and deletions silently",
        "diagram_takeaway": "Assume every message, edit, and reaction on an employer workspace is permanently exportable.",
        "diagram_steps": [
            {
                "title": "1. Employee Sends DM",
                "line1": "Private channel or 1:1 DM",
                "line2": "Edited or deleted later",
                "metric": "No End-to-End Encryption",
            },
            {
                "title": "2. Compliance Hook",
                "line1": "Slack Discovery API stream",
                "line2": "Google Vault / M365 Purview",
                "metric": "Logs Revisions & Files",
            },
            {
                "title": "3. Retention vs Hold",
                "line1": "Standard purge vs Legal Hold",
                "line2": "Hold freezes deletes silently",
                "metric": "Zero User Notification",
            },
            {
                "title": "4. Clean Separation",
                "line1": "Separate work browser profile",
                "line2": "Personal E2EE off-company",
                "metric": "Strict Identity Boundary",
            },
        ],
        "faq": [
            {
                "title": "Can my employer read private 1-on-1 DMs and private channels in Slack?",
                "description": "Yes, depending on the workspace tier and settings. On Slack Business+ (with Corporate Exports approved) and Slack Enterprise Grid (via the Discovery API), Primary Owners and Compliance Admins can export all public channels, private channels, and 1-on-1 or group DMs—including edited and deleted message versions if retention logging is turned on."
            },
            {
                "title": "Does Google Chat History OFF actually prevent Google Workspace admins from seeing messages?",
                "description": "Only partially, and never if a Google Vault Retention Rule or Legal Hold covers your account. While History OFF stops messages from appearing in your personal Gmail chat archive after 24 hours, Google Vault retention policies or active eDiscovery Matters can still preserve those messages transparently for compliance searches."
            },
            {
                "title": "Are Slack Huddles or Google Meet calls recorded automatically without notice?",
                "description": "Live Slack Huddles and Google Meet audio/video streams are not silently archived unless recording, transcription, or third-party AI note-taker bots are explicitly started—in which case participants see a visible recording or transcription banner. However, any text chat messages, links, and files pasted inside the huddle thread or Meet sidebar are logged like standard messages."
            },
            {
                "title": "Will I receive a notification if HR or Legal puts my Slack or Google Chat account on a Legal Hold?",
                "description": "No. In both Slack Enterprise Grid, Google Workspace Vault, and Microsoft 365 Purview, Legal Holds are applied silently on the backend by compliance administrators. There is no UI badge or alert shown to the employee, and deleted messages continue vanishing from your screen while remaining preserved in the eDiscovery archive."
            },
            {
                "title": "Can a company monitor my personal browser tabs if I log into Slack or Google Chat on my home PC?",
                "description": "Logging into Slack or Google Workspace inside a web browser on an unmanaged personal device does not let your employer see unrelated browser tabs or local files. However, signing into a managed Chrome Sync work profile, installing company MDM agents, or allowing enterprise browser extensions gives IT visibility into managed profile history and extensions—always separate work and personal browsers."
            }
        ],
        "html": r"""<p class="lead">Workplace messaging apps feel informal, fooling employees into treating 1-on-1 Slack DMs, audio huddles, and <em>History OFF</em> Google Chat threads like private consumer chats. Across <strong>Slack Business+</strong>, <strong>Slack Enterprise Grid</strong>, <strong>Google Workspace Chat Vault</strong>, and <strong>Microsoft Teams Purview</strong>, corporate messages are <strong>never end-to-end encrypted</strong> against your employer. Compliance architectures like Slack's Discovery API and Google Vault continuously log private channels, direct messages, edited revisions, deleted texts, shared files, and even emoji reactions without alerting end users. Understanding retention policies versus silent Legal Holds—and separating work accounts from personal browsers—prevents costly professional missteps.</p>

<figure class="my-6"><img src="/posts/slack-google-chat-employee-monitoring-compliance-exports-privacy-diagram.svg" alt="Comparison flow showing how Slack Discovery API, Google Workspace Vault, and Legal Holds archive private DMs, message edits, and deleted drafts for compliance exports" width="1200" height="460" /><figcaption>How workplace compliance engines intercept DMs, edits, and deletions independently of user-facing chat UI.</figcaption></figure>

<h2>Why Workplace Chat Is Never End-to-End Encrypted</h2>
<p>Consumer messengers like Signal encrypt payloads on your device so servers never hold readable keys. Enterprise collaboration suites invert that trust model intentionally to satisfy financial, healthcare, and legal discovery laws (FINRA, HIPAA, GDPR, and civil litigation holds): traffic is encrypted in transit via TLS and at rest with keys controlled by the workspace vendor or your company's Enterprise Key Management (EKM).</p>
<p>In our earlier look at <a href="/social/microsoft-teams-workplace-read-receipts-activity-status-telemetry">Microsoft Teams and Slack presence telemetry</a>, we examined active status and read-receipt signals. Beneath those surface indicators sits the real compliance layer—what legal and HR teams actually pull during audits, disputes, or offboarding reviews:</p>

<table>
  <thead>
    <tr>
      <th>Platform &amp; Tier</th>
      <th>Private DMs &amp; Channels Exported?</th>
      <th>Edits &amp; Deleted Messages Kept?</th>
      <th>How Admins Access Logs</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Slack Free / Pro</strong></td>
      <td>Public channels by default; DMs only via legal process/approval</td>
      <td>Only if workspace upgrades or applies retention settings</td>
      <td>Standard Export (public only) or Slack-approved export</td>
    </tr>
    <tr>
      <td><strong>Slack Business+</strong></td>
      <td><strong>Yes</strong> (once Corporate Exports enabled by Slack)</td>
      <td><strong>Yes</strong> (if message edit/deletion logs retained)</td>
      <td>Self-serve Corporate Export ZIP in Org Settings</td>
    </tr>
    <tr>
      <td><strong>Slack Enterprise Grid</strong></td>
      <td><strong>Yes</strong> (all channels, DMs, Connect channels)</td>
      <td><strong>Yes</strong> (real-time Discovery API stream)</td>
      <td>Third-party DLP/Archiving apps (Smarsh, Global Relay)</td>
    </tr>
    <tr>
      <td><strong>Google Workspace Chat + Vault</strong></td>
      <td><strong>Yes</strong> (all 1:1 DMs, group chats, Spaces)</td>
      <td><strong>Yes</strong> (Vault Retention &amp; Holds capture History-ON &amp; often override History-OFF)</td>
      <td>Google Vault Matters search &amp; PST/MBOX export</td>
    </tr>
    <tr>
      <td><strong>Microsoft Teams (M365 E3/E5)</strong></td>
      <td><strong>Yes</strong> (private channels, 1:1 chats, meeting chat)</td>
      <td><strong>Yes</strong> (stored in hidden Exchange SubstrateHolds)</td>
      <td>Microsoft Purview eDiscovery Content Search</td>
    </tr>
  </tbody>
</table>

<h2>Slack Corporate Exports vs. Enterprise Discovery API</h2>
<p>Many workers search workspace settings, notice they are on a standard Slack plan, and wrongly assume DMs are locked down. Two specific Slack mechanisms quietly change that boundary:</p>
<ul>
  <li><strong>Corporate Exports (Business+):</strong> Workspace Primary Owners can apply to Slack to enable Corporate Exports. Once approved, workspace owners download complete JSON archives containing every public channel, private channel, and 1:1 DM—and Slack notifies workspace members via an automated Slackbot notice only if the workspace configures/triggers export transparency, or silently depending on plan policy history.</li>
  <li><strong>Discovery API (Enterprise Grid):</strong> Large companies connect Slack Enterprise Grid to external compliance vaults (like Proofpoint, Mimecast, Smarsh, or Global Relay) via the Discovery API. Every message creation, edit diff, deletion, file upload, and emoji reaction streams into the company archive within seconds. Even if you delete an embarrassing rant 30 seconds after hitting Enter, the Discovery API already ingested the original text.</li>
  <li><strong>Unsent Drafts vs. Submitted Edits:</strong> Typing into the message box without pressing Send generally stays in local client state and is not indexed in server eDiscovery—though an endpoint DLP agent on a managed laptop could screenshot or inspect local processes, as discussed in <a href="/tech/can-your-employer-see-what-you-do-on-work-laptop">what employers can see on work laptops</a>. Once submitted, every subsequent edit creates a permanent revision trail.</li>
</ul>

<h2>Google Workspace Chat &amp; The History OFF Trap</h2>
<p>Google Chat includes a prominent toggle in 1:1 DMs labeled <strong>History ON / History OFF</strong>. Turning History OFF makes messages disappear from both participants' chat windows after 24 hours—leading employees to treat it like Signal Disappearing Messages.</p>
<p>That intuition fails inside any organization using <strong>Google Workspace Enterprise / Business Plus with Google Vault</strong>:</p>
<ol>
  <li><strong>Retention Rules Override User Convenience:</strong> While Google's default Vault behavior excludes ephemeral History-OFF chats from standard archiving, admins can configure custom Vault rules or apply a <strong>Matter Legal Hold</strong> to specific users or organizational units.</li>
  <li><strong>Silent Preservation Under Legal Hold:</strong> Once an HR or Legal team places a Legal Hold on an employee's account during an investigation, severance dispute, or IP audit, messages continue vanishing from the user's screen after 24 hours while Google's backend preserves copies inside the Vault Hold container—zero warning banner ever appears.</li>
  <li><strong>Gmail &amp; Calendar Correlation:</strong> Google Vault searches across Gmail, Drive comments, Meet attendance/transcripts, and Chat Spaces simultaneously inside a single eDiscovery export.</li>
</ol>

<h2>Retention Policies vs. eDiscovery Legal Holds: Spotting the Difference</h2>
<p>To understand how long workplace messages survive, separate automated <strong>Retention Policies</strong> from targeted <strong>Legal Holds</strong>:</p>
<ul>
  <li><strong>Retention Policy (Automated Hygiene):</strong> A workspace-wide rule (e.g., <em>Purge all Slack DMs after 90 days</em> or <em>Delete Google Chat history after 180 days</em>) designed to reduce corporate legal liability. You can often spot workspace retention settings directly inside Slack under <strong>Workspace Settings &rarr; Retention &amp; Exports</strong> (many workspaces display a banner reading <em>Workspace Admins can export all messages</em> or <em>Messages in this channel are deleted after 90 days</em>).</li>
  <li><strong>eDiscovery Legal Hold (Targeted Freeze):</strong> An override applied to specific custodians or channels that suspends automated deletion indefinitely. <strong>Employees are never notified</strong> when a Legal Hold activates, and local deletion in the UI only hides the message from participants while keeping the underlying compliance snapshot intact.</li>
</ul>

<div class="callout"><strong>Practical Audit Tip:</strong> In Slack desktop, click your workspace name &rarr; <strong>Tools &amp; settings &rarr; Workspace settings</strong> (or check the workspace About page). Slack transparently discloses whether <em>Owners can export data from public channels only</em> or <em>all channels and conversations</em>—check this page on day one of any job.</div>

<h2>Work vs. Personal Isolation: Browser Profiles, Phones &amp; Off-Hours Chats</h2>
<p>Protecting personal privacy does not mean fighting employer compliance on work-owned systems—it means never mixing personal life onto corporate infrastructure in the first place:</p>
<ol>
  <li><strong>Isolate Work Web Apps in Separate Browser Profiles:</strong> If you open company Slack or Google Workspace on a personal computer, never sign into your personal Chrome or Edge profile with your corporate Google account—doing so can trigger Chrome Enterprise policy sync onto that browser profile. Follow our tutorial to <a href="/how-to/how-to-split-personal-work-chrome-firefox-profiles-containers-cleanly">split personal and work Chrome and Firefox profiles cleanly</a>.</li>
  <li><strong>Refuse Full MDM on Personal Phones When Possible:</strong> Avoid enrolling a personal smartphone into corporate Mobile Device Management (Intune, Jamf, Workspace ONE) just to check Slack on the go. If mobile access is required, use Android's isolated Work Profile / <a href="/how-to/how-to-move-apps-to-private-space-android-15-hide-banking-apps">Android Private Space</a> or request a company-issued phone.</li>
  <li><strong>Keep Truly Sensitive Conversations Off Company Tools:</strong> Union organizing, salary discussions with peers outside company oversight, medical leaves, or personal legal matters belong on personal devices over genuine end-to-end encrypted messengers—configured properly with our <a href="/social/signal-private-groups-sealed-sender-cryptography-guide">Signal private groups guide</a> and <a href="/social/signal-desktop-local-database-encryption-key-storage-forensic-risks">Signal Desktop local storage security audit</a>.</li>
</ol>

<h2>Workplace Chat OPSEC Checklist</h2>
<p>Adopt these four habits across every employer workspace:</p>
<ul>
  <li>Treat every Slack DM, huddle thread, emoji reaction, and Google Chat Space—even with <em>History OFF</em>—as a permanent HR-readable email.</li>
  <li>Inspect Slack's Workspace Settings disclosure to see whether Corporate Exports or Discovery API archiving is enabled on your plan.</li>
  <li>Never discuss personal medical, financial, or competing job search topics from a work laptop or corporate browser profile.</li>
  <li>Keep personal accounts, banking, and private chats strictly on unmanaged personal hardware separated from company SSO and VPN tunnels.</li>
</ul>

<h2>Slack Connect &amp; Cross-Organization Compliance Blind Spots</h2>
<p>A subtle compliance trap hits contractors, founders, and cross-company engineering teams using <strong>Slack Connect</strong> channels or shared Google Chat Spaces. Even if your own startup runs on Slack Free or Pro with zero Discovery API integrations, the moment you chat inside a Slack Connect channel or external DM shared with an Enterprise Grid partner, <strong>either organization's compliance tools can archive the entire conversation</strong>—including edits, deleted replies, and uploaded files—under their own corporate Discovery API policies.</p>
<p>The same rule applies to external Google Workspace Chat Spaces: the organization that owns the Space controls Google Vault retention and eDiscovery exports for every message sent inside it, regardless of whether external participants enabled personal retention limits.</p>

<h2>Verifying Browser Management &amp; Offboarding Forensics</h2>
<p>If you ever signed into a corporate Google Workspace or Microsoft 365 account inside a personal browser, verify immediately whether enterprise management policies attached silently to that browser profile:</p>
<pre><code># Check in Chromium/Chrome/Edge address bar:
chrome://management
chrome://policy

# Check in Firefox address bar:
about:policies</code></pre>
<p>If <code>chrome://management</code> displays <em>Your browser is managed by your organization</em>, your employer can push extensions, enforce DNS/proxy routing, restrict incognito mode, or audit managed-profile bookmarks and sign-ins. Create a fresh unmanaged personal profile, sign out of the work account there, and restrict work SSO strictly to its dedicated browser profile.</p>
<p>Finally, before leaving an employer, remember that personal items never belong on company Slack or Google Drive: enterprise offboarding workflows routinely trigger immediate automated OAuth session revocation, full Slack/Google Vault archive exports, and laptop image retention for 90+ days post-departure. Keeping work strictly inside isolated tools ensures your exit leaves zero personal exposure behind.</p>

<h2>Workspace AI Summarizers, Bots &amp; Third-Party App Scopes</h2>
<p>Modern enterprise suites add another visibility layer beyond human HR audits: automated <strong>workspace bots, webhook integrations, and AI search assistants</strong> (such as Slack AI, Google Gemini in Workspace, and Microsoft 365 Copilot).</p>
<ul>
  <li><strong>Channel Summarize &amp; RAG Indexing:</strong> Enterprise AI assistants respect existing channel permissions during normal chat prompts—meaning a coworker cannot ask Slack AI to summarize a private DM they are not in—yet any third-party workflow app, Zapier hook, or compliance DLP connector installed by an administrator with <code>channels:history</code>, <code>im:history</code>, or <code>mpim:history</code> OAuth scopes can ingest messages directly into external analytics pipelines.</li>
  <li><strong>Inspect Workspace Apps Regularly:</strong> In Slack, click <strong>Apps</strong> in the sidebar or inspect channel integrations under <strong>Channel Details &rarr; Integrations</strong> to see which bots and external webhooks sit inside private channels. Even a harmless-looking standup bot or Jira sync connector records every matching message or slash command into external vendor logs.</li>
  <li><strong>Verify Mobile Notification Previews:</strong> Even when your company disables full eDiscovery exports, leaving sensitive work Slack or personal Signal messages displayed in full on a shared lock screen or synced smartwatch exposes threads physically—configure OS lock-screen notifications to hide sensitive message content while unlocked only.</li>
</ul>""",
    },
]


def main():
    svg_errs = check_svg_limits(POSTS)
    meta_errs = check_meta_and_word_counts(POSTS)
    if svg_errs or meta_errs:
        sys.exit(1)
    save_batch(POSTS, PLANNED_ROUTES)
    print("ALL 5 SOCIAL POSTS (#777-#781) GENERATED AND SAVED CLEANLY.")


if __name__ == "__main__":
    main()
