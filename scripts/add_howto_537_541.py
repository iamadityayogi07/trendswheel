import json
import os
import re
import sys

sys.path.append(os.path.abspath("scripts"))
from rich_post_helper import count_words, save_batch, strip_tags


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


def check_quality_limits(posts):
    for p in posts:
        pid = p["id"]
        assert '"' not in p["title"], f"{pid} title has double quote"
        assert '"' not in p["metaTitle"], f"{pid} metaTitle has double quote"
        assert '"' not in p["metaDescription"], f"{pid} metaDescription has double quote"
        assert len(p["metaTitle"]) <= 70, f"{pid} metaTitle too long: {len(p['metaTitle'])}"
        assert 145 <= len(p["metaDescription"]) <= 160, f"{pid} metaDescription len: {len(p['metaDescription'])}"
        ex_w = len(strip_tags(p["excerpt"]).split())
        de_w = len(strip_tags(p["description"]).split())
        m_p = re.search(r"<p[^>]*>([\s\S]*?)</p>", p["html"])
        fp_w = len(strip_tags(m_p.group(1)).split()) if m_p else 0
        tot_w = count_words(p["html"])
        assert 90 <= ex_w <= 115, f"{pid} excerpt words={ex_w} (need 90-115)"
        assert 90 <= de_w <= 115, f"{pid} description words={de_w} (need 90-115)"
        assert 90 <= fp_w <= 120, f"{pid} first <p> words={fp_w} (need 90-120)"
        assert tot_w >= 1650, f"{pid} total words={tot_w} (need >= 1650)"
        assert "<aside" not in p["html"].lower(), f"{pid} contains <aside>"
        print(f"Pre-check #{pid}: metaTitle={len(p['metaTitle'])}, metaDesc={len(p['metaDescription'])}, excerpt={ex_w}w, desc={de_w}w, firstP={fp_w}w, html={tot_w}w")


posts = [
    {
        "id": 537,
        "slug": "how-to-fix-windows-shared-network-printer-error-0x0000011b-0x00000709",
        "title": "How to Fix Windows Shared Network Printer Errors 0x0000011b, 0x00000709, and 0x000000bc (2026)",
        "metaTitle": "Fix Windows Printer Sharing Errors 0x0000011b & 0x00000709",
        "metaDescription": "Fix Windows 11 and 10 shared printer errors 0x0000011b, 0x00000709, and 0x000000bc using RpcAuthnLevelPrivacyEnabled, RPC over Named Pipes, and SMB fixes.",
        "metaKeywords": "windows printer error 0x0000011b, error 0x00000709 shared printer, windows 11 0x000000bc printer, RpcAuthnLevelPrivacyEnabled registry fix, rpc over named pipes windows 11, printnightmare shared printer fix, windows network printer credential error",
        "excerpt": "Windows shared network printer errors 0x0000011b, 0x00000709, and 0x000000bc break office printing after Windows 10 and Windows 11 security updates. These failures stem from Microsoft PrintNightmare RPC privacy level enforcement, the shift from RPC over Named Pipes to RPC over TCP, and stricter Point and Print administrator driver checks. In this troubleshooting guide, you will learn how to diagnose which host or client registry policy is blocking your Print Spooler, apply the exact RpcAuthnLevelPrivacyEnabled and Group Policy RPC transport fixes, resolve SMB credential caching issues, and switch Wi-Fi printers to reliable direct IPP or TCP/IP ports.",
        "description": "Solve Windows 10 and Windows 11 network printer sharing failures including error 0x0000011b, error 0x00000709, and error 0x000000bc without breaking workstation security. This step-by-step engineering guide explains why PrintNightmare hardening updates (KB5005565) and Windows 11 22H2/24H2 RPC over TCP defaults break Workgroup print queues, and shows exactly how to apply the RpcAuthnLevelPrivacyEnabled registry patch on the host PC, configure RPC over Named Pipes via gpedit.msc or PowerShell, pre-stage Point and Print INF drivers, cache SMB credentials with cmdkey, or bypass Windows print sharing entirely using direct Standard TCP/IP and IPP printing.",
        "publishedAt": "2026-12-07T07:20:00.000Z",
        "updatedAt": "2026-12-07T07:20:00.000Z",
        "category": {"name": "How-To", "slug": "how-to"},
        "tags": ["Windows 11", "Printers", "Networking", "Registry", "Troubleshooting"],
        "author": {"name": "Aditya Yogi", "slug": "aditya-yogi"},
        "altImage": "Windows shared network printer error resolution pipeline showing RPC privacy level, named pipes transport, and Point and Print driver fixes",
        "faq": [
            {
                "title": "Why did error 0x0000011b suddenly appear on a shared printer that worked yesterday?",
                "description": "Error 0x0000011b almost always starts immediately after a monthly Patch Tuesday cumulative update installs on the host PC sharing the USB printer while client PCs are on a different patch level or using unauthenticated Workgroup shares. Microsoft enforces RPC_C_AUTHN_LEVEL_PKT_PRIVACY inside spoolsv.exe to mitigate PrintNightmare (CVE-2021-1678), rejecting clients that cannot negotiate encrypted RPC packets."
            },
            {
                "title": "Should I set RpcAuthnLevelPrivacyEnabled on the client PC or the host PC sharing the printer?",
                "description": "You must create RpcAuthnLevelPrivacyEnabled = 0 on the host PC physically connected to the printer (and sharing it out), then restart the Print Spooler service. Applying it only on the client workstation will not fix 0x0000011b because it is the print server's spooler that rejects the incoming unencrypted RPC binding."
            },
            {
                "title": "What is the difference between error 0x0000011b and error 0x00000709?",
                "description": "Error 0x0000011b is an RPC packet-level authentication mismatch introduced in 2021 PrintNightmare patches. Error 0x00000709 on Windows 11 22H2 and newer happens when the client tries to connect over RPC over TCP (the new default) instead of RPC over Named Pipes (SMB port 445), or when a corrupted HKCU Windows Device registry key blocks setting a default printer."
            },
            {
                "title": "Is it safe to use RpcAuthnLevelPrivacyEnabled = 0 and RestrictDriverInstallationToAdministrators = 0?",
                "description": "On an isolated home or small-office LAN behind a trusted router, temporarily setting RpcAuthnLevelPrivacyEnabled = 0 restores legacy Workgroup printing, though it weakens RPC packet encryption on the print spooler. For better security, keep both values hardened, pre-install the printer driver locally as an administrator, and store matching host credentials via Windows Credential Manager—or connect directly via IPP/TCP."
            },
            {
                "title": "How do I avoid Windows printer sharing errors permanently on an office printer?",
                "description": "If your printer has Ethernet or Wi-Fi—or your router/NAS has a USB print server—stop sharing the queue through a Windows workstation's spooler. Assign the printer a static DHCP reservation on your router and add it on every PC via Standard TCP/IP Port (RAW port 9100 or IPP port 631) so clients never depend on Windows RPC Print Spooler policies."
            }
        ],
        "svg_badge": "WINDOWS PRINT FIX",
        "svg_title_1": "Fix Printer Errors 0x0000011b",
        "svg_title_2": "0x00000709 & 0x000000bc",
        "svg_sub_1": "Resolve Windows 11/10 Print Spooler RPC privacy mismatches, Named Pipes",
        "svg_sub_2": "transport blocks, Point and Print driver errors, and SMB logon failures.",
        "svg_cards": [
            {
                "title": "Host RPC Patch",
                "sub": "Fix 0x0000011b",
                "b1": "Set RpcAuthnLevelPrivacy=0",
                "b2": "Apply on print host PC only",
                "b3": "Restart spoolsv.exe service",
            },
            {
                "title": "Named Pipes",
                "sub": "Fix 0x00000709",
                "b1": "Configure RPC policy in GPO",
                "b2": "Switch TCP to Named Pipes",
                "b3": "Repair HKCU default printer",
            },
            {
                "title": "Driver & SMB",
                "sub": "Fix 0x000000bc",
                "b1": "Pre-stage INF via pnputil",
                "b2": "Save host creds via cmdkey",
                "b3": "Or use direct IPP/Port 9100",
            },
        ],
        "diagram_title": "Windows Shared Printer Error Triage & Resolution Architecture",
        "diagram_subtitle": "Mapping 0x0000011b, 0x00000709, and 0x000000bc to exact Print Spooler and SMB layers",
        "diagram_takeaway": "Set RpcAuthnLevelPrivacyEnabled on print hosts and RPC over Named Pipes on Windows 11.",
        "diagram_steps": [
            {
                "title": "1. Error Code Map",
                "line1": "0x11b = RPC Privacy level",
                "line2": "0x709 = RPC over TCP block",
                "metric": "0xbc = Driver elevation",
            },
            {
                "title": "2. Host Spooler",
                "line1": "Set RpcAuthnLevelPrivacy=0",
                "line2": "Update all Windows patches",
                "metric": "Restart spooler service",
            },
            {
                "title": "3. Client Transport",
                "line1": "Enable RPC over Named Pipes",
                "line2": "Cache SMB creds with cmdkey",
                "metric": "Pre-install v3/v4 INF",
            },
            {
                "title": "4. Permanent Fix",
                "line1": "Use static IP + IPP / 9100",
                "line2": "Bypass Windows host sharing",
                "metric": "Zero PrintNightmare fix",
            },
        ],
        "html": r"""
<p>When Windows 10 or Windows 11 suddenly refuses to connect to a shared office printer with error <strong>0x0000011b</strong>, <strong>0x00000709</strong>, or <strong>0x000000bc</strong>, the underlying USB hardware and network cables are rarely broken. Instead, you are hitting three overlapping Microsoft security hardening changes inside the Windows Print Spooler (<code>spoolsv.exe</code>) following the PrintNightmare (CVE-2021-1678 and CVE-2021-34527) vulnerabilities. By diagnosing which RPC authentication level, transport protocol, or Point and Print driver policy failed, you can restore reliable LAN printing in minutes using exact Registry, Group Policy, PowerShell, and SMB credential fixes—or eliminate host-dependent sharing completely.</p>

<h2>Understanding What Each Windows Printer Error Code Actually Means</h2>
<p>Treating all network printer failures with random registry edits wastes time and leaves security holes open. Every hexadecimal code points to a specific failure along the Windows printing handshake between the client workstation and the host PC sharing the printer:</p>

<table>
  <thead>
    <tr>
      <th>Error Code</th>
      <th>Exact Triggering Subsystem</th>
      <th>Where to Apply the Fix</th>
      <th>Primary Root Cause</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>0x0000011b</code></td>
      <td>RPC Privacy Level (<code>RPC_C_AUTHN_LEVEL_PKT_PRIVACY</code>)</td>
      <td><strong>Print Host PC</strong> (and update clients)</td>
      <td>KB5005565+ rejects unencrypted RPC connections from mismatched or Workgroup clients</td>
    </tr>
    <tr>
      <td><code>0x00000709</code></td>
      <td>RPC Transport (TCP vs. Named Pipes) or <code>HKCU\...\Windows</code> ACL</td>
      <td><strong>Client PC</strong> (Windows 11 22H2–24H2)</td>
      <td>Client defaults to RPC over TCP instead of SMB Named Pipes, or default printer registry key is locked</td>
    </tr>
    <tr>
      <td><code>0x000000bc</code> / <code>0x0000070c</code></td>
      <td>Point and Print Driver Installation Policy</td>
      <td><strong>Client PC</strong></td>
      <td>Non-admin user blocked from pulling printer drivers from the host spooler</td>
    </tr>
    <tr>
      <td><code>0x000006ba</code> / <code>0x00000005</code></td>
      <td>SMB Session / Firewall / Print Spooler Stopped</td>
      <td><strong>Host &amp; Client PC</strong></td>
      <td>Guest SMB2 disabled, wrong Workgroup credentials, or TCP ports 135/445 blocked by firewall or VPN</td>
    </tr>
  </tbody>
</table>

<figure class="my-6"><img src="/posts/how-to-fix-windows-shared-network-printer-error-0x0000011b-0x00000709-diagram.svg" alt="Windows shared network printer error resolution pipeline showing 0x0000011b, 0x00000709, and 0x000000bc fixes" width="1200" height="460" /><figcaption>Diagnostic sequence for Windows shared printer errors: isolate the hex code, patch the host spooler privacy key if needed, switch Windows 11 clients to RPC over Named Pipes, or move to direct IPP/Port 9100 printing.</figcaption></figure>

<h2>Step 1: Fix Error 0x0000011b (PrintNightmare RPC Privacy Mismatch)</h2>
<p>Error <strong>0x0000011b</strong> ("Windows cannot connect to the printer") happens on the <em>client</em> machine, which tricks many users into editing the client's registry. In reality, it is the <strong>host PC</strong> (the computer physically plugged into the printer via USB and sharing it over the network) that is rejecting the client's RPC handshake.</p>

<p>First, make sure both the host and all client PCs have installed the latest cumulative updates from Windows Update. Microsoft resolved several early mismatched-build RPC negotiation bugs in later patches, though unauthenticated Workgroup shares still frequently stumble. If Windows Update is stuck or failing with missing component store files, check our guide on <a href="/how-to/how-to-fix-windows-update-stuck-downloading-error-0x80070002-0x800f081f">fixing Windows Update errors 0x80070002 and 0x800f081f</a> before modifying the registry.</p>

<p>If patching both machines does not clear <code>0x0000011b</code> on your Workgroup LAN, apply the <code>RpcAuthnLevelPrivacyEnabled</code> key <strong>on the print host PC</strong> using an elevated PowerShell or Command Prompt (Run as Administrator):</p>

<pre><code>reg add "HKLM\System\CurrentControlSet\Control\Print" /v RpcAuthnLevelPrivacyEnabled /t REG_DWORD /d 0 /f
net stop spooler
net start spooler</code></pre>

<div class="callout">
<strong>Security Trade-Off Note:</strong> Setting <code>RpcAuthnLevelPrivacyEnabled</code> to <code>0</code> tells the host Print Spooler not to enforce packet-level RPC encryption for incoming print clients. This is acceptable on a trusted home or small office subnet behind a hardware firewall, but on enterprise Active Directory networks you should instead keep it set to <code>1</code> and ensure Kerberos/NTLM authentication works cleanly across domain-joined machines.
</div>

<h2>Step 2: Fix Error 0x00000709 on Windows 11 (RPC Over Named Pipes)</h2>
<p>Starting in Windows 11 22H2 and continuing through 23H2 and 24H2, Microsoft switched the default network printing communication protocol from <strong>RPC over Named Pipes</strong> (which rides inside authenticated SMB port 445 sessions) to <strong>RPC over TCP</strong> (which attempts direct connections over port 135 and high dynamic RPC ports 49152–65535). On home routers, Windows Defender Firewall, or mixed Windows 10/11 networks, those ephemeral RPC ports get dropped—producing <strong>error 0x00000709</strong> when adding a printer or setting it as default.</p>

<h3>Option A: Configure via Local Group Policy Editor (Windows 11 Pro / Enterprise)</h3>
<ol>
  <li>Press <kbd>Win</kbd> + <kbd>R</kbd>, type <code>gpedit.msc</code>, and press <kbd>Enter</kbd> on the <strong>client PC</strong> (and optionally the host).</li>
  <li>Navigate to <strong>Computer Configuration &gt; Administrative Templates &gt; Printers</strong>.</li>
  <li>Double-click <strong>Configure RPC connection settings</strong>.</li>
  <li>Select <strong>Enabled</strong>.</li>
  <li>Under <em>Protocol to use for outgoing RPC connections</em>, change the dropdown from <em>RPC over TCP</em> to <strong>RPC over named pipes</strong>.</li>
  <li>Click <strong>Apply</strong> &gt; <strong>OK</strong>, then restart the Print Spooler or reboot.</li>
</ol>

<h3>Option B: Apply via Registry on Windows 11 Home (No Group Policy Editor)</h3>
<p>Windows 11 Home omits <code>gpedit.msc</code>, but the exact same policy maps to two registry values under <code>Policies\Microsoft\Windows NT\Printers\RPC</code>. Run these commands in an elevated Command Prompt on the client machine:</p>

<pre><code>reg add "HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Printers\RPC" /v RpcUseNamedPipeProtocol /t REG_DWORD /d 1 /f
reg add "HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Printers\RPC" /v RpcProtocols /t REG_DWORD /d 0x7 /f
net stop spooler &amp;&amp; net start spooler</code></pre>

<p>Note what <code>RpcProtocols = 0x7</code> does: it sets a bitmask allowing both RPC over TCP and RPC over Named Pipes, while <code>RpcUseNamedPipeProtocol = 1</code> forces outgoing client connections to prefer Named Pipes over SMB.</p>

<h3>Option C: Fix Error 0x00000709 When Changing Your Default Printer</h3>
<p>Sometimes <code>0x00000709</code> appears even for a <em>local</em> or already-installed printer the moment you click <strong>Set as default printer</strong>. That variant happens when Windows 11's "Let Windows manage my default printer" feature collides with locked permissions on your user registry hive:</p>

<ol>
  <li>Open <strong>Settings &gt; Bluetooth &amp; devices &gt; Printers &amp; scanners</strong> and turn <strong>OFF</strong> <em>Let Windows manage my default printer</em>.</li>
  <li>Press <kbd>Win</kbd> + <kbd>R</kbd>, run <code>regedit</code>, and go to <code>HKEY_CURRENT_USER\Software\Microsoft\Windows NT\CurrentVersion\Windows</code>.</li>
  <li>Right-click the <strong>Windows</strong> folder &gt; <strong>Permissions</strong>, ensure your user account (and <code>SYSTEM</code> / <code>Administrators</code>) has <strong>Full Control</strong> checked, and click <strong>OK</strong>.</li>
  <li>Delete any corrupted <code>Device</code> string value in the right pane (Windows regenerates it cleanly when you pick a default printer again) and retry setting your default printer.</li>
</ol>

<h2>Step 3: Fix Error 0x000000bc and Point and Print Driver Blocks</h2>
<p>Error <strong>0x000000bc</strong> (along with elevation prompts asking for Administrator credentials every time a user connects to a shared printer) occurs because Microsoft patched CVE-2021-34527 by enabling <code>RestrictDriverInstallationToAdministrators = 1</code> by default. Standard users can no longer silently pull kernel-mode printer driver files from a remote host.</p>

<p>Rather than disabling driver signing or letting unprivileged users install arbitrary drivers across your network, the cleanest engineering fix is to <strong>pre-stage the exact printer driver on the client PC once as an Administrator</strong>:</p>

<ol>
  <li>Download the vendor's <strong>Basic / INF driver package</strong> (avoid bloated 400 MB "Full Suite" installers) for your HP, Canon, Epson, or Brother printer and extract it to <code>C:\Temp\PrinterDriver</code>.</li>
  <li>Open an elevated PowerShell window on the client PC and inject the driver into the Windows Driver Store using <code>pnputil</code>:
    <pre><code>pnputil /add-driver "C:\Temp\PrinterDriver\*.inf" /install</code></pre>
  </li>
  <li>Confirm the exact driver model name installed by querying the spooler:
    <pre><code>Get-PrinterDriver | Select-Object Name, PrinterEnvironment, MajorVersion</code></pre>
  </li>
  <li>Connect to the shared printer (<code>\\HOST-PC\SharedPrinterName</code>). Because the signed Type 3 or Type 4 driver is already cached locally in the Driver Store, Windows binds the queue immediately without throwing <code>0x000000bc</code> or asking for admin elevation.</li>
</ol>

<p>If you are running a legacy Type 3 driver in a managed office where clients still fail driver download checks, you can temporarily relax Point and Print elevation on the client (only when pointing at known trusted print servers via Group Policy <em>Package Point and print - Approved servers</em>) or inspect the policy registry key:</p>

<pre><code>reg add "HKLM\SOFTWARE\Policies\Microsoft\Windows NT\Printers\PointAndPrint" /v RestrictDriverInstallationToAdministrators /t REG_DWORD /d 0 /f</code></pre>

<p>Once all client workstations have cached the driver and successfully printed a test page, flip <code>RestrictDriverInstallationToAdministrators</code> back to <code>1</code> to restore full Point and Print hardening.</p>

<h2>Step 4: Fix SMB Credentials, Guest Auth, VPNs, and Firewall Blocks</h2>
<p>When you switch Windows 11 to <strong>RPC over Named Pipes</strong>, all print traffic travels over SMB (TCP port <code>445</code>). In a home or small-office Workgroup without an Active Directory domain controller, Windows frequently fails silent SMB authentication when the client username/password differs from the host PC's account—or when Windows 11 24H2 disables insecure SMB Guest fallback.</p>

<ul>
  <li><strong>Cache Explicit Host Credentials with <code>cmdkey</code>:</strong> On the client PC, save the exact Windows username and password (not PIN!) of an account on the host PC so the Print Spooler can authenticate across reboots:
    <pre><code>cmdkey /add:HOST-PC-NAME /user:HOST-PC-NAME\HostUsername /pass:HostAccountPassword</code></pre>
    Verify access by pressing <kbd>Win</kbd> + <kbd>R</kbd> and opening <code>\\HOST-PC-NAME</code>. If you see the shared printer icon in Explorer, SMB authentication is healthy.
  </li>
  <li><strong>Enable Network Discovery and File/Printer Sharing on Private Profile:</strong> Ensure both PCs classify your Wi-Fi or Ethernet network as <strong>Private</strong> (not <em>Public</em>) under <strong>Settings &gt; Network &amp; internet &gt; Properties</strong>, and verify <em>File and Printer Sharing</em> is enabled in Windows Defender Firewall for the Private profile.</li>
  <li><strong>Check Active VPN Tunnels:</strong> A full-tunnel VPN (WireGuard, OpenVPN, NordVPN, ExpressVPN) routes <code>192.168.x.x</code> LAN traffic or blocks local SMB discovery unless local LAN bypass is enabled. Review our tutorial on <a href="/how-to/how-to-configure-split-tunneling-vpn-windows-android-local-lan">configuring VPN split tunneling so local LAN printers still work</a>, or use an <a href="/apps/best-android-file-manager-apps-smb-sftp-material-files-mixplorer">SMB-capable network utility</a> to verify whether port 445 is reachable from other LAN devices.</li>
  <li><strong>Resolve Hostname via IP or Static Lease:</strong> If NetBIOS/mDNS name resolution drops intermittently, connect using the host PC's static LAN IP (<code>\\192.168.1.50\PrinterShare</code>) instead of its NetBIOS hostname, and check that your network does not suffer from subnet isolation or <a href="/how-to/how-to-fix-strict-nat-double-nat-router-cgnat-gaming-port-forwarding">double-router NAT segmentation</a> caused by cascading a mesh router behind an ISP modem.</li>
</ul>

<h2>Step 5: Bypass Windows Printer Sharing Completely (The Permanent Fix)</h2>
<p>If your printer has a built-in Wi-Fi card or Ethernet jack—or if your router supports USB print sharing—relying on a Windows workstation's Print Spooler to share a printer is unnecessary technical debt. Every time that host PC goes to sleep (unless configured properly—see our <a href="/how-to/how-to-enable-wake-on-lan-remote-boot-pc-over-internet">Wake-on-LAN remote boot guide</a>) or installs a Tuesday cumulative patch, everyone else's print queue breaks.</p>

<p>Switching to a direct <strong>Standard TCP/IP Port</strong> or <strong>IPP (Internet Printing Protocol)</strong> connection takes under five minutes and permanently prevents <code>0x0000011b</code>, <code>0x00000709</code>, and <code>0x000000bc</code>:</p>

<ol>
  <li>Log into your router's DHCP reservation table and bind your printer's MAC address to a fixed IPv4 address (for example, <code>192.168.1.200</code>).</li>
  <li>On each Windows PC, open <strong>Control Panel &gt; Devices and Printers</strong> (or run <code>control printers</code>), click <strong>Add a printer</strong> &gt; <strong>The printer that I want isn't listed</strong>.</li>
  <li>Choose <strong>Add a printer using an IP address or hostname</strong>.</li>
  <li>Set Device type to <strong>TCP/IP Device</strong> (or <strong>IPP Device</strong> for modern AirPrint/Mopria printers using <code>http://192.168.1.200/ipp/print</code>), enter <code>192.168.1.200</code>, and uncheck <em>Query the printer and automatically select the driver</em> if you prefer picking your pre-staged INF driver manually.</li>
  <li>Select the matching driver from the list and print a test page. Clients now speak RAW Port 9100 or IPP Port 631 straight to the printer firmware with zero Windows RPC host dependencies.</li>
</ol>

<h2>Quick Verification Checklist</h2>
<p>After applying the steps matching your error code, run this final verification sequence in an elevated PowerShell window on the client PC to confirm your spooler transport and printer queue state are healthy:</p>

<pre><code>Test-NetConnection -ComputerName 192.168.1.50 -Port 445
Get-Service Spooler | Select-Object Name, Status, StartType
Get-Printer | Select-Object Name, PortName, DriverName, PrinterStatus</code></pre>

<p>If <code>TcpTestSucceeded</code> returns <code>True</code>, <code>Spooler</code> is <code>Running</code>, and <code>PrinterStatus</code> shows <code>Normal</code>, your Windows shared printer pipeline is clean and ready for uninterrupted printing.</p>
""",
    },
    {
        "id": 538,
        "slug": "how-to-fix-iphone-charging-on-hold-temperature-liquid-detected",
        "title": "How to Fix iPhone Charging On Hold Temperature Pause and Liquid Detected Alerts (2026)",
        "metaTitle": "Fix iPhone Charging On Hold & Liquid Detected Alert (2026)",
        "metaDescription": "iPhone stuck at 80% on Charging On Hold or showing Liquid Detected in USB-C or Lightning? Learn safe port drying, thermal fixes, and MFi cable checks.",
        "metaKeywords": "iphone charging on hold temperature, liquid detected in lightning connector, liquid detected in usb c connector iphone, iphone stuck at 80 percent charging, clean energy charging vs optimized battery charging, dry wet iphone charging port safely, mfi cable pin 4 corrosion",
        "excerpt": "Seeing Charging On Hold or Liquid Detected in the Lightning or USB-C Connector on your iPhone can leave you stranded with a dying battery. Both alerts are triggered by strict hardware safety circuits inside iOS: NTC thermistors halting Li-ion current when heat climbs past 35 degrees Celsius, and port impedance sensors detecting microscopic moisture, sweat, or corroded Pin 4 contacts. This step-by-step repair guide explains how to distinguish thermal holds from Clean Energy or Optimized Battery Charging, dry a wet USB-C or Lightning port without damaging IP68 seals, inspect MFi cables, and restore normal fast charging safely.",
        "description": "Complete hardware and iOS troubleshooting guide for resolving iPhone Charging On Hold temperature pauses and Liquid Detected in USB-C or Lightning Connector alerts safely. Learn how Apple's Battery Management System uses NTC temperature sensors and Clean Energy Charging schedules to pause at 80 percent, why microscopic condensation or oxidized Pin 4 contacts trip port moisture detection, why rice and hairdryers cause permanent corrosion or adhesive failure, how to dry pins properly with gravity and cool airflow, and how to test USB-PD bricks, Qi2 MagSafe pads, and MFi cables without risking a shorted port.",
        "publishedAt": "2026-12-07T07:10:00.000Z",
        "updatedAt": "2026-12-07T07:10:00.000Z",
        "category": {"name": "How-To", "slug": "how-to"},
        "tags": ["iPhone", "iOS", "Battery", "Charging", "Hardware"],
        "author": {"name": "Deepak Singh", "slug": "deepak-singh"},
        "altImage": "iPhone charging safety diagnostics showing thermal Charging On Hold vs USB-C and Lightning Liquid Detected sensor recovery",
        "faq": [
            {
                "title": "Should I tap Emergency Override on the Liquid Detected in Connector alert?",
                "description": "Only use Emergency Override if your port is visibly bone-dry and you suspect a false positive from a worn cable or humid air, and you urgently need power for an emergency call. If any water or sweat remains inside the USB-C or Lightning socket, applying 5V–9V USB-PD voltage triggers rapid electrolysis that permanently blackens Pin 4 and corrodes logic board traces."
            },
            {
                "title": "Why does my iPhone stop charging at 80 percent even when it does not feel hot?",
                "description": "Three different iOS features pause charging around 80 percent: Charging On Hold Due to iPhone Temperature (usually triggered around 35–40°C internal battery temp), Optimized Battery Charging (learns your overnight routine and waits until morning), and Clean Energy Charging (pauses until local grid power is cleaner). Check the exact lock screen banner text and Settings > Battery > Battery Health & Charging."
            },
            {
                "title": "Does putting a wet iPhone in uncooked rice fix the Liquid Detected warning?",
                "description": "No—never put an iPhone in rice. Uncooked rice traps humid air inside the port instead of circulating it, and fine starch dust mixes with water droplets to form a sticky paste inside your speaker mesh, microphone vents, and Lightning/USB-C pins. Air-drying port-down in front of a cool fan is vastly faster and safer."
            },
            {
                "title": "Can I charge my iPhone wirelessly with MagSafe while the USB-C or Lightning port is wet?",
                "description": "Yes, Apple explicitly permits wireless Qi or MagSafe charging while the bottom wired port dries, provided the back glass itself is wiped completely dry and the phone is not already overheating. Just avoid placing a damp phone directly onto a powered charging pad."
            },
            {
                "title": "Can a bad cable trigger Liquid Detected when the iPhone has never touched water?",
                "description": "Yes. A counterfeit or worn cable with corroded Pin 4 contacts, frayed insulation near the strain relief, or a failing MFi/eMarker resistor creates abnormal current leakage across the sense pins. Testing with a genuine Apple or MFi/USB-IF certified cable immediately isolates whether the fault is in the cord or the phone port."
            }
        ],
        "svg_badge": "IPHONE CHARGING",
        "svg_title_1": "Fix iPhone Charging On Hold",
        "svg_title_2": "& Liquid Detected Alerts",
        "svg_sub_1": "Clear thermal 80% pauses, safely dry USB-C or Lightning pins without rice,",
        "svg_sub_2": "and separate Clean Energy Charging from corroded MFi cable faults.",
        "svg_cards": [
            {
                "title": "Thermal Hold",
                "sub": "80% pause triage",
                "b1": "Cool phone & remove thick case",
                "b2": "Avoid dashboard CarPlay sun",
                "b3": "Check Clean Energy toggle",
            },
            {
                "title": "Liquid Alert",
                "sub": "Safe port drying",
                "b1": "Unplug now to stop corrosion",
                "b2": "Tap port-down + cool fan air",
                "b3": "Never use rice or hairdryer",
            },
            {
                "title": "Cable & Port",
                "sub": "Pin & PD testing",
                "b1": "Inspect Pin 4 for black rust",
                "b2": "Test certified MFi/USB-PD",
                "b3": "Use dry MagSafe as fallback",
            },
        ],
        "diagram_title": "iPhone Charging Hold & Port Liquid Protection Recovery Workflow",
        "diagram_subtitle": "Separating thermal and grid holds from Lightning/USB-C impedance faults safely",
        "diagram_takeaway": "Unplug immediately on Liquid alerts—voltage plus moisture causes permanent pin electrolysis.",
        "diagram_steps": [
            {
                "title": "1. Read Alert Type",
                "line1": "Thermal Hold vs Liquid Alert",
                "line2": "Vs Clean Energy / Optimized",
                "metric": "Match exact BMS trigger",
            },
            {
                "title": "2. Thermal / Grid",
                "line1": "Remove case, pause heavy load",
                "line2": "Audit Battery Health toggles",
                "metric": "Cool below 35C cell temp",
            },
            {
                "title": "3. Dry Port Safely",
                "line1": "Tap connector downward gently",
                "line2": "Airflow 30+ mins; zero heat",
                "metric": "Dry Qi2/MagSafe backup",
            },
            {
                "title": "4. Pin & Cable Test",
                "line1": "Check Pin 4 & USB-C tongue",
                "line2": "Swap to certified MFi/USB-IF",
                "metric": "Fast charging restored",
            },
        ],
        "html": r"""
<p>When your iPhone freezes at 80 percent with <strong>Charging On Hold</strong> or refuses power altogether with <strong>Liquid Detected in USB-C Connector</strong> (or Lightning Connector), iOS is running active hardware protection inside its Power Management IC (PMIC) and Battery Management System. Ignoring those alerts—or applying myths like hairdryers and uncooked rice—turns a harmless temporary pause into permanent pin corrosion or degraded lithium-ion cells. In this guide, you will learn how to read which iOS charging gate triggered, cool down thermal bottlenecks, separate Clean Energy Charging from real overheating, dry moisture out of Lightning or USB-C sockets safely, and isolate faulty MFi cables.</p>

<h2>Diagnosing the Four Causes of Paused iPhone Charging</h2>
<p>Apple groups several very different behaviors under similar lock screen notifications. Before changing settings or swapping chargers, compare your exact symptom in the diagnostic table below:</p>

<table>
  <thead>
    <tr>
      <th>Lock Screen / Battery Alert</th>
      <th>Underlying Hardware / iOS Trigger</th>
      <th>Safe Immediate Action</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Charging On Hold: Charging will resume when iPhone returns to normal temperature</strong></td>
      <td>Battery NTC thermistor reads internal cell temp &gt; ~35°C–40°C (or &lt; 0°C)</td>
      <td>Unplug, remove insulated case, place in shade/cool air for 10–15 minutes</td>
    </tr>
    <tr>
      <td><strong>Liquid Detected in Lightning / USB-C Connector</strong></td>
      <td>Port sense pins detect stray conductive current across CC/SBU or ID0 pins</td>
      <td>Unplug cable immediately; tap port-down and air-dry 30+ mins before retrying</td>
    </tr>
    <tr>
      <td><strong>Charging On Hold (Clean Energy Charging)</strong></td>
      <td>iOS delays charging past ~80% until local electrical grid carbon intensity drops</td>
      <td>Tap notification &gt; <em>Charge Now</em>, or toggle off in Battery Health &amp; Charging</td>
    </tr>
    <tr>
      <td><strong>Optimized Battery Charging (Scheduled Hold)</strong></td>
      <td>On-device ML holds battery at 80% overnight until ~1 hour before your alarm</td>
      <td>Long-press notification &gt; <em>Charge Now</em>, or disable if schedule is erratic</td>
    </tr>
  </tbody>
</table>

<figure class="my-6"><img src="/posts/how-to-fix-iphone-charging-on-hold-temperature-liquid-detected-diagram.svg" alt="iPhone charging protection triage separating thermal Charging On Hold, Liquid Detected pin moisture, and Clean Energy schedules" width="1200" height="460" /><figcaption>Hardware-safe iPhone charging triage: identify whether iOS is throttling for heat, grid schedule, or port moisture before touching cables or settings.</figcaption></figure>

<h2>Part 1: How to Fix Charging On Hold Due to iPhone Temperature</h2>
<p>Lithium-ion cells degrade rapidly when charged at high voltage (4.2V–4.45V) while hot. Between 0 percent and 80 percent, USB-PD fast charging pumps high wattage during the Constant Current phase; above 80 percent, the battery enters the sensitive Constant Voltage phase where excess heat accelerates SEI layer plating and permanent capacity loss. If you want to inspect whether previous thermal events already lowered your cell's true milliamp-hour capacity, follow our guide on <a href="/how-to/how-to-check-iphone-battery-cycle-count-real-health-analytics">checking iPhone battery cycle count and raw capacity in Analytics logs</a>.</p>

<h3>Top Thermal Culprits and Immediate Fixes</h3>
<ul>
  <li><strong>Thick Silicone, Leather, or Wallet Cases:</strong> An iPhone dissipates heat primarily through its rear glass and aluminum/titanium frame. Charging at 20W–27W inside a bulky case traps heat against the rear NTC sensor. Pop the case off whenever fast-charging in warm rooms above 28°C.</li>
  <li><strong>MagSafe &amp; Qi Wireless Charging Coil Losses:</strong> Wireless induction is roughly 70–75% efficient compared to 90%+ over a wired USB-C cable—that lost 25–30% turns directly into heat right over the battery pack. Check out our breakdown of <a href="/tech/qi2-magnetic-wireless-charging-mpp-physics-efficiency">Qi2 magnetic wireless charging thermal physics</a> to see why misaligned coils spike temperatures, and switch to a wired 20W USB-PD cable during summer afternoons.</li>
  <li><strong>CarPlay + GPS Navigation on Windshield Mounts:</strong> Running cellular 5G, high screen brightness, and Google Maps while parked in direct sunlight on a dashboard vent/windshield mount pushes internal chassis temps past 42°C within 15 minutes. Move the mount near an A/C vent blowing cool air (not heat!) or unplug wired charging once the battery passes 80%.</li>
  <li><strong>Background Indexing After an iOS Update:</strong> For 24–48 hours after a major iOS upgrade, Photos face/object indexing and Spotlight rebuilds keep the A-series SoC busy while charging. Let the phone cool flat on a stone/wood desk rather than a pillow or bedsheet that insulates heat.</li>
</ul>

<h3>Separate Clean Energy Charging &amp; Optimized Battery Charging From Heat Holds</h3>
<p>Many users confuse software grid/schedule holds with overheating because both pause at 80 percent:</p>
<ol>
  <li>Open <strong>Settings &gt; Battery &gt; Battery Health &amp; Charging</strong>.</li>
  <li>If you see <strong>Clean Energy Charging</strong> (enabled by default in the United States on iOS 16.1+), iOS queries regional carbon telemetry and pauses above 80% when fossil-fuel peaking plants are active. Toggle it <strong>OFF</strong> if you travel unpredictably and need 100% on demand.</li>
  <li>Check <strong>Optimized Battery Charging</strong> (or <strong>Charge Limit</strong> on iPhone 15/16/17 models). If you moved to a different shift schedule or frequently plug in mid-afternoon, toggle Optimized Battery Charging off—or simply tap <strong>Charge Now</strong> on the lock-screen banner whenever you need a full top-up immediately.</li>
</ol>

<h2>Part 2: How to Fix Liquid Detected in USB-C or Lightning Connector</h2>
<p>When iOS displays <strong>Charging Not Available — Liquid has been detected in the Lightning/USB-C connector</strong>, the port controller just detected conductive leakage across the high-speed or accessory-detect pins. Even a drop of rain, gym sweat, steam from a hot shower, or salty coastal mist bridges those 0.5mm-pitched pins.</p>

<div class="callout">
<strong>Critical Warning:</strong> The moment you see the Liquid Detected popup, <strong>unplug both ends of the cable immediately</strong>. Applying even 5V across wet copper-gold contacts causes rapid galvanic corrosion (electrolysis), turning Pin 4 on a Lightning cable black within seconds and potentially burning the iPhone's Hydra/Ace3 USB-PD charging controller on the logic board.
</div>

<h3>The Safe, Apple-Verified Drying Protocol</h3>
<ol>
  <li><strong>Unplug and Power Down (If Heavily Wet):</strong> Disconnect the charging cable and turn off the iPhone if it was submerged or splashed heavily.</li>
  <li><strong>Gravity Drain:</strong> Hold the iPhone upright with the USB-C or Lightning port facing <strong>straight down</strong> and tap the bottom edge gently against your open palm to shake out trapped droplets.</li>
  <li><strong>Active Cool Airflow:</strong> Set the iPhone on a dry microfiber cloth in a ventilated spot, or point a standard desk fan directly toward the port opening for <strong>30 to 60 minutes</strong>. Continuous room-temperature airflow evaporates water inside the recessed USB-C tongue far faster than still air.</li>
  <li><strong>Wait Before Testing:</strong> Try plugging in a dry, known-good cable after at least 30–60 minutes. If the alert returns, hidden moisture remains deep behind the USB-C gasket seal—leave the phone in a dry room (or inside a sealed pouch alongside fresh food-grade <strong>silica gel packets</strong>, never loose powder) for up to <strong>24 hours</strong>.</li>
  <li><strong>Use Dry Wireless Charging as a Safe Bridge:</strong> As long as the rear glass is dry, you can safely top up your battery on a Qi2 or MagSafe pad while waiting a full day for the wired port to finish drying.</li>
</ol>

<h3>Four Drying Myths That Permanently Damage iPhones</h3>
<ul>
  <li><strong>Never Put Your iPhone in Uncooked Rice:</strong> Rice absorbs ambient moisture very slowly while shedding fine starch powder and dust. When starch hits remaining moisture inside a USB-C port or speaker grille, it hardens into crusty residue that blocks pins and ruins acoustic meshes.</li>
  <li><strong>Never Use a Hairdryer, Heat Gun, or Oven:</strong> Hot air softens the internal waterproof butyl adhesives rated for <a href="/tech/ip68-vs-ip69-smartphone-waterproofing-standards-tested">IP68 smartphone ingress protection seals</a>, warps OLED polarizer layers, and can push liquid vapor deeper inside the chassis where it condenses on the logic board.</li>
  <li><strong>Never Blast Compressed Air Cans Into the Port:</strong> High-pressure air jets force water past the rubber O-ring around the port collar directly onto internal flex cables.</li>
  <li><strong>Never Poke Cotton Swabs or Paper Towels Into USB-C Ports:</strong> Unlike older Lightning ports (which are hollow cavities with flat bottom pins), USB-C ports feature a fragile central silicon/fiberglass wafer ("tongue") surrounded by delicate spring pins. Stuffing cotton inside bends the tongue and leaves fibers trapped behind it.</li>
</ul>

<h2>Part 3: False Positives — Dirty Ports, Salt Residue, and Corroded Cables</h2>
<p>What if your iPhone has been dry for days and still throws <strong>Liquid Detected</strong> every time you plug in? Three physical issues trigger false moisture alerts:</p>

<h3>1. Inspect Lightning Pin 4 and USB-C Contacts Under Bright Light</h3>
<p>Grab a flashlight and inspect the gold fingers on your Lightning plug (specifically <strong>Pin 4</strong>, the power/Vbus pin fourth from the left) or peer inside the USB-C plug and iPhone socket. If you see blackened, pitted, or green crusty oxidation, sweat or moisture previously sparked there. A burned cable plug shorts the sense pins on every iPhone it touches—discard that cable immediately.</p>

<p>On the iPhone port itself, lint packed with skin oils absorbs ambient humidity on rainy days and acts like a damp sponge across pins. Power the iPhone completely OFF, use a clean, dry <strong>wooden or plastic toothpick</strong> (never metal paperclips or needles, which short pins!), and gently sweep around the outer walls of the cavity—avoiding scraping the center USB-C wafer—to lift compacted pocket lint out. We cover similar connector hygiene techniques in our <a href="/how-to/how-to-fix-android-phone-not-charging-usb-c-port-moisture-lint">USB-C port lint and moisture cleaning guide</a>.</p>

<h3>2. Test With an MFi or USB-IF Certified Cable + Clean PD Brick</h3>
<p>Cheap gas-station cables often omit proper 5.1kΩ CC pull-down resistors or use poorly regulated eMarker chips that trip Apple's leakage thresholds. Understanding how <a href="/tech/usb-c-power-delivery-epr-240w-emark-chips-cable-physics-explained">USB-C Power Delivery and eMarker chips negotiate voltage</a> explains why swapping to a genuine Apple cable, Anker, Belkin, or UGREEN USB-IF/MFi-certified cord resolves nearly half of recurring "false" liquid alerts. Plug into a reliable, grounded 20W–30W USB-PD wall adapter rather than an ungrounded laptop port, a sketchy public USB kiosk, or a noisy 12V car inverter whose voltage ripple tricks port sense circuitry. If you notice Charging On Hold triggers repeatedly on one specific high-wattage multi-port GaN brick while another 20W charger stays cool, replace the noisy adapter—unstable 9V/15V PDO handshakes increase PMIC conversion heat inside the iPhone.</p>

<h3>3. Hard-Reboot iOS to Clear a Stuck Accessory Daemon</h3>
<p>Rarely, the iOS <code>accessoryd</code> hardware daemon latches into a tripped state even after the port dries completely. Perform a hardware force restart (does not erase any data): quickly press and release <strong>Volume Up</strong>, quickly press and release <strong>Volume Down</strong>, then press and hold the <strong>Side Power button</strong> for ~10–15 seconds until the Apple logo reappears. Once booted, test a dry certified cable.</p>

<h2>When to Visit Apple or an Authorized Repair Technician</h2>
<p>If your iPhone still triggers <strong>Liquid Detected</strong> across three different certified cables and two wall bricks after 24 hours of drying—or if you notice green corrosion inside the port pins, a tripped red Liquid Contact Indicator (LCI) inside the SIM tray slot (on SIM-tray models), or charging that stops completely even wirelessly—the USB-C/Lightning flex assembly or the charging IC on the logic board likely suffered salt-water corrosion. At that point, do not keep forcing <em>Emergency Override</em>; have a technician clean the port ultrasonically or replace the modular dock flex before permanent motherboard shorting occurs.</p>
""",
    },
    {
        "id": 539,
        "slug": "how-to-fix-iphone-sos-only-no-service-esim-carrier-settings-reset",
        "title": "How to Fix iPhone Stuck on SOS Only or No Service Without Wiping Data (2026)",
        "metaTitle": "Fix iPhone SOS Only or No Service on eSIM & SIM (2026)",
        "metaDescription": "iPhone stuck on SOS Only, No Service, or Searching? Fix eSIM drops, run Modem Firmware and IMEI checks, update Carrier Settings, and reset network caches.",
        "metaKeywords": "iphone stuck on sos only, iphone no service fix without losing data, esim sos only fix iphone, iphone carrier settings update, iphone modem firmware blank imei check, reset network settings iphone, iphone 5g standalone no service fix",
        "excerpt": "Seeing SOS Only or No Service in your iPhone status bar cuts off calls, OTP texts, and mobile data right when you need them. Whether triggered by a stalled 5G tower handoff, an unactivated eSIM line, an outdated Carrier Settings bundle, or a corrupted CommCenter network cache, you rarely need to factory-reset your phone. This diagnostic guide shows how to run a zero-wipe Modem Firmware and IMEI hardware check first, toggle eSIM lines and 5G Auto/LTE modes safely, force a Carrier Settings update, and execute a targeted Reset Network Settings without touching photos or apps.",
        "description": "Step-by-step troubleshooting guide to fixing an iPhone stuck on SOS Only, No Service, or Searching on eSIM and physical SIM cards without erasing your personal data. Learn what SOS Only indicates about cellular tower registration versus baseband modem failure, verify your Modem Firmware, EID, and IMEI using dialer code *#06# before making irreversible mistakes, toggle eSIM lines and switch 5G On to LTE to bypass stalled tower handoffs, trigger silent Carrier Settings IPCC bundle updates over Wi-Fi, audit VPN profiles blocking IMS/VoLTE registration, and safely clear corrupted CommCenter caches using Reset Network Settings.",
        "publishedAt": "2026-12-07T07:00:00.000Z",
        "updatedAt": "2026-12-07T07:00:00.000Z",
        "category": {"name": "How-To", "slug": "how-to"},
        "tags": ["iPhone", "eSIM", "iOS", "Cellular", "Troubleshooting"],
        "author": {"name": "Aditya Yogi", "slug": "aditya-yogi"},
        "altImage": "iPhone SOS Only and No Service cellular recovery pipeline checking baseband Modem Firmware, eSIM line toggle, and Carrier Settings update",
        "faq": [
            {
                "title": "What is the difference between SOS Only and No Service on an iPhone?",
                "description": "SOS Only means your iPhone's cellular radio works and detects nearby cell towers from other carriers for emergency 112/911 calls, but your own SIM or eSIM failed to authenticate with your home carrier. No Service means the phone either has zero RF signal, cannot read the physical SIM card, or has a baseband modem failure."
            },
            {
                "title": "Should I delete my eSIM to fix SOS Only?",
                "description": "Never tap Delete eSIM unless you already have a fresh replacement QR code or carrier app re-download ready! Deleting an active eSIM immediately destroys the cryptographic profile on the eUICC chip, leaving you completely offline until your carrier provisions a new eSIM."
            },
            {
                "title": "Does Reset Network Settings delete my photos, apps, or eSIM?",
                "description": "No. Reset Network Settings keeps all photos, apps, messages, and your installed eSIM profiles intact. It only clears saved Wi-Fi passwords, Bluetooth pairings, custom VPN/APN configurations, and corrupted cellular CommCenter caches."
            },
            {
                "title": "Why should I check Modem Firmware before doing Erase All Content and Settings?",
                "description": "If Settings > General > About > Modem Firmware is completely blank, the cellular baseband hardware has failed or disconnected from the logic board. If you factory-erase an iPhone with a dead baseband, iOS Setup Assistant will fail Apple Activation and permanently lock you on the Hello screen."
            },
            {
                "title": "Why does switching Voice & Data from 5G to LTE fix SOS Only?",
                "description": "On networks rolling out 5G Standalone (SA) or experiencing overloaded 5G mid-band sectors, the iPhone modem can stall mid-handshake while registering IMS/VoLTE voice channels. Dropping to LTE forces registration on mature, wide-coverage 4G anchor bands and restores calls immediately."
            }
        ],
        "svg_badge": "IPHONE CELLULAR",
        "svg_title_1": "Fix iPhone SOS Only &",
        "svg_title_2": "No Service Without Wiping",
        "svg_sub_1": "Triage baseband Modem Firmware, toggle eSIM lines, force Carrier Settings",
        "svg_sub_2": "updates, fix 5G handoffs, and reset network caches with zero data loss.",
        "svg_cards": [
            {
                "title": "Modem Check",
                "sub": "Hardware triage",
                "b1": "Dial *#06# for IMEI / EID",
                "b2": "Verify Modem Firmware exists",
                "b3": "Never wipe if firmware blank",
            },
            {
                "title": "eSIM & Radio",
                "sub": "Zero-wipe toggles",
                "b1": "Cycle Turn On This Line",
                "b2": "Switch 5G Auto to LTE test",
                "b3": "Force Carrier Settings update",
            },
            {
                "title": "Cache Reset",
                "sub": "Clean CommCenter",
                "b1": "Audit rogue VPN / DNS apps",
                "b2": "Reseat physical SIM cleanly",
                "b3": "Run Reset Network Settings",
            },
        ],
        "diagram_title": "iPhone SOS Only & No Service Zero-Data-Loss Triage Flow",
        "diagram_subtitle": "Verify baseband health before touching eSIM profiles, Carrier bundles, or Network Settings",
        "diagram_takeaway": "Always verify Modem Firmware is populated first; never delete an eSIM without a replacement QR.",
        "diagram_steps": [
            {
                "title": "1. Baseband Audit",
                "line1": "Check About > Modem Firmware",
                "line2": "Dial *#06# to confirm IMEI",
                "metric": "Rule out dead RF hardware",
            },
            {
                "title": "2. Radio & 5G Fix",
                "line1": "Toggle Airplane Mode 30 sec",
                "line2": "Switch Voice & Data to LTE",
                "metric": "Bypass stalled 5G handoff",
            },
            {
                "title": "3. eSIM & Carrier",
                "line1": "Toggle Turn On This Line",
                "line2": "Open About on Wi-Fi for IPCC",
                "metric": "Pull Carrier bundle",
            },
            {
                "title": "4. Network Reset",
                "line1": "Disable conflicting VPNs",
                "line2": "Reset Network Settings only",
                "metric": "Preserves apps & eSIMs",
            },
        ],
        "html": r"""
<p>Few smartphone glitches are as disruptive as glancing at your iPhone status bar and seeing <strong>SOS Only</strong>, <strong>No Service</strong>, or an endless <strong>Searching...</strong> spinner. Before you panic, erase your phone, or delete your eSIM profile, understand that SOS Only almost always indicates a <em>provisioning, radio-handoff, or carrier bundle issue</em> rather than dead hardware. In this zero-data-loss troubleshooting guide, you will learn how to check your baseband Modem Firmware and IMEI first to avoid an activation brick, toggle eSIM lines and 5G/LTE modes cleanly, force a silent Carrier Settings update, and safely clear corrupted CommCenter caches without erasing photos or apps.</p>

<h2>SOS Only vs. No Service vs. Searching: What Each Status Tells You</h2>
<p>Knowing the exact difference between Apple's cellular states immediately narrows down whether your problem lives on the cell tower, your SIM/eSIM profile, iOS software, or your motherboard:</p>

<table>
  <thead>
    <tr>
      <th>Status Bar Indicator</th>
      <th>What the Baseband Radio Sees</th>
      <th>Most Likely Culprits</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>SOS Only</strong> (iOS 16–19+)</td>
      <td>RF transceiver hears nearby towers (roaming PLMN for 112/911 works), but home carrier authentication failed</td>
      <td>Carrier outage, unpaid/suspended line, stalled 5G SA/VoNR handoff, unprovisioned eSIM, or outdated Carrier Settings</td>
    </tr>
    <tr>
      <td><strong>No Service</strong></td>
      <td>Zero usable cellular signal, physical SIM failed to initialize, or RF front-end cannot camp on any band</td>
      <td>Dead physical SIM card, dirty SIM contacts, dead-zone basement/elevator, or loose SIM tray</td>
    </tr>
    <tr>
      <td><strong>Searching...</strong> (stuck indefinitely)</td>
      <td>iOS <code>CommCenter</code> daemon repeatedly polling a non-responsive baseband modem or corrupted network state</td>
      <td>Crashed cellular daemon after iOS update, or damaged baseband IC / solder pad after a hard drop</td>
    </tr>
  </tbody>
</table>

<figure class="my-6"><img src="/posts/how-to-fix-iphone-sos-only-no-service-esim-carrier-settings-reset-diagram.svg" alt="iPhone SOS Only and No Service recovery workflow verifying Modem Firmware, eSIM line toggles, and Reset Network Settings" width="1200" height="460" /><figcaption>Zero-data-loss cellular recovery sequence: verify baseband Modem Firmware and IMEI before toggling eSIM lines, switching 5G/LTE, updating Carrier Settings, or resetting network caches.</figcaption></figure>

<h2>Step 1: Run the Mandatory 30-Second Baseband &amp; IMEI Hardware Check</h2>
<p>Never start troubleshooting by tapping <em>Erase All Content and Settings</em>. If your iPhone suffered a drop or water exposure and the cellular modem hardware died, wiping the phone will trap it on Apple's Activation screen indefinitely.</p>

<ol>
  <li>Open <strong>Settings &gt; General &gt; About</strong> and scroll down to inspect <strong>Modem Firmware</strong>, <strong>IMEI</strong>, and <strong>EID</strong>.</li>
  <li>Alternatively, open the Phone keypad and dial <code>*#06#</code>. A healthy iPhone immediately pops up a screen displaying barcodes for your EID, IMEI, and IMEI2.</li>
  <li><strong>Critical Diagnostic Result:</strong>
    <ul>
      <li>If <strong>Modem Firmware</strong> shows a version string (such as <code>2.20.05</code> or <code>3.04.00</code>) and <code>*#06#</code> displays your IMEI numbers, your hardware modem is alive—proceed through Steps 2–6 below.</li>
      <li>If <strong>Modem Firmware is completely blank</strong>, there is a yellow exclamation triangle in the status bar ("Cellular Update Failed"), or <code>*#06#</code> does nothing at all, the baseband chip or PMIC has lost communication with the CPU. Software resets cannot fix this; back up your data immediately over Wi-Fi/USB and book a hardware diagnostic at an Apple Store or authorized repair center.</li>
    </ul>
  </li>
</ol>

<h2>Step 2: Cycle Airplane Mode, Toggle Your eSIM Line, and Force LTE</h2>
<p>If your Modem Firmware and IMEI are intact, force the baseband to tear down its stale tower registration and perform a fresh authentication handshake:</p>

<ol>
  <li><strong>True Airplane Mode Cycle:</strong> Open Control Center or Settings, turn <strong>Airplane Mode ON</strong>, wait a full <strong>30 seconds</strong> (so the tower drops your device's temporary TMSI session), then turn Airplane Mode <strong>OFF</strong>.</li>
  <li><strong>Toggle Your eSIM or Physical SIM Line:</strong> Go to <strong>Settings &gt; Cellular</strong> (or <strong>Mobile Service</strong>). Tap your active SIM/eSIM line under <em>SIMs</em>, toggle <strong>Turn On This Line</strong> to <strong>OFF</strong>, wait 15 seconds, and toggle it back <strong>ON</strong>. This forces the eUICC chip to re-read cryptographic authentication keys without deleting your eSIM! (To understand how remote eUICC provisioning works under the hood, read our deep dive on <a href="/tech/esim-architecture-sgp22-gsma-remote-provisioning-explained">eSIM SGP.22 and eUICC architecture</a>.)</li>
  <li><strong>Switch Voice &amp; Data From 5G to LTE:</strong> Inside <strong>Settings &gt; Cellular &gt; [Your Line] &gt; Voice &amp; Data</strong>, switch from <em>5G On</em> or <em>5G Auto</em> to <strong>LTE</strong>. Why? On carriers deploying newer 5G Standalone (SA) cores—see our comparison of <a href="/tech/5g-sa-vs-nsa-india-jio-airtel-architecture-explained">5G SA vs. NSA architecture and VoNR battery impact</a>—an overloaded 5G cell can accept initial RF attach while silently dropping VoNR/IMS voice registration, leaving your iPhone stuck on <em>SOS Only</em>. Locking onto LTE for 60 seconds often restores full bars and calling instantly.</li>
  <li><strong>Test Manual Carrier Selection &amp; Data Roaming:</strong> Go to <strong>Settings &gt; Cellular &gt; [Your Line] &gt; Network Selection</strong>, turn <strong>Automatic OFF</strong>, wait 30–45 seconds for nearby networks to scan, and manually select your carrier (or toggle Automatic back on). If you use a travel eSIM or an MVNO carrier that relies on domestic partner towers, also ensure <strong>Data Roaming</strong> is turned <strong>ON</strong> for that line.</li>
</ol>

<div class="callout">
<strong>Never Tap Delete eSIM Unless You Have a Replacement Ready:</strong> In Settings &gt; Cellular, the red <strong>Delete eSIM</strong> button erases your carrier profile from the phone's hardware secure element. Unless your carrier portal or app can issue a brand-new QR code over Wi-Fi right now, deleting the eSIM will leave you stranded without service until you visit a store or verify identity with support.
</div>

<h2>Step 3: Check for Dual-SIM Conflicts and Carrier Settings (IPCC) Updates</h2>
<p>If you recently added a second travel eSIM or migrated numbers, check how iOS handles Dual-SIM Dual-Standby (DSDS) radio sharing—explained in our guide on <a href="/tech/dsda-dual-sim-dual-active-vs-dsds-transceiver-architecture">DSDA vs. DSDS cellular transceiver architecture</a>. Having two profiles assigned to overlapping default voice/data slots, or leaving a dead expired eSIM active, frequently stalls registration on the primary line. Temporarily turn off the secondary line under <strong>Settings &gt; Cellular</strong> to test your main number solo.</p>

<p>Next, pull any pending <strong>Carrier Settings Update</strong> (Apple's silent <code>.ipcc</code> bundle that updates APN endpoints, IMS VoLTE/VoWiFi servers, and 5G band tables):</p>
<ol>
  <li>Connect your iPhone to a working <strong>Wi-Fi network</strong>.</li>
  <li>Open <strong>Settings &gt; General &gt; About</strong> and leave the screen open for <strong>20 to 30 seconds</strong>.</li>
  <li>If a newer carrier bundle exists, an alert pops up saying <em>Carrier Settings Update: New settings are available. Would you like to update them now?</em> Tap <strong>Update</strong>.</li>
  <li>Also check <strong>Settings &gt; General &gt; Software Update</strong>. Apple routinely bundles critical baseband firmware patches inside minor point releases (e.g., iOS 18.x.1) specifically to fix regional SOS Only carrier bugs.</li>
</ol>

<h2>Step 4: Inspect Physical SIM Cards and Active VPN / DNS Profiles</h2>
<p>If you use a physical nano-SIM card rather than an eSIM, a hairline crack on the SIM substrate or oxidized brass contacts causes intermittent <em>No Service</em> and <em>SIM Failure</em> loops:</p>
<ul>
  <li>Power the iPhone off, eject the SIM tray using a proper SIM tool, inspect the metallic chip for scratches or moisture, gently wipe the gold pads with a dry lint-free microfiber cloth, and re-seat it firmly so the notched corner sits flush.</li>
  <li><strong>Cross-Test the SIM:</strong> Insert your SIM into a spare unlocked phone (or insert a friend's working SIM into your iPhone). If your SIM shows <em>No Service</em> in a second phone, your physical SIM card failed or your carrier suspended/swapped the line—request a SIM replacement or eSIM conversion immediately (and if you migrate numbers across ecosystems later, bookmark our <a href="/how-to/how-to-transfer-esim-between-android-phones">eSIM transfer guide</a>).</li>
  <li><strong>Audit Conflicting VPNs and MDM Profiles:</strong> Go to <strong>Settings &gt; General &gt; VPN &amp; Device Management</strong>. Certain aggressive VPN kill-switches, ad-blocking local VPN profiles, or expired corporate MDM profiles block carrier IMS/Wi-Fi Calling handshakes or corrupt DNS routing after a tower switch. Toggle the VPN off (or delete unused profiles) and re-test cellular data. (If your cellular shows full bars yet websites fail to load, see our related troubleshooting guide on <a href="/how-to/how-to-fix-android-mobile-data-not-working-5g-connected-no-internet">fixing 5G connected with no internet via APN and DNS checks</a>—the exact same APN/IPv6 concepts apply on iOS!)</li>
</ul>

<h2>Step 5: Run Reset Network Settings (Zero App or Photo Loss)</h2>
<p>When individual toggles fail because the iOS <code>CommCenter</code> preference plist or cellular keybag is corrupted, <strong>Reset Network Settings</strong> wipes every stale cellular cache cleanly without touching your photos, apps, messages, or stored eSIMs:</p>

<ol>
  <li>Open <strong>Settings &gt; General &gt; Transfer or Reset iPhone</strong>.</li>
  <li>Tap <strong>Reset</strong> (do <em>not</em> tap Erase All Content and Settings!).</li>
  <li>Select <strong>Reset Network Settings</strong> and enter your passcode.</li>
  <li>Wait roughly 60 seconds for the iPhone to reboot and re-negotiate a completely fresh cellular attach, IMS VoLTE/VoWiFi registration, and APN profile with your carrier's towers.</li>
  <li>Rejoin your Wi-Fi network (note: saved Wi-Fi passwords and Bluetooth devices are cleared by this reset unless synced via iCloud Keychain on another Apple device).</li>
</ol>

<h2>Step 6: Check Live Signal Metrics in Field Test Mode &amp; Enable Wi-Fi Calling</h2>
<p>If your iPhone intermittently drops between <em>1 bar</em> and <em>SOS Only</em> inside your home or office, verify actual radio signal strength instead of relying on simplified status-bar icons. Open the Phone app, dial <code>*3001#12345#*</code>, and press Call to launch Apple's hidden <strong>Field Test Mode</strong> dashboard.</p>

<ul>
  <li><strong>Inspect RSRP &amp; Serving Cell Info:</strong> Look under <em>LTE &gt; Serving Cell Meas</em> or <em>5G &gt; NR ConnectionStats</em> for <code>rsrp0</code>. A healthy indoor signal sits between <code>-75 dBm</code> and <code>-100 dBm</code>. If your RSRP reads worse than <code>-118 dBm</code>, your building is blocking cellular frequencies—no iOS reset can manufacture tower coverage.</li>
  <li><strong>Turn On Wi-Fi Calling as a Dead-Zone Lifeline:</strong> Go to <strong>Settings &gt; Cellular &gt; [Your Line] &gt; Wi-Fi Calling</strong> and toggle <strong>Wi-Fi Calling on This iPhone</strong> ON. Once your carrier registers IMS over Wi-Fi, your iPhone receives calls, bank OTP SMS messages, and emergency routing cleanly even in zero-signal basements.</li>
  <li><strong>Confirm Date &amp; Time Are Set Automatically:</strong> Under <strong>Settings &gt; General &gt; Date &amp; Time</strong>, enable <strong>Set Automatically</strong>. If the system clock drifts by several minutes, TLS handshakes with your carrier's SM-DP+ eSIM server and IMS registration fail silently.</li>
</ul>

<h2>Step 7: Contact Your Carrier With Exact Technical Identifiers</h2>
<p>If your iPhone has healthy Modem Firmware, clean Reset Network Settings, good RSRP signal outdoors, and still sits on <strong>SOS Only</strong>, the block is almost certainly on your carrier's HLR/HSS provisioning server—for instance, an incomplete port-in, an eSIM locked to an old EID, a billing suspension, or an IMEI block.</p>

<p>Call carrier support from a second phone and give them three exact values from <strong>Settings &gt; General &gt; About</strong>: your <strong>IMEI</strong> (or IMEI2 if the eSIM is on slot 2), your <strong>EID</strong> (32-digit eSIM chip ID), and the line's <strong>ICCID</strong>. Ask the agent specifically to <em>"refresh network provisioning / re-push the IMS and eSIM profile to my current EID and IMEI"</em>—then toggle Airplane Mode once more after they confirm the push completes.</p>
""",
    },
    {
        "id": 540,
        "slug": "how-to-free-up-icloud-storage-stop-paywall-without-losing-photos",
        "title": "How to Free Up 5GB iCloud Storage and Stop Upgrade Alerts Without Losing Photos (2026)",
        "metaTitle": "Free Up iCloud Storage Without Losing Photos (2026 Guide)",
        "metaDescription": "iCloud Storage Full warning nagging you daily? Free up 5GB without deleting photos by trimming Backups, WhatsApp bloat, Messages, and Mail safely.",
        "metaKeywords": "free up icloud storage without deleting photos, icloud storage full stop paywall, stop icloud backup taking space, remove whatsapp from icloud backup, download icloud photos before turning off, clear messages in icloud storage, icloud mail cleanup attachments",
        "excerpt": "Apple's free 5GB iCloud tier fills up almost immediately, triggering relentless iCloud Storage Full popups and pausing WhatsApp or device backups. Worse, blindly toggling off iCloud Photos when Optimize iPhone Storage is active can leave low-resolution thumbnails behind or permanently wipe originals. This practical guide shows you how to reclaim gigabytes of iCloud space safely without losing a single photo by trimming bloated device backups, eliminating WhatsApp double-backups, offloading full-resolution originals to your Mac, PC, or private self-hosted vault, purging multi-gigabyte Messages videos, and clearing iCloud Mail and Recently Deleted trash.",
        "description": "Step-by-step guide to reclaiming Apple's free 5GB iCloud storage quota and stopping monthly upgrade paywall alerts without risking photo loss. Learn why turning off iCloud Photos prematurely removes originals when Optimize iPhone Storage is enabled, how to verify local originals or export full-resolution HEIC and MOV archives cleanly via USB or privacy.apple.com, how to shrink multi-gigabyte iCloud Backups by excluding old devices and streaming app caches, how to stop WhatsApp from consuming double iCloud space, how to run free encrypted Finder or Apple Devices PC backups, and how to purge oversized Messages videos and 30-day Recently Deleted folders.",
        "publishedAt": "2026-12-07T06:50:00.000Z",
        "updatedAt": "2026-12-07T06:50:00.000Z",
        "category": {"name": "How-To", "slug": "how-to"},
        "tags": ["iCloud", "iPhone", "Storage", "Backup", "Photos"],
        "author": {"name": "Aditya Yogi", "slug": "aditya-yogi"},
        "altImage": "iCloud 5GB storage cleanup workflow showing safe photo original preservation, backup trimming, and Messages purge",
        "faq": [
            {
                "title": "If I turn off iCloud Photos on my iPhone, will my photos be deleted?",
                "description": "It depends on your iCloud Photos setting. If Optimize iPhone Storage was enabled, your phone only holds tiny thumbnails—turning off sync immediately drops cloud-only originals unless you choose Download Photos & Videos first and wait for full-resolution files to finish downloading over Wi-Fi."
            },
            {
                "title": "Why does WhatsApp still eat my iCloud storage even when iCloud Photos is off?",
                "description": "WhatsApp stores its own encrypted CloudKit chat backup inside iCloud Drive AND gets included inside your general iPhone iCloud Backup if enabled there—effectively double-counting gigabytes of chat videos unless you trim WhatsApp media and switch to local encrypted PC/Mac backups."
            },
            {
                "title": "I deleted 3 GB of files and videos from iCloud, so why does it still say 5 GB Full?",
                "description": "Deleted items in iCloud Photos, iCloud Drive, and iCloud Mail move to a 30-day Recently Deleted or Trash folder that continues counting against your 5 GB quota until you manually open Recently Deleted and tap Delete All."
            },
            {
                "title": "Is it safe to delete an old iPhone or iPad backup in iCloud?",
                "description": "Yes, as long as you no longer use that old device or need to restore from it. Old backups from devices you sold or upgraded years ago routinely sit at 2 GB to 4 GB inside iCloud Storage, silently eating most of your free 5 GB tier."
            },
            {
                "title": "What is the best free alternative if I still want automatic photo backups without paying Apple?",
                "description": "You can back up your iPhone locally to a Windows PC or Mac via USB using encrypted Finder or Apple Devices backups for free, or run an open-source self-hosted photo server like Immich or Nextcloud on an old PC or NAS so originals sync automatically over home Wi-Fi."
            }
        ],
        "svg_badge": "ICLOUD CLEANUP",
        "svg_title_1": "Free Up Full 5GB iCloud",
        "svg_title_2": "Without Losing Your Photos",
        "svg_sub_1": "Reclaim gigabytes by trimming iCloud Backups, WhatsApp double-counts,",
        "svg_sub_2": "Messages video attachments, and safely exporting full-res photo originals.",
        "svg_cards": [
            {
                "title": "Audit Quota",
                "sub": "Find space hogs",
                "b1": "Check iCloud > Account Storage",
                "b2": "Delete old sold-device backups",
                "b3": "Empty 30-day Recently Deleted",
            },
            {
                "title": "Save Photos",
                "sub": "Zero data loss",
                "b1": "Check Optimize vs Originals",
                "b2": "Download or export full HEIC",
                "b3": "Move to PC or Immich vault",
            },
            {
                "title": "Trim Bloat",
                "sub": "Stop 5GB paywall",
                "b1": "Uncheck heavy apps in Backup",
                "b2": "Prune WhatsApp forwarded video",
                "b3": "Purge Messages & Mail >5MB",
            },
        ],
        "diagram_title": "Lossless 5GB iCloud Storage Recovery & Offload Architecture",
        "diagram_subtitle": "Reclaiming cloud quota safely while guaranteeing 100% full-resolution photo preservation",
        "diagram_takeaway": "Always confirm full-res local originals or external exports BEFORE toggling off iCloud Photos.",
        "diagram_steps": [
            {
                "title": "1. Quota Breakdown",
                "line1": "Audit iCloud Backup, Photos,",
                "line2": "WhatsApp, Messages & Mail",
                "metric": "Target top 2 space hogs",
            },
            {
                "title": "2. Preserve Photos",
                "line1": "Switch to Keep Originals or",
                "line2": "Export via USB/privacy.apple",
                "metric": "Keep full-res originals",
            },
            {
                "title": "3. Trim Backups",
                "line1": "Drop old devices & media apps",
                "line2": "Cut WhatsApp video bloat",
                "metric": "Reclaim 2 GB - 4 GB fast",
            },
            {
                "title": "4. Purge Trash",
                "line1": "Clear Messages large videos",
                "line2": "Empty Recently Deleted bins",
                "metric": "Drop quota below 2 GB",
            },
        ],
        "html": r"""
<p>Apple's 5 GB free iCloud tier has not increased in over a decade, yet modern 48-megapixel HEIC photos, 4K Dolby Vision videos, and multi-gigabyte WhatsApp threads fill 5 GB in days. When that happens, iOS bombards you with <strong>iCloud Storage Full</strong> popups and stalls backups. Worse, rushing to turn off iCloud Photos can silently leave low-resolution thumbnails behind if you do not protect your originals first. In this step-by-step guide, you will learn how to reclaim gigabytes of iCloud space safely—without losing a single photo—by pruning bloated device backups, eliminating WhatsApp double-backups, offloading originals cleanly, and purging Messages and Mail bloat.</p>

<h2>Step 1: Audit What Actually Consumes Your 5 GB iCloud Quota</h2>
<p>Before deleting anything, check the exact byte breakdown inside Apple's cloud servers (note: <strong>iCloud Storage</strong> is completely separate from your iPhone's internal NAND storage—if your phone's local disk is also bloated, see our guide on <a href="/how-to/how-to-fix-iphone-storage-system-data-bloated-clear-cache">clearing bloated iPhone System Data safely</a>):</p>

<ol>
  <li>Open <strong>Settings &gt; [Your Name] &gt; iCloud</strong> and tap <strong>Storage</strong> (or <strong>Manage Account Storage</strong> on older iOS).</li>
  <li>Write down the top three categories eating your 5 GB bar. On 90% of iPhones, the offenders follow this pattern:</li>
</ol>

<table>
  <thead>
    <tr>
      <th>iCloud Category</th>
      <th>Why It Explodes Past 5 GB</th>
      <th>Safe Cleanup Strategy (Zero Photo Loss)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Backups (iCloud Backup)</strong></td>
      <td>Includes backups of old sold iPhones/iPads plus gigabytes of app data</td>
      <td>Delete old device backups; uncheck streaming/gaming/cloud-synced apps; back up via USB to Mac/PC</td>
    </tr>
    <tr>
      <td><strong>Photos (iCloud Photos)</strong></td>
      <td>Raw 4K video clips &amp; Live Photos fill 5 GB instantly</td>
      <td>Download/export full-res originals locally or to SSD/Immich first, then disable iCloud Photos sync</td>
    </tr>
    <tr>
      <td><strong>WhatsApp</strong></td>
      <td>Group videos + CloudKit backup container</td>
      <td>Purge forwarded videos inside WhatsApp, disable <em>Include Videos</em>, and enable encrypted local backup</td>
    </tr>
    <tr>
      <td><strong>Messages in iCloud</strong></td>
      <td>Years of SMS/iMessage video attachments</td>
      <td>Delete top oversized video attachments via iPhone Storage &gt; Messages &gt; Review Large Attachments</td>
    </tr>
    <tr>
      <td><strong>iCloud Mail &amp; Drive</strong></td>
      <td>Large PDF/ZIP attachments &amp; 30-day Trash</td>
      <td>Search <code>has:attachment larger:5M</code> at icloud.com/mail and empty Trash / Recently Deleted</td>
    </tr>
  </tbody>
</table>

<figure class="my-6"><img src="/posts/how-to-free-up-icloud-storage-stop-paywall-without-losing-photos-diagram.svg" alt="iCloud 5GB storage cleanup diagram showing quota breakdown, safe photo original preservation, backup trimming, and trash purge" width="1200" height="460" /><figcaption>Lossless iCloud cleanup architecture: verify local full-resolution photos before disabling sync, prune redundant device backups, trim WhatsApp and Messages videos, and flush 30-day Recently Deleted folders.</figcaption></figure>

<h2>Step 2: Delete Old Device Backups and Shrink Your Active iCloud Backup</h2>
<p>This single step frees <strong>2 GB to 4 GB</strong> in under two minutes with zero impact on your current photos:</p>

<ol>
  <li>Go to <strong>Settings &gt; [Your Name] &gt; iCloud &gt; Storage &gt; Backups</strong>.</li>
  <li>Look at the device list. If you see backups labeled with an old iPhone or iPad you sold, traded in, or wiped years ago, tap that old device and select <strong>Delete &amp; Turn Off Backup</strong>.</li>
  <li>Tap your <strong>current iPhone (This iPhone)</strong> and wait a few seconds for the <em>Next Backup Size</em> and per-app toggle list to populate.</li>
  <li>Toggle <strong>OFF</strong> any massive apps that already store their own data on external servers or aren't critical to restore from iCloud—for example: <em>Spotify, YouTube, Netflix, Google Photos, Telegram, Gmail, Outlook, games</em>, and duplicate photo editors.</li>
</ol>

<p>Even better: if you own a Windows PC or Mac, disable <strong>Back Up This iPhone</strong> to iCloud completely and switch to free, encrypted local USB backups via <strong>Finder</strong> (macOS) or the <strong>Apple Devices</strong> app (Windows). An encrypted local backup preserves every photo, Health record, Wi-Fi password, and Keychain entry onto your computer's SSD with zero 5 GB paywalls.</p>

<h2>Step 3: How to Move Photos Out of iCloud WITHOUT Losing Originals</h2>
<p>This is where most people accidentally lose memories. Read this carefully before touching the iCloud Photos switch.</p>

<p>Open <strong>Settings &gt; [Your Name] &gt; iCloud &gt; Photos</strong> and check which checkmark is active:</p>
<ul>
  <li>If <strong>Download and Keep Originals</strong> is checked, your iPhone already holds 100% full-resolution HEIC/MOV files locally.</li>
  <li>If <strong>Optimize iPhone Storage</strong> is checked, your iPhone only holds compressed ~200 KB thumbnails for older photos while the full-resolution originals live exclusively in Apple's cloud!</li>
</ul>

<div class="callout">
<strong>Golden Rule for Photo Safety:</strong> Never turn off <em>Sync this iPhone</em> (iCloud Photos) while <em>Optimize iPhone Storage</em> is active unless you first verify every original is downloaded locally or exported externally. Turning it off prematurely leaves you with missing originals on the phone, and deleting photos from the iPhone while sync is still ON deletes them from iCloud too!
</div>

<h3>Method A: Download Originals Back to Your iPhone (If You Have Enough Phone Storage)</h3>
<ol>
  <li>Verify under <strong>Settings &gt; General &gt; iPhone Storage</strong> that you have more free local storage than your iCloud Photos library size.</li>
  <li>Go to <strong>Settings &gt; [Your Name] &gt; iCloud &gt; Photos</strong> and tap <strong>Download and Keep Originals</strong>.</li>
  <li>Leave your iPhone plugged into power on fast Wi-Fi overnight. Check the bottom of the <strong>Photos</strong> app library until it says <em>Synced with iCloud Just Now</em> with zero pending downloads.</li>
  <li>Now tap <strong>Sync this iPhone</strong> OFF, choose <strong>Keep on iPhone</strong> (if prompted), and wait 30 days—or verify every recent photo opens crisply in full resolution—before deleting old copies via <code>icloud.com/photos</code>.</li>
</ol>

<h3>Method B: Export Full-Resolution Originals to PC, External SSD, or Self-Hosted Vault</h3>
<p>If your iPhone has 64 GB or 128 GB local storage and cannot hold your entire photo library locally, export your iCloud library cleanly first:</p>
<ul>
  <li><strong>Official Bulk Export (Apple Data &amp; Privacy):</strong> Log into <code>privacy.apple.com</code>, choose <strong>Transfer a copy of your data</strong> (or <strong>Get a copy of your data</strong> &gt; select <em>iCloud Photos</em>), and download clean ZIP archives of every original HEIC, JPEG, and MOV file onto your computer or external hard drive.</li>
  <li><strong>Better Long-Term Alternatives:</strong> Review our comparison of <a href="/tech/google-one-vs-icloud-vs-onedrive-cloud-storage-comparison">Google One vs. iCloud vs. OneDrive cloud storage</a>, or run a private, subscription-free home photo backup server from our guide to <a href="/apps/best-self-hosted-photo-backup-apps-immich-ente-photoprism">Immich, Ente Photos, and PhotoPrism</a> or <a href="/apps/best-self-hosted-cloud-drive-nextcloud-owncloud-ocis-filebrowser">Nextcloud self-hosted cloud drives</a>. Once verified safe on two separate drives (e.g., PC + external SSD), open <code>icloud.com/photos</code>, purge the iCloud copy, and empty <em>Recently Deleted</em>.</li>
</ul>

<h2>Step 4: Eliminate WhatsApp Double-Counting Inside iCloud</h2>
<p>WhatsApp is notorious for silently swallowing 3 GB–4 GB of a free 5 GB iCloud plan because groups accumulate hundreds of auto-downloaded HD videos, memes, and voice notes:</p>

<ol>
  <li>Open <strong>WhatsApp &gt; Settings &gt; Storage and Data &gt; Manage Storage</strong>.</li>
  <li>Tap <strong>Larger than 5 MB</strong> and delete forwarded viral videos and duplicate clips you no longer need.</li>
  <li>Go to <strong>WhatsApp &gt; Settings &gt; Chats &gt; Chat Backup</strong> and turn <strong>OFF</strong> <strong>Include Videos</strong> (this single switch often slashes backup size by 70–85% while keeping all text messages and photos backed up!).</li>
  <li>Consider securing your WhatsApp backup properly or switching to periodic local backups—check our guide on <a href="/social/whatsapp-passkeys-encrypted-cloud-backups-64-digit-key-guide">WhatsApp end-to-end encrypted backup keys</a> before toggling cloud backup frequency to <em>Off</em> if you rely on iPhone USB backups instead.</li>
</ol>

<h2>Step 5: Purge Oversized Messages Attachments and iCloud Mail</h2>
<p>Even if you never touch Photos, two hidden iCloud consumers silently nibble away at your 5 GB cap:</p>

<ul>
  <li><strong>Messages in iCloud:</strong> When enabled, every 4K video sent over iMessage sits in your 5 GB quota. Open <strong>Settings &gt; General &gt; iPhone Storage &gt; Messages</strong> and inspect <strong>Review Large Attachments</strong> (under <em>Videos</em> and <em>Photos</em>). Swipe to delete massive 100 MB video clips directly without deleting your text conversation history! You can also toggle <strong>Settings &gt; [Your Name] &gt; iCloud &gt; Show All &gt; Messages in iCloud</strong> off if you prefer Messages stored inside your local USB backup only.</li>
  <li><strong>iCloud Mail Attachments:</strong> If you use an <code>@icloud.com</code> or <code>@me.com</code> email address, large PDFs, tax statements, and video attachments accumulate in Sent and Archive folders. Log into <code>icloud.com/mail</code> in a desktop browser, sort or search for large messages, delete unnecessary bulky attachments, and immediately empty <strong>Trash</strong> and <strong>Junk</strong>.</li>
</ul>

<h2>Step 6: Empty Every 30-Day Recently Deleted Folder (Why Space Doesn't Free Up Immediately)</h2>
<p>This trips up almost everyone: after deleting 3 GB of files, videos, or emails, iCloud still warns <em>Storage Full</em> because Apple holds deleted data in a 30-day recovery buffer that still counts against your 5 GB quota.</p>

<ol>
  <li>Open the <strong>Files</strong> app &gt; <strong>Browse &gt; Recently Deleted</strong> &gt; tap <strong>Select &gt; Delete All</strong>.</li>
  <li>Open the <strong>Photos</strong> app &gt; <strong>Utilities &gt; Recently Deleted</strong> (or log into <code>icloud.com/photos</code>) and delete purged cloud items permanently.</li>
  <li>Open <strong>Mail</strong> &gt; <strong>iCloud Trash</strong> &gt; <strong>Edit &gt; Select All &gt; Delete</strong>.</li>
  <li>Wait 5 minutes, reopen <strong>Settings &gt; [Your Name] &gt; iCloud &gt; Storage</strong>, and watch your usage drop cleanly below 1–2 GB—silencing the Apple storage upgrade paywall for good.</li>
</ol>

<h2>Step 7: Replace iCloud Device Backups With Free Encrypted USB Backups</h2>
<p>If you want full disaster recovery for your photos, WhatsApp chats, Health metrics, and app logins without ever paying Apple monthly storage rent, switch your full-device backup onto your Mac or Windows PC over USB:</p>

<ol>
  <li><strong>On macOS:</strong> Plug your iPhone in via USB-C or Lightning and open <strong>Finder</strong>, then select your iPhone in the left sidebar.</li>
  <li><strong>On Windows 11 / 10:</strong> Install the official <strong>Apple Devices</strong> app from the Microsoft Store (which replaces legacy iTunes for device syncing), connect your iPhone over USB, and tap <strong>Trust This Computer</strong> on the phone screen.</li>
  <li>Check <strong>Back up all of the data on your iPhone to this Mac/PC</strong>, and crucially tick <strong>Encrypt local backup</strong>. Setting a backup password you store safely in your password manager forces macOS/Windows to include sensitive Health data, saved Wi-Fi credentials, and Keychain passwords—all stored locally on your SSD instead of Apple's 5 GB cap.</li>
  <li>Click <strong>Back Up Now</strong>. Once the first local backup finishes, you can safely turn off <strong>iCloud Backup</strong> on the iPhone while keeping lightweight essentials like <strong>Contacts, Calendars, Notes, Reminders, and Passwords &amp; Keychain</strong> enabled—which together consume less than <strong>50 MB</strong> of your free 5 GB iCloud quota.</li>
</ol>

<h2>Hidden iCloud Drive &amp; Mac Desktop Sync Traps to Watch Out For</h2>
<p>If your iPhone says Photos and Backups are tiny yet <strong>iCloud Drive</strong> still occupies 4 GB, check whether a Mac signed into the same Apple ID has <strong>Desktop &amp; Documents Folders</strong> sync turned on under <strong>System Settings &gt; Apple ID &gt; iCloud &gt; iCloud Drive &gt; Options</strong>. Dropping one 3.5 GB ZIP archive or screen recording onto your Mac Desktop silently uploads it straight into your 5 GB mobile iCloud quota! Also check <strong>iCloud Drive &gt; Downloads</strong> inside the iPhone Files app for stale installer packages or movie files, and move them to <em>On My iPhone</em> or an external drive so your cloud space stays permanently clean.</p>
""",
    },
    {
        "id": 541,
        "slug": "how-to-fix-airdrop-not-working-iphone-mac-name-drop-awdl-reset",
        "title": "How to Fix AirDrop Not Working or No People Found Between iPhone and Mac (2026)",
        "metaTitle": "Fix AirDrop Not Working Between iPhone and Mac (AWDL Reset)",
        "metaDescription": "AirDrop stuck on Waiting or No People Found between iPhone and Mac? Fix Everyone for 10 Minutes, macOS Firewall stealth mode, VPNs, and awdl0 resets.",
        "metaKeywords": "airdrop not working iphone to mac, airdrop no people found fix, airdrop stuck on waiting, macos firewall blocking airdrop sharingd, reset awdl0 mac terminal, everyone for 10 minutes airdrop, namedrop airdrop not working",
        "excerpt": "AirDrop failing with No People Found or hanging forever on Waiting between your iPhone and Mac is almost always caused by a broken Bluetooth LE discovery handshake or a blocked Apple Wireless Direct Link (awdl0) Wi-Fi Direct tunnel. Personal Hotspots, active VPN kill-switches, macOS Firewall stealth mode, Screen Time restrictions, and iOS 16.2+ Everyone for 10 Minutes timeouts all silently break peer-to-peer transfers. In this deep technical fix guide, you will learn how to clear AirDrop discovery blocks on both devices, disable macOS Firewall sharingd blocks, reset awdl0 and mDNSResponder from Terminal, and verify clean 5 GHz transfers.",
        "description": "Engineering-level guide to fixing AirDrop No People Found, Stuck on Waiting, and Failed transfers between iPhone, iPad, and Mac without rebooting or losing data. Understand how AirDrop pairs Bluetooth Low Energy (BLE) identity broadcasts with peer-to-peer AWDL (awdl0) 5 GHz Wi-Fi Direct sockets, why iOS Everyone for 10 Minutes timeouts, Lockdown Mode, and Bringing Devices Together (NameDrop) restrictions hide nearby targets, how Personal Hotspot and VPN kill-switches hijack awdl0 routing, how macOS Firewall Block All Incoming Connections or Stealth Mode drops sharingd packets, and how to reset awdl0, sharingd, and mDNSResponder via macOS Terminal.",
        "publishedAt": "2026-12-07T06:40:00.000Z",
        "updatedAt": "2026-12-07T06:40:00.000Z",
        "category": {"name": "How-To", "slug": "how-to"},
        "tags": ["AirDrop", "iPhone", "macOS", "Networking", "Troubleshooting"],
        "author": {"name": "Aditya Yogi", "slug": "aditya-yogi"},
        "altImage": "AirDrop BLE discovery and AWDL Wi-Fi Direct troubleshooting pipeline between iPhone and Mac",
        "faq": [
            {
                "title": "Why does AirDrop say No People Found even when my iPhone and Mac are right next to each other?",
                "description": "Since iOS 16.2 and macOS Ventura, Apple automatically reverts AirDrop from Everyone back to Contacts Only after 10 minutes. If your Mac or iPhone is set to Contacts Only and your own Apple ID email or phone number isn't stored cleanly in your Contacts card—or Personal Hotspot is enabled on the iPhone—BLE discovery will display No People Found."
            },
            {
                "title": "Why does Personal Hotspot stop AirDrop from working?",
                "description": "Both AirDrop and Personal Hotspot rely on the same Wi-Fi radio creating an ad-hoc peer-to-peer interface (awdl0 vs. bridge100). Turning Personal Hotspot ON locks the Wi-Fi chip into Access Point tethering mode, preventing the iPhone from negotiating the 5 GHz AWDL Wi-Fi Direct tunnel required for AirDrop file transfers."
            },
            {
                "title": "Does macOS Firewall block AirDrop transfers?",
                "description": "Yes. Enabling Block all incoming connections inside System Settings > Network > Firewall > Options silently blocks sharingd and mDNSResponder discovery, causing AirDrop to hang on Waiting or never appear. Ensure Block all incoming connections is OFF and sharingd is explicitly allowed."
            },
            {
                "title": "What Terminal command resets AirDrop on a Mac without rebooting?",
                "description": "You can restart the Continuity/AirDrop daemon and flush Bonjour discovery without closing your apps by running: killall sharingd && sudo killall -HUP mDNSResponder in Terminal, and toggling the AWDL interface via sudo ifconfig awdl0 down && sudo ifconfig awdl0 up."
            },
            {
                "title": "Do my iPhone and Mac need to be connected to the same Wi-Fi router for AirDrop to work?",
                "description": "No. AirDrop uses Bluetooth Low Energy for initial discovery and spins up its own direct point-to-point Wi-Fi Direct link (AWDL) between the two devices. Wi-Fi merely needs to be switched ON—you do not need an active router connection or internet access."
            }
        ],
        "svg_badge": "AIRDROP & AWDL FIX",
        "svg_title_1": "Fix AirDrop Not Working",
        "svg_title_2": "iPhone & Mac AWDL Reset",
        "svg_sub_1": "Resolve No People Found and Waiting hangs across BLE discovery,",
        "svg_sub_2": "Everyone for 10 Minutes, macOS Firewall, VPNs, and awdl0 Terminal resets.",
        "svg_cards": [
            {
                "title": "BLE Discovery",
                "sub": "Fix No People Found",
                "b1": "Set Everyone for 10 Minutes",
                "b2": "Turn OFF Personal Hotspot",
                "b3": "Check Screen Time restrictions",
            },
            {
                "title": "Firewall & VPN",
                "sub": "Unblock sharingd",
                "b1": "Uncheck Block All Incoming",
                "b2": "Allow sharingd & Local Net",
                "b3": "Pause strict VPN kill-switch",
            },
            {
                "title": "AWDL Terminal",
                "sub": "Restart awdl0 link",
                "b1": "killall sharingd daemon",
                "b2": "Flush mDNSResponder cache",
                "b3": "Cycle ifconfig awdl0 up",
            },
        ],
        "diagram_title": "AirDrop BLE + AWDL (awdl0) Handshake & Failure Isolation Pipeline",
        "diagram_subtitle": "How AirDrop discovers nearby Apple devices over Bluetooth LE and transfers payloads via AWDL",
        "diagram_takeaway": "AirDrop requires Bluetooth discovery and an unblocked 5 GHz awdl0 interface to transfer.",
        "diagram_steps": [
            {
                "title": "1. BLE Broadcast",
                "line1": "Set Everyone for 10 Mins",
                "line2": "Unlock screen + Wake Mac",
                "metric": "Check Screen Time app",
            },
            {
                "title": "2. Radio Conflicts",
                "line1": "Disable Personal Hotspot",
                "line2": "Toggle Wi-Fi/BT in Settings",
                "metric": "Free Wi-Fi chip for AWDL",
            },
            {
                "title": "3. Firewall & VPN",
                "line1": "Allow sharingd in macOS FW",
                "line2": "Pause VPN blocking local net",
                "metric": "Unblock mDNS UDP 5353",
            },
            {
                "title": "4. Terminal Reset",
                "line1": "killall sharingd + mDNS",
                "line2": "Cycle ifconfig awdl0 down/up",
                "metric": "Fast 5 GHz P2P transfer",
            },
        ],
        "html": r"""
<p>When AirDrop refuses to see your Mac or hangs indefinitely on <strong>Waiting...</strong> while transferring a photo or video from your iPhone, toggling Control Center icons rarely solves it. Under the hood, AirDrop is a two-stage protocol combining <strong>Bluetooth Low Energy (BLE)</strong> identity beacons with an encrypted <strong>Apple Wireless Direct Link (<code>awdl0</code>)</strong> Wi-Fi Direct tunnel. A single conflicting setting—such as Personal Hotspot, an expired 10-minute visibility window, a strict VPN kill-switch, macOS Firewall stealth rules, or a stalled <code>sharingd</code> daemon—breaks the handshake silently. Here is how to fix AirDrop fast on both iPhone and Mac.</p>

<h2>How AirDrop Works Under the Hood (And Where It Breaks)</h2>
<p>Understanding the two-phase AirDrop handshake makes troubleshooting deterministic instead of guesswork:</p>

<table>
  <thead>
    <tr>
      <th>AirDrop Phase</th>
      <th>Protocol &amp; Interface</th>
      <th>Symptom When Broken</th>
      <th>Most Common Root Cause</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Phase 1: Discovery</strong></td>
      <td>Bluetooth LE (BLE) + Apple ID SHA-256 contact hashes</td>
      <td><strong>No People Found</strong> / Target icon never appears</td>
      <td><em>Contacts Only</em> timeout after 10 mins, locked screen, Screen Time block, or crashed <code>sharingd</code></td>
    </tr>
    <tr>
      <td><strong>Phase 2: Transport</strong></td>
      <td><code>awdl0</code> 5 GHz Wi-Fi Direct + Bonjour (mDNS UDP 5353) + TLS</td>
      <td><strong>Waiting...</strong> forever, then <strong>Declined</strong> or <strong>Failed</strong></td>
      <td>Personal Hotspot ON, VPN blocking link-local IPv6, macOS Firewall blocking <code>sharingd</code>, or wedged <code>awdl0</code></td>
    </tr>
  </tbody>
</table>

<figure class="my-6"><img src="/posts/how-to-fix-airdrop-not-working-iphone-mac-name-drop-awdl-reset-diagram.svg" alt="AirDrop BLE discovery and AWDL awdl0 Wi-Fi Direct troubleshooting workflow between iPhone and Mac" width="1200" height="460" /><figcaption>AirDrop failure isolation pipeline: clear BLE visibility limits, free the Wi-Fi radio from Personal Hotspot, unblock sharingd and mDNS in macOS Firewall/VPN, and reset awdl0 in Terminal.</figcaption></figure>

<h2>Step 1: Fix iOS 'Everyone for 10 Minutes', Contacts Only, and NameDrop Settings</h2>
<p>Starting in iOS 16.2 and macOS Ventura+, Apple removed the permanent "Everyone" toggle to prevent unsolicited AirDrop spam in public spaces. If you left AirDrop on yesterday, it silently reverted to <strong>Contacts Only</strong> ten minutes later. (For a full breakdown of Apple's proximity security rules, see our guide on <a href="/social/apple-name-drop-airdrop-contacts-only-iphone-proximity-privacy">Apple NameDrop and AirDrop Contacts Only privacy controls</a>.)</p>

<ol>
  <li><strong>On iPhone:</strong> Open <strong>Settings &gt; General &gt; AirDrop</strong> and select <strong>Everyone for 10 Minutes</strong>. Also ensure <strong>Bringing Devices Together</strong> is enabled if you use iPhone-to-iPhone tap-to-AirDrop, and keep your iPhone screen <strong>unlocked</strong> while receiving.</li>
  <li><strong>On Mac:</strong> Open <strong>Finder &gt; AirDrop</strong> in the sidebar (or click <strong>Control Center &gt; AirDrop</strong> in the menu bar), click <strong>Allow me to be discovered by:</strong>, and pick <strong>Everyone</strong> (or <strong>Everyone for 10 Minutes</strong> on newer macOS).</li>
  <li><strong>Fix 'Contacts Only' Self-Discovery:</strong> If you use <em>Contacts Only</em> between your own devices signed into the same Apple ID, verify both devices are signed into the exact same Apple ID under Settings / System Settings, and ensure your own Contact Card (<em>My Card</em>) includes both your Apple ID email and phone number.</li>
  <li><strong>Check Screen Time Content Restrictions:</strong> On iPhone, open <strong>Settings &gt; Screen Time &gt; Content &amp; Privacy Restrictions &gt; Allowed Apps &amp; Features</strong> and verify <strong>AirDrop</strong> is toggled <strong>ON</strong>. Many users flip this off accidentally and forget it completely blocks AirDrop discovery.</li>
</ol>

<h2>Step 2: Clear Radio Conflicts (Personal Hotspot &amp; Control Center Soft-Off)</h2>
<p>Two common iOS behaviors starve the AirDrop radio without showing any error message:</p>
<ul>
  <li><strong>Turn OFF Personal Hotspot Completely:</strong> Open <strong>Settings &gt; Personal Hotspot</strong> and switch <em>Allow Others to Join</em> to <strong>OFF</strong>. Because Personal Hotspot locks the iPhone Wi-Fi chipset into AP tethering mode (<code>bridge100</code>), it actively kills <code>awdl0</code> peer-to-peer Wi-Fi Direct links.</li>
  <li><strong>Toggle Wi-Fi &amp; Bluetooth Inside Settings (Not Control Center):</strong> Since iOS 11, tapping the Wi-Fi or Bluetooth icons in Control Center only disconnects current access points while leaving the underlying daemons latched. Open the real <strong>Settings &gt; Wi-Fi</strong> and <strong>Settings &gt; Bluetooth</strong> menus, toggle both OFF for 10 seconds, and switch them back ON.</li>
  <li><strong>Disable VPNs Temporarily:</strong> Strict VPN clients (WireGuard, Mullvad, ProtonVPN, NordVPN, or corporate Cisco AnyConnect) often intercept link-local IPv6 multicast packets (<code>fe80::/64</code> and <code>ff02::fb</code> on UDP 5353) required by <code>awdl0</code> Bonjour discovery. Pause your VPN on both iPhone and Mac while testing—and if you want permanent coexistence, review our guide on <a href="/how-to/how-to-configure-split-tunneling-vpn-windows-android-local-lan">configuring VPN split tunneling for local LAN traffic</a>.</li>
</ul>

<h2>Step 3: Fix macOS Firewall, Stealth Mode, and Local Network Permissions</h2>
<p>On macOS Sonoma and macOS Sequoia, built-in firewall and privacy gates are the #1 reason an iPhone sees a Mac (or vice versa) only for the transfer to hang endlessly on <strong>Waiting...</strong>:</p>

<ol>
  <li>Open <strong>System Settings &gt; Network &gt; Firewall</strong> and click <strong>Options...</strong>.</li>
  <li>Check the top toggle: <strong>Block all incoming connections</strong> MUST be <strong>OFF</strong>. When enabled, macOS blocks incoming <code>sharingd</code> AirDrop connections even for your own Apple ID devices!</li>
  <li>Scroll the application list inside Firewall Options and verify <strong><code>sharingd</code></strong> (and <strong>System Services / Built-in software</strong>) is set to <strong>Allow incoming connections</strong>.</li>
  <li>If discovery still times out, temporarily toggle <strong>Enable stealth mode</strong> OFF and click <strong>OK</strong>.</li>
  <li><strong>macOS Sequoia (15+) Local Network Check:</strong> Open <strong>System Settings &gt; Privacy &amp; Security &gt; Local Network</strong> and verify no third-party firewall, Little Snitch rule, or network filter is blocking system sharing services.</li>
</ol>

<h2>Step 4: Reset AirDrop, <code>sharingd</code>, and <code>awdl0</code> via macOS Terminal</h2>
<p>When macOS sleeps and wakes repeatedly (especially on Apple Silicon MacBooks connected to external monitors), the <code>sharingd</code> daemon or virtual <code>awdl0</code> peer-to-peer interface can wedge without requiring a full system reboot. Open <strong>Terminal</strong> (<code>Cmd + Space</code> &gt; type <code>Terminal</code>) and run these diagnostics in order:</p>

<h3>1. Verify AirDrop Wasn't Disabled by a Hidden Preference</h3>
<pre><code>defaults read com.apple.NetworkBrowser DisableAirDrop</code></pre>
<p>If this prints <code>1</code> (common on work-managed Macs or after running privacy scripts), re-enable it cleanly and relaunch Finder:</p>
<pre><code>defaults write com.apple.NetworkBrowser DisableAirDrop -bool NO
killall Finder</code></pre>

<h3>2. Inspect and Cycle the <code>awdl0</code> Interface</h3>
<pre><code>ifconfig awdl0</code></pre>
<p>Check that the <code>flags</code> line contains <code>UP</code> and <code>RUNNING</code>. To reset the AWDL peer-to-peer radio state, restart the Continuity daemon (<code>sharingd</code>), flush Bonjour DNS/mDNS discovery, and bounce <code>awdl0</code>:</p>

<pre><code>killall sharingd
sudo killall -HUP mDNSResponder
sudo ifconfig awdl0 down &amp;&amp; sudo ifconfig awdl0 up</code></pre>

<p>Wait 5 seconds, open <strong>Finder &gt; AirDrop</strong>, and try sending a small photo from your iPhone. In most wedged-radio cases, the target circle snaps back immediately and transfers at full 5 GHz speeds (40–100 MB/s). If your Mac still suffers background system freezes or daemon stalls alongside sluggish AirDrop, it is also worth checking for runaway daemons via our <a href="/how-to/how-to-fix-mac-spotlight-indexing-battery-drain-mds-stores-cpu">macOS Spotlight and system daemon troubleshooting guide</a>.</p>

<h3>3. Verify Live Bonjour AirDrop Advertisements &amp; Hardware Support</h3>
<p>Still seeing <em>No People Found</em> after restarting <code>sharingd</code>? Confirm in Terminal whether your Mac is actively broadcasting and hearing <code>_airdrop._tcp</code> Bonjour service records over <code>awdl0</code>:</p>

<pre><code>dns-sd -B _airdrop._tcp local.</code></pre>

<p>While that command listens, open the Share Sheet on your unlocked iPhone and tap <strong>AirDrop</strong>. Within two seconds, Terminal should print an <code>Add</code> line containing a hexadecimal instance ID on interface <code>awdl0</code>. Press <kbd>Ctrl</kbd> + <kbd>C</kbd> to stop listening. If nothing prints at all, hold <kbd>Option</kbd> and click the Apple menu &gt; <strong>System Information &gt; Network &gt; Wi-Fi</strong> and verify <strong>AirDrop: Supported</strong> and <strong>AirDrop Channel</strong> are listed (older Hackintosh cards, damaged internal Wi-Fi antennas, or disabled Wi-Fi adapters will show <em>Not Supported</em>).</p>

<h2>Step 5: Check Bluetooth Pairing Bloat, Lockdown Mode, and iOS Network Cache</h2>
<p>If your Mac works cleanly with other iPhones yet fails exclusively with your primary iPhone, look at three device-level edge cases on iOS:</p>

<ul>
  <li><strong>Check Apple Lockdown Mode &amp; Work MDM Restrictions:</strong> Open <strong>Settings &gt; Privacy &amp; Security &gt; Lockdown Mode</strong>. When Lockdown Mode is enabled on iOS or macOS, Apple restricts certain Continuity and proximity sharing behaviors by design. Similarly, corporate-enrolled phones managed via MDM (Intune/Jamf) under <strong>Settings &gt; General &gt; VPN &amp; Device Management</strong> frequently carry a compliance payload that disables AirDrop completely to prevent data exfiltration.</li>
  <li><strong>Force-Restart Both Devices After Bluetooth Daemon Corruption:</strong> Stale Bluetooth Low Energy peripheral tables—common if you connect dozens of earbuds, watches, and car stereos—can starve AirDrop's BLE advertising slots. Disconnect unnecessary Bluetooth audio accessories temporarily, then perform a clean hardware force restart on the iPhone (<strong>Volume Up</strong>, <strong>Volume Down</strong>, hold <strong>Side Button</strong> until the Apple logo appears).</li>
  <li><strong>Clear Corrupted iOS Network &amp; Continuity State:</strong> As a last resort on iPhone (which preserves all photos, apps, and eSIMs while resetting Wi-Fi, Bluetooth, and Bonjour interface caches), open <strong>Settings &gt; General &gt; Transfer or Reset iPhone &gt; Reset &gt; Reset Network Settings</strong>. Once rebooted, sign back into your Wi-Fi network, set AirDrop to <strong>Everyone for 10 Minutes</strong>, and test a transfer to your Mac's open Finder AirDrop window.</li>
  <li><strong>Check Focus Modes &amp; 5 GHz DFS Channel Collisions:</strong> An active <em>Do Not Disturb</em> or <em>Work Focus</em> mode on Mac or iPhone can suppress the incoming AirDrop accept banner, making the sender stall on <em>Waiting...</em> until the timeout expires. Likewise, if your router forces your Mac onto a crowded 5 GHz DFS channel (channels 52–144), <code>awdl0</code> channel-hopping can drop frames—temporarily disconnecting from Wi-Fi on both devices lets AirDrop negotiate a clean direct 5 GHz channel.</li>
</ul>

<div class="callout">
<strong>Quick Diagnostic Tip for Dual-Device Users:</strong> If your Mac receives files from your iPhone instantly, but your iPhone never receives files <em>from</em> your Mac, the blocker is almost always on the iPhone side—check <em>Settings &gt; General &gt; AirDrop &gt; Receiving</em>, Personal Hotspot, or an active VPN profile on the phone. Conversely, if the iPhone cannot see the Mac, the blocker is nearly always macOS Firewall (<code>sharingd</code>), <code>awdl0</code>, or the Mac's VPN client.
</div>

<h2>Step 6: Workarounds for Huge Transfers &amp; Cross-Platform Files</h2>
<p>Even when AirDrop works properly, transferring 40 GB of 4K ProRes video or thousands of photos at once over an ad-hoc wireless link can drop mid-stream due to thermal throttling or a screen lock timeout:</p>

<ul>
  <li><strong>Use a USB-C / Lightning Cable for Multi-Gigabyte Batches:</strong> Connect your iPhone straight to your Mac via USB and import batches using the built-in macOS <strong>Image Capture</strong> app—or copy directly to an external SSD (if your Mac refuses to mount external APFS/exFAT SSDs, follow our guide on <a href="/how-to/how-to-fix-macos-external-drive-not-mounting-apfs-disk-utility-fsck">fixing external drives not mounting on macOS</a>).</li>
  <li><strong>Keep Your Screen Awake During AirDrop:</strong> A 5-minute iPhone auto-lock sleep during a 15 GB AirDrop send can interrupt the <code>awdl0</code> socket. Temporarily set <strong>Settings &gt; Display &amp; Brightness &gt; Auto-Lock &gt; Never</strong> for huge transfers, then restore it afterward.</li>
  <li><strong>Use LocalSend When Moving Files Across Mixed Devices:</strong> If you frequently share between iPhone, Mac, Windows PCs, and Android phones over your router's Wi-Fi without relying on Apple AWDL, install an open-source LAN transfer tool from our roundup of <a href="/apps/best-cross-platform-clipboard-file-drop-apps-localsend-kde-connect">LocalSend, KDE Connect, and PairDrop local file sharing apps</a>.</li>
</ul>
""",
    },
]

if __name__ == "__main__":
    check_svg_limits(posts)
    check_quality_limits(posts)
    with open("scripts/planned_routes_50.json", encoding="utf-8") as fp:
        planned_routes = json.load(fp)
    save_batch(posts, valid_new_routes=planned_routes)
