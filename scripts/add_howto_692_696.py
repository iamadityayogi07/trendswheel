import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rich_post_helper import save_batch, strip_tags, count_words

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(os.path.join(ROOT, "scripts", "planned_routes_60_howto_tech.json"), encoding="utf-8") as fp:
    PLANNED_ROUTES = json.load(fp)

CATEGORY = {"name": "How-To", "slug": "how-to"}
ADITYA = {"name": "Aditya Yogi", "slug": "aditya-yogi"}
DEEPAK = {"name": "Deepak Singh", "slug": "deepak-singh"}


def check_svg_limits(posts):
    """Validate featured and diagram SVG string lengths against layout bounds."""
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
    """Enforce SEO metadata bounds, zero double quotes in headings, and word count targets."""
    errs = []
    for p in posts:
        pid = p["id"]
        if '"' in p["title"]: errs.append(f"{pid} title contains double quotes")
        if '"' in p["metaTitle"]: errs.append(f"{pid} metaTitle contains double quotes")
        if '"' in p["metaDescription"]: errs.append(f"{pid} metaDescription contains double quotes")
        if "<h1" in p["html"].lower() and '"' in "".join(re.findall(r"<h1[^>]*>.*?</h1>", p["html"], re.I | re.S)):
            errs.append(f"{pid} h1 contains double quotes")
        if "<aside" in p["html"].lower(): errs.append(f"{pid} html contains <aside>")
        if not (50 <= len(p["metaTitle"]) <= 68): errs.append(f"{pid} metaTitle len {len(p['metaTitle'])} not in 50-68")
        if not (145 <= len(p["metaDescription"]) <= 160): errs.append(f"{pid} metaDescription len {len(p['metaDescription'])} not in 145-160")
        desc_w = len(strip_tags(p["description"]).split())
        exc_w = len(strip_tags(p["excerpt"]).split())
        m_first_p = re.search(r"<p[^>]*>([\s\S]*?)</p>", p["html"])
        first_p_w = len(strip_tags(m_first_p.group(1)).split()) if m_first_p else 0
        total_w = count_words(p["html"])
        links = re.findall(r'href="(/[^"#?]+)', p["html"])
        print(f"Pre-check #{pid}: desc={desc_w}w, excerpt={exc_w}w, first_p={first_p_w}w, total={total_w}w, metaTitle={len(p['metaTitle'])}c, metaDesc={len(p['metaDescription'])}c, links={len(links)}")
        if not (90 <= desc_w <= 105): errs.append(f"{pid} description words {desc_w} out of 90-105")
        if not (90 <= exc_w <= 105): errs.append(f"{pid} excerpt words {exc_w} out of 90-105")
        if not (90 <= first_p_w <= 115): errs.append(f"{pid} first <p> words {first_p_w} out of 90-115")
        if total_w < 1660: errs.append(f"{pid} total html words {total_w} < 1660")
        if not (4 <= len(links) <= 8): errs.append(f"{pid} link count {len(links)} out of 4-8")
    if errs:
        print("META/WORD ERRORS:\n" + "\n".join(errs))
    return errs


POSTS = [
    {
        "id": 692,
        "slug": "how-to-fix-ubuntu-linux-apt-held-back-broken-packages-dpkg-lock",
        "title": "How to Fix Ubuntu & Debian APT Held-Back Packages, Broken Dependencies & dpkg Lock Errors Safely (2026)",
        "metaTitle": "Fix Ubuntu APT Held-Back Packages, Broken Deps & dpkg Lock",
        "metaDescription": "Fix Ubuntu and Debian apt upgrade errors without rm -f lock corruption: check unattended-upgrades PIDs, diagnose phased updates, and run dpkg --configure -a.",
        "metaKeywords": "ubuntu apt upgrade packages kept back, could not get lock var lib dpkg lock frontend, ubuntu phased updates apt policy, dpkg configure a interrupted upgrade, apt fix broken install unmet dependencies, remove stale ppa ubuntu apt, unattended upgrades blocking apt, debian dpkg lock safely",
        "description": "Resolve stubborn Ubuntu and Debian apt upgrade failures without corrupting your package database through reckless lockfile deletion. This sysadmin guide shows how to inspect active unattended-upgrades, apt.systemd.daily, or packagekitd processes holding /var/lib/dpkg/lock-frontend via fuser and lsof before modifying any file. You will also learn how to distinguish harmless Ubuntu phased updates from genuine dependency conflicts using apt-cache policy and apt-mark showhold, safely recover interrupted SSH upgrades with sudo dpkg --configure -a and sudo apt -f install, free full /boot partitions safely, and cleanly purge stale third-party PPAs or DEB822 repositories.",
        "excerpt": "When Ubuntu or Debian throws Could not get lock /var/lib/dpkg/lock-frontend or The following packages have been kept back, blindly running rm -f on lockfiles can sever an active dpkg extraction and leave libc6, systemd, or kernel images half-installed. Follow this safe triage workflow to verify running package processes with fuser, lsof, and ps, separate normal Ubuntu phased updates from real dependency breaks via apt-cache policy, repair interrupted upgrades with dpkg --configure -a and apt --fix-broken install, clear full /boot partitions safely, resolve file overwrite errors, and strip conflicting third-party PPAs cleanly with ppa-purge.",
        "publishedAt": "2026-12-09T05:30:00.000Z",
        "updatedAt": "2026-12-09T05:30:00.000Z",
        "category": CATEGORY,
        "tags": ["Ubuntu", "Debian", "APT", "dpkg", "Linux", "Troubleshooting"],
        "author": ADITYA,
        "altImage": "Four-stage Ubuntu and Debian APT repair pipeline showing lock owner inspection via lsof, phased update verification, dpkg --configure -a recovery, and stale PPA cleanup",
        "svg_badge": "LINUX APT REPAIR",
        "svg_title_1": "Fix Ubuntu APT Held-Back",
        "svg_title_2": "Broken Packages & dpkg Locks",
        "svg_sub_1": "Audit live unattended-upgrades PIDs before touching lockfiles, separate phased",
        "svg_sub_2": "updates from dependency breaks, and recover with dpkg --configure -a.",
        "svg_cards": [
            {
                "title": "Audit Lock PIDs",
                "sub": "Never rm -f Mid-Write",
                "b1": "Check lsof/fuser on lock file",
                "b2": "Wait for unattended-upgrades",
                "b3": "Delete only proven stale locks",
            },
            {
                "title": "Kept Back Triage",
                "sub": "Phased vs Real Breaks",
                "b1": "Inspect apt-cache policy rollout",
                "b2": "Skip blind full-upgrade loops",
                "b3": "Check apt-mark showhold pins",
            },
            {
                "title": "Repair & Clean",
                "sub": "dpkg & PPA Recovery",
                "b1": "Run sudo dpkg --configure -a",
                "b2": "Resolve deps with apt -f install",
                "b3": "Purge conflicting 3rd-party PPAs",
            },
        ],
        "diagram_title": "Safe Ubuntu & Debian APT / dpkg Recovery Pipeline",
        "diagram_subtitle": "Verify live lock holders first, separate phased rollouts from conflicts, then repair dpkg state",
        "diagram_steps": [
            {
                "title": "1. Check Lock Owner",
                "line1": "Run lsof/fuser on dpkg",
                "line2": "lock-frontend and archives",
                "metric": "Confirm Active vs Stale",
            },
            {
                "title": "2. Triage Kept-Back",
                "line1": "Check apt-cache policy for",
                "line2": "phased % or apt-mark holds",
                "metric": "Avoid Forced Breakage",
            },
            {
                "title": "3. Repair dpkg State",
                "line1": "Finish unpacked scripts via",
                "line2": "dpkg --configure -a & -f",
                "metric": "Consistent /var/lib/dpkg",
            },
            {
                "title": "4. Purge Bad PPAs",
                "line1": "Remove obsolete .sources or",
                "line2": "use ppa-purge downgrade",
                "metric": "Clean apt update Exit 0",
            },
        ],
        "diagram_takeaway": "Verify active PIDs before touching dpkg locks, and check apt-cache policy for phased updates.",
        "faq": [
            {
                "title": "Is it safe to run sudo rm /var/lib/dpkg/lock-frontend when apt says Could not get lock?",
                "description": "No—never run rm on a dpkg lockfile without first checking lsof or fuser. Ubuntu's lockfile uses fcntl kernel advisory locking, meaning the mere presence of the file is normal; an error only occurs when an active process such as unattended-upgrades or PackageKit holds the file descriptor open. Removing the lock while dpkg is mid-extraction lets a second apt process overwrite half-unpacked libraries."
            },
            {
                "title": "Why does Ubuntu keep showing The following packages have been kept back even after sudo apt update?",
                "description": "Since Ubuntu 21.04, APT honors Phased Updates from the Ubuntu archive. Canonical rolls out updates to 10%, 25%, or 50% of machines over several days to catch regressions early. Running apt-cache policy package-name will show a line like phased 30%. You do not need to force-install these—they upgrade automatically once your machine's randomized machine-id falls inside the rollout window."
            },
            {
                "title": "What is the difference between apt upgrade, apt full-upgrade, and apt-get dist-upgrade?",
                "description": "Standard apt upgrade installs newer versions and new dependencies when required, but refuses to remove existing packages. When a kernel ABI bump or library transition (such as t64 or PHP/Python transitions) requires removing an obsolete package, apt holds it back until you run sudo apt full-upgrade—after carefully reviewing the list of packages marked for removal."
            },
            {
                "title": "How do I recover if my SSH session dropped halfway through an Ubuntu apt upgrade?",
                "description": "Reconnect, confirm no orphaned apt/dpkg process is still finishing via ps aux | grep -E 'apt|dpkg', and run sudo dpkg --configure -a to finish executing postinst scripts on already-unpacked packages. Follow immediately with sudo apt -f install (fix-broken) and sudo apt update && sudo apt upgrade to restore complete consistency."
            },
            {
                "title": "How do I fix unmet dependency errors caused by an external PPA or third-party .deb repository?",
                "description": "Third-party PPAs built for older Ubuntu releases or shipping newer shared libraries (like Mesa, FFmpeg, or Node.js) frequently clash with official archive versions. Install ppa-purge and run sudo ppa-purge ppa:owner/name to revert packages back to official Ubuntu versions cleanly, or disable the stale .list/.sources file in /etc/apt/sources.list.d/ and run sudo apt -f install."
            }
        ],
        "html": r"""
<p class="lead">Few terminal interruptions frustrate Ubuntu and Debian administrators faster than running a routine patch window and hitting <strong>Could not get lock /var/lib/dpkg/lock-frontend</strong>, <strong>The following packages have been kept back</strong>, or <strong>Unmet dependencies</strong>. Because copy-pasted forum one-liners often tell users to run <code>sudo rm -f /var/lib/dpkg/lock*</code> blindly, panic troubleshooting frequently turns a harmless background update into a broken package database. This guide walks through inspecting active <strong>unattended-upgrades</strong> PIDs with <code>lsof</code> and <code>fuser</code>, distinguishing Ubuntu <strong>phased updates</strong> from genuine dependency conflicts, repairing interrupted upgrades via <code>dpkg --configure -a</code>, and safely purging conflicting PPAs.</p>

<h2>1. Why Blindly Deleting dpkg Lockfiles Breaks Ubuntu &amp; Debian</h2>
<p>Before running any cleanup command, understand how Linux package locking actually works. Files such as <code>/var/lib/dpkg/lock-frontend</code>, <code>/var/lib/dpkg/lock</code>, and <code>/var/lib/apt/lists/lock</code> are <strong>never automatically deleted</strong> when <code>apt</code> finishes normally. Instead, the kernel places an <code>fcntl()</code> write lock on the file descriptor while an active process runs, and releases that lock when the process exits.</p>
<p>When you run <code>sudo rm -f /var/lib/dpkg/lock-frontend</code> while <code>unattended-upgrades</code> or GNOME Software (<code>packagekitd</code>) is actively extracting <code>libc6</code>, <code>systemd</code>, or kernel initramfs images, you do not stop the background process—you simply unlink its lock path so a second <code>apt</code> invocation can race against it and corrupt <code>/var/lib/dpkg/status</code>.</p>

<h3>Step 1: Inspect Exactly Which Process Holds the Lock</h3>
<p>Always query the kernel file table first using <code>lsof</code> or <code>fuser</code> to see whether an actual PID owns the lockfile:</p>
<pre><code># Check which process holds the dpkg frontend, dpkg database, or apt cache locks
sudo lsof /var/lib/dpkg/lock-frontend /var/lib/dpkg/lock /var/lib/apt/lists/lock /var/cache/apt/archives/lock

# Alternative using fuser (-v prints user, PID, access type, and command)
sudo fuser -v /var/lib/dpkg/lock-frontend /var/lib/dpkg/lock

# Inspect full command line and runtime of any active apt/dpkg/unattended-upgrade job
ps aux | grep -E 'apt|dpkg|unattended|packagekit'</code></pre>

<ul>
  <li><strong>If <code>unattended-upgrades</code> or <code>apt.systemd.daily</code> appears:</strong> Your server just booted or hit its daily timer and is installing security patches in the background. Wait 60–180 seconds, or tail its live progress with <code>sudo tail -f /var/log/unattended-upgrades/unattended-upgrades-dpkg.log</code> until it finishes cleanly. On interactive servers where <code>apt-daily-upgrade.timer</code> constantly collides with your manual SSH maintenance, avoid disabling security patches—instead shift or disable only automatic foreground locks or wait cleanly inside scripts using <code>apt-get -o DPkg::Lock::Timeout=120 upgrade</code>.</li>
  <li><strong>If <code>packagekitd</code> or <code>snap-store</code> holds the lock on desktop Ubuntu:</strong> Wait for the Software Updater GUI to settle, or cleanly restart PackageKit (<code>sudo systemctl restart packagekit</code>) only if it has been frozen with zero CPU or disk I/O for 10+ minutes.</li>
  <li><strong>If <code>lsof</code> and <code>fuser</code> return completely empty output (for example after a sudden power loss):</strong> Even then, run <code>sudo dpkg --configure -a</code> first rather than jumping straight to deleting files, because <code>dpkg</code> itself re-acquires and releases stale lock descriptors cleanly once no live PID holds them.</li>
</ul>

<figure class="diagram-figure my-6">
  <img src="/posts/how-to-fix-ubuntu-linux-apt-held-back-broken-packages-dpkg-lock-diagram.svg" alt="Four-stage Ubuntu and Debian APT repair pipeline showing lock owner inspection via lsof, phased update verification, dpkg --configure -a recovery, and stale PPA cleanup" width="1200" height="460" />
  <figcaption>Safe APT &amp; dpkg troubleshooting order: identify active background updaters first, separate Ubuntu phased rollouts from real conflicts, then repair dpkg state and third-party sources.</figcaption>
</figure>

<h2>2. Fixing 'The Following Packages Have Been Kept Back'</h2>
<p>Seeing <code>The following packages have been kept back:</code> during <code>sudo apt upgrade</code> confuses both newcomers and experienced admins because APT deliberately prints the exact same message for four completely different root causes.</p>

<table>
  <thead>
    <tr>
      <th>Root Cause</th>
      <th>Diagnostic Command</th>
      <th>Key Output Clue</th>
      <th>Safe Resolution</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Ubuntu Phased Updates</strong></td>
      <td><code>apt-cache policy &lt;pkg&gt;</code></td>
      <td>Shows <code>(phased 30%)</code> next to candidate version</td>
      <td>Do nothing; let Canonical complete rollout over 2–5 days</td>
    </tr>
    <tr>
      <td><strong>New Dependency / ABI Removal</strong></td>
      <td><code>apt -s full-upgrade</code></td>
      <td>Shows <code>The following packages will be REMOVED</code></td>
      <td>Verify removal list is safe (old kernel/lib), then run <code>apt full-upgrade</code></td>
    </tr>
    <tr>
      <td><strong>Manual Pin / Hold</strong></td>
      <td><code>apt-mark showhold</code></td>
      <td>Lists package explicitly pinned by admin or installer</td>
      <td>Keep held intentionally, or run <code>sudo apt-mark unhold &lt;pkg&gt;</code></td>
    </tr>
    <tr>
      <td><strong>PPA / Repo Version Conflict</strong></td>
      <td><code>apt-cache policy &lt;pkg&gt;</code></td>
      <td>Candidate comes from third-party PPA lacking new dependency</td>
      <td>Run <code>ppa-purge</code> or remove conflicting third-party source</td>
    </tr>
  </tbody>
</table>

<h3>Checking Phased Updates Before Forcing Anything</h3>
<p>Since Ubuntu 21.04 (and throughout Ubuntu 22.04 LTS and 24.04 LTS), APT natively implements <strong>Phased Updates</strong>. Rather than pushing a buggy <code>mesa</code>, <code>systemd</code>, or <code>python3-update-manager</code> patch to 100% of systems simultaneously, Canonical gates the update percentage based on a deterministic hash of your <code>/etc/machine-id</code>. Inspect any held-back package like this:</p>
<pre><code># Replace mesa-vulkan-drivers with your kept-back package name
apt-cache policy mesa-vulkan-drivers

# Check whether any packages are explicitly pinned/held by you or a vendor script
apt-mark showhold

# Dry-run full-upgrade (-s = simulate) to see what APT wants to add or remove
sudo apt -s full-upgrade</code></pre>
<p>If <code>apt-cache policy</code> displays <code>(phased 20%)</code> or similar, <strong>do not force-install it</strong> with <code>apt install &lt;pkg&gt;</code> unless you specifically need an urgent security or driver fix inside that release. If an emergency CVE patch is genuinely required immediately, override phasing for a single run via <code>sudo apt -o APT::Get::Always-Include-Phased-Updates=true upgrade</code> rather than permanently disabling phasing inside <code>/etc/apt/apt.conf.d/</code>.</p>

<div class="callout">
  <strong>Warning on <code>apt full-upgrade</code>:</strong> Never run <code>sudo apt full-upgrade -y</code> unattended with <code>-y</code>. Always inspect the <em>REMOVED</em> list first—if a broken third-party PPA tricks APT into thinking it must remove <code>ubuntu-desktop</code>, <code>gnome-shell</code>, or <code>proxmox-ve</code> to satisfy a conflict, abort immediately at the prompt.
</div>

<h2>3. Recovering Interrupted Upgrades &amp; Broken Dependencies</h2>
<p>If an SSH session dropped mid-upgrade, your laptop battery died, or a VPS hit an out-of-memory kill (see our guide on <a href="/how-to/how-to-check-linux-server-disk-io-memory-oom-kills-dmesg-iotop">diagnosing Linux OOM kills and disk I/O stalls</a>), <code>dpkg</code> leaves packages in <code>unpacked</code> (<code>iU</code>) or <code>half-configured</code> (<code>iF</code>) states inside <code>/var/lib/dpkg/status</code>. Every subsequent <code>apt</code> run will fail with <em>E: dpkg was interrupted</em> or <em>Unmet dependencies</em> until you repair those state transitions in the right sequence.</p>

<pre><code># 1. Inspect packages currently in broken, half-installed, or unpacked states
dpkg -l | grep -v '^ii'

# 2. Configure any already-unpacked packages (finishes postinst scripts and triggers)
sudo dpkg --configure -a

# 3. Repair missing dependencies or mismatched versions
sudo apt --fix-broken install   # shorthand: sudo apt -f install

# 4. Refresh archive indexes and complete pending upgrades cleanly
sudo apt update &amp;&amp; sudo apt upgrade</code></pre>

<h3>Handling Corrupted .deb Archives or Full <code>/boot</code> Partitions</h3>
<p>Two recurring edge cases cause <code>dpkg --configure -a</code> and <code>apt -f install</code> to loop endlessly:</p>
<ul>
  <li><strong>100% full <code>/boot</code> partition on older LTS installs:</strong> When <code>initramfs-tools</code> fails with <code>gzip: stdout: No space left on device</code>, every subsequent <code>apt</code> operation fails because <code>linux-image-*</code> stays half-configured. Check <code>df -h /boot</code>. If <code>/boot</code> is at 100%, never delete kernels via <code>rm</code> in <code>/boot</code> directly—instead check <code>uname -r</code> to confirm your currently running kernel, remove one or two oldest unused kernel packages via <code>sudo dpkg --purge linux-image-6.x.x-xx-generic</code>, then rerun <code>sudo apt -f install</code> and <code>sudo apt autoremove --purge</code>.</li>
  <li><strong>Truncated <code>.deb</code> download or hash mismatch:</strong> Clear cached partial downloads and stale archive lists cleanly without touching installed package state:
    <pre><code>sudo apt clean
sudo rm -rf /var/lib/apt/lists/*
sudo apt update</code></pre>
  </li>
</ul>

<h2>4. Fixing File Overwrite Conflicts (<code>trying to overwrite ... which is also in package</code>)</h2>
<p>Sometimes an upgrade aborts with a red <code>dpkg: error processing archive ... (--unpack): trying to overwrite '/usr/bin/...' which is also in package ...</code>. This almost always happens when two repositories (for example, Docker's official repo vs Ubuntu's <code>docker.io</code>, or Ondrej PHP PPA vs Sury, or a manually downloaded <code>.deb</code>) ship the same binary under different package names.</p>
<ol>
  <li><strong>Cleanest fix:</strong> Remove the older or unintended conflicting package first (<code>sudo apt remove conflicting-package</code>) rather than forcing overwrites.</li>
  <li><strong>If an upgrade transition genuinely moved a file between two official packages</strong> and forgot a <code>Replaces:</code> header, check which package owns the file via <code>dpkg -S /path/to/file</code>. Only as a targeted last resort for official archive transitions, allow overwrite on that exact cached <code>.deb</code>:
    <pre><code>sudo dpkg -i --force-overwrite /var/cache/apt/archives/target-package_ver_amd64.deb
sudo apt -f install</code></pre>
  </li>
</ol>

<h2>5. Auditing and Purging Stale Third-Party PPAs &amp; DEB822 Sources</h2>
<p>Ubuntu 24.04 LTS (Noble) transitioned third-party repositories from single-line <code>.list</code> files to multi-line DEB822 <code>.sources</code> files in <code>/etc/apt/sources.list.d/</code>. After a release upgrade (like 22.04 to 24.04), stale PPAs or manual Docker/PostgreSQL/NodeSource entries frequently pin incompatible library versions or throw <code>NO_PUBKEY</code> and <code>404 Not Found</code> errors.</p>

<pre><code># List every active repository file (both legacy .list and modern .sources)
ls -la /etc/apt/sources.list.d/

# Find obsolete or locally-installed packages no longer backed by any active repository
apt list '?obsolete'

# Downgrade and remove a conflicting Launchpad PPA cleanly back to official archive versions
sudo apt install ppa-purge
sudo ppa-purge ppa:example/broken-ppa</code></pre>

<p>If a third-party repository uses an outdated GPG key signed with SHA-1 or stored via deprecated <code>apt-key</code>, remove the old <code>.list</code> or <code>.sources</code> entry, drop the legacy key from <code>/etc/apt/trusted.gpg.d/</code>, and re-import the vendor's ASCII-armored key into <code>/etc/apt/keyrings/</code> referenced via <code>Signed-By:</code> in a clean DEB822 <code>.sources</code> block. While hardening an Ubuntu server after resolving APT issues, it is also good practice to verify your <a href="/how-to/how-to-set-up-ssh-key-authentication-ed25519-disable-password-login-linux">Ed25519 SSH key authentication</a> and check disk bloat with our <a href="/how-to/how-to-fix-docker-disk-full-overlay2-build-cache-log-bloat-linux">Docker overlay2 disk cleanup guide</a> if you run containers on the same host.</p>

<h2>6. Fixing Broken Post-Install Scripts &amp; Final Consistency Checks</h2>
<p>Occasionally a package unpacks cleanly yet fails during its configuration hook (for example, a broken systemd unit, missing config directory, or DKMS kernel module failing to compile against a newer kernel). Simply running <code>apt -f install</code> repeats the failing hook unless you inspect the failing script directly:</p>
<pre><code># Inspect the exact post-installation script that exited non-zero
sudo cat /var/lib/dpkg/info/&lt;package-name&gt;.postinst

# Run dpkg configuration with full shell tracing to see the exact failing line
sudo DPKG_DEBUG=developer dpkg --configure &lt;package-name&gt;

# Verify full package database consistency once repairs complete (no output = clean)
sudo dpkg --audit &amp;&amp; sudo apt check</code></pre>
<p>If a service like <code>nginx</code> or <code>postgresql</code> fails <code>postinst</code> only because a custom configuration syntax error prevents the daemon from starting, fix the config syntax first (<code>sudo nginx -t</code>), then re-run <code>sudo dpkg --configure -a</code>. Avoid blindly deleting <code>/var/lib/dpkg/info/&lt;pkg&gt;.postinst</code> unless you are actively purging an abandoned third-party package that refuses to uninstall even with <code>sudo dpkg --purge --force-remove-reinstreq &lt;pkg&gt;</code>. Remember also to keep <code>screen</code> or <code>tmux</code> attached during major LTS kernel or libc upgrades over SSH so a transient Wi-Fi drop never interrupts <code>dpkg</code> mid-trigger again. Finally, if this Ubuntu box dual-boots alongside Windows and an upgrade touched GRUB or EFI entries, verify boot integrity with our <a href="/how-to/how-to-fix-grub-rescue-missing-bootloader-after-windows-update-dual-boot">GRUB rescue bootloader recovery guide</a> before rebooting.</p>
""",
    },
    {
        "id": 693,
        "slug": "how-to-fix-docker-disk-full-overlay2-build-cache-log-bloat-linux",
        "title": "How to Fix Docker Disk Full (/var/lib/docker/overlay2 & Container Log Bloat) Without Deleting Volumes (2026)",
        "metaTitle": "Fix Docker Disk Full: overlay2, Build Cache & Log Bloat Safely",
        "metaDescription": "Reclaim gigabytes from /var/lib/docker/overlay2 and huge *-json.log files without deleting volumes: audit with docker system df -v and cap daemon.json logs.",
        "metaKeywords": "var lib docker overlay2 disk full, docker json log file huge truncate, docker builder prune safe, docker system prune volumes warning, etc docker daemon json log rotation, docker disk space cleanup linux, overlay2 safe cleanup without deleting volumes, docker container logs filling disk",
        "description": "Reclaim tens of gigabytes consumed by /var/lib/docker/overlay2, dangling BuildKit caches, and multi-gigabyte container *-json.log files without accidentally wiping persistent PostgreSQL, MariaDB, or Nextcloud volumes. This Linux server maintenance guide demonstrates how to audit real disk usage across overlay2, containers, volumes, and buildkit via docker system df -v and du, safely prune unused images and build caches with time filters instead of destructive docker system prune --volumes commands, truncate bloated active logs safely in place, relocate Docker data-root to larger drives if required, and enforce global log rotation inside /etc/docker/daemon.json cleanly.",
        "excerpt": "When /var/lib/docker fills up your Linux VPS or homelab SSD, running docker system prune -a --volumes out of desperation can permanently destroy unnamed database volumes alongside temporary build layers. Learn how to separate safe cleanup targets from stateful volumes by auditing /var/lib/docker/overlay2, containers/*/*-json.log, and BuildKit cache via docker system df -v, reclaiming space with targeted docker builder prune and time-filtered image prunes, fixing unlinked open file descriptors inside running containers, truncating runaway logs safely without restarting stacks, migrating data-root cleanly to larger disks, and locking global log limits in /etc/docker/daemon.json.",
        "publishedAt": "2026-12-09T05:20:00.000Z",
        "updatedAt": "2026-12-09T05:20:00.000Z",
        "category": CATEGORY,
        "tags": ["Docker", "Linux", "overlay2", "Sysadmin", "Storage", "Containers"],
        "author": DEEPAK,
        "altImage": "Four-stage Docker disk recovery architecture auditing overlay2 and json-file logs via docker system df -v, pruning BuildKit cache safely, truncating active logs, and configuring daemon.json rotation",
        "svg_badge": "DOCKER DISK CLEANUP",
        "svg_title_1": "Fix Docker Disk Full",
        "svg_title_2": "overlay2, Build Cache & Logs",
        "svg_sub_1": "Reclaim gigabytes from /var/lib/docker/overlay2 and *-json.log safely without",
        "svg_sub_2": "wiping database volumes, and enforce global rotation in daemon.json.",
        "svg_cards": [
            {
                "title": "Audit Usage First",
                "sub": "Locate Real Bloat",
                "b1": "Run docker system df -v",
                "b2": "Check containers/*-json.log",
                "b3": "Separate overlay2 vs volumes",
            },
            {
                "title": "Targeted Prune",
                "sub": "Never Blind --volumes",
                "b1": "Clear BuildKit builder cache",
                "b2": "Prune images older than 168h",
                "b3": "Protect stopped DB containers",
            },
            {
                "title": "Cap Log Growth",
                "sub": "daemon.json Rotation",
                "b1": "Truncate live logs cleanly",
                "b2": "Set max-size 10m & max-file 3",
                "b3": "Use local or json-file driver",
            },
        ],
        "diagram_title": "Safe Docker Disk Recovery & Log Rotation Workflow",
        "diagram_subtitle": "Measure overlay2, BuildKit cache, and *-json.log before pruning so volumes stay safe",
        "diagram_steps": [
            {
                "title": "1. Audit Breakdown",
                "line1": "Run docker system df -v and",
                "line2": "du on containers/*-json.log",
                "metric": "Pinpoint GB Offenders",
            },
            {
                "title": "2. Safe Build Prune",
                "line1": "Reclaim dangling layers and",
                "line2": "BuildKit cache (until=168h)",
                "metric": "Zero Volume Deletion",
            },
            {
                "title": "3. Truncate Big Logs",
                "line1": "Zero out multi-GB json logs",
                "line2": "via truncate -s 0 safely",
                "metric": "Instant Disk Freed",
            },
            {
                "title": "4. Lock daemon.json",
                "line1": "Enforce max-size 10m and",
                "line2": "max-file 3 for new containers",
                "metric": "Prevent Repeat Outage",
            },
        ],
        "diagram_takeaway": "Never run system prune --volumes blindly; audit *-json.log and BuildKit cache first.",
        "faq": [
            {
                "title": "Can I delete files directly inside /var/lib/docker/overlay2 to free up space?",
                "description": "Never manually run rm -rf inside /var/lib/docker/overlay2. Each directory inside overlay2 holds cryptographic SHA-256 lowerdir/upperdir/merged layers tracked inside Docker's boltdb metadata and containerd snapshots. Deleting overlay2 folders directly corrupts running containers and breaks future docker pull or build operations. Always remove layers using docker image rm, docker container rm, or docker builder prune."
            },
            {
                "title": "Why is docker system prune --volumes dangerous on production or homelab servers?",
                "description": "Adding --volumes deletes every Docker volume not currently attached to a running or stopped container. Worse, if you also pass -a while a database container happens to be stopped for maintenance, docker system prune -a --volumes removes the stopped container first and then permanently erases its anonymous or unreferenced volume—destroying data irreversibly."
            },
            {
                "title": "Why does Docker's default json-file logging driver fill up disks even when containers are small?",
                "description": "By default, Docker Engine uses the json-file logging driver with max-size and max-file unset—meaning unlimited retention. A single chatty Node.js error loop, Nginx access log, or debug-level Python worker writing to stdout/stderr can silently grow /var/lib/docker/containers/<id>/<id>-json.log to 40 GB+ until the root filesystem hits 100%."
            },
            {
                "title": "Do existing containers automatically get log rotation after editing /etc/docker/daemon.json?",
                "description": "No. Settings in /etc/docker/daemon.json apply only to newly created containers after reloading or restarting the Docker daemon. Existing containers store their original logging options in hostconfig.json. To apply rotation to running Compose services, run docker compose up -d --force-recreate after restarting Docker."
            },
            {
                "title": "Does docker system df show container *-json.log files and writable layer bloat accurately?",
                "description": "Docker system df reports image sizes, local volumes, build cache, and container writable layers (SIZE column), though huge *-json.log files live inside /var/lib/docker/containers/ and are sometimes overlooked if you only stare at image totals. Checking both docker system df -v and sudo du -sh /var/lib/docker/* catches both culprits."
            }
        ],
        "html": r"""
<p class="lead">Nothing brings a Linux VPS or self-hosted server down faster than <code>/var/lib/docker</code> silently eating 100% of your root NVMe SSD. Databases crash with <code>No space left on device</code>, SSH tabs hang, and panicked searches push admins toward running <code>docker system prune -a --volumes</code>—a reckless command that can wipe unattached PostgreSQL or Immich volumes if a stack happens to be down. This engineering guide shows how to audit <strong>/var/lib/docker/overlay2</strong>, <strong>BuildKit caches</strong>, and runaway <strong>*-json.log</strong> files via <code>docker system df -v</code>, reclaim tens of gigabytes safely, and enforce global log rotation inside <code>/etc/docker/daemon.json</code>.</p>

<h2>1. Audit Exactly What Is Eating <code>/var/lib/docker</code> First</h2>
<p>Before deleting a single image or container, measure where the gigabytes actually live. On Linux, Docker disk exhaustion usually comes from one of four distinct directories under <code>/var/lib/docker</code> (understand how <a href="/tech/linux-cgroups-v2-namespaces-overlayfs-container-isolation-internals">OverlayFS layers and container namespaces work under the hood</a> so you never confuse shared read-only layers with writable container upperdirs):</p>
<pre><code># 1. Inspect high-level directory breakdown inside /var/lib/docker
sudo du -h --max-depth=1 /var/lib/docker | sort -hr

# 2. Detailed Docker inventory (images, stopped containers, local volumes, build cache)
docker system df -v

# 3. Find the largest container stdout/stderr JSON log files
sudo find /var/lib/docker/containers/ -name "*-json.log" -exec du -sh {} + | sort -hr | head -n 15

# 4. Check container writable upperdir bloat (e.g., an app writing /tmp inside container)
docker ps -s --format "table {{.Names}}\t{{.Status}}\t{{.Size}}"</code></pre>

<p>Read the <code>docker ps -s</code> output carefully: the first number is the container's unique writable layer (<code>upperdir</code>—files written inside the container filesystem outside any bind mount or volume), whereas <code>virtual</code> includes shared read-only image layers. Similarly, in <code>du</code>, ignore apparent duplicate counts from OverlayFS <code>merged</code> views by measuring <code>overlay2</code>, <code>containers</code>, <code>volumes</code>, and <code>buildkit</code> separately.</p>

<table>
  <thead>
    <tr>
      <th>Docker Directory</th>
      <th>What Lives Inside</th>
      <th>Safe Manual Cleanup?</th>
      <th>Proper CLI Cleanup</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>/var/lib/docker/overlay2</code></td>
      <td>Image read-only layers + container writable upperdirs</td>
      <td><strong>Never</strong> run <code>rm -rf</code> here</td>
      <td><code>docker image prune</code> / recreate bloated containers</td>
    </tr>
    <tr>
      <td><code>/var/lib/docker/containers</code></td>
      <td>Container configs &amp; <code>*-json.log</code> files</td>
      <td>Only <code>truncate -s 0</code> on log files</td>
      <td>Configure <code>daemon.json</code> log rotation + recreate</td>
    </tr>
    <tr>
      <td><code>/var/lib/docker/buildkit</code></td>
      <td>Cached Dockerfile build stages &amp; downloaded layers</td>
      <td>No</td>
      <td><code>docker builder prune -a --filter "until=168h"</code></td>
    </tr>
    <tr>
      <td><code>/var/lib/docker/volumes</code></td>
      <td>Persistent DB data (Postgres, Redis, Vaultwarden)</td>
      <td>No</td>
      <td>Inspect <code>docker volume ls</code>; back up before deleting</td>
    </tr>
  </tbody>
</table>

<figure class="diagram-figure my-6">
  <img src="/posts/how-to-fix-docker-disk-full-overlay2-build-cache-log-bloat-linux-diagram.svg" alt="Four-stage Docker disk recovery architecture auditing overlay2 and json-file logs via docker system df -v, pruning BuildKit cache safely, truncating active logs, and configuring daemon.json rotation" width="1200" height="460" />
  <figcaption>Safe Docker cleanup sequence: measure overlay2 vs container logs first, prune BuildKit and stale images without --volumes, truncate runaway logs, and lock daemon.json limits.</figcaption>
</figure>

<h2>2. Safe Targeted Pruning vs. Dangerous Blanket Commands</h2>
<p>Every Docker prune flag carries dramatically different blast radii. Compare each command carefully before running cleanup on a host running stateful services:</p>

<table>
  <thead>
    <tr>
      <th>Command</th>
      <th>What It Deletes</th>
      <th>Touches Volumes?</th>
      <th>Production Safety</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>docker builder prune</code></td>
      <td>Dangling BuildKit build cache layers</td>
      <td>No</td>
      <td>Safe; builds simply re-fetch uncached steps later</td>
    </tr>
    <tr>
      <td><code>docker image prune -a --filter "until=168h"</code></td>
      <td>Unused images older than 7 days not referenced by any container</td>
      <td>No</td>
      <td>Safe, provided stopped needed stacks are recreated cleanly</td>
    </tr>
    <tr>
      <td><code>docker container prune</code></td>
      <td>All exited/stopped containers</td>
      <td>No (keeps volumes)</td>
      <td>Caution: stopped one-off containers lose writable state</td>
    </tr>
    <tr>
      <td><code>docker system prune -a --volumes</code></td>
      <td>Stopped containers, unused images, networks, <strong>and unreferenced volumes</strong></td>
      <td><strong>YES (Destructive)</strong></td>
      <td><strong>Dangerous</strong> if any DB container is stopped during cleanup</td>
    </tr>
  </tbody>
</table>

<h3>Step-by-Step Safe Cleanup Commands</h3>
<p>Execute these commands from lowest risk to highest risk, checking <code>df -h</code> after each step:</p>
<pre><code># 1. Clear old BuildKit &amp; legacy build cache (often 10-40 GB on CI or homelab build hosts)
docker builder prune --filter "until=168h"
# Or reclaim ALL unused build cache aggressively:
docker builder prune -a

# 2. Remove dangling &lt;none&gt;:&lt;none&gt; image layers left after Watchtower/Compose pulls
docker image prune

# 3. Remove unused images older than 7 days (safe for any image used by running/stopped containers)
docker image prune -a --filter "until=168h"

# 4. Inspect orphaned volumes manually BEFORE deleting anything
docker volume ls -f dangling=true</code></pre>

<div class="callout">
  <strong>Rule for Stateful Databases:</strong> Never run <code>docker volume prune</code> until you inspect every entry returned by <code>docker volume ls -f dangling=true</code>, and never run <code>docker compose down -v</code> on a live stack—the <code>-v</code> flag deletes named volumes declared in that Compose file! If you temporarily stopped a Postgres, MariaDB, or Vaultwarden stack, its volume looks <em>dangling</em> even though it holds your production database. Inspect mountpoints with <code>docker volume inspect &lt;vol_name&gt;</code> first, and always keep critical data backed up externally using a <a href="/how-to/how-to-follow-3-2-1-encrypted-backup-strategy-for-family-photos-docs">3-2-1 encrypted backup workflow</a>.
</div>

<h2>3. Why <code>/var/lib/docker/overlay2</code> Still Looks Huge After Pruning</h2>
<p>Two subtle mechanisms keep <code>overlay2</code> large even when <code>docker images</code> looks clean:</p>
<ol>
  <li><strong>Running containers writing to non-mounted paths:</strong> If an application logs to <code>/var/log/app/</code> or dumps cache files into <code>/tmp</code> inside the container instead of a host bind mount or named volume, all of those writes land inside <code>/var/lib/docker/overlay2/&lt;container-layer&gt;/diff</code>. Check <code>docker ps -s</code>—if a container shows a 12 GB writable size, run <code>docker exec -it &lt;name&gt; du -sh /* 2&gt;/dev/null | sort -hr</code>, move that path to a proper mount or clean it inside the container, and recreate the container.</li>
  <li><strong>Deleted-but-open file descriptors (unlinked files):</strong> If a process inside a container deleted a 15 GB log file while another worker still holds that file descriptor open, Linux keeps the blocks allocated inside <code>overlay2</code> until the container restarts. Verify with <code>sudo lsof +L1 | grep docker</code> and restart only the affected container (<code>docker restart &lt;name&gt;</code>).</li>
  <li><strong>Legacy <code>containerd</code> or orphan <code>overlay2</code> directories after hard power loss:</strong> If a host rebooted mid-pull and left an untrackable orphan directory inside <code>overlay2</code>, compare active layer IDs via <code>docker inspect --format='{{.GraphDriver.Data.UpperDir}}' $(docker ps -aq)</code> before touching anything, and verify no systemd-journald or snap loop is filling the same root partition.</li>
</ol>

<h2>4. Safely Truncating Runaway <code>*-json.log</code> Files Right Now</h2>
<p>By default, Docker configures zero log limits. If a container enters an infinite crash/retry loop printing stack traces to <code>stdout</code>, its <code>*-json.log</code> file can grow to 50 GB in hours. <strong>Do not run <code>rm</code> on an active <code>*-json.log</code> file</strong>—Docker's daemon holds an open file descriptor to it, so deleting the path leaves disk space locked until you restart the entire Docker service.</p>
<p>Instead, truncate the file in place to zero bytes so space returns to the kernel immediately:</p>
<pre><code># Find exact log path for a specific chatty container
docker inspect --format='{{.LogPath}}' &lt;container_name&gt;

# Safely zero out the log file in place (requires root shell or tee)
sudo truncate -s 0 $(docker inspect --format='{{.LogPath}}' &lt;container_name&gt;)

# Verify disk space immediately returned
df -h /var/lib/docker</code></pre>

<p>If you need to inspect what caused the log explosion before truncating a multi-gigabyte JSON log, use a streaming CLI inspector—see our <a href="/apps/best-open-source-log-viewer-json-inspector-apps-lnav-klp-dadroit">multi-gigabyte JSON log viewer comparison</a> (such as <code>lnav</code> or <code>klp</code>) or inspect the last 200 lines via <code>docker logs --tail 200 &lt;container_name&gt;</code>.</p>

<h2>5. Enforce Global Log Rotation in <code>/etc/docker/daemon.json</code></h2>
<p>Truncating logs fixes today's outage; configuring global log rotation prevents next month's outage. Create or edit <code>/etc/docker/daemon.json</code> so every new container caps log disk usage automatically. You can choose either <code>json-file</code> (maximum compatibility with log shippers like Promtail or Vector) or Docker's faster compressed <code>local</code> driver (which stores binary protobuf chunks with automatic rotation by default):</p>

<pre><code>sudo tee /etc/docker/daemon.json &gt; /dev/null &lt;&lt;'EOF'
{
  "log-driver": "json-file",
  "log-opts": {
    "max-size": "10m",
    "max-file": "3",
    "compress": "true"
  }
}
EOF

# Validate JSON syntax before reloading Docker (never restart with invalid JSON!)
python3 -m json.tool /etc/docker/daemon.json

# Reload / restart Docker daemon
sudo systemctl restart docker</code></pre>

<p>With <code>max-size: 10m</code> and <code>max-file: 3</code>, no single container can consume more than 30 MB of uncompressed logs (and far less with gzip compression on rotated chunks). Remember two crucial caveats:</p>
<ul>
  <li><strong>Existing containers do not inherit <code>daemon.json</code> changes retroactively:</strong> You must recreate containers (<code>docker compose up -d --force-recreate</code>) for existing stacks to adopt the new <code>max-size</code> and <code>max-file</code> policy. Verify a running container's active driver with <code>docker inspect -f '{{.HostConfig.LogConfig}}' &lt;container_name&gt;</code>.</li>
  <li><strong>Per-service overrides inside <code>compose.yml</code>:</strong> For noisy services like reverse proxies or media scanners, you can declare explicit <code>logging:</code> blocks inside individual Compose files, and monitor container disk pressure proactively using <a href="/apps/best-open-source-network-uptime-status-dashboard-apps-uptime-kuma-beszel">lightweight homelab monitors like Beszel or Uptime Kuma</a>:
    <pre><code>services:
  immich-server:
    image: ghcr.io/immich-app/immich-server:release
    logging:
      driver: "local"
      options:
        max-size: "10m"
        max-file: "3"</code></pre>
  </li>
  <li><strong>Choosing <code>json-file</code> vs. Docker's <code>local</code> driver:</strong> Docker's <code>local</code> logging driver writes compressed binary chunks and defaults to a built-in 100 MB cap per container (5 rotated 20 MB files) with substantially lower disk I/O overhead on busy hosts. Use <code>json-file</code> only when external log forwarders (Filebeat, Promtail, or Fluent Bit) read raw <code>*-json.log</code> files directly from disk—both drivers work transparently with <code>docker logs</code>.</li>
</ul>

<h2>6. Moving <code>/var/lib/docker</code> to a Larger Drive &amp; Safe Weekly Maintenance</h2>
<p>If your OS sits on a tiny 32 GB boot SSD while a 2 TB NVMe or SATA data disk sits mounted at <code>/mnt/storage</code>, pruning alone won't solve long-term container growth. Relocate Docker's <code>data-root</code> cleanly:</p>
<pre><code># 1. Stop Docker and containerd cleanly so no BoltDB or overlay2 layers are open
sudo systemctl stop docker docker.socket containerd

# 2. Mirror existing Docker state preserving permissions, hardlinks, and xattrs
sudo mkdir -p /mnt/storage/docker
sudo rsync -aHAX --info=progress2 /var/lib/docker/ /mnt/storage/docker/

# 3. Point Docker to the new root inside /etc/docker/daemon.json ("data-root": "/mnt/storage/docker")
# 4. Start Docker, verify all containers &amp; volumes work, THEN delete old /var/lib/docker.bak</code></pre>

<p>To prevent silent BuildKit and stale image accumulation without risking stateful data—especially if automated updaters like Watchtower pull fresh tags weekly—schedule a safe non-destructive cron task that never touches volumes or stopped containers, pruning only stale build cache and untagged images older than 14 days (<code>336h</code>):</p>
<pre><code># Safe weekly root crontab entry (never uses --volumes!)
0 3 * * 0 /usr/bin/docker image prune -af --filter "until=336h" &gt;/dev/null 2&gt;&amp;1 &amp;&amp; /usr/bin/docker builder prune -af --filter "until=336h" &gt;/dev/null 2&gt;&amp;1</code></pre>

<p>Finally, if you experience Docker disk bloat on a Windows 11 workstation rather than a bare-metal Linux server, remember that running <code>docker builder prune</code> inside WSL2 frees blocks inside the virtual Linux filesystem, yet the underlying Windows <code>ext4.vhdx</code> virtual disk file never shrinks automatically. Check our dedicated guide on <a href="/how-to/how-to-fix-windows-11-wsl2-docker-slow-filesystem-vhdx-shrink-ram-limit">shrinking WSL2 Docker VHDX files and capping RAM limits</a>—or evaluate leaner native alternatives in our <a href="/apps/best-free-docker-desktop-alternatives-podman-orbstack-colima-rancher">Docker Desktop alternatives guide</a>.</p>
""",
    },
    {
        "id": 694,
        "slug": "how-to-setup-reverse-proxy-https-ssl-home-server-caddy-cloudflare-tunnel",
        "title": "How to Set Up HTTPS Reverse Proxy for Home Servers: Caddy DNS-01 vs Cloudflare Tunnel vs Tailscale (2026)",
        "metaTitle": "Home Server HTTPS Setup: Caddy DNS-01 vs Cloudflare Tunnel",
        "metaDescription": "Put real HTTPS on Jellyfin, Immich, Nextcloud, and Vaultwarden cleanly: compare Caddy local DNS-01 TLS, Tailscale Serve, and zero-port Cloudflare Tunnels.",
        "metaKeywords": "caddy reverse proxy home server https ssl, caddy cloudflare dns-01 acme local only, cloudflare tunnel home lab cgnat, tailscale serve https home server, self hosted vaultwarden https reverse proxy, jellyfin immich reverse proxy caddy, zero trust cloudflare access homelab, caddyfile security headers",
        "description": "Eliminate browser self-signed certificate warnings on Jellyfin, Immich, Nextcloud, and Vaultwarden without blindly opening router ports 80 and 443 to internet scanners. This homelab networking guide compares three clean HTTPS architectures: local-only Caddy using ACME DNS-01 challenges with split-horizon DNS for trusted LAN-only TLS, Tailscale Serve for zero-config encrypted access across your tailnet, and outbound Cloudflare Tunnels (cloudflared) for residential fiber connections behind CGNAT. Includes production Caddyfile snippets with HSTS security headers, WebSocket and upload tuning for Immich and Nextcloud, split-DNS IPv6 traps, and Cloudflare Zero Trust Access login policies.",
        "excerpt": "Self-hosted apps like Vaultwarden, Immich, and Nextcloud refuse mobile passkey or WebCrypto logins over plain HTTP, yet forwarding ports 80 and 443 on a home router exposes services to automated scanners—or fails completely behind fiber CGNAT. Compare and deploy the three cleanest HTTPS architectures for home servers: private LAN-only Caddy with ACME DNS-01 wildcard certificates and Pi-hole split DNS, private Tailscale Serve endpoints on *.ts.net, and zero-port-forwarding Cloudflare Tunnels protected by Zero Trust Access OTP login policies, strict Caddy security headers, Nextcloud CalDAV redirects, and upload-safe reverse proxy configuration rules.",
        "publishedAt": "2026-12-09T05:10:00.000Z",
        "updatedAt": "2026-12-09T05:10:00.000Z",
        "category": CATEGORY,
        "tags": ["Homelab", "Caddy", "Cloudflare Tunnel", "HTTPS", "Reverse Proxy", "Tailscale"],
        "author": ADITYA,
        "altImage": "Four-stage home server HTTPS architecture comparing split-DNS private Caddy DNS-01 ACME certificates, Tailscale Serve, and outbound Cloudflare Tunnels with Zero Trust Access",
        "svg_badge": "HOMELAB HTTPS GUIDE",
        "svg_title_1": "Home Server HTTPS Reverse Proxy",
        "svg_title_2": "Caddy, DNS-01 & Cloudflare Tunnel",
        "svg_sub_1": "Serve real Let's Encrypt TLS on Jellyfin, Immich, and Vaultwarden without",
        "svg_sub_2": "exposing ports 80/443 publicly, using DNS-01, Tailscale Serve, or cloudflared.",
        "svg_cards": [
            {
                "title": "Caddy DNS-01 TLS",
                "sub": "LAN-Only Real Certs",
                "b1": "Zero open router ports 80/443",
                "b2": "Prove domain via DNS TXT API",
                "b3": "Pair with Pi-hole split DNS",
            },
            {
                "title": "Cloudflare Tunnel",
                "sub": "Beats Fiber CGNAT",
                "b1": "Outbound-only cloudflared",
                "b2": "Works without public IPv4",
                "b3": "Add Zero Trust Access OTP",
            },
            {
                "title": "Tailscale Serve",
                "sub": "Private Mesh HTTPS",
                "b1": "Auto *.ts.net TLS certs",
                "b2": "No public domain required",
                "b3": "Strict ACL device isolation",
            },
        ],
        "diagram_title": "Home Server HTTPS Architectures: Private LAN vs Public Edge",
        "diagram_subtitle": "Match ISP NAT limits and threat model to DNS-01 Caddy, Tailscale Serve, or cloudflared",
        "diagram_steps": [
            {
                "title": "1. Pick Access Model",
                "line1": "Private LAN only vs tailnet",
                "line2": "vs public internet on CGNAT",
                "metric": "Zero Unneeded Ports",
            },
            {
                "title": "2. Prove Domain Auth",
                "line1": "ACME DNS-01 TXT token or",
                "line2": "outbound cloudflared tunnel",
                "metric": "No Port 80 Required",
            },
            {
                "title": "3. Reverse Proxy TLS",
                "line1": "Terminate HTTPS in Caddy",
                "line2": "with HSTS & X-Forwarded-For",
                "metric": "Trusted Padlock Cert",
            },
            {
                "title": "4. Gate Admin Panels",
                "line1": "Enforce Cloudflare Access",
                "line2": "OTP or WireGuard/Tailscale",
                "metric": "Defense-in-Depth Auth",
            },
        ],
        "diagram_takeaway": "Use Caddy DNS-01 with split DNS for private LAN TLS, or Cloudflare Tunnel on CGNAT.",
        "faq": [
            {
                "title": "How can Caddy get a real Let's Encrypt HTTPS certificate without opening ports 80 or 443?",
                "description": "Standard ACME HTTP-01 challenges require Let's Encrypt to connect inbound to your server on port 80. By switching Caddy to the DNS-01 challenge using a DNS provider plugin (such as Cloudflare, Porkbun, or Route 53), Caddy proves domain ownership by creating a temporary _acme-challenge TXT record via API—allowing real wildcard *.home.example.com certificates on a strictly private LAN IP."
            },
            {
                "title": "Can I stream 4K Jellyfin or Immich videos over a free Cloudflare Tunnel?",
                "description": "Technically it works, yet Cloudflare's Self-Serve Subscription Agreement (Section 2.8) restricts serving disproportionate amounts of non-HTML video media through their free CDN proxy, and large uploads (such as raw 4K Nextcloud/Immich backups) hit Cloudflare's 100 MB per-request upload limit on free plans. Keep heavy media streaming on local Caddy DNS-01 plus Tailscale or WireGuard VPN."
            },
            {
                "title": "Why does Vaultwarden fail to register or login over a local IP like http://192.168.1.50?",
                "description": "Modern browsers block the WebCrypto API (window.crypto.subtle) on non-HTTPS origins other than localhost. Because Bitwarden/Vaultwarden performs client-side Argon2/PBKDF2 key derivation inside the browser, it strictly requires a valid HTTPS context. Putting Vaultwarden behind Caddy with a trusted DNS-01 TLS certificate solves this permanently."
            },
            {
                "title": "What is split-horizon DNS and why do I need it for LAN-only Caddy HTTPS?",
                "description": "If jellyfin.example.com resolves to a public IP, traffic from your phone on home Wi-Fi either leaves your house and fails (if no ports are open) or hits router NAT hairpin issues. With split-horizon DNS on Pi-hole, AdGuard Home, or your router (dnsmasq/Unbound), internal queries for *.home.example.com resolve directly to your server's 192.168.x.x LAN IP while staying completely unreachable from the public internet."
            },
            {
                "title": "How does Tailscale Serve compare to Caddy and Cloudflare Tunnel?",
                "description": "Tailscale Serve creates an automated HTTPS endpoint on your private *.ts.net domain with Let's Encrypt certificates managed by Tailscale—requiring zero custom domains, zero router port forwarding, and zero public exposure. It is ideal when only you and trusted family devices on your tailnet need access, whereas Cloudflare Tunnel fits sharing a service publicly via standard URLs."
            }
        ],
        "html": r"""
<p class="lead">Self-hosted powerhouses like <strong>Vaultwarden</strong>, <strong>Immich</strong>, <strong>Nextcloud</strong>, and <strong>Jellyfin</strong> quickly break over plain <code>http://192.168.x.x</code> URLs: mobile browsers block WebCrypto passkeys and password vaults without HTTPS, while self-signed certificates trigger endless trust errors on iOS and Android. Yet blindly forwarding router ports 80 and 443 exposes your home IP to automated vulnerability scanners—and fails outright if your fiber ISP uses <strong>CGNAT</strong>. This guide compares and configures the three cleanest home-server HTTPS patterns: private LAN-only <strong>Caddy with ACME DNS-01</strong>, zero-config <strong>Tailscale Serve</strong>, and outbound <strong>Cloudflare Tunnels</strong> with Zero Trust Access policies.</p>

<h2>1. Choosing the Right Home-Lab HTTPS Architecture</h2>
<p>Before editing a single config file, match your exposure model to your ISP setup and media workloads. If you are unsure whether your ISP puts you behind Carrier-Grade NAT (where router port forwarding silently drops inbound packets), review our deep dive on <a href="/tech/cgnat-carrier-grade-nat-ipv6-port-forwarding-limitations-explained">CGNAT limitations</a> to see why residential fiber and 5G gateways block unsolicited port 80 and 443 traffic at the carrier edge.</p>

<table>
  <thead>
    <tr>
      <th>Architecture</th>
      <th>Needs Open Ports?</th>
      <th>Works Behind CGNAT?</th>
      <th>Best For</th>
      <th>Key Caveat</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Caddy + DNS-01 + Split DNS</strong></td>
      <td>No (0 ports open)</td>
      <td>Yes (LAN / VPN only)</td>
      <td>Vaultwarden, Immich, Jellyfin on LAN &amp; WireGuard</td>
      <td>Requires owning a cheap domain (~$10/yr) + local DNS override</td>
    </tr>
    <tr>
      <td><strong>Tailscale Serve</strong></td>
      <td>No (0 ports open)</td>
      <td>Yes (via DERP / UDP hole punch)</td>
      <td>Zero-domain private remote access for personal devices</td>
      <td>Every client device must run the Tailscale app</td>
    </tr>
    <tr>
      <td><strong>Cloudflare Tunnel (<code>cloudflared</code>)</strong></td>
      <td>No (outbound QUIC/HTTP2)</td>
      <td>Yes</td>
      <td>Public sharing (Overseerr, family photos, webhook APIs)</td>
      <td>Free tier enforces 100 MB upload cap &amp; video streaming limits</td>
    </tr>
  </tbody>
</table>

<figure class="diagram-figure my-6">
  <img src="/posts/how-to-setup-reverse-proxy-https-ssl-home-server-caddy-cloudflare-tunnel-diagram.svg" alt="Four-stage home server HTTPS architecture comparing split-DNS private Caddy DNS-01 ACME certificates, Tailscale Serve, and outbound Cloudflare Tunnels with Zero Trust Access" width="1200" height="460" />
  <figcaption>Pick your TLS path by threat model: keep Vaultwarden and media local via Caddy DNS-01 or Tailscale Serve, and reserve Cloudflare Tunnels for Zero-Trust-gated public endpoints.</figcaption>
</figure>

<h2>2. Method 1 (Gold Standard Private TLS): Caddy + ACME DNS-01 + Split DNS</h2>
<p>Most users assume Let's Encrypt requires opening port 80 publicly. In reality, the <a href="/tech/acme-protocol-ct-logs-ocsp-stapling-short-lived-tls-certificates">ACME protocol</a> supports <strong>DNS-01 validation</strong>: Caddy contacts your DNS provider's API (such as Cloudflare, Porkbun, or DuckDNS), writes a temporary <code>_acme-challenge</code> TXT record, proves you control the domain, and receives a trusted wildcard certificate (<code>*.home.example.com</code>) while your router keeps every external port slammed shut.</p>

<h3>Step A: Build or Run Caddy With the Cloudflare DNS Plugin</h3>
<p>Standard stock Caddy binaries do not bundle provider DNS plugins, so run a custom Caddy image via Docker Compose (built in seconds via <code>xcaddy</code>). Create a scoped Cloudflare API Token with <em>Zone:DNS:Edit</em> permissions for your single domain—never use your Global API Key.</p>

<pre><code># Dockerfile (alongside compose.yml) to compile Caddy with Cloudflare DNS-01 support
FROM caddy:2-builder AS builder
RUN xcaddy build --with github.com/caddy-dns/cloudflare

FROM caddy:2-alpine
COPY --from=builder /usr/bin/caddy /usr/bin/caddy</code></pre>

<pre><code># compose.yml
services:
  caddy:
    build: .
    container_name: caddy
    restart: unless-stopped
    ports:
      - "80:80"
      - "443:443"
      - "443:443/udp" # Enables HTTP/3 QUIC
    environment:
      - CLOUDFLARE_API_TOKEN=${CF_DNS_API_TOKEN}
    volumes:
      - ./Caddyfile:/etc/caddy/Caddyfile:ro
      - caddy_data:/data
      - caddy_config:/config

volumes:
  caddy_data:
  caddy_config:</code></pre>

<h3>Step B: Configure Wildcard TLS, App Quirks &amp; Security Headers in <code>Caddyfile</code></h3>
<p>Using a wildcard certificate block avoids leaking every internal app subdomain (like <code>proxmox.home.example.com</code>) into public Certificate Transparency logs—only <code>*.home.example.com</code> appears publicly. Note also the dedicated Nextcloud <code>.well-known</code> CalDAV/CardDAV redirects and automatic WebSocket pass-through for Vaultwarden and Immich:</p>

<pre><code># /etc/caddy/Caddyfile
{
	email admin@example.com
}

(security_headers) {
	header {
		Strict-Transport-Security "max-age=31536000; includeSubDomains"
		X-Content-Type-Options "nosniff"
		X-Frame-Options "SAMEORIGIN"
		Referrer-Policy "strict-origin-when-cross-origin"
		-Server
	}
}

*.home.example.com {
	tls {
		dns cloudflare {env.CLOUDFLARE_API_TOKEN}
		resolvers 1.1.1.1
	}

	@vault host vault.home.example.com
	handle @vault {
		import security_headers
		reverse_proxy vaultwarden:80
	}

	@immich host photos.home.example.com
	handle @immich {
		import security_headers
		reverse_proxy immich-server:2283
	}

	@jellyfin host media.home.example.com
	handle @jellyfin {
		import security_headers
		reverse_proxy 192.168.1.50:8096
	}

	@nextcloud host cloud.home.example.com
	handle @nextcloud {
		import security_headers
		redir /.well-known/carddav /remote.php/dav 301
		redir /.well-known/caldav /remote.php/dav 301
		reverse_proxy nextcloud:80
	}

	handle {
		abort
	}
}</code></pre>

<h3>Step C: Add Split-Horizon DNS + WireGuard for Away-From-Home Access</h3>
<p>In your local DNS server (Pi-hole, AdGuard Home, OPNsense Unbound, or router <code>dnsmasq</code>), add a wildcard or host A-record pointing <code>*.home.example.com</code> directly to your Caddy host's private LAN IP (for example, <code>192.168.1.50</code>). Your LAN devices now get green-padlock HTTPS at full gigabit speed! Watch for two common split-DNS traps:</p>
<ul>
  <li><strong>No public A record needed (and beware IPv6 AAAA records):</strong> If you leave a public Cloudflare A or AAAA record pointing to a VPS or placeholder IP while split DNS only overrides IPv4 locally, phones with IPv6 enabled may bypass your local A record and connect over IPv6 externally! Keep <code>*.home.example.com</code> absent from public DNS (since DNS-01 only needs temporary <code>_acme-challenge</code> TXT records), or override both A and AAAA locally.</li>
  <li><strong>Encrypted remote access over WireGuard:</strong> Pair this setup with a <a href="/how-to/how-to-set-up-wireguard-vpn-at-home-router-access-lan-securely">home WireGuard VPN</a> setting your Pi-hole/router as the WireGuard peer DNS so remote phones resolve <code>vault.home.example.com</code> seamlessly over the encrypted tunnel without exposing a single dashboard publicly.</li>
</ul>

<div class="callout">
  <strong>App-Specific Proxy Checklists:</strong> In <strong>Nextcloud</strong>, add your Caddy Docker subnet to <code>trusted_proxies</code> and set <code>'overwriteprotocol' =&gt; 'https'</code> inside <code>config.php</code>. In <strong>Jellyfin</strong>, add your Caddy IP under <em>Dashboard &rarr; Networking &rarr; Known Proxies</em> so Jellyfin logs real client LAN IPs instead of treating everyone as local localhost.
</div>

<h2>3. Method 2 (Zero-Config Private Access): Tailscale Serve</h2>
<p>If buying a domain and managing DNS tokens feels excessive for a single-user mini-PC, <strong>Tailscale Serve</strong> handles reverse proxying and trusted Let's Encrypt certificates automatically across your private tailnet (read how <a href="/tech/tailscale-derp-nat-hole-punching-udp-coordination-servers-explained">Tailscale NAT traversal and DERP relays work</a>). Enable <strong>MagicDNS</strong> and <strong>HTTPS Certificates</strong> in your Tailscale admin DNS settings, then run:</p>
<pre><code># Proxy local Jellyfin (port 8096) to https://homelab.tailnet-name.ts.net cleanly
sudo tailscale serve --bg http://localhost:8096

# Serve a second app on a distinct HTTPS port (e.g., https://homelab.tailnet-name.ts.net:8443)
sudo tailscale serve --bg --https=8443 http://localhost:2283

# Inspect active serve routes and reset if needed
sudo tailscale serve status</code></pre>
<p>Everything stays strictly encrypted between authenticated tailnet devices with zero open firewall ports, making Tailscale Serve effortless for private Immich photo backups or Jellyfin media streaming on the road (explore more private overlay options in our <a href="/apps/best-mesh-vpn-remote-access-apps-tailscale-zerotier-netbird">mesh VPN apps guide</a>). Note one subtle distinction: <code>tailscale serve</code> limits access strictly to your private tailnet, whereas <code>tailscale funnel</code> exposes a service to the public internet—keep Funnel disabled for admin dashboards, Vaultwarden, or private family media libraries.</p>

<h2>4. Method 3 (Public Access Behind CGNAT): Cloudflare Tunnel + Zero Trust Access</h2>
<p>When your fiber or 5G ISP blocks inbound ports via CGNAT and you genuinely need public URLs that friends, family, or webhooks can open in a browser without installing a VPN client, deploy an outbound <strong>Cloudflare Tunnel</strong> (<code>cloudflared</code>).</p>

<ol>
  <li>Create a free Cloudflare account and point your domain's nameservers to Cloudflare.</li>
  <li>Open <strong>Zero Trust &rarr; Networks &rarr; Tunnels &rarr; Create a tunnel</strong>, select <strong>Cloudflared</strong>, name it <code>homelab</code>, and copy the Docker token.</li>
  <li>Run <code>cloudflared</code> inside the same Docker bridge network as your apps (or pointing to <code>caddy:80</code> if you prefer keeping routing centralized in Caddy):
    <pre><code>services:
  cloudflared:
    image: cloudflare/cloudflared:latest
    container_name: cloudflared
    restart: unless-stopped
    command: tunnel --no-autoupdate run
    environment:
      - TUNNEL_TOKEN=${CF_TUNNEL_TOKEN}</code></pre>
  </li>
  <li>In the tunnel's <strong>Public Hostname</strong> tab, map <code>cloud.example.com</code> to <code>http://nextcloud:80</code> (proxy internal plain HTTP inside an isolated Docker bridge network to avoid double-TLS verification errors).</li>
</ol>

<h3>Mandatory Hardening: Put Cloudflare Access in Front of Admin Apps</h3>
<p>Never expose raw admin panels (Portainer, Proxmox, Home Assistant, or Vaultwarden <code>/admin</code>) over a public Cloudflare Tunnel relying solely on the app's login page. Add a <strong>Cloudflare Zero Trust Access</strong> policy before traffic ever touches your home server:</p>
<ul>
  <li>Open <strong>Zero Trust &rarr; Access &rarr; Applications &rarr; Add an application &rarr; Self-hosted</strong>.</li>
  <li>Target your subdomain (for example, <code>admin.example.com</code> or <code>vault.example.com/admin</code>).</li>
  <li>Create an <strong>Allow</strong> policy requiring <strong>Emails</strong> matching your exact address with <strong>One-time PIN</strong> or GitHub/Google OAuth.</li>
  <li><strong>Critical Nextcloud / Vaultwarden caveat:</strong> Cloudflare Access intercepts unauthenticated requests with an HTML login screen, which breaks native mobile sync apps (like Bitwarden mobile or Nextcloud iOS) unless you restrict Access solely to <code>/admin</code> or create a Bypass rule scoped to specific service tokens while leaving standard app logins protected by strong MFA and passkeys.</li>
  <li><strong>Respect the 100 MB request cap &amp; ToS:</strong> Cloudflare's free proxy drops single HTTP POST uploads larger than 100 MB and prohibits heavy bulk video streaming. For Nextcloud desktop and mobile backups, configure the Nextcloud client chunk size below 90 MB—or switch heavy backups back to Caddy DNS-01 over WireGuard.</li>
</ul>

<h2>5. Verifying TLS, Security Headers &amp; Reloading Caddy Without Downtime</h2>
<p>Always validate Caddyfile syntax before applying updates so a typo never takes down every self-hosted app simultaneously, and use hot reload (<code>caddy reload</code>) so active Immich or Jellyfin WebSocket streams stay unbroken while TLS configs refresh:</p>
<pre><code># Validate Caddyfile syntax inside running container before reloading
docker exec caddy caddy validate --config /etc/caddy/Caddyfile

# Zero-downtime hot reload inside container
docker exec -w /etc/caddy caddy caddy reload

# Confirm internal split DNS returns your private LAN IP (e.g., 192.168.1.50)
dig +short vault.home.example.com

# Inspect TLS 1.3 handshake, Let's Encrypt issuer, and HSTS security headers
curl -sI https://vault.home.example.com | grep -iE "HTTP/|strict-transport|x-content-type|x-frame"</code></pre>
<p>Seeing <code>HTTP/2 200</code> (or <code>HTTP/3</code>) paired with <code>strict-transport-security</code> and zero certificate warnings confirms your homelab now runs production-grade HTTPS cleanly. When troubleshooting stubborn local redirects, also clear HSTS cache in Chromium (<code>chrome://net-internals/#hsts</code>) if an old experimental self-signed cert cached an incompatible state, and ensure your Linux host keeps accurate NTP time via <code>timedatectl status</code> because skewed system clocks break ACME validation and TOTP codes inside Vaultwarden.</p>
<p>Finally, lock down the reverse proxy host itself: bind admin panels like Portainer or Proxmox strictly to your LAN or WireGuard subnet via UFW (<code>sudo ufw allow from 192.168.1.0/24 to any port 8006 proto tcp</code>), keep SSH hardened with <a href="/how-to/how-to-set-up-ssh-key-authentication-ed25519-disable-password-login-linux">Ed25519 key authentication</a>, and avoid exposing local Docker socket mounts directly inside internet-facing proxy containers. Whenever possible, isolate public-facing containers like <code>cloudflared</code> onto a dedicated Docker bridge network containing only the specific apps meant to be reachable externally, leaving internal databases (PostgreSQL, Redis, MariaDB) on separate backend-only Docker networks with zero external route.</p>
<p>If you later switch from Cloudflare Tunnel back to private LAN-only Caddy—or move behind a dedicated dual-stack IPv6 ISP—your existing <code>Caddyfile</code> block stays unchanged: simply retire the <code>cloudflared</code> container, keep your split-DNS override active on Pi-hole or AdGuard Home, and let Caddy continue renewing your wildcard TLS certificate silently every 60 days over DNS-01 without ever opening inbound router ports.</p>
""",
    },
    {
        "id": 695,
        "slug": "how-to-mount-ntfs-ext4-exfat-drives-across-windows-mac-linux-safely",
        "title": "How to Safely Mount NTFS, ext4 & exFAT Drives Across Windows, macOS & Linux Without Corruption (2026)",
        "metaTitle": "Mount NTFS, ext4 & exFAT Across Windows, Mac & Linux Safely",
        "metaDescription": "Fix read-only NTFS drives on Linux without risky ntfsfix metadata loss: disable Windows Fast Startup hiberfil.sys, mount ext4 via wsl --mount, or format exFAT.",
        "metaKeywords": "ubuntu ntfs drive mounted read only fast startup, powercfg h off ntfs dirty bit, mount ext4 on windows 11 wsl, ntfsfix corruption warning linux, macos ntfs read write macfuse vs exfat, cross platform ssd filesystem exfat allocation unit, ntfs3 kernel driver ubuntu read only, safely share drive windows mac linux",
        "description": "Stop external SSDs and dual-boot partitions from mounting read-only or corrupting directory trees when moving between Windows 11, macOS, and Ubuntu Linux. This filesystem interoperability guide explains how Windows Fast Startup writes hibernation state to hiberfil.sys and leaves an NTFS dirty flag that forces Linux ntfs3 and ntfs-3g into safe read-only mode—and why running ntfsfix blindly risks losing un-flushed metadata. You will learn how to disable Fast Startup cleanly via powercfg /h off, mount native Linux ext4 drives inside Windows 11 via wsl --mount, evaluate macOS NTFS options, and format exFAT safely with 128 KB clusters.",
        "excerpt": "Moving an external SSD or sharing a dual-boot partition across Windows 11, macOS, and Ubuntu frequently ends with read-only errors or sudden CHKDSK repairs. Most guides skip the real culprit: Windows Fast Startup writes a hibernation state into hiberfil.sys and leaves the NTFS volume dirty, causing Linux ntfs3 and ntfs-3g drivers to refuse writes—while running ntfsfix forcefully strips that safety bit and risks filesystem corruption. Learn how to disable Fast Startup with powercfg /h off, mount ext4 inside Windows 11 via wsl --mount, evaluate macOS NTFS options, and format exFAT cleanly.",
        "publishedAt": "2026-12-09T05:00:00.000Z",
        "updatedAt": "2026-12-09T05:00:00.000Z",
        "category": CATEGORY,
        "tags": ["NTFS", "ext4", "exFAT", "Linux", "Windows 11", "macOS"],
        "author": ADITYA,
        "altImage": "Cross-platform storage workflow comparing Windows Fast Startup hiberfil.sys dirty flags on NTFS, wsl --mount for ext4 in Windows 11, macOS NTFS limits, and exFAT interoperability",
        "svg_badge": "CROSS-OS FILESYSTEMS",
        "svg_title_1": "Mount NTFS, ext4 & exFAT Safely",
        "svg_title_2": "Across Windows, Mac & Linux",
        "svg_sub_1": "Stop read-only NTFS mounts and silent corruption caused by Windows Fast",
        "svg_sub_2": "Startup hiberfil.sys, mount ext4 via wsl --mount, and format exFAT right.",
        "svg_cards": [
            {
                "title": "Fix NTFS Read-Only",
                "sub": "Disable Fast Startup",
                "b1": "hiberfil.sys locks NTFS dirty",
                "b2": "Run powercfg /h off in Windows",
                "b3": "Avoid blind ntfsfix overrides",
            },
            {
                "title": "Mount ext4 Safely",
                "sub": "Native WSL2 & FUSE",
                "b1": "Use wsl --mount on Windows 11",
                "b2": "Avoid outdated Windows ext2fsd",
                "b3": "Check Linux kernel ntfs3 mode",
            },
            {
                "title": "Format exFAT Right",
                "sub": "Universal Shuttle SSD",
                "b1": "Read/write across all 3 OSes",
                "b2": "Always safely eject (no journal)",
                "b3": "128 KB clusters for large media",
            },
        ],
        "diagram_title": "Cross-Platform Filesystem Safety: Windows, macOS & Linux",
        "diagram_subtitle": "Avoid metadata corruption by clearing Windows hibernation and picking the right format",
        "diagram_steps": [
            {
                "title": "1. Clear Dirty NTFS",
                "line1": "Disable Fast Startup via",
                "line2": "powercfg /h off in Windows",
                "metric": "Clean NTFS Unmount",
            },
            {
                "title": "2. Avoid Unsafe Fix",
                "line1": "Run chkdsk /f in Windows",
                "line2": "instead of blind ntfsfix",
                "metric": "Metadata Preserved",
            },
            {
                "title": "3. WSL2 ext4 Mount",
                "line1": "Attach Linux partitions in",
                "line2": "Windows 11 with wsl --mount",
                "metric": "Real Kernel ext4 Driver",
            },
            {
                "title": "4. Use Clean exFAT",
                "line1": "Use exFAT for portable media",
                "line2": "and always run eject/sync",
                "metric": "3-OS Read/Write Sync",
            },
        ],
        "diagram_takeaway": "Disable Windows Fast Startup before sharing NTFS, and use chkdsk instead of ntfsfix.",
        "faq": [
            {
                "title": "Why does Ubuntu mount my Windows NTFS drive as read-only even though I shut down Windows?",
                "description": "By default, Windows 10 and Windows 11 Shut Down does not perform a true kernel unmount—it logs off your user session and hibernates the Windows kernel and filesystem cache into hiberfil.sys (Fast Startup). When Linux sees the NTFS hibernation metadata or dirty bit active, ntfs3 and ntfs-3g refuse write access to prevent corrupting files cached inside hiberfil.sys."
            },
            {
                "title": "Is it safe to fix a read-only NTFS drive on Ubuntu using sudo ntfsfix /dev/sdX?",
                "description": "Not if Windows hibernated or crashed with un-flushed writes. While ntfsfix clears the NTFS dirty flag and resets the journal so Linux mounts it read-write, ntfsfix does not actually replay Windows NTFS transactions or repair complex $MFT inconsistencies. Running it on a hibernated Windows drive can delete newly saved files or corrupt directory indexes when Windows resumes."
            },
            {
                "title": "How can I safely read and copy files from a Linux ext4 drive on Windows 11?",
                "description": "Avoid abandoned third-party Windows kernel drivers like Ext2Fsd, which frequently crash or corrupt modern ext4 metadata_csum features. On Windows 11, open an Administrator PowerShell and use Microsoft's built-in WSL2 attachment command: wsl --mount \\\\.\\PHYSICALDRIVE1 --partition 2, then browse the drive inside File Explorer under Linux -> Ubuntu -> /mnt/wsl."
            },
            {
                "title": "What is the safest filesystem for an external SSD shared daily between Windows, macOS, and Linux?",
                "description": "exFAT is the only widely supported filesystem with native read/write drivers built into Windows, macOS, and modern Linux kernels without third-party kexts or FUSE plugins. However, exFAT lacks a filesystem journal—making proper OS Eject / Safely Remove Hardware mandatory so power loss never corrupts the File Allocation Table."
            },
            {
                "title": "Why is macOS NTFS read-only and should I install MacFUSE / ntfs-3g on Apple Silicon?",
                "description": "Apple includes only a read-only NTFS driver in macOS. While commercial tools (Paragon NTFS, Tuxera) or open-source MacFUSE + ntfs-3g enable writes, MacFUSE requires lowering macOS Startup Security Policy to Reduced Security on Apple Silicon Macs to load third-party kernel extensions. Formatting portable shuttle drives as exFAT is far cleaner unless you strictly must read/write an existing NTFS disk."
            }
        ],
        "html": r"""
<p class="lead">Moving an external NVMe enclosure or sharing a secondary SSD across <strong>Windows 11</strong>, <strong>macOS</strong>, and <strong>Ubuntu Linux</strong> routinely ends in frustrating read-only mounts, missing folders, or surprise CHKDSK repair screens. Worse, quick terminal hacks like blindly running <code>ntfsfix</code> can silently scramble directory indexes when Windows left cached writes inside <code>hiberfil.sys</code>. This practical storage guide explains how <strong>NTFS</strong>, <strong>ext4</strong>, and <strong>exFAT</strong> behave across all three operating systems (see our deep comparison of <a href="/tech/apfs-vs-ntfs-vs-ext4-vs-btrfs-copy-on-write-filesystems-explained">journaling and copy-on-write filesystems</a>), how to disable Windows Fast Startup permanently, how to mount <strong>ext4</strong> natively in Windows 11 via <code>wsl --mount</code>, and how to handle macOS NTFS limits safely.</p>

<h2>1. Cross-Platform Filesystem Compatibility Matrix</h2>
<p>Before formatting a drive or installing third-party drivers, look at what each operating system supports natively out of the box—and where permission models or journaling gaps create silent risks:</p>

<table>
  <thead>
    <tr>
      <th>Filesystem</th>
      <th>Windows 11</th>
      <th>macOS (Sonoma/Sequoia)</th>
      <th>Ubuntu / Linux (Kernel 6.x)</th>
      <th>Journaling / Crash Safety</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>NTFS</strong></td>
      <td>Native Read/Write</td>
      <td>Read-Only natively (3rd-party for write)</td>
      <td>Native Read/Write (<code>ntfs3</code> / <code>ntfs-3g</code>)</td>
      <td>Journaled (<code>$LogFile</code>); locks on dirty/hibernated flag</td>
    </tr>
    <tr>
      <td><strong>exFAT</strong></td>
      <td>Native Read/Write</td>
      <td>Native Read/Write</td>
      <td>Native Read/Write (kernel 5.7+ <code>exfat</code>)</td>
      <td><strong>No journal</strong>; requires clean Eject every unplug</td>
    </tr>
    <tr>
      <td><strong>ext4</strong></td>
      <td>Via <code>wsl --mount</code> (Admin)</td>
      <td>Not native (FUSE / Linux VM)</td>
      <td>Native Read/Write</td>
      <td>Full metadata &amp; data journaling + checksums</td>
    </tr>
    <tr>
      <td><strong>APFS</strong></td>
      <td>Third-party Read-Only</td>
      <td>Native Read/Write</td>
      <td>Experimental FUSE Read-Only</td>
      <td>Copy-on-Write (macOS-exclusive)</td>
    </tr>
  </tbody>
</table>

<h2>2. Fixing Read-Only NTFS Drives on Ubuntu &amp; Linux (The Fast Startup Trap)</h2>
<p>If you dual-boot Ubuntu and Windows 11—or unplug an external NTFS SSD right after clicking Shut Down on Windows—Linux frequently mounts the partition read-only or throws: <code>volume is dirty and force flag is not set</code> or <code>Windows is hibernated, refused to mount</code>.</p>
<p>Why? Windows 10 and 11 enable <strong>Fast Startup</strong> by default. Clicking <em>Shut Down</em> logs out your desktop session and then hibernates the Windows kernel—including cached NTFS Master File Table (<code>$MFT</code>) writes—into <code>C:\hiberfil.sys</code>. If Linux forcefully writes new files onto that NTFS partition while Windows holds un-flushed filesystem state in memory, booting back into Windows causes Windows to overwrite your Linux edits with stale cached metadata.</p>

<h3>Step A: Disable Fast Startup &amp; Hibernation Properly Inside Windows</h3>
<p>If you share any internal or external NTFS drive with Linux (especially in a <a href="/how-to/how-to-dual-boot-ubuntu-linux-with-windows-11-bitlocker-secure-boot">BitLocker + Ubuntu dual-boot setup</a>), disable Fast Startup permanently inside Windows:</p>
<pre><code># Open Command Prompt or PowerShell as Administrator on Windows 11
# Option 1: Disable Fast Startup only (keeps Hibernate available if desired, though reboot is cleaner)
reg add "HKLM\SYSTEM\CurrentControlSet\Control\Session Manager\Power" /v HiberbootEnabled /t REG_DWORD /d 0 /f

# Option 2 (Recommended for Dual-Boot): Disable Hibernation &amp; delete hiberfil.sys entirely
powercfg /h off</code></pre>
<p>Also confirm via Control Panel &rarr; Power Options &rarr; <em>Choose what the power buttons do</em> that <strong>Turn on fast startup</strong> is unchecked (or gone after <code>powercfg /h off</code>). Afterward, perform a full <strong>Restart</strong> (not Sleep) in Windows and verify any external NTFS drive cleanly with:</p>
<pre><code># Run in Windows Admin terminal to replay any pending NTFS $LogFile transactions
chkdsk E: /f</code></pre>

<h3>Step B: Understanding Linux Kernel <code>ntfs3</code> vs. <code>ntfs-3g</code></h3>
<p>Modern Linux distributions (Ubuntu 22.04+, Fedora, Arch) ship Paragon's in-kernel <code>ntfs3</code> driver alongside legacy FUSE <code>ntfs-3g</code>. Kernel <code>ntfs3</code> is noticeably faster over USB 3.2 Gen 2 NVMe enclosures, yet it is also <strong>stricter</strong>: if Windows left a dirty volume bit set—even from a minor Windows sleep hiccup—<code>ntfs3</code> either refuses to mount or falls back to read-only silently. You can verify which driver mounted your drive and check kernel logs via:</p>
<pre><code># Check active NTFS driver (ntfs3 vs fuseblk/ntfs-3g) and mount options (ro vs rw)
mount | grep -i ntfs
sudo dmesg -T | grep -i ntfs3 | tail -n 10</code></pre>

<div class="callout">
  <strong>Why <code>sudo ntfsfix</code> Is Not a Real Repair Tool:</strong> Many Linux blog posts recommend running <code>sudo ntfsfix -d /dev/nvme0n1p3</code> to clear a dirty flag. Understand what <code>ntfsfix</code> actually does: it only resets the basic NTFS journal and clears the dirty bit so Linux mounts it read-write—it <strong>cannot</strong> repair damaged <code>$MFT</code> records or replay Windows hibernation caches. Always run <code>chkdsk /f</code> inside Windows whenever possible, and keep <code>ntfsfix</code> strictly for emergencies when Windows cannot boot.
</div>

<figure class="diagram-figure my-6">
  <img src="/posts/how-to-mount-ntfs-ext4-exfat-drives-across-windows-mac-linux-safely-diagram.svg" alt="Cross-platform storage workflow comparing Windows Fast Startup hiberfil.sys dirty flags on NTFS, wsl --mount for ext4 in Windows 11, macOS NTFS limits, and exFAT interoperability" width="1200" height="460" />
  <figcaption>Cross-OS filesystem safety rules: eliminate Windows hibernation locks before sharing NTFS, attach ext4 cleanly via Windows 11 WSL2, and protect unjournaled exFAT drives with clean ejects.</figcaption>
</figure>

<h2>3. Mounting Linux <code>ext4</code> Drives Safely Inside Windows 11 (No Sketchy Drivers)</h2>
<p>If your external backup SSD is formatted as <code>ext4</code> (or you pulled an NVMe drive from a Ubuntu homelab) and you need to read or copy files on a Windows 11 PC, skip old abandoned Windows drivers like Ext2Fsd—they lack support for modern 64-bit <code>ext4</code> checksums and can silently corrupt superblocks.</p>
<p>Instead, Windows 11 ships native Linux kernel support via <strong>WSL2</strong> (requires Administrator PowerShell):</p>
<pre><code># 1. List physical disk DeviceIDs (e.g., \\.\PHYSICALDRIVE1) and partitions
GET-CimInstance -query "SELECT * from Win32_DiskDrive" | Select DeviceID, Model, Size

# 2. Attach the entire disk (or specific --partition number) directly into WSL2
wsl --mount \\.\PHYSICALDRIVE1 --bare

# Or mount a known ext4 partition directly (partition index starts at 1)
wsl --mount \\.\PHYSICALDRIVE1 --partition 2 --type ext4

# 3. Access files inside Windows File Explorer under:
#    Linux -&gt; Ubuntu -&gt; /mnt/wsl/PHYSICALDRIVE1p2
# Or copy inside WSL bash with full POSIX permissions preserved:
wsl ls -la /mnt/wsl/

# 4. ALWAYS unmount cleanly before unplugging the USB enclosure!
wsl --unmount \\.\PHYSICALDRIVE1</code></pre>
<p>Note a key limitation: <code>wsl --mount</code> attaches an entire physical disk, not a single partition hosted on the exact same NVMe drive currently running Windows itself. For dual-boot internal drives sharing the same SSD, keep a dedicated exFAT or clean-shutdown NTFS data partition—or transfer files over LAN via SMB3 (see our <a href="/how-to/how-to-access-home-nas-shared-folders-smb3-windows-11-24h2-error">Windows 11 SMB3 shared folder guide</a>).</p>

<h2>4. Handling NTFS &amp; External Drives on macOS Safely</h2>
<p>macOS mounts NTFS drives <strong>read-only</strong> out of the box—you can copy photos off a Windows drive without installing anything, yet Finder grays out Paste and New Folder. You have three realistic paths:</p>
<ul>
  <li><strong>Path 1 (Best for Everyday Cross-OS SSDs): Format as exFAT.</strong> If the drive is a portable shuttle SSD used across Mac, Windows, and Linux, back up its data first and format as <strong>exFAT</strong>. Format it on Windows or macOS Disk Utility using <strong>GUID Partition Map (GPT)</strong> (never Apple's legacy MBR/FAT quirks if larger than 2 TB). Check our <a href="/how-to/how-to-fix-macos-external-drive-not-mounting-apfs-disk-utility-fsck">macOS external drive troubleshooting guide</a> if Disk Utility hides the physical parent disk behind <em>Show Only Volumes</em>.</li>
  <li><strong>Path 2 (Commercial macOS NTFS Drivers):</strong> Paid drivers like <strong>Paragon NTFS for Mac</strong> or <strong>Tuxera NTFS</strong> provide fast, polished read/write support on Apple Silicon without disabling SIP, though they still require approving a third-party system extension.</li>
  <li><strong>Path 3 (Free Open-Source MacFUSE + ntfs-3g):</strong> Works via Homebrew, yet on Apple Silicon Macs (M1–M4) loading MacFUSE kernel extensions requires booting into macOS Recovery and lowering Startup Security Policy to <em>Reduced Security</em>. For most users, keeping an exFAT shuttle drive—or sharing over local SMB—beats weakening Apple Silicon boot security.</li>
</ul>

<h2>5. How to Format &amp; Protect <code>exFAT</code> Against Silent Corruption</h2>
<p>Because <code>exFAT</code> eliminates the 4 GB file limit of FAT32 and works natively on Windows, macOS, Linux, iPadOS, and Android, it dominates portable SSD workflows. However, exFAT has <strong>no filesystem journal</strong> (unless you use proprietary TexFAT, which desktop OSes ignore) and does <strong>not</strong> store POSIX ownership or execute bits—meaning you should never host active Git repositories, Steam libraries requiring symlinks, or Docker volumes on an exFAT drive. Keep these practices in place for media and backup shuttles:</p>
<ol>
  <li><strong>Use 128 KB allocation units (cluster size) for large media drives:</strong> Formatting a 2 TB SSD with tiny 4 KB clusters bloats the exFAT allocation bitmap and slows large transfers. Formatting inside Windows or Linux with 128 KB clusters balances speed and space cleanly:
    <pre><code># Linux: format partition /dev/sdb1 cleanly as exFAT with label SHUTTLE_SSD
sudo mkfs.exfat -n SHUTTLE_SSD -c 128K /dev/sdb1

# Repair a dirty exFAT drive cleanly on Linux before mounting
sudo fsck.exfat -r /dev/sdb1</code></pre>
  </li>
  <li><strong>Clean up macOS dot-underscore clutter if needed:</strong> When macOS writes to exFAT or NTFS, Finder creates hidden <code>._filename</code> AppleDouble resource fork files. Inside macOS Terminal, run <code>dot_clean /Volumes/SHUTTLE_SSD</code> before ejecting if those sidecar files confuse smart TVs or Linux scripts.</li>
  <li><strong>Never yank the USB-C cable mid-write or without Ejecting:</strong> Even when Windows Explorer finishes a progress bar, dirty pages often linger in RAM write-back caches. Run <strong>Safely Remove Hardware</strong> (Windows), <strong>Eject</strong> (macOS), or <code>sync &amp;&amp; sudo umount /mnt/usb</code> (Linux) before unplugging. If an un-ejected exFAT drive suddenly turns RAW on Windows, follow our <a href="/how-to/how-to-fix-corrupted-usb-flash-drive-windows-diskpart-testdisk-recovery">corrupted RAW drive recovery guide</a> using TestDisk before running any destructive format.</li>
</ol>

<h2>6. BitLocker NTFS Drives on Linux &amp; Safe Dual-Boot <code>/etc/fstab</code> Checklist</h2>
<p>Windows 11 Pro and many modern OEM laptops encrypt internal NTFS drives automatically with <strong>BitLocker</strong>. If Ubuntu sees an encrypted BitLocker partition rather than a standard NTFS dirty flag, neither <code>ntfs3</code> nor <code>ntfs-3g</code> can mount it directly—trying to repair it with <code>ntfsfix</code> will fail or risk damaging the BitLocker header! Instead, unlock it cleanly in read/write mode via <code>cryptsetup</code> (built into modern Linux distributions) using your 48-digit BitLocker recovery key:</p>
<pre><code># Unlock a BitLocker-encrypted Windows partition cleanly on Ubuntu/Debian
sudo cryptsetup bitlkOpen /dev/nvme0n1p3 win_unlocked
sudo mkdir -p /mnt/win_data
sudo mount -t ntfs3 /dev/mapper/win_unlocked /mnt/win_data</code></pre>

<p>When permanently mounting an unencrypted shared NTFS or exFAT partition inside Ubuntu's <code>/etc/fstab</code>, never hardcode <code>/dev/sdb1</code> (drive letters shift on reboot)—always use the partition's UUID from <code>blkid</code> and include <code>nofail</code> so an unplugged external SSD never stalls Linux boot into emergency shell:</p>
<pre><code># Find exact UUID and filesystem TYPE
sudo blkid

# Safe /etc/fstab example for an internal shared exFAT partition (replace UUID and uid/gid)
UUID=1A2B-3C4D  /mnt/shared  exfat  defaults,uid=1000,gid=1000,umask=0022,nofail,x-systemd.device-timeout=5  0  0

# Safe /etc/fstab example for a clean-shutdown NTFS partition using modern kernel ntfs3
UUID=01D987654321ABCD  /mnt/win_data  ntfs3  defaults,uid=1000,gid=1000,umask=0022,nofail,prealloc  0  0</code></pre>
<p>Test any <code>/etc/fstab</code> edit immediately with <code>sudo systemctl daemon-reload &amp;&amp; sudo mount -a</code> before rebooting so typos are caught live in your terminal. Always initialize drives larger than 2 TB with a <strong>GPT</strong> partition table rather than legacy MBR so every operating system addresses full capacity cleanly.</p>
""",
    },
    {
        "id": 696,
        "slug": "how-to-check-linux-server-disk-io-memory-oom-kills-dmesg-iotop",
        "title": "How to Diagnose Linux Server Crashes: Check OOM Kills, Disk I/O Wait & CPU Steal (dmesg, iotop, zram)",
        "metaTitle": "Check Linux OOM Kills, Disk I/O Wait & CPU Steal (dmesg/iotop)",
        "metaDescription": "Diagnose frozen Linux VPS or mini-PC services after crashes: spot OOM kills in dmesg, measure %iowait and %st in vmstat, iostat, and iotop, and configure zram.",
        "metaKeywords": "linux check oom killer dmesg killed process, linux high iowait disk bottleneck iotop, vmstat cpu steal time noisy neighbor vps, systemd psi memorypressure linux, configure zram ubuntu server swap, iostat xz await queue depth linux, mysql node js killed suddenly linux, diagnose frozen linux vps ssh slow",
        "description": "Quickly pinpoint why a Linux VPS or mini-PC suddenly killed MySQL, Node.js, or Docker containers—or froze SSH sessions with load averages spiking past 20. This field triage guide walks through catching silent Out-of-Memory kills via dmesg -T and journalctl, reading free -h MemAvailable accurately, separating genuine NVMe or network storage bottlenecks (%iowait and await) from noisy-neighbor hypervisor throttling (%st CPU steal) using vmstat 1, iostat -xz 1, sar, and iotop, inspecting systemd PSI MemoryPressure alerts, capping MySQL/Node.js memory footprints, and hardening low-RAM servers with compressed zram plus an emergency swapfile.",
        "excerpt": "When MySQL, Node.js, or a Docker worker vanishes overnight on a Linux VPS—or SSH takes 15 seconds just to echo a keystroke—generic top readings rarely tell you whether RAM exhaustion, slow disk I/O wait, or hypervisor CPU steal caused the outage. Learn how to pull forensic proof of Linux OOM Killer victims via dmesg -T and journalctl, isolate disk await latency from noisy-neighbor %st steal with vmstat 1, iostat -xz 1, sar, and iotop, check Pressure Stall Information (PSI), cap runaway service memory, and deploy fast zram + swapfile guardrails.",
        "publishedAt": "2026-12-09T04:50:00.000Z",
        "updatedAt": "2026-12-09T04:50:00.000Z",
        "category": CATEGORY,
        "tags": ["Linux", "Performance", "OOM Killer", "Disk I/O", "zram", "Sysadmin"],
        "author": DEEPAK,
        "altImage": "Four-stage Linux server crash and bottleneck triage pipeline checking dmesg OOM kills, vmstat %wa and %st steal, iostat/iotop await latency, and zram/swapfile hardening",
        "svg_badge": "LINUX SERVER TRIAGE",
        "svg_title_1": "Diagnose Linux OOM Kills",
        "svg_title_2": "Disk I/O Wait & CPU Steal",
        "svg_sub_1": "Catch silent Out-of-Memory kills in dmesg, isolate %iowait vs VPS %st",
        "svg_sub_2": "hypervisor steal using vmstat, iostat & iotop, and stabilize RAM with zram.",
        "svg_cards": [
            {
                "title": "Spot OOM Kills",
                "sub": "dmesg & journalctl",
                "b1": "grep -i killed / Out of memory",
                "b2": "Check systemd-oomd PSI events",
                "b3": "Read rss/oom_score_adj logs",
            },
            {
                "title": "Isolate %wa vs %st",
                "sub": "vmstat, iostat, iotop",
                "b1": "vmstat 1 separates %wa & %st",
                "b2": "iostat -xz flags await > 20ms",
                "b3": "iotop -oP finds live disk hogs",
            },
            {
                "title": "Harden Memory",
                "sub": "zram & Log Caps",
                "b1": "Enable zram-tools LZ4/zstd",
                "b2": "Add emergency SSD swapfile",
                "b3": "Cap journald & container logs",
            },
        ],
        "diagram_title": "Linux Server Freeze & Process Crash Triage Pipeline",
        "diagram_subtitle": "Verify OOM kills first, split disk %iowait from hypervisor %st steal, then add zram & I/O caps",
        "diagram_steps": [
            {
                "title": "1. Forensics (OOM)",
                "line1": "Query dmesg -T and",
                "line2": "journalctl for Killed process",
                "metric": "Confirm RAM Exhaustion",
            },
            {
                "title": "2. CPU/IO Triage",
                "line1": "Run vmstat 1 to separate",
                "line2": "%wa disk wait vs %st steal",
                "metric": "Isolate Disk vs Host",
            },
            {
                "title": "3. Pinpoint Offender",
                "line1": "Trace await in iostat -xz",
                "line2": "and live PIDs in iotop -oP",
                "metric": "Exact PID & Device",
            },
            {
                "title": "4. Harden Server",
                "line1": "Configure zram + swapfile",
                "line2": "and cap journald/Docker logs",
                "metric": "Zero Surprise Crashes",
            },
        ],
        "diagram_takeaway": "High load average is not always CPU: inspect %wa disk wait, %st steal, and dmesg OOM.",
        "faq": [
            {
                "title": "How do I tell if Linux killed MySQL or Node.js due to Out of Memory (OOM) vs an app crash?",
                "description": "Application crashes usually write an uncaught exception stack trace to the app log or stderr. By contrast, when the Linux kernel runs out of free pages, it sends an unblockable SIGKILL (exit code 137) silently—the process never logs a shutdown line. Running dmesg -T | grep -iE 'oom|killed process|out of memory' immediately reveals the exact timestamp, oom_score, and victim PID."
            },
            {
                "title": "Why is my Linux server load average at 15.0 when CPU usage shows 5% idle?",
                "description": "Linux load average counts both runnable processes (R state) and processes stuck in uninterruptible disk sleep (D state). If an NVMe SSD is failing, a swap storm is thrashing disk blocks, or a remote NFS mount stalled, dozens of threads pile up in D state, driving load average through the roof while %us CPU sits low and %wa (iowait) climbs past 40%."
            },
            {
                "title": "What does %st (CPU steal) in vmstat or top mean on a cloud VPS?",
                "description": "Steal time (%st) measures the percentage of time your virtual CPU wanted to run instructions, yet the underlying cloud hypervisor scheduled another tenant's VM onto the physical core instead. Sustained %st above 10% indicates noisy-neighbor oversubscription or CPU credit exhaustion (such as AWS T3 burstable limits), which cannot be fixed by optimizing your Linux config—you must upgrade or migrate hosts."
            },
            {
                "title": "Should I use zram instead of a disk swapfile on a small 2 GB or 4 GB VPS?",
                "description": "Combining compressed zram in RAM with a modest SSD swapfile gives the best stability. zram compresses cold memory pages (often at a 2.5x–3x ratio using zstd or lz4) in microseconds without touching SSD endurance or incurring disk iowait stalls. Adding a small 1–2 GB SSD swapfile underneath zram acts as a safety valve for rare bursts."
            },
            {
                "title": "How do I check Linux Pressure Stall Information (PSI) for memory or disk starvation before an OOM happens?",
                "description": "Modern kernels (5.x+) expose real-time contention counters in /proc/pressure/memory, /proc/pressure/io, and /proc/pressure/cpu. Reading cat /proc/pressure/memory shows the exact percentage of time tasks stalled waiting on memory reclaim over 10s, 60s, and 300s windows—and systemd-oomd uses those exact PSI thresholds to prevent total system lockups."
            }
        ],
        "html": r"""
<p class="lead">When a 2 GB cloud VPS or home mini-PC suddenly drops MySQL, Node.js, or Docker workers overnight—or SSH sessions lag for ten seconds between keystrokes while load average climbs past 15—glancing only at <code>top</code> CPU percentages hides the true failure. High load in Linux frequently stems from silent <strong>OOM Killer</strong> terminations, swap thrashing, failing storage pushing <strong>%iowait</strong> through the roof, or hypervisor <strong>CPU steal (%st)</strong> from noisy neighbors. This server forensics guide shows how to spot killed PIDs via <code>dmesg -T</code>, separate disk latency from host throttling using <code>vmstat</code>, <code>iostat -xz</code>, and <code>iotop</code>, inspect kernel <strong>PSI</strong> pressure, and stabilize memory with compressed <strong>zram</strong>.</p>

<h2>1. Check Kernel OOM Killer Logs First (<code>dmesg -T</code> &amp; <code>journalctl</code>)</h2>
<p>When a service vanishes with exit code <code>137</code> (<code>SIGKILL</code>) and zero error lines in its own application log, suspect the Linux Out-of-Memory (OOM) Killer or <code>systemd-oomd</code> first. Because the kernel kills the process instantly to preserve system memory, the application gets zero chance to flush a crash dump.</p>
<pre><code># Print kernel OOM kills with human-readable local timestamps (-T)
sudo dmesg -T | grep -iE "killed process|out of memory|oom-kill|invoked oom-killer"

# Query systemd journal across reboots (vital if the node crashed/rebooted after an OOM)
sudo journalctl -k --since "48 hours ago" | grep -iE "oom|killed process|memory"

# Check systemd-oomd user-space kills (common on Ubuntu 22.04/24.04 desktops &amp; servers)
sudo journalctl -u systemd-oomd --since "48 hours ago"</code></pre>

<p>Read the OOM summary line carefully: <code>Out of memory: Killed process 4812 (mysqld) total-vm:2410512kB, anon-rss:1420100kB</code>. Notice three critical clues inside that kernel dump:</p>
<ul>
  <li><strong><code>anon-rss</code> vs. <code>total-vm</code>:</strong> <code>anon-rss</code> shows how much real physical RAM the victim occupied right before death; ignore inflated <code>total-vm</code> values caused by virtual memory mappings.</li>
  <li><strong>The <code>Tasks state (memory values in pages)</code> table directly above the kill line:</strong> Inspect every row to see whether MySQL actually leaked memory, or whether 24 runaway PHP-FPM/Node worker children consumed 90 MB each and pushed MySQL (carrying the highest single <code>oom_score</code>) over the cliff.</li>
  <li><strong><code>oom_score_adj</code>:</strong> Inspect current scores live via <code>grep -H . /proc/*/oom_score | sort -t: -k2 -nr | head -n 10</code> so you know which process sits next in line before an outage occurs.</li>
</ul>

<h3>Protect Critical Daemons &amp; Cap Runtime Memory Limits</h3>
<p>If an unruly build script or cache job keeps triggering the OOM Killer against PostgreSQL or SSH, set explicit cgroup v2 memory guardrails inside systemd unit overrides (<code>sudo systemctl edit myapp.service</code> with <code>MemoryHigh=700M</code> and <code>MemoryMax=900M</code>), cap Docker containers, and tune runtime ceilings directly—for example setting <code>NODE_OPTIONS="--max-old-space-size=512"</code> for Node.js workers or tightening MySQL's <code>innodb_buffer_pool_size</code> to 40–50% of host RAM on shared 2 GB servers. Remember to pair this with proper <a href="/how-to/how-to-fix-docker-disk-full-overlay2-build-cache-log-bloat-linux">Docker container log rotation</a> so runaway logs don't fill your disk simultaneously.</p>

<figure class="diagram-figure my-6">
  <img src="/posts/how-to-check-linux-server-disk-io-memory-oom-kills-dmesg-iotop-diagram.svg" alt="Four-stage Linux server crash and bottleneck triage pipeline checking dmesg OOM kills, vmstat %wa and %st steal, iostat/iotop await latency, and zram/swapfile hardening" width="1200" height="460" />
  <figcaption>Server freeze triage sequence: pull OOM evidence from dmesg/journalctl, separate disk %wa from VPS %st in vmstat, isolate offending PIDs via iostat and iotop, and deploy zram protection.</figcaption>
</figure>

<h2>2. Separate Disk I/O Wait (<code>%wa</code>) from Hypervisor CPU Steal (<code>%st</code>)</h2>
<p>A frozen terminal doesn't always mean your CPU is busy. Run <code>vmstat 1</code> for 10 seconds to get a bird's-eye view of process queues, swapping, disk blocks, and CPU distribution (skip the first summary line, which averages metrics since boot):</p>
<pre><code>vmstat 1 10</code></pre>

<table>
  <thead>
    <tr>
      <th><code>vmstat</code> Column</th>
      <th>Healthy Range</th>
      <th>Danger Threshold</th>
      <th>What It Proves</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>r</code> (runnable)</td>
      <td>&le; vCPU core count</td>
      <td>&gt; 3&times; vCPU count</td>
      <td>True CPU thread contention (too many active workers)</td>
    </tr>
    <tr>
      <td><code>b</code> (blocked)</td>
      <td>0–1</td>
      <td>Sustained &ge; 2</td>
      <td>Processes stuck in uninterruptible D-state waiting on storage/NFS</td>
    </tr>
    <tr>
      <td><code>si / so</code> (swap in/out)</td>
      <td>0 / 0</td>
      <td>Non-zero continuously</td>
      <td>Active memory thrashing to disk swap</td>
    </tr>
    <tr>
      <td><code>wa</code> (% iowait)</td>
      <td>&lt; 5%</td>
      <td>&gt; 20% sustained</td>
      <td>CPU cores sitting idle waiting on slow SSD/HDD/network disk requests</td>
    </tr>
    <tr>
      <td><code>st</code> (% CPU steal)</td>
      <td>0%</td>
      <td>&gt; 5–10% sustained</td>
      <td>Cloud hypervisor starving your VM for physical CPU cycles</td>
    </tr>
  </tbody>
</table>

<p>If <code>st</code> spikes past 10% whenever your site slows down, your code isn't the bottleneck—your VPS provider is oversubscribing physical cores or throttling burstable CPU credits. No amount of Linux sysctl tuning fixes hypervisor steal; you must upgrade to dedicated vCPUs or migrate providers.</p>

<h2>3. Pinpoint Slow Storage &amp; Heavy Disk Writers (<code>iostat -xz</code> &amp; <code>iotop</code>)</h2>
<p>When <code>vmstat</code> shows high <code>wa</code> and blocked <code>b</code> processes, measure block device latency first with <code>iostat</code> (from the <code>sysstat</code> package) and then trace the exact offending PID with <code>iotop</code> or <code>pidstat</code>:</p>

<pre><code># Install diagnostic tools on Ubuntu/Debian if missing
sudo apt update &amp;&amp; sudo apt install -y sysstat iotop-c

# Measure real-time block device latency &amp; queue saturation every 1 second
iostat -xz 1

# Show ONLY processes currently performing disk read/write I/O (-o) with accumulated totals (-a)
sudo iotop -aoP

# Alternative: track per-PID disk I/O + identify D-state (uninterruptible I/O sleep) tasks
pidstat -d 1
ps -eo pid,stat,wchan:24,comm | grep '^ *[0-9]* *D'</code></pre>

<ul>
  <li><strong>Inspect <code>await</code> and <code>aqu-sz</code> (queue depth) in <code>iostat -xz</code>:</strong> On a healthy NVMe SSD, <code>await</code> sits under <code>1–3 ms</code>. On cloud network block storage (EBS/Ceph), normal <code>await</code> sits around <code>2–8 ms</code>. When <code>await</code> climbs above <code>30–100 ms</code> and <code>%util</code> approaches <code>100%</code>, either a rogue process is hammering synchronous writes (<code>fsync</code>), swap thrashing is saturating IOPS, or the physical SSD is wearing out—verify drive wear and SMART media errors with <a href="/apps/best-free-ssd-nvme-benchmark-smart-health-apps-crystaldiskinfo-gsmartcontrol">GSmartControl or nvme-cli diagnostics</a>.</li>
  <li><strong>Trace live culprits with <code>iotop -aoP</code> and <code>D</code>-state checks:</strong> Look immediately for unexpected backup jobs (<code>rsync</code>, <code>restic</code>), runaway <code>rsyslogd</code>/<code>systemd-journald</code> error loops, stalled NFS mounts (visible under <code>wchan</code> as <code>rpc_wait</code>), or unindexed SQLite/MySQL queries hammering temporary tables on disk.</li>
</ul>

<h2>4. Inspect Real-Time PSI &amp; Historical <code>sar</code> Logs for Overnight Outages</h2>
<p>Traditional tools only tell you how full RAM looks—they miss how hard the kernel is fighting to reclaim cache pages right before an OOM freeze. Before panicking over <code>free -h</code> showing tiny numbers in the <code>free</code> column, always read the <strong><code>available</code></strong> column (<code>MemAvailable</code>): Linux aggressively uses spare RAM for disk read caches (<code>buff/cache</code>) and instantly reclaims those clean pages whenever an app needs memory.</p>
<p>To measure real memory starvation, read Linux <strong>Pressure Stall Information (PSI)</strong>, which reports the exact percentage of wall-clock time that tasks stalled waiting on memory, I/O, or CPU—and enable <code>sysstat</code> historical collection (<code>ENABLED="true"</code> in <code>/etc/default/sysstat</code>) so you can replay overnight CPU steal, I/O wait, and RAM spikes hours after a freeze:</p>
<pre><code># Check memory, I/O, and CPU stall percentages (avg10 / avg60 / avg300 seconds)
head -n 5 /proc/pressure/memory /proc/pressure/io /proc/pressure/cpu

# Read real available memory vs reclaimable page cache
free -h

# Modern systemd per-service resource telemetry
systemd-cgtop -m

# Replay yesterday's or today's historical CPU (%iowait / %steal) and disk I/O via sar
sar -u -f /var/log/sysstat/sa$(date +%d)
sar -r -f /var/log/sysstat/sa$(date +%d)</code></pre>
<p>Focus on the <code>some</code> and <code>full</code> lines inside <code>/proc/pressure/memory</code>. If <code>some avg10</code> exceeds <code>15–20%</code> and <code>full avg10</code> climbs past <code>5%</code>, the server is actively thrashing page cache and is seconds away from an OOM event or sluggish SSH freeze. Similarly, if you spot the kernel thread <code>kswapd0</code> consuming 90–100% of a CPU core in <code>top</code> alongside continuous <code>si/so</code> swap churn, Linux is spending nearly all its cycles scanning page tables for reclaimable memory—an immediate early warning to add <code>zram</code> or cap worker processes before an overnight crash.</p>

<h2>5. Harden Low-RAM Servers With <code>zram</code> + Emergency Swapfile</h2>
<p>Running a Linux server with zero swap at all does <em>not</em> make it faster—it forces the kernel to evict clean executable pages repeatedly until the OOM Killer strikes suddenly. As explained in our <a href="/tech/ram-compression-zram-swapfile-android-lmkd-memory-management-explained">zram memory compression architecture guide</a>, enabling in-RAM compressed <strong>zram</strong> lets Linux compress inactive anonymous pages at roughly 2.5&times;–3&times; density in microseconds without hitting disk I/O.</p>

<pre><code># Configure fast zstd zram on Ubuntu/Debian
sudo apt install -y zram-tools

sudo tee /etc/default/zramswap &gt; /dev/null &lt;&lt;'EOF'
ALGO=zstd
PERCENT=50
PRIORITY=100
EOF

sudo systemctl restart zramswap
swapon --show</code></pre>

<p>On top of high-priority <code>zram</code> (priority <code>100</code>), keep a modest 1–2 GB disk swapfile at low priority (<code>10</code>) as an emergency overflow buffer—making sure never to use <code>fallocate</code> on CoW filesystems like Btrfs (use <code>dd</code> on Btrfs or standard <code>mkswap</code> on ext4):</p>
<pre><code># Optional 2 GB emergency ext4 swapfile underneath zram
sudo fallocate -l 2G /swapfile
sudo chmod 600 /swapfile
sudo mkswap /swapfile
sudo swapon -p 10 /swapfile
echo '/swapfile none swap sw,pri=10 0 0' | sudo tee -a /etc/fstab

# Tune sysctl for zram + low-latency server response
sudo tee /etc/sysctl.d/99-zram-tuning.conf &gt; /dev/null &lt;&lt;'EOF'
vm.swappiness=100
vm.page-cluster=0
vm.watermark_boost_factor=0
EOF
sudo sysctl --system</code></pre>

<div class="callout">
  <strong>Why <code>vm.swappiness=100</code> Works With zram:</strong> Unlike spinning HDDs, swapping cold pages into RAM-backed <code>zram</code> takes microseconds and leaves clean disk cache pages warm for database reads. Only raise <code>vm.swappiness</code> toward <code>100–150</code> when <code>zram</code> is your top-priority swap device; if you only have a slow SSD swapfile without zram, keep <code>vm.swappiness=10</code> to avoid disk wear and I/O stalls.
</div>

<h2>6. Stop Infinite Log Storms Before They Exhaust Disk &amp; IOPS</h2>
<p>A subtle failure mode combines both problems above: an unpatched service fails every 10 milliseconds, triggering an infinite retry loop that floods <code>/var/log/journal</code> and pushes disk <code>await</code> to 200 ms, or a nightly <code>tar</code> / <code>restic</code> backup job saturates SSD write queues and freezes database queries. Keep <code>systemd-journald</code> bounded cleanly and run heavy backup scripts under low CPU and I/O priority (<code>nice</code> and <code>ionice</code>) alongside regular <a href="/how-to/how-to-fix-ubuntu-linux-apt-held-back-broken-packages-dpkg-lock">APT package maintenance</a> or <a href="/apps/best-open-source-log-viewer-json-inspector-apps-lnav-klp-dadroit">offline log auditing</a>:</p>
<pre><code># Check current journald disk consumption
journalctl --disk-usage

# Cap persistent journal logs permanently (e.g., max 500M)
sudo mkdir -p /etc/systemd/journald.conf.d
sudo tee /etc/systemd/journald.conf.d/size-limit.conf &gt; /dev/null &lt;&lt;'EOF'
[Journal]
SystemMaxUse=500M
RuntimeMaxUse=100M
EOF

sudo systemctl restart systemd-journald

# Throttle heavy nightly backup jobs so live MySQL/Nginx I/O never stalls
nice -n 19 ionice -c 3 restic backup /srv/appdata</code></pre>
<p>Note that <code>ionice -c 3</code> (Idle I/O scheduling class) works cleanly with Linux block schedulers like <code>bfq</code> or <code>mq-deadline</code> on SATA/virtual disks—inspect your active scheduler via <code>cat /sys/block/*/queue/scheduler</code>. Pairing capped <code>journald</code> storage, Docker log rotation, <code>zram</code> compression, low-priority backup I/O, and periodic <code>iostat</code>/<code>dmesg</code> checks prevents 90% of mysterious overnight VPS lockups before they wake you up.</p>
""",
    },
]


if __name__ == "__main__":
    svg_errs = check_svg_limits(POSTS)
    meta_errs = check_meta_and_word_counts(POSTS)
    if svg_errs or meta_errs:
        sys.exit(1)
    save_batch(POSTS, PLANNED_ROUTES)
    print("ALL 5 HOW-TO POSTS (692-696) SAVED SUCCESSFULLY!")
