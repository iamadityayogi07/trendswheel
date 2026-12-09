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
        "id": 687,
        "slug": "how-to-access-home-nas-shared-folders-smb3-windows-11-24h2-error",
        "title": "How to Fix Windows 11 24H2 NAS Shared Folder SMB3 Errors & 0x80070035 (2026)",
        "metaTitle": "Fix Windows 11 24H2 NAS SMB3 Errors & 0x80070035 (Synology/TrueNAS)",
        "metaDescription": "Fix Windows 11 24H2 SMB guest block and 0x80070035 errors on Synology, TrueNAS, OMV, or router NAS: set Samba users, SMB signing, and Credential Manager.",
        "metaKeywords": "windows 11 24h2 smb error, unauthenticated guest access blocked windows 11, smb 0x80070035 nas fix, set-smbclientconfiguration requiresecuritysignature, synology truenas windows 11 24h2, smbpasswd -a samba user, smb 3.1.1 encryption windows 11, openmediavault windows 11 share error",
        "description": "Resolve Windows 11 24H2 SMB share connection failures including error 0x80070035 and the policy alert stating your organization blocks unauthenticated guest access when mapping Synology DSM, TrueNAS SCALE, OpenMediaVault, or Wi-Fi router USB storage. Instead of weakening Windows security by blindly enabling insecure guest logons, this step-by-step guide walks through verifying TCP port 445 and Private network discovery, creating dedicated Samba credentials via smbpasswd -a, enforcing SMB 3.1.1 signing and AES-128-GCM encryption, purging stale Windows Credential Manager tokens with cmdkey, and toggling PowerShell Set-SmbClientConfiguration RequireSecuritySignature only for legacy embedded appliances that genuinely lack cryptographic SMB signing.",
        "excerpt": "Upgrading to Windows 11 24H2 enforces mandatory SMB packet signing and blocks unauthenticated guest logons by default, immediately breaking mapped drives on home Synology DSM, TrueNAS SCALE, OpenMediaVault, and router USB NAS shares with error 0x80070035 or guest access rejections. Follow this secure troubleshooting walkthrough to test TCP port 445 reachability, create authenticated Samba accounts using smbpasswd -a, align server-side SMB 3.1.1 signing and AES encryption, purge cached Microsoft account credentials via cmdkey, and safely adjust Set-SmbClientConfiguration in PowerShell only when older embedded router appliances cannot negotiate signed SMB sessions.",
        "publishedAt": "2026-12-09T06:20:00.000Z",
        "updatedAt": "2026-12-09T06:20:00.000Z",
        "category": CATEGORY,
        "tags": ["Windows 11 24H2", "SMB3", "NAS", "Synology", "TrueNAS", "Samba"],
        "author": ADITYA,
        "altImage": "Four-stage Windows 11 24H2 SMB3 NAS troubleshooting workflow covering guest block diagnosis, smbpasswd user creation, Credential Manager cleanup, and SMB signing configuration",
        "svg_badge": "WINDOWS 11 SMB3 FIX",
        "svg_title_1": "Fix Windows 11 24H2 NAS",
        "svg_title_2": "SMB3 Signing & 0x80070035 Errors",
        "svg_sub_1": "Eliminate unauthenticated guest access blocks on Synology, TrueNAS, OMV,",
        "svg_sub_2": "and router USB shares using Samba accounts, cmdkey, and SMB 3.1.1.",
        "svg_cards": [
            {
                "title": "Why 24H2 Breaks",
                "sub": "Guest & Signing Lock",
                "b1": "Guest logons blocked by policy",
                "b2": "SMB signing mandatory default",
                "b3": "Triggers 0x80070035 & prompts",
            },
            {
                "title": "Samba Auth Fix",
                "sub": "Create Real NAS Users",
                "b1": "Add user with smbpasswd -a",
                "b2": "Disable anonymous guest share",
                "b3": "Enable SMB 3.1.1 signing/AES",
            },
            {
                "title": "Windows Cleanup",
                "sub": "Credentials & Client",
                "b1": "Purge stale tokens via cmdkey",
                "b2": "Set Private network profile",
                "b3": "Bypass signing only if legacy",
            },
        ],
        "diagram_title": "Windows 11 24H2 SMB3 Authentication & Signing Resolution Path",
        "diagram_subtitle": "Replacing guest shares with authenticated SMB 3.1.1 sessions on Synology, TrueNAS & Linux",
        "diagram_steps": [
            {
                "title": "1. Error Triage",
                "line1": "Spot guest block vs signing",
                "line2": "mismatch or 0x80070035 path",
                "metric": "Verify TCP Port 445",
            },
            {
                "title": "2. NAS Accounts",
                "line1": "Create Samba user via UI or",
                "line2": "smbpasswd -a & map ACLs",
                "metric": "Zero Anonymous Guests",
            },
            {
                "title": "3. SMB 3.1.1 Config",
                "line1": "Enable server signing and",
                "line2": "AES-128-GCM encryption",
                "metric": "SMB Signing Mandatory",
            },
            {
                "title": "4. Client Cleanup",
                "line1": "Wipe old cmdkey caches and",
                "line2": "map \\\\NAS-IP\\share cleanly",
                "metric": "Persistent Z: Drive",
            },
        ],
        "diagram_takeaway": "Create Samba accounts and server signing instead of disabling Windows 11 guest blocks.",
        "faq": [
            {
                "title": "Why did my home NAS stop working immediately after updating to Windows 11 24H2?",
                "description": "Windows 11 24H2 introduced two major SMB security defaults across Home and Pro editions: AllowInsecureGuestAuth is disabled to block unauthenticated guest fallback, and RequireSecuritySignature is enabled on the SMB client. Any NAS or router USB share relying on anonymous guest access or lacking SMB packet signing is now rejected before Explorer opens the folder."
            },
            {
                "title": "Should I just turn AllowInsecureGuestAuth back on in Group Policy or Registry?",
                "description": "No, unless your device is an unpatchable legacy appliance on a strictly isolated VLAN. Allowing unauthenticated guest SMB fallback lets a malicious server on a cafe, hotel, or compromised Wi-Fi network impersonate your NAS and capture NTLMv2 hashes or serve tampered files without cryptographic verification."
            },
            {
                "title": "Why does \\\\192.168.1.50\\media work while \\\\TRUENAS\\media throws error 0x80070035?",
                "description": "Error 0x80070035 (The network path was not found) happens when NetBIOS/WSD name resolution fails or when your Windows network profile flipped to Public, blocking TCP port 445 discovery. Connecting by static LAN IP bypasses name resolution, while setting the Ethernet or Wi-Fi profile to Private restores WS-Discovery."
            },
            {
                "title": "How do I fix Windows 11 sending my Microsoft account email instead of my NAS username?",
                "description": "Windows automatically attempts single sign-on using your Windows Hello PIN or Microsoft account email before asking for credentials. Open Windows Credential Manager or run cmdkey /add:192.168.1.50 /user:NAS_IP\\nasuser /pass:YourPassword so Windows transmits the local NAS account explicitly."
            },
            {
                "title": "Does enabling SMB 3.1.1 encryption slow down 1 Gbps or 2.5 Gbps home NAS transfers?",
                "description": "On any modern Intel, AMD, or Apple Silicon PC and any x86-64 NAS with AES-NI hardware acceleration, SMB 3.1.1 AES-128-GCM encryption easily saturates 1 Gbps (115 MB/s) and 2.5 Gbps (280 MB/s) links with negligible CPU overhead. Only low-power ARM routers or old single-core NAS boxes see throughput drops under full encryption."
            }
        ],
        "html": r"""
<p class="lead">Updating a desktop or laptop to <strong>Windows 11 24H2</strong> has broken thousands of previously working home and small-office NAS connections overnight, throwing either error <strong>0x80070035</strong> or the dreaded popup: <em>You can't access this shared folder because your organization's security policies block unauthenticated guest access</em>. Rather than blindly disabling Windows security protections, this technical guide explains why Microsoft tightened <strong>SMB signing</strong> and guest rules in 24H2, and shows exactly how to fix <strong>Synology DSM</strong>, <strong>TrueNAS SCALE</strong>, <strong>OpenMediaVault</strong>, Linux Samba, and router USB shares using real credentials via <code>smbpasswd -a</code>, <strong>Credential Manager</strong> cleanup, and <strong>SMB 3.1.1</strong> encryption.</p>

<h2>1. Why Windows 11 24H2 Broke Your Working NAS Shares</h2>
<p>Prior to 24H2, Windows 11 Home allowed fallback to unauthenticated guest logons if a NAS rejected your Windows Microsoft-account login, and SMB packet signing was only mandatory on domain controllers (<code>SYSVOL</code> and <code>NETLOGON</code>). Starting with Windows 11 24H2, Microsoft hardened the client stack across all editions—including Home and Pro—to block credential relay and man-in-the-middle tampering:</p>
<ul>
  <li><strong>Unauthenticated guest logons blocked everywhere:</strong> When a Samba server returns <code>GUEST</code> status during session setup because the client sent an unrecognized Microsoft email (like <code>alex@outlook.com</code>) or connected to a passwordless share, Windows 11 24H2 aborts immediately instead of silently mounting the folder.</li>
  <li><strong>SMB signing required by default:</strong> The Windows SMB client now defaults <code>RequireSecuritySignature</code> to <code>True</code>. If a cheap router USB Samba v2 daemon or stripped-down embedded NAS refuses to sign SMB2/SMB3 headers cryptographically, Windows drops the TCP 445 handshake—often surfacing the generic <code>0x80070035</code> (Network path was not found) or <code>0x800704f8</code> error.</li>
  <li><strong>Network profile flipped to Public:</strong> Feature updates frequently reset Ethernet or Wi-Fi adapters from <em>Private</em> to <em>Public</em>, disabling mDNS/WS-Discovery and blocking NetBIOS/SMB responses in Windows Defender Firewall.</li>
</ul>

<figure class="diagram-figure my-6">
  <img src="/posts/how-to-access-home-nas-shared-folders-smb3-windows-11-24h2-error-diagram.svg" alt="Four-stage Windows 11 24H2 SMB3 NAS troubleshooting workflow covering guest block diagnosis, smbpasswd user creation, Credential Manager cleanup, and SMB signing configuration" width="1200" height="460" />
  <figcaption>Windows 11 24H2 SMB3 resolution pipeline: diagnose port 445 and signing negotiation first, then enforce authenticated Samba accounts instead of insecure guest fallbacks.</figcaption>
</figure>

<h2>2. Diagnostic Triage: Verify Port 445 &amp; Network Profile First</h2>
<p>Before changing Samba configs, confirm Windows can reach TCP port 445 on your NAS and inspect what SMB dialect and signing posture your Windows client currently enforces. Open <strong>PowerShell</strong> (as Administrator) and run:</p>

<pre><code># 1. Confirm your active adapter is set to Private (not Public)
Get-NetConnectionProfile

# Switch adapter to Private if NetworkCategory shows Public
Set-NetConnectionProfile -InterfaceAlias "Ethernet" -NetworkCategory Private

# 2. Test raw TCP port 445 reachability to your NAS static LAN IP
Test-NetConnection -ComputerName 192.168.1.50 -Port 445

# 3. Inspect current Windows 11 24H2 SMB Client security flags
Get-SmbClientConfiguration | Format-List RequireSecuritySignature, EnableInsecureGuestLogons, EnableEncryption</code></pre>

<p>If <code>TcpTestSucceeded</code> returns <code>False</code>, your NAS Samba daemon is stopped, your NAS firewall is blocking subnet traffic, or a VPN split-tunnel rule is intercepting LAN subnets. Once <code>TcpTestSucceeded</code> is <code>True</code>, compare your symptoms against the diagnostic matrix below:</p>

<table>
  <thead>
    <tr>
      <th>Windows Error / Symptom</th>
      <th>Root Cause in 24H2</th>
      <th>Correct Permanent Fix</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Organization's security policies block unauthenticated guest access</strong></td>
      <td>NAS share allows guest/anonymous access, or Windows username failed and fell back to guest</td>
      <td>Create a password-protected Samba user on NAS; disable guest access on the share</td>
    </tr>
    <tr>
      <td><strong>Error 0x80070035 when using \\NASNAME but IP works</strong></td>
      <td>WSD/NetBIOS name resolution blocked on Public network or SMBv1-only browser service</td>
      <td>Set network to Private, enable WS-Discovery (<code>wsdd</code>) on NAS, or map by static IP</td>
    </tr>
    <tr>
      <td><strong>Error 0x80070035 or Access Denied on router USB drive</strong></td>
      <td>Legacy router Samba server lacks SMB signing (<code>RequireSecuritySignature</code> mismatch)</td>
      <td>Upgrade router firmware, or toggle client signing off only if router has no signing support</td>
    </tr>
    <tr>
      <td><strong>Multiple connections to a server or shared resource... not allowed</strong></td>
      <td>Windows already cached a different username/token to the same NAS IP or hostname</td>
      <td>Purge cached sessions via <code>net use * /delete</code> and <code>cmdkey</code></td>
    </tr>
    <tr>
      <td><strong>Prompt loops back even with right password</strong></td>
      <td>Windows prefixes Microsoft Account domain (<code>MicrosoftAccount\...</code>) to NAS user</td>
      <td>Specify <code>NAS_IP\username</code> or <code>.\username</code> explicitly in Credential Manager</td>
    </tr>
  </tbody>
</table>

<h2>3. The Right Fix: Create Authenticated Samba Users (No Insecure Guests)</h2>
<p>Searching forums often tempts users to re-enable <code>AllowInsecureGuestAuth</code> in Group Policy. Resist doing that on a laptop you carry to coffee shops or offices: unauthenticated guest SMB lets any rogue responder on a shared Wi-Fi network spoof file shares without cryptographic verification. Instead, configure real authenticated users on your NAS.</p>

<h3>A. Linux / OpenMediaVault / Custom Ubuntu or Debian Samba Server</h3>
<p>On Linux servers running <code>smbd</code>, Linux system users do <strong>not</strong> automatically exist in Samba's password database. You must add the account explicitly with <code>smbpasswd -a</code> and enforce <strong>SMB 3.1.1</strong> with mandatory signing in <code>/etc/samba/smb.conf</code>:</p>

<pre><code># 1. Create a dedicated non-login Linux user (if needed) and Samba password
sudo useradd -M -s /sbin/nologin nasuser
sudo smbpasswd -a nasuser
sudo smbpasswd -e nasuser

# 2. Ensure directory ownership matches the Samba user
sudo chown -R nasuser:nasuser /srv/nas/media

# 3. Edit /etc/samba/smb.conf global &amp; share stanzas cleanly:
[global]
   server min protocol = SMB2_10
   server max protocol = SMB3_11
   server signing = mandatory
   smb encrypt = desired
   map to guest = never

[media]
   path = /srv/nas/media
   browseable = yes
   read only = no
   guest ok = no
   valid users = nasuser</code></pre>

<p>Test your syntax with <code>sudo testparm</code> and restart Samba (<code>sudo systemctl restart smbd nmbd</code>). Setting <code>map to guest = never</code> guarantees Samba immediately requests explicit authentication instead of silently downgrading mistyped logins into a rejected guest session. If you also need to mount external drives cleanly on your Linux NAS, review our guide to <a href="/how-to/how-to-mount-ntfs-ext4-exfat-drives-across-windows-mac-linux-safely">mounting NTFS, ext4, and exFAT drives safely across OSes</a>.</p>

<h3>B. Synology DSM 7.x</h3>
<ol>
  <li>Log into DSM &rarr; <strong>Control Panel &rarr; User &amp; Group</strong> and create a dedicated local user (do not use your default disabled <code>admin</code> account). Grant Read/Write permissions to your target Shared Folders.</li>
  <li>Open <strong>Control Panel &rarr; File Services &rarr; SMB &rarr; Advanced Settings</strong>.</li>
  <li>Set <strong>Minimum SMB protocol</strong> to <strong>SMB2 with Large MTU</strong> and <strong>Maximum SMB protocol</strong> to <strong>SMB3</strong>.</li>
  <li>Set <strong>Transport encryption mode</strong> to <strong>Auto</strong> (uses SMB 3.1.1 encryption when supported) and enable <strong>Server signing</strong> (set to <em>Client defined</em> or <em>Force</em>).</li>
  <li>Ensure <strong>WS-Discovery</strong> is checked under <strong>Control Panel &rarr; File Services &rarr; Advanced</strong> so Windows 11 File Explorer discovers your Synology cleanly without SMBv1.</li>
</ol>

<h3>C. TrueNAS SCALE / TrueNAS CORE</h3>
<ol>
  <li>Navigate to <strong>Credentials &rarr; Local Users</strong> and verify your user has <strong>Samba Authentication</strong> checked.</li>
  <li>Under <strong>Shares &rarr; Windows (SMB) Shares</strong>, edit each share, click <strong>Advanced Options</strong>, and verify <strong>Allow Guest Access</strong> is <strong>unchecked</strong>.</li>
  <li>Verify your ZFS dataset ACLs (<strong>Storage &rarr; Datasets &rarr; Permissions</strong>) grant explicit <em>Modify</em> or <em>Full Control</em> rights to that user or group—TrueNAS denies access even with valid Samba passwords if ZFS POSIX/NFSv4 ACLs lack traverse rights.</li>
</ol>

<div class="callout">
  <strong>Avoid Sharing the Root Pool:</strong> Never map an SMB share to the root of a ZFS pool or Linux root directory. Create dedicated child datasets or subdirectories per workload (e.g., <code>/tank/backups</code> and <code>/tank/media</code>) so Windows ACL inheritance and snapshot rollbacks remain predictable.
</div>

<h2>4. Clean Up Cached Windows 11 Credentials &amp; Map Explicitly</h2>
<p>Even after configuring your NAS properly, Windows 11 frequently keeps failing because it caches an old guest token or automatically prepends your Microsoft account identity. Purge every stale SMB session and store the exact NAS credential:</p>

<pre><code># 1. Disconnect all active Windows SMB sessions (run in Command Prompt or PowerShell)
net use * /delete /y

# 2. List currently stored Windows Credential Manager entries
cmdkey /list

# 3. Delete stale entries matching your NAS IP or hostname
cmdkey /delete:192.168.1.50
cmdkey /delete:TRUENAS

# 4. Pre-register the exact NAS username and password (forces local auth namespace)
cmdkey /add:192.168.1.50 /user:192.168.1.50\nasuser /pass:YourStrongPass!

# 5. Map a persistent drive letter cleanly
net use Z: \\192.168.1.50\media /persistent:yes</code></pre>

<p>Using <code>192.168.1.50\nasuser</code> as the username prefix prevents Windows 11 from prepending <code>MicrosoftAccount\</code> or your local Windows Hello PC name. Afterward, run <code>Get-SmbConnection</code> in PowerShell to confirm <code>Dialect</code> reads <code>3.1.1</code>, <code>Signed</code> reads <code>True</code>, and <code>Encrypted</code> reads <code>True</code> (when transport encryption is enabled).</p>

<h2>5. Handling Legacy Router USB Shares (When SMB Signing Fails)</h2>
<p>What if you plugged a USB SSD into an older Asus, TP-Link, or ISP fiber router whose embedded Samba build only speaks SMB2 without cryptographic packet signing? On those closed appliances, you cannot SSH in and run <code>smbpasswd</code> or edit <code>smb.conf</code>. You have two clean choices:</p>
<ul>
  <li><strong>Preferred:</strong> Move storage off the router USB port onto a Raspberry Pi, mini-PC, or proper NAS running <a href="/apps/best-self-hosted-cloud-drive-nextcloud-owncloud-ocis-filebrowser">Nextcloud, OpenCloud, or FileBrowser</a> alongside Samba 4.x, which natively supports SMB 3.1.1 signing and AES-128-GCM encryption.</li>
  <li><strong>Controlled workaround for isolated home LANs:</strong> If you must mount a legacy appliance that lacks SMB signing, disable client-side mandatory signing in an elevated PowerShell prompt while keeping guest blocking intact:
<pre><code># Disable mandatory SMB signing ONLY if a legacy device fails handshake
Set-SmbClientConfiguration -RequireSecuritySignature $false -Confirm:$false

# Verify active connection dialect once mapped
Get-SmbConnection | Select-Object ServerName, ShareName, Dialect, Signed, Encrypted</code></pre>
  </li>
</ul>
<p>Only set <code>-EnableInsecureGuestLogons $true</code> as an absolute last resort on a non-routed home lab VLAN, and never on a traveling laptop. Just like resolving <a href="/how-to/how-to-fix-windows-shared-network-printer-error-0x0000011b-0x00000709">Windows shared printer errors 0x0000011b and 0x00000709</a>, upgrading the server endpoint to modern authenticated RPC/SMB is always safer than stripping Windows client protections.</p>

<h2>6. Enable SMB 3.1.1 Encryption, Multichannel &amp; Verify Performance</h2>
<p>Once your share mounts cleanly, enable <strong>SMB 3.1.1 encryption</strong> so Wi-Fi clients on your home network cannot have file payloads sniffed in transit. On modern CPUs with AES-NI or ARMv8 Crypto extensions, SMB 3.1.1 uses <strong>AES-128-GCM</strong> (or <strong>AES-256-GCM</strong> on Windows 11 22H2+/Server 2022+), delivering full 1 Gbps (113 MB/s) and 2.5 Gbps (280 MB/s) throughput with near-zero latency impact. You can enforce encryption per share in Samba (<code>smb encrypt = required</code>) or verify negotiated encryption directly inside PowerShell:</p>

<pre><code># Confirm active SMB dialect, signing, encryption, and multichannel status
Get-SmbConnection | Format-Table ServerName, ShareName, Dialect, Signed, Encrypted, NumOpens
Get-SmbMultichannelConnection</code></pre>

<p>If transfers stall intermittently on a dual-NIC NAS or mixed Wi-Fi/Ethernet laptop, check whether <strong>SMB Multichannel</strong> is attempting to bond a slow 2.4 GHz Wi-Fi adapter alongside a 2.5 GbE cable—disabling SMB Multichannel or setting clear interface metrics keeps traffic on the fastest wired path. You can also mount the exact same authenticated Samba shares securely from Android tablets using <a href="/apps/best-android-file-manager-apps-smb-sftp-material-files-mixplorer">Material Files or MiXplorer</a>, and browse shares from macOS Finder via <code>Cmd + K</code> (<code>smb://nasuser@192.168.1.50/media</code>). Finally, remember that a mapped NAS share alone is not a complete backup—pair it with our <a href="/how-to/how-to-follow-3-2-1-encrypted-backup-strategy-for-family-photos-docs">3-2-1 encrypted backup strategy</a> so ransomware on a mapped <code>Z:</code> drive can never wipe your only copy.</p>
""",
    },
    {
        "id": 688,
        "slug": "how-to-test-ethernet-cat5e-cat6-cable-speed-stuck-at-100mbps-gigabit",
        "title": "Why Ethernet Is Stuck at 100 Mbps Instead of 1000 Mbps: Cat5e/Cat6 Cable Fix (2026)",
        "metaTitle": "Ethernet Stuck at 100 Mbps? Test Cat5e/Cat6 Cables for Gigabit",
        "metaDescription": "Fix Gigabit fiber capping at 94 Mbps (100BASE-TX): test all 4 wire pairs (pins 4-5, 7-8), T568A/B keystones, bent latches, Get-NetAdapter, and EEE.",
        "metaKeywords": "ethernet stuck at 100mbps instead of 1000mbps, cat5e cat6 cable capped at 94 mbps, 100base-tx vs 1000base-t pinout, brown blue pair ethernet 100mbps, get-netadapter linkspeed 100 mbps, disable energy efficient ethernet gigabit, rj45 t568b wiring check, test ethernet cable without tester",
        "description": "Diagnose why your 1 Gbps fiber connection or LAN drop caps out at 94 Mbps (100BASE-TX Full Duplex) instead of negotiating 1000 Mbps Gigabit Ethernet. This hardware-first guide explains the critical electrical difference between 100 Mbps (which operates using only pins 1-2 and 3-6) and Gigabit 1000BASE-T (which demands all four twisted pairs including blue pins 4-5 and brown pins 7-8). You will learn how to read Windows Get-NetAdapter and Linux ethtool link speeds, spot split pairs and loose T568A/T568B wall keystone punch-downs, detect oxidized RJ45 pins, and disable Energy Efficient Ethernet downshifts before wasting money replacing routers.",
        "excerpt": "Paying for a 500 Mbps or 1 Gbps fiber plan only to measure 94 Mbps over Ethernet almost always points to a physical layer downshift from 1000BASE-T to 100BASE-TX rather than an ISP outage. Because 100 Mbps Ethernet only needs two twisted wire pairs (pins 1-2 and 3-6) while Gigabit requires all four pairs (adding pins 4-5 and 7-8), a single broken brown wire or mis-punched wall jack silently cuts speed by 90 percent. Use Get-NetAdapter, LED color checks, keystone inspections, and Green Ethernet NIC tweaks to restore true Gigabit speeds.",
        "publishedAt": "2026-12-09T06:10:00.000Z",
        "updatedAt": "2026-12-09T06:10:00.000Z",
        "category": CATEGORY,
        "tags": ["Ethernet", "Gigabit", "Cat6", "Networking", "Hardware", "Troubleshooting"],
        "author": DEEPAK,
        "altImage": "Four-stage Gigabit Ethernet 100 Mbps bottleneck diagnosis covering Get-NetAdapter link speed check, 4-pair T568B pinout inspection, RJ45 keystone re-termination, and EEE NIC tuning",
        "svg_badge": "GIGABIT CABLE FIX",
        "svg_title_1": "Fix Ethernet Stuck at 100 Mbps",
        "svg_title_2": "Cat5e & Cat6 Gigabit Diagnostics",
        "svg_sub_1": "Find broken blue/brown pairs (pins 4-5, 7-8), bad T568B wall keystones,",
        "svg_sub_2": "bent RJ45 tabs, and Energy Efficient Ethernet downshifts capping at 94 Mbps.",
        "svg_cards": [
            {
                "title": "2 Pairs vs 4 Pairs",
                "sub": "100BASE-TX vs Gigabit",
                "b1": "100 Mbps uses pins 1-2 & 3-6",
                "b2": "1 Gbps needs pins 4-5 & 7-8",
                "b3": "1 broken wire = 94 Mbps cap",
            },
            {
                "title": "Pinpoint Faults",
                "sub": "Keystones & Patch Cords",
                "b1": "Check Get-NetAdapter LinkSpeed",
                "b2": "Spot T568A/B split pairs",
                "b3": "Inspect RJ45 bent latch pins",
            },
            {
                "title": "Restore 1000BASE-T",
                "sub": "Re-Crimp & NIC Tuning",
                "b1": "Disable Green / EEE downshift",
                "b2": "Keep Auto-Negotiation enabled",
                "b3": "Verify true speed with iperf3",
            },
        ],
        "diagram_title": "Ethernet 100 Mbps to 1000 Mbps Gigabit Recovery Workflow",
        "diagram_subtitle": "Isolating 2-pair vs 4-pair physical faults, keystone punch-downs, and NIC link downshifts",
        "diagram_steps": [
            {
                "title": "1. Verify Link Rate",
                "line1": "Check Get-NetAdapter or LED",
                "line2": "amber vs green 1000BASE-T",
                "metric": "Confirm 100 vs 1000 Mbps",
            },
            {
                "title": "2. Swap Segments",
                "line1": "Test direct patch cord at",
                "line2": "router vs in-wall keystone",
                "metric": "Isolate Wall vs Patch",
            },
            {
                "title": "3. Inspect 8 Pins",
                "line1": "Check blue (4-5) and brown",
                "line2": "(7-8) pairs for T568B match",
                "metric": "All 4 Pairs Continuous",
            },
            {
                "title": "4. NIC & Stability",
                "line1": "Disable EEE / Green Ethernet",
                "line2": "and verify with iperf3 LAN",
                "metric": "940+ Mbps Sustained",
            },
        ],
        "diagram_takeaway": "A 94 Mbps ceiling almost always means pins 4, 5, 7, or 8 failed between your NIC and switch.",
        "faq": [
            {
                "title": "Why does speedtest.net stop at exactly 94 Mbps on a 500 Mbps or 1 Gbps fiber plan?",
                "description": "Because 100BASE-TX Fast Ethernet runs at a raw line rate of 100 Mbps, and after Ethernet framing, IP, and TCP header overhead, maximum real-world payload throughput is roughly 94.1 to 94.9 Mbps. Seeing a flat plateau right around 94 Mbps is the unmistakable signature of a 100 Mbps physical link negotiation."
            },
            {
                "title": "Can a Cat5e cable actually handle 1000 Mbps Gigabit or even 2.5 Gbps?",
                "description": "Yes. Properly terminated Cat5e with all four twisted pairs intact supports full 1000BASE-T Gigabit up to 100 meters (328 feet) and routinely handles 2.5GBASE-T over shorter residential runs under 50 meters. You only need Cat6 or Cat6A for 10 Gbps runs or high-interference conduit bundles."
            },
            {
                "title": "Should I change Speed & Duplex from Auto Negotiation to 1.0 Gbps Full Duplex in Device Manager?",
                "description": "Only as a quick diagnostic test—never leave it forced permanently unless instructed by enterprise switch specs. IEEE 802.3ab Gigabit Ethernet requires Auto-Negotiation to calibrate echo cancellation and master/slave clock timing. If forcing 1.0 Gbps drops the link completely, a physical wire pair is broken."
            },
            {
                "title": "Why did my wall Ethernet jack work at 1 Gbps last month and suddenly drop to 100 Mbps?",
                "description": "Repeated vacuuming, desk movement, or bent RJ45 latch tabs can pull a patch cord slightly askew so pins 7-8 lose spring contact, or an unseated punch-down wire inside a wall keystone slips out of its IDC blade due to thermal expansion. Re-seating the keystone wire with a 110 punch-down tool usually restores Gigabit immediately."
            },
            {
                "title": "What is Energy Efficient Ethernet (EEE) and why does it cause random 100 Mbps drops?",
                "description": "Energy Efficient Ethernet (IEEE 802.3az) puts idle PHY transceivers into Low Power Idle mode to save milliwatts. Certain Realtek RTL8125/RTL8111 PC NICs and budget unmanaged Gigabit switches disagree on wake timing or marginal cable attenuation, causing the link to retrain down to 100 Mbps until EEE is disabled."
            }
        ],
        "html": r"""
<p class="lead">Measuring a flat <strong>94 Mbps</strong> speed ceiling on a 500 Mbps or 1 Gbps <a href="/tech/fiber-broadband-vs-5g-airfiber-which-is-better">fiber broadband connection</a> is almost never your ISP throttling traffic—it means your Ethernet port silently downshifted from <strong>1000BASE-T Gigabit</strong> to <strong>100BASE-TX Fast Ethernet</strong>. Because 100 Mbps uses only two twisted wire pairs while Gigabit demands all four pairs (adding blue pins 4-5 and brown pins 7-8), a single broken conductor, split <strong>T568A/T568B</strong> wall keystone punch-down, or bent RJ45 connector immediately strips away 90 percent of your bandwidth. This hardware diagnostic guide shows how to prove a physical cable fault in minutes.</p>

<h2>1. Confirm the Link Speed in Windows, macOS &amp; Linux First</h2>
<p>Before pulling wall plates off, verify what physical link speed your network adapter and router/switch actually negotiated. After Ethernet and TCP/IP framing overhead, a 100 Mbps link caps out around <strong>94.2 Mbps</strong>, whereas a true 1000 Mbps link delivers <strong>940–945 Mbps</strong>.</p>

<pre><code># Windows 11 / 10 (PowerShell) — inspect negotiated speed &amp; link status
Get-NetAdapter | Where-Object Status -eq "Up" | Format-Table Name, InterfaceDescription, LinkSpeed, FullDuplex

# Check whether your Ethernet adapter is throwing packet errors or downshifts
Get-NetAdapterStatistics -Name "Ethernet"

# Linux (check negotiated speed, duplex, and link partner advertised modes)
sudo ethtool eth0 | grep -E "Speed:|Duplex:|Auto-negotiation:|Link detected:"

# macOS (inspect physical media rate on built-in or USB-C Ethernet adapter)
ifconfig en0 | grep media</code></pre>

<p>You can also look directly at the RJ45 port LEDs on your router, switch, or PC motherboard (keep in mind LED colors vary by vendor—check your switch manual, though commonly solid <strong>green</strong> indicates 1000 Mbps while <strong>amber/orange</strong> indicates 100 Mbps). If <code>LinkSpeed</code> shows <code>100 Mbps</code>, proceed straight to the physical layer isolation steps below.</p>

<figure class="diagram-figure my-6">
  <img src="/posts/how-to-test-ethernet-cat5e-cat6-cable-speed-stuck-at-100mbps-gigabit-diagram.svg" alt="Four-stage Gigabit Ethernet 100 Mbps bottleneck diagnosis covering Get-NetAdapter link speed check, 4-pair T568B pinout inspection, RJ45 keystone re-termination, and EEE NIC tuning" width="1200" height="460" />
  <figcaption>Step-by-step Gigabit Ethernet troubleshooting pipeline: confirm the 100 Mbps link negotiation before isolating patch cords, wall keystones, and NIC power-saving downshifts.</figcaption>
</figure>

<h2>2. The Physics: Why 100 Mbps Survives a Broken Cable While Gigabit Fails</h2>
<p>Every standard Cat5e, Cat6, or Cat6A cable contains <strong>8 copper conductors twisted into 4 color-coded pairs</strong>. Understanding which pins each Ethernet standard uses explains why a visibly intact cable can pass internet traffic flawlessly at 94 Mbps yet refuse Gigabit:</p>

<table>
  <thead>
    <tr>
      <th>RJ45 Pin</th>
      <th>T568B Color</th>
      <th>100BASE-TX (100 Mbps)</th>
      <th>1000BASE-T (1000 Mbps)</th>
      <th>Impact If Open / Damaged</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Pin 1 &amp; 2</strong></td>
      <td>White-Orange / Orange</td>
      <td>TX+ / TX- (Required)</td>
      <td>BI_DA+ / BI_DA- (Required)</td>
      <td>Link completely dead (No signal)</td>
    </tr>
    <tr>
      <td><strong>Pin 3 &amp; 6</strong></td>
      <td>White-Green / Green</td>
      <td>RX+ / RX- (Required)</td>
      <td>BI_DB+ / BI_DB- (Required)</td>
      <td>Link completely dead (No signal)</td>
    </tr>
    <tr>
      <td><strong>Pin 4 &amp; 5</strong></td>
      <td>Blue / White-Blue</td>
      <td>Unused</td>
      <td>BI_DC+ / BI_DC- (Required)</td>
      <td><strong>Auto-negotiates down to 100 Mbps</strong></td>
    </tr>
    <tr>
      <td><strong>Pin 7 &amp; 8</strong></td>
      <td>White-Brown / Brown</td>
      <td>Unused</td>
      <td>BI_DD+ / BI_DD- (Required)</td>
      <td><strong>Auto-negotiates down to 100 Mbps</strong></td>
    </tr>
  </tbody>
</table>

<p>Whenever either the <strong>Blue pair (pins 4-5)</strong> or the <strong>Brown pair (pins 7-8)</strong> has an open circuit, high resistance, or swapped split pair, the Ethernet PHY chips on your router and PC fail 1000BASE-T training pulses during auto-negotiation and intentionally fall back to 100BASE-TX so the connection still works rather than dropping completely.</p>

<h2>3. Isolate the Faulty Segment Without Buying an Expensive Tester</h2>
<p>Every wired run has up to four failure points: your <strong>PC/USB-C dongle</strong>, the <strong>patch cord</strong> to the wall, the <strong>in-wall Cat5e/Cat6 cable + keystones</strong>, and the <strong>router/switch port</strong>. Isolate the culprit systematically in five minutes:</p>
<ol>
  <li><strong>Test a short factory-molded Cat6 patch cord directly:</strong> Unplug the wall run and plug your laptop directly into the router or ONT using a short (1–2 meter) factory-molded patch cable. Check <code>Get-NetAdapter</code>. If it immediately hits <code>1 Gbps</code>, your PC NIC and router port are 100% healthy—the fault lies in your patch cord or in-wall run.</li>
  <li><strong>Check the router WAN/ONT link too:</strong> Even if your PC links to your Wi-Fi router at 1 Gbps, a bad cable between your ISP fiber ONT and your router's WAN port will cap your entire home's internet at 94 Mbps. Log into your router's admin status page (e.g., <code>192.168.1.1</code>) and verify the <strong>WAN port</strong> reports <code>1000M Full Duplex</code>, not <code>100M</code>.</li>
  <li><strong>Swap USB-C Ethernet dongles or switch ports:</strong> Many cheap USB-C hubs bundle a 100 Mbps USB 2.0 Fast Ethernet chip (like ASIX AX88772) inside an aluminum shell—check Device Manager for <em>Gigabit</em> or <em>Realtek Gaming GbE / USB GbE</em>. Also remember older budget routers (and cheap IPTV boxes) often ship with 10/100 Fast Ethernet LAN ports despite having Wi-Fi 5/6 radios.</li>
</ol>

<div class="callout">
  <strong>Warning on Flat &amp; Ultra-Thin Ethernet Cables:</strong> Flat "carpet-friendly" Cat6 cables and ultra-thin 32AWG patch cords frequently untwist pairs or use Copper-Clad Aluminum (CCA) instead of solid pure copper. CCA oxidizes inside RJ45 crimp blades within months, causing random 100 Mbps downshifts and high <a href="/how-to/how-to-diagnose-packet-loss-jitter-fiber-internet-pingplotter-mtr">packet loss and jitter</a>. Always buy 23AWG–26AWG pure bare copper Cat5e/Cat6 cords.
</div>

<h2>4. Spot Bad Wall Keystones, Split Pairs &amp; Bent RJ45 Plugs</h2>
<p>If your direct patch cord hits 1 Gbps at the router but drops to 100 Mbps through a wall outlet or long hallway cable, inspect these three physical defects carefully:</p>
<ul>
  <li><strong>Mismatched T568A vs. T568B terminations:</strong> Never mix standards—if one end of a wall run is punched down to T568A and the far end is T568B, Gigabit MDI-X can sometimes compensate, or if a punch-down installer accidentally paired pins 3-4 instead of 3-6 (creating a <em>split pair</em>), a cheap continuity LED tester will light up 1-8 in order while crosstalk destroys 1000BASE-T negotiation. Verify both ends strictly follow <strong>T568B</strong> (<code>W-O, O, W-G, B, W-B, G, W-Br, Br</code>).</li>
  <li><strong>Loose IDC punch-downs on wall keystones:</strong> Pop off the wall faceplate and tug gently on each of the 8 wires seated in the keystone's insulation displacement slots. Cheap installations pressed in with a flathead screwdriver instead of a <strong>110 punch-down tool</strong> routinely leave the outer brown or blue wire barely nicked, breaking continuity months later. Re-punch all 8 conductors firmly and snap on the dust cap.</li>
  <li><strong>Bent RJ45 latch tabs &amp; recessed pin 7/8:</strong> Look inside the clear plastic RJ45 plug under bright light. If the locking tab snapped off, gravity pulls the plug down inside the jack, lifting pins 1 or 8 off the gold contact springs. Also check for green copper oxidation or bent brass pins inside wall jacks caused by plugging an RJ11 telephone cord into an RJ45 Ethernet jack.</li>
</ul>

<h2>5. Disable Energy Efficient Ethernet (EEE) &amp; Green Downshifts</h2>
<p>Occasionally, a physically sound Cat5e cable drops from 1 Gbps to 100 Mbps after waking a Windows PC from sleep—or right after installing motherboard LAN drivers. This happens when <strong>Energy Efficient Ethernet (IEEE 802.3az)</strong> or vendor <strong>Green Ethernet / Downshift</strong> features clash with your switch:</p>
<ol>
  <li>Press <code>Win + X</code> &rarr; <strong>Device Manager</strong> &rarr; expand <strong>Network adapters</strong>.</li>
  <li>Right-click your Ethernet controller (e.g., <em>Realtek PCIe 2.5GbE Family Controller</em> or <em>Intel Ethernet Connection I225-V</em>) &rarr; <strong>Properties</strong> &rarr; <strong>Advanced</strong> tab.</li>
  <li>Disable the following power-throttling properties one by one:
    <ul>
      <li><strong>Energy-Efficient Ethernet (EEE)</strong> &rarr; <code>Disabled</code></li>
      <li><strong>Green Ethernet</strong> &rarr; <code>Disabled</code></li>
      <li><strong>Gigabit Lite</strong> / <strong>Power Saving Mode</strong> &rarr; <code>Disabled</code></li>
      <li><strong>Advanced EEE</strong> &rarr; <code>Disabled</code></li>
    </ul>
  </li>
  <li>Verify <strong>Speed &amp; Duplex</strong> remains set to <strong>Auto Negotiation</strong>. Forcing <code>1.0 Gbps Full Duplex</code> violates IEEE 802.3ab negotiation rules and causes one-sided duplex mismatches if the switch stays on auto.</li>
</ol>

<p>If you use a wired access point or secondary router upstairs over an in-wall cable, check its uplink port status too—a bad wall run caps every wireless client behind that node to 94 Mbps, as covered in our <a href="/how-to/how-to-extend-wifi-range-ethernet-backhaul-ap-mode-vs-repeater">wired AP mode vs. repeater backhaul guide</a>. You can also verify whether Windows power plans or PCIe link-state power management (ASPM) throttled an onboard Realtek/Intel NIC after resume from sleep by running <code>powercfg /energy</code> or toggling <strong>PCI Express &rarr; Link State Power Management</strong> to <em>Off</em> in Edit Power Plan &rarr; Advanced Settings.</p>

<h3>Quick Pre-Crimp Checklist Before Cutting Off Plugs</h3>
<ul>
  <li><strong>Check strain-relief boots:</strong> Overly tight zip-ties or stiff molded boots can yank solid-core Cat6 conductors loose inside RJ45 plugs; switch to stranded patch cords for flexible desk runs and reserve solid-core 23AWG copper strictly for in-wall punch-down keystones.</li>
  <li><strong>Avoid cheap pass-through RJ45 crimps with leftover whiskers:</strong> If you terminate your own RJ45 plugs using pass-through connectors, inspect the flush-cut tip under magnification—tiny protruding copper whiskers occasionally bridge pins 7 and 8 against metal shielded jacks, shorting the brown pair down to 100 Mbps.</li>
</ul>

<h2>6. Advanced Cable Diagnostics: PHY TDR Tests, Hidden Switches &amp; PoE Injectors</h2>
<p>Before pulling fresh Cat6 through conduit walls, check three overlooked hardware culprits that masquerade as broken in-wall wiring:</p>
<ul>
  <li><strong>Run hardware TDR (Time-Domain Reflectometry) from your NIC:</strong> Many Intel, Realtek, and Marvell Ethernet controllers include built-in cable diagnostic circuitry capable of pinpointing the exact meter distance of an open or shorted wire pair. On Linux, run <code>sudo ethtool --cable-test eth0</code> (supported on Intel <code>igc</code>/<code>e1000e</code> and Realtek <code>r8169</code> kernels 5.8+) to view per-pair length and fault status (e.g., <em>Pair C Open at 12.4m</em>). On Windows, open Intel PROSet Adapter Configuration Utility or Realtek Ethernet Diagnostic Utility if installed from your motherboard vendor's driver package.</li>
  <li><strong>Hunt down hidden 10/100 switches, PoE injectors &amp; telephone splitters:</strong> Check behind entertainment consoles, CCTV NVRs, and wall sockets. Older 5-port desktop switches, legacy 802.3af PoE injectors shipped with VoIP desk phones or security cameras, and smart TV wall bridges frequently cap at 100BASE-TX. Worse, older apartment builders often daisy-chained Cat5e runs into a shared telecom closet using <em>split-pair</em> phone/Ethernet adapters (routing pins 1-2-3-6 to Ethernet and 4-5 to landline voice)—which permanently caps that wall jack at 100 Mbps until re-terminated as a dedicated 8-wire home run.</li>
  <li><strong>Check cable bend radius, staples &amp; AC power interference:</strong> Running unshielded Cat5e tightly parallel to 230V/120V AC Romex lines or crushing a cable under a metal staple or sofa leg kinks the inner blue/brown twists, inducing NEXT (near-end crosstalk) that forces Gigabit downshifts. Maintain at least 15 cm separation from high-draw AC mains and avoid sharp 90-degree bends tighter than 4x the cable diameter.</li>
</ul>

<h2>7. Verify True Gigabit Throughput Locally With iperf3</h2>
<p>Once <code>Get-NetAdapter</code> locks onto <code>1 Gbps</code> (or <code>2.5 Gbps</code>), prove the cable carries full traffic with zero physical retransmissions before blaming your router or ISP. Follow our <a href="/how-to/how-to-run-local-speed-test-lan-iperf3-wifi-bandwidth-bottlenecks">local LAN iperf3 speed test guide</a> between two wired devices on your home network: a healthy Cat5e/Cat6 Gigabit run sustains <strong>940+ Mbps</strong> with <code>0</code> TCP retransmits, while you can also tune gaming latency separately using our <a href="/how-to/how-to-stop-router-bufferbloat-fix-gaming-ping-spikes-sqm">router bufferbloat SQM guide</a>. If you still see intermittent stalls on a clean 1 Gbps link, run a 10-minute <a href="/how-to/how-to-diagnose-packet-loss-jitter-fiber-internet-pingplotter-mtr">MTR and PingPlotter trace</a> to verify whether packet loss occurs inside your router or at an upstream ISP peering hop.</p>
""",
    },
    {
        "id": 689,
        "slug": "how-to-set-up-custom-domain-email-spf-dkim-dmarc-cloudflare-free",
        "title": "How to Set Up Custom Domain Email SPF, DKIM & DMARC on Cloudflare Free (2026)",
        "metaTitle": "Set Up Custom Domain Email SPF, DKIM & DMARC on Cloudflare Free",
        "metaDescription": "Stop custom-domain emails hitting Gmail or Yahoo spam: fix duplicate SPF PermError, publish 2048-bit DKIM keys, DMARC p=quarantine, and Cloudflare routing.",
        "metaKeywords": "custom domain email spf dkim dmarc cloudflare, fix gmail spam custom domain email, multiple spf records permerror fix, spf 10 dns lookup limit, dmarc v=dmarc1 p=quarantine reject, cloudflare email routing setup, dkim selector txt record, yahoo gmail bulk sender authentication",
        "description": "Configure SPF (v=spf1), 2048-bit cryptographic DKIM selectors, and DMARC (v=DMARC1) DNS records cleanly in Cloudflare Free so your personal or small-business custom-domain emails stop bouncing or landing in Gmail and Yahoo spam folders under strict 2024–2026 sender authentication rules. This hands-on guide covers merging duplicate SPF TXT records to eliminate fatal PermError failures, staying strictly under the 10-DNS-lookup limit, choosing between ~all and -all, deploying Cloudflare Email Routing without breaking outbound DMARC alignment, disabling proxy orange-clouds on DKIM CNAMEs, and parsing XML DMARC aggregate reports to detect spoofed senders safely.",
        "excerpt": "Sending email from a custom domain without aligned SPF, DKIM, and DMARC DNS records now causes Gmail, Yahoo, and Microsoft 365 to quarantine or bounce your messages immediately under strict sender authentication mandates. Using Cloudflare's free DNS dashboard, this complete walkthrough shows how to publish a single consolidated v=spf1 record within the 10-DNS-lookup limit, verify 2048-bit DKIM selector keys with grey-cloud DNS Only status, deploy DMARC progressively from p=none to p=quarantine and p=reject, avoid outbound Cloudflare Email Routing spoofing pitfalls, and read XML aggregate reports to safeguard your domain reputation.",
        "publishedAt": "2026-12-09T06:00:00.000Z",
        "updatedAt": "2026-12-09T06:00:00.000Z",
        "category": CATEGORY,
        "tags": ["Email", "SPF", "DKIM", "DMARC", "Cloudflare", "DNS"],
        "author": ADITYA,
        "altImage": "Four-stage custom domain email authentication pipeline in Cloudflare DNS covering single SPF v=spf1 consolidation, DKIM 2048-bit keys, DMARC policy rollout, and XML report auditing",
        "svg_badge": "EMAIL DNS SECURITY",
        "svg_title_1": "Set Up SPF, DKIM & DMARC",
        "svg_title_2": "Custom Domain Email on Cloudflare",
        "svg_sub_1": "Stop Gmail & Yahoo spam drops by fixing duplicate SPF PermError records,",
        "svg_sub_2": "aligning 2048-bit DKIM selectors, and enforcing DMARC via Cloudflare DNS.",
        "svg_cards": [
            {
                "title": "Single SPF Rule",
                "sub": "Max 10 DNS Lookups",
                "b1": "One v=spf1 TXT record only",
                "b2": "Merge includes (~all vs -all)",
                "b3": "Prevent PermError spam drops",
            },
            {
                "title": "2048-Bit DKIM",
                "sub": "Cryptographic Signing",
                "b1": "Publish selector._domainkey",
                "b2": "Always set Cloudflare DNS Only",
                "b3": "Verify alignment on d=domain",
            },
            {
                "title": "DMARC & Routing",
                "sub": "Gradual Policy Rollout",
                "b1": "Start p=none -> p=quarantine",
                "b2": "Inspect XML rua= reports",
                "b3": "Pair outbound SMTP properly",
            },
        ],
        "diagram_title": "Custom Domain Email Authentication Flow (Cloudflare DNS)",
        "diagram_subtitle": "How SPF authorization, DKIM signatures, and DMARC alignment pass Gmail & Yahoo checks",
        "diagram_steps": [
            {
                "title": "1. Consolidate SPF",
                "line1": "Publish ONE v=spf1 TXT record",
                "line2": "keeping includes <= 10 hops",
                "metric": "Zero SPF PermError",
            },
            {
                "title": "2. Bind DKIM Keys",
                "line1": "Add selector._domainkey TXT",
                "line2": "or unproxied CNAME records",
                "metric": "2048-Bit RSA Signature",
            },
            {
                "title": "3. Deploy DMARC",
                "line1": "Add _dmarc TXT with rua=",
                "line2": "reporting & step p=quarantine",
                "metric": "Header From Aligned",
            },
            {
                "title": "4. Audit & Enforce",
                "line1": "Check XML reports for rogue",
                "line2": "apps before locking p=reject",
                "metric": "99%+ Inbox Placement",
            },
        ],
        "diagram_takeaway": "Publish only one v=spf1 record under 10 lookups and keep DKIM CNAMEs unproxied (grey cloud).",
        "faq": [
            {
                "title": "Why do my custom-domain emails go straight to Gmail Spam even though I added an SPF record?",
                "description": "Two common mistakes break Gmail delivery: having two separate v=spf1 TXT records (which causes an immediate SPF PermError fail under RFC 7208), or missing DKIM alignment. Gmail and Yahoo enforce both SPF and DKIM plus a valid DMARC record for reliable inbox placement."
            },
            {
                "title": "Should I use ~all (SoftFail) or -all (HardFail) at the end of my SPF record?",
                "description": "Once DMARC is active, either ~all or -all triggers DMARC failure if DKIM also fails. Many email engineers prefer ~all alongside DMARC p=quarantine or p=reject because strict -all can cause overly aggressive receiving gateways to hard-bounce forwarded emails before checking DKIM signatures."
            },
            {
                "title": "Can Cloudflare Email Routing send outgoing emails from my custom domain?",
                "description": "No. Cloudflare Email Routing is an inbound forwarding service only—it receives mail at hello@yourdomain.com and forwards it to Gmail or Outlook. To send outbound mail cleanly without spoofing warnings, you must configure an authenticated SMTP relay such as Zoho Mail, Fastmail, Migadu, Google Workspace, or Brevo/Resend."
            },
            {
                "title": "Why does Cloudflare complain when I try to proxy a DKIM CNAME record?",
                "description": "Cloudflare's orange-cloud HTTP proxy only handles web traffic (ports 80/443). Mail servers querying selector._domainkey.yourdomain.com expect direct DNS TXT or CNAME answers. Always set DKIM CNAME records and MX/mail hostnames to Grey Cloud (DNS Only)."
            },
            {
                "title": "How long should I wait at DMARC p=none before switching to p=quarantine or p=reject?",
                "description": "Wait 7 to 14 days while reviewing incoming XML aggregate reports (rua=). Verify that every legitimate newsletter tool, invoicing app, contact form, and personal mail client passes either SPF or DKIM alignment at 100% before tightening policy to p=quarantine and eventually p=reject."
            }
        ],
        "html": r"""
<p class="lead">Sending email from a custom domain without properly aligned <strong>SPF</strong>, <strong>DKIM</strong>, and <strong>DMARC</strong> DNS records now causes Gmail, Yahoo, and Microsoft Outlook to reject or silently bury your messages in spam under strict sender authentication rules enforced since 2024–2026. Worse, publishing two separate <code>v=spf1</code> TXT records triggers a fatal <strong>PermError</strong> that breaks deliverability completely, while proxying DKIM CNAMEs behind Cloudflare's orange cloud invalidates cryptographic signatures. This guide covers configuring a single lookup-safe SPF record, 2048-bit DKIM selectors, progressive DMARC enforcement, and <strong>Cloudflare Email Routing</strong> on Cloudflare's free DNS plan—plus reading XML DMARC aggregate reports.</p>

<h2>1. How SPF, DKIM, and DMARC Work Together (Alignment Explained)</h2>
<p>Receiving mail servers run three distinct cryptographic and DNS checks before deciding whether your message belongs in the Primary Inbox or Spam:</p>

<table>
  <thead>
    <tr>
      <th>Protocol</th>
      <th>DNS Record Name</th>
      <th>What It Proves</th>
      <th>Common Mistake</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>SPF</strong></td>
      <td><code>@</code> (root domain TXT)</td>
      <td>Which sending server IP addresses are authorized to send for your Return-Path domain</td>
      <td>Creating 2 separate <code>v=spf1</code> records or exceeding 10 DNS lookups</td>
    </tr>
    <tr>
      <td><strong>DKIM</strong></td>
      <td><code>selector._domainkey</code></td>
      <td>Cryptographic RSA/Ed25519 signature proving headers &amp; body were not altered in transit</td>
      <td>Turning on Cloudflare orange-cloud proxy on DKIM CNAME records</td>
    </tr>
    <tr>
      <td><strong>DMARC</strong></td>
      <td><code>_dmarc</code> (TXT)</td>
      <td>At least one of SPF or DKIM passes <em>and aligns</em> with the visible <code>From:</code> header domain</td>
      <td>Jumping straight to <code>p=reject</code> before authenticating billing/CRM tools</td>
    </tr>
  </tbody>
</table>

<p>Notice the crucial concept of <strong>alignment</strong>: even if an automated invoice tool sends an email that passes its own SPF check, DMARC still fails unless the domain inside your visible <code>From:</code> header matches either the SPF Return-Path domain or the DKIM signing domain (<code>d=yourdomain.com</code>). Once you master your own records, you can also use our <a href="/how-to/how-to-verify-email-headers-spf-dkim-spot-spoofed-bank-phishing">email header verification guide</a> to inspect incoming messages for spoofing.</p>

<figure class="diagram-figure my-6">
  <img src="/posts/how-to-set-up-custom-domain-email-spf-dkim-dmarc-cloudflare-free-diagram.svg" alt="Four-stage custom domain email authentication pipeline in Cloudflare DNS covering single SPF v=spf1 consolidation, DKIM 2048-bit keys, DMARC policy rollout, and XML report auditing" width="1200" height="460" />
  <figcaption>Cloudflare DNS email authentication architecture: consolidate one SPF record under 10 lookups, publish unproxied DKIM keys, and ramp DMARC from monitoring to full reject.</figcaption>
</figure>

<h2>2. Configure a Single SPF Record Without Triggering PermError</h2>
<p>Log into your <strong>Cloudflare Dashboard</strong> &rarr; select your domain &rarr; open <strong>DNS &rarr; Records</strong>. Look carefully for any existing <code>TXT</code> records starting with <code>v=spf1</code>. Under RFC 7208, a domain may have <strong>at most one</strong> SPF TXT record. If you add a second record when adding a newsletter or helpdesk provider, every major mailbox provider returns <code>SPF PermError</code>.</p>
<p>Combine all authorized senders into one single TXT record on root <code>@</code> (and delete any duplicates):</p>

<pre><code>Type: TXT
Name: @
Content: v=spf1 include:_spf.mx.cloudflare.net include:_spf.google.com include:spf.brevo.com ~all
TTL: Auto</code></pre>

<h3>Watch the 10-DNS-Lookup Limit &amp; Choose ~all vs -all</h3>
<ul>
  <li><strong>Count nested lookups carefully:</strong> RFC 7208 allows a maximum of <strong>10 DNS lookups</strong> across all <code>include:</code>, <code>a</code>, <code>mx</code>, and <code>redirect</code> mechanisms—including nested includes inside third-party providers. For example, <code>include:_spf.google.com</code> consumes multiple nested lookups on its own. Test your live count using <code>dig txt yourdomain.com</code> or an SPF tree checker; exceeding 10 triggers <code>PermError</code>.</li>
  <li><strong>Keep <code>~all</code> (SoftFail) vs <code>-all</code> (HardFail):</strong> When you also enforce DMARC, <code>~all</code> is widely recommended by mail deliverability engineers. Strict <code>-all</code> instructs legacy receivers to drop forwarded mail outright before checking DKIM, whereas <code>~all</code> flags unauthorized IPs as SoftFail and lets DMARC make the final alignment decision using DKIM.</li>
  <li><strong>Include Cloudflare Email Routing only if needed:</strong> If you use Cloudflare Email Routing purely for inbound forwarding, Cloudflare recommends adding <code>include:_spf.mx.cloudflare.net</code> (their automated Email Routing wizard inserts it cleanly if no SPF exists, or warns you to merge if one already exists).</li>
</ul>

<h2>3. Add 2048-Bit DKIM Records (And Keep Proxy Disabled!)</h2>
<p>DKIM survives email forwarding intact—unlike SPF, which breaks whenever an alias forwards a message across hops. Generate your domain's DKIM key inside your actual outbound mail provider (Google Workspace, Zoho Mail, Fastmail, Migadu, Postmark, or Resend) using a <strong>2048-bit RSA key</strong> (avoid outdated 1024-bit keys where possible).</p>
<p>Your provider will give you either a <code>TXT</code> record or two <code>CNAME</code> records tied to a specific <strong>selector</strong> (such as <code>google._domainkey</code> or <code>s1._domainkey</code>):</p>

<pre><code># Example A: Direct TXT DKIM record in Cloudflare DNS
Type: TXT
Name: mail._domainkey
Content: v=DKIM1; k=rsa; p=MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEA...
TTL: Auto

# Example B: Provider-managed CNAME DKIM record (e.g., Resend / Microsoft 365 / Postmark)
Type: CNAME
Name: selector1._domainkey
Target: selector1-yourdomain-com._domainkey.provider.net
Proxy status: DNS only (Grey Cloud — CRITICAL!)</code></pre>

<h3>Handling Multiple Mailing Providers &amp; SPF Flattening</h3>
<p>What if you genuinely must authorize Google Workspace, Microsoft 365, and a CRM on your root domain? First, eliminate redundant mechanisms: remove unnecessary <code>a</code> or <code>mx</code> tags if your mail is already authorized via <code>include:</code>, and never leave legacy hosting providers (like old cPanel/GoDaddy shared hosting includes) lingering inside your SPF string after migrating away. If you still sit at 11 or 12 DNS lookups, do not copy raw IP blocks manually unless you automate updates—providers rotate cloud CIDR blocks frequently, and stale hardcoded IPs silently cause SPF failures months later. Instead, move automated marketing or transactional mail onto a dedicated subdomain such as <code>updates.yourdomain.com</code>.</p>

<div class="callout">
  <strong>Critical Cloudflare Gotcha:</strong> Whenever Cloudflare lets you toggle the orange proxy cloud on a CNAME record (including DKIM <code>_domainkey</code> CNAMEs or <code>mail.yourdomain.com</code>), you <strong>must switch Proxy status to DNS only (grey cloud)</strong>. Proxying breaks CNAME resolution for mail servers and invalidates DKIM verification immediately. Also ensure your root <code>MX</code> hostnames never point to a proxied <code>A</code> record—Cloudflare's HTTP proxy drops SMTP traffic on ports 25, 465, and 587 outright.
</div>

<h2>4. Set Up Cloudflare Email Routing Cleanly (Without Outbound Spoofing)</h2>
<p>Cloudflare Email Routing is completely free and lets you create unlimited custom aliases like <code>billing@yourdomain.com</code> or <code>support@yourdomain.com</code> that forward straight into your existing Gmail or Proton inbox. Under <strong>Email &rarr; Email Routing</strong>:</p>
<ol>
  <li>Click <strong>Get started</strong>, create a custom address, and enter your destination inbox.</li>
  <li>Click the verification link sent to your destination address.</li>
  <li>Let Cloudflare add the required <code>MX</code> records (<code>route1.mx.cloudflare.net</code>, <code>route2.mx.cloudflare.net</code>, <code>route3.mx.cloudflare.net</code>) and consolidated <code>TXT</code> SPF entry. <strong>Warning:</strong> if you already host mailboxes at Zoho, Fastmail, or Google Workspace on the same root domain, do <em>not</em> overwrite your existing MX records—use a subdomain like <code>alias.yourdomain.com</code> for Cloudflare Email Routing instead.</li>
  <li>Remember that Cloudflare Email Routing does <strong>not</strong> provide an outbound SMTP server. Never configure Gmail's <em>Send mail as</em> using Gmail's own SMTP relay with your custom domain unless you attach an authenticated external SMTP server (like SMTP2GO, Brevo, or Zoho's paid/free mail relay), or Gmail will strip alignment and fail DMARC at Yahoo/Outlook. Alternatively, pair your workflow with dedicated alias managers covered in our <a href="/apps/best-ephemeral-burner-email-alias-apps-simplelogin-addy-duckduckgo">SimpleLogin and addy.io email alias guide</a>.</li>
</ol>

<h2>5. Deploy DMARC Progressively &amp; Read XML Aggregate Reports</h2>
<p>Never start with <code>p=reject</code> on day one—a forgotten WordPress contact form plugin, Stripe receipt, or SaaS billing webhook could silently bounce customer emails. Roll out DMARC in three measured phases:</p>

<pre><code># Phase 1 (Week 1-2): Monitor only — collect reports without blocking mail
Type: TXT
Name: _dmarc
Content: v=DMARC1; p=none; rua=mailto:dmarc-reports@yourdomain.com; fo=1

# Phase 2 (Week 3-4): Quarantine unaligned mail into recipient Spam folders
Content: v=DMARC1; p=quarantine; pct=100; rua=mailto:dmarc-reports@yourdomain.com; adkim=r; aspf=r

# Phase 3 (Final Lockdown): Reject forged/spoofed mail outright
Content: v=DMARC1; p=reject; pct=100; rua=mailto:dmarc-reports@yourdomain.com; adkim=r; aspf=r</code></pre>

<p>Once <code>p=none</code> is live, receiving providers like Google and Yahoo email daily gzipped XML aggregate reports to your <code>rua=</code> address. Upload those XML files to a free parser (or Cloudflare's built-in <strong>Email &rarr; DMARC Management</strong> beta dashboard) and inspect four XML tags inside each <code>&lt;record&gt;</code> block:</p>
<ul>
  <li><code>&lt;source_ip&gt;</code>: The exact IP address that sent mail claiming to be your domain.</li>
  <li><code>&lt;count&gt;</code>: Volume of messages sent from that IP.</li>
  <li><code>&lt;dkim&gt;</code> and <code>&lt;spf&gt;</code> inside <code>&lt;policy_evaluated&gt;</code>: Both should read <code>pass</code> for your own servers. If you spot a legitimate invoicing app failing, add its DKIM key before upgrading from <code>p=none</code> to <code>p=quarantine</code>.</li>
</ul>

<h2>6. Avoid SPF 10-Lookup Overflows &amp; Meet 2024–2026 Gmail/Yahoo Mandates</h2>
<p>Even small businesses that only send 50 invoices or newsletters a day now hit automated rejections if they ignore two modern deliverability rules:</p>
<ul>
  <li><strong>Isolate marketing &amp; transactional mail on subdomains:</strong> If your company uses Google Workspace for corporate email, Brevo for newsletters, Zendesk for support tickets, and Stripe for billing receipts, squeezing all four <code>include:</code> trees into your root <code>@</code> SPF record almost always exceeds the 10-DNS-lookup cap. Instead, keep your root domain <code>yourdomain.com</code> strictly for human mailbox traffic (<code>v=spf1 include:_spf.google.com ~all</code> = 3–4 lookups), and configure newsletters on <code>mail.yourdomain.com</code> or <code>news.yourdomain.com</code> with its own dedicated SPF and DKIM records. Subdomain isolation also prevents marketing bounces from hurting primary employee inbox placement.</li>
  <li><strong>Satisfy Google/Yahoo bulk-sender hygiene rules:</strong> For domains sending promotional or automated alerts, Google and Yahoo require TLS encryption in transit (<code>STARTTLS</code>), valid forward and reverse DNS (<code>PTR</code>) on sending IPs, spam complaint rates kept strictly below <strong>0.3%</strong> in Google Postmaster Tools, and RFC 8058 one-click unsubscribe headers (<code>List-Unsubscribe-Post: List-Unsubscribe=One-Click</code>) on marketing blasts.</li>
  <li><strong>Check your domain's MX and NULL MX hygiene:</strong> If you own a secondary domain solely for web hosting or never intend to send mail from a brand-protection domain, publish <code>v=spf1 -all</code>, <code>v=DMARC1; p=reject;</code>, and an empty <code>MX 0 .</code> record so phishers cannot impersonate it.</li>
</ul>

<h2>7. Verify Live DNS Propagation &amp; Test Before Sending Bulk Mail</h2>
<p>Verify all three records directly from your terminal before sending critical client proposals, and consider enabling <a href="/tech/dnssec-chain-of-trust-zone-signing-nsec3-dns-amplification-defense">DNSSEC in Cloudflare</a> to protect your MX and SPF answers against cache poisoning:</p>

<pre><code># Query SPF, DKIM selector, and DMARC TXT records directly against Cloudflare 1.1.1.1
dig @1.1.1.1 TXT yourdomain.com +short
dig @1.1.1.1 TXT selector._domainkey.yourdomain.com +short
dig @1.1.1.1 TXT _dmarc.yourdomain.com +short

# On Windows PowerShell (without dig installed)
Resolve-DnsName -Name yourdomain.com -Type TXT -Server 1.1.1.1
Resolve-DnsName -Name _dmarc.yourdomain.com -Type TXT -Server 1.1.1.1</code></pre>

<p>Send a test email from your custom domain to a personal Gmail account, click the three-dot menu &rarr; <strong>Show original</strong>, and confirm all three lines (<code>SPF</code>, <code>DKIM</code>, and <code>DMARC</code>) read <strong>PASS</strong> with your exact domain name. Once your domain is locked down with <code>p=reject</code>, spammers can no longer spoof your address for <a href="/how-to/how-to-spot-phishing-email-avoid-scams-2026">phishing attacks</a>, and if you also self-host web apps on the same domain, follow our <a href="/how-to/how-to-setup-reverse-proxy-https-ssl-home-server-caddy-cloudflare-tunnel">Caddy and Cloudflare Tunnel HTTPS guide</a> to keep your web origin equally hardened.</p>
""",
    },
    {
        "id": 690,
        "slug": "how-to-fix-ipv6-connection-drops-slow-loading-websites-happy-eyeballs",
        "title": "How to Fix IPv6 Slow Website Loading & Connection Drops (Happy Eyeballs & MTU Guide)",
        "metaTitle": "Fix IPv6 Slow Website Loading & Drops: Happy Eyeballs & ICMPv6 MTU",
        "metaDescription": "Fix 10-second website hangs on dual-stack fiber without disabling IPv6: debug Happy Eyeballs RFC 8305 timeouts, stale IA_PD prefixes, ICMPv6 PTB, and PPPoE MTU.",
        "metaKeywords": "ipv6 slow loading websites fix, happy eyeballs rfc 8305 timeout, ipv6 connection drops fiber router, icmpv6 packet too big pmtud blocked, stale ipv6 prefix delegation ia_pd, ping -6 -f -l mtu test, ipv6 mss clamping pppoe 1492, dual stack ipv6 hangs before loading",
        "description": "Eliminate frustrating 5-to-15-second website stalls and random dual-stack connection drops on home fiber connections without blindly disabling IPv6. This deep networking guide explains how RFC 8305 Happy Eyeballs races IPv6 against IPv4—and why broken ISP prefix delegations (IA_PD) after ONT reboots, aggressive firewalls blocking ICMPv6 Packet Too Big (breaking Path MTU Discovery at 1480 or 1492 PPPoE MTU), and misconfigured Router Advertisement lifetimes cause browsers to hang mid-TLS. Learn exact ping -6 -f -l MTU probes, Android SLAAC compatibility rules, router RA timer fixes, IPv6 Passthrough checks, and TCP MSS clamping commands.",
        "excerpt": "Watching websites spin for ten seconds before suddenly snapping open on dual-stack fiber usually points to broken IPv6 Path MTU Discovery or stale Prefix Delegation rather than a slow ISP. When browsers follow RFC 8305 Happy Eyeballs, stale IPv6 IA_PD addresses or firewalls blocking ICMPv6 Packet Too Big force repeated packet timeouts before IPv4 fallback kicks in. Instead of disabling IPv6 outright, use ping -6 -f -l to measure your exact PPPoE or tunnel MTU, enable ICMPv6 Type 2, shorten router RA lifetimes, verify Android SLAAC RDNSS compatibility, and apply IPv6 MSS clamping cleanly.",
        "publishedAt": "2026-12-09T05:50:00.000Z",
        "updatedAt": "2026-12-09T05:50:00.000Z",
        "category": CATEGORY,
        "tags": ["IPv6", "Happy Eyeballs", "MTU", "Router", "PPPoE", "Fiber"],
        "author": ADITYA,
        "altImage": "Four-stage IPv6 stall and Happy Eyeballs troubleshooting pipeline covering dual-stack handshake timing, stale IA_PD prefix cleanup, ICMPv6 Packet Too Big allowance, and PPPoE MSS clamping",
        "svg_badge": "IPV6 STALL FIX",
        "svg_title_1": "Fix IPv6 Slow Website Stalls",
        "svg_title_2": "Happy Eyeballs, IA_PD & MTU Fix",
        "svg_sub_1": "Stop 10-second browser hangs on dual-stack fiber without disabling IPv6:",
        "svg_sub_2": "repair stale IA_PD leases, blocked ICMPv6 Packet Too Big, and PPPoE MTU.",
        "svg_cards": [
            {
                "title": "Happy Eyeballs",
                "sub": "RFC 8305 Dual-Stack",
                "b1": "Tries IPv6 first, 250ms IPv4",
                "b2": "Stale prefix = blackhole hang",
                "b3": "TLS hangs after SYN-ACK",
            },
            {
                "title": "PMTU Blackholes",
                "sub": "ICMPv6 & PPPoE 1492",
                "b1": "Never block ICMPv6 Type 2",
                "b2": "Probe with ping -6 -f -l",
                "b3": "Fix 1500 vs 1492/1480 MTU",
            },
            {
                "title": "Router Fixes",
                "sub": "RA Timers & Clamping",
                "b1": "Set short RA/PD lifetimes",
                "b2": "Clamp IPv6 MSS (1432 bytes)",
                "b3": "Deprecate old ONT prefixes",
            },
        ],
        "diagram_title": "Dual-Stack IPv6 Stall Diagnosis (Happy Eyeballs & PMTUD)",
        "diagram_subtitle": "Why IPv6 handshakes stall after SYN-ACK and how ICMPv6 Type 2 + MSS clamping restore speed",
        "diagram_steps": [
            {
                "title": "1. Trace Dual-Stack",
                "line1": "Compare curl -6 vs curl -4",
                "line2": "TTFB and TLS handshake stalls",
                "metric": "Isolate IPv6 Failure",
            },
            {
                "title": "2. Audit IA_PD",
                "line1": "Check ipconfig for multiple",
                "line2": "stale 240x/2001 prefixes",
                "metric": "Single Active /64",
            },
            {
                "title": "3. Test IPv6 MTU",
                "line1": "Run ping -6 -l 1452 to find",
                "line2": "PPPoE 1492 or tunnel drops",
                "metric": "Verify ICMPv6 Type 2",
            },
            {
                "title": "4. Router Hardening",
                "line1": "Allow ICMPv6, clamp MSS and",
                "line2": "shorten RA lifetime timers",
                "metric": "Sub-50ms Page Loads",
            },
        ],
        "diagram_takeaway": "IPv6 stalls happen when stale IA_PD prefixes drop traffic or firewalls block ICMPv6 Type 2.",
        "faq": [
            {
                "title": "Why do websites hang for 10 seconds and then suddenly load fast when I refresh?",
                "description": "Modern browsers use RFC 8305 Happy Eyeballs: they try IPv6 first and fall back to IPv4 after a short delay (around 250ms) if the TCP SYN fails. However, if your IPv6 TCP SYN succeeds and the TLS Certificate packet exceeds a broken PPPoE MTU (causing a PMTU blackhole), the browser waits seconds for retransmissions before timing out or opening a fresh IPv4 socket."
            },
            {
                "title": "Why does disabling IPv6 fix slow sites—and why shouldn't I leave it turned off?",
                "description": "Disabling IPv6 hides the symptom by forcing everything through IPv4, often behind Carrier-Grade NAT (CGNAT). Leaving IPv6 off breaks direct peer-to-peer gaming, prevents self-hosting behind CGNAT, and increases latency on mobile and fiber networks like Jio, Airtel, and Comcast that optimize routing natively over IPv6."
            },
            {
                "title": "What is a stale DHCPv6-PD (IA_PD) prefix and how does it break Wi-Fi after a power cut?",
                "description": "Residential ISPs often assign dynamic IPv6 /56 or /64 prefixes that change whenever your fiber ONT or router reboots. If your router fails to send a Router Advertisement with Preferred Lifetime = 0 for the old prefix, Windows and Android keep attempting outbound connections from an expired IPv6 address that your ISP drops silently."
            },
            {
                "title": "Why is blocking all ICMPv6 dangerous compared to blocking ICMPv4 ping?",
                "description": "IPv6 eliminated in-network packet fragmentation by routers. Instead, endpoints rely strictly on Path MTU Discovery (PMTUD), which uses ICMPv6 Type 2 (Packet Too Big) messages—alongside Neighbor Discovery (Types 133-136)—to shrink packet sizes. Blocking ICMPv6 breaks TLS handshakes, large file downloads, and local LAN routing."
            },
            {
                "title": "What MSS clamping value should I set for IPv6 over PPPoE fiber?",
                "description": "PPPoE adds an 8-byte header inside a 1500-byte Ethernet frame, leaving a 1492-byte IP MTU. Because the IPv6 header is 40 bytes and the TCP header is 20 bytes (60 bytes total), your maximum IPv6 TCP segment size (MSS) over PPPoE is 1492 - 60 = 1432 bytes."
            }
        ],
        "html": r"""
<p class="lead">Clicking a link on a dual-stack fiber connection only to watch the browser spin endlessly for 8–15 seconds before suddenly loading the page is a classic symptom of broken <strong>IPv6</strong> routing, not slow broadband speeds. While forum advice routinely tells users to disable IPv6 outright, doing so forces traffic back onto congested <a href="/tech/cgnat-carrier-grade-nat-ipv6-port-forwarding-limitations-explained">Carrier-Grade NAT (CGNAT) IPv4</a> pools. Instead, this technical guide shows how <strong>RFC 8305 Happy Eyeballs</strong> interacts with stale <strong>Prefix Delegation (IA_PD)</strong> leases, blocked <strong>ICMPv6 Packet Too Big</strong> messages, and <strong>PPPoE 1492 MTU</strong> limits—and fixes IPv6 permanently using <code>ping -6</code> probes, RA timers, and MSS clamping.</p>

<h2>1. Prove Whether IPv6 Is the Culprit in 30 Seconds</h2>
<p>Don't guess—test IPv6 versus IPv4 connection timing directly from your terminal using <code>curl</code>. This isolates whether the TCP handshake fails immediately or stalls mid-TLS due to oversized packets:</p>

<pre><code># Test IPv6 handshake &amp; Time-To-First-Byte (TTFB)
curl -6 -w "DNS: %{time_namelookup}s | Connect: %{time_connect}s | TLS: %{time_appconnect}s | Total: %{time_total}s\n" -o /dev/null -s https://cloudflare.com

# Compare against IPv4 on the exact same domain
curl -4 -w "DNS: %{time_namelookup}s | Connect: %{time_connect}s | TLS: %{time_appconnect}s | Total: %{time_total}s\n" -o /dev/null -s https://cloudflare.com</code></pre>

<p>Look closely at the <code>Connect</code> vs. <code>TLS</code> timestamps. If <code>Connect</code> finishes in <code>0.02s</code> but <code>TLS</code> hangs for 10+ seconds or times out, you have a <strong>Path MTU Discovery (PMTUD) blackhole</strong> (small SYN packets pass, large TLS certificate packets drop). If <code>Connect</code> itself hangs or fails with <em>Network unreachable</em>, you likely have a <strong>stale IPv6 prefix</strong> or broken gateway route. Check our <a href="/tech/http3-quic-protocol-explained-faster-web-0rtt-handshake">HTTP/3 and QUIC protocol guide</a> too, as QUIC over UDP exhibits similar stalls when IPv6 MTU drops.</p>

<figure class="diagram-figure my-6">
  <img src="/posts/how-to-fix-ipv6-connection-drops-slow-loading-websites-happy-eyeballs-diagram.svg" alt="Four-stage IPv6 stall and Happy Eyeballs troubleshooting pipeline covering dual-stack handshake timing, stale IA_PD prefix cleanup, ICMPv6 Packet Too Big allowance, and PPPoE MSS clamping" width="1200" height="460" />
  <figcaption>Dual-stack IPv6 diagnostic flow: use curl -6 vs -4 to separate stale IA_PD blackholes from ICMPv6 Path MTU Discovery failures over PPPoE fiber.</figcaption>
</figure>

<h2>2. Why Happy Eyeballs (RFC 8305) Sometimes Can't Save You</h2>
<p>Modern browsers (Chrome, Firefox, Safari) and curl implement <strong>Happy Eyeballs v2 (RFC 8305)</strong>: when DNS returns both <code>AAAA</code> (IPv6) and <code>A</code> (IPv4) records, the client initiates an IPv6 TCP SYN first, waits roughly <strong>250 milliseconds</strong>, and launches a backup IPv4 SYN if IPv6 hasn't connected. Whichever wins the TCP handshake wins the socket.</p>
<p>Why do sites still hang for 10 seconds despite Happy Eyeballs? Because Happy Eyeballs stops racing the instant the <strong>TCP 3-way handshake</strong> completes! If your router has a 1492-byte PPPoE WAN MTU (or 1480-byte IPoE/tunnel MTU) and drops <code>ICMPv6 Type 2 (Packet Too Big)</code> messages, the 60-byte TCP SYN/SYN-ACK succeeds in 15ms—winning the Happy Eyeballs race—and then the server's 1500-byte TLS ServerHello/Certificate packet silently vanishes into the ether. Your browser freezes waiting for TCP retransmissions.</p>

<h2>3. Fix #1: Eliminate Stale IPv6 Prefix Delegation (IA_PD) Addresses</h2>
<p>Many fiber ISPs rotate your delegated IPv6 prefix (<code>/56</code> or <code>/64</code>) every time your ONT restarts or your PPPoE session reconnects. Under SLAAC, your Windows PC, Mac, or phone holds onto the old prefix until its Valid Lifetime expires—unless your router explicitly advertises the old prefix with lifetime <code>0</code>.</p>

<pre><code># Windows: inspect all assigned IPv6 addresses and Preferred/Valid lifetimes
netsh interface ipv6 show addresses

# Linux: list global IPv6 addresses and valid_lft timers
ip -6 addr show scope global

# Flush stale Windows neighbor &amp; prefix caches cleanly without rebooting
netsh interface ipv6 reset</code></pre>

<p>If you see <strong>multiple global <code>240x:</code> or <code>2001:</code> prefixes</strong> listed on your Wi-Fi interface with hours of lifetime remaining after an ONT reboot, fix the root cause in your router:</p>
<ol>
  <li>Log into your router's IPv6 LAN settings (or OpenWrt/ASUS/UniFi dashboard).</li>
  <li>Lower the <strong>Router Advertisement (RA) Valid Lifetime</strong> from default 86400s (24 hours) down to <strong>1800s (30 minutes)</strong> and <strong>Preferred Lifetime</strong> to <strong>600s (10 minutes)</strong>.</li>
  <li>Enable <strong>Send Prefix Deprecation / Rapid Commit</strong> (in OpenWrt, ensure <code>ra_slaac</code> and dynamic prefix tracking are active) so devices drop dead prefixes immediately when WAN reconnects. For deeper context on SLAAC vs DHCPv6 behavior, read our <a href="/tech/ipv6-slaac-vs-dhcpv6-privacy-extensions-rfc8981-tracking-explained">IPv6 SLAAC and RFC 8981 privacy extensions guide</a>.</li>
</ol>

<h2>4. Fix #2: Test IPv6 MTU &amp; Allow ICMPv6 Packet Too Big</h2>
<p>IPv6 routers never fragment packets mid-flight; endpoints <em>must</em> receive <code>ICMPv6 Type 2 (Packet Too Big)</code> to shrink packets down to the bottleneck link's MTU. Probe your real IPv6 path MTU from Windows or Linux right now:</p>

<pre><code># Windows: test IPv6 payload sizes (1452 payload + 40 IPv6 + 8 ICMPv6 = 1500 byte frame)
ping -6 -f -l 1452 2606:4700:4700::1111
# If 1452 fails or times out, step down to 1444 (for 1492 PPPoE) and 1432 (for 1480 tunnels):
ping -6 -f -l 1444 2606:4700:4700::1111
ping -6 -f -l 1432 2606:4700:4700::1111

# Linux / macOS: prohibit fragmentation (-M do) and test packet size (-s)
ping6 -M do -s 1452 2606:4700:4700::1111
ping6 -M do -s 1444 2606:4700:4700::1111</code></pre>

<table>
  <thead>
    <tr>
      <th>ISP / Tunnel Connection Type</th>
      <th>Max Link MTU</th>
      <th>Max IPv6 Ping Payload</th>
      <th>Target IPv6 TCP MSS Clamp</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Native IPoE / DHCPv6 Fiber</strong></td>
      <td>1500 bytes</td>
      <td>1452 bytes</td>
      <td>1440 bytes (usually unneeded)</td>
    </tr>
    <tr>
      <td><strong>PPPoE Fiber (Airtel, BSNL, CenturyLink)</strong></td>
      <td>1492 bytes</td>
      <td>1444 bytes</td>
      <td><strong>1432 bytes</strong></td>
    </tr>
    <tr>
      <td><strong>DS-Lite / MAP-E / WireGuard / LTE Tunnel</strong></td>
      <td>1420–1480 bytes</td>
      <td>1372–1432 bytes</td>
      <td><strong>1360–1420 bytes</strong></td>
    </tr>
  </tbody>
</table>

<p>If <code>ping -6 -f -l 1452</code> simply times out silently instead of returning <em>Packet needs to be fragmented but DF set</em> (or an ICMPv6 Too Big notice), either your ISP's BRAS router or your own home router firewall is dropping <code>ICMPv6 Type 2</code>. Check your router's IPv6 Firewall settings and ensure <strong>ICMPv6 Types 1, 2, 3, 4, and 133–136</strong> are explicitly allowed (never click a blanket <em>Block all ICMP</em> checkbox on IPv6).</p>

<h2>5. Fix #3: Configure IPv6 MSS Clamping &amp; Router RA MTU</h2>
<p>Even if your ISP drops ICMPv6 upstream where you have no control, you can eliminate TLS stalls across every device in your house with two router settings:</p>
<ul>
  <li><strong>Advertise the lower MTU directly in Router Advertisements:</strong> Set your LAN RA Link MTU to <code>1492</code> (on PPPoE) or <code>1420</code> (on VPN/LTE gateways) so every phone, Mac, and Windows PC shrinks its IPv6 packets locally before they ever leave your Wi-Fi router.</li>
  <li><strong>Enable IPv6 TCP MSS Clamping:</strong> On ASUS Merlin, OpenWrt, pfSense, OPNsense, or MikroTik routers, clamp outbound TCP SYN MSS to <code>MTU - 60</code> (i.e., <code>1432</code> for PPPoE 1492):
<pre><code># OpenWrt /etc/config/firewall (inside wan zone)
option mtu_fix '1'

# Linux nftables manual IPv6 MSS clamp rule on PPPoE interface
nft add rule inet fw4 forward oifname "pppoe-wan" tcp flags syn tcp option maxseg size set rt mtu

# Windows client temporary MTU override (only if you cannot touch router)
netsh interface ipv6 set subinterface "Wi-Fi" mtu=1480 store=persistent</code></pre>
  </li>
</ul>

<h3>ISP-Specific IPv6 Quirks: Jio, Airtel, ACT &amp; Comcast Dual-Stack Tips</h3>
<p>Across real-world fiber deployments, certain ISP gateways require one extra tweak alongside RA timers and MSS clamping:</p>
<ul>
  <li><strong>PPPoE dual-stack fibers (Airtel, BSNL, CenturyLink):</strong> Many ONT-routers run IPv4 over PPPoE while pulling IPv6 either inside the same PPPoE session (<code>/64</code> or <code>/56</code> via DHCPv6-PD) or natively over IPoE VLANs. Always enable <strong>DHCPv6-PD (Prefix Delegation)</strong> on your router WAN interface rather than forcing a static IPv6 address unless your ISP specifically issued a fixed subnet.</li>
  <li><strong>IPoE / CGNAT fibers with dynamic prefixes (JioFiber, ACT, T-Mobile Home Internet):</strong> When an ISP assigns only a single <code>/64</code> rather than a delegatable <code>/56</code>, downstream routers must use <strong>ND Proxy / IPv6 Relay</strong> instead of standard prefix delegation; otherwise clients receive a link-local <code>fe80::</code> address only and stall on every dual-stack domain until Happy Eyeballs times out to IPv4.</li>
  <li><strong>Browser-side sanity check (DNS over HTTPS &amp; Happy Eyeballs):</strong> Chrome and Edge rely on Windows/macOS DNS unless Secure DNS (DoH) is enabled inside browser settings. If your ISP DNS server strips or stalls <code>AAAA</code> queries, enabling Cloudflare <code>1.1.1.1</code> or Quad9 DoH inside your router or browser prevents stale IPv6 resolution delays.</li>
</ul>

<div class="callout">
  <strong>Don't Overlook Broken ISP IPv6 DNS:</strong> Sometimes IPv6 transport is fine, yet your ISP pushes a sluggish IPv6 DNS resolver via RDNSS that stalls AAAA lookups. Pair this fix with our <a href="/how-to/how-to-stop-isp-dns-hijacking-throttling-encrypted-dns-windows-router">encrypted DoH/DoT DNS setup guide</a> (using Cloudflare <code>2606:4700:4700::1111</code> or Quad9) and review our <a href="/how-to/how-to-fix-slow-wifi-one-device-only-mtu-power-saving-driver">single-device MTU and driver troubleshooting guide</a> if only one laptop lags.
</div>

<h2>6. Router Setup Gotchas: Double Routers, Passthrough &amp; Android SLAAC</h2>
<p>Many fiber subscribers keep their ISP ONT/router in routed mode and plug a better personal ASUS, TP-Link, or OpenWrt Wi-Fi router behind it. While IPv4 still works via Double NAT, IPv6 breaks immediately unless the ISP ONT delegates a sub-prefix (<code>/60</code> or <code>/64</code>) downstream via DHCPv6-PD—because most ISP ONTs only request a single <code>/64</code> for their own LAN:</p>
<ul>
  <li><strong>Enable ONT Bridge Mode (Recommended):</strong> Put the ISP ONT into pure Bridge Mode and let your personal router dial PPPoE/IPoE directly. Your router receives the full ISP <code>/56</code> or <code>/60</code> Prefix Delegation cleanly and distributes fresh <code>/64</code> addresses without cascading conflicts.</li>
  <li><strong>Use IPv6 Passthrough if Bridge Mode is locked:</strong> On ISP ONTs that prohibit bridge mode (common on certain locked GPON gateways), switch your personal router's IPv6 mode from <em>Native DHCPv6-PD</em> to <strong>IPv6 Passthrough / Relay</strong> (or put the personal router in AP Mode) so LAN clients receive SLAAC Router Advertisements straight from the ONT.</li>
  <li><strong>Never disable SLAAC in favor of DHCPv6-only on Wi-Fi:</strong> Android still intentionally omits stateful DHCPv6 client support—it relies exclusively on <strong>SLAAC + RDNSS</strong> (Router Advertisement DNS). If you configure your router for stateful DHCPv6 only, Windows laptops work while Android phones get zero IPv6 addresses or lose IPv6 connectivity randomly. Keep <strong>SLAAC + Stateless DHCPv6 (or RDNSS)</strong> enabled for mixed home networks.</li>
  <li><strong>Check Windows IPv6 prefix policy &amp; Teredo leftovers:</strong> Run <code>netsh interface ipv6 show prefixpolicies</code> and confirm native IPv6 (<code>::/0</code>) holds precedence <code>40</code> over IPv4-mapped (<code>::ffff:0:0/96</code> at <code>35</code>). If an old VPN client altered prefix policies or left Teredo tunneling active, reset with <code>netsh interface teredo set state disabled</code>.</li>
</ul>

<h2>7. Final Verification Checklist</h2>
<p>After updating RA lifetimes, allowing ICMPv6 Type 2, and clamping MSS to 1432 on PPPoE, flush your client IPv6 neighbor cache (or toggle Airplane Mode), re-run <code>curl -6</code> against Cloudflare or Google, and open <code>test-ipv6.com</code>. Also verify packet routes with <code>tracert -6 2606:4700:4700::1111</code> to confirm hop 1 responds cleanly via your router's link-local <code>fe80::</code> gateway. Both your IPv4 and IPv6 connections should now complete TLS handshakes in under 50 milliseconds—giving you clean 10/10 dual-stack scores without sacrificing CGNAT-free connectivity.</p>
""",
    },
    {
        "id": 691,
        "slug": "how-to-run-local-speed-test-lan-iperf3-wifi-bandwidth-bottlenecks",
        "title": "How to Run a Local LAN Speed Test With iperf3 to Find Wi-Fi & Switch Bottlenecks (2026)",
        "metaTitle": "Run Local LAN Speed Test With iperf3: Spot Wi-Fi vs ISP Bottlenecks",
        "metaDescription": "Test true LAN Wi-Fi and switch speeds with iperf3: run iperf3 -s, -P 4 streams, -R reverse downloads, and -u UDP jitter across Windows, Mac, Linux & Android.",
        "metaKeywords": "iperf3 local lan speed test, test wifi speed without internet iperf3, iperf3 -s -p 4 -r windows mac linux, iperf3 udp jitter packet loss -u -b, tcp retransmits retr iperf3, iperf3 android termux raspberry pi, isolate wifi bottleneck vs isp throttling, lan speed test 100mbps vs gigabit",
        "description": "Isolate genuine home Wi-Fi, Ethernet switch, and mesh backhaul bottlenecks from ISP throttling in five minutes using iperf3—the industry-standard open-source local network throughput benchmark. This hands-on guide walks through installing and running iperf3 servers and clients across Windows 11, macOS, Linux, Raspberry Pi, and Android Termux using exact flags like -P 4 parallel TCP streams, -R reverse download mode, --bidir simultaneous stress, and -u -b UDP jitter tests. Learn how to interpret Retr (TCP retransmit) spikes, compare real Wi-Fi 5/6/7 baselines, spot hidden 100 Mbps cable caps, and pair iperf3 with MTR packet loss tests.",
        "excerpt": "Internet speed tests like Speedtest.net mix your home Wi-Fi, Ethernet cables, router CPU, and ISP transit into one misleading number. To prove whether slow transfers come from weak 5 GHz Wi-Fi, a bad wall cable, or your ISP, run a pure local LAN speed test using iperf3. This guide covers installing iperf3 on Windows, macOS, Linux, Raspberry Pi, and Android Termux, executing parallel TCP (-P 4), reverse (-R), and UDP jitter (-u -b) tests, interpreting TCP Retr counts, comparing Wi-Fi 5/6/7 benchmarks, and pairing iperf3 with our MTR packet loss diagnostics.",
        "publishedAt": "2026-12-09T05:40:00.000Z",
        "updatedAt": "2026-12-09T05:40:00.000Z",
        "category": CATEGORY,
        "tags": ["iperf3", "Wi-Fi", "LAN", "Networking", "Speed Test", "Diagnostics"],
        "author": DEEPAK,
        "altImage": "Four-stage iperf3 local LAN speed test workflow covering wired server setup, multi-stream TCP and reverse Wi-Fi testing, UDP jitter measurement, and Retr bottleneck analysis",
        "svg_badge": "IPERF3 LAN TEST",
        "svg_title_1": "Test True LAN & Wi-Fi Speed",
        "svg_title_2": "Isolate Bottlenecks With iperf3",
        "svg_sub_1": "Separate weak Wi-Fi, bad Ethernet cables, and switch limits from ISP",
        "svg_sub_2": "throttling across Windows, Mac, Linux, Raspberry Pi & Android Termux.",
        "svg_cards": [
            {
                "title": "Wired Anchor",
                "sub": "iperf3 -s Server Host",
                "b1": "Plug server PC via Gigabit LAN",
                "b2": "Allow TCP/UDP port 5201",
                "b3": "Test zero-internet pure LAN",
            },
            {
                "title": "TCP & Reverse",
                "sub": "-P 4 & -R Test Flags",
                "b1": "-P 4 saturates multi-core links",
                "b2": "-R measures true download",
                "b3": "Spot 94 Mbps vs 940 Mbps",
            },
            {
                "title": "Retr & Jitter",
                "sub": "Diagnose Quality",
                "b1": "High Retr = bad cable or Wi-Fi",
                "b2": "-u -b tests UDP packet loss",
                "b3": "Compare LAN vs MTR ISP path",
            },
        ],
        "diagram_title": "Local Network Bottleneck Isolation With iperf3",
        "diagram_subtitle": "Separating in-home Wi-Fi & Ethernet hardware faults from upstream ISP throttling in 5 minutes",
        "diagram_steps": [
            {
                "title": "1. Wired Server",
                "line1": "Run iperf3 -s on a wired PC",
                "line2": "or Raspberry Pi on port 5201",
                "metric": "1 Gbps Baseline Anchor",
            },
            {
                "title": "2. Client TCP Run",
                "line1": "Test upload & download (-R)",
                "line2": "with -P 4 parallel streams",
                "metric": "Measure Raw LAN Mbps",
            },
            {
                "title": "3. Audit Retr & UDP",
                "line1": "Watch Retr column & run -u",
                "line2": "for jitter and packet loss",
                "metric": "Zero Retransmit Ideal",
            },
            {
                "title": "4. Isolate Fault",
                "line1": "Fast LAN = ISP/MTR issue;",
                "line2": "slow LAN = cable/Wi-Fi band",
                "metric": "Exact Root Cause Found",
            },
        ],
        "diagram_takeaway": "If wired iperf3 hits 940 Mbps while Wi-Fi lags, you pinpoint radio interference or ISP limits.",
        "faq": [
            {
                "title": "Why should I use iperf3 instead of Speedtest.net or Fast.com to test my Wi-Fi?",
                "description": "Public speed tests route traffic through your router WAN port, ISP fiber, and distant CDN servers—if your ISP is congested at 8 PM, Speedtest looks slow even if your Wi-Fi is running at 850 Mbps. iperf3 never leaves your home LAN, measuring exact local radio and switch bandwidth."
            },
            {
                "title": "What is the difference between running iperf3 normally and adding the -R flag?",
                "description": "By default, iperf3 sends data from the client to the server (measuring client upload speed). Adding -R (reverse mode) instructs the server to transmit to the client, accurately measuring client download speed—which is critical on asymmetric Wi-Fi links where router transmit power exceeds a phone's antenna."
            },
            {
                "title": "Why do I see high Retr (TCP retransmits) during a Wi-Fi or Ethernet iperf3 test?",
                "description": "The Retr column counts TCP segments that had to be resent due to lost or corrupted packets. On healthy Gigabit Ethernet, Retr should stay at 0 (or single digits over 10 seconds). Hundreds of retransmits indicate Wi-Fi channel interference, weak signal RSSI, duplex mismatch, or a failing Ethernet cable."
            },
            {
                "title": "Can I run iperf3 between my Windows PC and an Android phone or Raspberry Pi?",
                "description": "Yes. Because iperf3 uses an identical cross-platform TCP/UDP protocol on port 5201, a Raspberry Pi 4/5 or Linux mini-PC wired to your router makes an ideal always-on iperf3 -s server, while you walk room to room testing Wi-Fi throughput from an Android phone running Termux or a MacBook."
            },
            {
                "title": "Why does iperf3 UDP test show 0% loss at 100 Mbps yet fail when I set -b 500M?",
                "description": "Unlike TCP, which throttles itself down automatically to match link capacity, iperf3 UDP (-u) blasts packets blindly at whatever rate you set with -b. If your Wi-Fi link tops out at 320 Mbps and you specify -b 500M, the remaining 180 Mbps drops into packet loss—always set -b just below expected throughput to test real jitter."
            }
        ],
        "html": r"""
<p class="lead">When downloads crawl or 4K Plex streams buffer, running Speedtest.net cannot tell you whether your <strong>Wi-Fi router</strong>, a <strong>bad Ethernet cable</strong>, or your <strong>ISP fiber node</strong> is to blame—because internet speed tests lump your entire home LAN and upstream ISP transit into one number. Running a local network speed test with <strong>iperf3</strong> isolates true local Wi-Fi and switch bandwidth in five minutes without touching the internet. This hands-on guide covers installing <code>iperf3</code> across Windows, macOS, Linux, Raspberry Pi, and Android Termux, running <code>-P 4</code> parallel streams, <code>-R</code> reverse downloads, and <code>-u</code> UDP jitter checks, and interpreting <code>Retr</code> retransmit counts accurately.</p>

<h2>1. The Golden Rule of iperf3: Always Anchor One End With Ethernet</h2>
<p>If you test Wi-Fi laptop to Wi-Fi phone, both devices share half-duplex wireless airtime—meaning your measured throughput immediately drops by roughly <strong>50 percent</strong> due to Wi-Fi medium contention. To measure true Wi-Fi or cable throughput accurately, always wire your <code>iperf3</code> server (<code>iperf3 -s</code>) directly into your main router or switch via a verified Gigabit Ethernet cable.</p>
<p>An old desktop, a Linux homelab server, or a Raspberry Pi 4/5 plugged straight into your router makes the ideal baseline anchor. Before testing Wi-Fi, test wired-to-wired first so you know your switch hits 940 Mbps cleanly; if it caps at 94 Mbps, jump straight to our <a href="/how-to/how-to-test-ethernet-cat5e-cat6-cable-speed-stuck-at-100mbps-gigabit">Cat5e/Cat6 100 Mbps Ethernet cable troubleshooting guide</a>.</p>

<figure class="diagram-figure my-6">
  <img src="/posts/how-to-run-local-speed-test-lan-iperf3-wifi-bandwidth-bottlenecks-diagram.svg" alt="Four-stage iperf3 local LAN speed test workflow covering wired server setup, multi-stream TCP and reverse Wi-Fi testing, UDP jitter measurement, and Retr bottleneck analysis" width="1200" height="460" />
  <figcaption>Five-minute iperf3 bottleneck isolation workflow: anchor one endpoint over Gigabit Ethernet, test TCP upload/download (-R) and UDP jitter, then compare against ISP MTR tests.</figcaption>
</figure>

<h2>2. Install iperf3 on Windows, macOS, Linux &amp; Android Termux</h2>
<p>Installing <code>iperf3</code> takes under 30 seconds on every major operating system:</p>

<pre><code># Windows 11 / 10 (via winget or official iperf3 zip binary)
winget install ar51an.iPerf3

# macOS (via Homebrew)
brew install iperf3

# Ubuntu / Debian / Raspberry Pi OS
sudo apt update &amp;&amp; sudo apt install -y iperf3

# Android (inside Termux — install Termux from F-Droid/GitHub, not old Play Store build)
pkg update &amp;&amp; pkg install -y iperf3</code></pre>

<p>If you run the server on Windows, remember to allow inbound TCP and UDP port <code>5201</code> through Windows Defender Firewall when prompted (or add a rule in PowerShell so remote clients don't hit connection timeouts):</p>

<pre><code># Windows Server Host: Allow LAN iperf3 traffic on Private network profile
New-NetFirewallRule -DisplayName "iperf3 LAN Server" -Direction Inbound -LocalPort 5201 -Protocol TCP -Profile Private -Action Allow
New-NetFirewallRule -DisplayName "iperf3 LAN Server UDP" -Direction Inbound -LocalPort 5201 -Protocol UDP -Profile Private -Action Allow</code></pre>

<h2>3. Run Essential iperf3 Commands (TCP, Multi-Stream &amp; Reverse Download)</h2>
<p>First, find the wired server's LAN IP address (e.g., <code>192.168.1.20</code> via <code>ipconfig</code> or <code>ip a</code>) and start the listener:</p>

<pre><code># On the wired server machine (listens on port 5201 by default)
iperf3 -s</code></pre>

<p>Now walk to your desk, living room, or bedroom with your laptop or Android phone and run these three client tests targeting <code>192.168.1.20</code>:</p>

<pre><code># 1. Single-stream TCP Upload (Client -> Server, 10 seconds)
iperf3 -c 192.168.1.20 -t 10

# 2. Multi-stream TCP Upload (-P 4 parallel threads to saturate Gigabit/Wi-Fi 6/7)
iperf3 -c 192.168.1.20 -P 4 -t 15

# 3. Reverse Download Test (-R: Server -> Client, matches real streaming/downloads)
iperf3 -c 192.168.1.20 -P 4 -R -t 15</code></pre>

<h3>Why <code>-P 4</code> and <code>-R</code> Matter So Much</h3>
<ul>
  <li><strong>Multi-stream saturation (<code>-P 4</code>):</strong> High-speed Wi-Fi 6/6E/7 links (especially across 160 MHz or 320 MHz channels covered in our <a href="/tech/wi-fi-7-vs-wi-fi-6e-320mhz-mlo-latency-explained">Wi-Fi 7 vs Wi-Fi 6E architecture guide</a>) often under-report throughput on a single TCP stream due to TCP window sizing or single-core CPU bottlenecks on Raspberry Pis and phones. Running <code>-P 4</code> reveals your link's true ceiling.</li>
  <li><strong>Asymmetric Wi-Fi radios (<code>-R</code>):</strong> Your router transmits at higher wattage with larger MIMO antennas than a slim smartphone. Always test both normal (upload) and <code>-R</code> (download)—it is common to see 650 Mbps download (<code>-R</code>) alongside 320 Mbps upload from a corner bedroom.</li>
</ul>

<h2>4. Test Real-Time Voice &amp; Gaming Stability With UDP Jitter &amp; Loss</h2>
<p>TCP retries dropped packets automatically, which masks micro-stutters during VoIP calls, Zoom meetings, or competitive gaming. Switch to UDP mode (<code>-u</code>) and set a realistic target bitrate (<code>-b</code>) slightly below your link speed to measure raw <strong>jitter (ms)</strong> and <strong>packet loss (%)</strong>:</p>

<pre><code># Test 200 Mbps UDP stream on 5 GHz Wi-Fi (measure jitter and lost datagrams)
iperf3 -c 192.168.1.20 -u -b 200M -R -t 15

# Test 500 Mbps UDP on wired Gigabit or close-range Wi-Fi 6
iperf3 -c 192.168.1.20 -u -b 500M -R -t 15</code></pre>

<div class="callout">
  <strong>Avoid the UDP <code>-b 1G</code> Trap:</strong> By default, older versions of <code>iperf3 -u</code> cap at <code>1 Mbps</code> unless you pass <code>-b</code>, while setting <code>-b 1000M</code> over a 400 Mbps Wi-Fi connection guarantees 60% packet loss simply because you flooded the radio faster than its physical modulation rate. Always choose a <code>-b</code> target below your measured TCP speed.
</div>

<h2>5. How to Read iperf3 Output &amp; Diagnose Bottlenecks</h2>
<p>Here is how to interpret real <code>iperf3</code> output columns (especially <code>Bitrate</code>, <code>Retr</code>, and <code>Jitter</code>) across common home network scenarios:</p>

<table>
  <thead>
    <tr>
      <th>Measured Result (Wired Server)</th>
      <th>Retr / UDP Loss</th>
      <th>Exact Diagnosis</th>
      <th>Next Action</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>935–945 Mbps</strong> (Wired client)</td>
      <td><code>Retr: 0</code></td>
      <td>Healthy 1000BASE-T Gigabit LAN</td>
      <td>Run <a href="/how-to/how-to-diagnose-packet-loss-jitter-fiber-internet-pingplotter-mtr">MTR / PingPlotter (#635)</a> to inspect ISP hops</td>
    </tr>
    <tr>
      <td><strong>93–95 Mbps</strong> (Wired client)</td>
      <td><code>Retr: 0–2</code></td>
      <td>100BASE-TX cable/port bottleneck</td>
      <td>Inspect pins 4-5, 7-8 on Cat5e/Cat6 run or switch port</td>
    </tr>
    <tr>
      <td><strong>650–850 Mbps</strong> (5 GHz 80/160 MHz)</td>
      <td><code>Retr: 0–15</code>, Jitter &lt; 2 ms</td>
      <td>Healthy Wi-Fi 6 / 6E connection</td>
      <td>Enable <a href="/how-to/how-to-stop-router-bufferbloat-fix-gaming-ping-spikes-sqm">SQM QoS</a> if gaming spikes under load</td>
    </tr>
    <tr>
      <td><strong>40–120 Mbps</strong> (Wi-Fi)</td>
      <td><code>Retr: 150+</code>, Jitter &gt; 15 ms</td>
      <td>Stuck on 2.4 GHz or crowded channel</td>
      <td>Audit channels with <a href="/apps/best-android-wifi-analyzer-channel-scanner-apps-wifiman-netspot-open-source">WiFiman / WiFi Analyzer</a></td>
    </tr>
    <tr>
      <td><strong>Fast LAN (800+), Slow Web (30)</strong></td>
      <td><code>Retr: 0</code> locally</td>
      <td>Zero LAN bottleneck — upstream issue</td>
      <td>Check ISP throttling, router CPU/PPPoE, or MTR hops</td>
    </tr>
  </tbody>
</table>

<h2>6. Real-World iperf3 Wi-Fi Benchmarks: What Speed Should You Expect?</h2>
<p>Many users run <code>iperf3</code> over Wi-Fi 6, see <strong>680 Mbps</strong> instead of the <strong>1200 Mbps</strong> PHY rate printed on their router box, and assume something is broken. Because 802.11 Wi-Fi is a half-duplex shared medium with management beacons, ACK frames, and contention back-off, real TCP payload throughput is typically <strong>55% to 70%</strong> of your negotiated PHY link rate:</p>
<ul>
  <li><strong>2x2 Wi-Fi 5 (802.11ac, 80 MHz, 866 Mbps PHY):</strong> Expect <strong>420–540 Mbps</strong> in the same room and 200–320 Mbps through one drywall partition.</li>
  <li><strong>2x2 Wi-Fi 6 (802.11ax, 80 MHz, 1201 Mbps PHY):</strong> Expect <strong>650–820 Mbps</strong> in line of sight (often hitting the 940 Mbps ceiling of a 1 Gbps wired Ethernet server!).</li>
  <li><strong>2x2 Wi-Fi 6 / 6E (160 MHz, 2402 Mbps PHY):</strong> Expect <strong>1,250–1,650 Mbps</strong>—but only if your wired <code>iperf3 -s</code> server has a <strong>2.5 GbE</strong> or <strong>10 GbE</strong> port! Testing a 160 MHz Wi-Fi 6E laptop against a 1 Gbps NAS artificially caps your wireless reading at 940 Mbps.</li>
  <li><strong>2.4 GHz Legacy Band (20/40 MHz):</strong> Expect <strong>45–110 Mbps</strong> in apartments due to heavy neighbor overlap and Bluetooth interference.</li>
</ul>

<h2>7. Advanced iperf3 Flags for Tricky Hardware &amp; Thermal Throttling</h2>
<p>Once you master basic upload and reverse runs, keep these extra flags handy when debugging stubborn router or NAS slowdowns:</p>
<pre><code># 1. Simultaneous bidirectional test (tests full-duplex switch vs half-duplex Wi-Fi)
iperf3 -c 192.168.1.20 --bidir -P 2 -t 15

# 2. Zero-copy mode (-Z) on Linux/Pi to prevent CPU overhead skewing 2.5G/10G results
iperf3 -c 192.168.1.20 -P 4 -Z -t 15

# 3. 60-second heat-soak test (-i 1 prints every second to spot thermal throttling)
iperf3 -c 192.168.1.20 -P 4 -R -i 1 -t 60

# 4. Run server on a non-default port (-p) across WireGuard VPN or VLAN firewall rules
iperf3 -s -p 5202

# 5. Start iperf3 quietly as a background daemon (-D) on a Raspberry Pi or Linux NAS
iperf3 -s -D</code></pre>
<p>Watch the <code>Cwnd</code> (TCP Congestion Window) column alongside <code>Retr</code> when running 1-second interval prints (<code>-i 1</code>): on a clean wired link, <code>Cwnd</code> climbs smoothly into hundreds of kilobytes or megabytes and stays flat. Whenever a burst of Wi-Fi interference hits, <code>Retr</code> spikes while <code>Cwnd</code> collapses sharply in half—giving you exact second-by-second proof of airtime congestion or router thermal throttling.</p>

<h3>Avoid Common iperf3 Testing Mistakes That Skew Results</h3>
<p>Before concluding a router or switch is slow, make sure your test setup isn't introducing artificial limits:</p>
<ul>
  <li><strong>VPNs and Split-Tunneling Active:</strong> Always disconnect corporate WireGuard, OpenVPN, or consumer VPN clients before running <code>iperf3</code>—even if local LAN access is enabled, some kill-switch drivers inspect every packet in user space and cut Gigabit speeds in half.</li>
  <li><strong>Power-Saving Mode &amp; Battery Saver on Laptops/Phones:</strong> Windows laptops on <em>Battery Saver</em> and Android phones with aggressive thermal throttling downclock Wi-Fi spatial streams (falling back from 2x2 MIMO to 1x1 SISO). Plug in AC power during baseline room surveys.</li>
  <li><strong>USB 2.0 Ethernet Adapters on Old Laptops or Pis:</strong> A Raspberry Pi 3 Model B+ caps around <strong>220–300 Mbps</strong> because its Gigabit Ethernet shares an internal USB 2.0 bus, whereas a Raspberry Pi 4 or 5 hits the full <strong>940 Mbps</strong> wired line rate cleanly. Similarly, verify USB-C docks aren't running on a USB 2.0 port or 100 Mbps ASIX chip.</li>
  <li><strong>Router Guest Wi-Fi Isolation (AP Isolation):</strong> If <code>iperf3 -c 192.168.1.20</code> fails with <em>No route to host</em> or <em>Connection refused</em> despite the server running, check whether your phone joined a Guest SSID or IoT VLAN with client isolation enabled, blocking peer-to-peer LAN traffic on port 5201.</li>
</ul>

<h2>8. Pro Tips: Spot Bufferbloat &amp; Compare Against ISP Diagnostics</h2>
<p>Once <code>iperf3</code> proves your home LAN moves 700–940 Mbps smoothly with near-zero retransmits, you gain unshakeable evidence when troubleshooting with your ISP or tuning your router:</p>
<ol>
  <li><strong>Run continuous ping during <code>iperf3 -P 4</code>:</strong> While blasting a 15-second <code>iperf3</code> transfer, open a second terminal and run <code>ping 192.168.1.1</code>. If LAN ping jumps from <code>1 ms</code> to <code>80 ms</code> on Wi-Fi, your wireless airtime or router queue suffers from local bufferbloat.</li>
  <li><strong>Use <code>--logfile</code> for multi-room Wi-Fi surveys:</strong> On macOS or Linux, append <code>--logfile room_test.txt</code> while walking across rooms so you can compare exact dBm-to-Mbps drop-offs before placing a mesh node or wired access point.</li>
  <li><strong>Pair with external network benchmarks:</strong> Combine local <code>iperf3</code> data with our <a href="/apps/best-dns-benchmark-speed-testing-apps-namebench-grc-dnsbench-netperf">network speed and DNS latency diagnostic apps guide</a> and our <a href="/how-to/how-to-diagnose-packet-loss-jitter-fiber-internet-pingplotter-mtr">fiber packet loss MTR &amp; PingPlotter walkthrough</a> to isolate ISP transit drops cleanly without guesswork.</li>
</ol>
""",
    },
]


if __name__ == "__main__":
    svg_errs = check_svg_limits(POSTS)
    meta_errs = check_meta_and_word_counts(POSTS)
    if svg_errs or meta_errs:
        sys.exit(1)
    save_batch(POSTS, PLANNED_ROUTES)
    print("ALL 5 HOW-TO POSTS (687-691) SAVED SUCCESSFULLY!")
