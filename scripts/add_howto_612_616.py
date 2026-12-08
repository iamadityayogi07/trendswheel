import json
import os
import re
import sys

sys.path.append(os.path.abspath("scripts"))
from rich_post_helper import save_batch

with open("scripts/planned_routes_60_howto_apps.json", encoding="utf-8") as fp:
    planned_routes = json.load(fp)


def check_svg_limits(posts):
    errors = []
    for p in posts:
        pid = p["id"]
        w = len(re.sub(r"<[^>]*>", " ", p["html"]).split())
        desc_w = len(re.sub(r"<[^>]*>", " ", p["description"]).split())
        exc_w = len(re.sub(r"<[^>]*>", " ", p["excerpt"]).split())
        m_p = re.search(r"<p[^>]*>([\s\S]*?)</p>", p["html"])
        fp_w = len(re.sub(r"<[^>]*>", " ", m_p.group(1)).split()) if m_p else 0
        print(
            f"Pre-check #{pid}: html={w}w | desc={desc_w}w | excerpt={exc_w}w | first_p={fp_w}w | metaTitle={len(p['metaTitle'])}c | metaDesc={len(p['metaDescription'])}c"
        )
        if w < 1650:
            errors.append(f"{pid} html word count too low: {w} < 1650")
        if not (90 <= desc_w <= 120):
            errors.append(f"{pid} description words out of range (90-120): {desc_w}")
        if not (90 <= exc_w <= 120):
            errors.append(f"{pid} excerpt words out of range (90-120): {exc_w}")
        if not (90 <= fp_w <= 120):
            errors.append(f"{pid} first <p> words out of range (90-120): {fp_w}")
        if len(p["metaTitle"]) > 70:
            errors.append(f"{pid} metaTitle too long: {len(p['metaTitle'])}")
        if not (140 <= len(p["metaDescription"]) <= 165):
            errors.append(f"{pid} metaDescription length out of range: {len(p['metaDescription'])}")
        if '"' in p["title"] or '"' in p["metaTitle"] or '"' in p["metaDescription"]:
            errors.append(f"{pid} contains double quotes in title/meta")
        if "<aside" in p["html"].lower():
            errors.append(f"{pid} contains <aside> tag")
        if len(p["svg_badge"]) > 22:
            errors.append(f"{pid} svg_badge: {len(p['svg_badge'])}")
        if len(p["svg_title_1"]) > 38:
            errors.append(f"{pid} svg_title_1: {len(p['svg_title_1'])}")
        if len(p["svg_title_2"]) > 38:
            errors.append(f"{pid} svg_title_2: {len(p['svg_title_2'])}")
        if len(p["svg_sub_1"]) > 78:
            errors.append(f"{pid} svg_sub_1: {len(p['svg_sub_1'])}")
        if len(p["svg_sub_2"]) > 78:
            errors.append(f"{pid} svg_sub_2: {len(p['svg_sub_2'])}")
        for idx, c in enumerate(p["svg_cards"]):
            if len(c["title"]) > 18:
                errors.append(f"{pid} card {idx} title: {len(c['title'])}")
            if len(c["sub"]) > 24:
                errors.append(f"{pid} card {idx} sub: {len(c['sub'])}")
            for bk in ("b1", "b2", "b3"):
                if len(c[bk]) > 32:
                    errors.append(f"{pid} card {idx} {bk}: {len(c[bk])}")
        if len(p["diagram_title"]) > 65:
            errors.append(f"{pid} diagram_title: {len(p['diagram_title'])}")
        if len(p["diagram_subtitle"]) > 95:
            errors.append(f"{pid} diagram_subtitle: {len(p['diagram_subtitle'])}")
        if len(p["diagram_takeaway"]) > 95:
            errors.append(f"{pid} diagram_takeaway: {len(p['diagram_takeaway'])}")
        for idx, s in enumerate(p["diagram_steps"]):
            if len(s["title"]) > 20:
                errors.append(f"{pid} step {idx} title: {len(s['title'])}")
            if len(s["line1"]) > 29:
                errors.append(f"{pid} step {idx} line1: {len(s['line1'])}")
            if len(s["line2"]) > 29:
                errors.append(f"{pid} step {idx} line2: {len(s['line2'])}")
            if len(s["metric"]) > 25:
                errors.append(f"{pid} step {idx} metric: {len(s['metric'])}")
    if errors:
        raise AssertionError("Validation errors:\n" + "\n".join(errors))


posts = [
    {
        "id": 612,
        "slug": "how-to-fix-windows-11-wifi-connected-no-internet-dhcp-winsock-reset",
        "title": "How to Fix Windows 11 Wi-Fi Connected Without Internet: DHCP, Winsock & DNS Triage (2026)",
        "metaTitle": "Fix Windows 11 Wi-Fi Connected, No Internet: DHCP & Winsock Guide",
        "metaDescription": "Fix Windows 11 Wi-Fi Connected, No Internet errors using ipconfig DHCP lease renewal, netsh winsock reset, NCSI probe checks, DoH fallback, and IPv6 fixes.",
        "metaKeywords": "windows 11 wifi connected no internet, ipconfig release renew fix, netsh winsock reset windows 11, dhcp client service failed, apipa 169.254 windows 11, ncsi probe failed no internet, dns over https fallback windows 11",
        "excerpt": "When Windows 11 shows Wi-Fi Connected, No Internet with a globe icon, your laptop associated with the router radio but failed Layer-3 IP addressing, gateway routing, DNS resolution, or Microsoft NCSI connectivity probing. Common culprits include stale 169.254.x.x APIPA leases, crashed DHCP Client services, broken Winsock LSP catalog hooks left by VPNs, misconfigured DNS-over-HTTPS fallback, and IPv4/IPv6 dual-stack stalls. Follow this step-by-step Windows 11 networking triage using ipconfig /release and /renew, netsh winsock reset, netsh int ip reset, PowerShell adapter bindings, and gateway ping tests to restore full internet access cleanly.",
        "description": "Fixing Windows 11 Wi-Fi Connected, No Internet errors requires isolating whether the breakdown happens at DHCP lease assignment, Winsock socket catalogs, gateway ARP routing, or DNS resolution. Instead of blindly toggling Airplane Mode or wiping saved wireless profiles, this technical guide walks through verifying APIPA 169.254.x.x addresses, restarting the Dhcp, Dnscache, and WlanSvc services, running ipconfig /release and /renew alongside netsh winsock reset and netsh int ip reset, removing orphaned VPN WFP filters, disabling buggy IPv6 dual-stack routes, and auditing Encrypted DNS (DoH) fallback plus NCSI probe registry keys so Windows 11 stays online reliably.",
        "publishedAt": "2026-12-08T07:20:00.000Z",
        "updatedAt": "2026-12-08T07:20:00.000Z",
        "category": {"name": "How-To", "slug": "how-to"},
        "tags": ["Windows 11", "Wi-Fi", "DHCP", "Winsock", "Networking"],
        "author": {"name": "Aditya Yogi", "slug": "aditya-yogi"},
        "altImage": "Diagnostic architecture showing Windows 11 Wi-Fi Connected No Internet repair across APIPA DHCP triage, Winsock reset, DNS/DoH fallback, and NCSI probing",
        "svg_badge": "WINDOWS 11 NETWORK",
        "svg_title_1": "Wi-Fi Connected, No Internet",
        "svg_title_2": "DHCP, Winsock & DNS Triage",
        "svg_sub_1": "Isolate 169.254 APIPA leases, stalled Dhcp services, and broken VPN",
        "svg_sub_2": "Winsock catalogs using deterministic IPv4/IPv6 and NCSI diagnostics.",
        "svg_cards": [
            {
                "title": "DHCP & APIPA",
                "sub": "169.254.x.x Lease Fix",
                "b1": "ipconfig /release & /renew",
                "b2": "Verify Dhcp & Nsi services",
                "b3": "Check router MAC & pool",
            },
            {
                "title": "Winsock & TCP/IP",
                "sub": "Clean LSP & Stack",
                "b1": "netsh winsock reset",
                "b2": "netsh int ip reset log",
                "b3": "Strip stale VPN Wfp filters",
            },
            {
                "title": "DNS, DoH & NCSI",
                "sub": "Restore Name & Globe",
                "b1": "Ping 1.1.1.1 vs domain",
                "b2": "Fix DoH template fallback",
                "b3": "Verify msftconnecttest probe",
            },
        ],
        "diagram_title": "Windows 11 Wi-Fi No Internet Diagnostic Pipeline",
        "diagram_subtitle": "Layer-2 to Layer-7 isolation separating DHCP lease failures from Winsock and DNS blocks",
        "diagram_takeaway": "Ping your gateway and 1.1.1.1 before resetting TCP/IP so you never wipe healthy settings.",
        "diagram_steps": [
            {
                "title": "1. Lease Check",
                "line1": "Run ipconfig /all",
                "line2": "Spot 169.254.x.x APIPA",
                "metric": "Layer 3 IPv4/Gateway",
            },
            {
                "title": "2. Path Split",
                "line1": "Ping gateway & 1.1.1.1",
                "line2": "Test Resolve-DnsName",
                "metric": "Routing vs DNS Fault",
            },
            {
                "title": "3. Stack Reset",
                "line1": "netsh winsock reset",
                "line2": "netsh int ip reset",
                "metric": "Clean LSP & TCP/IP",
            },
            {
                "title": "4. DoH & NCSI",
                "line1": "Fix Encrypted DNS mode",
                "line2": "Verify NCSI probe pass",
                "metric": "Full Online Status",
            },
        ],
        "faq": [
            {
                "title": "Why does Windows 11 say No Internet when my phone works on the same Wi-Fi?",
                "description": "Your phone confirms the router and ISP uplink are healthy, meaning the break is local to Windows 11's network stack. The most frequent culprits are a stale 169.254.x.x APIPA IPv4 address from a failed DHCP handshake, a corrupted Winsock catalog or orphaned WFP firewall filter left by a crashed VPN client, a static DNS entry pointing to an unreachable server, or a broken DNS-over-HTTPS template blocking lookups while ping to 1.1.1.1 still succeeds.",
            },
            {
                "title": "What is the difference between netsh winsock reset and netsh int ip reset?",
                "description": "netsh winsock reset rebuilds the Windows Sockets Layered Service Provider (LSP) catalog in the registry (HKLM\\SYSTEM\\CurrentControlSet\\Services\\WinSock2) to remove broken proxy or antivirus/VPN hooks. In contrast, netsh int ip reset rewrites the core TCP/IPv4 and TCP/IPv6 registry parameters under Tcpip\\Parameters, wiping corrupted IP configurations, stale default gateways, and stuck DHCP bindings.",
            },
            {
                "title": "Why can I ping 1.1.1.1 or 8.8.8.8 in Command Prompt but browsers still say No Internet?",
                "description": "If raw IP pings succeed while websites fail to load, your Layer-3 routing works and the failure is strictly DNS or TLS interception. Check whether Windows 11 Settings has DNS-over-HTTPS (DoH) set to On (manual template) without fallback, flush the DNS Client cache with ipconfig /flushdns, verify no leftover proxy exists in winhttp, and test Resolve-DnsName google.com -Server 1.1.1.1 in PowerShell.",
            },
            {
                "title": "Can IPv6 cause Windows 11 Wi-Fi Connected No Internet errors?",
                "description": "Yes. Many consumer ISP routers advertise partial or broken IPv6 Router Advertisements (RA) without working upstream IPv6 transit, or hand out IPv6 DNS servers that time out. Because Windows 11 prefers IPv6 by default (RFC 6724), apps stall waiting on dead AAAA routes. Temporarily unchecking IPv6 on the Wi-Fi adapter or updating router firmware confirms whether broken dual-stack routing is the trigger.",
            },
        ],
        "html": r"""
<p>Seeing <strong>Wi-Fi Connected, No Internet</strong> alongside the dreaded Windows 11 taskbar globe icon means your wireless card completed 802.11 WPA2/WPA3 radio authentication with the access point, yet Layer-3 networking, gateway routing, or DNS resolution failed immediately afterward. Whether the trigger is a <code>169.254.x.x</code> APIPA self-assigned address, a wedged <code>Dhcp</code> Client service, an orphaned VPN kill-switch filter inside Winsock, strict DNS-over-HTTPS (DoH) fallback timeouts, or broken IPv6 dual-stack routing, random reboots rarely fix the root cause. This diagnostic guide walks through deterministic PowerShell tests, <code>ipconfig /release</code> and <code>/renew</code>, <code>netsh winsock reset</code>, <code>netsh int ip reset</code>, and NCSI probe checks to restore clean Windows 11 internet connectivity.</p>

<figure class="my-6"><img src="/posts/how-to-fix-windows-11-wifi-connected-no-internet-dhcp-winsock-reset-diagram.svg" alt="Four-stage Windows 11 Wi-Fi Connected No Internet troubleshooting workflow covering APIPA lease checks, gateway ping splits, Winsock and TCP/IP resets, and DoH plus NCSI verification" width="1200" height="460" /><figcaption>Layer-by-layer Windows 11 triage path to separate router DHCP exhaustion from local Winsock corruption, DoH misfires, and NCSI false positives.</figcaption></figure>

<h2>Step 1: Pinpoint Where the Connection Breaks in 30 Seconds</h2>
<p>Before resetting network adapters and wiping saved Wi-Fi profiles, run four quick commands in an elevated <strong>Windows Terminal</strong> (press <strong>Win + X</strong> &rarr; <strong>Terminal (Admin)</strong>). Those outputs tell you instantly whether you are dealing with a DHCP failure, a gateway/router block, a Winsock socket hook, or a DNS-only outage.</p>
<pre><code>ipconfig /all
ping -n 3 1.1.1.1
nslookup cloudflare.com 1.1.1.1
netsh winhttp show proxy</code></pre>
<p>Match your output against the three classic failure signatures:</p>
<ul>
  <li><strong>Signature A — APIPA Address (<code>169.254.x.x</code>):</strong> Under <code>Wireless LAN adapter Wi-Fi</code>, if your IPv4 Address starts with <code>169.254.</code> and the <strong>Default Gateway</strong> line is blank, Windows sent DHCP Discover broadcasts and never received a valid DHCP Offer from your router.</li>
  <li><strong>Signature B — Valid Local IP, <code>ping 1.1.1.1</code> Succeeds, Browsers Fail:</strong> You have a valid IP like <code>192.168.1.45</code> and gateway <code>192.168.1.1</code>, and ICMP reaches Cloudflare, yet Chrome/Edge throw <code>DNS_PROBE_FINISHED_NO_INTERNET</code> or <code>ERR_NAME_NOT_RESOLVED</code>. That isolates the fault to DNS, DoH templates, or a WinHTTP proxy hook.</li>
  <li><strong>Signature C — Valid Local IP, <code>ping 1.1.1.1</code> Times Out or Throws <code>General failure</code>:</strong> <em>General failure</em> almost always points to an orphaned VPN WFP (Windows Filtering Platform) kill switch, corrupted Winsock catalog, or conflicting virtual switch driver. <em>Request timed out</em> at <code>1.1.1.1</code> while pinging the gateway succeeds indicates ISP WAN loss, router MAC filtering, or captive portal interception.</li>
</ul>

<h2>Step 2: Force Clean DHCP Lease Renewal &amp; Verify the DHCP Client Service</h2>
<p>When Windows 11 wakes from Modern Standby or switches between mesh nodes, it often caches an expired IP lease or fails to request a fresh address when the router's lease table drops it. Forcing a release/renew cycle clears the client's cached state and initiates a fresh four-step DORA (Discover, Offer, Request, Acknowledge) handshake.</p>
<pre><code>ipconfig /release
ipconfig /flushdns
ipconfig /renew</code></pre>
<p>If <code>ipconfig /renew</code> hangs for 45 seconds and fails with <em>An error occurred while renewing interface Wi-Fi : unable to contact your DHCP server</em>, inspect the Windows services that actually execute DHCP and network state awareness:</p>
<pre><code>Get-Service Dhcp, Dnscache, NlaSvc, netprofm, WlanSvc | Format-Table Name, Status, StartType -AutoSize</code></pre>
<p>All five services should report <strong>Running</strong> with <strong>Automatic</strong> startup (<code>netprofm</code> may be Manual/Trigger-started, which is normal, though it should be Running while connected). If <code>Dhcp</code> is stopped or stuck in <em>Starting</em>, restart the dependent chain in PowerShell:</p>
<pre><code>Restart-Service -Name Dhcp -Force
Restart-Service -Name WlanSvc -Force
ipconfig /renew</code></pre>
<div class="callout"><strong>Router DHCP Pool Exhaustion Check:</strong> If multiple phones or smart home gadgets work only after another device disconnects, your router's DHCP subnet pool (commonly <code>192.168.1.100</code> to <code>192.168.1.199</code>) may be full, or your laptop's <strong>Random Hardware Addresses</strong> toggle in Windows 11 (<strong>Settings &rarr; Network &amp; internet &rarr; Wi-Fi</strong>) is burning fresh DHCP leases every reconnect. Turn off Random Hardware Addresses on trusted home Wi-Fi networks so the router reuses one consistent reservation.</div>
<p>Also confirm your Wi-Fi adapter is not accidentally pinned to an old static IP from an office or lab network:</p>
<pre><code>Get-NetIPAddress -InterfaceAlias "Wi-Fi" -AddressFamily IPv4 | Select-Object IPAddress, PrefixOrigin, SuffixOrigin</code></pre>
<p>Both <code>PrefixOrigin</code> and <code>SuffixOrigin</code> should show <code>Dhcp</code>. If they show <code>Manual</code>, switch the interface back to automatic DHCP addressing:</p>
<pre><code>netsh interface ipv4 set address name="Wi-Fi" source=dhcp
netsh interface ipv4 set dnsservers name="Wi-Fi" source=dhcp</code></pre>

<h2>Step 3: Execute Winsock Catalog &amp; TCP/IP Stack Resets</h2>
<p>Third-party VPNs (WireGuard, OpenVPN, NordVPN, ExpressVPN, Cloudflare WARP), endpoint security suites, and packet-filtering tools insert hooks into Windows Sockets (Winsock) and the TCP/IP registry tree. When an app crashes mid-tunnel or uninstalls imperfectly, those leftover hooks silently drop outbound packets or return <code>WSAENOBUFS</code> / <code>General failure</code> errors even while Wi-Fi bars show full signal.</p>
<p>Run the full stack reset sequence from an elevated Terminal (Admin) window—and note that you <strong>must reboot</strong> after running these commands so the kernel reloads the rebuilt catalog:</p>
<pre><code>netsh winsock reset
netsh int ip reset C:\Windows\Temp\tcpip-reset.log
netsh int ipv6 reset
netsh winhttp reset proxy
ipconfig /flushdns</code></pre>
<p>If you previously uninstalled a VPN or antivirus firewall and still hit <code>ping: transmit failed. General failure</code>, check for stale virtual adapters or WFP callout drivers:</p>
<ol>
  <li>Open <strong>Device Manager</strong> (<code>devmgmt.msc</code>), click <strong>View &rarr; Show hidden devices</strong>, and expand <strong>Network adapters</strong>.</li>
  <li>Look for dimmed or orphaned entries like <code>TAP-Windows Adapter V9</code>, <code>Wintun Userspace Tunnel</code>, or <code>WAN Miniport</code> errors. Right-click any third-party leftover tunnel adapter and choose <strong>Uninstall device</strong>.</li>
  <li>In PowerShell, inspect bound protocols on your physical Wi-Fi adapter to ensure no broken third-party packet filter is attached:</li>
</ol>
<pre><code>Get-NetAdapterBinding -Name "Wi-Fi" | Format-Table DisplayName, ComponentID, Enabled -AutoSize</code></pre>
<p>If an unknown VPN filter or legacy NDIS bridge appears as <code>Enabled = True</code>, temporarily disable that specific binding with <code>Disable-NetAdapterBinding -Name "Wi-Fi" -ComponentID "&lt;id&gt;"</code> (never disable <code>ms_tcpip</code> or <code>ms_tcpip6</code> unless testing IPv6 isolation below). For VPN users who only want banking or LAN printers routed outside the tunnel, our <a href="/how-to/how-to-configure-split-tunneling-vpn-windows-android-local-lan">VPN split tunneling configuration guide</a> shows how to avoid aggressive global kill switches.</p>

<h2>Step 4: Resolve DNS-over-HTTPS (DoH) Fallbacks, DNS Suffixes &amp; ISP Blocks</h2>
<p>Windows 11 natively supports Encrypted DNS (<a href="/tech/how-dns-works-change-dns-faster-internet-privacy">how DNS and public resolvers work</a>), but misconfigured DoH settings are a major hidden cause of <em>Wi-Fi Connected, No Internet</em>—especially on hotel, airport, campus, or ISP-filtered networks that intercept port 53/443 or rewrite local hostnames.</p>
<ol>
  <li>Press <strong>Win + I</strong> to open <strong>Settings &rarr; Network &amp; internet &rarr; Wi-Fi &rarr; [Your Network Name] properties</strong>.</li>
  <li>Scroll to <strong>DNS server assignment</strong> and click <strong>Edit</strong>.</li>
  <li>If you set manual servers like <code>1.1.1.1</code> and chose <strong>Encrypted only (DNS over HTTPS)</strong> without automatic fallback, any network blocking DoH endpoints will kill all domain lookups immediately. Switch <strong>DNS over HTTPS</strong> to <strong>On (automatic template)</strong> with fallback enabled, or temporarily revert to <strong>Automatic (DHCP)</strong> to pass captive portals first.</li>
</ol>
<p>To check live DNS resolution and verify whether your ISP is hijacking or dropping queries, test both standard UDP/53 and local resolver state in PowerShell (see also our guide on <a href="/how-to/how-to-stop-isp-dns-hijacking-throttling-encrypted-dns-windows-router">stopping ISP DNS hijacking and throttling</a>):</p>
<pre><code>Get-DnsClientServerAddress -InterfaceAlias "Wi-Fi"
Resolve-DnsName -Name example.com -Type A
Resolve-DnsName -Name example.com -Type A -Server 1.1.1.1</code></pre>
<p>If <code>Resolve-DnsName</code> against <code>1.1.1.1</code> works while the default resolver fails, configure clean dual resolvers (Cloudflare <code>1.1.1.1</code> / <code>1.0.0.1</code> or Quad9 <code>9.9.9.9</code>) in PowerShell and clear any stale corporate DNS search suffixes:</p>
<pre><code>Set-DnsClientServerAddress -InterfaceAlias "Wi-Fi" -ServerAddresses ("1.1.1.1","1.0.0.1")
Set-DnsClient -InterfaceAlias "Wi-Fi" -ConnectionSpecificSuffix ""</code></pre>

<h2>Step 5: Triage IPv4 vs. IPv6 Dual-Stack Conflicts &amp; Gateway MTU</h2>
<p>A surprisingly common Windows 11 failure mode happens on dual-stack ISP gateways: the router assigns a working IPv4 address <em>and</em> hands out an IPv6 prefix via SLAAC/DHCPv6, yet upstream IPv6 transit is broken or drops packets over 1280 bytes. Because Windows 11 prioritizes IPv6 addresses when both A and AAAA records exist, browsers hang for 20+ seconds and Windows flags the connection as having no internet.</p>
<p>Test whether IPv6 is the culprit directly in PowerShell:</p>
<pre><code>Test-NetConnection -ComputerName one.one.one.one -Port 443
ping -4 -n 3 google.com
ping -6 -n 3 google.com</code></pre>
<p>If <code>ping -4</code> returns crisp 15 ms replies while <code>ping -6</code> drops 100% of packets, test disabling IPv6 temporarily on the Wi-Fi interface (rather than deleting the protocol globally, which breaks some Microsoft Store and Xbox services):</p>
<pre><code>Disable-NetAdapterBinding -Name "Wi-Fi" -ComponentID "ms_tcpip6"
ipconfig /flushdns</code></pre>
<p>If internet access snaps back instantaneously, keep IPv6 disabled on that adapter or log into your router to fix IPv6 WAN settings (for example, changing IPv6 mode from Pass-Through to Native DHCPv6-PD, or disabling broken IPv6 on legacy ISP modems). If you also experience packet drops only on one Windows laptop while other devices hit full speed, review our <a href="/how-to/how-to-fix-slow-wifi-one-device-only-mtu-power-saving-driver">single-device Wi-Fi MTU, driver, and power-saving troubleshooting guide</a>—and check <a href="/how-to/how-to-fix-strict-nat-double-nat-router-cgnat-gaming-port-forwarding">Double NAT and CGNAT diagnostics</a> if games or peer-to-peer apps stall behind nested routers.</p>

<h2>Step 6: Fix False-Positive Globe Icons Caused by Windows NCSI Probes</h2>
<p>Sometimes browsers load every website normally, yet Windows 11 still displays the <em>No Internet access</em> globe icon—causing Microsoft Office 365, OneDrive, Spotify, and Windows Update to refuse syncing because they query Windows' Network Connectivity Status Indicator (NCSI) API rather than testing sockets themselves.</p>
<p>Windows 11 determines internet status by performing two active probes: a DNS query for <code>dns.msftncsi.com</code> (expecting <code>131.107.255.255</code>) and an HTTP GET to <code>http://www.msftconnecttest.com/connecttest.txt</code> (expecting the exact string <code>Microsoft Connect Test</code>). If an ad-blocking DNS sinkhole, corporate proxy, or corrupt registry policy blocks those domains, Windows falsely marks a healthy connection as offline.</p>
<pre><code>Invoke-RestMethod -Uri "http://www.msftconnecttest.com/connecttest.txt"
Resolve-DnsName dns.msftncsi.com</code></pre>
<p>If both succeed in PowerShell yet the tray icon stays a globe, verify that active probing was not disabled in the registry (<code>EnableActiveProbing</code> must be <code>1</code>):</p>
<pre><code>Get-ItemProperty -Path "HKLM:\SYSTEM\CurrentControlSet\Services\NlaSvc\Parameters\Internet" -Name EnableActiveProbing</code></pre>
<p>If <code>EnableActiveProbing</code> is set to <code>0</code> (often altered by aggressive privacy scripts), restore it to <code>1</code> and restart NLA:</p>
<pre><code>Set-ItemProperty -Path "HKLM:\SYSTEM\CurrentControlSet\Services\NlaSvc\Parameters\Internet" -Name EnableActiveProbing -Value 1
Restart-Service NlaSvc -Force</code></pre>

<h2>Windows 11 Wi-Fi No Internet Diagnostic Matrix</h2>
<table>
  <thead>
    <tr>
      <th>Observed Symptom</th>
      <th>Root Network Layer</th>
      <th>Primary Diagnostic Check</th>
      <th>Verified Fix</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>IP is <code>169.254.x.x</code>, blank gateway</strong></td>
      <td>Layer 2/3 DHCP Handshake</td>
      <td><code>ipconfig /all</code> &amp; <code>Get-Service Dhcp</code></td>
      <td>Restart <code>Dhcp</code>, run <code>ipconfig /release</code> &amp; <code>/renew</code>, disable Random MAC</td>
    </tr>
    <tr>
      <td><strong><code>ping 1.1.1.1</code> gives General failure</strong></td>
      <td>Winsock LSP / WFP Filter</td>
      <td><code>Get-NetAdapterBinding -Name "Wi-Fi"</code></td>
      <td>Run <code>netsh winsock reset</code> + <code>netsh int ip reset</code>, remove orphan VPN adapter</td>
    </tr>
    <tr>
      <td><strong><code>ping 1.1.1.1</code> works, sites fail</strong></td>
      <td>DNS / Encrypted DoH</td>
      <td><code>Resolve-DnsName example.com</code></td>
      <td>Set DNS to <code>1.1.1.1</code>, enable DoH fallback or clear WinHTTP proxy</td>
    </tr>
    <tr>
      <td><strong><code>ping -4</code> works, <code>ping -6</code> drops</strong></td>
      <td>Broken IPv6 Dual-Stack</td>
      <td><code>ping -4</code> vs <code>ping -6</code></td>
      <td><code>Disable-NetAdapterBinding -Name "Wi-Fi" -ComponentID "ms_tcpip6"</code></td>
    </tr>
    <tr>
      <td><strong>Web works, taskbar shows globe</strong></td>
      <td>NCSI Connectivity Probe</td>
      <td><code>msftconnecttest.com/connecttest.txt</code></td>
      <td>Whitelist NCSI probe in DNS blocker &amp; set <code>EnableActiveProbing = 1</code></td>
    </tr>
  </tbody>
</table>
""",
    },
    {
        "id": 613,
        "slug": "how-to-fix-windows-11-bluetooth-missing-toggle-disappeared-device-manager",
        "title": "How to Fix Windows 11 Bluetooth Missing Toggle & Disappeared Device Manager Radio (2026)",
        "metaTitle": "Fix Windows 11 Bluetooth Missing Toggle & Disappeared Radio (2026)",
        "metaDescription": "Restore a missing Bluetooth toggle in Windows 11. Fix hidden Device Manager radios, bthserv errors, USB Root Hub power-off, and Intel or MediaTek drivers.",
        "metaKeywords": "windows 11 bluetooth missing toggle, bluetooth disappeared from device manager, bthserv bluetooth support service, bluetooth usb root hub power drain, intel wireless bluetooth driver fix, mediatek mt7921 bluetooth missing, code 43 bluetooth windows 11",
        "excerpt": "When the Bluetooth toggle vanishes from Windows 11 Quick Settings and disappears completely from Device Manager, your M.2 CNVi/PCIe wireless card's internal USB Bluetooth controller has crashed, lost power during Modern Standby, or been dropped by a buggy driver update. Simple restarts often fail because Windows Fast Startup keeps the USB Root Hub latched in an error state. This step-by-step troubleshooting guide covers exposing hidden devices in Device Manager, resetting Bluetooth Support Service (bthserv), executing a true EC capacitor cold power drain, disabling USB Selective Suspend, and clean-reinstalling Intel, MediaTek, or Realtek Bluetooth drivers.",
        "description": "A disappeared Bluetooth toggle in Windows 11 is rarely a dead antenna—nearly all desktop and laptop Wi-Fi/Bluetooth combo cards wire Bluetooth over an internal motherboard USB 2.0 bus that stalls during S0 Modern Standby or Windows updates. Even when Device Manager hides the Bluetooth category entirely, the radio usually remains visible under Show hidden devices or triggers a Code 43 Unknown USB Device error. Follow this hardware-accurate recovery sequence covering bthserv service dependencies, a complete AC/battery cold power-off drain to reset the EC and PCIe/USB hub, Selective Suspend tweaks, and clean Intel/MediaTek driver rollbacks.",
        "publishedAt": "2026-12-08T07:10:00.000Z",
        "updatedAt": "2026-12-08T07:10:00.000Z",
        "category": {"name": "How-To", "slug": "how-to"},
        "tags": ["Windows 11", "Bluetooth", "Device Manager", "Hardware", "Drivers"],
        "author": {"name": "Aditya Yogi", "slug": "aditya-yogi"},
        "altImage": "Diagnostic architecture showing Windows 11 missing Bluetooth radio recovery across hidden Device Manager inspection, cold EC power drain, bthserv service, and USB Root Hub fixes",
        "svg_badge": "WINDOWS 11 HARDWARE",
        "svg_title_1": "Missing Bluetooth Toggle Fix",
        "svg_title_2": "Recover Vanished Radio Hardware",
        "svg_sub_1": "Unstick wedged internal USB Bluetooth controllers, bthserv crashes,",
        "svg_sub_2": "Modern Standby power-off bugs, and Intel/MediaTek driver conflicts.",
        "svg_cards": [
            {
                "title": "Hidden Radio Check",
                "sub": "Expose Ghost Devices",
                "b1": "Show hidden Device Manager",
                "b2": "Spot USB Code 43 / Code 45",
                "b3": "Verify BIOS WLAN/BT switch",
            },
            {
                "title": "EC Cold Drain",
                "sub": "Bypass Fast Startup",
                "b1": "Hold Shift + Shut down",
                "b2": "30-sec power button drain",
                "b3": "Resets wedged USB Root Hub",
            },
            {
                "title": "Services & Drivers",
                "sub": "bthserv + Clean INF",
                "b1": "Restart bthserv & BTAGService",
                "b2": "Disable USB Selective Suspend",
                "b3": "Clean Intel/MediaTek install",
            },
        ],
        "diagram_title": "Windows 11 Vanished Bluetooth Radio Recovery Sequence",
        "diagram_subtitle": "EC/USB cold reset and driver recovery when Bluetooth disappears from Quick Settings",
        "diagram_takeaway": "Ordinary Reboot skips EC power cycling—always perform a full AC-unplugged cold drain first.",
        "diagram_steps": [
            {
                "title": "1. Hidden Audit",
                "line1": "Check Show hidden devices",
                "line2": "Inspect USB Code 43 errors",
                "metric": "Enumerate Ghost Radio",
            },
            {
                "title": "2. Cold Drain",
                "line1": "Unplug AC + Shift Shutdown",
                "line2": "Hold power button 30 sec",
                "metric": "Reset Internal USB Bus",
            },
            {
                "title": "3. Service Fix",
                "line1": "Set bthserv to Automatic",
                "line2": "Disable USB Hub power off",
                "metric": "Prevent Standby Drop",
            },
            {
                "title": "4. Driver Clean",
                "line1": "Uninstall oem*.inf driver",
                "line2": "Install Intel/MTK package",
                "metric": "Toggle Restored",
            },
        ],
        "faq": [
            {
                "title": "Why did Bluetooth disappear from Device Manager completely on Windows 11?",
                "description": "On almost every laptop and desktop motherboard, Wi-Fi runs over PCIe while Bluetooth on the exact same M.2 card runs over an internal USB 2.0 header. If a sleep transition, power surge, or buggy firmware drops power to that internal USB hub, Windows unloads the Bluetooth radio completely and may either hide it under View > Show hidden devices or list it under Universal Serial Bus controllers as Unknown USB Device (Device Descriptor Request Failed).",
            },
            {
                "title": "Why does restarting Windows 11 not bring back a missing Bluetooth toggle?",
                "description": "Standard Windows Shutdown uses Fast Startup (hiberboot), leaving motherboard Embedded Controller (EC) rails and USB standby power energized. Even a normal Restart preserves standby voltage on many modern laptops. Only a full Shift + Shut down followed by unplugging the charger and holding the physical power button for 30 seconds discharges motherboard capacitors enough to hard-reset the Bluetooth controller.",
            },
            {
                "title": "Should Bluetooth Support Service (bthserv) be Manual or Automatic?",
                "description": "Windows sets bthserv to Manual (Trigger Start) by default, which occasionally fails to wake when a wireless adapter re-enumerates late during boot. Switching bthserv startup type to Automatic ensures the Bluetooth protocol stack stays ready even if the hardware initializes slightly behind schedule.",
            },
            {
                "title": "How do I stop MediaTek MT7921 or Intel AX200/AX211 Bluetooth from vanishing after sleep?",
                "description": "After restoring the radio via cold power drain and updating both the BIOS and vendor Bluetooth driver package, open Device Manager > Universal Serial Bus controllers, open Properties on every USB Root Hub (USB 3.0) and Generic USB Hub, and uncheck Allow the computer to turn off this device to save power under Power Management. Also install the latest chipset/WLAN+BT driver pair from Intel or your laptop OEM.",
            },
        ],
        "html": r"""
<p>Few Windows 11 hardware glitches are as abrupt as opening Quick Settings to pair headphones and discovering that the <strong>Bluetooth toggle is completely gone</strong>—followed by opening Device Manager and finding no Bluetooth category at all. Because modern M.2 wireless cards (Intel AX200/AX211/BE200, MediaTek MT7921/MT7922, Realtek 8852BE) run Wi-Fi over PCIe lanes while routing Bluetooth over an internal <strong>USB 2.0 data pair</strong>, Wi-Fi often keeps working normally even when the Bluetooth silicon locks up. Standard restarts frequently fail because Fast Startup keeps motherboard standby rails powered. This guide covers exposing hidden Device Manager entries, executing an Embedded Controller cold drain, fixing <code>bthserv</code>, disabling USB Root Hub power-off, and purging broken drivers.</p>

<figure class="my-6"><img src="/posts/how-to-fix-windows-11-bluetooth-missing-toggle-disappeared-device-manager-diagram.svg" alt="Four-stage Windows 11 missing Bluetooth toggle recovery sequence covering hidden Device Manager audit, EC cold capacitor drain, bthserv and USB Root Hub power fixes, and clean Intel or MediaTek driver reinstall" width="1200" height="460" /><figcaption>Hardware-to-driver triage pipeline for recovering vanished Windows 11 Bluetooth radios wired over internal M.2 USB buses.</figcaption></figure>

<h2>Step 1: Expose Hidden Radios &amp; USB Errors in Device Manager</h2>
<p>Before assuming hardware failure, verify whether Windows 11 still knows the Bluetooth radio exists in a disconnected (Code 45) or faulted USB state.</p>
<ol>
  <li>Right-click Start and open <strong>Device Manager</strong> (<code>devmgmt.msc</code>).</li>
  <li>Click <strong>View &rarr; Show hidden devices</strong> on the top menu bar.</li>
  <li>Check whether a dimmed <strong>Bluetooth</strong> tree appears with grayed-out adapters like <em>Intel(R) Wireless Bluetooth(R)</em> or <em>MediaTek Bluetooth Adapter</em>. Double-click it and read the <strong>Device status</strong> box (commonly <em>Code 45: Currently, this hardware device is not connected to the computer</em>).</li>
  <li>Next, expand <strong>Universal Serial Bus controllers</strong> and look for a yellow exclamation icon labeled <strong>Unknown USB Device (Device Descriptor Request Failed)</strong> or <strong>Port Reset Failed (Code 43)</strong>. When the internal M.2 USB line glitches, your Bluetooth chip shows up right there instead of under Bluetooth—follow our dedicated <a href="/how-to/how-to-fix-windows-usb-device-descriptor-request-failed-error">Unknown USB Device Descriptor Request Failed recovery guide</a> if Code 43 persists.</li>
</ol>
<p>You can also query PnP hardware state directly in an elevated PowerShell window:</p>
<pre><code>Get-PnpDevice -Class Bluetooth | Format-Table Status, Class, FriendlyName, InstanceId -AutoSize
Get-PnpDevice | Where-Object { $_.Problem -ne 0 } | Format-Table Status, Class, FriendlyName, Problem -AutoSize</code></pre>
<p>If <code>Get-PnpDevice -Class Bluetooth</code> returns nothing or shows <code>Unknown</code> status alongside a USB error code, skip straight to the cold power drain below—no software driver tweak will wake a USB microcontroller whose firmware has latched up.</p>

<h2>Step 2: Execute a True EC &amp; USB Capacitor Cold Power Drain (The #1 Fix)</h2>
<p>On Windows 11 laptops and desktops, clicking <strong>Shut down</strong> normally invokes <strong>Fast Startup</strong> (kernel hibernation), leaving the Embedded Controller (EC) and USB +5V standby rails energized. Even clicking <em>Restart</em> keeps standby capacitance charged on the M.2 slot, which means a crashed MediaTek MT7921 or Intel Bluetooth firmware state survives across reboots.</p>
<div class="callout"><strong>Do Not Skip the Unplug Step:</strong> A cold EC power reset requires cutting <em>all</em> external power—AC adapter, USB-C hubs, and desktop PSU switch—for at least 30 to 60 seconds so the M.2 3.3V and USB rails drop cleanly to zero volts.</div>
<ol>
  <li>Save your work, hold down the <strong>Shift</strong> key, and click <strong>Start &rarr; Power &rarr; Shut down</strong> (holding Shift forces a full shutdown bypassing Fast Startup).</li>
  <li><strong>Laptops:</strong> Unplug the AC power charger, any USB-C docks, and external monitors. Press and hold the physical <strong>Power button for 30 full seconds</strong> (even if lights blink briefly and shut off). Leave the laptop untouched for 60 seconds, then power it on.</li>
  <li><strong>Desktops:</strong> Flip the rear power supply (PSU) rocker switch to <strong>O (Off)</strong> or unplug the wall cord, hold the case power button for 20 seconds to drain motherboard capacitors, flip the PSU back on, and boot.</li>
</ol>
<p>If your motherboard or laptop still fails to enumerate Bluetooth immediately after boot, enter UEFI/BIOS (usually <strong>F2</strong>, <strong>F10</strong>, or <strong>Delete</strong> during startup) and check <strong>Integrated Peripherals / Onboard Devices / Wireless</strong> to verify Bluetooth wasn't disabled by an OEM hotkey or BIOS update. On Lenovo ThinkPads, Dell Latitudes, and ASUS laptops, toggling Bluetooth <strong>Off &rarr; Save &rarr; On</strong> inside BIOS often re-initializes the hardware pin cleanly.</p>

<h2>Step 3: Fix Bluetooth Support Service (bthserv) &amp; Related Daemons</h2>
<p>Sometimes the physical radio is healthy in Device Manager, yet the Settings Bluetooth toggle is missing, grayed out, or immediately snaps back off because Windows' user-mode Bluetooth stack crashed or was disabled by a Windows Update or system optimizer script.</p>
<p>Verify and repair the four core Bluetooth services in an elevated PowerShell prompt:</p>
<pre><code>$btServices = @("bthserv", "BTAGService", "BluetoothUserService*", "DeviceAssociationService")
Get-Service -Name $btServices | Format-Table Name, Status, StartType -AutoSize</code></pre>
<p>Set <code>bthserv</code> (Bluetooth Support Service) and <code>BTAGService</code> (Bluetooth Audio Gateway Service) to Automatic startup and force-start them:</p>
<pre><code>Set-Service -Name bthserv -StartupType Automatic
Set-Service -Name BTAGService -StartupType Automatic
Start-Service -Name bthserv
Start-Service -Name BTAGService</code></pre>
<p>Also confirm that <strong>Bluetooth</strong> isn't suppressed by a leftover Airplane Mode radio policy or Group Policy toggle:</p>
<pre><code>Get-ItemProperty -Path "HKLM:\SYSTEM\CurrentControlSet\Services\BTHPORT\Parameters\Radio Management" -ErrorAction SilentlyContinue</code></pre>
<p>If <code>DisableBluetooth</code> or similar Radio Management flags exist and equal <code>1</code>, or if Settings &rarr; Bluetooth &amp; devices still omits the toggle while <code>bthserv</code> is running, run the built-in Windows component integrity check (<code>sfc /scannow</code>) to repair corrupted <code>bthprops.cpl</code> or <code>BluetoothApis.dll</code> binaries.</p>

<h2>Step 4: Stop USB Root Hub &amp; Modern Standby Power-Off Drops</h2>
<p>If your Bluetooth toggle disappears specifically after waking from sleep or unplugging the charger, Windows 11's aggressive <a href="/how-to/how-to-stop-windows-11-sleep-battery-drain-modern-standby-s0">S0 Modern Standby</a> and USB Selective Suspend policies are cutting power to the internal USB controller without waiting for the Bluetooth chip to wake back up.</p>
<ol>
  <li>Open <strong>Device Manager</strong> (<code>devmgmt.msc</code>) and expand <strong>Universal Serial Bus controllers</strong>.</li>
  <li>Right-click every <strong>USB Root Hub (USB 3.0)</strong> and <strong>Generic USB Hub</strong> &rarr; <strong>Properties</strong> &rarr; <strong>Power Management</strong> tab.</li>
  <li>Uncheck <strong>Allow the computer to turn off this device to save power</strong> and click <strong>OK</strong>.</li>
  <li>Expand <strong>Bluetooth</strong> in Device Manager, open <strong>Properties &rarr; Power Management</strong> on your primary radio (e.g., <em>Intel(R) Wireless Bluetooth(R)</em>), and uncheck <strong>Allow the computer to turn off this device to save power</strong> there as well.</li>
</ol>
<p>Disable USB Selective Suspend in your active Windows power plan via PowerShell/CMD so Windows stops parking the internal Bluetooth USB port during idle periods:</p>
<pre><code>powercfg /SETACVALUEINDEX SCHEME_CURRENT 2a737441-1930-4402-8d77-b2bebba308a3 48e6b7a6-50f5-4782-a5d4-53bb8f07e226 0
powercfg /SETDCVALUEINDEX SCHEME_CURRENT 2a737441-1930-4402-8d77-b2bebba308a3 48e6b7a6-50f5-4782-a5d4-53bb8f07e226 0
powercfg /SETACTIVE SCHEME_CURRENT</code></pre>
<p>For recurring Bluetooth audio stutter or audio-sync issues after waking the radio, check our companion guides on <a href="/how-to/how-to-fix-audio-video-sync-delay-bluetooth-tv-soundbar-lip-sync">fixing Bluetooth audio-video lip-sync delay</a>, <a href="/how-to/how-to-fix-no-sound-audio-device-missing-windows-11-realtek-drivers">repairing missing Windows 11 audio devices</a>, and <a href="/tech/bluetooth-le-audio-isochronous-channels-bis-cis-latency-explained">Bluetooth LE Audio CIS/BIS latency architecture</a>.</p>

<h2>Step 5: Cleanly Purge &amp; Reinstall Intel, MediaTek, or Realtek Drivers</h2>
<p>Windows Update frequently pushes generic OEM Bluetooth drivers that clash with existing Wi-Fi combo firmware (a notorious issue on MediaTek MT7921/MT7922 and older Intel AX201/AX211 CNVi modules, where mismatched Wi-Fi and Bluetooth driver generations cause one interface to drop the other).</p>
<ol>
  <li>First, download the latest official <strong>Bluetooth AND Wi-Fi driver pair</strong> from Intel Driver &amp; Support Assistant (for Intel cards) or your laptop/motherboard manufacturer's support page—keep the installer saved locally before uninstalling anything.</li>
  <li>Disconnect from Wi-Fi or Ethernet temporarily so Windows Update does not immediately reinstall the broken driver from cache.</li>
  <li>Open <strong>Device Manager</strong> (with <strong>Show hidden devices</strong> checked), right-click your Bluetooth radio &rarr; <strong>Uninstall device</strong>, and check <strong>Attempt to remove the driver for this device</strong>.</li>
  <li>Verify no leftover broken third-party <code>oem*.inf</code> Bluetooth package remains in the Windows Driver Store using an elevated Terminal:</li>
</ol>
<pre><code>pnputil /enum-drivers | Select-String -Context 2,4 "Bluetooth"</code></pre>
<p>Note the <code>Published Name</code> (for example, <code>oem42.inf</code>) belonging to the faulty vendor driver, remove it cleanly, reboot, and then run your fresh vendor installer:</p>
<pre><code>pnputil /delete-driver oem42.inf /uninstall /force</code></pre>
<p>On desktop PCs with motherboard-integrated Wi-Fi/Bluetooth (such as ASUS, MSI, or Gigabyte B650/Z790 boards), also make sure the external rear SMA/Q-Connector Wi-Fi antenna is screwed in—because Bluetooth uses that exact same external antenna lead, and an unattached cable cuts Bluetooth range to less than 30 cm.</p>

<h2>Step 6: Disable Fast Startup &amp; Audit Event Viewer BTHUSB Logs</h2>
<p>If your Bluetooth radio recovers after a cold drain only to vanish again every third boot, Windows 11 <strong>Fast Startup</strong> is almost certainly saving a half-initialized USB descriptor table into <code>hiberfil.sys</code>. Disabling Fast Startup forces Windows to perform a clean kernel hardware enumeration on every shutdown without noticeably slowing modern NVMe boot times:</p>
<pre><code>Set-ItemProperty -Path "HKLM:\SYSTEM\CurrentControlSet\Control\Session Manager\Power" -Name "HiberbootEnabled" -Type DWord -Value 0</code></pre>
<p>You can also confirm whether the Windows kernel is actively logging Bluetooth firmware resets or USB port disconnects before the radio disappears by querying Event Viewer's <code>System</code> log for <code>BTHUSB</code> and <code>BTHPORT</code> provider events:</p>
<pre><code>Get-WinEvent -FilterHashtable @{
  LogName='System';
  ProviderName=@('BTHUSB','BTHPORT')
} -MaxEvents 20 | Format-Table TimeCreated, Id, LevelDisplayName, Message -Wrap</code></pre>
<ul>
  <li><strong>Event ID 17 / 34 (<code>BTHUSB</code>):</strong> <em>The local Bluetooth adapter has failed in an undetermined manner</em> or <em>Windows cannot store Bluetooth authentication codes (link keys) on the local adapter</em>. This confirms firmware instability inside the combo card—update your laptop BIOS/EC firmware and install the latest chipset/WLAN+BT driver pair from the OEM rather than generic Windows Update packages.</li>
  <li><strong>Repeated Disconnects Only on Battery:</strong> Open <strong>Control Panel &rarr; Power Options &rarr; Change plan settings &rarr; Change advanced power settings &rarr; Wireless Adapter Settings &rarr; Power Saving Mode</strong> and change <strong>On battery</strong> from <em>Maximum Power Saving</em> to <strong>Low Power Saving</strong> or <strong>Maximum Performance</strong> (if missing in Modern Standby, use the <code>powercfg</code> USB Selective Suspend command in Step 4).</li>
  <li><strong>Do Not Abuse Network Reset:</strong> Avoid clicking <em>Settings &rarr; Network &amp; internet &rarr; Advanced network settings &rarr; Network reset</em> as a first resort for Bluetooth—it wipes all saved Wi-Fi passphrases, virtual adapters, and WireGuard/OpenVPN interfaces while rarely resetting the internal M.2 USB Bluetooth controller itself.</li>
</ul>

<h2>Windows 11 Missing Bluetooth Recovery Matrix</h2>
<table>
  <thead>
    <tr>
      <th>Device Manager State</th>
      <th>Probable Hardware/OS Cause</th>
      <th>Primary Fix</th>
      <th>Prevention Measure</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Bluetooth category completely absent</strong></td>
      <td>Latched internal M.2 USB 2.0 bus / EC rail</td>
      <td>Shift+Shutdown, unplug AC, 30s power drain</td>
      <td>Disable Fast Startup &amp; update motherboard BIOS</td>
    </tr>
    <tr>
      <td><strong>Unknown USB Device (Code 43)</strong></td>
      <td>USB descriptor timeout on combo card</td>
      <td>Cold power drain + uninstall ghost USB device</td>
      <td>Uncheck USB Root Hub power-off setting</td>
    </tr>
    <tr>
      <td><strong>Grayed out radio (Code 45)</strong></td>
      <td>Radio dropped after S0 sleep transition</td>
      <td>Cold drain + uncheck BT Power Management</td>
      <td>Disable USB Selective Suspend via <code>powercfg</code></td>
    </tr>
    <tr>
      <td><strong>Radio healthy, Settings toggle missing</strong></td>
      <td>Stopped <code>bthserv</code> or corrupt shell/policy</td>
      <td>Set <code>bthserv</code> to Automatic &amp; run <code>sfc /scannow</code></td>
      <td>Avoid aggressive registry debloat scripts</td>
    </tr>
    <tr>
      <td><strong>Yellow bang after Windows Update</strong></td>
      <td>Mismatched Wi-Fi/BT combo driver INF</td>
      <td><code>pnputil /delete-driver</code> + OEM BT/Wi-Fi pair</td>
      <td>Keep Intel/MediaTek Wi-Fi &amp; BT versions matched</td>
    </tr>
  </tbody>
</table>
""",
    },
    {
        "id": 614,
        "slug": "how-to-disable-windows-11-recall-copilot-telemetry-onedrive-sync-safely",
        "title": "How to Safely Disable Windows 11 Recall, Copilot, Telemetry & OneDrive Sync Without Breaking Updates (2026)",
        "metaTitle": "Safely Disable Windows 11 Recall, Copilot, OneDrive & Telemetry",
        "metaDescription": "Stop OneDrive Desktop backup hijack and disable Windows 11 Recall, Copilot, Start Bing search, and telemetry safely via gpedit without breaking Updates.",
        "metaKeywords": "disable windows 11 recall safely, disable copilot windows 11 gpedit, stop onedrive desktop backup hijack, disable bing search start menu windows 11, windows 11 telemetry diagnostic data off, disable windows ai recall powershell, windows 11 privacy without breaking updates",
        "excerpt": "Windows 11 aggressively pushes OneDrive Known Folder Move backups that hijack Desktop and Documents paths, enables Bing web search inside Start, integrates Copilot hooks, and introduces Windows Recall AI screen snapshots on Copilot+ PCs. Using reckless third-party debloat scripts that gut core Windows packages often breaks Windows Update, Microsoft Store, and cumulative feature servicing. This guide walks through surgical, Microsoft-supported steps: rescuing local Desktop/Documents folders before unlinking OneDrive, disabling Recall via DISM and Group Policy, removing Bing Start search via Registry, locking Copilot policies, and reducing diagnostic telemetry safely without damaging system stability.",
        "description": "Turning off Windows 11 privacy intrusions does not require running risky scripts that break Windows Update, Defender, or BitLocker. When OneDrive silently hijacks your Desktop and Documents folders, Bing clogs local Start menu searches, or Recall and Copilot policies activate across updates, clean native controls via Group Policy (gpedit.msc), DISM optional-feature toggles, and targeted Registry keys keep servicing intact. Follow this safe step-by-step teardown covering local folder restoration prior to unlinking OneDrive, disabling Recall snapshots cleanly, silencing Copilot and Start web search, and setting Diagnostic Data to minimum required levels without breaking updates.",
        "publishedAt": "2026-12-08T07:00:00.000Z",
        "updatedAt": "2026-12-08T07:00:00.000Z",
        "category": {"name": "How-To", "slug": "how-to"},
        "tags": ["Windows 11", "Privacy", "OneDrive", "Copilot", "Telemetry"],
        "author": {"name": "Deepak Singh", "slug": "deepak-singh"},
        "altImage": "Architecture diagram showing safe Windows 11 hardening across OneDrive folder rescue, Recall DISM/policy removal, Copilot and Bing Start disabling, and update-safe telemetry controls",
        "svg_badge": "WINDOWS 11 PRIVACY",
        "svg_title_1": "Disable Recall, Copilot & OneDrive",
        "svg_title_2": "Without Breaking Windows Updates",
        "svg_sub_1": "Rescue Desktop/Documents paths before unlinking OneDrive, turn off",
        "svg_sub_2": "Recall & Bing Start search via native policies, and keep servicing safe.",
        "svg_cards": [
            {
                "title": "OneDrive Unhijack",
                "sub": "Keep Local Files Safe",
                "b1": "Disable Folder Backup first",
                "b2": "Move files off Cloud path",
                "b3": "Then Unlink & Policy block",
            },
            {
                "title": "Recall & Copilot",
                "sub": "Supported Policy Off",
                "b1": "DISM Disable-Feature Recall",
                "b2": "DisableAIDataAnalysis = 1",
                "b3": "TurnOffWindowsCopilot = 1",
            },
            {
                "title": "Start & Telemetry",
                "sub": "Update-Safe Hardening",
                "b1": "DisableSearchBoxSuggestions",
                "b2": "AllowTelemetry = 0 or 1",
                "b3": "Never gut wuauserv/Store",
            },
        ],
        "diagram_title": "Update-Safe Windows 11 Privacy & Bloat Reduction Workflow",
        "diagram_subtitle": "Reversing OneDrive folder hijack and blocking Recall, Copilot, and Bing via native OS policies",
        "diagram_takeaway": "Turn off OneDrive Folder Backup BEFORE unlinking—otherwise Desktop files disappear locally.",
        "diagram_steps": [
            {
                "title": "1. OneDrive Rescue",
                "line1": "Stop Backup Desktop/Docs",
                "line2": "Verify C:\\Users\\You paths",
                "metric": "Zero Missing Files",
            },
            {
                "title": "2. Recall & Copilot",
                "line1": "DISM /Disable-Feature Recall",
                "line2": "Set TurnOffWindowsCopilot",
                "metric": "No Snapshots / Sidebar",
            },
            {
                "title": "3. Bing Start Fix",
                "line1": "Set DisableSearchBoxSugg.",
                "line2": "Disable Cloud/Ads flags",
                "metric": "Instant Local Search",
            },
            {
                "title": "4. Safe Telemetry",
                "line1": "Keep Required Data only",
                "line2": "Preserve Windows Update",
                "metric": "Clean Cumulative Updates",
            },
        ],
        "faq": [
            {
                "title": "Why did all my Desktop files disappear after I uninstalled OneDrive?",
                "description": "Windows 11 enables OneDrive Known Folder Move (Backup), which quietly changes your Desktop, Documents, and Pictures shell paths from C:\\Users\\<Name>\\Desktop to C:\\Users\\<Name>\\OneDrive\\Desktop. If you unlink or uninstall OneDrive first, those files stay trapped inside the OneDrive folder or cloud-only placeholders. Always open OneDrive Settings > Sync and backup > Manage backup, toggle all folders Off, download everything locally, and verify standard C:\\Users\\<Name> paths before unlinking.",
            },
            {
                "title": "How do I completely disable Windows Recall on Windows 11 24H2 and newer?",
                "description": "Microsoft provides two supported removal layers on Windows 11 24H2+: an Optional Feature toggle (dism /online /Disable-Feature /FeatureName:Recall) and Group Policy / Registry keys (DisableAIDataAnalysis = 1 under HKLM\\SOFTWARE\\Policies\\Microsoft\\Windows\\WindowsAI). Using DISM plus the WindowsAI policy removes Recall snapshot capture without breaking Windows Update servicing.",
            },
            {
                "title": "Does disabling telemetry break Windows Update or Microsoft Defender signatures?",
                "description": "Not if you use standard policy settings. Setting AllowTelemetry to 1 (Required/Basic) on Home/Pro—or 0 (Security) on Enterprise/Education—keeps Windows Update, driver updates, and Microsoft Defender security intelligence working normally. Breaks only occur when third-party scripts delete svchost tasks, corrupt WaaSMedicSvc, or block update CDNs in the hosts file.",
            },
            {
                "title": "Can I apply Group Policy privacy settings on Windows 11 Home where gpedit.msc is missing?",
                "description": "Yes. Every gpedit.msc setting writes directly to the Windows Registry under HKLM\\SOFTWARE\\Policies\\ or HKCU\\Software\\Policies\\. On Windows 11 Home, applying the exact Registry keys via PowerShell (New-ItemProperty / Set-ItemProperty) produces the identical enforced policy behavior.",
            },
        ],
        "html": r"""
<p>Out of the box, Windows 11 prioritizes cloud lock-in over user control: <strong>OneDrive Known Folder Move</strong> silently redirects your Desktop and Documents paths into cloud sync folders, Start Menu keystrokes phone home to <strong>Bing web search</strong>, <strong>Copilot</strong> hooks embed across the taskbar and Edge, and Copilot+ PCs introduce <strong>Windows Recall</strong> screen snapshots. However, running aggressive one-click debloaters that rip out Appx frameworks or break update services frequently causes failed cumulative updates (<a href="/how-to/how-to-fix-windows-update-stuck-downloading-error-0x80070002-0x800f081f">like Windows Update errors 0x80070002 and 0x800f081f</a>). Here is how to surgically reverse OneDrive folder hijacking, disable Recall, silence Copilot and Start Bing search, and cap telemetry using official Microsoft Group Policy, DISM, and Registry controls.</p>

<figure class="my-6"><img src="/posts/how-to-disable-windows-11-recall-copilot-telemetry-onedrive-sync-safely-diagram.svg" alt="Four-stage update-safe Windows 11 privacy guide covering OneDrive local folder rescue, DISM and WindowsAI Recall removal, Start Menu Bing disabling, and safe telemetry policies" width="1200" height="460" /><figcaption>Recommended sequence to reclaim local Windows 11 folders and remove AI/cloud telemetry while keeping cumulative updates and Defender intact.</figcaption></figure>

<h2>Step 1: Rescue Desktop &amp; Documents Before Unlinking OneDrive</h2>
<p>The single biggest mistake Windows 11 users make is uninstalling OneDrive immediately. During setup, Windows enables <em>Back up folders on this PC</em>, which changes your real filesystem paths from <code>C:\Users\&lt;User&gt;\Desktop</code> to <code>C:\Users\&lt;User&gt;\OneDrive\Desktop</code> and leaves cloud-only stub files behind. If you nuke OneDrive prematurely, your Desktop goes blank and apps break.</p>
<div class="callout"><strong>Mandatory Order of Operations:</strong> Always disable folder backup inside OneDrive <em>first</em>, wait for Files On-Demand to download locally, move any remaining files out of <code>C:\Users\&lt;User&gt;\OneDrive</code>, and only then unlink or block OneDrive.</div>
<ol>
  <li>Click the <strong>OneDrive cloud icon</strong> in the taskbar system tray &rarr; click the <strong>Gear icon &rarr; Settings</strong>.</li>
  <li>Select <strong>Sync and backup</strong> &rarr; click <strong>Manage backup</strong>.</li>
  <li>Toggle <strong>Desktop</strong>, <strong>Documents</strong>, and <strong>Pictures</strong> to <strong>Off</strong> and confirm <em>Stop backup</em>.</li>
  <li>Go to <strong>Account &rarr; Unlink this PC</strong>, or if you want local copies of cloud files first, open <code>%UserProfile%\OneDrive</code> in File Explorer, right-click your folders, click <strong>Always keep on this device</strong>, wait for green checkmarks, and move your data cleanly back into <code>%UserProfile%\Desktop</code> and <code>%UserProfile%\Documents</code>.</li>
  <li>Verify in PowerShell that your Windows shell folders now point to local disk paths rather than OneDrive:</li>
</ol>
<pre><code>Get-ItemProperty "HKCU:\Software\Microsoft\Windows\CurrentVersion\Explorer\User Shell Folders" |
  Select-Object Desktop, Personal, "My Pictures"</code></pre>
<p>Once <code>Desktop</code> reads <code>%USERPROFILE%\Desktop</code> and <code>Personal</code> reads <code>%USERPROFILE%\Documents</code>, you can safely unlink OneDrive, disable it at startup, or uninstall it via <strong>Settings &rarr; Apps &rarr; Installed apps</strong>. To prevent Windows updates from re-enabling OneDrive setup prompts, block it via Policy (works on both Home and Pro via Registry):</p>
<pre><code>New-Item -Path "HKLM:\SOFTWARE\Policies\Microsoft\Windows\OneDrive" -Force | Out-Null
Set-ItemProperty -Path "HKLM:\SOFTWARE\Policies\Microsoft\Windows\OneDrive" -Name "DisableFileSyncNGSC" -Type DWord -Value 1</code></pre>
<p>For genuinely private file syncing without Microsoft cloud lock-in, consider pairing local <a href="/how-to/how-to-follow-3-2-1-encrypted-backup-strategy-for-family-photos-docs">3-2-1 encrypted backups</a> with open-source tools like <a href="/apps/best-open-source-cloud-sync-apps-android-syncthing-nextcloud">Syncthing or self-hosted Nextcloud</a>.</p>

<h2>Step 2: Disable Windows Recall Snapshots via DISM &amp; Group Policy</h2>
<p>On Windows 11 24H2 and newer builds (particularly Copilot+ NPU systems), Microsoft ships <strong>Windows Recall</strong> as a removable Windows feature backed by an enterprise policy switch. Simply turning off snapshots in Settings UI can leave the underlying feature staged; removing it via <code>DISM</code> plus locking the <code>WindowsAI</code> policy key ensures Recall cannot capture screenshots or re-enable silently after cumulative updates.</p>
<p>Run this in an elevated <strong>Terminal (Admin)</strong> window to check whether Recall is enabled and remove it cleanly:</p>
<pre><code>dism /online /Get-FeatureInfo /FeatureName:Recall
dism /online /Disable-Feature /FeatureName:Recall</code></pre>
<p>Next, apply Microsoft's official Group Policy registry enforcement (equivalent to <strong>gpedit.msc &rarr; Computer Configuration &rarr; Administrative Templates &rarr; Windows Components &rarr; Windows AI &rarr; Turn off saving snapshots for Windows</strong>):</p>
<pre><code>New-Item -Path "HKLM:\SOFTWARE\Policies\Microsoft\Windows\WindowsAI" -Force | Out-Null
Set-ItemProperty -Path "HKLM:\SOFTWARE\Policies\Microsoft\Windows\WindowsAI" -Name "DisableAIDataAnalysis" -Type DWord -Value 1
Set-ItemProperty -Path "HKLM:\SOFTWARE\Policies\Microsoft\Windows\WindowsAI" -Name "AllowRecallEnablement" -Type DWord -Value 0</code></pre>
<p>Reboot when prompted by DISM. Removing Recall via <code>Disable-Feature</code> uses Microsoft's Servicing Stack directly, so future Patch Tuesday cumulative updates respect the disabled feature state without throwing <code>CBS</code> corruption errors.</p>

<h2>Step 3: Turn Off Windows Copilot, Recall-Adjacent AI &amp; Edge Sidebar Hooks</h2>
<p>Because Microsoft transitioned Copilot from an integrated shell pane to a Microsoft Store PWA/Edge-backed app on newer Windows 11 builds, blocking it cleanly requires both uninstalling the Store package (if present) and setting the <code>WindowsCopilot</code> policy key so it cannot launch or reserve taskbar telemetry.</p>
<ol>
  <li>Open <strong>Settings &rarr; Apps &rarr; Installed apps</strong>, search for <strong>Copilot</strong>, click the three dots, and click <strong>Uninstall</strong> (or remove it via PowerShell: <code>Get-AppxPackage *Microsoft.Copilot* | Remove-AppxPackage</code>).</li>
  <li>Enforce the Windows Copilot disable policy via Registry (matching <strong>gpedit.msc &rarr; User Configuration &rarr; Administrative Templates &rarr; Windows Components &rarr; Windows Copilot &rarr; Turn off Windows Copilot</strong>):</li>
</ol>
<pre><code>New-Item -Path "HKCU:\Software\Policies\Microsoft\Windows\WindowsCopilot" -Force | Out-Null
Set-ItemProperty -Path "HKCU:\Software\Policies\Microsoft\Windows\WindowsCopilot" -Name "TurnOffWindowsCopilot" -Type DWord -Value 1

New-Item -Path "HKLM:\SOFTWARE\Policies\Microsoft\Windows\WindowsCopilot" -Force | Out-Null
Set-ItemProperty -Path "HKLM:\SOFTWARE\Policies\Microsoft\Windows\WindowsCopilot" -Name "TurnOffWindowsCopilot" -Type DWord -Value 1</code></pre>
<p>If you use Microsoft Edge occasionally and want to prevent its right-hand Copilot toolbar and shopping telemetry from running in the background, enforce Edge's official policy keys too:</p>
<pre><code>New-Item -Path "HKLM:\SOFTWARE\Policies\Microsoft\Edge" -Force | Out-Null
Set-ItemProperty -Path "HKLM:\SOFTWARE\Policies\Microsoft\Edge" -Name "HubsSidebarEnabled" -Type DWord -Value 0
Set-ItemProperty -Path "HKLM:\SOFTWARE\Policies\Microsoft\Edge" -Name "ShowMicrosoftRewards" -Type DWord -Value 0</code></pre>

<h2>Step 4: Kill Bing Web Search &amp; Cloud Results in the Start Menu</h2>
<p>By default, typing <code>calc</code> or <code>devices</code> into the Windows 11 Start menu sends partial keystrokes over HTTPS to Bing, slowing down local app launches and injecting web snippets. Disabling <code>DisableSearchBoxSuggestions</code> turns Start search into a fast, strictly local index query without touching the Windows Search service itself.</p>
<pre><code>New-Item -Path "HKCU:\Software\Policies\Microsoft\Windows\Explorer" -Force | Out-Null
Set-ItemProperty -Path "HKCU:\Software\Policies\Microsoft\Windows\Explorer" -Name "DisableSearchBoxSuggestions" -Type DWord -Value 1

New-Item -Path "HKLM:\SOFTWARE\Policies\Microsoft\Windows\Windows Search" -Force | Out-Null
Set-ItemProperty -Path "HKLM:\SOFTWARE\Policies\Microsoft\Windows\Windows Search" -Name "ConnectedSearchUseWeb" -Type DWord -Value 0
Set-ItemProperty -Path "HKLM:\SOFTWARE\Policies\Microsoft\Windows\Windows Search" -Name "AllowCloudSearch" -Type DWord -Value 0</code></pre>
<p>Restart <code>explorer.exe</code> (or sign out and back in) for the Start Menu search box to drop Bing web cards immediately.</p>

<h2>Step 5: Reduce Telemetry &amp; Start Ads Without Breaking Windows Update</h2>
<p>Many viral privacy scripts break Windows 11 by deleting <code>DiagTrack</code> dependencies, disabling <code>USOsvc</code>/<code>wuauserv</code>, or using harsh firewall blocks that stall Store licenses and Defender cloud lookups. Instead, configure Microsoft's supported telemetry and CloudContent policies, and turn off in-OS advertising IDs cleanly:</p>
<pre><code># Cap Diagnostic Data to Required/Security level (1 = Required on Pro/Home; 0 = Security on Enterprise)
New-Item -Path "HKLM:\SOFTWARE\Policies\Microsoft\Windows\DataCollection" -Force | Out-Null
Set-ItemProperty -Path "HKLM:\SOFTWARE\Policies\Microsoft\Windows\DataCollection" -Name "AllowTelemetry" -Type DWord -Value 1

# Stop "Suggested" Start Menu apps, lock screen tips &amp; consumer silent app installs
New-Item -Path "HKLM:\SOFTWARE\Policies\Microsoft\Windows\CloudContent" -Force | Out-Null
Set-ItemProperty -Path "HKLM:\SOFTWARE\Policies\Microsoft\Windows\CloudContent" -Name "DisableWindowsConsumerFeatures" -Type DWord -Value 1
Set-ItemProperty -Path "HKLM:\SOFTWARE\Policies\Microsoft\Windows\CloudContent" -Name "DisableSoftLanding" -Type DWord -Value 1

# Disable Advertising ID &amp; Tailored Experiences for current user
New-Item -Path "HKCU:\Software\Microsoft\Windows\CurrentVersion\AdvertisingInfo" -Force | Out-Null
Set-ItemProperty -Path "HKCU:\Software\Microsoft\Windows\CurrentVersion\AdvertisingInfo" -Name "Enabled" -Type DWord -Value 0
New-Item -Path "HKCU:\Software\Microsoft\Windows\CurrentVersion\Privacy" -Force | Out-Null
Set-ItemProperty -Path "HKCU:\Software\Microsoft\Windows\CurrentVersion\Privacy" -Name "TailoredExperiencesWithDiagnosticDataEnabled" -Type DWord -Value 0</code></pre>
<p>You can also turn off <strong>Send optional diagnostic data</strong> and <strong>Tailored experiences</strong> under <strong>Settings &rarr; Privacy &amp; security &rarr; Diagnostics &amp; feedback</strong>, and disable Widgets on the taskbar (<strong>Settings &rarr; Personalization &rarr; Taskbar &rarr; Widgets = Off</strong>) to stop the MSN news feed process (<code>Widgets.exe</code> / WebView2) from consuming background RAM. If you want an audited GUI utility to inspect remaining startup tasks or safely remove preinstalled consumer apps like Solitaire or Clipchamp, check our comparisons of <a href="/apps/best-windows-debloater-uninstaller-apps-bcuninstaller-revo-chris-titus">safe Windows 11 uninstaller and WinUtil tools</a> and <a href="/apps/best-free-windows-startup-service-inspector-apps-autoruns-process-explorer">Sysinternals Autoruns and Process Explorer</a>.</p>

<h2>Step 6: Verify Enforced Policies via gpresult &amp; Keep Updates Intact</h2>
<p>If you run <strong>Windows 11 Pro, Enterprise, or Education</strong>, you can also review every policy key above inside the visual Local Group Policy Editor (<code>gpedit.msc</code>) under:</p>
<ul>
  <li><strong>OneDrive:</strong> <em>Computer Configuration &rarr; Administrative Templates &rarr; Windows Components &rarr; OneDrive &rarr; Prevent the usage of OneDrive for file storage</em> (<strong>Enabled</strong>).</li>
  <li><strong>Windows Recall:</strong> <em>Computer Configuration &rarr; Administrative Templates &rarr; Windows Components &rarr; Windows AI &rarr; Turn off saving snapshots for Windows</em> (<strong>Enabled</strong>).</li>
  <li><strong>Copilot:</strong> <em>User Configuration &rarr; Administrative Templates &rarr; Windows Components &rarr; Windows Copilot &rarr; Turn off Windows Copilot</em> (<strong>Enabled</strong>).</li>
  <li><strong>Start Search &amp; Telemetry:</strong> <em>Computer Configuration &rarr; Administrative Templates &rarr; Windows Components &rarr; Data Collection and Preview Builds &rarr; Allow Diagnostic Data</em> (<strong>Enabled &rarr; Diagnostic data off / Required</strong>).</li>
</ul>
<p>After applying the Registry keys or Group Policy toggles and rebooting, verify that Windows Update, Servicing Stack, and policy enforcement all look clean with two read-only checks:</p>
<pre><code># 1. Confirm Windows Update and BITS services remain untouched and healthy
Get-Service wuauserv, UsoSvc, bits, WaaSMedicSvc | Format-Table Name, Status, StartType -AutoSize

# 2. Confirm active policy values applied cleanly under HKLM\SOFTWARE\Policies
Get-ItemProperty "HKLM:\SOFTWARE\Policies\Microsoft\Windows\WindowsAI" -ErrorAction SilentlyContinue
Get-ItemProperty "HKLM:\SOFTWARE\Policies\Microsoft\Windows\DataCollection" -ErrorAction SilentlyContinue</code></pre>
<p>Note one important Windows Update nuance: major annual feature updates (such as upgrading from 23H2 to 24H2 or 25H2) sometimes reset user-level preferences like Widgets or Edge taskbar pins, while <code>HKLM\SOFTWARE\Policies\</code> keys persist across feature upgrades. Saving the PowerShell policy commands above as a simple <code>.ps1</code> checklist lets you re-verify compliance in five seconds after any major build upgrade—and if you ever want Recall, OneDrive, or Copilot back for work, simply delete the corresponding policy value or run <code>dism /online /Enable-Feature /FeatureName:Recall</code>.</p>

<p>Finally, if you administer a family or shared PC with multiple Windows accounts, remember that <code>HKLM:\SOFTWARE\Policies\</code> settings apply globally to every sign-in, whereas <code>HKCU:\</code> keys (such as <code>DisableSearchBoxSuggestions</code> and <code>AdvertisingInfo</code>) apply per user profile. To enforce Bing-free Start menus for every user simultaneously, check <strong>Computer Configuration &rarr; Administrative Templates &rarr; Windows Components &rarr; Search &rarr; Do not allow web search</strong> in <code>gpedit.msc</code>, or apply <code>ConnectedSearchUseWeb=0</code> under <code>HKLM</code> as shown in Step 4, and verify scheduled OneDrive auto-update tasks are disabled cleanly in Task Scheduler rather than deleting system binaries.</p>

<h2>Safe Windows 11 Hardening vs. Update-Breaking Tweaks</h2>
<table>
  <thead>
    <tr>
      <th>Target Feature</th>
      <th>Safe Native Method (Recommended)</th>
      <th>Risky Method to Avoid</th>
      <th>Update &amp; Stability Impact</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>OneDrive Backup</strong></td>
      <td>Stop Known Folder backup in UI, verify local paths, set <code>DisableFileSyncNGSC=1</code></td>
      <td>Force-deleting OneDrive before unlinking folders</td>
      <td>Safe method prevents missing Desktop/Documents files</td>
    </tr>
    <tr>
      <td><strong>Windows Recall</strong></td>
      <td><code>dism /Disable-Feature /FeatureName:Recall</code> + <code>DisableAIDataAnalysis=1</code></td>
      <td>Manually deleting <code>SystemApps</code> or System32 files</td>
      <td>Safe method passes <code>sfc /scannow</code> &amp; cumulative updates</td>
    </tr>
    <tr>
      <td><strong>Copilot &amp; Edge AI</strong></td>
      <td>Uninstall Copilot app + <code>TurnOffWindowsCopilot=1</code></td>
      <td>Ripping out <code>MicrosoftEdgeWebView2</code> system-wide</td>
      <td>Preserves Widgets/Office/Installer WebView2 apps</td>
    </tr>
    <tr>
      <td><strong>Start Bing Search</strong></td>
      <td><code>DisableSearchBoxSuggestions=1</code> + <code>ConnectedSearchUseWeb=0</code></td>
      <td>Disabling <code>WSearch</code> or breaking <code>SearchHost.exe</code></td>
      <td>Keeps instant local app &amp; Settings search working</td>
    </tr>
    <tr>
      <td><strong>Telemetry</strong></td>
      <td><code>AllowTelemetry=1</code> + <code>DisableWindowsConsumerFeatures=1</code></td>
      <td>Deleting <code>wuauserv</code>, <code>UsoSvc</code>, or Microsoft Update hosts</td>
      <td>Maintains Defender definitions &amp; security patches</td>
    </tr>
  </tbody>
</table>
""",
    },
    {
        "id": 615,
        "slug": "how-to-fix-windows-11-taskbar-start-menu-not-opening-shell-restart",
        "title": "How to Fix Windows 11 Start Menu, Frozen Taskbar & Search Not Typing (2026)",
        "metaTitle": "Fix Windows 11 Start Menu Not Opening, Frozen Taskbar & Search Bug",
        "metaDescription": "Fix frozen Windows 11 Start menu, dead taskbar, and Search not typing. Restart StartMenuExperienceHost, SearchHost, ctfmon.exe, IrisService, and Appx hosts.",
        "metaKeywords": "windows 11 start menu not opening, taskbar frozen windows 11, windows 11 search bar cant type, startmenuexperiencehost restart, searchhost exe fix, ctfmon exe missing windows 11, irisservice spotlight crash fix",
        "excerpt": "When clicking the Windows 11 Start button does nothing, the taskbar freezes on hover, or you cannot type inside Search, the Windows shell's UWP/XAML experience hosts have deadlocked—not the entire kernel. Frequent triggers include a crashed StartMenuExperienceHost.exe or SearchHost.exe process, a stopped ctfmon.exe text-input framework blocking keyboard focus in Modern apps, a corrupted IrisService Windows Spotlight registry cache, or broken Microsoft.Windows.ShellExperienceHost Appx registrations after an update. Learn how to open Task Manager via Ctrl+Shift+Esc, restart shell hosts, restore ctfmon.exe typing, purge IrisService crash loops, re-register Appx shell packages, and verify system files with DISM/SFC.",
        "description": "An unresponsive Windows 11 taskbar, dead Start button, or search box that ignores keyboard input rarely demands a full Windows reinstall. Windows 11 decouples its desktop shell into separate user-mode hosts—explorer.exe, StartMenuExperienceHost.exe, SearchHost.exe, ShellExperienceHost.exe, and ctfmon.exe—so a single wedged JSON cache, broken Spotlight IrisService payload, conflicting third-party taskbar mod, stopped text-input task, or corrupt Appx manifest can freeze Start while Alt+Tab apps keep running normally. Follow this deterministic repair guide using Ctrl+Shift+Esc shell restarts, ctfmon.exe input restoration, IrisService cache cleanup, PowerShell Get-AppxPackage re-registration, Event Viewer crash inspection, and non-destructive DISM/SFC system file repair.",
        "publishedAt": "2026-12-08T06:50:00.000Z",
        "updatedAt": "2026-12-08T06:50:00.000Z",
        "category": {"name": "How-To", "slug": "how-to"},
        "tags": ["Windows 11", "Start Menu", "Taskbar", "PowerShell", "Troubleshooting"],
        "author": {"name": "Aditya Yogi", "slug": "aditya-yogi"},
        "altImage": "Diagnostic architecture showing Windows 11 Start Menu and Taskbar recovery across shell host restarts, ctfmon.exe text input restoration, IrisService cache reset, and Appx re-registration",
        "svg_badge": "WINDOWS 11 SHELL FIX",
        "svg_title_1": "Frozen Start Menu & Taskbar",
        "svg_title_2": "Shell Hosts, ctfmon & Appx Fix",
        "svg_sub_1": "Unfreeze StartMenuExperienceHost, SearchHost, and keyboard typing",
        "svg_sub_2": "in Windows 11 Search using IrisService cleanup and Appx repair.",
        "svg_cards": [
            {
                "title": "Shell Host Reset",
                "sub": "Ctrl + Shift + Esc",
                "b1": "Restart Windows Explorer",
                "b2": "Kill StartMenuExperienceHost",
                "b3": "Reset SearchHost.exe",
            },
            {
                "title": "Fix Search Typing",
                "sub": "ctfmon + IrisService",
                "b1": "Run System32\\ctfmon.exe",
                "b2": "Delete IrisService reg key",
                "b3": "Verify TextInputManagement",
            },
            {
                "title": "Appx & DISM Repair",
                "sub": "Rebuild Shell Manifests",
                "b1": "Get-AppxPackage Add-Appx",
                "b2": "DISM /RestoreHealth",
                "b3": "sfc /scannow verification",
            },
        ],
        "diagram_title": "Windows 11 Start Menu, Taskbar & Search Recovery Flow",
        "diagram_subtitle": "Escalating from shell host restarts to ctfmon input repair and Appx re-registration",
        "diagram_takeaway": "Use Ctrl+Shift+Esc -> Run new task to open Terminal even when Start and Taskbar freeze.",
        "diagram_steps": [
            {
                "title": "1. Open Terminal",
                "line1": "Press Ctrl + Shift + Esc",
                "line2": "File -> Run wt.exe / cmd",
                "metric": "Bypass Dead Start Menu",
            },
            {
                "title": "2. Kill Shell Hosts",
                "line1": "Stop explorer, SearchHost",
                "line2": "Kill StartMenuExperience",
                "metric": "Clear Hung XAML Host",
            },
            {
                "title": "3. Fix Typing/Cache",
                "line1": "Start ctfmon.exe service",
                "line2": "Purge IrisService key",
                "metric": "Restore Keyboard Input",
            },
            {
                "title": "4. Appx & Image",
                "line1": "Re-register Shell Appx",
                "line2": "Run DISM + SFC scan",
                "metric": "Permanent Shell Fix",
            },
        ],
        "faq": [
            {
                "title": "How do I open PowerShell or Command Prompt if the Windows 11 Start menu and taskbar are frozen?",
                "description": "Press Ctrl + Shift + Esc to launch Task Manager directly (or Ctrl + Alt + Del and choose Task Manager). Click Run new task at the top, type wt.exe (or powershell.exe), check Create this task with administrative privileges, and click OK.",
            },
            {
                "title": "Why can I type in Chrome and Notepad but not inside the Windows 11 Search bar?",
                "description": "Windows 11 UWP/XAML surfaces—including Search, Settings, and Start—rely on ctfmon.exe (CTF Loader) and the TextInputManagementService to route keyboard focus. If ctfmon.exe crashes or its Scheduled Task (TextServicesFramework\\MsCtfMonitor) is disabled, Win32 apps like Chrome still accept typing while Windows Search ignores every keystroke.",
            },
            {
                "title": "What is the IrisService crash that breaks the Windows 11 Start menu and taskbar?",
                "description": "IrisService manages dynamic Windows Spotlight and lock-screen/Start promotional payloads stored under HKCU\\Software\\Microsoft\\Windows\\CurrentVersion\\IrisService. After certain Windows 11 updates, a malformed cached payload inside that key causes ShellExperienceHost and Explorer to crash in a tight loop—making the taskbar vanish or freeze until the IrisService key is deleted and Explorer restarts.",
            },
            {
                "title": "Will re-registering Appx packages with Get-AppxPackage delete my personal files or apps?",
                "description": "No. Running Add-AppxPackage -Register on Microsoft.Windows.StartMenuExperienceHost or ShellExperienceHost only refreshes the XML application manifests for built-in Windows shell components. Your documents, desktop apps, and user data remain completely untouched.",
            },
        ],
        "html": r"""
<p>When clicking the Windows 11 Start button does nothing, the taskbar freezes or loses its system tray icons, or the Search bar opens but refuses to accept a single keystroke, the desktop shell has deadlocked—even while games, browsers, and background windows keep running smoothly. Because Windows 11 splits its UI across isolated XAML hosts (<code>StartMenuExperienceHost.exe</code>, <code>SearchHost.exe</code>, <code>ShellExperienceHost.exe</code>, and <code>explorer.exe</code>) plus the <code>ctfmon.exe</code> text-input service, a single corrupted <code>IrisService</code> spotlight payload or broken Appx manifest can cripple the entire taskbar. Follow this step-by-step recovery guide to launch Terminal via Task Manager, restart frozen shell hosts, restore typing with <code>ctfmon.exe</code>, purge <code>IrisService</code> crashes, and re-register shell Appx packages cleanly.</p>

<figure class="my-6"><img src="/posts/how-to-fix-windows-11-taskbar-start-menu-not-opening-shell-restart-diagram.svg" alt="Four-stage Windows 11 frozen Start menu and taskbar repair flow showing Ctrl+Shift+Esc Terminal launch, shell process restart, ctfmon and IrisService cleanup, and Appx plus DISM repair" width="1200" height="460" /><figcaption>Escalation ladder for reviving a dead Windows 11 Start Menu, frozen taskbar, or non-typing Search box without wiping your OS.</figcaption></figure>

<h2>Step 1: Bypass the Dead Taskbar &amp; Restart Frozen Shell Hosts</h2>
<p>When Start and Win+R refuse to respond, use Windows' low-level interrupt shortcut to open an administrative shell first.</p>
<ol>
  <li>Press <strong>Ctrl + Shift + Esc</strong> to open <strong>Task Manager</strong> (if that fails, press <strong>Ctrl + Alt + Del</strong> and click <strong>Task Manager</strong>).</li>
  <li>Click <strong>Run new task</strong> at the top of Task Manager.</li>
  <li>Type <code>wt.exe</code> (or <code>powershell.exe</code>), check <strong>Create this task with administrative privileges</strong>, and press <strong>Enter</strong>.</li>
</ol>
<p>Now cleanly terminate and respawn the four Windows 11 shell processes in one PowerShell sweep:</p>
<pre><code>$shellProcs = @("StartMenuExperienceHost", "SearchHost", "ShellExperienceHost", "Widgets")
Get-Process -Name $shellProcs -ErrorAction SilentlyContinue | Stop-Process -Force
Stop-Process -Name explorer -Force
Start-Process explorer.exe</code></pre>
<p>Wait five seconds for the taskbar to redraw and test clicking Start and pressing <strong>Win + S</strong>. If the menu opens smoothly, the freeze was a one-off XAML thread deadlock. If Start still ignores clicks, Search stays blank, or the taskbar flashes and crashes repeatedly, continue to Step 2 immediately.</p>

<h2>Step 2: Fix Search &amp; Start Not Typing (Restore ctfmon.exe &amp; Text Input)</h2>
<p>A classic Windows 11 quirk is being able to type normally inside Chrome, Word, or Command Prompt while the Windows Search bar, Settings search box, and Start menu ignore every keystroke. That happens because Classic Win32 apps handle keyboard input directly, whereas Modern UWP/XAML surfaces depend on <strong>CTF Loader (<code>ctfmon.exe</code>)</strong> and the <code>MsCtfMonitor</code> scheduled task.</p>
<ol>
  <li>Check whether <code>ctfmon.exe</code> is actively running and whether its scheduled trigger was disabled by a registry cleaner or debloat script:</li>
</ol>
<pre><code>Get-Process ctfmon -ErrorAction SilentlyContinue
Get-ScheduledTask -TaskPath "\Microsoft\Windows\TextServicesFramework\" | Format-Table TaskName, State</code></pre>
<ol start="2">
  <li>If <code>ctfmon</code> is absent or <code>MsCtfMonitor</code> shows <em>Disabled</em>, re-enable the task, launch <code>ctfmon.exe</code> immediately, and also ensure it starts at every login:</li>
</ol>
<pre><code>Enable-ScheduledTask -TaskPath "\Microsoft\Windows\TextServicesFramework\" -TaskName "MsCtfMonitor"
Start-Process "C:\Windows\System32\ctfmon.exe"
Set-ItemProperty -Path "HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Run" -Name "ctfmon" -Value "C:\Windows\System32\ctfmon.exe"</code></pre>
<p>Restart <code>SearchHost.exe</code> right afterward (<code>Stop-Process -Name SearchHost -Force</code>) and test typing into Windows Search. Also verify the <code>Touch Keyboard and Handwriting Panel Service</code> (<code>TabletInputService</code> / <code>TextInputManagementService</code>) has not been disabled—leave it on Manual/Automatic so Modern XAML focus handoffs succeed.</p>

<h2>Step 3: Purge Corrupted IrisService &amp; Search Local Cache</h2>
<p>Microsoft delivers dynamic Spotlight highlights, Start recommendations, and taskbar badge updates through an internal cloud payload stored under the <code>IrisService</code> registry key. Several Windows 11 cumulative updates have triggered a well-documented bug where malformed <code>IrisService</code> data causes <code>ShellExperienceHost</code> and <code>explorer.exe</code> to crash continuously—leaving users with a blank, unresponsive taskbar.</p>
<div class="callout"><strong>Safe Cache Reset:</strong> Deleting the <code>IrisService</code> key does not remove any user files or settings; Windows simply regenerates a clean default state on the next Explorer launch.</div>
<pre><code># 1. Remove corrupted IrisService Spotlight/Start cache
Remove-Item -Path "HKCU:\Software\Microsoft\Windows\CurrentVersion\IrisService" -Recurse -Force -ErrorAction SilentlyContinue

# 2. Reset local SearchHost &amp; StartMenuExperienceHost package LocalState caches
Stop-Process -Name SearchHost, StartMenuExperienceHost, explorer -Force -ErrorAction SilentlyContinue
$searchCache = "$env:LOCALAPPDATA\Packages\MicrosoftWindows.Client.CBS_cw5n1h2txyewy\LocalCache"
if (Test-Path $searchCache) { Remove-Item "$searchCache\*" -Recurse -Force -ErrorAction SilentlyContinue }
Start-Process explorer.exe</code></pre>
<p>If your Start menu is sluggish specifically because Bing web suggestions or OneDrive cloud widgets are choking the shell on slow networks, follow our guide on <a href="/how-to/how-to-disable-windows-11-recall-copilot-telemetry-onedrive-sync-safely">disabling Start Bing search, Copilot, and OneDrive sync safely</a>. And if you prefer instant zero-latency local file launching even when Windows Search acts up, <a href="/apps/best-open-source-local-file-search-apps-everything-voidtools-fzf-ugrep">Everything by Voidtools</a> indexes entire NTFS drives in milliseconds without relying on XAML search hosts.</p>

<h2>Step 4: Re-Register Broken Shell Appx Packages in PowerShell</h2>
<p>If an interrupted feature update or user profile migration corrupted the XML registration of Windows 11's Start menu or Taskbar packages, Event Viewer (<strong>Applications and Services Logs &rarr; Microsoft &rarr; Windows &rarr; Shell-Core</strong> or <strong>Application</strong> log) will show AppModel-Runtime errors or Event ID 1000 faulting <code>StartMenuExperienceHost.exe</code>.</p>
<p>First, re-register just the targeted shell packages cleanly (much faster and safer than blindly blasting every Store app):</p>
<pre><code>$pkgs = @(
  "Microsoft.Windows.StartMenuExperienceHost",
  "Microsoft.Windows.ShellExperienceHost",
  "MicrosoftWindows.Client.CBS",
  "MicrosoftWindows.Client.Core"
)
foreach ($name in $pkgs) {
  Get-AppxPackage -AllUsers $name | ForEach-Object {
    Add-AppxPackage -DisableDevelopmentMode -Register "$($_.InstallLocation)\AppXManifest.xml" -ErrorAction SilentlyContinue
  }
}</code></pre>
<p>If errors persist across multiple built-in Windows apps (Settings, Calculator, Photos, Start), run the full Store &amp; SystemApp re-registration loop, then reboot:</p>
<pre><code>Get-AppxPackage -AllUsers | ForEach-Object {
  Add-AppxPackage -DisableDevelopmentMode -Register "$($_.InstallLocation)\AppXManifest.xml" -ErrorAction SilentlyContinue
}</code></pre>
<p>Note that benign red warnings stating <em>deployment failed because a higher version is installed</em> or <em>resources are in use</em> for unrelated running apps are normal—wait for the command to finish completely and reboot.</p>

<h2>Step 5: Check System Bottlenecks, Explorer Extensions &amp; DISM/SFC</h2>
<p>If your taskbar freezes for 10 to 30 seconds at a time and then recovers, the issue may not be StartMenuExperienceHost at all—Explorer itself may be stalling on a dead network share, a buggy third-party context-menu shell extension, <a href="/how-to/how-to-fix-windows-11-100-percent-disk-usage-nvme-sata-storahci">100% disk I/O latency</a>, or <a href="/how-to/how-to-fix-windows-11-high-ram-memory-leak-non-paged-pool">non-paged pool RAM exhaustion</a>.</p>
<ol>
  <li><strong>Repair Core Windows System Files:</strong> Run DISM and SFC in Terminal (Admin) to restore corrupted <code>twinui.pcshell.dll</code>, <code>ExplorerFrame.dll</code>, or Windows component store files (and keep <a href="/how-to/how-to-fix-windows-11-bsod-critical-process-died-dism-sfc-boot-repair">WinRE DISM/SFC repair commands</a> handy if boot issues ever appear):</li>
</ol>
<pre><code>DISM /Online /Cleanup-Image /RestoreHealth
sfc /scannow</code></pre>
<ol start="2">
  <li><strong>Test a Clean Local Profile:</strong> To distinguish a broken per-user registry hive (<code>NTUSER.DAT</code> / <code>UsrClass.dat</code>) from a system-wide OS fault, create a quick test local admin account and sign into it:</li>
</ol>
<pre><code>net user TestShellAdmin TempPass123! /add
net localgroup Administrators TestShellAdmin /add</code></pre>
<p>Sign into <code>TestShellAdmin</code>. If Start, Taskbar, and Search open instantaneously in the new account, your primary user profile's <code>%LOCALAPPDATA%\Microsoft\Windows\Caches</code> or <code>HKCU\Software\Microsoft\Windows\CurrentVersion\Explorer</code> hive is corrupted—and migrating your personal folders to a fresh profile resolves the issue permanently without touching installed programs.</p>

<h2>Step 6: Isolate Shell Mods, GPU Overlays &amp; Event ID 1000 Crashes</h2>
<p>If StartMenuExperienceHost or Explorer keeps crashing specifically after installing a Windows 11 cumulative update, inspect the exact faulting DLL inside Event Viewer before wiping your OS:</p>
<pre><code>Get-WinEvent -FilterHashtable @{
  LogName='Application';
  Id=1000
} -MaxEvents 15 | Where-Object {
  $_.Message -match "StartMenuExperienceHost|ShellExperienceHost|SearchHost|explorer.exe"
} | Format-List TimeCreated, Message</code></pre>
<p>Match the <em>Faulting module name</em> in that crash log to three frequent external culprits:</p>
<ul>
  <li><strong>ExplorerPatcher / StartAllBack / Windhawk Mods:</strong> Taskbar customization tools hook undocumented symbols inside <code>twinui.pcshell.dll</code> and <code>explorer.exe</code>. Every major Windows 11 24H2/25H2 update changes those offsets—if the mod has not been updated yet, boot into Safe Mode or open Task Manager (<strong>Ctrl + Shift + Esc</strong>), run <code>appwiz.cpl</code>, and uninstall or update the shell mod immediately.</li>
  <li><strong>Faulting <code>d3d11.dll</code> / <code>dxgi.dll</code> / GPU Overlays:</strong> Because Windows 11 renders Start and Widgets using hardware-accelerated XAML/DirectComposition, unstable third-party FPS overlays (RivaTuner Statistics Server, older Nahimic audio OSDs, or corrupted GPU shader caches) can crash <code>StartMenuExperienceHost.exe</code> silently on click. Cleanly reset DirectX shader caches via Disk Cleanup (<code>cleanmgr.exe</code>) and update Intel/AMD/NVIDIA display drivers.</li>
  <li><strong>Last-Resort Non-Destructive In-Place Repair:</strong> On Windows 11 24H2 and newer, if DISM and Appx registration cannot revive a broken shell, open <strong>Settings &rarr; System &rarr; Recovery &rarr; Fix problems using Windows Update &rarr; Reinstall now</strong> (or mount an official Windows 11 ISO and run <code>setup.exe</code> choosing <em>Keep personal files and apps</em>). It refreshes every system binary and Appx host cleanly in 20 minutes while preserving all user software.</li>
</ul>

<h3>Why Disconnected Network Drives &amp; Shell Extensions Freeze Taskbar Previews</h3>
<p>Another overlooked trigger for a frozen taskbar—where hovering over pinned icons stalls for 20 seconds or right-clicking the taskbar shows an endless spinning cursor—is synchronous I/O blocking inside <code>explorer.exe</code> itself rather than XAML crashes. Two everyday culprits cause this:</p>
<ol>
  <li><strong>Offline Mapped Network Drives or Cloud Placeholders:</strong> If you mapped a NAS SMB share (<code>Z:\</code>) that is currently powered down or unreachable over VPN, Windows Explorer repeatedly blocks UI threads trying to stat pinned shortcuts or Quick Access entries pointing to that share. Run <code>net use</code> in Terminal and disconnect stale unreachable mappings (<code>net use Z: /delete</code>), or clear Quick Access recent caches inside <strong>Folder Options &rarr; Clear File Explorer history</strong>.</li>
  <li><strong>Faulty Third-Party Context Menu Handlers:</strong> Legacy shell extensions from cloud drives, archive tools, or printer utilities inject DLLs directly into <code>explorer.exe</code>. If the taskbar freezes whenever you right-click an icon or desktop area, test disabling non-Microsoft context-menu handlers temporarily with NirSoft <strong>ShellExView</strong> (or check <code>HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Shell Extensions\Blocked</code>) and restart Explorer to verify instant responsiveness.</li>
</ol>
<p>Before finalizing repairs, also confirm that the Windows User Manager and Application Identity services remain healthy so Modern Start apps launch with proper AppContainer permissions:</p>
<pre><code>Get-Service StateRepository, AppXSvc, ClipSVC, TextInputManagementService -ErrorAction SilentlyContinue |
  Format-Table Name, Status, StartType -AutoSize</code></pre>
<p>If <code>StateRepository</code> is stopped or failing to start, Windows 11 cannot resolve any UWP/Start tile database queries—rebooting after running <code>DISM /RestoreHealth</code> normally restores <code>StateRepository</code> cleanly. If you recently ran third-party registry cleaners that altered <code>C:\Program Files\WindowsApps</code> or <code>HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Appx</code> permissions, an in-place Windows Update repair reinstall restores AppContainer ACLs safely without removing user software.</p>

<h2>Windows 11 Start, Taskbar &amp; Search Triage Table</h2>
<table>
  <thead>
    <tr>
      <th>Exact Symptom</th>
      <th>Faulting Component</th>
      <th>Primary Diagnostic Check</th>
      <th>Targeted Fix</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Start &amp; taskbar frozen after wake</strong></td>
      <td><code>StartMenuExperienceHost</code> / <code>explorer.exe</code></td>
      <td>Task Manager Details tab CPU/Suspended state</td>
      <td>Force-stop shell hosts &amp; restart <code>explorer.exe</code></td>
    </tr>
    <tr>
      <td><strong>Cannot type in Windows Search</strong></td>
      <td><code>ctfmon.exe</code> / <code>MsCtfMonitor</code></td>
      <td><code>Get-Process ctfmon</code> &amp; Task Scheduler</td>
      <td>Enable <code>MsCtfMonitor</code> &amp; launch <code>ctfmon.exe</code></td>
    </tr>
    <tr>
      <td><strong>Taskbar flashes/vanishes repeatedly</strong></td>
      <td>Corrupt <code>IrisService</code> Spotlight cache</td>
      <td>Event Viewer App Crash <code>ShellExperienceHost</code></td>
      <td>Delete <code>IrisService</code> HKCU key &amp; clear Search cache</td>
    </tr>
    <tr>
      <td><strong>Start dead across updates</strong></td>
      <td>Broken UWP shell Appx manifest</td>
      <td>AppModel-Runtime Event Viewer errors</td>
      <td><code>Add-AppxPackage -Register</code> on Shell Appx</td>
    </tr>
    <tr>
      <td><strong>Works on Test Account only</strong></td>
      <td>Corrupted per-user <code>UsrClass.dat</code> hive</td>
      <td>Clean local test user account check</td>
      <td>Migrate personal files to a clean Windows profile</td>
    </tr>
  </tbody>
</table>
""",
    },
    {
        "id": 616,
        "slug": "how-to-enable-secure-boot-tpm-2-windows-11-convert-mbr-to-gpt-no-data-loss",
        "title": "How to Convert MBR to GPT & Enable UEFI, Secure Boot & TPM 2.0 Without Data Loss (2026)",
        "metaTitle": "Convert MBR to GPT & Enable Secure Boot + TPM 2.0 (No Data Loss)",
        "metaDescription": "Convert legacy MBR disk to GPT without losing Windows 11 data, then enable UEFI, Secure Boot, and TPM 2.0. Covers BitLocker suspension and CSM off.",
        "metaKeywords": "convert mbr to gpt without data loss, mbr2gpt validate allowfullos, enable secure boot tpm 2.0 windows 11, disable csm bios windows 11, valorant vanguard secure boot tpm 2.0 fix, suspend bitlocker before mbr2gpt, legacy bios to uefi windows 11",
        "excerpt": "If Windows 11 upgrades, BitLocker, or Riot Valorant Vanguard (VAN9001/VAN9003) block you because your PC boots in Legacy BIOS/MBR mode instead of UEFI/GPT with Secure Boot and TPM 2.0, you do not need to wipe your SSD and reinstall Windows. Microsoft's built-in mbr2gpt.exe converts a live system disk from MBR to GPT in under 30 seconds without deleting files—provided you validate partition limits and suspend BitLocker first. This step-by-step guide walks through checking msinfo32 and disk partition layout, suspending BitLocker, running mbr2gpt /validate and /convert /allowFullOS, disabling CSM in BIOS, and verifying Secure Boot and fTPM/PTT 2.0.",
        "description": "Enabling UEFI Secure Boot and TPM 2.0 on an older Windows installation configured with Legacy BIOS and an MBR partition table often leaves PCs refusing to boot if you flip BIOS switches blindly. Switching from Legacy/CSM to pure UEFI requires converting the OS disk to GPT first—and Microsoft's native mbr2gpt.exe performs that conversion non-destructively in seconds when pre-checks pass. Learn how to audit msinfo32 BIOS Mode and partition counts, suspend BitLocker before touching partitions, run mbr2gpt /validate and /convert /allowFullOS safely, disable CSM and enable Secure Boot plus AMD fTPM or Intel PTT in firmware, and pass Windows 11 and Vanguard checks.",
        "publishedAt": "2026-12-08T06:40:00.000Z",
        "updatedAt": "2026-12-08T06:40:00.000Z",
        "category": {"name": "How-To", "slug": "how-to"},
        "tags": ["Windows 11", "UEFI", "Secure Boot", "TPM 2.0", "BIOS"],
        "author": {"name": "Aditya Yogi", "slug": "aditya-yogi"},
        "altImage": "Workflow diagram showing non-destructive MBR to GPT conversion with BitLocker suspension, mbr2gpt /allowFullOS execution, BIOS CSM disable, and Secure Boot plus TPM 2.0 activation",
        "svg_badge": "UEFI & SECURE BOOT",
        "svg_title_1": "MBR to GPT Without Data Loss",
        "svg_title_2": "Enable UEFI, Secure Boot & TPM 2.0",
        "svg_sub_1": "Suspend BitLocker, validate max-3-partition limits with mbr2gpt,",
        "svg_sub_2": "disable BIOS CSM, and activate Secure Boot & fTPM/PTT cleanly.",
        "svg_cards": [
            {
                "title": "Pre-Flight Safety",
                "sub": "BitLocker & Partitions",
                "b1": "Suspend BitLocker FIRST",
                "b2": "Verify <= 3 MBR partitions",
                "b3": "Check msinfo32 BIOS Mode",
            },
            {
                "title": "Live MBR2GPT",
                "sub": "Zero-Wipe Conversion",
                "b1": "mbr2gpt /validate /allowFullOS",
                "b2": "mbr2gpt /convert /allowFullOS",
                "b3": "Creates 100MB EFI ESP",
            },
            {
                "title": "BIOS & Verify",
                "sub": "CSM Off + Secure Boot",
                "b1": "Disable CSM -> UEFI Only",
                "b2": "Enable fTPM / Intel PTT",
                "b3": "Confirm tpm.msc & Vanguard",
            },
        ],
        "diagram_title": "Safe Legacy BIOS/MBR to UEFI/GPT + Secure Boot Conversion Flow",
        "diagram_subtitle": "Pre-checks, live mbr2gpt conversion, and BIOS firmware switches without unbootable loops",
        "diagram_takeaway": "Never disable CSM or turn on Secure Boot BEFORE converting to GPT—Windows will not boot.",
        "diagram_steps": [
            {
                "title": "1. Safety Audit",
                "line1": "Suspend BitLocker protection",
                "line2": "Check <= 3 MBR partitions",
                "metric": "Zero Lockout Risk",
            },
            {
                "title": "2. Run MBR2GPT",
                "line1": "mbr2gpt /validate /disk:0",
                "line2": "mbr2gpt /convert /allowFullOS",
                "metric": "Live GPT + EFI Created",
            },
            {
                "title": "3. BIOS Firmware",
                "line1": "Disable CSM -> UEFI Boot",
                "line2": "Enable Secure Boot + TPM",
                "metric": "UEFI Mode Active",
            },
            {
                "title": "4. Final Verify",
                "line1": "Check msinfo32 & tpm.msc",
                "line2": "Resume BitLocker if used",
                "metric": "Win11 & Vanguard Ready",
            },
        ],
        "faq": [
            {
                "title": "Why did my PC stop booting into Windows after I enabled Secure Boot and disabled CSM?",
                "description": "Disabling CSM (Compatibility Support Module) forces the motherboard into pure UEFI mode, which can only boot GPT-partitioned disks containing a FAT32 EFI System Partition (ESP). If your OS SSD is still formatted as MBR for Legacy BIOS, firmware cannot find a valid UEFI bootloader and drops straight back into BIOS setup. Re-enable CSM temporarily to boot Windows, convert the disk with mbr2gpt, and then disable CSM.",
            },
            {
                "title": "Will mbr2gpt /convert /allowFullOS erase any of my files or installed games?",
                "description": "No. Microsoft's mbr2gpt.exe updates the partition table metadata in place, shrinks the primary partition by roughly 100 MB if no EFI partition exists, writes the UEFI boot files via bcdboot, and preserves all NTFS files, apps, and user data. However, keeping a backup of critical files and suspending BitLocker beforehand is mandatory good practice.",
            },
            {
                "title": "Why does mbr2gpt validation fail with Cannot find OS partition or Disk layout validation failed?",
                "description": "mbr2gpt strictly requires at most 3 primary partitions on the MBR disk (so it has room to create the 4th GPT/EFI partition during conversion), no extended/logical partitions, and a supported Windows 10/11 OS volume on that exact disk. Delete any redundant fourth recovery partition or merge unallocated space, or verify you passed the correct /disk:N index.",
            },
            {
                "title": "How do I enable TPM 2.0 and Secure Boot for Valorant Vanguard VAN9001 or VAN9003?",
                "description": "After booting in UEFI mode on a GPT disk, open BIOS and enable TPM 2.0 (called AMD fTPM or Security Device Support on Ryzen boards, and Intel PTT / Platform Trust Technology on Intel boards). Then set Secure Boot to Enabled (if it says User Mode / Active without keys, click Restore Factory Keys / Install Default Secure Boot Keys first, then reboot and confirm Confirm-SecureBootUEFI returns True in PowerShell).",
            },
        ],
        "html": r"""
<p>Trying to install Windows 11 updates, enable Device Encryption, or launch Riot Valorant (only to hit <strong>VAN9001</strong> or <strong>VAN9003</strong>) often exposes an older PC configuration: your motherboard is booting in <strong>Legacy BIOS (CSM)</strong> mode from an <strong>MBR</strong> disk. Simply toggling Secure Boot on in BIOS will fail—or send your PC straight into an unbootable BIOS loop—because UEFI firmware cannot boot Windows from an MBR partition table. Fortunately, Microsoft's built-in <code>mbr2gpt.exe</code> converts a live Windows OS drive from MBR to GPT in under 30 seconds <strong>without erasing data</strong>. Here is the exact sequence: check <code>msinfo32</code>, suspend BitLocker first, run <code>mbr2gpt /validate</code> and <code>/convert /allowFullOS</code>, disable CSM in BIOS, and activate Secure Boot and TPM 2.0 cleanly.</p>

<figure class="my-6"><img src="/posts/how-to-enable-secure-boot-tpm-2-windows-11-convert-mbr-to-gpt-no-data-loss-diagram.svg" alt="Four-stage Windows 11 MBR to GPT conversion and Secure Boot workflow covering BitLocker suspension, mbr2gpt validation and conversion, BIOS CSM disable, and tpm.msc verification" width="1200" height="460" /><figcaption>Mandatory conversion order: prepare BitLocker and partition limits inside Windows before switching motherboard firmware from CSM to UEFI and Secure Boot.</figcaption></figure>

<h2>Step 1: Check Current BIOS Mode, Partition Style &amp; TPM Status</h2>
<p>Before changing anything in firmware, inspect your current boot architecture in an elevated PowerShell window (<strong>Win + X &rarr; Terminal (Admin)</strong>):</p>
<pre><code># 1. Check disk numbers and PartitionStyle (MBR vs GPT)
Get-Disk | Format-Table Number, FriendlyName, PartitionStyle, @{N="SizeGB";E={[math]::Round($_.Size/1GB,1)}}, IsSystem -AutoSize

# 2. Check current firmware mode (1 = Legacy BIOS, 2 = UEFI) &amp; Secure Boot state
$env:firmware_type
Confirm-SecureBootUEFI -ErrorAction SilentlyContinue

# 3. Check TPM 2.0 presence and readiness
Get-Tpm | Select-Object TpmPresent, TpmReady, TpmEnabled, TpmActivated</code></pre>
<p>You can also press <strong>Win + R</strong>, run <code>msinfo32</code>, and read three lines under <strong>System Summary</strong>: <em>BIOS Mode</em> (Legacy vs. UEFI), <em>Secure Boot State</em> (Unsupported, Off, or On), and <em>Device Encryption Support</em>.</p>
<ul>
  <li>If your OS disk already shows <strong>GPT</strong> and <em>BIOS Mode</em> shows <strong>UEFI</strong>, skip Steps 2 and 3 and jump straight to <strong>Step 4 (Enable Secure Boot &amp; TPM 2.0 in BIOS)</strong>.</li>
  <li>If your OS disk shows <strong>MBR</strong> and <em>BIOS Mode</em> shows <strong>Legacy</strong>, proceed carefully through Steps 2, 3, and 4 in strict order.</li>
</ul>

<h2>Step 2: Mandatory Safety Prep — Suspend BitLocker &amp; Audit Partition Limits</h2>
<p>Never run <code>mbr2gpt</code> or alter Secure Boot / TPM settings while BitLocker is actively sealing against legacy PCR measurements—doing so can trigger a 48-digit BitLocker recovery screen on the next reboot. Verify BitLocker status and suspend protection first (and check our guide on <a href="/how-to/how-to-decrypt-bitlocker-drive-recover-lost-recovery-key">recovering BitLocker 48-digit keys</a> if you haven't backed yours up):</p>
<pre><code>manage-bde -status
# If Protection Status is Protection On for C:, suspend it until after BIOS changes:
Suspend-BitLocker -MountPoint "C:" -RebootCount 0</code></pre>
<p>Next, check the strict technical prerequisites required for <code>mbr2gpt.exe</code> to succeed without touching Windows Recovery (WinRE):</p>
<ol>
  <li><strong>Maximum of 3 Primary Partitions:</strong> An MBR disk holds at most 4 partition slots, and <code>mbr2gpt</code> needs 1 free slot to carve out the new 100 MB FAT32 EFI System Partition (ESP). Run <code>Get-Partition -DiskNumber 0</code> (replace <code>0</code> with your OS disk number from Step 1) and verify there are <strong>3 or fewer partitions</strong> and <strong>zero extended/logical partitions</strong>.</li>
  <li><strong>No Dual-Boot GRUB Trap:</strong> If you dual-boot Ubuntu/Linux on the same physical MBR drive, converting to GPT changes disk UUIDs and replaces the MBR bootloader—read our guides on <a href="/how-to/how-to-dual-boot-ubuntu-linux-with-windows-11-bitlocker-secure-boot">dual-booting Ubuntu with BitLocker and Secure Boot</a> and <a href="/how-to/how-to-fix-grub-rescue-missing-bootloader-after-windows-update-dual-boot">recovering missing GRUB bootloaders</a> before converting.</li>
  <li><strong>Optional Clone Safety Net:</strong> On critical work machines, cloning your NVMe or SATA drive beforehand takes 10 minutes—see <a href="/how-to/how-to-clone-nvme-ssd-to-larger-drive-without-reinstalling-windows">how to clone a Windows SSD without reinstalling</a>.</li>
</ol>

<h2>Step 3: Validate &amp; Convert MBR to GPT Live Using MBR2GPT</h2>
<p><code>mbr2gpt.exe</code> sits natively in <code>C:\Windows\System32\</code>. Always run <code>/validate</code> before <code>/convert</code>; validation makes zero writes to the disk and catches layout blockers safely.</p>
<pre><code># Replace /disk:0 if your OS SSD has a different Disk Number in Get-Disk
mbr2gpt /validate /disk:0 /allowFullOS</code></pre>
<p>When you see <strong>MBR2GPT: Validation completed successfully</strong>, execute the live non-destructive conversion:</p>
<pre><code>mbr2gpt /convert /disk:0 /allowFullOS</code></pre>
<div class="callout"><strong>Troubleshooting Validation Errors:</strong> If validation reports <em>Disk layout validation failed for disk 0</em>, open Disk Management (<code>diskmgmt.msc</code>) and check if your disk already has 4 partitions (e.g., System Reserved + C: + Data + old Recovery). Back up and delete any empty/duplicate extra partition—or shrink an auxiliary partition—so only System Reserved, C:, and WinRE (3 total) remain, then re-run <code>mbr2gpt /validate /disk:0 /allowFullOS</code>. If <code>mbr2gpt</code> succeeds with a warning that <em>Failed to update ReAgent.xml</em>, Windows still boots normally—simply run <code>reagentc /disable</code> and <code>reagentc /enable</code> after rebooting into UEFI.</div>
<p>Once <code>mbr2gpt /convert</code> prints <strong>Conversion completed successfully</strong> and <strong>Call WinReReRepair to repair WinRE</strong>, <strong>do NOT panic</strong>—your disk is now GPT with an EFI System Partition, which means your PC <em>must</em> switch from Legacy BIOS to UEFI on the very next boot.</p>

<h2>Step 4: Disable CSM, Switch to UEFI &amp; Enable Secure Boot + TPM 2.0 in BIOS</h2>
<p>Reboot straight into your motherboard or laptop UEFI firmware menu using Windows Terminal (no mashing F2/Delete blindly):</p>
<pre><code>shutdown /r /fw /t 0</code></pre>
<p>If <code>/fw</code> isn't supported while still in Legacy mode, reboot normally and tap <strong>Delete</strong>, <strong>F2</strong>, <strong>F10</strong>, or <strong>F12</strong> depending on your board (ASUS/MSI/Gigabyte typically use <code>Del</code>/<code>F2</code>; Lenovo uses <code>F1</code>/<code>F2</code>/Novo button; HP uses <code>F10</code>; Dell uses <code>F2</code>).</p>
<p>Inside BIOS/UEFI, apply these three changes in order:</p>
<ol>
  <li><strong>Disable CSM (Compatibility Support Module):</strong> Open <strong>Boot &rarr; CSM (Compatibility Support Module)</strong> (or <em>Boot Mode</em>) and set <strong>Launch CSM = Disabled</strong> (or switch <em>Legacy + UEFI</em> to <strong>UEFI Only</strong>). On Gigabyte/MSI boards, changing Windows OS Configuration from <em>CSM</em> to <strong>UEFI</strong> automatically unlocks Secure Boot options on the next save-and-reboot.</li>
  <li><strong>Enable TPM 2.0 (fTPM or PTT):</strong> Under <strong>Advanced / Security / Peripherals</strong>:
    <ul>
      <li><strong>AMD Ryzen systems:</strong> Enable <strong>AMD fTPM switch</strong> (or <em>AMD CPU fTPM</em>) / <em>Security Device Support = Enabled</em>.</li>
      <li><strong>Intel systems:</strong> Enable <strong>Intel Platform Trust Technology (PTT)</strong> (note: on older boards, PTT and discrete dTPM may share a toggle; select <strong>PTT</strong> unless you installed a hardware SPI TPM module).</li>
    </ul>
  </li>
  <li><strong>Enable Secure Boot (and Enroll Default Keys):</strong> Navigate to <strong>Security / Boot &rarr; Secure Boot</strong>. Set <strong>Secure Boot = Enabled</strong> and <strong>Secure Boot Mode = Standard</strong>. <em>Crucial gotcha:</em> On many ASUS, MSI, and Gigabyte motherboards, Secure Boot initially shows <strong>Enabled</strong> yet <strong>Not Active</strong> (or <em>Setup Mode</em>) until you click <strong>Restore Factory Keys / Install Default Secure Boot Keys</strong>. Confirm the prompt, do <em>not</em> click Reset without saving, and press <strong>F10</strong> to Save &amp; Exit.</li>
</ol>
<p><em>Note on older GPUs:</em> Disabling CSM requires a GOP-compliant UEFI VBIOS on your graphics card. Virtually every GPU released since ~2013 (NVIDIA GTX 700/900/10/20/30/40 series and AMD RX 400/500/5000/6000/7000) supports UEFI GOP natively; if a GTX 600/700 card displays a black screen with CSM off, re-enable CSM temporarily and apply the manufacturer's DisplayPort/UEFI VBIOS firmware update first.</p>

<h2>Step 5: Verify UEFI, Secure Boot, PCR Attestation &amp; Resume BitLocker</h2>
<p>Once Windows boots back to the desktop, confirm every security prerequisite in PowerShell (and understand <a href="/tech/tpm-2-0-measured-boot-pcr-registers-bitlocker-attestation-explained">how TPM 2.0 PCR measured boot registers protect BitLocker and Vanguard attestation</a>):</p>
<pre><code>Get-Disk | Select-Object Number, PartitionStyle, IsSystem
$env:firmware_type
Confirm-SecureBootUEFI
Get-Tpm | Select-Object TpmPresent, TpmReady, TpmEnabled, TpmActivated</code></pre>
<p>Expected healthy output:</p>
<ul>
  <li><code>PartitionStyle</code> = <strong>GPT</strong></li>
  <li><code>$env:firmware_type</code> = <strong>UEFI</strong></li>
  <li><code>Confirm-SecureBootUEFI</code> = <strong>True</strong></li>
  <li><code>TpmPresent</code>, <code>TpmReady</code>, <code>TpmEnabled</code>, <code>TpmActivated</code> = all <strong>True</strong> (and running <code>tpm.msc</code> shows <em>Specification Version: 2.0</em> and <em>The TPM is ready for use</em>).</li>
</ul>
<p>Finally, if you suspended BitLocker in Step 2, resume protection now so BitLocker seals against your new UEFI/Secure Boot PCRs (and save your 48-digit recovery key safely):</p>
<pre><code>Resume-BitLocker -MountPoint "C:"
reagentc /info</code></pre>
<p>If <code>reagentc /info</code> shows Windows RE status as <em>Disabled</em>, re-enable it cleanly with <code>reagentc /enable</code> so automatic startup recovery remains intact.</p>

<h2>Step 6: Fixing Common Blockers (4-Partition Limit, WinRE &amp; Vanguard VAN9001/VAN9003)</h2>
<p>In real-world conversions, two edge cases trip people up more than anything else: hitting MBR's 4-partition ceiling before <code>mbr2gpt</code> runs, and Riot Vanguard still complaining after Secure Boot appears enabled.</p>
<ul>
  <li><strong>Clearing a 4th Partition Without Losing WinRE:</strong> If <code>Get-Partition -DiskNumber 0</code> lists four partitions (for example, a 50 MB System Reserved partition, <code>C:</code>, a secondary <code>D:</code> data partition on the same SSD, and a 650 MB Recovery partition), <code>mbr2gpt /validate</code> will reject the disk because MBR has no 4th slot left for the new EFI System Partition. Before deleting anything, inspect which partition actually holds WinRE via <code>reagentc /info</code>. You can safely run <code>reagentc /disable</code> (which moves <code>winre.wim</code> cleanly back inside <code>C:\Windows\System32\Recovery</code>), delete the redundant Recovery partition in <code>diskpart</code> (<code>delete partition override</code>), run <code>mbr2gpt /validate</code> and <code>/convert /allowFullOS</code>, reboot into UEFI, and later shrink <code>C:</code> by 800 MB to re-create a clean GPT Recovery partition (<code>id=de94bba4-06d1-4d40-a16a-bfd50179d6ac</code>) and run <code>reagentc /enable</code>.</li>
  <li><strong>Vendor BIOS Key Enrollment Quirks (ASUS, MSI, Gigabyte):</strong> On ASUS motherboards, open <em>Boot &rarr; Secure Boot &rarr; OS Type</em> and change <strong>Other OS</strong> to <strong>Windows UEFI mode</strong>, then enter <em>Key Management &rarr; Install Default Secure Boot Keys</em>. On Gigabyte boards, switch <em>Secure Boot Mode</em> from <strong>Custom</strong> to <strong>Standard</strong> (accepting the Factory Key Provision prompt) after disabling CSM. On MSI boards, toggle <em>BIOS UEFI/CSM Mode</em> to <strong>UEFI</strong>, reboot once back into BIOS, and then enable <strong>Secure Boot</strong> under <em>Settings &rarr; Security</em>.</li>
  <li><strong>Valorant Vanguard &amp; Windows 11 HVCI Checks:</strong> Even after <code>Confirm-SecureBootUEFI</code> returns <code>True</code> and <code>tpm.msc</code> shows version <code>2.0</code>, ensure the <code>vgc</code> service is not blocked and check <strong>Windows Security &rarr; Device security &rarr; Core isolation &rarr; Memory integrity</strong> if required by your anti-cheat or enterprise policy. A single full reboot after enabling both TPM 2.0 and Secure Boot clears <code>VAN9001</code> and <code>VAN9003</code> permanently.</li>
</ul>

<h2>MBR to GPT &amp; Secure Boot Readiness Matrix</h2>
<table>
  <thead>
    <tr>
      <th>Check / Error Code</th>
      <th>What Is Missing</th>
      <th>Exact Diagnostic Command</th>
      <th>Verified Resolution</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>BIOS Mode = Legacy, Disk = MBR</strong></td>
      <td>GPT table &amp; FAT32 EFI partition</td>
      <td><code>Get-Disk</code> &amp; <code>msinfo32</code></td>
      <td>Suspend BitLocker &rarr; <code>mbr2gpt /convert /allowFullOS</code> &rarr; CSM Off</td>
    </tr>
    <tr>
      <td><strong>PC loops back to BIOS after CSM Off</strong></td>
      <td>Disk still MBR (no EFI bootloader)</td>
      <td>Check Boot Priority / <code>Get-Disk</code></td>
      <td>Re-enable CSM temporarily, run <code>mbr2gpt</code>, then disable CSM</td>
    </tr>
    <tr>
      <td><strong>Secure Boot Enabled but Not Active</strong></td>
      <td>PK/KEK/db factory keys not enrolled</td>
      <td><code>Confirm-SecureBootUEFI</code> returns False</td>
      <td>Click <em>Restore Factory Keys</em> in BIOS Secure Boot menu, save</td>
    </tr>
    <tr>
      <td><strong>Valorant VAN9001 / Win11 TPM fail</strong></td>
      <td>AMD fTPM or Intel PTT disabled</td>
      <td><code>tpm.msc</code> / <code>Get-Tpm</code></td>
      <td>Enable fTPM (AMD) or PTT (Intel) in BIOS &amp; update BIOS</td>
    </tr>
    <tr>
      <td><strong>BitLocker recovery prompt on boot</strong></td>
      <td>PCR7 changed without suspending first</td>
      <td><code>manage-bde -status</code></td>
      <td>Enter 48-digit key once, or suspend BitLocker pre-change</td>
    </tr>
  </tbody>
</table>
""",
    },
]

if __name__ == "__main__":
    check_svg_limits(posts)
    save_batch(posts, planned_routes)
