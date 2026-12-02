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
        "id": 362,
        "slug": "how-to-fix-windows-11-high-ram-memory-leak-non-paged-pool",
        "title": "How to Fix Windows 11 High RAM Usage and Non-Paged Pool Memory Leaks (2026)",
        "metaTitle": "Fix Windows 11 High RAM & Non-Paged Pool Memory Leak (2026)",
        "metaDescription": "RAM at 95% with nothing open? Learn how to trace Windows 11 Non-Paged Pool kernel memory leaks using Poolmon, WPR, and driver tag forensics to reclaim gigabytes.",
        "metaKeywords": "windows 11 high ram usage, non paged pool memory leak, poolmon find leaking driver, windows 11 ram 90 percent idle, killer network memory leak, ndu registry fix",
        "excerpt": "When Task Manager reports 90% RAM usage with every browser and game closed, a user-mode app is rarely to blame. A kernel driver is leaking Non-Paged Pool memory that Windows cannot swap to disk. Here is how to pinpoint the exact 4-character pool tag and stop the leak.",
        "description": "Step-by-step Windows 11 kernel memory diagnostics guide covering Non-Paged Pool leaks, PoolmonX pool tag attribution, Windows Performance Recorder (WPR) stack traces, NDU/network driver bugs, and safe driver rollbacks.",
        "publishedAt": "2026-12-02T04:00:00.000Z",
        "updatedAt": "2026-12-02T04:00:00.000Z",
        "category": {"name": "How-To", "slug": "how-to"},
        "tags": ["Windows 11", "Memory Leak", "Non-Paged Pool", "Poolmon", "Kernel Diagnostics"],
        "author": {"name": "Aditya Yogi", "slug": "aditya-yogi"},
        "altImage": "Diagnostic architecture diagram for tracing Windows 11 Non-Paged Pool kernel memory leaks with Poolmon and driver tag attribution",
        "faq": [
            {
                "title": "Why does Task Manager show 90% RAM used when all running apps add up to only 3 GB?",
                "description": "Task Manager's Processes tab primarily lists user-mode private working sets. Memory allocated by kernel drivers inside the Non-Paged Pool or Locked Driver Memory does not belong to any user process, so it is hidden from the process list while still consuming physical RAM shown in the Performance tab."
            },
            {
                "title": "What is a normal Non-Paged Pool size on Windows 11?",
                "description": "On a healthy Windows 11 workstation with 16 GB to 32 GB of RAM, the Non-Paged Pool typically sits between 250 MB and 900 MB after several hours of use. If it climbs past 2 GB and continues growing steadily without releasing memory when apps close, a kernel-mode driver has a pool leak."
            },
            {
                "title": "Is it safe to disable the Windows Network Data Usage (NDU) service to fix a memory leak?",
                "description": "Setting Ndu Start=4 in the registry disables Windows Data Usage metering in Task Manager and Settings, which historically resolved leaks on certain Realtek and Killer network drivers. However, updating the NIC driver or removing bloated vendor QoS suites is the cleaner long-term fix because it preserves metering without masking driver bugs."
            },
            {
                "title": "Does disabling the Windows pagefile fix Non-Paged Pool leaks?",
                "description": "No—disabling the pagefile actually makes system crashes happen sooner. Non-Paged Pool allocations are physically locked in RAM by definition and can never be written to pagefile.sys. Removing the pagefile simply leaves Windows nowhere to move Paged Pool or idle app pages when physical RAM fills up."
            }
        ],
        "svg_badge": "WINDOWS 11 KERNEL",
        "svg_title_1": "Fix Windows 11 RAM Leaks",
        "svg_title_2": "Trace Non-Paged Pool Drivers",
        "svg_sub_1": "Pinpoint hidden kernel driver allocations using Poolmon, findstr driver tags,",
        "svg_sub_2": "WPR heap traces, and clean NIC/RGB driver replacements without guessing.",
        "svg_cards": [
            {
                "title": "Pool Triage",
                "sub": "Task Manager + RAMMap",
                "b1": "Confirm Non-Paged Pool > 2 GB",
                "b2": "Separate Paged vs Locked RAM",
                "b3": "Verify idle commit baseline",
            },
            {
                "title": "Tag Forensics",
                "sub": "Poolmon & driver map",
                "b1": "Sort allocations by Diff bytes",
                "b2": "Extract 4-char kernel tag",
                "b3": "Match tag to .sys via findstr",
            },
            {
                "title": "Clean Fix",
                "sub": "Driver & service patch",
                "b1": "Replace vendor QoS suites",
                "b2": "Update Realtek/Killer INF",
                "b3": "Verify stable 24h pool flatline",
            },
        ],
        "diagram_title": "Windows 11 Non-Paged Pool Leak Attribution Pipeline",
        "diagram_subtitle": "Isolating unswappable kernel memory allocations from Task Manager blind spots to .sys drivers",
        "diagram_takeaway": "Always match the leaking 4-byte Pool Tag to a .sys binary before tweaking registry keys.",
        "diagram_steps": [
            {
                "title": "1. Verify Pool Bloat",
                "line1": "Task Manager > Performance",
                "line2": "Check Non-paged pool size",
                "metric": "Alert if > 1.5 GB idle",
            },
            {
                "title": "2. Capture Pool Tags",
                "line1": "Run poolmon.exe (WDK tool)",
                "line2": "Press P then B to sort bytes",
                "metric": "Top Diff / Bytes pool tag",
            },
            {
                "title": "3. Map Tag to .sys",
                "line1": "findstr /m /l TAG *.sys",
                "line2": "Query C:\\Windows\\System32",
                "metric": "Locate exact .sys driver",
            },
            {
                "title": "4. Remediate Driver",
                "line1": "Swap INF-only NIC driver",
                "line2": "Purge vendor QoS/RGB bloat",
                "metric": "Non-Paged Pool < 600 MB",
            },
        ],
        "html": r"""
<p class="lead">You close Chrome, exit your games, and shut down Docker, yet Windows 11 still reports 92% memory utilization on a 32 GB machine. Worse, when you open Task Manager's <strong>Processes</strong> tab and add up every visible program, the numbers barely reach 4 GB. When physical memory vanishes without a matching user-mode process, you are almost certainly dealing with a <strong>kernel-mode memory leak</strong>—most commonly inside the <strong>Non-Paged Pool</strong> or <strong>Driver Locked</strong> allocation space.</p>

<p>Because kernel drivers operate at Ring 0 with direct access to physical hardware, Windows cannot simply terminate them or swap Non-Paged Pool pages out to <code>pagefile.sys</code>. Every leaked 4 KB block stays pinned in physical DRAM until the machine reboots or crashes with a <code>BAD_POOL_CALLER</code> or <code>RESOURCE_NOT_OWNED</code> BSOD. Below is the exact forensic workflow systems engineers use to catch the offending driver in minutes instead of blindly reinstalling Windows.</p>

<h2>1. Confirming a Non-Paged Pool Leak vs. Normal Windows Caching</h2>
<p>Before changing any system settings, verify that you have a real kernel leak rather than normal Standby File Caching (SuperFetch/SysMain) or Virtual Machine reservations. Press <kbd>Ctrl</kbd> + <kbd>Shift</kbd> + <kbd>Esc</kbd> to open <strong>Task Manager</strong>, select the <strong>Performance</strong> tab, and click <strong>Memory</strong>.</p>

<ul>
  <li><strong>In Use (Compressed):</strong> Active physical RAM claimed by apps, the kernel, and drivers. If this exceeds 80% at idle with minimal apps open, check the pool counters below.</li>
  <li><strong>Standby (visible in Resource Monitor):</strong> Pre-cached file data that Windows immediately discards the millisecond an app needs RAM. High Standby RAM is healthy and is <em>not</em> a memory leak.</li>
  <li><strong>Paged Pool:</strong> Kernel memory that Windows <em>can</em> write to the pagefile on disk when pressure rises. Usually 300 MB to 1.2 GB.</li>
  <li><strong>Non-paged pool:</strong> Kernel memory strictly locked in physical RAM. On a 16 GB or 32 GB system, a healthy Non-Paged Pool ranges from <strong>250 MB to 900 MB</strong>. If yours is sitting at <strong>3 GB, 8 GB, or 18 GB</strong> and slowly ticking upward every minute, a driver is allocating kernel objects (via <code>ExAllocatePool2</code>) and forgetting to free them (<code>ExFreePool</code>).</li>
</ul>

<p>For a second opinion, download Microsoft Sysinternals <strong>RAMMap</strong> (<code>RAMMap64.exe</code>) and inspect the <strong>Use Counts</strong> tab. Look at the <em>Driver Locked</em> and <em>Nonpaged Pool</em> rows. If <em>Driver Locked</em> is huge instead of <em>Nonpaged Pool</em>, the culprit is typically a hypervisor (WSL2, VMware, VirtualBox), GPU driver pinned buffer, or RAM disk utility rather than a classic pool tag leak. Understanding underlying DRAM behavior also helps when diagnosing hardware vs. OS memory faults; see our breakdown on <a href="/tech/ecc-ram-vs-on-die-ecc-ddr5-rowhammer-bit-flips-explained">ECC RAM vs. DDR5 On-Die ECC memory integrity</a>.</p>

<figure class="my-6"><img src="/posts/how-to-fix-windows-11-high-ram-memory-leak-non-paged-pool-diagram.svg" alt="Windows 11 Non-Paged Pool leak attribution pipeline showing Poolmon and driver tag matching" width="1200" height="460" /><figcaption>Kernel memory leak attribution workflow: confirm bloated Non-Paged Pool, isolate the top pool tag in Poolmon, map the 4-byte tag to a .sys driver, and deploy a clean driver fix.</figcaption></figure>

<h2>2. How to Find the Leaking Driver Using Poolmon (Pool Tag Forensics)</h2>
<p>Every Windows kernel driver must pass a 4-character ASCII <strong>Pool Tag</strong> when allocating memory from the kernel pool. By monitoring which tag owns the highest byte count and positive allocation delta (<code>Allocs - Frees</code>), you can identify the exact binary responsible.</p>

<h3>Step A: Install Poolmon or PoolmonX</h3>
<p>You can extract <code>poolmon.exe</code> from the official <strong>Windows Driver Kit (WDK)</strong> or <strong>Windows SDK</strong> (installed under <code>C:\Program Files (x86)\Windows Kits\10\Tools\x64\poolmon.exe</code>), or use the lightweight open-source GUI wrapper <strong>PoolmonX</strong> which reads the same Windows kernel pool tables without requiring the full 2 GB WDK download.</p>

<h3>Step B: Enable Pool Tagging (If Required)</h3>
<p>Modern Windows 11 builds enable pool tagging by default. If Poolmon launches and warns that pool tagging is disabled, open an elevated Command Prompt as Administrator, run the Windows Debugging Tool <code>gflags</code>, or set the global flag via registry and reboot:</p>

<pre><code>reg add "HKLM\SYSTEM\CurrentControlSet\Control\Session Manager" /v GlobalFlag /t REG_DWORD /d 0x00000400 /f</code></pre>

<h3>Step C: Sort by Non-Paged Pool Bytes</h3>
<ol>
  <li>Right-click <code>poolmon.exe</code> and choose <strong>Run as administrator</strong> (or launch it from an elevated Windows Terminal).</li>
  <li>Press <kbd>P</kbd> once to filter exclusively for <strong>Nonp</strong> (Non-Paged Pool) allocations.</li>
  <li>Press <kbd>B</kbd> to sort descending by <strong>Bytes</strong> (total RAM consumed by each tag).</li>
  <li>Optionally press <kbd>D</kbd> to sort by <strong>Diff</strong> (allocations minus frees) to spot fast-growing leaks in real time.</li>
</ol>

<p>Watch the top three rows for 60 seconds. A leaking driver will sit at the top with hundreds of thousands of un-freed allocations and gigabytes under the <code>Bytes</code> column—for example, tags like <code>Ndu </code>, <code>Kfe </code>, <code>E2f </code>, <code>Pool</code>, <code>File</code>, <code>Mdl </code>, or <code>Irp </code>.</p>

<h3>Step D: Map the 4-Character Tag to the Exact .sys Driver File</h3>
<p>Once you have the offending 4-character tag (say, <code>KfeP</code> or <code>RtkW</code>), open an elevated PowerShell or Command Prompt and search the Windows driver store for binaries containing that literal string:</p>

<pre><code>cd C:\Windows\System32\drivers
findstr /m /l "KfeP" *.sys</code></pre>

<p>If <code>System32\drivers</code> returns nothing, expand the search across the DriverStore repository:</p>

<pre><code>findstr /s /m /l "KfeP" C:\Windows\System32\DriverStore\FileRepository\*.sys</code></pre>

<p>Right-click the returned <code>.sys</code> file, open <strong>Properties &gt; Details</strong>, and read the <strong>Product Name</strong> and <strong>Company</strong> fields. You now have irrefutable proof of which hardware or software driver is leaking RAM.</p>

<h2>3. Common Windows 11 Pool Tags and Exact Fixes</h2>
<p>In production troubleshooting across laptops and gaming desktops, more than 80% of Non-Paged Pool leaks trace back to a handful of network, RGB, security, or filesystem filter drivers. Use the reference table below to match common tags and apply the clean fix.</p>

<table>
  <thead>
    <tr>
      <th>Pool Tag</th>
      <th>Subsystem / Typical Culprit</th>
      <th>Root Cause</th>
      <th>Verified Remediation</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>Ndu </code> / <code>NdFm</code></td>
      <td>Windows Network Data Usage Monitor (<code>ndu.sys</code>) triggered by Killer/Realtek NICs</td>
      <td>Packet inspection callback leaks NDIS buffer descriptors under heavy torrent/streaming traffic</td>
      <td>Update NIC driver to pure INF; if leak persists, disable NDU metering or replace vendor Killer Control Center</td>
    </tr>
    <tr>
      <td><code>Kfe*</code> / <code>Rtk*</code></td>
      <td>Intel Killer Networking / Realtek Gaming LAN Bandwidth Control</td>
      <td>Vendor packet-prioritization filter driver retains socket metadata after connections close</td>
      <td>Uninstall Killer Performance Suite; install clean Intel/Realtek driver-only package via Device Manager</td>
    </tr>
    <tr>
      <td><code>File</code> / <code>FltM</code></td>
      <td>Antivirus, cloud sync, or backup minifilter drivers</td>
      <td>Two real-time scanners or shadow-copy filters deadlock on file handle close (<code>IRP_MJ_CLOSE</code>)</td>
      <td>Audit active filters with <code>fltmc filters</code>; uninstall duplicate AV or outdated cloud drive agents</td>
    </tr>
    <tr>
      <td><code>Mdl </code> / <code>Irp </code></td>
      <td>USB hubs, Thunderbolt docks, or motherboard RGB daemons</td>
      <td>I/O Request Packets or Memory Descriptor Lists never complete when a USB device enters selective suspend</td>
      <td>Update motherboard chipset/BIOS; remove Armoury Crate, iCUE, or Synapse background filter services if implicated</td>
    </tr>
    <tr>
      <td><code>Cont</code> / <code>Wdf0</code></td>
      <td>GPU, capture card, or Virtual Audio Cable WDF drivers</td>
      <td>KMDF driver continuously allocates contiguous DMA buffers without releasing on device idle</td>
      <td>Perform clean DDU driver reinstall for GPU or update capture card firmware/WDF driver</td>
    </tr>
  </tbody>
</table>

<h2>4. Advanced Trace: When the Tag Is Generic (<code>Pool</code>, <code>Cont</code>, or <code>Mdl </code>)</h2>
<p>Sometimes Poolmon points to a generic Windows tag like <code>Mdl </code> or <code>Io  </code> because a third-party driver is calling a standard Windows kernel helper to allocate memory on its behalf. When <code>findstr</code> returns dozens of drivers, escalate to <strong>Windows Performance Recorder (WPR)</strong> and <strong>Windows Performance Analyzer (WPA)</strong> (part of the Windows ADK).</p>

<ol>
  <li>Open an elevated Windows Terminal and start a 60-second Heap/Pool trace while the leak is actively growing:
    <pre><code>wpr -start Pool -filemode</code></pre>
  </li>
  <li>Wait 60 to 120 seconds while performing the workload that triggers RAM growth (downloading, gaming, or waking from sleep), then save the trace:
    <pre><code>wpr -stop C:\Temp\pool_leak.etl</code></pre>
  </li>
  <li>Open <code>pool_leak.etl</code> in <strong>Windows Performance Analyzer (WPA)</strong>, configure Microsoft Symbol Server (<code>srv*C:\Symbols*https://msdl.microsoft.com/download/symbols</code>), and drag <strong>Memory &gt; Pool Graphs &gt; Pool Usage by Tag</strong> onto the analysis pane.</li>
  <li>Expand the <strong>Stack</strong> column for the growing tag. Reading the call stack from bottom to top immediately reveals the exact third-party <code>.sys</code> function that invoked <code>ExAllocatePool2</code>.</li>
</ol>

<h2>5. Fixing Network Driver Leaks Without Breaking Networking</h2>
<p>Network filter leaks are especially notorious on MSI, ASUS, Dell XPS, and Acer laptops shipping with <strong>Killer</strong> (now Intel) or <strong>Realtek Dragon</strong> adapters. The hardware silicon itself is solid, but the preinstalled "Gaming QoS" packet-shaping driver attaches an NDIS Light-Weight Filter (LWF) that leaks memory on sustained UDP or WebRTC flows. You can inspect active packet filters using a network firewall or <a href="/apps/best-bandwidth-monitor-glasswire-alternatives-portmaster-opensnitch">system-level Windows bandwidth monitor</a>, then strip the bloat safely:</p>

<ol>
  <li>Download the standalone <strong>Driver-Only (INF)</strong> package from Intel or Realtek onto your desktop before uninstalling anything.</li>
  <li>Open <strong>Settings &gt; Apps &gt; Installed apps</strong> and uninstall <em>Killer Intelligence Center</em>, <em>SmartByte</em>, <em>cFosSpeed</em>, or <em>Realtek Ethernet Controller Utility</em>. For stubborn leftover services, review our guide to <a href="/apps/best-windows-debloater-uninstaller-apps-bcuninstaller-revo-chris-titus">Windows uninstaller and debloater utilities</a>.</li>
  <li>Open <strong>Device Manager</strong> (<code>devmgmt.msc</code>), expand <strong>Network adapters</strong>, right-click your adapter &gt; <strong>Update driver &gt; Browse my computer for drivers</strong>, and point it to the extracted INF-only folder.</li>
  <li>Reboot and verify via <code>sc query ndu</code> or <code>netsh int ip show</code>. Only disable <code>Ndu</code> (<code>HKLM\SYSTEM\CurrentControlSet\Services\Ndu\Start = 4</code>) as a temporary mitigation if your updated driver still leaks under <code>Ndu </code> tags, because disabling NDU also stops Settings &gt; Network &amp; internet &gt; Data usage from recording traffic.</li>
</ol>

<h2>6. WSL2, Hyper-V, and Standby Memory Edge Cases</h2>
<p>Not every "missing RAM" scenario on Windows 11 is a broken driver. Two legitimate subsystems frequently mimic memory leaks:</p>

<ul>
  <li><strong>WSL2 (<code>vmmemWSL</code>):</strong> By default, Windows Subsystem for Linux 2 can claim up to 50% of host RAM for its Linux page cache and hold it even after containers exit. Create or edit <code>%UserProfile%\.wslconfig</code> to cap it cleanly:
    <pre><code>[wsl2]
memory=6GB
swap=2GB
autoMemoryReclaim=gradual</code></pre>
    Then run <code>wsl --shutdown</code> to reclaim memory immediately.
  </li>
  <li><strong>SSD/Storage Caching &amp; Virtual Memory Misconfiguration:</strong> If you ever disabled your pagefile or forced <code>ClearPageFileAtShutdown</code>, Windows struggles to commit memory cleanly under pressure. Leave Virtual Memory set to <strong>System managed size</strong> on your primary NVMe boot drive (see <a href="/tech/ssd-vs-nvme-vs-emmc-storage-differences-explained">SSD vs. NVMe architecture and endurance basics</a>).</li>
</ul>

<h2>7. Verification Checklist: Confirming the Leak Is Gone</h2>
<ol>
  <li>Reboot Windows 11 cleanly (hold <kbd>Shift</kbd> while clicking <strong>Restart</strong> or run <code>shutdown /r /t 0</code> to bypass Fast Startup, because Fast Startup saves kernel memory state into <code>hiberfil.sys</code> and carries leaked pools across shutdowns!).</li>
  <li>Record your baseline <strong>Non-paged pool</strong> in Task Manager 10 minutes after login (target: 250–650 MB).</li>
  <li>Run your normal heavy workload (browser tabs, downloads, games) for 4–6 hours, then close user apps and wait 5 minutes.</li>
  <li>Confirm Non-paged pool stabilizes below 900 MB and stops climbing monotonically.</li>
</ol>
""",
    },
    {
        "id": 363,
        "slug": "how-to-enable-wake-on-lan-remote-boot-pc-over-internet",
        "title": "How to Set Up Wake-on-LAN (WoL) to Power On Your Windows PC Remotely (2026)",
        "metaTitle": "Set Up Wake-on-LAN (WoL) to Boot Your PC Remotely (2026)",
        "metaDescription": "Need to turn on your desktop PC while traveling? Learn how to configure BIOS, Windows 11 NIC power states, Fast Startup bypass, and Tailscale/router WoL relays over the internet.",
        "metaKeywords": "wake on lan windows 11, enable wol bios, wake pc over internet cgnat, magic packet udp port 9, wake on lan fast startup fix, remote boot desktop pc",
        "excerpt": "Wake-on-LAN sounds simple until Windows 11 Fast Startup, Deep Sleep (ErP), and ISP Carrier-Grade NAT silently drop your Magic Packet. Here is the complete hardware-to-cloud setup that reliably boots a powered-off PC from anywhere.",
        "description": "Complete engineering guide to configuring Wake-on-LAN on Windows 11 across UEFI/BIOS S5 power states, NIC PME settings, Fast Startup fixes, local ARP binding, and CGNAT-proof remote WoL triggers.",
        "publishedAt": "2026-12-02T04:15:00.000Z",
        "updatedAt": "2026-12-02T04:15:00.000Z",
        "category": {"name": "How-To", "slug": "how-to"},
        "tags": ["Wake-on-LAN", "Windows 11", "Remote Access", "Networking", "BIOS"],
        "author": {"name": "Aditya Yogi", "slug": "aditya-yogi"},
        "altImage": "Diagram showing Wake-on-LAN remote boot sequence from mobile trigger over VPN relay to NIC standby power and BIOS S5 wake",
        "faq": [
            {
                "title": "Why does Wake-on-LAN work right after I put my PC to Sleep, but fail after a full Shut Down?",
                "description": "Windows 11 enables Fast Startup (S4 hybrid hibernation) by default on Shut Down, which puts network adapters into an unpowered D3cold state where many NIC drivers refuse to listen for Magic Packets. Disabling Fast Startup in Control Panel Power Options and disabling ErP/Deep Sleep in BIOS keeps the NIC powered in true S5 standby."
            },
            {
                "title": "Can Wake-on-LAN work over Wi-Fi instead of an Ethernet cable?",
                "description": "Standard Wake-on-LAN requires wired Gigabit/2.5G Ethernet because the motherboard supplies auxiliary 5VSB/3.3V power to the Ethernet PHY while the CPU and OS are off. A few Intel vPro and Modern Standby (S0ix) laptops support Wake-on-WLAN from Sleep, but almost no desktop motherboard wakes from a cold S5 shutdown over Wi-Fi."
            },
            {
                "title": "Why can I not forward UDP Port 9 directly from the internet on my home ISP?",
                "description": "Two reasons: first, many home ISPs place subscribers behind Carrier-Grade NAT (CGNAT), meaning you have no public IPv4 address for inbound port forwarding. Second, consumer routers expire ARP entries for powered-off PCs after 5 to 15 minutes, so the router forgets which LAN port maps to your PC's IP unless you use a local always-on relay like a Raspberry Pi or router WoL tool."
            }
        ],
        "svg_badge": "REMOTE BOOT GUIDE",
        "svg_title_1": "Set Up Wake-on-LAN (WoL)",
        "svg_title_2": "Boot Your PC From Anywhere",
        "svg_sub_1": "Configure UEFI S5 power states, Windows NIC PME flags, Fast Startup bypass,",
        "svg_sub_2": "and reliable remote Magic Packet relays that survive CGNAT and ARP expiry.",
        "svg_cards": [
            {
                "title": "UEFI Power",
                "sub": "Enable PCIe wake",
                "b1": "Disable ErP / Deep Sleep S5",
                "b2": "Enable Power On by PCI-E",
                "b3": "Verify NIC link LED stays lit",
            },
            {
                "title": "Windows NIC",
                "sub": "Driver & S4 bypass",
                "b1": "Disable Fast Startup (S4)",
                "b2": "Enable Wake on Magic Packet",
                "b3": "Turn off Energy Efficient Eth",
            },
            {
                "title": "Internet Relay",
                "sub": "Survive CGNAT & ARP",
                "b1": "Use Raspberry Pi / Pi-hole",
                "b2": "Or router SSH/VPN WoL trigger",
                "b3": "Pair with Tailscale/RustDesk",
            },
        ],
        "diagram_title": "End-to-End Wake-on-LAN (WoL) Remote Boot Architecture",
        "diagram_subtitle": "How a mobile trigger crosses CGNAT via an always-on LAN relay to wake a powered-off PC",
        "diagram_takeaway": "Never rely on raw WAN port-forwarding; trigger the Magic Packet from an always-on LAN device.",
        "diagram_steps": [
            {
                "title": "1. Mobile Trigger",
                "line1": "Connect via VPN / SSH",
                "line2": "Send wake command to LAN",
                "metric": "Works across CGNAT",
            },
            {
                "title": "2. LAN Relay Host",
                "line1": "Router, Pi, or NAS receives",
                "line2": "Emits L2 Magic Packet",
                "metric": "6x FF + 16x Target MAC",
            },
            {
                "title": "3. Standby NIC PHY",
                "line1": "3.3Vaux powers Ethernet",
                "line2": "Link stays up at 10/100M",
                "metric": "ErP Off / PME# Enabled",
            },
            {
                "title": "4. UEFI S5 Boot",
                "line1": "NIC asserts WAKE# line",
                "line2": "PSU starts, Windows boots",
                "metric": "Ready for Remote Desktop",
            },
        ],
        "html": r"""
<p class="lead">Leaving a high-wattage desktop PC running 24/7 just so you can access files or launch a remote session while traveling wastes electricity and wears down fans. <strong>Wake-on-LAN (WoL)</strong> solves this cleanly by keeping only your motherboard's Ethernet controller awake on a sub-1-watt standby rail so a 102-byte <strong>Magic Packet</strong> can power on the machine from a cold shutdown.</p>

<p>In practice, however, 70% of first-time WoL setups fail silently. Windows 11's Fast Startup hijacks the shutdown state, motherboard ErP compliance kills standby power to PCIe slots, and ISP Carrier-Grade NAT (CGNAT) blocks inbound UDP packets from the internet. Follow this four-layer engineering walkthrough to build a rock-solid Wake-on-LAN pipeline that works both on your home Wi-Fi and across cellular networks.</p>

<h2>How Wake-on-LAN Works Under the Hood</h2>
<p>A Wake-on-LAN Magic Packet is a raw Layer 2 Ethernet broadcast frame (commonly encapsulated in UDP port <code>9</code> or <code>7</code>) containing a 6-byte header of <code>FF FF FF FF FF FF</code> followed immediately by your target network card's 6-byte MAC address repeated <strong>16 consecutive times</strong>. Even when your CPU, RAM, and NVMe drives are completely powered off (ACPI <strong>S5 Soft Off</strong> state), your ATX power supply continues delivering <code>+5VSB</code> standby voltage, which motherboard regulators step down to <code>3.3Vaux</code> for the Ethernet PHY.</p>

<p>When the Ethernet PHY sees those 16 repetitions of its own MAC address on the wire, it pulls the motherboard's <code>PME#</code> (Power Management Event) or PCIe <code>WAKE#</code> pin low, signaling the Super I/O chip to turn on the main PSU rails—exactly as if someone walked up and pressed the physical power button on your case.</p>

<figure class="my-6"><img src="/posts/how-to-enable-wake-on-lan-remote-boot-pc-over-internet-diagram.svg" alt="Wake-on-LAN architecture diagram showing mobile trigger through VPN relay to standby NIC and UEFI boot" width="1200" height="460" /><figcaption>Reliable internet Wake-on-LAN architecture: trigger a local LAN relay (router, Raspberry Pi, or NAS) over a mesh VPN so Layer 2 Magic Packets never get blocked by CGNAT or router ARP expiration.</figcaption></figure>

<h2>Step 1: Configure UEFI/BIOS Power States (Critical Hardware Layer)</h2>
<p>If your motherboard cuts auxiliary power to the Ethernet port on shutdown, no Windows setting can rescue Wake-on-LAN. Reboot your PC, press <kbd>Del</kbd> or <kbd>F2</kbd> to enter UEFI Setup, switch to <strong>Advanced Mode</strong>, and verify these three settings:</p>

<table>
  <thead>
    <tr>
      <th>UEFI / BIOS Setting</th>
      <th>Required Value</th>
      <th>Where Manufacturers Hide It</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Power On By PCI-E / PCI</strong> (or Wake on LAN)</td>
      <td><strong>Enabled</strong></td>
      <td>ASUS: <em>Advanced &gt; APM Configuration</em>; MSI: <em>Settings &gt; Advanced &gt; Wake Up Event Setup</em>; Gigabyte: <em>Settings &gt; Platform Power</em></td>
    </tr>
    <tr>
      <td><strong>ErP Ready / Deep Sleep (S4/S5)</strong></td>
      <td><strong>Disabled</strong></td>
      <td><em>APM Configuration</em> or <em>Platform Power</em>. ErP Lot 6 compliance drops standby draw under 0.5W by killing NIC <code>3.3Vaux</code> power!</td>
    </tr>
    <tr>
      <td><strong>Onboard LAN Controller / Network Stack</strong></td>
      <td><strong>Enabled</strong> (Network Stack optional)</td>
      <td><em>Onboard Devices Configuration</em>. Keep Onboard LAN active; you do not need PXE boot enabled.</td>
    </tr>
  </tbody>
</table>

<p><strong>Hardware Litmus Test:</strong> Save BIOS changes, boot into Windows, then perform a normal Shut Down. Look at the back of your PC where the Ethernet cable plugs in. If an amber or green link LED stays lit (or blinks slowly) on the PC's RJ45 jack and on your router/switch port while the PC is off, your hardware standby power is working. If all LEDs on the NIC are dead dark, re-check BIOS <em>ErP Ready</em> or try a different motherboard BIOS revision.</p>

<h2>Step 2: Configure Windows 11 NIC Power Management</h2>
<p>Next, instruct the Windows network driver to keep Wake-on-LAN armed when handing the hardware back to UEFI during shutdown.</p>

<ol>
  <li>Press <kbd>Win</kbd> + <kbd>X</kbd> and open <strong>Device Manager</strong>.</li>
  <li>Expand <strong>Network adapters</strong>, right-click your wired Ethernet adapter (e.g., <em>Intel(R) Ethernet Controller I225-V</em> or <em>Realtek Gaming 2.5GbE Family Controller</em>), and select <strong>Properties</strong>.</li>
  <li>Open the <strong>Power Management</strong> tab and check all three boxes (if present):
    <ul>
      <li><strong>Allow the computer to turn off this device to save power</strong> (must be checked for Windows to allow the wake checkbox below on many Intel/Realtek drivers)</li>
      <li><strong>Allow this device to wake the computer</strong></li>
      <li><strong>Only allow a magic packet to wake the computer</strong> (prevents random broadcast chatter from waking your PC at 3 AM)</li>
    </ul>
  </li>
  <li>Switch to the <strong>Advanced</strong> tab and verify these driver properties:
    <ul>
      <li><strong>Wake on Magic Packet:</strong> <code>Enabled</code></li>
      <li><strong>Shutdown Wake-On-Lan:</strong> <code>Enabled</code> (critical on Realtek adapters!)</li>
      <li><strong>Wake on Pattern Match:</strong> <code>Disabled</code> (optional, stops unwanted wakes)</li>
      <li><strong>Energy Efficient Ethernet (EEE) / Green Ethernet:</strong> <code>Disabled</code> (some budget switches fail to drop speed cleanly from 2.5G to 10M standby when EEE is active)</li>
      <li><strong>WOL &amp; Shutdown Link Speed:</strong> <code>10 Mbps First</code> or <code>Not Speed Down</code> (matches your switch reliably)</li>
    </ul>
  </li>
</ol>

<h2>Step 3: Disable Windows 11 Fast Startup (The #1 Hidden Trap)</h2>
<p>By default, clicking <strong>Shut Down</strong> in Windows 11 does not perform a true ACPI S5 shutdown—it signs you out and writes the Windows kernel session to disk using <strong>Fast Startup (S4 Hybrid Boot)</strong>. Many Intel and Realtek drivers explicitly disarm Wake-on-LAN during S4 hibernation while arming it properly during true S5 shutdowns.</p>

<ol>
  <li>Open the classic <strong>Control Panel</strong> (search <code>control</code> in Start) and go to <strong>Hardware and Sound &gt; Power Options &gt; Choose what the power buttons do</strong>.</li>
  <li>Click <strong>Change settings that are currently unavailable</strong> (requires Administrator).</li>
  <li>Uncheck <strong>Turn on fast startup (recommended)</strong> and click <strong>Save changes</strong>.</li>
  <li>Alternatively, enforce it cleanly in an elevated Command Prompt:
    <pre><code>reg add "HKLM\SYSTEM\CurrentControlSet\Control\Session Manager\Power" /v HiberbootEnabled /t REG_DWORD /d 0 /f</code></pre>
  </li>
</ol>

<h2>Step 4: Find Your MAC Address and Test Locally First</h2>
<p>Before attempting remote internet waking, verify local LAN WoL works 100% of the time. Open Windows Terminal and run:</p>

<pre><code>ipconfig /all</code></pre>

<p>Locate your Ethernet adapter and copy the <strong>Physical Address</strong> (e.g., <code>A8-A1-59-4B-2C-10</code>). Now assign a <strong>DHCP Static Lease (IP Reservation)</strong> for that MAC address inside your home router's admin page so your PC always receives the same LAN IP (e.g., <code>192.168.1.50</code>).</p>

<p>Shut down the PC completely, wait 30 seconds, and send a Magic Packet from your smartphone on the same home Wi-Fi using a clean open-source app like <em>Wake On Lan</em> (Android) or <em>Mocha WOL</em> (iOS), targeting your PC's MAC address and subnet broadcast address (<code>192.168.1.255</code>, UDP port <code>9</code>). Your PC fans should spin up within 2 seconds.</p>

<h2>Step 5: Booting Your PC Over the Internet (Bypassing CGNAT &amp; ARP Expiry)</h2>
<p>Guides from 2012 told users to simply forward UDP port 9 on their router to <code>192.168.1.255</code>. On modern networks, that approach fails for three reasons: consumer routers block directed subnet broadcasts from WAN for security (Smurf attack prevention), routers flush the target PC's ARP table entry within minutes of shutdown, and most fiber/5G ISPs place homes behind <a href="/tech/cgnat-carrier-grade-nat-ipv6-port-forwarding-limitations-explained">Carrier-Grade NAT (CGNAT)</a> where inbound port forwarding does not work at all.</p>

<p>The reliable 2026 solution is an <strong>always-on local relay</strong> that sits inside your home LAN (drawing 2–4 watts) and broadcasts the Layer 2 Magic Packet on demand:</p>

<h3>Option A: Router Built-In WoL + Mesh VPN (Zero Extra Hardware)</h3>
<p>If your router runs <strong>ASUSWRT-Merlin</strong>, <strong>OpenWrt</strong>, <strong>GL.iNet</strong>, or <strong>UniFi</strong>, it already has a Wake-on-LAN button inside its web UI and CLI. Install <a href="/apps/best-mesh-vpn-remote-access-apps-tailscale-zerotier-netbird">Tailscale or ZeroTier</a> directly on compatible routers (GL.iNet, OpenWrt, pfSense/OPNsense) or enable ASUS Instant Guard / WireGuard server if you have a public IP. When away from home, connect to your home VPN and either click Wake in the router interface or SSH in and run:</p>

<pre><code># On OpenWrt / Linux router
etherwake -i br-lan A8:A1:59:4B:2C:10</code></pre>

<h3>Option B: Raspberry Pi / Always-On Mini Server + Tailscale (Works Behind CGNAT)</h3>
<p>If you already run a Raspberry Pi for <a href="/how-to/how-to-set-up-pi-hole-network-wide-ad-blocker-home-router-dns">network-wide Pi-hole DNS blocking</a> or Home Assistant, it makes the ultimate CGNAT-proof WoL relay because Tailscale establishes an outbound WireGuard tunnel with zero router port forwarding:</p>

<ol>
  <li>Install Tailscale and <code>wakeonlan</code> on the Raspberry Pi:
    <pre><code>sudo apt update &amp;&amp; sudo apt install -y wakeonlan</code></pre>
  </li>
  <li>From your phone anywhere in the world (connected to your Tailscale tailnet), open Termius or any SSH client, connect to the Pi's Tailscale IP, and execute:
    <pre><code>wakeonlan A8:A1:59:4B:2C:10</code></pre>
  </li>
  <li>For one-tap convenience on Android or iPhone, install <strong>Home Assistant</strong> or <strong>UpSnap</strong> (a self-hosted Docker WoL dashboard) on the Pi and access it securely over Tailscale.</li>
</ol>

<h2>Step 6: Connecting Once the PC Boots &amp; Common Edge Cases</h2>
<p>Once your PC powers on, it will sit at the Windows 11 lockscreen waiting for a remote session. Pair Wake-on-LAN with Tailscale + <a href="/apps/best-remote-desktop-apps-android-rustdesk-moonlight">RustDesk, Moonlight, or Windows Remote Desktop</a> configured to start automatically as a Windows System Service (so you do not need to log in locally first). If your PC runs BitLocker with a pre-boot PIN, remember that WoL cannot enter a pre-boot keyboard PIN remotely; standard TPM-only BitLocker unlocks automatically on boot without blocking remote access.</p>

<h3>Edge Case 1: WoL Breaks After a Windows Feature Update or Power Outage</h3>
<p>Two recurring real-world events silently break Wake-on-LAN months after a flawless setup:</p>
<ul>
  <li><strong>Major Windows 11 Cumulative/Feature Updates:</strong> Feature updates (such as 24H2 or 25H2) regularly reset <code>HiberbootEnabled</code> back to <code>1</code> (turning Fast Startup back on) and occasionally overwrite Intel/Realtek NIC driver properties back to factory defaults. Keep a two-line PowerShell check ready whenever WoL stops waking from S5 shutdown, and inspect <a href="/how-to/how-to-stop-router-bufferbloat-fix-gaming-ping-spikes-sqm">router QoS/LAN port stability</a> if packets fail intermittently.</li>
  <li><strong>Brief AC Power Outages While Traveling:</strong> When wall power drops for even 2 seconds and returns, most ATX motherboards cut the <code>+5VSB</code> standby rail completely. Upon AC restoration, the Ethernet PHY on many boards remains uninitialized until the system completes one boot cycle—meaning a remote Magic Packet cannot wake a PC that lost wall power while already shut down. If your area experiences frequent power cuts, plug the desktop into an online UPS and set BIOS <strong>Restore on AC Power Loss</strong> to <em>Last State</em>, or pair a Wi-Fi smart plug (rated for 10A/16A) with BIOS <strong>Power On After AC Loss = Power On</strong> as an emergency out-of-band cold-boot fallback.</li>
</ul>

<h3>Edge Case 2: Dual-Boot Linux / Windows NIC Power Conflicts</h3>
<p>If your desktop dual-boots Ubuntu or Arch alongside Windows 11, Linux drivers (such as <code>r8169</code> or <code>igc</code>) may leave the Ethernet adapter's WoL register disabled on shutdown unless explicitly armed. Check and enforce Magic Packet wake on Linux via <code>ethtool</code>:</p>

<pre><code>sudo ethtool enp4s0 | grep Wake-on
# Target output: Wake-on: g (magic packet)
sudo ethtool -s enp4s0 wol g</code></pre>

<p>Make it persistent with NetworkManager using <code>nmcli connection modify "Wired connection 1" 802-3-ethernet.wake-on-lan magic</code> so shutting down from either OS leaves the PHY ready for your remote trigger.</p>
""",
    },
    {
        "id": 364,
        "slug": "how-to-fix-windows-usb-device-descriptor-request-failed-error",
        "title": "How to Fix 'Unknown USB Device (Device Descriptor Request Failed)' on Windows 11 (2026)",
        "metaTitle": "Fix 'Unknown USB Device (Device Descriptor Request Failed)' (2026)",
        "metaDescription": "Getting 'Device Descriptor Request Failed' in Windows 11 Device Manager? Fix USB enumeration faults, power brownouts, Selective Suspend bugs, and dead D+/D- cable pins.",
        "metaKeywords": "unknown usb device device descriptor request failed, windows 11 usb error code 43, usb enumeration failed fix, usb selective suspend disable, usb-c cable no data",
        "excerpt": "When Windows 11 flashes 'Unknown USB Device (Device Descriptor Request Failed)' with Error Code 43, the USB host controller could not read the gadget's basic identity packet. Learn how to separate bad cables and brownout ports from Windows power-state bugs.",
        "description": "Technical troubleshooting guide for Windows 11 'Unknown USB Device (Device Descriptor Request Failed)' Error Code 43, covering USB enumeration handshakes, EC power drains, xHCI controller resets, Selective Suspend overrides, and USBTreeView diagnostics.",
        "publishedAt": "2026-12-02T04:30:00.000Z",
        "updatedAt": "2026-12-02T04:30:00.000Z",
        "category": {"name": "How-To", "slug": "how-to"},
        "tags": ["Windows 11", "USB Troubleshooting", "Error Code 43", "Hardware", "Drivers"],
        "author": {"name": "Aditya Yogi", "slug": "aditya-yogi"},
        "altImage": "Diagram illustrating USB enumeration sequence and where Device Descriptor Request Failed occurs on Windows 11",
        "faq": [
            {
                "title": "What does 'Device Descriptor Request Failed' actually mean?",
                "description": "When you plug in a USB peripheral, the host controller resets the port and sends a GET_DESCRIPTOR setup packet over the D+/D- data lines to ask the device for its Vendor ID (VID), Product ID (PID), and power requirements. If the device draws power but fails to return a valid 18-byte descriptor within the timeout window, Windows flags it as an Unknown USB Device with Code 43."
            },
            {
                "title": "Can a bad USB-C cable trigger Device Descriptor Request Failed even if it still charges my phone?",
                "description": "Yes, very often. Many cheap charging cables omit or break the D+ and D- differential data wires while leaving VBUS (5V) and GND intact. Your phone or controller receives power and wakes up, but the host PC receives electrical noise or zero data response during the descriptor handshake."
            },
            {
                "title": "Is 'Device Descriptor Request Failed' always a dead USB port or broken drive?",
                "description": "No. On laptops and desktops, a wedged Embedded Controller (EC), corrupt Fast Startup power cache, or Windows USB Selective Suspend bug frequently freezes the xHCI controller state. Performing a full 60-second AC power drain and reinstalling the USB Root Hub driver resolves software-locked ports in minutes."
            }
        ],
        "svg_badge": "USB ENUMERATION FIX",
        "svg_title_1": "Fix Unknown USB Device",
        "svg_title_2": "Descriptor Request Failed",
        "svg_sub_1": "Isolate broken D+/D- cables, USB port power brownouts, and wedged xHCI",
        "svg_sub_2": "host controllers in Windows 11 using hardware resets and USBTreeView.",
        "svg_cards": [
            {
                "title": "Physical Layer",
                "sub": "Cable & port triage",
                "b1": "Test direct rear motherboard",
                "b2": "Swap to certified data cable",
                "b3": "Check 5V VBUS drop on hubs",
            },
            {
                "title": "EC & xHCI Reset",
                "sub": "Flush wedged controller",
                "b1": "Hard power drain (60s hold)",
                "b2": "Uninstall Unknown USB device",
                "b3": "Bypass Windows Fast Startup",
            },
            {
                "title": "Power Policies",
                "sub": "Stop premature sleep",
                "b1": "Disable USB Selective Suspend",
                "b2": "Uncheck Hub power turn-off",
                "b3": "Update chipset & BIOS AGESA",
            },
        ],
        "diagram_title": "USB Enumeration Handshake & Error Code 43 Failure Points",
        "diagram_subtitle": "Tracing why Windows 11 rejects a peripheral before loading its device driver",
        "diagram_takeaway": "Rule out passive hubs and power-only cables first, then flush EC and xHCI controller states.",
        "diagram_steps": [
            {
                "title": "1. VBUS Attach",
                "line1": "5V rail powers peripheral",
                "line2": "D+ / D- pull-up signals host",
                "metric": "Host detects plug-in",
            },
            {
                "title": "2. Port Reset",
                "line1": "xHCI sends SE0 reset pulse",
                "line2": "Negotiates LS/FS/HS/SS speed",
                "metric": "Speed chirp handshake",
            },
            {
                "title": "3. GET_DESCRIPTOR",
                "line1": "Host requests 18-byte ID",
                "line2": "Fails if D+/D- noisy or dead",
                "metric": "Error Code 43 triggered",
            },
            {
                "title": "4. Clean Recovery",
                "line1": "EC drain + Root Hub reset",
                "line2": "Direct port + data cable",
                "metric": "Valid VID/PID returned",
            },
        ],
        "html": r"""
<p class="lead">You plug an external SSD, mechanical keyboard, microcontroller, or smartphone into your Windows 11 PC, and instead of mounting cleanly, Windows plays the disconnect chime and pops up a toast: <em>"USB device not recognized."</em> Opening Device Manager reveals <strong>Unknown USB Device (Device Descriptor Request Failed)</strong> stamped with a yellow exclamation triangle and <strong>Error Code 43</strong>.</p>

<p>Because Windows fails at the very first step of USB communication—before it even knows <em>what</em> kind of device you plugged in—reinstalling your printer, phone, or mouse driver does nothing. You have to fix the physical signaling, power delivery, or host controller state preventing the initial <strong>USB enumeration handshake</strong>.</p>

<h2>What Actually Happens During a Failed Descriptor Request?</h2>
<p>Every USB connection follows a strict hardware protocol defined by the USB Implementers Forum (USB-IF). The moment you insert a plug:</p>

<ol>
  <li><strong>Power-Up:</strong> The host supplies 5V across the <code>VBUS</code> and <code>GND</code> pins, waking the peripheral's internal USB controller.</li>
  <li><strong>Signaling Detection:</strong> The device pulls either the <code>D+</code> or <code>D-</code> data wire up to 3.3V through a 1.5 k&Omega; resistor so the PC knows something is attached and at what base speed.</li>
  <li><strong>Bus Reset &amp; Enumeration:</strong> Your motherboard's xHCI host controller resets the port and dispatches a standard control transfer—<code>GET_DESCRIPTOR (Device)</code>—to address <code>0</code>, asking for an 18-byte packet containing the device's <strong>Vendor ID (VID)</strong>, <strong>Product ID (PID)</strong>, and USB class.</li>
</ol>

<p>If the PC sends that request three times and gets garbage electrical noise, a timeout, or silence back, Windows gives up and logs <strong>Device Descriptor Request Failed</strong>. Notice what that implies: <em>the device got enough 5V power to pull a data line high (so Windows noticed a plug-in), but failed to talk cleanly over the data pins.</em></p>

<figure class="my-6"><img src="/posts/how-to-fix-windows-usb-device-descriptor-request-failed-error-diagram.svg" alt="USB enumeration handshake diagram showing VBUS attach, port reset, GET_DESCRIPTOR failure, and recovery" width="1200" height="460" /><figcaption>Anatomy of USB Error Code 43: Windows detects the initial electrical attach on VBUS/pull-up resistors, then fails when the peripheral cannot return its 18-byte VID/PID descriptor.</figcaption></figure>

<h2>Step 1: Instant Physical Triage (Cables, Hubs, and Brownout Ports)</h2>
<p>Before diving into Windows registry or driver resets, eliminate the three hardware causes responsible for over half of descriptor failures:</p>

<ul>
  <li><strong>Swap Out Power-Only or Damaged Cables:</strong> Many bundled USB-C charging cables either lack internal data pairs or suffer fatigued solder joints on the <code>D+</code>/<code>D-</code> pins. See our guide on <a href="/tech/usb-c-cable-types-charging-wattage-data-speed-guide">USB-C cable wiring, wattage, and data lane standards</a> and test with a short, verified data-rated cable.</li>
  <li><strong>Bypass Front-Panel PC Cases and Unpowered Hubs:</strong> Front-panel USB headers travel over long unshielded internal wires that pick up electromagnetic interference and suffer voltage sag. Plug the device directly into a rear motherboard I/O port (USB 2.0 black ports are often the cleanest for keyboards, audio interfaces, and microcontrollers, while external NVMe enclosures belong on rear USB 3.2 Gen 2/USB4 ports—learn more about <a href="/tech/displayport-alt-mode-usb4-thunderbolt-5-bandwidth-explained">USB4 and high-speed host lane architecture</a>).</li>
  <li><strong>Inspect for Lint or Oxidized Contacts:</strong> Just like smartphones suffer from pocket debris preventing clean pin mating (see <a href="/how-to/how-to-fix-android-phone-not-charging-usb-c-port-moisture-lint">USB-C port debris cleaning methods</a>), oxidized desktop ports or bent Type-A tongues short data lines to ground.</li>
</ul>

<h2>Step 2: Perform a True Hardware EC Power Drain</h2>
<p>Both desktop motherboards and laptops use an always-on <strong>Embedded Controller (EC)</strong> and xHCI controller that keep residual charge even when Windows shuts down. If an over-current spike or static discharge wedged a USB port's power switch IC, a normal reboot will <em>not</em> clear it.</p>

<ol>
  <li>Save your work and shut down Windows completely while holding <kbd>Shift</kbd> (this forces a true shutdown rather than Fast Startup).</li>
  <li><strong>Desktop PCs:</strong> Flip the PSU rocker switch to <strong>OFF (O)</strong>, unplug the AC power cable from the wall, and disconnect all non-essential USB hubs/peripherals. Press and hold the PC case's <strong>Power button for 30 to 45 seconds</strong> to bleed all motherboard capacitors.</li>
  <li><strong>Laptops:</strong> Unplug the charger and all USB dongles. Press and hold the <strong>Power button for 30 to 60 seconds</strong> (some Lenovo/Dell business laptops also have a recessed emergency reset pinhole on the bottom cover).</li>
  <li>Wait 60 seconds, reconnect power, boot into Windows, and test the USB device alone in a clean port.</li>
</ol>

<h2>Step 3: Uninstall Ghost Entries and Reset USB Root Hubs</h2>
<p>If Windows cached a broken configuration state for the port, purging the Unknown Device and refreshing the xHCI Root Hub forces a clean re-enumeration.</p>

<ol>
  <li>Right-click the Start button and select <strong>Device Manager</strong>.</li>
  <li>Click <strong>View &gt; Show hidden devices</strong> in the top menu bar.</li>
  <li>Expand <strong>Universal Serial Bus controllers</strong>.</li>
  <li>Right-click <strong>Unknown USB Device (Device Descriptor Request Failed)</strong> and select <strong>Uninstall device</strong>. (If multiple greyed-out Unknown USB Devices exist, uninstall all of them.)</li>
  <li>Still under <strong>Universal Serial Bus controllers</strong>, right-click <strong>USB Root Hub (USB 3.0)</strong> &gt; <strong>Uninstall device</strong> (Warning: your USB mouse and keyboard will temporarily stop working for 5–10 seconds until reboot—use keyboard shortcuts or ensure you can tap the power button/reboot cleanly).</li>
  <li>Restart the PC via Start &gt; Restart so Windows rebuilds the USB host controller stack fresh.</li>
</ol>

<h2>Step 4: Disable USB Selective Suspend &amp; Root Hub Power Saving</h2>
<p>Windows 11 aggressively powers down idle USB endpoints using <strong>USB Selective Suspend</strong>. Some external DACs, capture cards, and SSD enclosures wake up too slowly when Windows fires a descriptor query right after waking a suspended port, immediately triggering Error Code 43.</p>

<table>
  <thead>
    <tr>
      <th>Setting Location</th>
      <th>Exact Option to Change</th>
      <th>Impact</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Control Panel &gt; Power Options &gt; Change plan settings &gt; Change advanced power settings</strong></td>
      <td><em>USB settings &gt; USB selective suspend setting</em> &rarr; Set to <strong>Disabled</strong> (Plugged in &amp; On battery)</td>
      <td>Stops Windows from cutting power to idle USB ports</td>
    </tr>
    <tr>
      <td><strong>Device Manager &gt; Universal Serial Bus controllers &gt; USB Root Hub (USB 3.0) &gt; Properties &gt; Power Management</strong></td>
      <td>Uncheck <strong>Allow the computer to turn off this device to save power</strong></td>
      <td>Keeps root hub transceiver continuously ready for descriptor polls</td>
    </tr>
    <tr>
      <td><strong>Settings &gt; Bluetooth &amp; devices &gt; USB</strong></td>
      <td>Toggle off <em>USB battery saver</em> (on laptops where visible)</td>
      <td>Prevents Modern Standby from dropping peripheral power</td>
    </tr>
  </tbody>
</table>

<h2>Step 5: Disable Fast Startup &amp; Update Motherboard Chipset / BIOS</h2>
<p>Windows 11 Fast Startup saves kernel driver states—including broken USB xHCI enumerations—into <code>hiberfil.sys</code> across shutdowns. Turn it off via an elevated terminal:</p>

<pre><code>powercfg /h off
# Or keep hibernation while disabling only Fast Startup:
reg add "HKLM\SYSTEM\CurrentControlSet\Control\Session Manager\Power" /v HiberbootEnabled /t REG_DWORD /d 0 /f</code></pre>

<p>Finally, if the error occurs across multiple brand-new USB 3.x ports on an AMD AM4/AM5 or Intel 12th–15th Gen motherboard, install the latest <strong>AMD Chipset Drivers</strong> or <strong>Intel Chipset INF / Serial IO</strong> directly from AMD, Intel, or your motherboard vendor—never rely solely on Windows Update for xHCI controller firmware. Checking kernel pool tags via our <a href="/how-to/how-to-fix-windows-11-high-ram-memory-leak-non-paged-pool">Windows 11 Non-Paged Pool driver diagnostics guide</a> can also reveal if a broken USB filter driver is leaking I/O request packets (<code>Irp </code> / <code>Mdl </code>) at the same time.</p>

<h2>Step 6: Verify With USB Device Tree Viewer (Hardware vs. Software Proof)</h2>
<p>Still unsure whether your external SSD enclosure or USB stick itself has a dead controller chip? Download Uwe Sieber's free <strong>USB Device Tree Viewer (UsbTreeView)</strong>. Select the failing port in the left pane and inspect the right-hand summary:</p>

<ul>
  <li>If <code>ConnectionStatus</code> reads <strong>DeviceFailedEnumeration</strong> and <code>bLength</code> / <code>idVendor</code> are <code>0x0000</code> even after testing on a <em>second</em> computer (or a Linux live USB), the peripheral's internal USB bridge IC or flash PCB has physically failed.</li>
  <li>If the device enumerates with a proper VID/PID on a second PC or in BIOS/UEFI (for example, a USB keyboard works inside BIOS setup before Windows loads), your hardware is healthy and the fault lies exclusively in a Windows filter driver or corrupted registry class key.</li>
</ul>

<h2>Step 7: Remove Stuck USB Filter Drivers &amp; Handle Specific Devices</h2>
<p>Third-party virtual USB utilities (USB/IP clients, older Logitech/Razer macro suites, VirtualBox USB filters, and smartphone flashing drivers) inject <code>UpperFilters</code> or <code>LowerFilters</code> into the Windows USB controller class. When uninstalled poorly, they leave orphaned filter references that block every new USB descriptor handshake.</p>

<ol>
  <li>Open <strong>Registry Editor</strong> (<code>regedit.exe</code>) and create a backup via <strong>File &gt; Export</strong> first.</li>
  <li>Navigate to:
    <pre><code>HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Control\Class\{36fc9e60-c465-11cf-8056-444553540000}</code></pre>
  </li>
  <li>Look in the right pane for <code>UpperFilters</code> or <code>LowerFilters</code>. Note any unfamiliar third-party entries (do <em>not</em> touch non-USB keys). If a known removed app (such as <code>VBoxUSBMon</code> or <code>libusb0</code>) is listed there while its driver file is gone, removing that stale value and rebooting immediately restores USB enumeration across all ports.</li>
</ol>

<h3>Device-Specific Edge Cases</h3>
<ul>
  <li><strong>External NVMe / SATA Enclosures:</strong> High-draw NVMe SSDs spike over 900 mA during spin-up and initial controller handshake. A thin 1-meter USB-A to USB-C adapter cable frequently causes a voltage brownout mid-<code>GET_DESCRIPTOR</code>, producing intermittent Code 43 errors. Switch to a direct 10 Gbps USB-C to USB-C port on the rear motherboard or a powered USB 3.2 hub.</li>
  <li><strong>Android Phones in Fastboot / ADB Mode:</strong> If a phone triggers <em>Device Descriptor Request Failed</em> only when entering Fastboot on an AMD Ryzen desktop, plug the phone through an inexpensive USB 2.0 hub—AMD AM4/AM5 xHCI controllers are notorious for strict timing mismatches against legacy Qualcomm/MediaTek Fastboot bootloaders over direct USB 3.x ports.</li>
  <li><strong>ESP32, Arduino &amp; CH340/CP2102 Microcontrollers:</strong> Cheap USB-to-UART clone chips occasionally fail enumeration on Windows 11 when USB 3.0 Link Power Management sends a rapid LPM sleep state before the crystal oscillator stabilizes. Testing on a USB 2.0 port or disabling Selective Suspend solves it cleanly.</li>
</ul>

<h2>Step 8: Read Windows Kernel USB Logs in Event Viewer</h2>
<p>If the failure returns intermittently, Windows records the exact hardware port path and failure code inside the Kernel-PnP and USB-USBHUB3 logs:</p>
<ol>
  <li>Press <kbd>Win</kbd> + <kbd>X</kbd> and open <strong>Event Viewer</strong>.</li>
  <li>Navigate to <strong>Applications and Services Logs &gt; Microsoft &gt; Windows &gt; USB-USBHUB3-Analytic</strong> (right-click &gt; <em>View &gt; Show Analytic and Debug Logs</em> if hidden, or check <strong>System</strong> log for <code>Kernel-PnP</code> Event ID <code>219</code> / <code>411</code>).</li>
  <li>Filter for warnings containing <code>Device Descriptor Request Failed</code> or <code>ResetPort</code>. If multiple devices on the <em>same</em> Root Hub port path fail simultaneously, that specific motherboard USB header or Type-C redriver chip is failing under load, and shifting devices to a secondary controller port (e.g., CPU-direct rear USB vs. chipset ports) resolves the instability.</li>
</ol>
""",
    },
    {
        "id": 365,
        "slug": "how-to-clone-nvme-ssd-to-larger-drive-without-reinstalling-windows",
        "title": "How to Clone Your Windows NVMe SSD to a Larger Drive Without Reinstalling Apps (2026)",
        "metaTitle": "Clone Windows NVMe SSD to Larger Drive Without Reinstalling (2026)",
        "metaDescription": "Upgrading a 512GB NVMe SSD to 2TB or 4TB? Learn how to clone Windows 11 cleanly with Rescuezilla or Macrium, move the WinRE partition, and expand C: without boot errors.",
        "metaKeywords": "clone nvme ssd to larger drive, clone windows 11 without reinstalling, rescuezilla nvme clone, expand c drive recovery partition blocking, gpt efi clone boot fix",
        "excerpt": "Cloning a smaller Windows 11 NVMe SSD onto a 2 TB or 4 TB drive breaks for many users because the Windows Recovery (WinRE) partition traps C: from expanding, or BitLocker/BCD UUIDs fail on boot. Here is the clean, zero-reinstall workflow.",
        "description": "Step-by-step guide to cloning a Windows 11 NVMe SSD to a larger drive using Rescuezilla or Macrium Reflect Free/Trial, handling BitLocker, GPT/EFI partitions, moving WinRE so C: can expand, and verifying 4K alignment.",
        "publishedAt": "2026-12-02T04:45:00.000Z",
        "updatedAt": "2026-12-02T04:45:00.000Z",
        "category": {"name": "How-To", "slug": "how-to"},
        "tags": ["NVMe SSD", "Disk Cloning", "Windows 11", "Storage Upgrade", "Partitioning"],
        "author": {"name": "Aditya Yogi", "slug": "aditya-yogi"},
        "altImage": "Workflow diagram for cloning a Windows 11 NVMe SSD to a larger drive, including BitLocker suspension, WinRE relocation, and C drive expansion",
        "faq": [
            {
                "title": "Why can't I extend my C: drive after cloning to a larger 2 TB SSD?",
                "description": "Windows Disk Management can only extend a partition into unallocated space that sits immediately to its right. On standard Windows 11 layouts, a 500–800 MB Recovery Partition sits directly between C: and the new empty space. You must move or temporarily relocate the Recovery Partition to the far end of the new SSD using GParted (inside Rescuezilla) or diskpart/reagentc before extending C:."
            },
            {
                "title": "Should I suspend BitLocker before cloning an NVMe drive?",
                "description": "Yes, or decrypt the drive completely if using offline Linux cloning tools like Rescuezilla or Clonezilla. While live Windows tools can clone unlocked BitLocker volumes sector-by-sector, offline Linux cloners cannot resize encrypted NTFS volumes and swapping SSD hardware changes TPM platform measurements—causing a BitLocker recovery screen if you did not suspend protection or back up your 48-digit key."
            },
            {
                "title": "What happens if I leave both the old and new cloned SSDs plugged in when booting Windows?",
                "description": "Windows assigns identical Disk Signatures and Partition GUIDs during an exact clone. Leaving both drives connected at first boot causes a Disk Signature Collision where Windows marks one drive offline or boots off the old SSD while mounting letters from the new one. Always remove the old SSD (or wipe it only after verifying the new drive boots cleanly alone)."
            }
        ],
        "svg_badge": "STORAGE MIGRATION",
        "svg_title_1": "Clone NVMe SSD Cleanly",
        "svg_title_2": "Zero Reinstalls, Full Space",
        "svg_sub_1": "Upgrade your 512GB OS drive to 2TB or 4TB without losing apps, licenses,",
        "svg_sub_2": "EFI boot entries, or trapping C: behind the Windows Recovery partition.",
        "svg_cards": [
            {
                "title": "Pre-Flight Prep",
                "sub": "Protect keys & health",
                "b1": "Suspend/decrypt BitLocker",
                "b2": "Run chkdsk & trim junk files",
                "b3": "Connect target via USB-C/M.2",
            },
            {
                "title": "Offline / Live",
                "sub": "Rescuezilla or Macrium",
                "b1": "Copy EFI, MSR, C:, & WinRE",
                "b2": "Keep 4K sector alignment",
                "b3": "Never wipe source prematurely",
            },
            {
                "title": "Swap & Expand",
                "sub": "Unlock full TB capacity",
                "b1": "Boot solely from new NVMe",
                "b2": "Slide WinRE to end of disk",
                "b3": "Extend C: into free space",
            },
        ],
        "diagram_title": "Zero-Reinstall Windows 11 NVMe SSD Cloning & Expansion Flow",
        "diagram_subtitle": "How to preserve GPT/EFI boot structures and avoid the Windows Recovery partition roadblock",
        "diagram_takeaway": "Boot from the new SSD alone first, then move WinRE to the end of the disk before extending C:.",
        "diagram_steps": [
            {
                "title": "1. Pre-Clone Audit",
                "line1": "Decrypt/suspend BitLocker",
                "line2": "Confirm GPT (not MBR) layout",
                "metric": "Save 48-digit key first",
            },
            {
                "title": "2. Block/FS Clone",
                "line1": "Clone via Rescuezilla USB",
                "line2": "Or Macrium / Samsung Magician",
                "metric": "4 GPT partitions copied",
            },
            {
                "title": "3. Solo Boot Swap",
                "line1": "Remove old NVMe SSD",
                "line2": "Install new NVMe in slot 1",
                "metric": "Zero GUID collision",
            },
            {
                "title": "4. WinRE & Expand",
                "line1": "Shift WinRE to disk tail",
                "line2": "Extend C: to full capacity",
                "metric": "100% space + WinRE intact",
            },
        ],
        "html": r"""
<p class="lead">Running out of space on a 256 GB or 512 GB boot NVMe SSD does not mean spending an entire weekend reinstalling Windows 11, re-downloading 150 GB games, and re-configuring VST plugins or developer environments. Cloning transfers every sector, registry hive, app license, and EFI boot partition onto a faster 2 TB or 4 TB SSD in under 20 minutes.</p>

<p>Where most tutorials go wrong is skipping the two traps specific to modern Windows 11 NVMe upgrades: <strong>BitLocker/TPM hardware locks</strong> and the <strong>Windows Recovery (WinRE) partition</strong> sitting directly behind <code>C:</code>, which blocks Disk Management from expanding your drive to its full new capacity. Here is the clean, repeatable procedure that avoids both pitfalls.</p>

<h2>Step 1: Hardware Prep &amp; Picking the Right Target SSD</h2>
<p>Before buying or installing your upgrade drive, confirm your laptop or desktop slot interface (M.2 2280 vs. 2230, PCIe Gen 4 vs. Gen 3) and choose a TLC-based SSD with solid sustained write cache rather than a slow DRAM-less QLC drive that stalls halfway through a 400 GB clone. See our technical comparison of <a href="/tech/nvme-qlc-vs-tlc-nand-flash-slc-cache-tbw-endurance-explained">QLC vs. TLC NAND flash and SLC cache behavior</a> as well as <a href="/tech/pcie-5-vs-pcie-4-lanes-directstorage-gpu-nvme-bottlenecks">PCIe 4.0 vs. PCIe 5.0 lane bottlenecks</a>.</p>

<ul>
  <li><strong>Two M.2 Slots on Laptop/Desktop:</strong> Install the new SSD directly into your secondary M.2 slot for full PCIe 3.0/4.0 cloning speeds (3,000+ MB/s).</li>
  <li><strong>Single M.2 Slot (Most Ultrabooks):</strong> Place the new NVMe SSD inside a <strong>USB 3.2 Gen 2 (10 Gbps)</strong> or <strong>USB4 NVMe enclosure</strong> using an RTL9210B or ASM2464PD bridge controller. Avoid cheap unvented enclosures that overheat and disconnect mid-clone.</li>
</ul>

<h2>Step 2: Pre-Clone Windows Hygiene &amp; BitLocker Safety</h2>
<p>Spend five minutes cleaning the source drive so you do not clone 80 GB of dead cache files and do not lock yourself out of Windows after swapping silicon:</p>

<ol>
  <li><strong>Clean Dead Space:</strong> Use <a href="/apps/best-disk-space-analyzer-duplicate-finder-apps-wiztree-czkawka">WizTree to spot giant forgotten temp/installer folders</a>, and run <code>cleanmgr</code> (Disk Cleanup) to clear old Windows Update backups.</li>
  <li><strong>Check Filesystem Integrity:</strong> Open an elevated Windows Terminal and run:
    <pre><code>chkdsk C: /scan</code></pre>
    If any errors appear, schedule a repair with <code>chkdsk C: /f</code> and reboot before cloning.
  </li>
  <li><strong>Handle BitLocker / Device Encryption:</strong> Open <strong>Settings &gt; Privacy &amp; security &gt; Device encryption</strong> (or run <code>manage-bde -status C:</code> in an elevated terminal).
    <ul>
      <li>If cloning inside Windows (Macrium/Vendor tool): click <strong>Suspend protection</strong> and back up your 48-digit key using our <a href="/how-to/how-to-decrypt-bitlocker-drive-recover-lost-recovery-key">BitLocker recovery key backup guide</a>.</li>
      <li>If cloning offline via Rescuezilla USB: <strong>Turn off / Decrypt</strong> BitLocker completely before booting Rescuezilla so GParted and NTFS resizing tools can read and expand the filesystem cleanly.</li>
    </ul>
  </li>
</ol>

<figure class="my-6"><img src="/posts/how-to-clone-nvme-ssd-to-larger-drive-without-reinstalling-windows-diagram.svg" alt="NVMe SSD cloning workflow showing pre-clone decryption, block clone, solo boot swap, and WinRE relocation" width="1200" height="460" /><figcaption>Safe NVMe cloning sequence: handle BitLocker first, clone all GPT partitions, swap to boot solely from the new drive, then shift WinRE to the tail so C: expands cleanly.</figcaption></figure>

<h2>Step 3: Choose Your Cloning Tool (Open-Source vs. Vendor)</h2>
<p>Use an image/cloner that understands <strong>GPT partition tables</strong>, preserves the <strong>100 MB EFI System Partition</strong>, and aligns partitions on <strong>4K (1 MiB) boundaries</strong>:</p>

<table>
  <thead>
    <tr>
      <th>Tool</th>
      <th>Cost / Model</th>
      <th>Best For</th>
      <th>Key Advantage / Caveat</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Rescuezilla</strong> (Live USB)</td>
      <td>100% Free &amp; Open Source</td>
      <td>Any SSD brand; clean offline cloning</td>
      <td>Includes GParted on the same USB to slide WinRE and resize <code>C:</code> immediately</td>
    </tr>
    <tr>
      <td><strong>Samsung Magician / Data Migration</strong></td>
      <td>Free (Samsung target SSDs)</td>
      <td>Upgrading to Samsung 990 PRO / 990 EVO</td>
      <td>Live Windows clone; automatically expands <code>C:</code> and places Recovery cleanly</td>
    </tr>
    <tr>
      <td><strong>Acronis OEM Edition</strong> (Crucial / WD / Sabrent)</td>
      <td>Free with qualifying brand SSD</td>
      <td>Live Windows migration on single-slot laptops</td>
      <td>Requires at least one supported brand SSD detected over USB or PCIe</td>
    </tr>
    <tr>
      <td><strong>Macrium Reflect</strong> (Home 30-Day Trial)</td>
      <td>Paid (30-day full trial)</td>
      <td>Power users needing drag-and-drop partition order</td>
      <td>Lets you drag the WinRE partition to the end of the target disk <em>during</em> cloning</td>
    </tr>
  </tbody>
</table>

<h2>Step 4: Execute the Clone (Rescuezilla Step-by-Step)</h2>
<p>If your new SSD is not Samsung/WD/Crucial, <strong>Rescuezilla</strong> (a user-friendly graphical wrapper around Clonezilla) is the safest zero-cost method because Windows is offline and zero files are locked:</p>

<ol>
  <li>Download the latest Rescuezilla ISO and flash it to a spare 4 GB+ USB stick using <strong>Rufus</strong> or <strong>Ventoy</strong>.</li>
  <li>Boot from the USB drive (press <kbd>F12</kbd>, <kbd>F8</kbd>, or <kbd>Esc</kbd> at startup; temporarily disable <em>Secure Boot</em> in BIOS if your machine rejects the Ubuntu-based live ISO—re-enable it after cloning).</li>
  <li>Launch <strong>Rescuezilla</strong> &gt; click <strong>Clone</strong>.</li>
  <li><strong>Source Drive:</strong> Select your existing smaller NVMe SSD (double-check exact capacity and serial model!).</li>
  <li><strong>Destination Drive:</strong> Select the new larger NVMe SSD. Leave all partitions checked (EFI, Microsoft Reserved, <code>C:</code> Windows NTFS, and Recovery).</li>
  <li>Confirm the overwrite warning and wait for completion (typically 6–15 minutes over USB 3.2 Gen 2, or 3–5 minutes M.2-to-M.2).</li>
  <li>Once done, <strong>shut down completely</strong>—do not reboot back into Windows yet.</li>
</ol>

<h2>Step 5: The Mandatory Solo-Boot Swap</h2>
<p>Do <strong>not</strong> boot Windows with both the old and new cloned NVMe drives installed inside the same machine. Because both disks carry identical GPT Disk GUIDs, Windows will encounter a signature collision and may silently boot from the old drive while showing the new drive offline in Disk Management.</p>

<ol>
  <li>Disconnect the AC charger (and internal battery connector if working inside a laptop).</li>
  <li>Physically remove the old smaller NVMe SSD and store it safely on an anti-static surface for 48 hours as an untouched emergency rollback backup.</li>
  <li>Install the new larger NVMe SSD into the primary M.2 slot (<code>M2_1</code> closest to the CPU).</li>
  <li>Power on (re-enable Secure Boot if you disabled it) and verify Windows 11 boots normally to your desktop with all apps intact.</li>
</ol>

<h2>Step 6: Move the WinRE Partition and Expand C: to Full Capacity</h2>
<p>Open <strong>Disk Management</strong> (<code>diskmgmt.msc</code>). On most clones, you will see your <code>C:</code> partition still capped at its old size, followed immediately by a 500–850 MB <strong>Healthy (Recovery Partition)</strong>, and then 1.5 TB+ of black <strong>Unallocated</strong> space to the right. Because the Recovery Partition sits in the middle, the <em>Extend Volume</em> option on <code>C:</code> is greyed out.</p>

<h3>Method A: Clean GUI Move via GParted (Recommended &amp; Non-Destructive)</h3>
<ol>
  <li>Boot back into your <strong>Rescuezilla USB</strong> once and open <strong>GParted</strong> from the bottom-left start menu (under System Tools).</li>
  <li>Select your new NVMe drive in the top-right dropdown (e.g., <code>/dev/nvme0n1</code>).</li>
  <li>Right-click the small <strong>Windows Recovery (WinRE)</strong> partition (<code>ntfs</code>, ~500–1024 MB) sitting to the right of your main OS partition &gt; choose <strong>Resize/Move</strong>.</li>
  <li>Drag the partition block all the way to the <strong>far right end</strong> of the unallocated bar (or set <em>Free space following</em> to <code>0</code> MiB), then click <strong>Resize/Move</strong>.</li>
  <li>Now right-click your main Windows OS partition (<code>C:</code>) &gt; <strong>Resize/Move</strong> and drag its right edge into all remaining unallocated space.</li>
  <li>Click the green <strong>Apply All Operations</strong> checkmark. Moving a tiny 700 MB partition takes 5 seconds, and expanding NTFS rightwards is instantaneous.</li>
</ol>

<h3>Method B: Rebuild WinRE Using Windows <code>reagentc</code> (No USB Needed)</h3>
<p>If you prefer staying inside Windows and are comfortable with <code>diskpart</code>, you can temporarily disable WinRE (which moves <code>Winre.wim</code> safely back into <code>C:\Windows\System32\Recovery</code>), delete the blocking Recovery partition, extend <code>C:</code> minus 1024 MB, and recreate the Recovery partition at the tail:</p>

<pre><code>reagentc /disable
diskpart
  list disk
  select disk 0
  list partition
  select partition &lt;RECOVERY_PART_NUM&gt;
  delete partition override
  select partition &lt;C_DRIVE_PART_NUM&gt;
  extend shrink=1024
  create partition primary id=de94bba4-06d1-4d40-a16a-bfd50179d6ac
  format quick fs=ntfs label="Windows RE tools"
  gpt attributes=0x8000000000000001
  exit
reagentc /enable
reagentc /info</code></pre>

<h2>Step 7: Fixing Post-Clone Boot Failures (<code>INACCESSIBLE_BOOT_DEVICE</code> &amp; EFI Repair)</h2>
<p>Even a clean clone can occasionally greet you with a blue recovery screen reading <strong>INACCESSIBLE_BOOT_DEVICE</strong> or <strong>Boot Configuration Data (BCD) file is missing</strong>—usually when moving from an older SATA/Intel RST RAID setup to a modern NVMe AHCI slot, or when the cloned EFI System Partition points to the old disk UUID.</p>

<ol>
  <li><strong>Check SATA/NVMe Controller Mode in BIOS:</strong> Some OEM laptops (Dell, HP, Lenovo) ship with Intel VMD / RAID-On enabled instead of AHCI. Ensure the BIOS storage mode on the new drive matches the old configuration, or boot once into Safe Mode (<code>bcdedit /set {default} safeboot minimal</code> from Windows Recovery Command Prompt) so Windows auto-loads the standard <code>stornvme.sys</code> driver.</li>
  <li><strong>Rebuild the EFI Bootloader in 60 Seconds:</strong> Boot from a Windows 11 Installation USB, press <kbd>Shift</kbd> + <kbd>F10</kbd> to open Command Prompt, and run <code>diskpart</code> to verify your Windows partition letter (say <code>C:</code>) and assign a temporary letter <code>S:</code> to the 100 MB FAT32 EFI partition:
    <pre><code>diskpart
  list volume
  select volume &lt;EFI_FAT32_VOL&gt;
  assign letter=S
  exit
bcdboot C:\Windows /s S: /f UEFI</code></pre>
    Reboot immediately; <code>bcdboot</code> regenerates fresh UEFI boot binaries and updates the NVRAM boot entry for the new NVMe drive without touching a single user file.
  </li>
</ol>

<h2>Step 8: Post-Clone Verification &amp; Safely Wiping Your Old SSD</h2>
<ol>
  <li>Confirm <code>reagentc /info</code> reports <code>Windows RE status: Enabled</code>.</li>
  <li>Check 4K partition alignment in System Information (<code>msinfo32</code> &gt; <strong>Components &gt; Storage &gt; Disks</strong> &gt; <em>Partition Starting Offset</em> must divide evenly by <code>4096</code>).</li>
  <li>Verify NVMe SSD TRIM is active via an elevated terminal:
    <pre><code>fsutil behavior query DisableDeleteNotify
# NTFS DisableDeleteNotify = 0 confirms TRIM is enabled</code></pre>
  </li>
  <li>Re-enable BitLocker / Device Encryption if you suspended or decrypted it before cloning, and confirm Windows 11 activation remains <em>"Windows is activated with a digital license"</em> under <strong>Settings &gt; System &gt; Activation</strong> (a storage swap alone does not invalidate motherboard-linked digital licenses).</li>
  <li>Only after 48–72 hours of stable daily use—testing heavy games, sleep/wake cycles, and Windows Updates—repurpose your old NVMe SSD inside a USB enclosure by wiping its partition table cleanly with <code>diskpart &gt; clean</code> so its duplicate GUID never conflicts if plugged back into the PC.</li>
</ol>
""",
    },
    {
        "id": 366,
        "slug": "how-to-fix-iphone-storage-system-data-bloated-clear-cache",
        "title": "How to Clear Bloated 'System Data' Storage on iPhone & iPad Safely (2026)",
        "metaTitle": "Clear Bloated 'System Data' Storage on iPhone & iPad (2026)",
        "metaDescription": "iPhone 'System Data' eating 40 GB to 90 GB of storage? Learn what actually fills APFS purgeable caches, logs, and iMessage blobs—and how to shrink it without factory resetting.",
        "metaKeywords": "iphone system data storage full, clear system data iphone 2026, apfs purgeable space iphone, iphone other storage bloated fix, clear safari cache message attachments ios",
        "excerpt": "When iPhone Storage shows 45 GB of 'System Data' slowly choking your phone until apps crash, tapping Clear Safari History barely frees 200 MB. Here is what actually bloats APFS System Data in iOS and the exact sequence to shrink it safely.",
        "description": "Deep technical guide to diagnosing and reclaiming bloated iOS/iPadOS 'System Data' storage caused by APFS local snapshots, streaming media caches, Siri voices, iMessage indexing blobs, and stalled iCloud sync queues.",
        "publishedAt": "2026-12-02T05:00:00.000Z",
        "updatedAt": "2026-12-02T05:00:00.000Z",
        "category": {"name": "How-To", "slug": "how-to"},
        "tags": ["iPhone Storage", "System Data", "iOS", "iPadOS", "APFS Cache"],
        "author": {"name": "Deepak Singh", "slug": "deepak-singh"},
        "altImage": "Diagram explaining iOS APFS System Data composition and the safe purge workflow on iPhone and iPad",
        "faq": [
            {
                "title": "What is 'System Data' inside iPhone Storage settings?",
                "description": "System Data is Apple's catch-all bucket for files that do not belong to a single app's user container or standard media library. It includes Safari and third-party streaming caches, Siri offline voices, system diagnostic logs, unindexed iMessage attachment caches, stalled iCloud Photos sync databases, and APFS local snapshots."
            },
            {
                "title": "Does the iPhone 'change the date forward by 1 year' trick actually work to clear System Data?",
                "description": "It only clears expired iOS system logs and stale diagnostic caches with TTL timestamps—which can free 2 GB to 10 GB on phones with wedged logging daemons—but it will not touch bloated streaming app caches, local APFS snapshots, or corrupt iCloud sync queues. If used, immediately set Date & Time back to Automatic to avoid TLS certificate errors."
            },
            {
                "title": "Why does System Data grow right after I delete 5,000 photos or videos?",
                "description": "First, deleted items move into the Recently Deleted album for 30 days. Second, if iCloud Photos is paused due to low storage or poor Wi-Fi, APFS holds local copy-on-write snapshots and pending sync deltas inside System Data until the next completed sync or manual purge."
            },
            {
                "title": "Is wiping and restoring from an iCloud or Finder backup the only way if System Data hits 80 GB?",
                "description": "If clearing app caches, Messages blobs, and syncing via Finder/Apple Devices fails to bring System Data under 15 GB, an encrypted Mac/PC backup followed by Erase All Content and Settings and Restore is the cleanest reset—because iOS backups explicitly exclude cached logs, stale APFS snapshots, and orphaned temporary files."
            }
        ],
        "svg_badge": "IOS STORAGE FIX",
        "svg_title_1": "Shrink iPhone System Data",
        "svg_title_2": "Clear Hidden APFS Bloat",
        "svg_sub_1": "Reclaim 20 GB to 60 GB eaten by orphaned caches, iMessage attachment blobs,",
        "svg_sub_2": "Siri packs, and stalled iCloud snapshots without losing photos or chats.",
        "svg_cards": [
            {
                "title": "Free Buffer Space",
                "sub": "Free 3 GB scratch space",
                "b1": "Empty Recently Deleted first",
                "b2": "Offload top 2 heavy games",
                "b3": "Resume stalled iCloud queues",
            },
            {
                "title": "Purge Hidden Bloat",
                "sub": "App & Message caches",
                "b1": "Clear Spotify/Telegram cache",
                "b2": "Purge large iMessage video",
                "b3": "Delete unused Siri/Dictation",
            },
            {
                "title": "APFS Cache Flush",
                "sub": "Clean system & logs",
                "b1": "Plug into Mac/PC Apple Sync",
                "b2": "Force-reboot & let idle 10m",
                "b3": "Encrypted backup/restore last",
            },
        ],
        "diagram_title": "iPhone & iPad 'System Data' APFS Allocation & Purge Pipeline",
        "diagram_subtitle": "Why iOS traps purgeable caches when free space drops below 2 GB—and how to break the lock",
        "diagram_takeaway": "Free 3-5 GB manually first; APFS background garbage collection stalls on near-full flash.",
        "diagram_steps": [
            {
                "title": "1. Create Headroom",
                "line1": "Empty Recently Deleted",
                "line2": "Offload 1-2 large apps",
                "metric": "Target >= 4 GB free",
            },
            {
                "title": "2. Flush App Caches",
                "line1": "In-app cache clear (TG/YT)",
                "line2": "Review iMessage top videos",
                "metric": "Reclaim 5-25 GB instantly",
            },
            {
                "title": "3. Trigger Sync",
                "line1": "Connect to Mac Finder / PC",
                "line2": "Clear diagnostic & crash logs",
                "metric": "Purge APFS temp snapshots",
            },
            {
                "title": "4. Clean Baseline",
                "line1": "Force restart + Wi-Fi charge",
                "line2": "Backup/Restore if > 25 GB",
                "metric": "System Data 8-14 GB",
            },
        ],
        "html": r"""
<p class="lead">You open <strong>Settings &gt; General &gt; iPhone Storage</strong> expecting to delete a few old videos, only to find the grey <strong>System Data</strong> bar devouring 35 GB, 60 GB, or even 90 GB of your 128 GB iPhone. Worse, the moment free space drops under 1 GB, iOS starts crashing WhatsApp, freezing the camera, and refusing to install app updates—while giving you zero button inside Settings to "Clear System Data."</p>

<p>The confusion exists because iOS uses the <strong>Apple File System (APFS)</strong> with copy-on-write clones and a <em>CacheDelete</em> daemon that is supposed to shrink System Data automatically when apps need room. When a third-party app leaks temp files, iCloud Photos deadlocks, or free space falls below APFS's garbage-collection threshold, the purge daemon stalls. Follow the ordered steps below to break the storage deadlock safely (if you also manage an Android device with similar bloat, compare our <a href="/how-to/how-to-clear-system-storage-other-cache-android">Android System &amp; Other storage cleanup guide</a>).</p>

<h2>What Actually Lives Inside iOS 'System Data'?</h2>
<p>Before deleting anything, understand what iOS counts in that grey bar (plus the separate red <strong>iOS</strong> bar, which is your signed read-only OS image of ~10–13 GB and cannot be shrunk):</p>

<table>
  <thead>
    <tr>
      <th>Hidden Component</th>
      <th>Typical Size</th>
      <th>Why It Bloats Out of Control</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Orphaned App &amp; Streaming Caches</strong></td>
      <td>5 GB – 40 GB</td>
      <td>Telegram, Spotify, YouTube, Instagram, and Safari store media buffers that iOS sometimes mislabels under System Data instead of the app's Document &amp; Data bar</td>
    </tr>
    <tr>
      <td><strong>iMessage / Messages Attachment Index</strong></td>
      <td>2 GB – 25 GB</td>
      <td>Shared 4K videos, GIFs, and link previews cached inside Spotlight/CoreSpotlight databases</td>
    </tr>
    <tr>
      <td><strong>Stalled iCloud Photos / Drive Queues</strong></td>
      <td>3 GB – 30 GB</td>
      <td>Local APFS snapshots waiting to upload or reconcile with iCloud (check <a href="/tech/google-one-vs-icloud-vs-onedrive-cloud-storage-comparison">iCloud vs. Google One storage behavior</a>)</td>
    </tr>
    <tr>
      <td><strong>Diagnostic Logs &amp; Failed OTA Images</strong></td>
      <td>1 GB – 12 GB</td>
      <td>Half-downloaded iOS updates, sysdiagnose bundles, and Apple Intelligence / Siri offline voice packs</td>
    </tr>
  </tbody>
</table>

<figure class="my-6"><img src="/posts/how-to-fix-iphone-storage-system-data-bloated-clear-cache-diagram.svg" alt="iPhone System Data APFS purge pipeline showing headroom creation, app cache clearing, Finder sync, and healthy baseline" width="1200" height="460" /><figcaption>Breaking the iOS storage deadlock: APFS garbage collection stalls when free space falls below ~2 GB, so freeing a small scratch buffer first unlocks automated log and snapshot cleanup.</figcaption></figure>

<h2>Step 1: Break the APFS Deadlock by Creating 4 GB of Scratch Space</h2>
<p>This step is non-negotiable if your iPhone says <em>"Storage Almost Full"</em>: APFS cannot coalesce sparse files or run <code>CacheDelete</code> smoothly when available flash blocks are near zero. Give iOS immediate breathing room:</p>

<ol>
  <li>Open <strong>Photos &gt; Albums &gt; Recently Deleted</strong> and permanently delete everything inside. (Also check <strong>Files &gt; Browse &gt; On My iPhone &gt; Recently Deleted</strong>.)</li>
  <li>Go to <strong>Settings &gt; General &gt; iPhone Storage</strong>, tap your two largest games or social apps (e.g., 3 GB+ apps), and tap <strong>Offload App</strong>. Offloading deletes the app binary while preserving 100% of your login state and user data; you can tap the icon later to reinstall seamlessly.</li>
  <li>Check the bottom of the iPhone Storage list for any pending <strong>iOS Update</strong> file (e.g., <code>iOS 18.x / 19.x</code> downloaded automatically). Tap it and select <strong>Delete Update</strong> until your storage is healthy.</li>
</ol>

<h2>Step 2: Clear the Heavyweight Hidden Caches (Telegram, WhatsApp, Spotify, Safari)</h2>
<p>Many apps dump massive video caches into shared group containers that iOS attributes to System Data rather than the app itself:</p>

<ul>
  <li><strong>Telegram (Biggest Offender):</strong> Open <strong>Telegram &gt; Settings &gt; Data and Storage &gt; Storage Usage</strong>. Tap <strong>Clear Entire Cache</strong> and lower <em>Maximum Cache Size</em> from Unlimited to <strong>5 GB</strong> (media stays safely on Telegram's cloud).</li>
  <li><strong>WhatsApp:</strong> Open <strong>WhatsApp &gt; Settings &gt; Storage and Data &gt; Manage Storage</strong>. Sort by <em>Larger than 5 MB</em> and clear forwarded video clutter. (Switching from Android? See our <a href="/how-to/how-to-migrate-whatsapp-chats-android-to-iphone-without-data-loss">clean WhatsApp Android-to-iPhone migration guide</a>.)</li>
  <li><strong>Spotify / Apple Music / Podcasts:</strong> In <strong>Spotify &gt; Settings and privacy &gt; Data-saving and offline / Storage</strong>, tap <strong>Clear cache</strong>. In Apple Podcasts, set <em>Remove Played Downloads</em> to On.</li>
  <li><strong>Safari Website Data:</strong> Go to <strong>Settings &gt; Apps &gt; Safari &gt; Clear History and Website Data</strong> (or scroll to <strong>Advanced &gt; Website Data &gt; Remove All Website Data</strong> if you want to keep open tabs/history while wiping 1–4 GB of service-worker caches).</li>
  <li><strong>Offload &amp; Reinstall Social Apps:</strong> Apps like Instagram, TikTok, and X cannot clear their internal disk caches in-app. Deleting and reinstalling them from the App Store wipes gigabytes of cached Reels/thumbnails instantly (make sure you know your passwords/2FA first).</li>
</ul>

<h2>Step 3: Purge iMessage Cache Blobs &amp; Unused Siri/Voice Assets</h2>
<ol>
  <li>Go to <strong>Settings &gt; General &gt; iPhone Storage &gt; Messages</strong>. Tap <strong>Review Large Attachments</strong>, <strong>Videos</strong>, and <strong>GIFs and Stickers</strong> to delete 4K clips you no longer need. Under <strong>Settings &gt; Apps &gt; Messages &gt; Keep Messages</strong>, switching from <em>Forever</em> to <em>1 Year</em> stops multi-year thread indexing bloat (only do this if you do not need multi-year SMS archives).</li>
  <li>Go to <strong>Settings &gt; General &gt; iPhone Storage &gt; Siri</strong> (or <strong>Settings &gt; Siri &amp; Apple Intelligence &gt; Siri Responses / Voice</strong>) and verify you have not cached multiple high-quality neural voices or offline dictation languages you never use.</li>
</ol>

<h2>Step 4: Flush Stale System Logs &amp; Trigger APFS Garbage Collection</h2>
<p>Once you have 4+ GB free and heavy app caches cleared, force iOS to reconcile its APFS snapshots and flush diagnostic logs:</p>

<ol>
  <li><strong>Connect to a Mac or Windows PC:</strong> Plug your iPhone into a Mac (open <strong>Finder</strong>) or Windows 11 PC (open the official <strong>Apple Devices</strong> app). Simply letting Finder/Apple Devices perform a quick local sync—or creating an encrypted local backup—triggers iOS's <code>mobilebackup</code> and log-rotation daemons to dump gigabytes of queued analytics and crash logs from System Data.</li>
  <li><strong>Check iCloud Photos Sync Status:</strong> Open the <strong>Photos</strong> app, scroll to the very bottom of your Library, and ensure it does not say <em>"Syncing Paused"</em>. Connect to strong Wi-Fi and plug into a charger overnight so pending local snapshots clear.</li>
  <li><strong>Execute a Hard Force Restart:</strong>
    <ul>
      <li>Press and quickly release <strong>Volume Up</strong>.</li>
      <li>Press and quickly release <strong>Volume Down</strong>.</li>
      <li>Hold the <strong>Side (Power) button</strong> until the Apple logo appears, then release.</li>
    </ul>
    Leave the iPhone locked and idle on charger for 15 minutes so <code>CacheDelete</code> finishes pruning.
  </li>
</ol>

<p><em>A note on the "Change Date 1 Year Forward" trick:</em> Setting <strong>Settings &gt; General &gt; Date &amp; Time</strong> manually ahead by 12 months forces time-expired diagnostic logs to purge, which can drop System Data by 2–8 GB if logging daemons got stuck. However, never leave your clock skewed—it breaks TLS/HTTPS websites, iMessage, and Push Notifications—so switch <strong>Set Automatically</strong> back on immediately after 2 minutes and reboot.</p>

<h2>Step 5: Apple Intelligence, Offline Maps &amp; iCloud Drive Cache Traps</h2>
<p>Three modern iOS features silently consume 6 GB to 18 GB inside System Data without appearing prominently under a single third-party app:</p>
<ul>
  <li><strong>Apple Intelligence Local Models:</strong> On iPhone 15 Pro, iPhone 16 series, and newer M-series iPads, on-device foundation models consume roughly <strong>4 GB to 7 GB</strong> inside the <em>iOS / System Data</em> allocation. Disabling <strong>Settings &gt; Apple Intelligence &amp; Siri</strong> does not always purge the downloaded weights immediately; wait 24–48 hours on charger for iOS to reclaim the asset container if you turn it off.</li>
  <li><strong>Apple Maps Offline Regions &amp; Media Previews:</strong> Cached vector map tiles and high-bitrate Apple TV/Podcasts trailer buffers sit inside shared media containers. Open <strong>Maps &gt; Profile &gt; Offline Maps</strong> and delete stale city downloads.</li>
  <li><strong>Files App / iCloud Drive Downloads:</strong> If you opened 15 GB of ZIP archives or ProRes clips inside the <strong>Files</strong> app from iCloud Drive, iOS caches local copies under System Data/Files. Open <strong>Files &gt; Browse &gt; iCloud Drive</strong>, long-press large folders you no longer need offline, and tap <strong>Remove Download</strong> (this keeps the file safely in iCloud while freeing local NAND flash).</li>
</ul>

<h2>Step 6: The Nuclear (Yet Lossless) Fix for 50 GB+ Stuck System Data</h2>
<p>Sometimes an iOS beta upgrade or interrupted iCloud restore leaves corrupt orphaned APFS extents inside System Data that no cache toggle can touch. If your System Data remains above <strong>25 GB</strong> after Steps 1–5, execute the clean encrypted backup-and-restore cycle:</p>

<ol>
  <li>Connect your iPhone to a Mac (Finder) or Windows PC (Apple Devices app), check <strong>Encrypt local backup</strong> (critical—this preserves Health data, Keychain passwords, Wi-Fi keys, and app logins), and click <strong>Back Up Now</strong>.</li>
  <li>Verify the backup timestamp succeeded, and double-check any standalone 2FA authenticator exports or banking app re-activation rules.</li>
  <li>On the iPhone, go to <strong>Settings &gt; General &gt; Transfer or Reset iPhone &gt; Erase All Content and Settings</strong>.</li>
  <li>During setup, choose <strong>Restore from Mac or PC</strong> (or iCloud Backup). Because Apple backups explicitly omit temporary caches, APFS snapshots, and orphaned diagnostic logs, System Data typically drops cleanly from 50+ GB down to a healthy <strong>7 GB – 12 GB</strong>.</li>
</ol>

<h2>Ongoing Maintenance Rules to Keep System Data Under 12 GB</h2>
<ul>
  <li>Keep at least <strong>10% of total NAND capacity free</strong> (at least 12–15 GB on a 128 GB iPhone) so APFS background trim and <code>CacheDelete</code> never stall.</li>
  <li>Cap Telegram's cache limit to 5 GB, clear Mail app attachment caches by removing and re-adding IMAP/Exchange accounts once a year if Mail swells past 4 GB, and periodically trim Spotify/Podcasts downloads.</li>
  <li>Audit <strong>Settings &gt; Privacy &amp; Security &gt; Analytics &amp; Improvements &gt; Analytics Data</strong>—if you see dozens of repeated <code>JetsamEvent</code> or <code>panic-full</code> logs daily, an outdated app or failing accessory is crashing in the background and piling up crash dumps inside System Data.</li>
  <li>Check <strong>Finder</strong> (macOS) or <strong>Apple Devices</strong> (Windows) once a quarter: connecting over USB cable triggers log rotation and shows an accurate breakdown of Documents &amp; Data vs. Purgeable Space before storage ever reaches critical red-line territory.</li>
  <li>While checking your device's health after cleaning storage, you can also inspect your true hardware battery wear using our guide on <a href="/how-to/how-to-check-iphone-battery-cycle-count-real-health-analytics">checking iPhone battery cycle count and raw mAh capacity in Analytics logs</a>.</li>
</ul>
""",
    },
]

if __name__ == "__main__":
    check_svg_limits(posts)
    with open("scripts/planned_routes_80.json", encoding="utf-8") as fp:
        planned_routes = json.load(fp)
    save_batch(posts, valid_new_routes=planned_routes)
