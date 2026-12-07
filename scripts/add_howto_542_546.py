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


def check_seo_and_word_counts(posts):
    for p in posts:
        pid = p["id"]
        assert '"' not in p["title"], f"{pid} title contains double quote"
        assert '"' not in p["metaTitle"], f"{pid} metaTitle contains double quote"
        assert '"' not in p["metaDescription"], f"{pid} metaDescription contains double quote"
        assert len(p["metaTitle"]) <= 70, f"{pid} metaTitle too long: {len(p['metaTitle'])}"
        assert 145 <= len(p["metaDescription"]) <= 160, (
            f"{pid} metaDescription length {len(p['metaDescription'])} outside 145-160"
        )
        desc_w = len(strip_tags(p["description"]).split())
        exc_w = len(strip_tags(p["excerpt"]).split())
        m_first_p = re.search(r"<p[^>]*>([\s\S]*?)</p>", p["html"])
        first_p_w = len(strip_tags(m_first_p.group(1)).split()) if m_first_p else 0
        total_w = count_words(p["html"])
        assert 94 <= desc_w <= 118, f"{pid} description words={desc_w} (need 94-118)"
        assert 94 <= exc_w <= 118, f"{pid} excerpt words={exc_w} (need 94-118)"
        assert 90 <= first_p_w <= 125, f"{pid} first_p words={first_p_w} (need 90-125)"
        assert 1650 <= total_w <= 2050, f"{pid} html words={total_w} (need 1650-2050)"
        assert "<aside" not in p["html"].lower(), f"{pid} contains <aside>"
        print(
            f"CHECK #{pid}: metaTitle={len(p['metaTitle'])}c, metaDesc={len(p['metaDescription'])}c, "
            f"desc={desc_w}w, excerpt={exc_w}w, first_p={first_p_w}w, total={total_w}w"
        )


posts = [
    {
        "id": 542,
        "slug": "how-to-fix-macos-external-drive-not-mounting-apfs-disk-utility-fsck",
        "title": "How to Fix External SSD or HDD Not Mounting on macOS Without Formatting (2026)",
        "metaTitle": "Fix macOS External Drive Not Mounting Without Formatting (2026)",
        "metaDescription": "External SSD or HDD missing on macOS Finder? Kill stalled fsck_exfat locks, run diskutil mountDisk, and fix APFS or NTFS dirty bits without formatting.",
        "metaKeywords": "macos external drive not mounting, disk utility mount greyed out, fsck_exfat macos fix, diskutil mountdisk terminal, apfs external ssd not showing up, macos exfat dirty bit, ntfs read only macos fix",
        "excerpt": "When an external SSD or HDD vanishes from macOS Finder after an accidental unplug, your data is rarely gone. Most failures happen because macOS launches a silent background fsck_exfat, fsck_hfs, or fsck_apfs check that locks the block device, leaving Disk Utility greyed out. Power brownouts on unpowered USB hubs, FileVault container locks, and Windows Fast Startup NTFS dirty bits also halt diskarbitrationd before mounting completes. Learn how to verify USB or Thunderbolt enumeration via system_profiler, kill stalled fsck processes safely, force-mount with diskutil mountDisk, run First Aid properly, and rescue files read-only without formatting your drive.",
        "description": "When an external SSD or HDD vanishes from macOS Finder after an accidental unplug, your data is rarely gone. Most failures happen because macOS launches a silent background fsck_exfat, fsck_hfs, or fsck_apfs check that locks the block device, leaving Disk Utility greyed out. Power brownouts on unpowered USB hubs, FileVault container locks, and Windows Fast Startup NTFS dirty bits also halt diskarbitrationd before mounting completes. Learn how to verify USB or Thunderbolt enumeration via system_profiler, kill stalled fsck processes safely, force-mount with diskutil mountDisk, run First Aid properly, and rescue files read-only without formatting your drive.",
        "publishedAt": "2026-12-07T06:30:00.000Z",
        "updatedAt": "2026-12-07T06:30:00.000Z",
        "category": {"name": "How-To", "slug": "how-to"},
        "tags": ["macOS", "External SSD", "Disk Utility", "APFS", "exFAT", "Terminal"],
        "author": {"name": "Aditya Yogi", "slug": "aditya-yogi"},
        "altImage": "Diagnostic flowchart showing macOS external drive mount recovery across USB enumeration, fsck lock termination, diskutil mountDisk, and read-only rescue",
        "faq": [
            {
                "title": "Why does my external drive appear in Disk Utility greyed out and refuse to mount?",
                "description": "A greyed-out volume in Disk Utility means macOS detected the physical USB or Thunderbolt enclosure and read its partition table, but diskarbitrationd has not mounted the filesystem yet. The top culprit on exFAT and HFS+ drives is a background fsck_exfat or fsck_hfs process automatically triggered by an improper ejection dirty bit. Until that verification finishes or is terminated, macOS holds an exclusive lock on the device node and blocks mounting."
            },
            {
                "title": "Is it safe to kill fsck_exfat or fsck_apfs in Terminal if my drive is stuck?",
                "description": "Yes, terminating a stalled fsck process with sudo pkill -f fsck_exfat is safe because fsck only reads and validates metadata structures until the final repair write, and when wedged on large multi-terabyte exFAT partitions it often stalls indefinitely. Once killed, the drive usually mounts immediately so you can copy critical files off before running a clean First Aid repair or reformatting later."
            },
            {
                "title": "Why does my Windows-formatted external drive fail to mount or become read-only on Mac?",
                "description": "macOS includes native read-only NTFS support and no built-in NTFS write driver. Worse, if Windows 11 has Fast Startup enabled, shutting down leaves the NTFS volume in a hibernated dirty state, causing macOS or third-party NTFS drivers to reject mounting entirely. Disabling Fast Startup in Windows or mounting read-only to copy data solves the block without data loss."
            },
            {
                "title": "What should I do if Disk Utility First Aid fails with exit code 8 or container errors?",
                "description": "An exit code 8 indicates filesystem corruption that Disk Utility cannot patch live. Stop running repeated write repairs on the volume immediately. Instead, mount the partition read-only in Terminal using mount -t exfat -o rdonly or mount_apfs, back up your directories to another drive, and only erase and recreate the APFS or exFAT partition after verifying your backup."
            }
        ],
        "svg_badge": "MACOS STORAGE FIX",
        "svg_title_1": "External Drive Not Mounting",
        "svg_title_2": "Recover macOS Volumes Cleanly",
        "svg_sub_1": "Unblock silent fsck_exfat locks, verify USB power, unlock APFS containers,",
        "svg_sub_2": "and rescue files via diskutil without wiping a single sector.",
        "svg_cards": [
            {
                "title": "1. Hardware Check",
                "sub": "Confirm bus & power",
                "b1": "Run system_profiler USB",
                "b2": "Bypass unpowered hubs",
                "b3": "Check Finder disk prefs",
            },
            {
                "title": "2. Kill fsck Lock",
                "sub": "Clear dirty-bit hang",
                "b1": "Spot stalled fsck_exfat",
                "b2": "End lock via pkill -f",
                "b3": "Run diskutil mountDisk",
            },
            {
                "title": "3. Safe Rescue",
                "sub": "Mount & copy intact",
                "b1": "Unlock APFS FileVault",
                "b2": "Read-only terminal mount",
                "b3": "Verify SMART SSD health",
            },
        ],
        "diagram_title": "macOS External SSD & HDD Mount Recovery Pipeline",
        "diagram_subtitle": "Follow this exact non-destructive triage order before touching Disk Utility Erase",
        "diagram_steps": [
            {
                "title": "Bus Enumeration",
                "line1": "Check system_profiler &",
                "line2": "direct USB-C power rail",
                "metric": "Layer: I/O Kit / PHY",
            },
            {
                "title": "Clear fsck Lock",
                "line1": "Detect stalled fsck_exfat",
                "line2": "or fsck_apfs background PID",
                "metric": "Command: pkill -f fsck",
            },
            {
                "title": "Manual Mount",
                "line1": "Unlock FileVault APFS or",
                "line2": "force diskutil mountDisk",
                "metric": "Tool: diskutil mountDisk",
            },
            {
                "title": "Read-Only Copy",
                "line1": "Mount rdonly if corrupt",
                "line2": "and offload user files",
                "metric": "Result: Zero Data Loss",
            },
        ],
        "diagram_takeaway": "Never click Erase first; 80% of macOS mount failures stem from silent fsck_exfat locks.",
        "html": """<p>An external SSD or mechanical HDD failing to appear on your Mac desktop rarely means your files are permanently lost. In most real-world cases on macOS Sequoia, Sonoma, and Ventura, the drive fails to mount because <strong>diskarbitrationd</strong> hits a silent background <strong>fsck_exfat</strong>, <strong>fsck_hfs</strong>, or <strong>fsck_apfs</strong> verification lock after an accidental unplug, or because an unpowered USB-C hub starves the NVMe bridge chip of current. Before you ever touch the Erase button in Disk Utility, follow this exact engineering triage to confirm hardware enumeration, terminate wedged filesystem checks, unlock encrypted APFS containers, and rescue data read-only without formatting.</p>

<figure class="my-6"><img src="/posts/how-to-fix-macos-external-drive-not-mounting-apfs-disk-utility-fsck-diagram.svg" alt="Diagnostic flowchart showing macOS external drive mount recovery across USB enumeration, fsck lock termination, diskutil mountDisk, and read-only rescue" width="1200" height="460" /><figcaption>Non-destructive macOS external storage triage pipeline from physical USB-C bus inspection to read-only file rescue.</figcaption></figure>

<h2>Why macOS Hides External Drives Even When Hardware Works</h2>
<p>To fix a missing drive without accidentally wiping it, you need to separate three distinct layers inside macOS: physical bus enumeration (I/O Kit), block-device partitioning (GUID/MBR), and filesystem mounting (<code>diskarbitrationd</code>). When you plug in a USB-C SSD or Thunderbolt enclosure, I/O Kit negotiates power and PCIe or USB 3.2 Gen 2 lanes first. Only after the enclosure reports its LUN does macOS inspect the partition map and hand the volume to the filesystem driver.</p>
<p>If your previous session ended with a sudden cable bump, Mac sleep crash, or macOS kernel panic, the drive's boot sector retains a "dirty bit" flag. On the next plug-in, macOS refuses to expose the volume in Finder until a hidden <code>fsck</code> (filesystem consistency check) finishes scanning the allocation bitmap. On multi-terabyte exFAT drives with tens of thousands of media files, <code>fsck_exfat</code> routinely stalls or consumes hours of slow I/O, leaving Disk Utility's Mount button greyed out indefinitely.</p>

<div class="callout"><strong>First sanity check:</strong> Never assume a drive is unmounted just because it is absent from your Desktop. Open <strong>Finder &gt; Settings &gt; General</strong> and verify <strong>External disks</strong> is checked, then open <strong>Finder &gt; Settings &gt; Sidebar</strong> and ensure <strong>External disks</strong> is enabled under Locations.</div>

<h2>Step 1: Verify Physical Bus Detection and Cable Power</h2>
<p>Before running software repairs, confirm whether macOS sees the physical bridge controller at all. Cheap charging cables lack SuperSpeed RX/TX pairs, and bus-powered NVMe enclosures or 2.5-inch spinning HDDs frequently brown out when chained through unpowered dongles, triggering silent disconnect loops (similar to physical port power issues covered in our <a href="/how-to/how-to-check-used-laptop-battery-ssd-health-before-buying-windows-mac">laptop SSD and hardware health checklist</a> and <a href="/tech/usb-c-cable-types-charging-wattage-data-speed-guide">USB-C cable data and wattage guide</a>).</p>
<ol>
  <li>Disconnect every hub or adapter and plug the drive directly into a primary Mac USB-C / Thunderbolt port using a known 10 Gbps or Thunderbolt data cable.</li>
  <li>Hold the <strong>Option</strong> key, click the <strong>Apple menu</strong>, and open <strong>System Information</strong>. Check <strong>Hardware &gt; USB</strong>, <strong>Thunderbolt/USB4</strong>, or <strong>NVMExpress</strong> depending on your enclosure.</li>
  <li>Alternatively, open <strong>Terminal</strong> (<code>/Applications/Utilities/Terminal.app</code>) and run the following diagnostics:</li>
</ol>
<pre><code># Confirm physical USB or NVMe bridge enumeration
system_profiler SPUSBDataType SPNVMeDataType | grep -E "Product ID|Vendor|Capacity|BSD Name|Link Speed"

# List all physical disks and logical containers known to macOS
diskutil list external</code></pre>
<p>If <code>diskutil list external</code> displays your drive (for example, <code>/dev/disk4</code> with its correct capacity in TB or GB), the hardware is alive and your data is almost certainly recoverable. If nothing appears under <code>system_profiler</code> even with a direct cable and known-good port, test the enclosure on another computer to rule out a dead USB-to-SATA/NVMe bridge board.</p>

<h2>Step 2: Check and Kill Stalled fsck_exfat or fsck_apfs Background Locks</h2>
<p>This is the single most effective fix for drives that show up in <code>diskutil list</code> and Disk Utility (greyed out) after an unsafe removal, especially exFAT SSDs shared between Windows and macOS. When macOS holds an exclusive lock via <code>fsck</code>, Disk Utility cannot mount the volume and First Aid appears unresponsive.</p>
<pre><code># Check if macOS is holding the drive in a silent fsck lock
ps aux | grep -i fsck

# Example output on a stuck exFAT volume:
# root  4182  0.4  0.1 ... /System/Library/Filesystems/exfat.fs/Contents/Resources/fsck_exfat -y /dev/rdisk4s1</code></pre>
<p>Wait 2 to 3 minutes on smaller drives to see if CPU/disk I/O activity completes naturally. If the process sits wedged or has spun for more than 10 minutes on a large exFAT drive, terminate the lock safely:</p>
<pre><code># Kill stalled exFAT check (replace with fsck_hfs or fsck_apfs if matching ps output)
sudo pkill -f fsck_exfat

# Immediately tell diskarbitrationd to mount the volume
diskutil mountDisk /dev/disk4</code></pre>
<p>In the majority of improper-ejection cases, the partition snaps onto your Desktop within two seconds of killing <code>fsck_exfat</code>. Copy off your most important files immediately before attempting any filesystem repair, because the dirty bit is still flagged until a clean check finishes.</p>

<h2>Step 3: Unlock APFS Containers and Fix Disk Utility First Aid</h2>
<p>Modern Mac-formatted drives use <strong>APFS (Apple File System)</strong>, which adds a container abstraction layer (<code>synthesized</code> disk) above the physical partition. A frequent mistake in Disk Utility is clicking First Aid on only the logical volume instead of checking the container and physical device—or forgetting that FileVault-encrypted APFS volumes will not mount until unlocked.</p>
<ol>
  <li>Open <strong>Disk Utility</strong> and press <strong>Cmd + 2</strong> (or click <strong>View &gt; Show All Devices</strong>). Without this view enabled, macOS hides the physical disk and APFS container hierarchy.</li>
  <li>Select the greyed-out volume and click <strong>Mount</strong> in the toolbar. If encrypted, enter your FileVault password when prompted (check Keychain if saved).</li>
  <li>If the Mount button fails, run <strong>First Aid</strong> in strict bottom-up order: first the inner <strong>APFS Volume</strong>, then the parent <strong>APFS Container</strong>, and finally the <strong>Physical External Drive</strong>.</li>
</ol>
<p>If Disk Utility GUI hangs, run the equivalent commands in Terminal so you can read the exact exit code and kernel messages:</p>
<pre><code># Inspect APFS container hierarchy and encryption status
diskutil apfs list

# Unlock an encrypted APFS volume from Terminal (replace disk5s1 with your identifier)
diskutil apfs unlockVolume /dev/disk5s1

# Force-mount a specific partition rather than the whole disk
diskutil mount /dev/disk4s1

# Run verbose filesystem verification without writing repairs yet
diskutil verifyVolume /dev/disk4s1</code></pre>
<p>If Spotlight indexing hangs during mount and causes beachballing right after a drive attaches, refer to our guide on <a href="/how-to/how-to-fix-mac-spotlight-indexing-battery-drain-mds-stores-cpu">fixing macOS Spotlight mds_stores indexing stalls</a> to exclude the external volume temporarily with <code>mdutil -i off</code>.</p>

<h2>Step 4: Mount Read-Only in Terminal When Repair Fails</h2>
<p>Sometimes <code>diskutil repairVolume</code> fails with <strong>Error: -69845: File system verify or repair failed</strong> or <strong>exit code 8</strong>. Never keep hammering a failing NAND SSD or clicking mechanical HDD with write-repair tools. Instead, bypass Finder's automounter and mount the partition strictly <strong>read-only</strong> so macOS cannot alter damaged B-trees or allocation tables while you rescue your files.</p>
<pre><code># Create a temporary mount folder on your Desktop
mkdir -p ~/Desktop/rescue_drive

# Option A: Read-only mount for exFAT drives (replace disk4s1 with your slice)
sudo mount -t exfat -o rdonly,noowners /dev/disk4s1 ~/Desktop/rescue_drive

# Option B: Read-only mount for APFS volumes
sudo /System/Library/Filesystems/apfs.fs/Contents/Resources/mount_apfs -o rdonly /dev/disk5s1 ~/Desktop/rescue_drive

# Option C: Read-only mount for HFS+ (Mac OS Extended)
sudo mount -t hfs -o rdonly /dev/disk4s2 ~/Desktop/rescue_drive</code></pre>
<p>Once mounted at <code>~/Desktop/rescue_drive</code>, open Finder or use <code>rsync -av --progress ~/Desktop/rescue_drive/ ~/Desktop/RecoveredFiles/</code> to pull intact folders onto your internal Mac SSD or a healthy backup drive. For drives showing severe partition-table loss or RAW sectors across cross-platform workflows, you can also compare sector-level recovery techniques in our <a href="/how-to/how-to-fix-sd-card-raw-filesystem-write-protected-without-formatting">RAW drive and SD card recovery guide</a> and <a href="/how-to/how-to-fix-corrupted-usb-flash-drive-windows-diskpart-testdisk-recovery">corrupted USB recovery playbook using TestDisk</a>.</p>

<h2>Step 5: Handle NTFS Dirty Bits and Windows Fast Startup Traps</h2>
<p>If your external drive is formatted as <strong>NTFS</strong> for Windows, macOS only includes a native read-only NTFS driver—and modern macOS releases reject mounting an NTFS partition altogether if Windows left it in a dirty or hibernated state. Windows 10 and 11 turn on <strong>Fast Startup</strong> by default, which saves kernel session state rather than cleanly unmounting attached USB drives during shutdown.</p>
<ul>
  <li><strong>On Windows:</strong> Plug the drive back into a Windows PC, open an elevated Command Prompt, and run <code>chkdsk X: /f</code> (where <code>X:</code> is the drive letter), then perform a full <strong>Restart</strong> (not Shut Down) or use the <strong>Safely Remove Hardware</strong> tray icon before disconnecting.</li>
  <li><strong>Permanent Windows fix:</strong> Disable Fast Startup under <strong>Control Panel &gt; Power Options &gt; Choose what the power buttons do &gt; Turn on fast startup (uncheck)</strong>.</li>
  <li><strong>On macOS:</strong> If you require reliable NTFS read-write access without formatting to exFAT, use a maintained commercial driver such as Paragon NTFS for Mac or Tuxera NTFS rather than deprecated free workarounds that break after minor macOS security updates.</li>
</ul>

<h2>Diagnostic Comparison Table: macOS External Drive Mount Failures</h2>
<table>
  <thead>
    <tr>
      <th>Symptom Observed</th>
      <th>Root Cause</th>
      <th>Diagnostic Command</th>
      <th>Non-Destructive Fix</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Visible in Disk Utility (greyed out), Mount button unresponsive</td>
      <td>Background <code>fsck_exfat</code> or <code>fsck_hfs</code> lock from dirty bit</td>
      <td><code>ps aux | grep fsck</code></td>
      <td>Kill wedged PID via <code>sudo pkill -f fsck_exfat</code> then run <code>diskutil mountDisk</code></td>
    </tr>
    <tr>
      <td>Drive missing from both Finder and <code>diskutil list</code></td>
      <td>Underpowered USB hub, charge-only cable, or dead enclosure bridge</td>
      <td><code>system_profiler SPUSBDataType</code></td>
      <td>Connect directly to Mac Thunderbolt/USB-C port with 10 Gbps data cable or powered hub</td>
    </tr>
    <tr>
      <td>APFS volume asks for unlock or stalls silently</td>
      <td>FileVault encrypted APFS volume locked or container mismatch</td>
      <td><code>diskutil apfs list</code></td>
      <td>Enable View &gt; Show All Devices and run <code>diskutil apfs unlockVolume</code></td>
    </tr>
    <tr>
      <td>First Aid returns Exit Code 8 or -69845</td>
      <td>Corrupted catalog B-tree or allocation bitmap metadata</td>
      <td><code>diskutil verifyVolume /dev/diskXsY</code></td>
      <td>Mount strictly read-only with <code>mount -o rdonly</code>, copy data off, then reformat</td>
    </tr>
    <tr>
      <td>NTFS drive refuses to mount or blocks writes</td>
      <td>Windows Fast Startup dirty flag or native macOS NTFS read-only limit</td>
      <td><code>diskutil info /dev/diskXsY</code></td>
      <td>Run <code>chkdsk /f</code> and clean eject on Windows, or use Paragon/Tuxera NTFS</td>
    </tr>
  </tbody>
</table>

<h2>When to Stop Repairing and Check SMART Hardware Health</h2>
<p>If a drive mounts intermittently, drops mid-copy, or reports I/O errors in Console logs (<code>log show --predicate 'eventMessage contains "disk4"' --last 15m</code>), stop running software repairs immediately. Repeated First Aid writes on failing flash cells or scratched platter sectors accelerate permanent failure. Install <strong>smartmontools</strong> via Homebrew (<code>brew install smartmontools</code>) and inspect <code>smartctl -a /dev/disk4</code> (for Thunderbolt/UASP enclosures that pass SMART telemetry) for rising <strong>Media and Data Integrity Errors</strong> or <strong>Reallocated Sector Count</strong>. Once your files are safely backed up elsewhere, reformat healthy drives to <strong>APFS</strong> (for Mac-only SSDs) or <strong>exFAT</strong> (for Mac/Windows sharing) and always click <strong>Eject</strong> before pulling the cable.</p>""",
    },
    {
        "id": 543,
        "slug": "how-to-fix-android-mobile-data-not-working-5g-connected-no-internet",
        "title": "How to Fix Android Showing 5G or LTE Bars With No Internet Connection (2026)",
        "metaTitle": "Fix Android 5G or LTE Connected But No Internet Connection (2026)",
        "metaDescription": "Android showing 5G or LTE bars with an exclamation mark or No Internet? Fix APN IPv4/IPv6 on Jio, Airtel, US carriers, Private DNS, and *#*#4636#*#*.",
        "metaKeywords": "android 5g connected no internet, mobile data not working exclamation mark, jio airtel apn ipv4 ipv6 fix, android *#*#4636#*#* 5g lte mode, private dns no internet connection, android cellular data drops, reset mobile network settings",
        "excerpt": "Seeing full 5G or 4G LTE signal bars alongside an exclamation mark or No Internet Connection on Android means your radio connected to a cell tower, yet packet routing or DNS resolution failed inside the carrier core. Common culprits include IPv6-only APN protocol mismatches on Jio, Airtel, Vi, and T-Mobile, Private DNS port 853 timeouts, 5G NSA cell-edge handover stalls, or exhausted daily data caps blocking Android's connectivity check. Walk through resetting Access Point Names cleanly, toggling Private DNS, inspecting NAT64 or MTU drops, locking stable NR/LTE bands via *#*#4636#*#*, and refreshing SIM provisioning without wiping your phone.",
        "description": "Seeing full 5G or 4G LTE signal bars alongside an exclamation mark or No Internet Connection on Android means your radio connected to a cell tower, yet packet routing or DNS resolution failed inside the carrier core. Common culprits include IPv6-only APN protocol mismatches on Jio, Airtel, Vi, and T-Mobile, Private DNS port 853 timeouts, 5G NSA cell-edge handover stalls, or exhausted daily data caps blocking Android's connectivity check. Walk through resetting Access Point Names cleanly, toggling Private DNS, inspecting NAT64 or MTU drops, locking stable NR/LTE bands via *#*#4636#*#*, and refreshing SIM provisioning without wiping your phone.",
        "publishedAt": "2026-12-07T06:20:00.000Z",
        "updatedAt": "2026-12-07T06:20:00.000Z",
        "category": {"name": "How-To", "slug": "how-to"},
        "tags": ["Android", "5G", "Mobile Data", "APN Settings", "Jio", "Airtel"],
        "author": {"name": "Aditya Yogi", "slug": "aditya-yogi"},
        "altImage": "Android 5G and LTE packet path diagram showing radio tower attach, APN IPv4/IPv6 gateway, Private DNS check, and connectivity probe recovery",
        "faq": [
            {
                "title": "Why does Android show full 5G bars with an exclamation mark (!) and zero internet?",
                "description": "Signal bars measure raw RF reception (RSRP) from the nearest tower, whereas the exclamation mark means Android's NetworkMonitor failed to receive an HTTP 204 response from connectivitycheck.gstatic.com. This happens when your APN fails to establish an IPv4/IPv6 data session, Private DNS blocks lookups over port 853, your carrier throttled or suspended data for an expired pack, or a 5G NSA anchor drop stalls upstream packets."
            },
            {
                "title": "Should APN Protocol be set to IPv4/IPv6 or IPv4 only on Jio and Airtel?",
                "description": "On Jio 5G SA and Airtel 5G NSA, set both APN Protocol and APN Roaming Protocol to IPv4/IPv6 as the standard configuration. However, if you roam internationally or hit a legacy app/VPN that stalls on IPv6-only carrier CGNAT tunnels, temporarily switching APN Protocol to IPv4/IPv6 (or IPv4 only for troubleshooting) restores broken handshakes immediately."
            },
            {
                "title": "Is dialing *#*#4636#*#* safe and why does it not open on Samsung phones?",
                "description": "Yes, *#*#4636#*#* opens Android's built-in Testing menu safely without root. Samsung One UI blocks that dialer code on many Galaxy models; on Samsung devices you can still inspect preferred network modes under Settings > Connections > Mobile networks > Network mode, or access Band Selection via Samsung's ServiceMode or compatible dialer shortcuts."
            },
            {
                "title": "Does Reset Mobile Network Settings delete my eSIM or personal files?",
                "description": "No. Resetting mobile network settings only clears cellular APNs, preferred 5G/LTE toggles, and saved Wi-Fi/Bluetooth pairings (on older Android versions; Android 14+ separates mobile network reset from Wi-Fi/Bluetooth). Your physical SIM, active eSIM profile, photos, and apps remain completely untouched."
            }
        ],
        "svg_badge": "ANDROID 5G DATA FIX",
        "svg_title_1": "5G Bars But No Internet",
        "svg_title_2": "Fix Android Data & APN Drops",
        "svg_sub_1": "Resolve exclamation mark (!) icons by fixing APN IPv4/IPv6 routing,",
        "svg_sub_2": "Private DNS port 853 conflicts, and stalled 5G NR/LTE handovers.",
        "svg_cards": [
            {
                "title": "1. APN & IPv6 Fix",
                "sub": "Repair carrier gateway",
                "b1": "Reset APNs to default",
                "b2": "Set IPv4/IPv6 protocol",
                "b3": "Check default,supl type",
            },
            {
                "title": "2. DNS & Probe",
                "sub": "Clear ! status icon",
                "b1": "Toggle Private DNS Off",
                "b2": "Pause stuck VPN tunnels",
                "b3": "Verify plan & daily cap",
            },
            {
                "title": "3. Radio Triage",
                "sub": "Stabilize 5G/LTE",
                "b1": "Use *#*#4636#*#* menu",
                "b2": "Test LTE-only fallback",
                "b3": "Refresh SIM provisioning",
            },
        ],
        "diagram_title": "Why Android Shows 5G Bars With 'No Internet' (!)",
        "diagram_subtitle": "Packet flow must clear four checkpoints after RF tower attach for Android to drop the ! icon",
        "diagram_steps": [
            {
                "title": "Tower Attach",
                "line1": "RF bars show RSRP only;",
                "line2": "5G NR-NSA may stall anchor",
                "metric": "Check: *#*#4636#*#*",
            },
            {
                "title": "APN PDN Tunnel",
                "line1": "Gateway assigns IPv4/IPv6",
                "line2": "via carrier APN settings",
                "metric": "Mode: IPv4/IPv6 Dual",
            },
            {
                "title": "DNS Resolution",
                "line1": "Private DNS port 853 or",
                "line2": "carrier resolver answers",
                "metric": "Test: Private DNS Auto",
            },
            {
                "title": "HTTP 204 Probe",
                "line1": "NetworkMonitor reaches",
                "line2": "gstatic generate_204",
                "metric": "Result: ! Icon Clears",
            },
        ],
        "diagram_takeaway": "Bars prove RF reception, not IP routing; check APN IPv4/IPv6, Private DNS, and LTE lock first.",
        "html": """<p>Watching your Android phone display five full 5G or 4G LTE signal bars alongside a tiny exclamation mark (<code>!</code>) or <strong>Connected, no internet</strong> warning is one of the most frustrating cellular bugs. Those signal bars only measure raw radio frequency strength (RSRP) from the nearby cell tower—they say nothing about whether your carrier's packet gateway assigned a valid IP route or whether DNS queries are resolving. Whether you are on Jio True 5G, Airtel 5G Plus, Vi, or a US carrier like T-Mobile or Verizon, this step-by-step triage fixes broken APN IPv4/IPv6 protocols, Private DNS timeouts, 5G NR cell-edge drops, and Dual-SIM data stalls.</p>

<figure class="my-6"><img src="/posts/how-to-fix-android-mobile-data-not-working-5g-connected-no-internet-diagram.svg" alt="Android 5G and LTE packet path diagram showing radio tower attach, APN IPv4/IPv6 gateway, Private DNS check, and connectivity probe recovery" width="1200" height="460" /><figcaption>Four checkpoints between cellular tower attachment and Android clearing the exclamation mark connectivity probe.</figcaption></figure>

<h2>Why Full 5G Signal Bars Still Give Zero Internet</h2>
<p>Every time Android switches to mobile data, its <code>ConnectivityService</code> and <code>NetworkMonitor</code> probe a lightweight endpoint (<code>connectivitycheck.gstatic.com/generate_204</code>). If the probe times out or gets intercepted by a carrier walled-garden portal, Android stamps the <code>!</code> badge next to your 5G or LTE icon and may refuse to route app traffic over cellular.</p>
<p>Four failure points explain nearly every case where calls still work (or VoLTE works) while mobile data dies completely: a corrupted Access Point Name (APN) or IPv6 mismatch, a strict <strong>Private DNS</strong> hostname failing over carrier networks, a 5G Non-Standalone (NSA) or weak Standalone (SA) handoff freezing packets, or a Dual-SIM / billing provisioning conflict. If you also experience call drops alongside dead data, inspect your IMS registration with our <a href="/how-to/how-to-enable-volte-vowifi-fix-call-drops-android-apn">Android VoLTE and VoWiFi APN guide</a>.</p>

<h2>Step 1: Verify Plan Balance, Dual-SIM Data Slot, and Airplane Toggle</h2>
<p>Before editing deep network settings, rule out the two fastest silent traps—especially on prepaid Indian plans and Dual-SIM phones where an automatic OS update swaps the default data SIM:</p>
<ol>
  <li>Open <strong>Settings &gt; Network &amp; internet &gt; SIMs</strong> (on Samsung: <strong>Settings &gt; Connections &gt; SIM manager</strong>) and confirm <strong>Mobile data</strong> is assigned to the SIM with an active data pack, not your secondary voice-only SIM.</li>
  <li>Check your carrier app (MyJio, Airtel Thanks, Vi App, or T-Mobile) on Wi-Fi to verify you have not hit a daily 1.5 GB / 2 GB FUP wall or plan validity expiration—carriers keep full 5G bars active while blocking external IP traffic except their recharge page.</li>
  <li>Enable <strong>Airplane mode</strong> for 20 seconds, then turn it off to force a fresh RRC connection and IP lease from the local eNodeB/gNodeB tower.</li>
  <li>If using a Dual-SIM setup across borders or after a new <a href="/how-to/how-to-transfer-esim-between-android-phones">eSIM transfer between Android phones</a>, confirm <strong>Data roaming</strong> is enabled when traveling outside your home circle or using an MVNO that roams on host towers.</li>
</ol>

<h2>Step 2: Fix Private DNS and Stuck Always-On VPN Tunnels</h2>
<p>Many privacy-focused users configure custom <strong>Private DNS</strong> (DNS-over-TLS on TCP port 853) such as <code>dns.adguard-dns.com</code>, <code>one.one.one.one</code>, or NextDNS. Certain carrier CGNAT firewalls, captive recharge portals, and congested 5G gateways occasionally drop or throttle outbound port 853 packets, causing <code>NetworkMonitor</code> to immediately flag <strong>No internet connection</strong> even though raw IP connectivity exists.</p>
<ul>
  <li>Go to <strong>Settings &gt; Network &amp; internet &gt; Private DNS</strong> (Samsung: <strong>Connections &gt; More connection settings &gt; Private DNS</strong>).</li>
  <li>Switch temporarily from <em>Private DNS provider hostname</em> to <strong>Automatic</strong> or <strong>Off</strong> and test loading a webpage.</li>
  <li>Next, open <strong>Settings &gt; Network &amp; internet &gt; VPN</strong> and check if WireGuard, Tailscale, AdGuard local VPN, or Proton VPN has <strong>Always-on VPN</strong> and <strong>Block connections without VPN</strong> turned on—a dead VPN handshake blocks 100% of cellular packets until paused.</li>
</ul>
<p>Once cellular routing stabilizes, you can re-enable encrypted DNS cleanly using our <a href="/how-to/how-to-enable-private-dns-block-mobile-ads-android">Android Private DNS setup guide</a>.</p>

<h2>Step 3: Reset and Repair APN Protocol (IPv4/IPv6) for Jio, Airtel, and US Carriers</h2>
<p>An outdated or misconfigured <strong>Access Point Name (APN)</strong> prevents your phone from opening the right PDN gateway inside the carrier core. Android OS updates and SIM swaps frequently leave stale APN entries behind or flip <strong>APN protocol</strong> to IPv4-only on IPv6-first 5G networks (or vice versa on legacy roaming gateways).</p>
<ol>
  <li>Open <strong>Settings &gt; Network &amp; internet &gt; SIMs &gt; [Your SIM] &gt; Access Point Names</strong>.</li>
  <li>Tap the three-dot menu in the top-right corner and select <strong>Reset to default</strong>. Wait 15 seconds for carrier provisioning to repopulate the official APN, then test data.</li>
  <li>If resetting alone fails, open the active APN entry and inspect these exact fields without changing the carrier's core APN string unless missing:</li>
</ol>
<table>
  <thead>
    <tr>
      <th>Carrier</th>
      <th>Primary APN Name</th>
      <th>APN Type</th>
      <th>Recommended APN Protocol / Roaming</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Jio (5G SA / 4G)</strong></td>
      <td><code>jionet</code></td>
      <td><code>default,supl,xcap</code></td>
      <td><code>IPv4/IPv6</code> (Test <code>IPv4/IPv6</code> first; fallback <code>IPv6</code> only if needed)</td>
    </tr>
    <tr>
      <td><strong>Airtel India</strong></td>
      <td><code>airtelgprs.com</code></td>
      <td><code>default,supl</code></td>
      <td><code>IPv4/IPv6</code> (Switch to <code>IPv4</code> temporarily if IPv6 stalls apps)</td>
    </tr>
    <tr>
      <td><strong>Vi (Vodafone Idea)</strong></td>
      <td><code>portalnmms</code> or <code>www</code></td>
      <td><code>default,supl</code></td>
      <td><code>IPv4/IPv6</code></td>
    </tr>
    <tr>
      <td><strong>T-Mobile US</strong></td>
      <td><code>fast.t-mobile.com</code></td>
      <td><code>default,supl,mms,xcap</code></td>
      <td><code>IPv6</code> / Roaming <code>IPv4</code> (or <code>IPv4/IPv6</code>)</td>
    </tr>
    <tr>
      <td><strong>Verizon / AT&amp;T</strong></td>
      <td><code>vzwinternet</code> / <code>nxtgenphone</code></td>
      <td><code>default,mms,supl</code></td>
      <td><code>IPv4/IPv6</code></td>
    </tr>
  </tbody>
</table>
<p>Also check <strong>Bearer</strong> at the bottom of the APN editor and ensure it is set to <strong>Unspecified</strong>. Locking Bearer strictly to <code>LTE</code> or <code>NR</code> often breaks fallback when stepping into a weak signal zone. After editing, tap the three-dot menu &gt; <strong>Save</strong> and toggle Airplane mode once.</p>

<h2>Step 4: Diagnose 5G NR vs LTE Handover Stalls Using *#*#4636#*#*</h2>
<p>In fringe 5G areas—especially on <strong>5G NSA</strong> networks where your phone uses a 4G LTE anchor band for control signaling while trying to aggregate a weak 3.5 GHz NR carrier—the modem can stay attached to a congested 5G icon while upstream packets drop silently. To understand how carrier towers handle this split, see our breakdown of <a href="/tech/5g-sa-vs-nsa-india-jio-airtel-architecture-explained">5G SA vs NSA architecture on Jio and Airtel</a>.</p>
<p>On Google Pixel, Nothing, Motorola, OnePlus, and Xiaomi devices using the Google Phone app, dial the hidden diagnostic menu:</p>
<pre><code>*#*#4636#*#*</code></pre>
<p>Tap <strong>Phone information</strong> and inspect these live telemetry values:</p>
<ul>
  <li><strong>Data Network Type:</strong> Look for <code>NR</code> (5G) or <code>LTE</code>. If it oscillates rapidly between <code>NR</code> and <code>LTE</code> every few seconds, your phone is stuck in a handover ping-pong loop.</li>
  <li><strong>Data Service / State:</strong> Must read <code>Connected</code>. If it reads <code>Disconnected</code> or <code>Connecting</code> despite full bars, your SIM failed PDP/PDU session setup.</li>
  <li><strong>Set Preferred Network Type:</strong> Switch temporarily from <code>NR/LTE/GSM/WCDMA</code> to <code>LTE only</code> (or go to <strong>Settings &gt; SIMs &gt; Preferred network type &gt; 4G/LTE</strong>). If instant internet returns on 4G LTE while 5G stays dead, the local 5G gNodeB sector is overloaded or misrouting packets.</li>
  <li><strong>Mobile Radio Power:</strong> Toggle OFF for 5 seconds, then ON to hard-reset the baseband modem without rebooting Android.</li>
</ul>
<div class="callout"><strong>Samsung Galaxy note:</strong> One UI blocks <code>*#*#4636#*#*</code> on most regions. Instead, open <strong>Settings &gt; Connections &gt; Mobile networks &gt; Network mode</strong> and switch from <em>5G/LTE/3G/2G</em> to <em>LTE/3G/2G</em> to isolate 5G tower stalls, or use <strong>Network operators &gt; Select automatically</strong> toggle to force re-registration.</div>

<h2>Step 5: Check IPv6 NAT64/CLAT Stalls and ADB Connectivity Logs</h2>
<p>Modern 5G carriers—including Jio True 5G and T-Mobile US—operate largely on <strong>IPv6-only</strong> Packet Data Networks (PDNs) and rely on <strong>464XLAT (CLAT)</strong> inside Android to translate legacy IPv4-only apps and game traffic through carrier NAT64 gateways. When Android's internal <code>clatd</code> interface stalls after a fast Wi-Fi-to-5G handoff, websites like Google Search or YouTube (which support IPv6) may barely trickle while banking apps, Discord voice, or IPv4-only servers time out completely.</p>
<p>If toggling Airplane Mode does not restore <code>clatd</code>, inspect Android's live network probe output from a computer using ADB (without root) to pinpoint whether the block is DNS, captive portal redirection, or PDN failure:</p>
<pre><code># Inspect NetworkMonitor validation status and assigned cellular IPv4/IPv6 routes
adb shell dumpsys connectivity | grep -E "rmnet|clat|VALIDATION|DNS|PROVISIONING"

# Flush stale cellular socket state via Airplane toggle over ADB
adb shell cmd connectivity airplane-mode enable
adb shell sleep 5
adb shell cmd connectivity airplane-mode disable</code></pre>
<p>If <code>dumpsys connectivity</code> shows a <code>CAPTIVE_PORTAL</code> result on cellular, open Chrome over mobile data and navigate manually to <code>http://neverssl.com</code>—your carrier is intercepting HTTP traffic to display an expired-pack notice, KYC alert, or international roaming consent page.</p>

<h2>Step 6: Reset Mobile Network Settings and Re-Provision SIM</h2>
<p>If APN resets, DNS checks, and 4G fallback all fail—and you recently upgraded Android OS, completed Mobile Number Portability (MNP), or transferred your SIM—corrupted carrier config caches inside <code>com.android.phone</code> or Carrier Services may be blocking data activation. Ironically, broken carrier configs can also leave messaging stuck in loops, as detailed in our <a href="/how-to/how-to-fix-android-rcs-stuck-setting-up-verifying-number">guide to fixing Android RCS stuck on Setting Up</a>.</p>
<ol>
  <li>Open <strong>Settings &gt; System &gt; Reset options &gt; Reset mobile network settings</strong> (on Android 14/15/16, this leaves Wi-Fi passwords and Bluetooth pairings intact; on Samsung One UI, look under <strong>Settings &gt; General management &gt; Reset &gt; Reset mobile network settings</strong>).</li>
  <li>Power off the phone, eject the physical SIM tray, gently wipe the gold contacts with a dry lint-free cloth, check that the SIM sits flush in Slot 1, and boot back up.</li>
  <li>For eSIM users, toggle the eSIM line OFF for 30 seconds in <strong>SIM manager</strong> and toggle it back ON to trigger fresh GSMA profile binding.</li>
  <li>Disable <strong>Adaptive Connectivity</strong> (<strong>Settings &gt; Network &amp; internet &gt; Adaptive connectivity</strong> on Pixel/stock Android) if 5G drops specifically when moving between Wi-Fi and cellular—this power-saving daemon sometimes holds broken multipath sockets open across handoffs.</li>
  <li>If the <code>!</code> icon persists across two different phones with the exact same SIM, contact carrier support to refresh <strong>HLR/HSS data provisioning</strong> on your line—stale provisioning flags after SIM upgrades, 4G-to-5G SIM swaps, or MNP port-ins require a backend reset on the operator side.</li>
</ol>

<h2>Quick Diagnostic Matrix: Symptom vs Exact Fix</h2>
<table>
  <thead>
    <tr>
      <th>Exact Symptom</th>
      <th>Underlying Cause</th>
      <th>Fastest Verified Fix</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>5G!</strong> icon immediately after enabling AdGuard/NextDNS</td>
      <td>Carrier firewall blocking DoT TCP port 853</td>
      <td>Switch <strong>Private DNS</strong> to <strong>Automatic</strong> or <strong>Off</strong></td>
    </tr>
    <tr>
      <td>YouTube works, banking/IPv4 apps fail on 5G</td>
      <td>Stalled <code>clatd</code> 464XLAT or IPv6-only APN glitch</td>
      <td>Set APN Protocol to <strong>IPv4/IPv6</strong> and toggle Airplane Mode</td>
    </tr>
    <tr>
      <td>Full 5G bars indoors, zero throughput</td>
      <td>Weak 3.5 GHz NR anchor / NSA handover loop</td>
      <td>Set Preferred Network to <strong>LTE only</strong> in <code>*#*#4636#*#*</code></td>
    </tr>
    <tr>
      <td>Data died right after MNP port-in or eSIM swap</td>
      <td>Unprovisioned carrier HSS/APN profile</td>
      <td>Reset APNs to default + request operator HSS data refresh</td>
    </tr>
  </tbody>
</table>""",
    },
    {
        "id": 544,
        "slug": "how-to-stop-rcs-spam-promotional-flash-sms-messages-android-india",
        "title": "How to Stop RCS Promotional Spam and Flash SMS Popups on Android in India (2026)",
        "metaTitle": "Stop RCS Spam & Class 0 Flash SMS Popups on Android India (2026)",
        "metaDescription": "Stop full-screen Jio, Airtel, and Vi Flash SMS popups and RCS spam ads on Android. Disable SIM Toolkit alerts, block RBM promo bots, and enable DND 1909.",
        "metaKeywords": "stop flash sms android india, disable airtel flash sms, stop jio flash messages, block rcs promotional spam google messages, class 0 sms disable android, adb disable sim toolkit stk, trai dnd 1909 stop spam",
        "excerpt": "Full-screen Class 0 Flash SMS popups and rich RCS Business Messaging (RBM) loan ads plague Indian Android users even after activating basic DND. Class 0 messages bypass your SMS inbox entirely via SIM Toolkit (STK) to hijack your screen with dangerous one-tap OK prompts, while verified RBM promotional cards exploit Google Jibe business channels to dodge traditional SMS filters. Stop both vectors permanently by disabling Airtel Now, Vi Flash, and Jio promotional channels, decoding TRAI DLT headers, hardening Google Messages spam protection, filing DND 1909 UCC complaints, auditing VAS packs, and optionally silencing com.android.stk safely via ADB.",
        "description": "Full-screen Class 0 Flash SMS popups and rich RCS Business Messaging (RBM) loan ads plague Indian Android users even after activating basic DND. Class 0 messages bypass your SMS inbox entirely via SIM Toolkit (STK) to hijack your screen with dangerous one-tap OK prompts, while verified RBM promotional cards exploit Google Jibe business channels to dodge traditional SMS filters. Stop both vectors permanently by disabling Airtel Now, Vi Flash, and Jio promotional channels, decoding TRAI DLT headers, hardening Google Messages spam protection, filing DND 1909 UCC complaints, auditing VAS packs, and optionally silencing com.android.stk safely via ADB.",
        "publishedAt": "2026-12-07T06:10:00.000Z",
        "updatedAt": "2026-12-07T06:10:00.000Z",
        "category": {"name": "How-To", "slug": "how-to"},
        "tags": ["Android", "Flash SMS", "RCS Spam", "India", "TRAI DND", "ADB"],
        "author": {"name": "Deepak Singh", "slug": "deepak-singh"},
        "altImage": "Diagram contrasting Class 0 Flash SMS SIM Toolkit popups and RCS Business Messaging spam defense layers on Android in India",
        "faq": [
            {
                "title": "Why do Class 0 Flash SMS messages appear full-screen over apps and never stay in my inbox?",
                "description": "Under 3GPP TS 23.038, Class 0 SMS messages are flagged for immediate screen display rather than storage in your SIM or phone memory. They are triggered by SIM Toolkit (STK) carrier services like Airtel Now or Vi Flash, popping over games or UPI screens until you tap Cancel or OK—and tapping OK accidentally can subscribe you to paid Value Added Services (VAS)."
            },
            {
                "title": "Does TRAI DND 1909 block RCS Business Messaging promotional ads in Google Messages?",
                "description": "TRAI DND 1909 strictly governs cellular SMS headers and telemarketing voice calls, whereas RCS Business Messaging (RBM) travels over mobile data or Wi-Fi through Google Jibe and carrier MaaP servers. You must combine strict DND 1909 registration with Google Messages Spam Protection and per-sender RBM blocking to silence both channels."
            },
            {
                "title": "Is it safe to disable com.android.stk (SIM Toolkit) using ADB without root?",
                "description": "Yes, disabling com.android.stk via adb shell pm disable-user --user 0 com.android.stk will not affect calling, mobile data, VoLTE, or bank OTP SMS delivery. It simply disables legacy SIM-hosted carrier menus and Flash popups. If you ever need SIM Toolkit later for international roaming selection, re-enable it in seconds with pm enable."
            },
            {
                "title": "Will turning off RCS chats stop bank OTPs or normal SMS messages?",
                "description": "No. Bank transaction alerts, Aadhaar OTPs, and standard 10-digit or DLT-header SMS travel over the cellular SMSC channel independently of RCS. Turning off RCS chats only stops IP-based rich messaging while keeping every SMS and MMS message functioning normally."
            }
        ],
        "svg_badge": "INDIA SPAM DEFENSE",
        "svg_title_1": "Stop Flash SMS & RCS Spam",
        "svg_title_2": "Reclaim Your Android Screen",
        "svg_sub_1": "Kill full-screen Class 0 carrier popups on Airtel, Vi & Jio, block RBM",
        "svg_sub_2": "promo cards in Google Messages, and lock down SIM Toolkit via ADB.",
        "svg_cards": [
            {
                "title": "1. Kill Flash SMS",
                "sub": "Stop Class 0 popups",
                "b1": "Disable Airtel Now in STK",
                "b2": "Deactivate Vi Flash SMS",
                "b3": "SMS CAN FLASH to 199",
            },
            {
                "title": "2. Stop RBM Ads",
                "sub": "Harden Google Messages",
                "b1": "Enable Spam Protection",
                "b2": "Block & report RBM senders",
                "b3": "Opt out carrier promos",
            },
            {
                "title": "3. ADB & DND 1909",
                "sub": "System-level shield",
                "b1": "Activate START 0 to 1909",
                "b2": "Disable com.android.stk",
                "b3": "Revoke overlay alerts",
            },
        ],
        "diagram_title": "Two-Vector Spam Defense: Flash SMS vs RCS Business Ads",
        "diagram_subtitle": "Class 0 Flash SMS bypasses your inbox via SIM Toolkit while RBM spam arrives over IP data",
        "diagram_steps": [
            {
                "title": "Carrier STK Stop",
                "line1": "Turn off Airtel Now and",
                "line2": "Vi Flash via STK or 199",
                "metric": "Target: Class 0 Popups",
            },
            {
                "title": "TRAI DND 1909",
                "line1": "Send START 0 to 1909 &",
                "line2": "file UCC spam reports",
                "metric": "Target: DLT Bulk SMS",
            },
            {
                "title": "Messages Shield",
                "line1": "Enable Spam Protection &",
                "line2": "block verified RBM bots",
                "metric": "Target: Google Jibe RBM",
            },
            {
                "title": "ADB STK Trim",
                "line1": "Disable com.android.stk",
                "line2": "if popups ignore opt-out",
                "metric": "Result: Clean Lockscreen",
            },
        ],
        "diagram_takeaway": "Never tap OK on a Flash popup; disable STK promos at the carrier and freeze com.android.stk.",
        "html": """<p>Two aggressive spam channels have taken over Android phones across India: full-screen <strong>Class 0 Flash SMS</strong> popups from SIM Toolkit services, and glossy <strong>RCS Business Messaging (RBM)</strong> promotional carousels inside Google Messages. Unlike ordinary spam texts, Class 0 Flash messages hijack your active screen—even over UPI payments or games—with deceptive <em>OK</em> buttons that can trigger paid Value Added Services, while RBM loan and retail blasts travel over IP data to slip past traditional cellular DND filters. Here is how to kill both Airtel, Vi, and Jio Flash services, lock down Google Messages RCS spam, and freeze stubborn SIM Toolkit popups cleanly.</p>

<figure class="my-6"><img src="/posts/how-to-stop-rcs-spam-promotional-flash-sms-messages-android-india-diagram.svg" alt="Diagram contrasting Class 0 Flash SMS SIM Toolkit popups and RCS Business Messaging spam defense layers on Android in India" width="1200" height="460" /><figcaption>Four-stage defense against cellular Class 0 Flash SMS popups, DLT bulk texts, and IP-based RCS promotional bots.</figcaption></figure>

<h2>Flash SMS vs RCS Business Ads: Why Basic Blocking Fails</h2>
<p>Standard Android call-and-SMS blocklists fail against these two vectors because neither uses a normal inbox text path:</p>
<ul>
  <li><strong>Class 0 Flash SMS (3GPP TS 23.038):</strong> Tagged with message class <code>0</code>, the cellular modem hands the payload straight to your phone's <strong>SIM Toolkit (STK)</strong> handler for instant display rather than saving it to your inbox. Because it never enters Google Messages as a regular thread, there is no "Block number" button on the popup.</li>
  <li><strong>RCS Business Messaging (RBM):</strong> Brands register verified business agents via Google Jibe or telecom MaaP gateways and deliver rich promotional cards over Wi-Fi or 4G/5G data. To understand the IP routing behind RBM, check our <a href="/tech/rcs-messaging-mls-encryption-architecture-vs-sms-imessage">RCS Universal Profile and encryption teardown</a>.</li>
</ul>

<h2>Step 1: Disable Class 0 Flash SMS on Airtel, Vi, Jio, and BSNL</h2>
<p>Always disable Flash messaging at the carrier SIM level first so operators stop pushing billing-linked prompts to your baseband:</p>

<h3>Airtel (Airtel Now! Flash)</h3>
<ol>
  <li>Open the <strong>SIM Toolkit</strong> (or <strong>Airtel Services</strong>) icon in your Android app drawer.</li>
  <li>Tap <strong>Airtel Now!</strong> &gt; <strong>Start/Stop</strong> &gt; select <strong>Stop</strong> and confirm.</li>
  <li>Also send an SMS with <code>CAN FLASH</code> to <code>199</code> (or <code>STOP</code> to <code>58234</code>), and check <strong>Airtel Thanks &gt; Services</strong> to ensure no active VAS pack is billed.</li>
</ol>

<h3>Vi (Vodafone Idea Flash!)</h3>
<ol>
  <li>Open <strong>SIM Toolkit</strong> (often labeled <strong>Vi Services</strong> or <strong>Vodafone Services</strong>).</li>
  <li>Navigate to <strong>Flash!</strong> &gt; <strong>Activation</strong> &gt; <strong>Deactivate</strong>.</li>
  <li>Send <code>CAN FLASH</code> to <code>199</code> or <code>STOP</code> to <code>144</code> as a backup confirmation.</li>
</ol>

<h3>Jio &amp; BSNL</h3>
<ul>
  <li><strong>Jio:</strong> Jio generally avoids legacy STK Flash prompts, pushing promotional cards via MyJio and RCS instead. Open <strong>MyJio &gt; Profile &amp; Settings &gt; Do Not Disturb</strong> and select <strong>Fully Blocked</strong>, then disable promotional push alerts inside <strong>MyJio &gt; App Settings &gt; Notifications</strong>.</li>
  <li><strong>BSNL:</strong> Open <strong>SIM Toolkit &gt; BSNL Buzz &gt; Activation &gt; Deactivate</strong> and reboot your handset.</li>
</ul>

<h2>Step 2: Stop RCS Business Promotional Spam in Google Messages</h2>
<p>Because RBM operates over internet data, carrier DND preferences do not automatically stop every e-commerce, fintech, or real-estate bot inside Google Messages. Lock down the app directly:</p>
<ol>
  <li>Open <strong>Google Messages</strong>, tap your <strong>profile avatar</strong> (top right) &gt; <strong>Messages settings &gt; Protection &amp; safety</strong> (or <strong>Spam protection</strong>).</li>
  <li>Ensure <strong>Enable spam protection</strong> is toggled <strong>ON</strong> so Google flags known high-volume RBM spam agents automatically.</li>
  <li>Open any promotional RCS thread (look for the verified checkmark next to a brand name), tap the <strong>three-dot menu &gt; Block &amp; report spam</strong>, and make sure <strong>Report spam</strong> stays checked before confirming.</li>
  <li>Check inside prominent Indian apps (Flipkart, HDFC, Axis, Paytm, Zomato, JioMart) under notification/communication preferences and opt out of <strong>WhatsApp &amp; RCS promotional updates</strong>—most RBM blasts originate from a checkbox ticked during checkout or KYC.</li>
</ol>
<div class="callout"><strong>Nuclear option for zero RBM ads:</strong> If promotional RCS cards overwhelm your inbox and you only use WhatsApp or Signal for rich chatting, go to <strong>Messages settings &gt; RCS chats</strong> and toggle <strong>Turn on RCS chats</strong> OFF—or switch your default SMS app to an offline FOSS client like <strong>Fossify Messages</strong> or <strong>QUIK SMS</strong>. Your bank OTPs and normal SMS texts continue uninterrupted. (If RCS ever glitches when turning it back on later, follow our <a href="/how-to/how-to-fix-android-rcs-stuck-setting-up-verifying-number">RCS verification troubleshooting guide</a>.)</div>

<h2>Step 3: Lock Down Strict TRAI DND 1909 and Report Persistent Senders</h2>
<p>For regular bulk SMS headers (<code>AD-</code>, <code>VM-</code>, <code>JM-</code> promotional routes) and telemarketer spam, activate <strong>Full DND</strong> across your number. Our full <a href="/how-to/activate-dnd-jio-airtel-vi-stop-spam-calls-1909">Jio, Airtel, and Vi DND 1909 guide</a> covers call rules in detail, and here is the fast SMS trigger:</p>
<pre><code># Send via standard SMS to 1909 from each SIM slot
START 0</code></pre>
<p>Wait 24 hours for DND 1909 activation. Under TRAI's updated DLT suffix rules, Indian bulk senders are tagged with trailing letters: <code>-P</code> for Promotional, <code>-S</code> for Service, <code>-T</code> for Transactional, and <code>-G</code> for Government. If any <code>-P</code> promotional message—or disguised <code>-S</code> marketing spam—arrives after DND activates, report the Unsolicited Commercial Communication (UCC) within 3 days via the official <strong>TRAI DND 3.0</strong> app or by forwarding the exact format to <code>1909</code>: <code>&lt;short summary of spam&gt;, &lt;sender ID or 10-digit number&gt;, &lt;DD/MM/YY&gt;</code>. Telecom operators are legally required to throttle and disconnect repeat DND violators under TRAI TCCCPR regulations.</p>

<h2>Step 4: Freeze Stubborn SIM Toolkit (com.android.stk) Safely via ADB</h2>
<p>Some OEM ROMs (especially Xiaomi HyperOS, Realme UI, and older Vivo Funtouch OS builds) keep waking the screen for Flash SMS popups even after carrier opt-out. Android handles those popups via the system package <code>com.android.stk</code> (and sometimes <code>com.android.stk2</code> for Dual-SIM). Using ADB—without root—you can disable SIM Toolkit for user 0 so Flash SMS screens can never render over your UI. Learn the basics of safe ADB package management in our <a href="/how-to/how-to-disable-preinstalled-bloatware-android-shizuku-adb">Shizuku and ADB debloating guide</a>.</p>
<pre><code># 1. Verify exact SIM Toolkit package names on your device
adb shell pm list packages | grep -i stk

# 2. Disable SIM Toolkit cleanly for primary user (reversible)
adb shell pm disable-user --user 0 com.android.stk
adb shell pm disable-user --user 0 com.android.stk2

# 3. Also check if your OEM dialer/browser pushes fake carrier ads
adb shell dumpsys notification --noredact | grep -iE "flash|promo|stk"

# Optional: Reverse this change anytime if you need SIM menus abroad
adb shell pm enable com.android.stk</code></pre>
<p>Before running <code>disable-user</code>, be aware of the exact trade-off: disabling <code>com.android.stk</code> stops Flash popups and SIM-hosted carrier menus, while leaving 5G data, VoLTE calls, and normal SMS/OTPs 100% functional. Keep <code>com.android.stk</code> enabled only if you rely on legacy SIM-menu international roaming profile switchers. Note that on select MediaTek phones, disabling <code>com.android.stk</code> alone may still allow carrier USSD push alerts unless you also mute <strong>Cell Broadcast / Wireless Emergency</strong> promotional channels (keep genuine <em>Extreme/Severe Alerts</em> ON, turn off <em>Test/Information</em> channels).</p>

<h2>Step 5: Check Active VAS Packs and Silence OEM Promotional Push Channels</h2>
<p>If a Flash popup ever caught you mid-tap and registered an accidental <em>OK</em>, inspect your account immediately so daily Rs 5–30 Value Added Service (VAS) deductions do not silently drain your main balance. In addition, many Indian budget and midrange phones mix genuine cellular Flash SMS with OEM lockscreen and system-browser promotional notifications that mimic carrier alerts:</p>
<ul>
  <li><strong>Airtel &amp; Vi VAS Stop Code:</strong> Dial <code>*121*5#</code> or SMS <code>STOP</code> to <code>155223</code> (TRAI's universal VAS deactivation short code across Indian operators) to list and cancel active third-party caller tunes, cricket alerts, or horoscope subscriptions.</li>
  <li><strong>Silence OEM Lockscreen &amp; System App Ads:</strong> On Xiaomi HyperOS, turn off <em>Recommendations</em> inside the Messaging, Security, and Downloads apps and revoke authorization for <code>msa</code> (MIUI System Ads). On Realme UI and ColorOS, disable <em>App Market</em> and <em>Browser</em> push notifications, and turn off Glance lockscreen feeds if present.</li>
  <li><strong>Audit Google Messages vs FOSS SMS Clients:</strong> Google Messages pushes RBM promotional bots aggressively in India because Google Jibe monetizes verified business carousels. If you want pure local SMS without rich promo cards, compare privacy-respecting open-source SMS clients such as <strong>Fossify Messages</strong> or <strong>QUIK SMS</strong>—you retain 100% of your bank OTPs, UPI alerts, and DLT transactional SMS with zero IP-based ad bots.</li>
  <li><strong>Enable Android Notification History:</strong> Turn on <strong>Settings &gt; Notifications &gt; Notification history</strong> so if a stealthy pop-up vanishes before you can read who sent it, you can inspect the exact originating package name afterward and revoke its notification channel permanently.</li>
  <li><strong>Verify TRAI Chakshu Fraud Reporting for Phishing RBM Bots:</strong> When an RBM or Flash message impersonates a bank KYC suspension or electricity disconnection threat, report the sender handle or URL on the government's <strong>Sanchar Saathi Chakshu</strong> portal alongside your 1909 DND report so telecom registries blacklist the underlying enterprise entity.</li>
</ul>

<h2>Step 6: Audit Carrier Companion Apps &amp; Overlay Permissions</h2>
<p>Beyond cellular Flash SMS, official carrier apps like MyJio, Airtel Thanks, and the Vi App frequently request elevated notification and background wake permissions that surface full-width promotional banners, loan offers, and OTT trial popups. You do not need to uninstall these apps if you rely on them for prepaid recharges or eSIM management—instead, restrict their noisy channels at the OS level:</p>
<ol>
  <li>Open <strong>Settings &gt; Apps &gt; Special app access &gt; Display over other apps</strong> and confirm that carrier companion apps, loan apps, and third-party dialers are set to <strong>Not allowed</strong> so they cannot paint banners over your active screen.</li>
  <li>Long-press any promotional notification from MyJio, Airtel Thanks, or Vi, tap <strong>Settings</strong>, and disable only the <em>Offers</em>, <em>Marketing</em>, or <em>Promotions</em> notification channels while keeping <em>Recharge Alerts</em> and <em>Account Security</em> enabled.</li>
  <li>Check <strong>App battery usage</strong> and switch non-essential retail apps to <strong>Restricted</strong> so background promotional sync jobs stop waking your screen.</li>
</ol>
<p>Pair these carrier, DLT, overlay, and ADB controls with our <a href="/how-to/how-to-block-spam-calls-and-texts-on-android-2026">Android spam call and text blocking checklist</a> to keep phishing links and spoofed KYC alerts out of your inbox permanently.</p>

<h2>Comparison Table: Spam Channel vs Exact Android Defense</h2>
<table>
  <thead>
    <tr>
      <th>Spam Vector</th>
      <th>Delivery Channel</th>
      <th>Best Permanent Fix</th>
      <th>Side Effects / Reversibility</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Class 0 Flash SMS</strong></td>
      <td>3GPP Class 0 + SIM Toolkit (<code>stk</code>)</td>
      <td>Stop Airtel Now / Vi Flash in STK + <code>CAN FLASH</code> to 199</td>
      <td>None; pure opt-out at carrier level</td>
    </tr>
    <tr>
      <td><strong>Persistent OEM Flash Popups</strong></td>
      <td><code>com.android.stk</code> system overlay</td>
      <td><code>adb shell pm disable-user --user 0 com.android.stk</code></td>
      <td>Hides SIM menu only; reversible with <code>pm enable</code></td>
    </tr>
    <tr>
      <td><strong>RCS Business Ads (RBM)</strong></td>
      <td>Google Jibe / MaaP over IP data</td>
      <td>Enable Messages Spam Protection + Block &amp; Report RBM bot</td>
      <td>None; or toggle RCS off to use pure SMS/Signal</td>
    </tr>
    <tr>
      <td><strong>Bulk DLT Promotional SMS</strong></td>
      <td>Cellular SMSC (<code>VM-</code>, <code>AD-</code> headers)</td>
      <td>SMS <code>START 0</code> to <code>1909</code> + report via TRAI DND 3.0 app</td>
      <td>Blocks promo texts while keeping transactional/OTP SMS</td>
    </tr>
  </tbody>
</table>""",
    },
    {
        "id": 545,
        "slug": "how-to-enable-android-lockdown-mode-disable-biometrics-travel-border",
        "title": "How to Enable Lockdown Mode on Android and iPhone Before Travel or Borders (2026)",
        "metaTitle": "Enable Lockdown Mode on Android & iPhone Before Travel (2026)",
        "metaDescription": "Disable fingerprint, face unlock, and lock-screen previews before border travel. Enable Android Lockdown Mode, iPhone biometric lock, and BFU state.",
        "metaKeywords": "enable android lockdown mode, disable biometrics border travel, android lockdown power menu samsung pixel, iphone disable face id quickly, bfu vs afu encryption android, apple lockdown mode travel",
        "excerpt": "Biometric unlock makes daily life convenient, yet fingerprints and face scans offer weaker legal and physical protection than a strong alphanumeric password during border inspections, protests, or theft-prone transit. Both Android and iPhone include instant emergency shortcuts that kill fingerprint and face unlock, hide lock-screen notifications, and disable Smart Lock until your primary PIN or passphrase is entered. Learn how to enable the Lockdown button on Pixel, Samsung One UI, OnePlus, and Xiaomi, trigger iOS's two-second biometric lock alongside Apple Lockdown Mode, and understand why a full reboot (Before First Unlock) remains the strongest cryptographic barrier.",
        "description": "Biometric unlock makes daily life convenient, yet fingerprints and face scans offer weaker legal and physical protection than a strong alphanumeric password during border inspections, protests, or theft-prone transit. Both Android and iPhone include instant emergency shortcuts that kill fingerprint and face unlock, hide lock-screen notifications, and disable Smart Lock until your primary PIN or passphrase is entered. Learn how to enable the Lockdown button on Pixel, Samsung One UI, OnePlus, and Xiaomi, trigger iOS's two-second biometric lock alongside Apple Lockdown Mode, and understand why a full reboot (Before First Unlock) remains the strongest cryptographic barrier.",
        "publishedAt": "2026-12-07T06:00:00.000Z",
        "updatedAt": "2026-12-07T06:00:00.000Z",
        "category": {"name": "How-To", "slug": "how-to"},
        "tags": ["Android Security", "Lockdown Mode", "iPhone", "Travel Privacy", "Biometrics"],
        "author": {"name": "Aditya Yogi", "slug": "aditya-yogi"},
        "altImage": "Security state comparison showing Android Lockdown Mode, iPhone biometric lockout, and full reboot Before First Unlock encryption",
        "faq": [
            {
                "title": "What does Android Lockdown Mode actually turn off when activated?",
                "description": "Tapping Lockdown from the Android power menu immediately locks the screen, disables fingerprint and face unlock, suspends Extend Unlock (Smart Lock) trusted places or watches, and hides all lock-screen notification content. The phone stays in that state until you enter your primary PIN, pattern, or alphanumeric password once."
            },
            {
                "title": "Is Android Lockdown Mode the same as powering off my phone completely?",
                "description": "No. Android Lockdown disables biometrics and notifications while keeping the phone booted in After First Unlock (AFU) state so calls still ring and background encryption keys remain cached in RAM. Powering off completely puts the device into Before First Unlock (BFU) state, locking Credential Encrypted user storage cleanly until boot."
            },
            {
                "title": "How do I disable Face ID or Touch ID instantly on an iPhone without turning it off?",
                "description": "Press and hold the Side button and either Volume button simultaneously for 2 seconds until the Slide to Power Off screen appears, then tap Cancel (or lock the screen). iOS immediately disables Face ID and Touch ID and requires your passcode for the next unlock."
            },
            {
                "title": "What is the difference between iPhone biometric lock and Apple's Lockdown Mode?",
                "description": "The Side + Volume button hold simply blocks Face ID temporarily until your passcode is entered. Apple's Settings > Privacy & Security > Lockdown Mode is an extreme anti-spyware hardening profile that blocks wired USB data connections when locked, link previews, unknown FaceTime calls, and risky Safari JIT execution across reboots."
            }
        ],
        "svg_badge": "TRAVEL OPSEC GUIDE",
        "svg_title_1": "Lockdown Mode Before Travel",
        "svg_title_2": "Kill Biometrics Instantly",
        "svg_sub_1": "Disable fingerprint, Face Unlock, and lock-screen previews on Android",
        "svg_sub_2": "and iPhone in two seconds—and master AFU vs BFU encryption.",
        "svg_cards": [
            {
                "title": "Android Lockdown",
                "sub": "One-tap power menu",
                "b1": "Enable Show lockdown",
                "b2": "Kills fingerprint & face",
                "b3": "Hides lock notifications",
            },
            {
                "title": "iPhone Lockouts",
                "sub": "Biometrics & spyware",
                "b1": "Hold Side + Vol 2 sec",
                "b2": "Block USB when locked",
                "b3": "Optional Lockdown Mode",
            },
            {
                "title": "Full BFU Reboot",
                "sub": "Maximum key lock",
                "b1": "Power off before border",
                "b2": "Locks CE storage keys",
                "b3": "Use 10+ char password",
            },
        ],
        "diagram_title": "Biometric Kill & Encryption States Before Border Transit",
        "diagram_subtitle": "Compare instant Lockdown shortcuts against a full power-off Before First Unlock (BFU) state",
        "diagram_steps": [
            {
                "title": "Pre-Trip Hardening",
                "line1": "Set 10+ char passphrase",
                "line2": "and hide lock-screen text",
                "metric": "Prerequisite: Strong Auth",
            },
            {
                "title": "Trigger Lockdown",
                "line1": "Android Power Lockdown or",
                "line2": "iOS Side + Vol 2-sec hold",
                "metric": "Speed: Under 2 Seconds",
            },
            {
                "title": "USB & Spyware Lock",
                "line1": "Disable USB debugging &",
                "line2": "locked USB accessories",
                "metric": "Blocks: Forensic Boxes",
            },
            {
                "title": "Full BFU Power Off",
                "line1": "Shut down completely to",
                "line2": "purge RAM decryption keys",
                "metric": "State: Maximum BFU Lock",
            },
        ],
        "diagram_takeaway": "Use Lockdown to kill biometrics immediately; power off completely (BFU) before border handoffs.",
        "html": """<p>Fingerprint scanners and facial recognition speed up everyday unlocking, but they introduce serious security and legal vulnerabilities during international border checks, crowded transit, or unexpected police stops. Unlike a memorized password, an unlocked biometric prompt can be triggered while you are asleep, distracted, or compelled physically. Fortunately, both Android and iPhone include a two-second emergency mechanism—<strong>Lockdown Mode</strong> on Android and the <strong>Power + Volume</strong> biometric kill on iOS—that instantly disables fingerprint and face unlock, suppresses lock-screen notifications, and forces your primary PIN or alphanumeric password. Here is how to configure both systems cleanly before traveling.</p>

<figure class="my-6"><img src="/posts/how-to-enable-android-lockdown-mode-disable-biometrics-travel-border-diagram.svg" alt="Security state comparison showing Android Lockdown Mode, iPhone biometric lockout, and full reboot Before First Unlock encryption" width="1200" height="460" /><figcaption>Operational security progression from everyday biometric convenience to instant Lockdown and full Before First Unlock (BFU) power-off.</figcaption></figure>

<h2>Why Disabling Biometrics Matters Before Travel</h2>
<p>When you turn on Android <strong>Lockdown</strong> (or trigger iOS's passcode lock), the operating system revokes biometric key release inside your hardware security module—Titan M2 on Pixel, Knox Vault on Samsung, or Apple's Secure Enclave. For a deeper look at how those chips isolate keys, read our guide on <a href="/tech/hardware-security-modules-titan-m2-knox-vault-tee">smartphone hardware security modules</a>.</p>
<p>Just as important, Lockdown suspends convenience features such as <strong>Extend Unlock</strong> (Smart Lock with Bluetooth watches or trusted locations) and hides sensitive SMS/OTP previews on the lock screen so nobody holding your phone can read 2FA codes without unlocking it first. For broader theft defense while traveling, combine Lockdown with our <a href="/how-to/how-to-enable-android-anti-theft-protection-2025-step-by-step-guide">Android anti-theft protection checklist</a>.</p>

<h2>Step 1: Enable and Trigger Lockdown Mode on Android (Pixel, Samsung, Nothing, OnePlus)</h2>
<p>Android hides the Lockdown button from the power menu by default so users do not disable biometrics accidentally. You must turn on the toggle once in Settings before an emergency happens.</p>

<h3>Google Pixel, Nothing OS &amp; Stock Android 14–16</h3>
<ol>
  <li>Open <strong>Settings &gt; Display &amp; touch &gt; Lock screen</strong> (on older Android builds: <strong>Settings &gt; Security &amp; privacy &gt; Device unlock &gt; Screen lock gear icon</strong>).</li>
  <li>Toggle <strong>Show lockdown option</strong> to <strong>ON</strong>.</li>
  <li>If your power button currently launches Google Gemini instead of the power menu, press <strong>Power + Volume Up</strong> together—or fix the mapping with our <a href="/how-to/how-to-turn-off-google-assistant-gemini-power-button-hijack">guide to restoring the classic power menu</a>.</li>
  <li>Tap <strong>Lockdown</strong>. Your screen immediately turns black and demands your PIN or password before biometrics work again.</li>
</ol>

<h3>Samsung Galaxy (One UI 6 &amp; One UI 7)</h3>
<ol>
  <li>Open <strong>Settings &gt; Lock screen and AOD &gt; Secure lock settings</strong>.</li>
  <li>Enter your current PIN or password to access the menu.</li>
  <li>Toggle <strong>Show Lockdown option</strong> to <strong>ON</strong>.</li>
  <li>Next time you hold <strong>Side button + Volume Down</strong> (or your mapped Power menu), tap <strong>Lockdown mode</strong> at the bottom.</li>
</ol>

<h3>OnePlus (OxygenOS), Xiaomi (HyperOS) &amp; Motorola</h3>
<ul>
  <li><strong>OnePlus / OPPO / Realme:</strong> Open <strong>Settings &gt; Security &amp; privacy &gt; Device unlock &gt; Screen lock</strong> (tap the gear icon) and enable <strong>Show lockdown option</strong>. If missing on older ColorOS builds, disable Smart Lock and use a quick reboot or <strong>Emergency</strong> screen exit after power hold.</li>
  <li><strong>Motorola:</strong> Open <strong>Settings &gt; Display &gt; Lock screen</strong> and enable <strong>Show lockdown option</strong>, then press <strong>Power + Volume Up</strong> to trigger it.</li>
  <li><strong>Xiaomi HyperOS / MIUI:</strong> Some regional HyperOS builds omit the power-menu Lockdown toggle. On those devices, enforce instant biometric lock by setting a short timeout or pressing and holding Power to <strong>Power off</strong> before high-risk checkpoints, and turn off <em>Unlock with Bluetooth device</em> under <strong>Passwords &amp; security</strong>.</li>
</ul>
<p>Under Android's Keystore architecture, Class 3 (<code>BIOMETRIC_STRONG</code>) fingerprint sensors and Class 1 (<code>BIOMETRIC_WEAK</code>) 2D face cameras are both suspended equally once Lockdown fires—even apps requiring biometric prompt authentication inside banking portals fall back to your primary device credential. On Android 15+, you can also isolate sensitive banking, work, or travel apps inside an encrypted secondary container using our <a href="/how-to/how-to-move-apps-to-private-space-android-15-hide-banking-apps">Android 15 Private Space setup guide</a> so those apps vanish completely from your main launcher when locked.</p>

<h2>Step 2: Instant Biometric Kill vs Apple Lockdown Mode on iPhone</h2>
<p>Apple uses two completely different features that travelers often confuse: a quick two-second shortcut to kill Face ID/Touch ID, and a deep system hardening profile literally named <strong>Lockdown Mode</strong>.</p>
<ul>
  <li><strong>Instant Biometric Lock (2-second shortcut):</strong> Press and hold the <strong>Side button + either Volume button</strong> for 2 seconds until the <em>Slide to Power Off</em> / <em>Emergency SOS</em> screen appears, then tap <strong>Cancel</strong> (or let the screen go dark). Face ID and Touch ID are instantly disabled until you type your passcode. (Alternatively, pressing the Side button 5 times rapidly works if <em>Call with 5 Button Presses</em> is enabled—cancel before the countdown dials emergency services.)</li>
  <li><strong>Lock USB Data Ports on iPhone:</strong> Go to <strong>Settings &gt; Face ID &amp; Passcode</strong>, scroll down to <em>Allow Access When Locked</em>, and turn <strong>Accessories</strong> <strong>OFF</strong>. This blocks USB data accessories (including forensic extraction boxes) if the phone has been locked for more than an hour—or immediately after a biometric kill.</li>
  <li><strong>Apple Lockdown Mode (High-Risk Anti-Spyware Profile):</strong> Open <strong>Settings &gt; Privacy &amp; Security &gt; Lockdown Mode &gt; Turn On Lockdown Mode</strong> and restart. Use this if you are a journalist, activist, or executive traveling through high-risk jurisdictions: it disables wired USB connections while locked, blocks message link previews, restricts unknown FaceTime calls, and hardens Safari against zero-click exploits.</li>
</ul>

<h2>Step 3: Understand AFU vs BFU (Why Powering Off Beats Lockdown at Borders)</h2>
<p>Even security-conscious travelers often miss a critical cryptographic distinction between <strong>After First Unlock (AFU)</strong> and <strong>Before First Unlock (BFU)</strong>:</p>
<ul>
  <li><strong>After First Unlock (AFU — Android Lockdown &amp; iOS Side+Vol Hold):</strong> Your phone has already been unlocked once since booting. That means Credential Encrypted (CE) storage keys remain in RAM so background apps, WhatsApp, and phone calls continue working. Lockdown blocks biometric convenience and UI access, which defeats casual snoops and non-consensual thumb-pressing, but leaves keys resident in memory.</li>
  <li><strong>Before First Unlock (BFU — Complete Power Off):</strong> When you power your phone completely OFF (and leave it off until cleared through customs or transit), RAM clears and your full-disk file-based encryption keys remain sealed on storage until your primary password is typed after reboot.</li>
</ul>
<div class="callout"><strong>Practical border rule:</strong> Use <strong>Lockdown Mode</strong> whenever you step away from your phone in an airport lounge, hotel, or traffic stop. If you expect a formal device inspection or are crossing a sensitive border, switch from a weak 4-digit PIN to a <strong>10+ character alphanumeric passphrase</strong> and power the phone completely <strong>OFF</strong> 10 minutes before arrival so it sits in BFU state.</div>

<h2>Step 4: Five-Minute Pre-Travel Device Hardening Checklist</h2>
<p>Before boarding an international flight or entering high-risk transit, pair Lockdown with these four fast settings so your locked phone cannot leak data over notifications or USB ports:</p>
<ol>
  <li><strong>Hide Lock-Screen Notification Content:</strong> On Android, go to <strong>Settings &gt; Notifications &gt; Notifications on lock screen</strong> and select <strong>Show sensitive content only when unlocked</strong> (or <em>Don't show any notifications</em>). On iPhone, set <strong>Settings &gt; Notifications &gt; Show Previews &gt; When Unlocked</strong>.</li>
  <li><strong>Turn Off USB Debugging &amp; Set Default USB to Charging Only:</strong> If you ever enabled Developer Options for ADB, open <strong>Settings &gt; System &gt; Developer options</strong> and turn <strong>USB debugging</strong> OFF, plus set <strong>Default USB configuration</strong> to <strong>No data transfer</strong>. For public airport outlets, carry your own wall brick or read our <a href="/how-to/how-to-protect-phone-from-juice-jacking-public-usb-charging-stations">juice-jacking protection guide</a>.</li>
  <li><strong>Verify Find Hub / Find My &amp; Theft Detection Lock:</strong> Confirm Android's <strong>Theft Detection Lock</strong> and <strong>Offline Device Lock</strong> are active, or Apple's <strong>Stolen Device Protection</strong> is enabled with <em>Always</em> delay away from familiar locations.</li>
  <li><strong>Disable Weak 2D Face Unlock:</strong> On Android phones without 3D infrared depth sensors (most non-Pixel/non-Honor models), 2D camera Face Unlock can sometimes be fooled and offers zero hardware cryptographic security—remove Face Unlock before traveling and rely solely on fingerprint + strong passphrase.</li>
  <li><strong>Quarantine Cross-Border Cloud &amp; Messaging Exposure:</strong> Before sensitive international checkpoints, back up local photos to an encrypted home NAS or drive, sign out of secondary social/email accounts you do not need during transit, and verify that <strong>Auto-blocker</strong> (Samsung) or <strong>Advanced Protection</strong> (Google) is active against malicious sideloading or rogue USB cables.</li>
</ol>

<h2>Why Automatic Idle Timeouts and Lock-Screen Quick Settings Matter</h2>
<p>Even if you forget to tap Lockdown manually, both operating systems enforce hard inactivity timers in hardware:</p>
<ul>
  <li><strong>Android 72-Hour / 24-Hour Rule:</strong> Android locks out Class 3 strong biometrics after 72 hours of idle time (and Class 1 weak face unlock after as little as 4 to 24 hours without primary credential entry).</li>
  <li><strong>Apple 48-Hour / 5-Failed-Attempt Rule:</strong> iOS disables Face ID and Touch ID if the iPhone has not been unlocked for 48 hours, has not had its passcode entered in 6.5 days (156 hours) with no biometric unlock in 4 hours, or suffers 5 consecutive failed biometric scans.</li>
  <li><strong>Block Lock-Screen Quick Settings &amp; Control Center:</strong> On Samsung One UI (<strong>Secure lock settings &gt; Lock network and security</strong>) and iPhone (<strong>Settings &gt; Face ID &amp; Passcode &gt; Control Center OFF</strong>), prevent anyone from toggling Airplane Mode or disabling mobile data from the lock screen while Lockdown is active—otherwise remote Find My or Wipe commands cannot reach the phone.</li>
</ul>
<p>Still, never wait for an idle timeout when facing immediate scrutiny—triggering Android Lockdown or the iOS two-second Side + Volume hold takes less effort than putting your phone in your pocket and guarantees immediate passcode enforcement.</p>

<h2>Comparison Table: Travel Lock States on Android &amp; iPhone</h2>
<table>
  <thead>
    <tr>
      <th>Security Action</th>
      <th>Disables Biometrics?</th>
      <th>Encryption State</th>
      <th>Blocks USB Data / Spyware?</th>
      <th>Best Real-World Scenario</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Android Power-Menu Lockdown</strong></td>
      <td>Yes (Fingerprint, Face, Smart Lock)</td>
      <td>AFU (Keys remain in RAM for calls)</td>
      <td>Hides lock notifications; USB stays per setting</td>
      <td>Traffic stops, sleeping in transit, leaving phone unattended</td>
    </tr>
    <tr>
      <td><strong>iPhone Side + Volume (2s)</strong></td>
      <td>Yes (Face ID / Touch ID)</td>
      <td>AFU (Keys remain in RAM)</td>
      <td>Triggers USB Restricted Mode if Accessories OFF</td>
      <td>Instant 2-second biometric kill without losing calls</td>
    </tr>
    <tr>
      <td><strong>Apple iOS Lockdown Mode</strong></td>
      <td>No (Pair with Side + Vol or reboot)</td>
      <td>AFU or BFU (Persists across reboots)</td>
      <td>Yes—blocks locked USB data, link previews &amp; JIT</td>
      <td>Journalists, activists, high-risk spyware regions</td>
    </tr>
    <tr>
      <td><strong>Complete Power Off (Shutdown)</strong></td>
      <td>Yes (Requires passcode on boot)</td>
      <td>BFU (User CE storage sealed)</td>
      <td>Yes—device offline &amp; RAM wiped</td>
      <td>Sensitive border crossings and overnight seizure defense</td>
    </tr>
  </tbody>
</table>""",
    },
    {
        "id": 546,
        "slug": "how-to-fix-android-rcs-stuck-setting-up-verifying-number",
        "title": "How to Fix Google Messages RCS Stuck on Setting Up or Verifying Number (2026)",
        "metaTitle": "Fix Google Messages RCS Stuck Setting Up or Verifying Number (2026)",
        "metaDescription": "Google Messages RCS stuck on Setting up or Trying to verify your phone number? Fix Carrier Services cache, Google auto-verification, and Dual-SIM clashes.",
        "metaKeywords": "rcs stuck setting up google messages, trying to verify your phone number rcs fix, google messages rcs not connecting, clear carrier services cache rcs, dual sim rcs verification failed, google account phone auto verification, disable chat rcs deregister",
        "excerpt": "Google Messages RCS chats getting stuck indefinitely on Setting up or Trying to verify your phone number happens when the silent MSISDN handshake between your SIM card, Carrier Services, and Google Jibe breaks down. Common culprits include Dual-SIM default SMS mismatches, disabled Google Account phone number auto-verification, expired prepaid SMS validity blocking silent verification pings, VPNs masking carrier IP enrichment, eSIM ICCID swaps, and hitting Jibe's 24-to-72-hour cooldown after repeated toggles. Follow this exact sequence to clear Carrier Services safely, align SIM and Google verification flags, inspect RCS debug states, and restore Connected status cleanly.",
        "description": "Google Messages RCS chats getting stuck indefinitely on Setting up or Trying to verify your phone number happens when the silent MSISDN handshake between your SIM card, Carrier Services, and Google Jibe breaks down. Common culprits include Dual-SIM default SMS mismatches, disabled Google Account phone number auto-verification, expired prepaid SMS validity blocking silent verification pings, VPNs masking carrier IP enrichment, eSIM ICCID swaps, and hitting Jibe's 24-to-72-hour cooldown after repeated toggles. Follow this exact sequence to clear Carrier Services safely, align SIM and Google verification flags, inspect RCS debug states, and restore Connected status cleanly.",
        "publishedAt": "2026-12-07T05:50:00.000Z",
        "updatedAt": "2026-12-07T05:50:00.000Z",
        "category": {"name": "How-To", "slug": "how-to"},
        "tags": ["Google Messages", "RCS", "Android", "Carrier Services", "Dual SIM"],
        "author": {"name": "Aditya Yogi", "slug": "aditya-yogi"},
        "altImage": "Google Messages RCS verification pipeline showing Dual-SIM SMS alignment, Carrier Services reset, Google auto-verification, and Jibe status Connected",
        "faq": [
            {
                "title": "Will clearing storage on Carrier Services or Google Messages delete my SMS chats?",
                "description": "Clearing storage on Carrier Services is completely safe and deletes zero messages. Clearing cache on Google Messages is also completely safe. Avoid clearing Google Messages app storage unless necessary—even though standard SMS/MMS live in Android's TelephonyProvider system database, clearing Messages storage resets app preferences and temporary RCS draft states."
            },
            {
                "title": "Why does RCS fail to verify after I ported my number or swapped to an eSIM?",
                "description": "When you port your number (MNP) or move to a new phone without turning RCS off on the old device, Google Jibe's server keeps your old device token cached or fails carrier IP header enrichment. Deregistering your number at Google's official Disable RCS Chat portal and refreshing Google Account phone auto-verification resolves the stale binding."
            },
            {
                "title": "How long should I wait if I toggled RCS off and on too many times?",
                "description": "Google Jibe enforces an anti-abuse rate limit after roughly 5 to 10 verification attempts within a short window, locking your status on Trying to verify your phone number for 24 to 72 hours (occasionally up to 8 days). Leave RCS turned OFF for a full 24 to 48 hours before retrying once cleanly."
            },
            {
                "title": "Why does RCS verify on SIM 2 instead of my primary SIM 1?",
                "description": "On Dual-SIM Android phones, older Google Messages builds only supported RCS on whichever SIM handled default mobile data or default SMS, and even modern Dual-SIM RCS builds require both SIMs to have active outgoing SMS capability. Temporarily disabling SIM 2 during initial verification locks your primary SIM 1 cleanly."
            }
        ],
        "svg_badge": "RCS VERIFICATION FIX",
        "svg_title_1": "RCS Stuck on Setting Up",
        "svg_title_2": "Verify Your Number Cleanly",
        "svg_sub_1": "Fix Google Messages 'Trying to verify your phone number' loops via",
        "svg_sub_2": "Carrier Services reset, Google auto-verification, and Dual-SIM alignment.",
        "svg_cards": [
            {
                "title": "1. SIM & Data Sync",
                "sub": "Align Dual-SIM path",
                "b1": "Match Data & SMS SIM",
                "b2": "Pause VPN / Private DNS",
                "b3": "Verify outgoing SMS pack",
            },
            {
                "title": "2. Google Verify",
                "sub": "Repair MSISDN token",
                "b1": "Check Google Phone Verify",
                "b2": "Clear Carrier Services",
                "b3": "Use Airplane Mode reset",
            },
            {
                "title": "3. Jibe Unstick",
                "sub": "Clear stale bindings",
                "b1": "Deregister old RCS token",
                "b2": "Respect 24h rate limit",
                "b3": "Reach Status: Connected",
            },
        ],
        "diagram_title": "Google Messages RCS Number Verification & Recovery Pipeline",
        "diagram_subtitle": "RCS requires cellular MSISDN identity proof plus an unblocked IP connection to Google Jibe",
        "diagram_steps": [
            {
                "title": "SIM & IP Alignment",
                "line1": "Set matching Data/SMS SIM",
                "line2": "and pause VPN or AdGuard",
                "metric": "Layer: Cellular + IP",
            },
            {
                "title": "Google Phone Auth",
                "line1": "Enable auto-verification",
                "line2": "in Google Account settings",
                "metric": "Path: Personal Info",
            },
            {
                "title": "Carrier Services",
                "line1": "Airplane ON, wipe Carrier",
                "line2": "Services storage & cache",
                "metric": "App: Carrier Services",
            },
            {
                "title": "Clean Re-Trigger",
                "line1": "Enter +CC number once or",
                "line2": "wait out 24h Jibe limit",
                "metric": "Status: Connected",
            },
        ],
        "diagram_takeaway": "Avoid spamming the RCS toggle; align Data/SMS SIMs, wipe Carrier Services offline, verify once.",
        "html": """<p>Seeing <strong>Status: Setting up...</strong> or <strong>Trying to verify your phone number</strong> spin endlessly inside Google Messages happens when the silent identity handshake between your SIM card, Android's <strong>Carrier Services</strong>, and Google's Jibe RCS servers fails to match your MSISDN. Because RCS operates over IP data while proving ownership of a cellular phone number, a single mismatch—like Dual-SIM mobile data assigned to SIM 2, a paused outgoing SMS balance, an active VPN masking your carrier IP, or a stale Google Account auto-verification token—stalls activation for weeks. Follow this exact sequence to break the loop and reach <strong>Status: Connected</strong>.</p>

<figure class="my-6"><img src="/posts/how-to-fix-android-rcs-stuck-setting-up-verifying-number-diagram.svg" alt="Google Messages RCS verification pipeline showing Dual-SIM SMS alignment, Carrier Services reset, Google auto-verification, and Jibe status Connected" width="1200" height="460" /><figcaption>Exact verification sequence required for Google Messages and Carrier Services to confirm your SIM number with Jibe.</figcaption></figure>

<h2>How Google Messages Verifies Your Number (and Why It Stalls)</h2>
<p>Unlike WhatsApp, which asks you to type a 6-digit SMS code manually, Google Messages prefers silent verification using two mechanisms described in our <a href="/tech/rcs-messaging-mls-encryption-architecture-vs-sms-imessage">RCS Universal Profile architecture guide</a>:</p>
<ol>
  <li><strong>Carrier IP Header Enrichment:</strong> Your phone connects over cellular mobile data (not Wi-Fi) so the mobile operator's gateway attests your active MSISDN.</li>
  <li><strong>Silent Binary SMS / Google Auto-Verification:</strong> If header enrichment is unavailable, Google triggers a background SMS check or reads your verified SIM token via Google Play Services.</li>
</ol>
<p>If your carrier data fails to route packets cleanly (see our <a href="/how-to/how-to-fix-android-mobile-data-not-working-5g-connected-no-internet">5G connected with no internet fix</a>) or your prepaid SIM cannot send an international/short-code verification SMS, RCS loops indefinitely.</p>

<h2>Step 1: Fix Dual-SIM Clashes, Outgoing SMS Balance, and VPNs</h2>
<p>On Dual-SIM phones (especially DSDS devices common across India and Europe—see our <a href="/tech/dsda-dual-sim-dual-active-vs-dsds-transceiver-architecture">DSDA vs DSDS radio architecture explainer</a>), conflicting SIM defaults are the top cause of verification stalls.</p>
<ul>
  <li><strong>Align Mobile Data and SMS SIMs:</strong> Go to <strong>Settings &gt; Network &amp; internet &gt; SIMs</strong> (Samsung: <strong>SIM manager</strong>) and temporarily assign <strong>Mobile data</strong>, <strong>Calls</strong>, and <strong>SMS</strong> to the exact same primary SIM you want to verify. If problems persist, temporarily toggle the second SIM <strong>OFF</strong> until RCS connects.</li>
  <li><strong>Turn Off Wi-Fi and VPNs Briefly:</strong> Switch Wi-Fi <strong>OFF</strong> so verification runs over pure cellular data, and pause WireGuard, AdGuard, RethinkDNS, or any Private DNS firewall that obscures your carrier IP address during the initial handshake.</li>
  <li><strong>Confirm Outgoing SMS Ability:</strong> On Indian prepaid plans (Airtel, Vi, BSNL, Jio), an expired base pack or zero main balance for standard SMS blocks silent verification pings. Send one regular SMS to a friend to confirm SMS sending works.</li>
</ul>

<h2>Step 2: Reset Google Account Phone Number Auto-Verification</h2>
<p>Android relies heavily on Google Play Services' account-level SIM verification flag. When you swap phones, port a number (MNP), or switch from physical SIM to eSIM, that token frequently stays stuck on your old SIM ICCID.</p>
<ol>
  <li>Open phone <strong>Settings &gt; Google &gt; All services &gt; Mobile data &amp; messaging &gt; Phone number verification</strong> (on some Android builds: <strong>Settings &gt; Google &gt; Manage your Google Account &gt; Personal info &gt; Phone</strong>).</li>
  <li>Tap <strong>Manage auto-verification status</strong> (or check the SIM list shown).</li>
  <li>Ensure the active SIM toggle is turned <strong>ON</strong>. If it was already ON while RCS failed, toggle it <strong>OFF</strong>, wait 10 seconds, and toggle it back <strong>ON</strong> so Google Play Services discards the stale ICCID mapping.</li>
  <li>Verify your full phone number includes the correct international country code (e.g., <code>+91</code> for India, <code>+1</code> for the US) inside your Google Account Personal Info section.</li>
</ol>

<h2>Step 3: The Airplane Mode + Carrier Services Reset Sequence</h2>
<p>Simply clearing Google Messages cache alone often fails because <strong>Carrier Services</strong> (<code>com.google.android.ims</code>) holds the cached Jibe provisioning state. Run this exact order while offline:</p>
<ol>
  <li>Open <strong>Google Messages &gt; Profile icon &gt; Messages settings &gt; RCS chats</strong> and toggle <strong>Turn on RCS chats</strong> to <strong>OFF</strong>.</li>
  <li>Pull down Quick Settings and enable <strong>Airplane mode</strong> (and leave Wi-Fi off).</li>
  <li>Go to <strong>Settings &gt; Apps &gt; See all apps</strong>, tap the three-dot menu &gt; <strong>Show system</strong>, and open <strong>Carrier Services</strong> (if not installed on your model, install/update <em>Carrier Services</em> by Google LLC from the Play Store, or repeat the cache step for <em>Phone Services</em>).</li>
  <li>Tap <strong>Force stop</strong>, then open <strong>Storage &amp; cache</strong> and tap <strong>Clear storage</strong> (this deletes zero SMS messages).</li>
  <li>Go back to Apps, open <strong>Messages</strong>, tap <strong>Force stop</strong>, then <strong>Storage &amp; cache &gt; Clear cache</strong> (avoid clearing Messages storage unless strictly necessary; standard SMS live in system Telephony storage, while Clear cache safely flushes stuck RCS flags).</li>
  <li>Disable <strong>Airplane mode</strong>, wait 30 seconds for 4G/5G VoLTE registration (confirm VoLTE works via our <a href="/how-to/how-to-enable-volte-vowifi-fix-call-drops-android-apn">Android VoLTE/IMS guide</a>), open Google Messages, and toggle <strong>RCS chats</strong> back <strong>ON</strong>.</li>
  <li>If prompted with <em>Verify your number</em>, tap <strong>Verify now</strong> and enter your number with country code cleanly.</li>
</ol>

<div class="callout"><strong>Warning on Google's Jibe rate limit:</strong> Do <strong>not</strong> toggle RCS chats off and on repeatedly in frustration. After roughly 5–10 verification attempts in a short window, Google Jibe blacklists your number from verification tokens for <strong>24 to 72 hours</strong> (and occasionally up to a week). If you already toggled it many times today, turn RCS <strong>OFF</strong> and leave it completely untouched for 48 hours before retrying once.</div>

<h2>Step 4: Inspect Hidden RCS Provisioning Logs &amp; Play Services</h2>
<p>If RCS still lingers on <em>Setting up</em> after clearing Carrier Services, two deeper components can silently stall verification: outdated <strong>Google Play Services</strong> (which runs the Phone Number Verification API) and carrier-hosted IMS vs Jibe Cloud conflicts.</p>
<ul>
  <li><strong>Update Core System Packages:</strong> Open the Play Store and confirm <strong>Google Messages</strong>, <strong>Carrier Services</strong>, and <strong>Google Play Services</strong> are fully updated—beta builds of Messages occasionally fix carrier-specific provisioning bugs, though switching back to stable release is safer if you hit a regression.</li>
  <li><strong>Check Google Play Services Cache (Do Not Wipe Data):</strong> Go to <strong>Settings &gt; Apps &gt; Google Play Services &gt; Storage &amp; cache &gt; Clear cache</strong> only. Never tap <em>Clear all data</em> on Play Services unless troubleshooting broader account failure, as it resets Wallet cards and Wear OS pairings.</li>
  <li><strong>Inspect RCS Debug State Inside Messages:</strong> In Google Messages, open the search bar and type <code>*xyzzy*</code> (with asterisks) and press search—on most builds this unlocks the hidden <strong>Debug</strong> menu under your profile avatar &gt; <strong>Debug &gt; RCS &gt; Report RCS Connection State</strong>. Look for explicit error reasons such as <code>HTTP 403</code> (rate limited), <code>INVALID_MSISDN</code> (wrong SIM number read from EF_MSISDN), or <code>CONFIG_NOT_AVAILABLE</code> (carrier IMS mismatch).</li>
  <li><strong>Fix Blank SIM Number (EF_MSISDN) Reads:</strong> Some replacement SIMs and freshly ported MNP numbers ship with an empty <code>My phone number</code> field in <strong>Settings &gt; About phone &gt; SIM status</strong>. If your phone shows <em>Unknown</em> for your own number, manually entering your full international number (e.g., <code>+91XXXXXXXXXX</code>) when Google Messages prompts <em>Verify your number</em>—or asking your carrier to push an OTA SIM profile update—resolves the mismatch.</li>
  <li><strong>Check Carrier IMS vs Google Jibe Backend:</strong> Scroll to the bottom of <strong>Messages settings &gt; RCS chats</strong> and read the fine-print footer. If it says <em>RCS chats are provided by your carrier</em> instead of <em>provided by Google (Jibe Mobile)</em>, your operator runs its own IMS RCS core (common on select Jio/Verizon/AT&amp;T deployments). During carrier IMS maintenance, toggling Airplane Mode or confirming VoLTE provisioning matters more than clearing Google account tokens—and if your carrier supports both, updating Google Messages to the latest Play Store release typically migrates provisioning onto Google Jibe automatically.</li>
</ul>

<h2>Clean Verification Checklist Before Retrying After a Cooldown</h2>
<p>Before you flip RCS back ON after waiting out a 24-to-48-hour rate-limit window, verify all five conditions in order so your single retry succeeds cleanly: (1) primary SIM assigned to both Mobile Data and SMS with SIM 2 temporarily off, (2) Wi-Fi and VPN/Private DNS paused, (3) active outgoing SMS validity confirmed, (4) Google Account Phone Auto-Verification toggled ON with country code, and (5) Carrier Services updated and cleared offline.</p>

<h2>Step 5: Deregister Your Number From an Old Phone &amp; Resolve MNP Delays</h2>
<p>If you upgraded to a new Android phone—or moved from Android to iPhone and back—without turning off RCS on the old handset, Google Jibe may continue routing RCS tokens to the retired device ID. Similarly, after completing <strong>Mobile Number Portability (MNP)</strong> from Airtel to Jio or T-Mobile to Verizon, carrier routing tables take up to 24–48 hours before Jibe stops hitting your previous operator's IMS endpoint.</p>
<ol>
  <li>If you still have the old phone, connect it to Wi-Fi, open <strong>Google Messages &gt; Messages settings &gt; RCS chats</strong>, and turn it <strong>OFF</strong>.</li>
  <li>If the old phone is wiped or gone, visit Google's official self-service tool at <strong>messages.google.com/disable-chat</strong> in any browser.</li>
  <li>Scroll to <em>Without your previous device</em>, enter your phone number with country code, request the 6-digit SMS confirmation code, and submit to unlink old Jibe keys immediately.</li>
  <li>Wait 15 minutes (or 24 hours if you just completed an MNP carrier port), then toggle RCS chats ON inside your new phone over mobile data.</li>
  <li><strong>Samsung Messages Users:</strong> If you previously used Samsung Messages RCS before switching to Google Messages on a Galaxy phone, open Samsung Messages once, disable <em>Chat settings</em> inside its settings menu, and reboot so both apps stop fighting over the same carrier IMS registration token.</li>
</ol>
<p>Once verified and showing <strong>Status: Connected</strong>, you may still encounter unsolicited commercial RCS promotional cards on Indian networks—pair your clean setup with our <a href="/how-to/how-to-stop-rcs-spam-promotional-flash-sms-messages-android-india">guide to blocking RCS business spam on Android</a> to keep verified ad bots out of your inbox.</p>

<h2>Diagnostic Table: RCS Stuck States and Recovery Actions</h2>
<table>
  <thead>
    <tr>
      <th>RCS Status Shown</th>
      <th>Primary Root Cause</th>
      <th>Exact Action to Take</th>
      <th>Typical Fix Time</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Setting up...</strong> indefinitely</td>
      <td>Carrier Services cache stuck or VPN/Wi-Fi blocking IP enrichment</td>
      <td>Airplane Mode + Clear Carrier Services storage + verify over mobile data</td>
      <td>1–5 minutes</td>
    </tr>
    <tr>
      <td><strong>Trying to verify your phone number</strong> (days)</td>
      <td>Google Jibe rate-limit cooldown after repeated toggles</td>
      <td>Turn RCS OFF, wait 24–72 hours untouched, toggle ON once</td>
      <td>24–72 hours</td>
    </tr>
    <tr>
      <td><strong>Verified wrong SIM or SIM 2</strong></td>
      <td>Dual-SIM default SMS/Data mismatch or missing SIM 1 SMS pack</td>
      <td>Disable SIM 2 temporarily, align Data &amp; SMS to SIM 1, re-verify</td>
      <td>2–10 minutes</td>
    </tr>
    <tr>
      <td><strong>Connected on old phone only</strong></td>
      <td>Old device token still registered on Google Jibe</td>
      <td>Deregister at <code>messages.google.com/disable-chat</code> via SMS OTP</td>
      <td>15–30 minutes</td>
    </tr>
    <tr>
      <td><strong>RCS chats aren't available</strong></td>
      <td>Outdated Messages/Play Services, unsupported device, or enterprise policy</td>
      <td>Update Google Messages &amp; Play Services; check Device Play Protect certification</td>
      <td>5–15 minutes</td>
    </tr>
  </tbody>
</table>""",
    },
]


if __name__ == "__main__":
    with open(os.path.join("scripts", "planned_routes_50.json"), encoding="utf-8") as fp:
        planned_routes = json.load(fp)
    check_svg_limits(posts)
    check_seo_and_word_counts(posts)
    save_batch(posts, planned_routes)
