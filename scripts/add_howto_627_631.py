import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rich_post_helper import save_batch, strip_tags, count_words

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(os.path.join(ROOT, "scripts", "planned_routes_60_howto_apps.json"), encoding="utf-8") as fp:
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
        raise AssertionError("SVG ERRORS:\n" + "\n".join(errs))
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
        links = re.findall(r'href="(/[^"#?]+)', p["html"])
        print(f"Pre-check #{pid}: desc={desc_w}w, excerpt={exc_w}w, first_p={first_p_w}w, total={total_w}w, metaTitle={len(p['metaTitle'])}c, metaDesc={len(p['metaDescription'])}c, links={len(links)}")
        if not (90 <= desc_w <= 115): errs.append(f"{pid} description words {desc_w} out of 90-115")
        if not (90 <= exc_w <= 115): errs.append(f"{pid} excerpt words {exc_w} out of 90-115")
        if not (90 <= first_p_w <= 120): errs.append(f"{pid} first <p> words {first_p_w} out of 90-120")
        if total_w < 1650: errs.append(f"{pid} total html words {total_w} < 1650")
        if not (4 <= len(links) <= 6): errs.append(f"{pid} links count {len(links)} out of 4-6")
    if errs:
        print("META/WORD ERRORS:\n" + "\n".join(errs))
    return errs


POSTS = [
    {
        "id": 627,
        "slug": "how-to-fix-grub-rescue-missing-bootloader-after-windows-update-dual-boot",
        "title": "How to Fix GRUB Rescue and Missing Bootloader After a Windows 11 Update (2026)",
        "metaTitle": "Fix GRUB Rescue & Missing Linux Bootloader After Windows Update",
        "metaDescription": "Booting straight to Windows or stuck at grub rescue> after a Win 11 update? Fix UEFI BootOrder via efibootmgr, bcdedit, chroot grub-install, and os-prober.",
        "metaKeywords": "fix grub rescue after windows update, windows 11 overwrote grub dual boot, bcdedit set bootmgr path grubx64.efi, efibootmgr bootorder ubuntu windows, chroot grub-install efi live usb, grub_disable_os_prober false, unknown filesystem grub rescue",
        "description": "Restore a missing GRUB bootloader or escape the grub rescue> prompt after a Windows 11 cumulative or feature update hijacks your dual-boot PC. Feature updates routinely rewrite UEFI NVRAM BootOrder entries to point straight at Windows Boot Manager or shift GPT partition indices, leaving Ubuntu, Linux Mint, or Fedora unreachable. This troubleshooting guide walks through instant Windows-side bcdedit recovery, live boot from the grub rescue> shell via insmod normal, UEFI NVRAM priority repair using efibootmgr, full live USB chroot reinstallation with grub-install and update-grub, and restoring Windows entries hidden by GRUB_DISABLE_OS_PROBER.",
        "excerpt": "When a Windows 11 update reboots your dual-boot laptop straight into Windows or drops you at a black grub rescue> prompt with error: unknown filesystem, your Linux root partition and files are almost always intact. What broke is either UEFI NVRAM BootOrder priority, the EFI System Partition pointer to shimx64.efi or grubx64.efi, or the partition number hardcoded inside GRUB's early prefix variable. Learn how to boot immediately from grub rescue>, fix NVRAM order via bcdedit or efibootmgr without a flash drive, or rebuild GRUB cleanly through a live USB chroot and os-prober.",
        "publishedAt": "2026-12-08T04:50:00.000Z",
        "updatedAt": "2026-12-08T04:50:00.000Z",
        "category": CATEGORY,
        "tags": ["Linux", "GRUB", "Dual Boot", "Windows 11", "UEFI"],
        "author": ADITYA,
        "altImage": "Four-stage GRUB recovery workflow showing Windows NVRAM hijacking diagnosis, grub rescue shell boot, efibootmgr priority restoration, and chroot grub-install",
        "svg_badge": "GRUB BOOTLOADER FIX",
        "svg_title_1": "Fix GRUB Rescue & Missing",
        "svg_title_2": "Bootloader After Win 11",
        "svg_sub_1": "Reclaim UEFI NVRAM BootOrder after Windows feature updates overwrite EFI,",
        "svg_sub_2": "boot past grub rescue>, and rebuild shimx64.efi cleanly via chroot.",
        "svg_cards": [
            {
                "title": "1. NVRAM Priority",
                "sub": "No Live USB Needed",
                "b1": "bcdedit {bootmgr} shimx64.efi",
                "b2": "Check efibootmgr -v BootOrder",
                "b3": "Verify Secure Boot shim path",
            },
            {
                "title": "2. Rescue Prompt",
                "sub": "grub rescue> Shell",
                "b1": "Locate (hd0,gptX) with ls",
                "b2": "Set prefix & root variables",
                "b3": "Load insmod normal to boot",
            },
            {
                "title": "3. Live Chroot",
                "sub": "Full EFI Rebuild",
                "b1": "Mount root, /boot/efi & /dev",
                "b2": "Run grub-install --efi-dir",
                "b3": "Enable os-prober & update",
            },
        ],
        "diagram_title": "Dual-Boot GRUB Recovery Pipeline After Windows 11 Updates",
        "diagram_subtitle": "How to restore Linux boot menus from Windows NVRAM hijacks, grub rescue>, or wiped EFI binaries",
        "diagram_steps": [
            {
                "title": "1. Diagnose Mode",
                "line1": "Direct Windows vs rescue>",
                "line2": "Check BIOS UEFI BootOrder",
                "metric": "Separates NVRAM vs Disk",
            },
            {
                "title": "2. Instant Pointer",
                "line1": "Run bcdedit {bootmgr} path",
                "line2": "Or insmod normal at rescue>",
                "metric": "Restores Boot in 60s",
            },
            {
                "title": "3. Live Chroot",
                "line1": "Bind /dev /proc /sys /run",
                "line2": "Mount ESP at /boot/efi",
                "metric": "Prepares Clean Reinstall",
            },
            {
                "title": "4. Rebuild GRUB",
                "line1": "Run grub-install & efibootmgr",
                "line2": "Enable os-prober + update",
                "metric": "Locks Dual-Boot Menu",
            },
        ],
        "diagram_takeaway": "Windows updates rarely erase Linux; 90% of failures are NVRAM resets or shifted GPT numbers.",
        "faq": [
            {
                "title": "Did the Windows 11 update delete my Ubuntu or Fedora files when GRUB disappeared?",
                "description": "Almost never. Windows updates only rewrite UEFI NVRAM variables (putting Windows Boot Manager first in BootOrder) or update files inside \\EFI\\Microsoft\\Boot\\ on the FAT32 EFI System Partition. Your Linux ext4 or Btrfs root and home partitions sit completely untouched on disk."
            },
            {
                "title": "Should bcdedit point to shimx64.efi or grubx64.efi on Secure Boot PCs?",
                "description": "If Secure Boot is enabled in UEFI firmware, always point to \\EFI\\ubuntu\\shimx64.efi (or \\EFI\\fedora\\shimx64.efi). Microsoft signs shimx64.efi, which then verifies GRUB using the distro certificate. Pointing directly to grubx64.efi with Secure Boot ON triggers a Security Violation block at startup."
            },
            {
                "title": "Why did update-grub remove Windows 11 from my GRUB menu after running chroot?",
                "description": "GRUB 2.06 and newer disable os-prober by default for security reasons. Add or uncomment GRUB_DISABLE_OS_PROBER=false in /etc/default/grub, make sure the EFI partition is mounted, and re-run sudo update-grub so GRUB detects Windows Boot Manager again."
            },
            {
                "title": "What causes error: unknown filesystem inside grub rescue> after resizing a partition?",
                "description": "Creating or shrinking a Windows recovery or NTFS partition shifts GPT partition indices (for example, Linux moves from gpt5 to gpt6). Because GRUB's Stage 1.5/core image looks for /boot/grub on the old partition number or UUID, it drops to grub rescue> until you boot via insmod normal and re-run grub-install."
            }
        ],
        "html": r"""
<p class="lead">Rebooting your dual-boot laptop after a routine Windows 11 Patch Tuesday or 24H2/25H2 feature update only to find the <strong>GRUB boot menu completely gone</strong>—or worse, staring at a black <code>grub rescue&gt;</code> prompt flashing <code>error: unknown filesystem</code>—is alarming, yet your Linux installation and personal files are almost certainly intact. Windows updates routinely rewrite UEFI NVRAM boot order entries, insert new Recovery partitions that shift GPT numbers, or reset the active EFI loader back to <code>bootmgfw.efi</code>. Follow this structured recovery workflow using <code>bcdedit</code>, <code>efibootmgr</code>, inline rescue commands, and live USB <code>chroot</code> to restore both operating systems safely.</p>

<h2>1. Why Windows 11 Updates Break GRUB (3 Distinct Failure Modes)</h2>
<p>Before running repair commands blindly, identify which of the three mechanisms broke your boot chain. On modern UEFI/GPT systems (which all Windows 11 PCs require alongside <a href="/how-to/how-to-enable-secure-boot-tpm-2-windows-11-convert-mbr-to-gpt-no-data-loss">TPM 2.0 and Secure Boot</a>), firmware reads a FAT32 EFI System Partition (ESP) plus NVRAM variables stored on the motherboard.</p>
<ul>
  <li><strong>Failure Mode A — NVRAM BootOrder Hijack (Most Common):</strong> Windows updates execute an internal <code>bcdboot</code> refresh that pushes <em>Windows Boot Manager</em> to position <code>0000</code> in UEFI NVRAM. Your <code>\EFI\ubuntu\</code> or <code>\EFI\fedora\</code> folder is still untouched on the ESP, but the motherboard skips GRUB entirely and boots straight into Windows.</li>
  <li><strong>Failure Mode B — Shifted GPT Partition Numbers (<code>grub rescue&gt;</code>):</strong> Major Windows feature upgrades often shrink NTFS slightly and insert or recreate a WinRE Recovery partition before or between existing partitions. When <code>/boot</code> shifts from <code>gpt5</code> to <code>gpt6</code>, GRUB's embedded prefix points to an NTFS or missing volume and halts at <code>grub rescue&gt;</code>.</li>
  <li><strong>Failure Mode C — Overwritten or Corrupted EFI Binaries / Dual-ESP Confusion:</strong> On laptops with two NVMe drives where Windows and Linux created separate EFI partitions, or on quirky Dell/HP/Lenovo firmware that resets the fallback path <code>\EFI\BOOT\BOOTX64.EFI</code>, GRUB's EFI executable may no longer be registered in firmware at all.</li>
</ul>

<h2>2. Fast Fix A: Restore GRUB Directly From Windows (No Live USB Needed)</h2>
<p>If your PC boots straight into Windows 11 and you want GRUB back in 60 seconds without hunting for a flash drive, first test your motherboard's one-time boot menu (<code>F12</code> on Dell/Lenovo, <code>F9</code> on HP, <code>F8</code> on ASUS, <code>F11</code> on MSI) to see if <strong>ubuntu</strong> or <strong>fedora</strong> still appears. If it boots fine from that menu, you only need to fix the default EFI path.</p>
<p>Open <strong>Command Prompt (Run as Administrator)</strong> inside Windows 11 and inspect the EFI partition first using <code>mountvol</code>:</p>
<pre><code>mountvol S: /S
dir S:\EFI\</code></pre>
<p>Check the exact folder name inside <code>S:\EFI\</code> (commonly <code>ubuntu</code>, <code>debian</code>, <code>fedora</code>, <code>arch</code>, or <code>endeavouros</code>) and verify whether <code>shimx64.efi</code> or <code>grubx64.efi</code> exists inside it:</p>
<pre><code>dir S:\EFI\ubuntu\</code></pre>
<p>Now point the Windows Boot Manager NVRAM pointer to GRUB's Secure Boot shim (or <code>grubx64.efi</code> if Secure Boot is disabled in UEFI):</p>
<pre><code>:: Recommended when Secure Boot is ON (Ubuntu, Mint, Debian, Fedora)
bcdedit /set {bootmgr} path \EFI\ubuntu\shimx64.efi

:: Alternative ONLY if Secure Boot is OFF or distro lacks shim (e.g. Arch)
bcdedit /set {bootmgr} path \EFI\ubuntu\grubx64.efi

:: Optional: set friendly description
bcdedit /set {bootmgr} description "GRUB Bootloader"</code></pre>
<p>Clean up the temporary drive letter with <code>mountvol S: /D</code> and reboot. On most Lenovo, ASUS, Acer, and custom desktop motherboards, GRUB reappears immediately.</p>

<div class="callout">
  <strong>BitLocker Warning Before Modifying Firmware Order:</strong> If Windows 11 encrypts your OS drive with BitLocker, changing Secure Boot or NVRAM boot paths can trigger a 48-digit BitLocker recovery prompt on your next Windows boot. Keep your key backed up first—see our <a href="/how-to/how-to-decrypt-bitlocker-drive-recover-lost-recovery-key">BitLocker recovery key guide</a> and <a href="/how-to/how-to-dual-boot-ubuntu-linux-with-windows-11-bitlocker-secure-boot">dual-boot with BitLocker checklist</a> before editing UEFI variables.
</div>

<h2>3. Fast Fix B: Boot Straight Past the <code>grub rescue&gt;</code> Prompt</h2>
<p>If your system stalls on a black screen displaying <code>error: unknown filesystem</code> or <code>error: no such partition</code> followed by <code>grub rescue&gt;</code>, you can manually load GRUB's normal module from memory, boot into Linux, and repair the bootloader from inside your real OS—no USB stick required.</p>
<p>First, list every disk and partition visible to GRUB:</p>
<pre><code>grub rescue&gt; ls
(hd0) (hd0,gpt1) (hd0,gpt2) (hd0,gpt3) (hd0,gpt4) (hd0,gpt5)</code></pre>
<p>Probe each GPT partition until GRUB recognizes your Linux ext4/Btrfs filesystem (non-Linux partitions return <code>Filesystem is unknown</code>):</p>
<pre><code>grub rescue&gt; ls (hd0,gpt5)/
./ ../ bin/ boot/ dev/ etc/ home/ lib/ root/ usr/ var/

:: Check if /boot/grub exists on that partition (or /grub if separate /boot partition)
grub rescue&gt; ls (hd0,gpt5)/boot/grub</code></pre>
<p>Once you locate the partition containing <code>/boot/grub</code> (or <code>/boot/grub2</code> on Fedora), point GRUB's <code>prefix</code> and <code>root</code> variables to it and load the <code>normal</code> module:</p>
<pre><code>grub rescue&gt; set root=(hd0,gpt5)
grub rescue&gt; set prefix=(hd0,gpt5)/boot/grub
grub rescue&gt; insmod normal
grub rescue&gt; normal</code></pre>
<p>Immediately upon executing <code>normal</code>, the familiar graphical GRUB menu appears. Boot into Linux, open a terminal, and make the fix permanent so the next reboot does not drop back to rescue mode:</p>
<pre><code>sudo grub-install /dev/nvme0n1   # Use /dev/sda on SATA SSDs
sudo update-grub</code></pre>

<figure class="my-6"><img src="/posts/how-to-fix-grub-rescue-missing-bootloader-after-windows-update-dual-boot-diagram.svg" alt="Four-stage GRUB recovery architecture diagram showing NVRAM BootOrder diagnosis, bcdedit and grub rescue recovery, live USB chroot mounting, and os-prober rebuild" width="1200" height="460" /><figcaption>Complete GRUB dual-boot repair pipeline: separate UEFI NVRAM priority resets from shifted GPT partitions, recover directly via bcdedit or insmod normal when possible, or rebuild EFI binaries cleanly from a live USB chroot.</figcaption></figure>

<h2>4. Reorder UEFI Boot Entries Permanently With <code>efibootmgr</code></h2>
<p>Some HP and Dell UEFI firmwares ignore <code>bcdedit /set {bootmgr} path</code> or revert it on the next Windows reboot because Windows Boot Manager remains entry #1 in NVRAM. Once you are inside Linux (either via your motherboard's <code>F12</code> boot menu, the <code>grub rescue&gt;</code> method above, or a live USB), inspect and reorder NVRAM directly with <code>efibootmgr</code>:</p>
<pre><code>sudo efibootmgr -v</code></pre>
<p>Sample output looks like this:</p>
<pre><code>BootCurrent: 0002
Timeout: 2 seconds
BootOrder: 0000,0002,0003
Boot0000* Windows Boot Manager  HD(1,GPT,9a1b...)/File(\EFI\Microsoft\Boot\bootmgfw.efi)
Boot0002* ubuntu                HD(1,GPT,9a1b...)/File(\EFI\ubuntu\shimx64.efi)
Boot0003* UEFI OS               HD(1,GPT,9a1b...)/File(\EFI\BOOT\BOOTX64.EFI)</code></pre>
<p>Notice <code>0000</code> (Windows) sits ahead of <code>0002</code> (ubuntu). Put <code>0002</code> first while keeping <code>0000</code> second as a safe fallback:</p>
<pre><code>sudo efibootmgr -o 0002,0000,0003</code></pre>
<p>Verify that <code>BootOrder: 0002,0000,0003</code> appears in the printed summary, then reboot to confirm GRUB loads first.</p>

<h2>5. Full Recovery via Live USB <code>chroot</code> (When GRUB Binaries Are Gone)</h2>
<p>If neither Windows <code>bcdedit</code> nor <code>grub rescue&gt;</code> works—for example, if the EFI partition was formatted, GRUB files inside <code>/boot/efi</code> were deleted, or a kernel/initramfs update crashed mid-write—boot from a Linux Live USB created with a reliable <a href="/apps/best-linux-live-usb-multiboot-installer-apps-ventoy-rufus-balenaetcher">bootable USB tool like Ventoy or Rufus</a> (select <strong>Try Ubuntu</strong>, not Install).</p>

<h3>Step 1: Identify Your Linux Root and EFI Partitions</h3>
<pre><code>sudo lsblk -f</code></pre>
<p>Look for two key partitions:</p>
<ul>
  <li>Your <strong>EFI System Partition</strong>: formatted <code>vfat</code> (FAT32), usually 100 MB to 512 MB, e.g., <code>/dev/nvme0n1p1</code>.</li>
  <li>Your <strong>Linux root (<code>/</code>) partition</strong>: formatted <code>ext4</code> or <code>btrfs</code>, e.g., <code>/dev/nvme0n1p5</code>. (If you have a separate <code>/boot</code> partition, note it too.)</li>
</ul>

<h3>Step 2: Mount Root, EFI, and Virtual Kernel Filesystems</h3>
<p>For standard <code>ext4</code> root partitions (on Ubuntu, Linux Mint, Pop!_OS):</p>
<pre><code>sudo mount /dev/nvme0n1p5 /mnt
sudo mount /dev/nvme0n1p1 /mnt/boot/efi

# Bind kernel &amp; EFI variable interfaces so efibootmgr works inside chroot
for dir in /dev /dev/pts /proc /sys /sys/firmware/efi/efivars /run; do
    sudo mount --bind "$dir" "/mnt$dir"
done

sudo chroot /mnt</code></pre>
<p><em>Note for Btrfs users (Fedora or openSUSE/Ubuntu Btrfs):</em> Mount the root subvolume explicitly with <code>sudo mount -o subvol=@ /dev/nvme0n1p5 /mnt</code> (or <code>subvol=root</code> on Fedora) before mounting <code>/boot</code> and <code>/boot/efi</code>.</p>

<h3>Step 3: Reinstall GRUB to the EFI Partition and Regenerate Config</h3>
<p>Inside the <code>chroot</code> shell (your prompt changes to <code>root@ubuntu:/#</code>), verify UEFI mode is active by checking <code>ls /sys/firmware/efi</code>, then reinstall GRUB:</p>
<pre><code># Debian / Ubuntu / Linux Mint
grub-install --target=x86_64-efi --efi-directory=/boot/efi --bootloader-id=ubuntu --recheck
update-grub</code></pre>
<p>If your distro is Fedora or RHEL-based, use:</p>
<pre><code>dnf reinstall -y grub2-efi-x64 shim-x64 grub2-common
grub2-mkconfig -o /boot/grub2/grub.cfg</code></pre>

<h3>Step 4: Re-Enable <code>os-prober</code> So Windows 11 Appears in GRUB</h3>
<p>Since GRUB 2.06, <code>os-prober</code> is disabled by default, causing <code>update-grub</code> to silently omit Windows 11 after a repair. Edit <code>/etc/default/grub</code> inside your chroot:</p>
<pre><code>nano /etc/default/grub</code></pre>
<p>Add or uncomment this exact line, save (<code>Ctrl+O</code>, <code>Enter</code>, <code>Ctrl+X</code>), and regenerate the menu:</p>
<pre><code>GRUB_DISABLE_OS_PROBER=false</code></pre>
<p>Re-run <code>update-grub</code> and confirm you see <code>Found Windows Boot Manager on /dev/nvme0n1p1@/EFI/Microsoft/Boot/bootmgfw.efi</code> in terminal output.</p>

<h3>Step 5: Verify Dual-ESP Setups, <code>/etc/fstab</code> UUIDs, and Exit Cleanly</h3>
<p>Before leaving <code>chroot</code>, inspect <code>/etc/fstab</code> against <code>blkid</code>. If Windows Setup or a partition manager reformatted the EFI partition, its FAT32 volume UUID changes—causing Linux to stall for 90 seconds at boot with <code>A start job is running for /boot/efi</code> before dropping to emergency mode. Compare <code>blkid | grep -i vfat</code> with the <code>UUID=</code> line for <code>/boot/efi</code> inside <code>/etc/fstab</code> and update it if mismatched. Also confirm you only have one active ESP mounted, or if your desktop uses two separate NVMe drives (one EFI partition for Windows, one for Linux), ensure <code>os-prober</code> sees the Windows ESP while <code>grub-install</code> targets the Linux drive's ESP.</p>
<pre><code>blkid | grep -i vfat
cat /etc/fstab
exit
sudo umount -R /mnt
sudo reboot</code></pre>

<h2>6. Diagnostic Comparison: Choosing the Right GRUB Repair Path</h2>
<table>
  <thead>
    <tr>
      <th>Boot Symptom</th>
      <th>Root Technical Cause</th>
      <th>Fastest Verified Fix</th>
      <th>Live USB Required?</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>PC boots straight into Windows 11 with no menu</strong></td>
      <td>Windows Update reset UEFI NVRAM <code>BootOrder</code></td>
      <td><code>bcdedit /set {bootmgr} path \EFI\ubuntu\shimx64.efi</code> or <code>efibootmgr -o</code></td>
      <td>No (unless firmware locks <code>bcdedit</code>)</td>
    </tr>
    <tr>
      <td><strong><code>grub rescue&gt;</code> + <code>unknown filesystem</code></strong></td>
      <td>Partition resizing shifted GPT index number</td>
      <td>Locate partition with <code>ls</code>, set <code>root</code>/<code>prefix</code>, run <code>insmod normal</code></td>
      <td>No</td>
    </tr>
    <tr>
      <td><strong>GRUB loads, but Windows 11 option is missing</strong></td>
      <td>GRUB 2.06+ disables <code>os-prober</code> by default</td>
      <td>Set <code>GRUB_DISABLE_OS_PROBER=false</code> in <code>/etc/default/grub</code> + <code>update-grub</code></td>
      <td>No</td>
    </tr>
    <tr>
      <td><strong>Secure Boot Violation red screen on GRUB</strong></td>
      <td>Firmware points to unsigned <code>grubx64.efi</code> instead of shim</td>
      <td>Point NVRAM to <code>shimx64.efi</code> or enroll distro MOK key</td>
      <td>Only if Windows won't boot</td>
    </tr>
    <tr>
      <td><strong><code>/EFI/ubuntu</code> deleted or ESP reformatted</strong></td>
      <td>Wiped EFI binaries or broken <code>grub.cfg</code>/<code>fstab</code></td>
      <td>Live USB <code>chroot</code> + <code>grub-install --target=x86_64-efi</code></td>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

<h2>7. Preventing Windows 11 From Hijacking GRUB on Future Updates</h2>
<p>While Microsoft cannot legally stop firmware updates from refreshing <code>bootmgfw.efi</code>, you can reduce repeat breakages substantially:</p>
<ul>
  <li><strong>Keep Secure Boot Compatible With <code>shimx64.efi</code>:</strong> Understand how <a href="/tech/tpm-2-0-measured-boot-pcr-registers-bitlocker-attestation-explained">TPM 2.0 Measured Boot and EFI boot chains</a> interact so you never disable Secure Boot unnecessarily on a BitLocker machine.</li>
  <li><strong>Avoid Shrinking Partitions Before the Linux Root:</strong> Never resize or create new partitions to the <em>left</em> of your Linux partitions from Windows Disk Management, as this renumbers GPT entries and breaks hardcoded partition paths.</li>
  <li><strong>Keep a Dedicated Ventoy Rescue Stick:</strong> Store both your Linux distro ISO and a Windows 11 ISO on a single multiboot drive so a 3-minute <code>chroot</code> repair is always within reach.</li>
</ul>
""",
    },
    {
        "id": 628,
        "slug": "how-to-dual-boot-ubuntu-linux-with-windows-11-bitlocker-secure-boot",
        "title": "How to Dual-Boot Ubuntu or Fedora With BitLocker Windows 11 Safely (2026)",
        "metaTitle": "Dual-Boot Ubuntu & Windows 11 With BitLocker & Secure Boot",
        "metaDescription": "Install Ubuntu or Fedora alongside BitLocker Windows 11 without 48-digit recovery loops. Back up keys, shrink NTFS, size EFI, and enroll MOK Secure Boot.",
        "metaKeywords": "dual boot ubuntu windows 11 bitlocker, prevent bitlocker recovery loop dual boot, linux efi partition 100mb full windows 11, mokutil secure boot nvidia ubuntu, intel rst vmd ahci dual boot, shrink windows partition dual boot safely, realtimeisuniversal windows linux clock",
        "description": "Set up a reliable dual-boot between Ubuntu or Fedora Linux and BitLocker-encrypted Windows 11 without getting locked out by a 48-digit BitLocker recovery screen or running out of space on Windows' tiny 100 MB EFI System Partition. Installing Linux changes TPM 2.0 PCR boot measurements and Secure Boot chains, which immediately trips BitLocker unless you back up your recovery key, disable Windows Fast Startup, switch Intel RST/VMD safely, size a proper EFI partition, and enroll Machine Owner Keys (MOK) cleanly. Follow this end-to-end engineering checklist for a zero-surprise dual-boot build.",
        "excerpt": "Dual-booting Ubuntu, Linux Mint, or Fedora alongside a modern Windows 11 laptop requires far more care than shrinking C: and clicking Next. Nearly all Windows 11 machines ship with BitLocker device encryption tied to TPM 2.0 PCR measurements, Secure Boot enabled, Fast Startup locking the NTFS volume, and an undersized 100 MB EFI partition that chokes Linux kernel or firmware updates. This field-tested guide walks you through backing up your 48-digit BitLocker key, safely disabling Fast Startup and Intel VMD traps, creating a clean second EFI partition if needed, and enrolling MOK keys without breaking Windows.",
        "publishedAt": "2026-12-08T04:40:00.000Z",
        "updatedAt": "2026-12-08T04:40:00.000Z",
        "category": CATEGORY,
        "tags": ["Dual Boot", "BitLocker", "Ubuntu", "Secure Boot", "Windows 11"],
        "author": ADITYA,
        "altImage": "Four-phase dual-boot architecture diagram showing BitLocker key backup, Windows Fast Startup and Disk Management shrink, dedicated EFI sizing, and MOK Secure Boot enrollment",
        "svg_badge": "SAFE DUAL-BOOT SETUP",
        "svg_title_1": "Dual-Boot Linux With Win 11",
        "svg_title_2": "BitLocker & Secure Boot",
        "svg_sub_1": "Back up 48-digit BitLocker recovery keys, disable Fast Startup, size EFI,",
        "svg_sub_2": "and enroll MOK Secure Boot keys without triggering TPM recovery loops.",
        "svg_cards": [
            {
                "title": "1. Key & Storage",
                "sub": "Pre-Flight Safety",
                "b1": "Export 48-digit BitLocker key",
                "b2": "Disable Fast Startup (h off)",
                "b3": "Check Intel VMD / RST AHCI",
            },
            {
                "title": "2. Clean Shrink",
                "sub": "Disk & EFI Sizing",
                "b1": "Shrink C: inside Windows only",
                "b2": "Avoid 100MB ESP overflow",
                "b3": "Create 512MB+ Linux ESP",
            },
            {
                "title": "3. MOK & Clock",
                "sub": "Zero Lockouts",
                "b1": "Enroll MOK key for NVIDIA",
                "b2": "Keep Secure Boot ON safely",
                "b3": "Sync RTC hardware clock",
            },
        ],
        "diagram_title": "BitLocker-Safe Ubuntu & Fedora Dual-Boot Architecture",
        "diagram_subtitle": "Prevent TPM 2.0 recovery prompts, dirty NTFS mounts, and full 100MB EFI partitions from day one",
        "diagram_steps": [
            {
                "title": "1. Backup & Prep",
                "line1": "Save 48-digit BitLocker key",
                "line2": "Run powercfg /h off in Win",
                "metric": "Zero Data Lockout Risk",
            },
            {
                "title": "2. Shrink & VMD",
                "line1": "Shrink NTFS in Disk Mgmt",
                "line2": "Check NVMe AHCI vs RST mode",
                "metric": "Installer Sees NVMe",
            },
            {
                "title": "3. Size EFI/Root",
                "line1": "Make 512MB+ FAT32 /boot/efi",
                "line2": "Install GRUB + Linux ext4",
                "metric": "Prevents ESP Full Errors",
            },
            {
                "title": "4. Enroll MOK",
                "line1": "Complete blue MOK Manager",
                "line2": "Fix UTC vs local RTC clock",
                "metric": "Clean Dual-Boot Handoff",
            },
        ],
        "diagram_takeaway": "Save your BitLocker key and suspend BitLocker before altering partitions or EFI loaders.",
        "faq": [
            {
                "title": "Will installing Ubuntu or Fedora trigger the blue BitLocker 48-digit recovery screen in Windows 11?",
                "description": "It can if your motherboard seals BitLocker against TPM PCR 4 (boot manager) or if you change UEFI Secure Boot / Intel VMD settings during setup. Backing up your 48-digit key beforehand guarantees you can unlock Windows once, after which Windows re-seals TPM to the new boot state."
            },
            {
                "title": "Should I turn BitLocker completely off to dual-boot Linux?",
                "description": "You do not have to permanently decrypt your Windows drive. You can temporarily suspend BitLocker protection (manage-bde -protectors -disable C:) right before installing Linux, or simply keep your 48-digit recovery key handy on your phone and re-enable protection once GRUB is settled."
            },
            {
                "title": "Is Windows 11's default 100 MB EFI System Partition big enough for Ubuntu or Fedora?",
                "description": "It is risky. Windows boot files and Dell/HP/Lenovo UEFI BIOS firmware capsule updates already consume 40–80 MB of that 100 MB partition, leaving almost zero room for Linux kernels, GRUB/systemd-boot images, or Pop!_OS kernels. Creating a separate 512 MB–1 GB FAT32 EFI partition inside your unallocated space for Linux avoids ESP-full crashes completely."
            },
            {
                "title": "Why does my Windows 11 clock show the wrong time after booting out of Ubuntu?",
                "description": "Linux stores UTC in your motherboard's hardware RTC clock while Windows interprets the hardware clock as local time. Set Windows to use UTC via an elevated Registry key (RealTimeIsUniversal=1) so both OSes agree on time zones and daylight saving."
            }
        ],
        "html": r"""
<p class="lead">Setting up a clean dual-boot between <strong>Ubuntu, Linux Mint, or Fedora</strong> and a modern <strong>Windows 11</strong> laptop requires far more precision than shrinking <code>C:</code> and clicking Install. Out of the box, Windows 11 enables BitLocker or Device Encryption tied to hardware <a href="/tech/tpm-2-0-measured-boot-pcr-registers-bitlocker-attestation-explained">TPM 2.0 Measured Boot PCR registers</a>, locks its NTFS filesystem via Fast Startup, hides NVMe drives behind Intel VMD/RST RAID controllers, and allocates a cramped 100 MB EFI partition. Skip any of those details and you risk a 48-digit BitLocker recovery screen or an unbootable installer. Follow this engineering playbook to dual-boot cleanly with Secure Boot intact.</p>

<h2>1. Pre-Flight Step One: Back Up Your 48-Digit BitLocker Recovery Key</h2>
<p>Because Windows 11 Home and Pro automatically activate Device Encryption or full BitLocker on modern OEM hardware, altering the boot chain (switching the primary EFI bootloader from <code>bootmgfw.efi</code> to GRUB's <code>shimx64.efi</code>, or enrolling a MOK key) can change PCR 4 or PCR 7 hashes inside the TPM and trigger a recovery prompt.</p>
<p>Before touching a single partition, open <strong>Command Prompt (Admin)</strong> or <strong>PowerShell (Admin)</strong> in Windows 11 and extract your numerical recovery password:</p>
<pre><code>manage-bde -status C:
manage-bde -protectors -get C:</code></pre>
<p>Copy the 48-digit <strong>Numerical Password</strong> (and its Key ID) to a password manager or write it on paper—and also confirm it appears in your Microsoft Account portal at <code>account.microsoft.com/devices/recoverykey</code>. For full decryption or recovery workflows, review our <a href="/how-to/how-to-decrypt-bitlocker-drive-recover-lost-recovery-key">BitLocker unlock and recovery key guide</a>.</p>
<p><strong>Pro Tip — Temporarily Suspend BitLocker During Setup:</strong> If you want zero recovery prompts during the Linux installation reboots, suspend protection (this keeps data encrypted while temporarily storing a clear key for one boot cycle) and resume it once both OSes boot cleanly:</p>
<pre><code>:: Pause BitLocker protection before rebooting to Linux installer
manage-bde -protectors -disable C:

:: Resume protection later from elevated Windows prompt
manage-bde -protectors -enable C:</code></pre>

<h2>2. Disable Windows Fast Startup &amp; Hibernation File Locking</h2>
<p>Windows 11 Fast Startup performs a hybrid kernel hibernation on shutdown rather than a true cold power-off. That leaves <code>C:</code> in an unclean, mounted-hibernated NTFS state. Mounting that drive from Linux can corrupt Windows files or silently fail, and Windows updates can break cleanly if hibernation state lingers across Linux boots.</p>
<p>Disable hibernation and Fast Startup cleanly from an elevated Windows Command Prompt:</p>
<pre><code>powercfg /h off</code></pre>
<p>Verify inside <strong>Control Panel &rarr; Power Options &rarr; Choose what the power buttons do</strong> that <em>Turn on fast startup</em> is gone or unchecked.</p>

<h2>3. Check Storage Controller Mode (Intel VMD / RST vs. AHCI)</h2>
<p>On many Dell, HP, Acer, and ASUS Intel laptops, the BIOS sets NVMe storage to <strong>RAID On</strong> or <strong>Intel VMD (Volume Management Device)</strong>. Because the Linux kernel does not include proprietary Intel RST RAID metadata drivers for consumer VMD configurations, the Ubuntu/Fedora installer opens to a blank disk list showing only your USB stick.</p>
<p><strong>Never</strong> switch BIOS from RAID/VMD to AHCI directly—doing so causes Windows 11 to crash with <code>INACCESSIBLE_BOOT_DEVICE</code> unless you prime Safe Mode first:</p>
<ol>
  <li>Inside Windows (Admin Command Prompt), instruct Windows to load AHCI drivers on next boot:<br />
  <code>bcdedit /set {current} safeboot minimal</code></li>
  <li>Reboot immediately into UEFI/BIOS settings (<code>F2</code>, <code>F10</code>, or <code>Del</code>).</li>
  <li>Change Storage/SATA/VMD mode from <strong>RAID / VMD Enabled</strong> to <strong>AHCI / VMD Disabled</strong>, save, and exit.</li>
  <li>Let Windows boot into Safe Mode (it automatically installs the standard Microsoft NVMe/AHCI driver).</li>
  <li>Inside Safe Mode Admin Prompt, clear the Safe Mode flag and reboot normally:<br />
  <code>bcdedit /deletevalue {current} safeboot</code></li>
</ol>
<p>Now both Windows 11 and Linux see the raw NVMe drive reliably.</p>

<figure class="my-6"><img src="/posts/how-to-dual-boot-ubuntu-linux-with-windows-11-bitlocker-secure-boot-diagram.svg" alt="Four-step BitLocker-safe dual-boot diagram showing 48-digit key backup, NTFS shrink, 512MB EFI allocation, and MOK Secure Boot enrollment" width="1200" height="460" /><figcaption>Safe dual-boot pipeline on BitLocker Windows 11: export your 48-digit recovery key and turn off Fast Startup first, shrink NTFS inside Windows, allocate a 512MB+ Linux EFI partition to prevent overflow, and enroll MOK keys cleanly.</figcaption></figure>

<h2>4. Shrink Windows Safely &amp; Solve the 100 MB EFI Partition Trap</h2>
<p>Always shrink your Windows NTFS volume using Windows' own <strong>Disk Management</strong> (<code>diskmgmt.msc</code>) rather than GParted—Windows understands BitLocker bounds and NTFS <code>$Mft</code> metadata natively.</p>
<ol>
  <li>Right-click Start &rarr; <strong>Disk Management</strong>.</li>
  <li>Right-click <strong>C:</strong> &rarr; <strong>Shrink Volume...</strong></li>
  <li>Enter at least <code>61440</code> MB (60 GB) to <code>153600</code> MB (150 GB) for Linux and click <strong>Shrink</strong>. Leave the resulting block as <strong>Unallocated</strong> space—do not format it in Windows.</li>
  <li>If Windows refuses to shrink beyond a few gigabytes due to unmovable system files (<code>pagefile.sys</code> or Volume Shadow Copies), temporarily disable System Protection and Pagefile, reboot, shrink, and re-enable them.</li>
</ol>

<h3>Why You Should Create a Dedicated 512 MB+ EFI Partition for Linux</h3>
<p>Windows 11 creates a tiny <strong>100 MB EFI System Partition (ESP)</strong>. When OEM BIOS capsule updates (Dell/Lenovo/HP firmware binaries) and Microsoft revocation files accumulate alongside Linux kernels and initramfs images (especially on Fedora or Pop!_OS), 100 MB overflows fast—leaving kernel updates failing with <code>No space left on device</code>.</p>
<p>Instead of dangerously resizing Windows' 100 MB ESP (which shifts partition boundaries and can break Windows Boot Manager), select <strong>Manual Partitioning</strong> (<em>Something Else</em> in Ubuntu, <em>Custom</em> in Fedora) during Linux installation inside your newly freed unallocated space:</p>
<ul>
  <li><strong>Partition 1 (Linux ESP):</strong> <code>512 MB</code> (or <code>1024 MB</code>), Format: <strong>FAT32 / EFI System Partition</strong>, Mount point: <code>/boot/efi</code>.</li>
  <li><strong>Partition 2 (Linux Root):</strong> Remaining unallocated space (or leave 8–16 GB if you prefer a dedicated swap partition instead of a swapfile), Format: <strong>ext4</strong> (or Btrfs on Fedora), Mount point: <code>/</code>.</li>
</ul>
<p>UEFI supports multiple EFI System Partitions per drive natively. Keeping a separate 512 MB+ ESP guarantees Windows never overwrites Linux EFI files and Linux firmware updates never starve Windows of space. If a future Windows update ever resets UEFI NVRAM order, our <a href="/how-to/how-to-fix-grub-rescue-missing-bootloader-after-windows-update-dual-boot">GRUB NVRAM recovery guide</a> restores it in 60 seconds.</p>

<h2>5. Prepare Bootable Media &amp; Enroll MOK Keys Under Secure Boot</h2>
<p>Flash your Ubuntu 24.04/26.04 or Fedora ISO in GPT/UEFI mode using <a href="/apps/best-linux-live-usb-multiboot-installer-apps-ventoy-rufus-balenaetcher">Ventoy or Rufus</a>. Keep <strong>Secure Boot ON</strong>—modern Ubuntu and Fedora ship Microsoft-signed <code>shimx64.efi</code> loaders that boot cleanly under Secure Boot while keeping Windows 11 and anti-cheat games happy.</p>
<p>However, if your laptop uses an <strong>NVIDIA GPU</strong>, Broadcom Wi-Fi, VirtualBox, or out-of-tree DKMS kernel modules, the Ubuntu/Fedora installer asks you to set an 8–16 character <strong>MOK (Machine Owner Key)</strong> password so UEFI trusts those self-signed modules.</p>
<ol>
  <li>During installation, check <strong>Install third-party software for graphics and Wi-Fi hardware</strong> and enter a simple temporary password you will remember on reboot (e.g., <code>ubuntu2026</code>).</li>
  <li>On the first reboot, a blue <strong>Perform MOK management</strong> screen intercepts boot before GRUB. <em>Do not press Continue boot blindly</em>—if you skip it, your NVIDIA driver will fail to load under Secure Boot.</li>
  <li>Select <strong>Enroll MOK</strong> &rarr; <strong>Continue</strong> &rarr; <strong>Yes</strong> &rarr; type the exact MOK password &rarr; <strong>Reboot</strong>.</li>
</ol>
<p>If you missed that blue prompt, enroll the generated key manually inside Linux anytime with:</p>
<pre><code>sudo mokutil --import /var/lib/shim-signed/mok/MOK.der
# Enter a temporary password, reboot, and complete the blue MOK Manager prompt</code></pre>
<p>Ensure your Windows drive was converted cleanly if coming from an older legacy install—our <a href="/how-to/how-to-enable-secure-boot-tpm-2-windows-11-convert-mbr-to-gpt-no-data-loss">MBR-to-GPT and Secure Boot guide</a> explains partition prerequisites in depth.</p>

<h2>6. Post-Install Checks: Fix Hardware Clock Drift &amp; Verify Boot Chain</h2>
<p>Right after completing installation, fix the infamous dual-boot clock jump where Windows shows time shifted by 5.5 hours (IST) or your local UTC offset every time you reboot out of Linux. Because Linux defaults to storing UTC in motherboard hardware RTC while Windows defaults to local time, tell Windows 11 to interpret hardware RTC as UTC—this is far cleaner than forcing Linux into local time.</p>
<p>Run this single command in an elevated <strong>Windows 11 Command Prompt</strong>:</p>
<pre><code>reg add "HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\TimeZoneInformation" /v RealTimeIsUniversal /t REG_DWORD /d 1 /f</code></pre>
<p>Finally, verify from Linux that GRUB properly lists Windows Boot Manager and confirm your EFI partitions, Secure Boot status, and enrolled MOK keys look clean:</p>
<pre><code>lsblk -o NAME,SIZE,FSTYPE,MOUNTPOINT,PARTLABEL
efibootmgr -v
mokutil --sb-state
mokutil --list-enrolled | grep -E "Issuer:|Subject:"</code></pre>
<p>Reboot once into Windows 11 right after your first Linux session to confirm BitLocker either unlocks silently via TPM or accepts your backed-up 48-digit key cleanly. If you temporarily paused protection with <code>manage-bde -protectors -disable C:</code> earlier, run <code>manage-bde -protectors -enable C:</code> inside an elevated Command Prompt now—Windows re-seals the volume against the new GRUB/shim PCR state so subsequent boots require zero recovery prompts.</p>

<h3>Special Notes for Fedora Btrfs Subvolumes &amp; Swapfile Planning</h3>
<p>If you choose Fedora Workstation over Ubuntu, select <strong>Custom</strong> partitioning in Anaconda (or Blivet-GUI) and point Fedora's EFI mount at your new 512 MB+ <code>/boot/efi</code> partition—<strong>do not</strong> format Windows' 100 MB ESP! Create a 1 GB <code>/boot</code> ext4 partition plus a single Btrfs partition containing <code>root</code> (<code>/</code>) and <code>home</code> (<code>/home</code>) subvolumes. Fedora uses compressed in-RAM <code>zram</code> swap by default, avoiding fragile disk swap partitions, whereas Ubuntu Desktop provisions a 2–4 GB <code>/swap.img</code> file on <code>ext4</code>. Avoid sharing a single Linux partition for Windows data; instead, create a small exFAT data partition or mount Windows NTFS read-only from Linux while Fast Startup stays off.</p>

<div class="callout">
  <strong>Should You Encrypt the Linux Side With LUKS2 Too?</strong> Yes—Ubuntu's <em>Advanced Features &rarr; Use LVM with encryption</em> and Fedora's <em>Encrypt my data</em> checkbox add full LUKS2 encryption to your Linux root without interfering with Windows BitLocker. Keep Linux encryption independent of Windows' TPM auto-unlock by using a strong LUKS2 passphrase at boot so neither OS can tamper with the other's ciphertext. Also remember to suspend BitLocker (<code>manage-bde -protectors -disable C:</code>) before running any motherboard UEFI/BIOS firmware update from Windows or Linux <code>fwupd</code>, because BIOS updates reset TPM PCR 0 and PCR 7 measurements and will otherwise ask for your 48-digit key on reboot.
</div>

<h2>7. Safe Dual-Boot Checklist: Configuration Trade-Offs</h2>
<table>
  <thead>
    <tr>
      <th>Design Decision</th>
      <th>Recommended Setting</th>
      <th>Risk If Ignored</th>
      <th>Verification Command</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>BitLocker Protection</strong></td>
      <td>Export 48-digit key; suspend during install</td>
      <td>Permanent lockout if recovery key unavailable</td>
      <td><code>manage-bde -protectors -get C:</code></td>
    </tr>
    <tr>
      <td><strong>Windows Fast Startup</strong></td>
      <td>Disabled via <code>powercfg /h off</code></td>
      <td>Dirty NTFS mount errors &amp; lost shared files</td>
      <td><code>powercfg /a</code></td>
    </tr>
    <tr>
      <td><strong>Storage Mode</strong></td>
      <td>AHCI (switched via <code>safeboot minimal</code>)</td>
      <td>Linux installer shows zero NVMe drives</td>
      <td><code>lsblk</code> inside live USB</td>
    </tr>
    <tr>
      <td><strong>EFI Partition Size</strong></td>
      <td>Dedicated 512 MB–1 GB FAT32 Linux ESP</td>
      <td>100 MB Windows ESP fills during kernel updates</td>
      <td><code>df -h /boot/efi</code></td>
    </tr>
    <tr>
      <td><strong>Secure Boot + GPU</strong></td>
      <td>Keep ON + enroll MOK in blue boot screen</td>
      <td>NVIDIA DKMS driver blocked on boot</td>
      <td><code>mokutil --sb-state</code></td>
    </tr>
  </tbody>
</table>
""",
    },
    {
        "id": 629,
        "slug": "how-to-verify-usb-c-charger-cable-real-wattage-pd-negotiation-testing",
        "title": "How to Test Real USB-C Charger Wattage, PD Profiles, and Cable eMarker Chips (2026)",
        "metaTitle": "Test Real USB-C Charger Wattage, PD PPS & Cable eMarker Chips",
        "metaDescription": "Stop guessing if your 100W GaN charger or USB-C cable is fake. Measure real PD/PPS wattage with USB-C meters, eMarker 3A/5A reads, and Linux/Android sysfs logs.",
        "metaKeywords": "test real usb c charger wattage, verify usb c cable 100w 240w emarker, usb pd pps negotiation tester, fnb58 km003c usb meter guide, android check charging wattage adb sysfs, why 100w charger charges at 60w, spot fake fast charger",
        "description": "Verify whether your USB-C GaN charger and braided cable actually deliver their advertised 65W, 100W, 140W, or 240W output—or silently throttle down to 15W or 60W because of missing USB-PD PPS profiles or a counterfeit 3A cable lacking an active 5A eMarker chip. This practical hardware and software testing guide covers inline USB-C PD protocol analyzers like the FNB58 and ChargerLAB KM003C, cable internal resistance voltage-drop testing, zero-hardware software checks on Android sysfs, Linux typec interfaces, macOS SPPowerDataType, and spotting dangerous multi-port droop and fake fast-charging bricks before they damage laptop or phone batteries.",
        "excerpt": "Buying a 100W or 140W GaN charger and a braided USB-C cable does not guarantee fast charging if the brick lacks the right USB-PD PPS voltage range or the cable omits an active 5A eMarker chip, capping power at 60W (20V at 3A) or worse. Meanwhile, counterfeit chargers often fake safety logos, drop voltage under load, or overheat within 15 minutes. Learn how to audit real Power Delivery PDO packets, verify 100W/240W EPR eMarker descriptors, measure cable IR drop with inline USB-C meters, and read real charging wattage straight from Android, Linux, and macOS power logs.",
        "publishedAt": "2026-12-08T04:30:00.000Z",
        "updatedAt": "2026-12-08T04:30:00.000Z",
        "category": CATEGORY,
        "tags": ["USB-C", "USB Power Delivery", "Hardware Testing", "Fast Charging", "Chargers"],
        "author": DEEPAK,
        "altImage": "Four-stage USB-C power verification pipeline showing eMarker 3A vs 5A detection, PD PDO/PPS handshake sniffing, IR voltage sag testing, and OS power log checks",
        "svg_badge": "USB-C WATTAGE AUDIT",
        "svg_title_1": "Verify USB-C Real Wattage,",
        "svg_title_2": "PD Profiles & Cable eMarkers",
        "svg_sub_1": "Catch fake 100W chargers and unchipped 60W cables by inspecting PD PDOs,",
        "svg_sub_2": "PPS APDO curves, 5A eMarker chips, and OS battery power logs.",
        "svg_cards": [
            {
                "title": "1. Cable eMarker",
                "sub": "3A vs 5A / EPR Gate",
                "b1": "Unchipped cables cap at 60W",
                "b2": "100W needs 20V 5A eMarker",
                "b3": "240W needs 50V 5A EPR chip",
            },
            {
                "title": "2. PD & PPS Logs",
                "sub": "PDO Handshake Read",
                "b1": "Check Fixed 5/9/15/20V PDOs",
                "b2": "Verify 3.3-21V PPS for phones",
                "b3": "Measure cable mOhm IR drop",
            },
            {
                "title": "3. OS Telemetry",
                "sub": "Zero-Cost Checks",
                "b1": "Linux /sys/class/typec PDOs",
                "b2": "Android voltage_now * current",
                "b3": "macOS SPPowerDataType watts",
            },
        ],
        "diagram_title": "USB-C Charger & Cable Real Wattage Verification Workflow",
        "diagram_subtitle": "How to isolate charger PDO limits, missing 5A cable eMarkers, and device thermal throttling",
        "diagram_steps": [
            {
                "title": "1. Read eMarker",
                "line1": "Query cable SOP' descriptor",
                "line2": "Check 3A vs 5A / EPR 50V",
                "metric": "Eliminates 60W Bottleneck",
            },
            {
                "title": "2. Sniff PD PDOs",
                "line1": "List charger Fixed + PPS",
                "line2": "Watch CC1/CC2 contract",
                "metric": "Verifies True Brick Specs",
            },
            {
                "title": "3. Test Load & IR",
                "line1": "Pull 80-100% rated load",
                "line2": "Check VBUS sag & mOhm loss",
                "metric": "Exposes Fake Bricks",
            },
            {
                "title": "4. Check OS Logs",
                "line1": "Read Android/Linux sysfs",
                "line2": "Confirm net battery watts",
                "metric": "Separates SoC Throttling",
            },
        ],
        "diagram_takeaway": "A 100W brick caps at 60W on a 3A cable; test PDOs, eMarker, and load separately.",
        "faq": [
            {
                "title": "Why does my 100W USB-C charger only charge my laptop at 60W?",
                "description": "By USB-PD specification, any passive USB-C cable without an internal eMarker chip (or with a standard 3A chip) is strictly capped at 3A—meaning 20V x 3A = 60W maximum. Your charger refuses to negotiate 20V/5A (100W) until the cable's eMarker answers the SOP' query confirming 5A support."
            },
            {
                "title": "Why does my Samsung or Pixel phone charge at only 15W–18W on a 100W laptop charger?",
                "description": "Many laptop-focused 100W chargers only advertise Fixed PDOs (5V/3A, 9V/3A, 15V/3A, 20V/5A) and omit USB-PD PPS (Programmable Power Supply) APDOs like 3.3V–11V at 4A–5A. Without PPS, Samsung Super Fast Charging (25W/45W) and Pixel fast charging fall back to basic 9V/2A (18W) or 9V/3A."
            },
            {
                "title": "Are Android apps like Ampere accurate for measuring real charger wattage?",
                "description": "Ampere measures net battery current after screen, cellular modem, and CPU draw are subtracted, not raw wall/USB-C input wattage. A phone drawing 5W for a bright 120Hz screen while pulling 27W over USB-C will report roughly 20W–22W entering the battery, and some dual-cell phones (OnePlus/Xiaomi) halve or double reported current unless corrected."
            },
            {
                "title": "How can I tell if a USB-C cable has high internal resistance or fake copper gauge?",
                "description": "Use an inline USB-C meter with a dedicated cable resistance test (like the FNB58 or KM003C) or compare VBUS voltage at the charger port versus the device port under a 3A load. Quality 100W/240W 1-meter cables stay under 90–140 mOhm total loop resistance; cheap thin cables exceed 300–500 mOhm and run noticeably warm."
            }
        ],
        "html": r"""
<p class="lead">Plug a <strong>100W GaN charger</strong> into a <strong>100W-labeled USB-C cable</strong> and your laptop or smartphone might still crawl at 15W, 45W, or 60W—or worse, reset every few minutes under sustained load. Counterfeit fast chargers, mislabeled 3A cables lacking an <a href="/tech/usb-c-power-delivery-epr-240w-emark-chips-cable-physics-explained">active 5A eMarker chip</a>, and power bricks missing USB-PD PPS profiles are widespread across online marketplaces. Guessing from battery percentage tricks almost everyone because phones thermally throttle as they approach full charge. Learn how to measure real USB-C wattage, sniff Power Delivery PDO and PPS packets, calculate cable loop resistance, and verify charging speeds from OS kernel logs.</p>

<h2>1. Why Advertised Charger Wattage Rarely Matches Real Power Delivery</h2>
<p>USB Type-C charging is an active digital negotiation over the cable's CC1/CC2 configuration lines, not passive voltage supply. Before a single watt above 15W flows, three hardware checks must agree:</p>
<ol>
  <li><strong>The Charger's PDO/APDO Table:</strong> A 100W brick might advertise Fixed PDOs up to 20V/5A for laptops while omitting the <strong>PPS (Programmable Power Supply)</strong> range required by Samsung (45W) or Google Pixel (37W+), forcing phones down to 18W–27W. Meanwhile, brands like OnePlus/OPPO SuperVOOC or Xiaomi HyperCharge use proprietary protocols (or UFCS) outside standard USB-PD; learn the exact handshake mechanics in our <a href="/tech/fast-charging-standards-usb-pd-pps-supervooc-hypercharge-explained">USB-PD PPS vs. proprietary fast charging breakdown</a>.</li>
  <li><strong>The Cable's eMarker Chip:</strong> Any USB-C cable without an eMarker chip is capped by hardware specification at <strong>3A (60W at 20V)</strong>. Reaching 100W requires a 20V/5A eMarker; reaching 140W or 240W requires a USB-PD 3.1 <strong>EPR (Extended Power Range)</strong> 50V/5A eMarker.</li>
  <li><strong>The Device's Thermal &amp; State-of-Charge (SoC) Curve:</strong> Smartphones only pull peak wattage between roughly 5% and 40% battery while cool. Testing a charger at 82% battery will always show low wattage—even on genuine 140W hardware.</li>
</ol>

<h2>2. Hardware Testing: Auditing Chargers &amp; Cables With a USB-C PD Meter</h2>
<p>If you test multiple chargers, power banks, or cables, a hardware USB-C inline protocol analyzer (such as the <strong>FNIRSI FNB58</strong>, <strong>ChargerLAB Power-Z KM003C</strong>, or <strong>WITRN U3</strong>) gives ground-truth measurements in seconds without trusting phone software guesses.</p>

<h3>Test A: Read the Cable's eMarker Chip (Catching Fake 100W/240W Cables)</h3>
<ol>
  <li>Plug your USB-C meter into a known USB-PD charger, then connect the suspect USB-C cable to the meter's <em>female</em> output port with <strong>no phone or laptop attached</strong> (or use the meter's dedicated eMarker mode with a 5V source).</li>
  <li>Navigate to <strong>PD Tools &rarr; E-Marker Cable Detection</strong> (on FNB58/KM003C).</li>
  <li>Read the raw <strong>SOP' Vendor/Cable VDO</strong> fields:
    <ul>
      <li><strong>No response / Timeout:</strong> No eMarker chip exists—maximum safe rating is <strong>60W (20V/3A)</strong> regardless of what Amazon/Flipkart printed on the box.</li>
      <li><strong>20V / 5A, USB 2.0:</strong> Standard 100W charging cable.</li>
      <li><strong>50V / 5A (EPR):</strong> Genuine 240W USB-PD 3.1 EPR cable.</li>
      <li>Also note data capability (USB 2.0 480 Mbps vs. USB4 40 Gbps), as covered in our <a href="/tech/usb-c-cable-types-charging-wattage-data-speed-guide">USB-C cable speed and wattage guide</a>.</li>
    </ul>
  </li>
</ol>

<h3>Test B: Trigger &amp; Inspect All Charger PDOs (Fixed vs. PPS)</h3>
<p>Disconnect the phone/laptop and run the meter's <strong>PD Trigger / Fast Charge Protocol Detection</strong> (keep no sensitive device attached while running trigger sweeps, because the meter asks the charger to output up to 20V/28V directly):</p>
<ul>
  <li>Verify every advertised <strong>Fixed PDO</strong> appears (e.g., <code>5V 3A</code>, <code>9V 3A</code>, <code>12V 3A</code>, <code>15V 3A</code>, <code>20V 5A</code>, and <code>28V 5A</code> for 140W EPR).</li>
  <li>Look specifically for <strong>PPS APDO</strong> lines such as <code>3.3V–11V 5A</code> or <code>3.3V–21V 5A</code>. If a charger advertises <em>100W PPS</em> on the listing yet lists zero APDO entries in the handshake, it cannot deliver Samsung 45W Super Fast Charging 2.0.</li>
  <li>For multi-port <a href="/tech/gan-gallium-nitride-chargers-semiconductor-physics">GaN chargers</a>, plug a second load into Port C2 while Port C1 runs. Observe whether C1 cleanly renegotiates down (e.g., 100W &rarr; 65W + 30W) or drops power abruptly/trips over-current protection.</li>
</ul>

<h3>Test C: Measure Real Cable Voltage Drop (mOhm Resistance)</h3>
<p>Thick 20AWG power wires matter just as much as the eMarker chip. Using your meter's built-in <strong>Cable Internal Resistance</strong> tool (or comparing voltage before and after the cable under a steady 3A load): calculate <code>R = (V_source - V_end) / I</code>. A good 1-meter 100W/240W cable measures <strong>70 m&Omega; to 140 m&Omega;</strong>. Anything over <strong>300 m&Omega;</strong> wastes watts as heat and can drop VBUS below USB-PD tolerances under load.</p>

<figure class="my-6"><img src="/posts/how-to-verify-usb-c-charger-cable-real-wattage-pd-negotiation-testing-diagram.svg" alt="Four-stage USB-C charger and cable audit diagram showing SOP' eMarker verification, PD PDO/PPS packet capture, load voltage sag testing, and OS power logs" width="1200" height="460" /><figcaption>Systematic USB-C power verification: query the cable eMarker first to rule out a 60W 3A cap, capture real Fixed and PPS PDO contracts, stress-test VBUS sag under load, and cross-check OS battery power telemetry.</figcaption></figure>

<h2>3. Software Verification Without a Meter (Android, Linux, macOS, Windows)</h2>
<p>If you do not own a USB-C hardware tester yet, your laptop and phone already log the negotiated USB-PD contract and real-time battery power intake inside kernel interfaces. Test when your battery is <strong>between 10% and 35%</strong> with the screen dimmed so charging sits at peak rate.</p>

<h3>Android: Read Real Kernel Battery Power via Termux or ADB</h3>
<p>Consumer apps like <em>Ampere</em> or <em>AccuBattery</em> are useful sanity checks, but read Linux kernel <code>power_supply</code> nodes directly via ADB from a PC for unrounded numbers:</p>
<pre><code>adb shell cat /sys/class/power_supply/battery/voltage_now
adb shell cat /sys/class/power_supply/battery/current_now
adb shell dumpsys battery</code></pre>
<p><em>How to do the math:</em> Kernel values are usually in microvolts (&mu;V) and microamps (&mu;A). For example, <code>voltage_now = 4350000</code> (4.35 V) and <code>current_now = 5200000</code> (5.2 A) equals <code>4.35 * 5.2 = 22.62 W</code> entering the battery cells (plus ~2–3 W powering the phone's screen/SoC, meaning roughly 25W from the wall). Also inspect USB-C input directly if exposed by your vendor kernel:</p>
<pre><code>adb shell "grep -H . /sys/class/power_supply/usb/{voltage_now,current_now,type,online} 2>/dev/null"</code></pre>
<p><strong>Important Dual-Cell Caveat:</strong> Phones using series dual-cell batteries (OnePlus, OPPO, Realme, Xiaomi 120W models) operate around 8.4V–9.0V internally; check <code>voltage_now</code> carefully—if it reads ~8,700,000 &mu;V, use that exact voltage rather than assuming 4.3V.</p>

<h3>Linux Laptops: Inspect Negotiated USB-PD PDOs Directly</h3>
<p>Modern Linux kernels (6.x+) expose the full negotiated USB-PD contract through the <code>typec</code> sysfs subsystem—no extra hardware required:</p>
<pre><code># Print live battery charge rate in Watts
upower -i /org/freedesktop/UPower/devices/battery_BAT0 | grep -E "energy-rate|voltage|state"

# List active USB-C Power Delivery partner PDOs &amp; selected contract
grep -H . /sys/class/typec/port*-partner/usb_power_delivery/*/source-capabilities/*/* 2>/dev/null
cat /sys/class/power_supply/ucsi-source-psy-*/voltage_now /sys/class/power_supply/ucsi-source-psy-*/current_now</code></pre>
<p>If your 100W charger only negotiates <code>20000 mV</code> and <code>3000 mA</code> inside <code>ucsi-source-psy-*</code>, the cable lacks a 5A eMarker or the laptop itself is capped at 60W/65W.</p>

<h3>macOS &amp; Windows Laptops: Built-In Wattage Checks</h3>
<p>On a MacBook, hold <strong>Option</strong> &rarr; Apple menu &rarr; <strong>System Information &rarr; Power</strong> (or run a one-liner in Terminal) to inspect the exact negotiated wattage:</p>
<pre><code>system_profiler SPPowerDataType | grep -E "Connected|Wattage|Charging|Voltage"</code></pre>
<p>You will see <code>Wattage (W): 60</code>, <code>96</code>, or <code>140</code>—an instant proof of whether Apple accepted a 60W 3A cable or a 100W/140W 5A/EPR link. On Windows 11, run <code>powercfg /batteryreport</code> or use <strong>HWiNFO64</strong> (<em>Sensors &rarr; Battery Charge Rate</em>) while running a mild CPU load to see net battery intake plus laptop consumption.</p>

<h2>4. Diagnostic Reference: Spotting Bottlenecks vs. Counterfeit Hardware</h2>
<table>
  <thead>
    <tr>
      <th>Measured Behavior</th>
      <th>Likely Root Cause</th>
      <th>Quick Confirmation Test</th>
      <th>Fix / Action</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Stops exactly at 60W (20V / 3A)</strong></td>
      <td>Cable has no 5A eMarker chip</td>
      <td>Swap cable or inspect SOP' eMarker on meter</td>
      <td>Replace with certified 100W/240W eMarked cable</td>
    </tr>
    <tr>
      <td><strong>Phone caps at 15W–18W on 100W brick</strong></td>
      <td>Brick lacks PPS APDOs or uses SuperVOOC mismatch</td>
      <td>Scan brick PDOs for <code>3.3–11V</code> / <code>3.3–21V</code> PPS</td>
      <td>Use a USB-PD 3.0 PPS charger (or OEM brick for VOOC)</td>
    </tr>
    <tr>
      <td><strong>Charger drops out or resets after 15 mins</strong></td>
      <td>Fake GaN thermal throttling or undersized capacitors</td>
      <td>Monitor VBUS stability &amp; surface temp under 80% load</td>
      <td>Retire charger immediately; fire/ripple hazard</td>
    </tr>
    <tr>
      <td><strong>Wattage falls sharply above 50% battery</strong></td>
      <td>Normal Li-ion CV stage &amp; thermal protection</td>
      <td>Re-test at 15% battery with screen off</td>
      <td>Expected behavior—no hardware fault</td>
    </tr>
    <tr>
      <td><strong>Public USB-C port negotiates data unexpectedly</strong></td>
      <td>Compromised kiosk or rogue charging port</td>
      <td>Use a power-only / verified PD cable</td>
      <td>Follow <a href="/how-to/how-to-protect-phone-from-juice-jacking-public-usb-charging-stations">juice-jacking defense steps</a></td>
    </tr>
  </tbody>
</table>

<h2>5. Testing Proprietary Chargers (SuperVOOC, HyperCharge) &amp; Power Banks</h2>
<p>If you test proprietary chargers from OnePlus, OPPO, Realme, Vivo, or Xiaomi, note that many rely on a non-standard 5th-pin contact inside their OEM USB-A port or custom USB-C D+/D- signaling alongside high-current 8A–11A cables. A generic 100W USB-PD cable will not trigger 100W SuperVOOC or 120W HyperCharge—your inline meter will simply show standard 5V/2A or 9V/2A (18W) fallback unless you use a meter supporting VOOC/UFCS decoding (such as the FNB58) and the matching OEM cable. Always check whether the phone supports standard USB-PD PPS fallback (typically 27W–45W on modern OnePlus 12/13 and Xiaomi 14/15 flagships) when traveling with a single third-party GaN brick.</p>
<p>Similarly, when auditing high-capacity <strong>20,000 mAh or 27,000 mAh power banks</strong>, test them under load at both 80% and 20% remaining capacity. Cheap power banks advertise 100W output on the box yet throttle down to 45W or shut off completely once internal cells drop below 30% state of charge or boost-converter MOSFETs exceed thermal limits. Run a 20-minute sustained laptop charge test while logging voltage and wattage curves on your meter to catch early thermal foldback.</p>
<p>When testing <strong>140W or 240W USB-PD 3.1 EPR (Extended Power Range)</strong> chargers—such as Apple's 140W MacBook Pro brick or high-wattage gaming laptop GaN adapters—verify two additional details on your inline analyzer. First, confirm the meter itself is EPR-rated up to 48V/50V (older 24V-capped meters like early TC66 units can suffer over-voltage damage at 28V or 36V). Second, watch the transition between Standard Power Range (20V/5A = 100W) and EPR (28V/5A = 140W): a genuine EPR charger sends an <code>EPR_Mode</code> handshake after checking the cable's 50V eMarker bit. If it drops back to 20V/5A (100W), either your cable is only 100W-rated or the charger lacks true EPR certification.</p>

<h2>6. Red Flags of Dangerous Counterfeit Fast Chargers</h2>
<p>Beyond slow wattage, fake chargers pose real electrical safety hazards (inadequate primary-to-secondary isolation spacing or high AC ripple that ruins touchscreens and charging ICs):</p>
<ul>
  <li><strong>Featherweight Brick Claims 100W+:</strong> Genuine 100W–140W GaN bricks still weigh roughly 190g–300g due to transformers, thermal potting compounds, and copper heatsinks. A hollow 95g brick claiming 120W is counterfeit.</li>
  <li><strong>Touchscreen Jitter While Plugged In:</strong> Poorly filtered Y-capacitors leak high-frequency AC common-mode noise onto VBUS, causing phantom touches on phones while charging.</li>
  <li><strong>Missing Regulatory Registration Numbers:</strong> Check real BIS R-numbers (in India), UL/ETL file numbers, or USB-IF TID listings rather than generic printed CE/FC icons.</li>
</ul>
""",
    },
    {
        "id": 630,
        "slug": "how-to-set-up-ssh-key-authentication-ed25519-disable-password-login-linux",
        "title": "How to Set Up Ed25519 SSH Keys and Disable Password Logins Safely on Linux (2026)",
        "metaTitle": "Set Up Ed25519 SSH Keys & Disable Password Login Safely (Linux)",
        "metaDescription": "Generate Ed25519 SSH keys, deploy authorized_keys, fix Ubuntu cloud-init overrides, validate sshd -t, and disable password logins without locking yourself out.",
        "metaKeywords": "ssh-keygen ed25519 linux setup, disable password authentication ssh safely, ubuntu cloud-init sshd_config.d override, sshd -t validate config before reload, chmod 700 ssh authorized_keys, fail2ban ufw ssh hardening, ed25519 vs rsa ssh key",
        "description": "Harden your home server, Raspberry Pi, or cloud Linux VPS by switching to Ed25519 SSH key authentication and disabling password logins without accidentally locking yourself out of your machine. Automated botnets hammer TCP port 22 with thousands of credential-stuffing attempts daily, yet rushing PasswordAuthentication no before verifying permissions, cloud-init drop-in overrides inside /etc/ssh/sshd_config.d/, SELinux contexts, and daemon syntax causes instant lockouts. This step-by-step hardening guide walks through ssh-keygen -t ed25519, strict chmod 700 and 600 permissions, dual-session testing with sshd -t and sshd -T, UFW rate limits, and Fail2Ban systemd jails.",
        "excerpt": "Switching a Linux VPS, homelab node, or Raspberry Pi from passwords to SSH keys eliminates brute-force login risk overnight—provided you do not lock yourself out during the cutover. Modern Ubuntu 22.04 and 24.04 cloud images hide override files inside /etc/ssh/sshd_config.d/, SELinux on Fedora and AlmaLinux silently rejects mislabeled authorized_keys, and editing sshd_config without running sshd -t can break your next admin login. Learn how to generate strong Ed25519 keys, configure ~/.ssh/config host aliases, verify effective server rules with sshd -T while keeping a live fallback shell open, and layer UFW rate limiting plus Fail2Ban cleanly.",
        "publishedAt": "2026-12-08T04:20:00.000Z",
        "updatedAt": "2026-12-08T04:20:00.000Z",
        "category": CATEGORY,
        "tags": ["Linux", "SSH", "Server Hardening", "Ed25519", "Security"],
        "author": ADITYA,
        "altImage": "Four-stage SSH hardening pipeline showing Ed25519 key generation, authorized_keys permissions, sshd -t validation with dual sessions, and Fail2Ban UFW lockdown",
        "svg_badge": "SSH HARDENING GUIDE",
        "svg_title_1": "Set Up Ed25519 SSH Keys &",
        "svg_title_2": "Disable Password Login Safely",
        "svg_sub_1": "Generate modern Ed25519 keys, catch Ubuntu cloud-init config overrides,",
        "svg_sub_2": "validate with sshd -t, and keep a live backup shell during cutover.",
        "svg_cards": [
            {
                "title": "1. Ed25519 Keygen",
                "sub": "Modern Cryptography",
                "b1": "ssh-keygen -t ed25519 -a 100",
                "b2": "Protects private key w/ KDF",
                "b3": "Optional FIDO2 ed25519-sk",
            },
            {
                "title": "2. Deploy & Perms",
                "sub": "Zero Auth Rejects",
                "b1": "chmod 700 ~/.ssh & 600 keys",
                "b2": "Check SELinux restorecon",
                "b3": "Test login BEFORE locking",
            },
            {
                "title": "3. Lock & Defend",
                "sub": "sshd_config.d + UFW",
                "b1": "Override 50-cloud-init.conf",
                "b2": "Run sshd -t & sshd -T check",
                "b3": "Reload ssh + Fail2Ban/UFW",
            },
        ],
        "diagram_title": "Zero-Lockout Ed25519 SSH Migration & Hardening Pipeline",
        "diagram_subtitle": "How to enforce key-only SSH on Linux servers without losing access to cloud VPS or LAN boxes",
        "diagram_steps": [
            {
                "title": "1. Generate Key",
                "line1": "Run ssh-keygen -t ed25519",
                "line2": "Add strong passphrase (-a)",
                "metric": "68-Char Compact Key",
            },
            {
                "title": "2. Copy & Verify",
                "line1": "Set 700/600 permissions",
                "line2": "Test key login in Tab #2",
                "metric": "Keep Tab #1 Connected",
            },
            {
                "title": "3. Drop-In Config",
                "line1": "Set PasswordAuth no in .d/",
                "line2": "Validate sshd -t & sshd -T",
                "metric": "Beats Cloud-Init Trap",
            },
            {
                "title": "4. Reload & Guard",
                "line1": "systemctl reload ssh",
                "line2": "Enable UFW limit + Fail2Ban",
                "metric": "Zero Brute-Force Risk",
            },
        ],
        "diagram_takeaway": "Test your key in a second SSH tab and run sshd -t before disabling PasswordAuthentication.",
        "faq": [
            {
                "title": "Why should I choose Ed25519 instead of RSA 2048 or RSA 4096 for SSH keys?",
                "description": "Ed25519 uses twisted Edwards curve cryptography that provides stronger security than RSA-3072, generates tiny 68-character public keys that sign/verify orders of magnitude faster, and avoids OpenSSH deprecation issues affecting older SHA-1 RSA signatures. Every modern Linux, macOS, and Windows 11 OpenSSH client supports Ed25519 natively."
            },
            {
                "title": "Why does SSH still ask for a password after I set PasswordAuthentication no in /etc/ssh/sshd_config?",
                "description": "On Ubuntu 22.04/24.04 and Debian cloud VPS images, OpenSSH includes /etc/ssh/sshd_config.d/*.conf first (or overrides via 50-cloud-init.conf containing PasswordAuthentication yes). First-match-wins semantics in OpenSSH mean an earlier drop-in file overrides edits at the bottom of sshd_config. Always inspect effective rules with sudo sshd -T."
            },
            {
                "title": "What is the difference between systemctl reload ssh and systemctl restart ssh?",
                "description": "Reloading asks the running sshd daemon to re-read its validated configuration for new incoming connections while leaving existing active SSH sessions untouched. Always run sudo sshd -t first so a typo never breaks sshd, and keep your original admin terminal open while testing a brand-new connection."
            },
            {
                "title": "Do I still need Fail2Ban or UFW if password authentication is completely disabled?",
                "description": "Yes, for defense in depth and cleaner logs. Disabling passwords stops brute-force logins immediately, yet automated scanners will still hammer port 22, fill /var/log/auth.log, and consume sshd MaxStartups connection slots. Adding UFW rate limiting or putting SSH behind WireGuard keeps port 22 quiet."
            }
        ],
        "html": r"""
<p class="lead">Leaving password login enabled on an internet-facing Linux VPS, cloud VM, or port-forwarded home server invites thousands of automated brute-force login attempts per hour. Switching to <strong>Ed25519 SSH key authentication</strong> and enforcing <code>PasswordAuthentication no</code> shuts down credential stuffing and dictionary attacks permanently—yet a single rushed misstep during cutover (permissive <code>~/.ssh</code> directory modes, an undetected <code>50-cloud-init.conf</code> override in Ubuntu, an unlabelled SELinux file, or a syntax typo before restarting) can lock you out of your server completely. Follow this zero-lockout deployment workflow using <code>ssh-keygen</code>, <code>sshd -t</code>, drop-in hardening, and Fail2Ban.</p>

<h2>1. Generate an Ed25519 SSH Key Pair on Your Workstation</h2>
<p>Skip legacy RSA-2048 and ECDSA keys. <strong>Ed25519</strong> offers faster handshakes, compact keys, and modern cryptographic resistance without weak-PRNG pitfalls. Run this command on your <em>local laptop or desktop</em> (Linux, macOS Terminal, or Windows 11 PowerShell with built-in OpenSSH):</p>
<pre><code>ssh-keygen -t ed25519 -a 100 -C "workstation-2026" -f ~/.ssh/id_ed25519_homelab</code></pre>
<p>What those flags do:</p>
<ul>
  <li><code>-t ed25519</code>: Selects Curve25519 EdDSA signatures.</li>
  <li><code>-a 100</code>: Increases bcrypt key-derivation rounds on your private key passphrase (making offline brute-forcing of a stolen laptop key dramatically slower).</li>
  <li><code>-f ~/.ssh/id_ed25519_homelab</code>: Saves a dedicated named key pair instead of overwriting a default key used elsewhere (such as for <a href="/social/github-social-profile-commit-email-privacy-ssh-signing-guide">GitHub SSH commit signing</a>).</li>
</ul>
<p><strong>Set a strong passphrase</strong> when prompted, and cache it comfortably in an <a href="/apps/best-local-passwordless-ssh-agent-secret-service-apps-1password-keepassxc-bitwarden">SSH agent like KeePassXC, Bitwarden SSH, or macOS Keychain</a> so you do not retype it every session. If you own a YubiKey or FIDO2 token, you can even bind SSH keys to physical hardware using <code>ssh-keygen -t ed25519-sk</code> as explained in our <a href="/tech/fido2-ctap2-nfc-hardware-token-cryptography-pin-lockout-explained">FIDO2 CTAP2 hardware key guide</a>.</p>

<h2>2. Deploy the Public Key &amp; Lock Down File Permissions</h2>
<p>First, pair your workstation with a <a href="/apps/best-cross-platform-ssh-terminal-apps-putty-alternatives-tabby-wezterm-termius">modern OpenSSH client</a>. On Linux or macOS, copy only the <code>.pub</code> file to your server using <code>ssh-copy-id</code>:</p>
<pre><code>ssh-copy-id -i ~/.ssh/id_ed25519_homelab.pub user@your-server-ip</code></pre>
<p>On Windows PowerShell (where <code>ssh-copy-id</code> is absent), pipe your public key cleanly in one command:</p>
<pre><code>type $env:USERPROFILE\.ssh\id_ed25519_homelab.pub | ssh user@your-server-ip "mkdir -p ~/.ssh &amp;&amp; chmod 700 ~/.ssh &amp;&amp; cat &gt;&gt; ~/.ssh/authorized_keys &amp;&amp; chmod 600 ~/.ssh/authorized_keys"</code></pre>
<p>OpenSSH is notoriously strict about permissions: if <code>~</code>, <code>~/.ssh</code>, or <code>~/.ssh/authorized_keys</code> is group-writable or world-writable, <code>sshd</code> silently refuses the key and falls back to password prompts. Verify permissions on the server:</p>
<pre><code>chmod 700 ~/.ssh
chmod 600 ~/.ssh/authorized_keys
ls -ld ~ ~/.ssh ~/.ssh/authorized_keys</code></pre>
<p><em>Fedora / RHEL / AlmaLinux / Rocky Note:</em> If SELinux is enforcing and you created <code>~/.ssh</code> manually, restore its security context or <code>sshd</code> will reject the key:<br />
<code>restorecon -Rv ~/.ssh</code></p>

<h2>3. Simplify Logins With a Local <code>~/.ssh/config</code> Alias</h2>
<p>Create or edit <code>~/.ssh/config</code> on your workstation so SSH picks the exact Ed25519 key automatically without trying every key in your agent:</p>
<pre><code>Host homelab
    HostName 192.168.1.50
    User aditya
    Port 22
    IdentityFile ~/.ssh/id_ed25519_homelab
    IdentitiesOnly yes
    ServerAliveInterval 30
    ServerAliveCountMax 3</code></pre>
<p>Adding <code>ServerAliveInterval 30</code> prevents NAT routers and hotel firewalls from silently dropping idle admin connections while you edit configs. If your setup routes through an intermediate jump host or bastion server before reaching private LAN nodes, add <code>ProxyJump bastion</code> instead of copying private keys onto intermediate machines—your Ed25519 key stays strictly on your local laptop while authenticating end-to-end across both hops.</p>
<p>Verify key-based login works <strong>without</strong> entering your Linux account password (you should only be prompted for the key's passphrase, if not cached):</p>
<pre><code>ssh -o PubkeyAuthentication=yes -o PasswordAuthentication=no homelab</code></pre>
<p>If that command drops you cleanly into a shell, your key pipeline is verified.</p>

<figure class="my-6"><img src="/posts/how-to-set-up-ssh-key-authentication-ed25519-disable-password-login-linux-diagram.svg" alt="Four-stage Ed25519 SSH authentication pipeline showing key generation, chmod 700/600 deployment, dual-session sshd -t validation, and Fail2Ban UFW protection" width="1200" height="460" /><figcaption>Zero-lockout SSH hardening workflow: generate an Ed25519 key, lock ~/.ssh permissions, keep one admin session open while testing sshd -t and cloud-init overrides, and add UFW plus Fail2Ban defense.</figcaption></figure>

<h2>4. The Golden Rule: Keep a Fallback Shell &amp; Catch <code>sshd_config.d</code> Overrides</h2>
<p><strong>Never</strong> close your working SSH session while editing <code>sshd</code> configuration. Keep <strong>Terminal Window #1</strong> logged in as a safety net with an active <code>sudo -i</code> shell until every test in <strong>Terminal Window #2</strong> succeeds.</p>
<p>Next, beware of the #1 modern Ubuntu/Debian gotcha: OpenSSH uses <strong>first-match-wins</strong> directive parsing, and <code>/etc/ssh/sshd_config</code> starts with <code>Include /etc/ssh/sshd_config.d/*.conf</code>. Cloud images ship <code>/etc/ssh/sshd_config.d/50-cloud-init.conf</code> containing <code>PasswordAuthentication yes</code>—which overrides edits placed at the bottom of <code>/etc/ssh/sshd_config</code>!</p>
<p>Inspect every drop-in file before making changes:</p>
<pre><code>ls -la /etc/ssh/sshd_config.d/
grep -rn "PasswordAuthentication\|KbdInteractiveAuthentication\|PermitRootLogin" /etc/ssh/</code></pre>
<p>Instead of hacking the main vendor file, create a dedicated high-priority drop-in file sorted alphabetically first (<code>00-hardening.conf</code>) so it wins cleanly across OS upgrades:</p>
<pre><code>sudo tee /etc/ssh/sshd_config.d/00-hardening.conf &lt;&lt; 'EOF'
# Enforce Ed25519/Pubkey authentication only
PubkeyAuthentication yes
PasswordAuthentication no
KbdInteractiveAuthentication no
ChallengeResponseAuthentication no
PermitEmptyPasswords no
PermitRootLogin prohibit-password
MaxAuthTries 4
EOF</code></pre>
<p><em>Note:</em> If your cloud provider only logs you in as <code>root</code> initially, keep <code>PermitRootLogin prohibit-password</code> (which allows root key login while blocking root passwords). Once you have verified a regular <code>sudo</code> user with its own <code>authorized_keys</code>, you can tighten that to <code>PermitRootLogin no</code>.</p>

<h2>5. Validate Syntax (<code>sshd -t</code>) &amp; Effective Rules (<code>sshd -T</code>) Before Reloading</h2>
<p>Never reload SSH blind. First check syntax, then print the actual runtime effective configuration merged across all drop-in files:</p>
<pre><code>sudo sshd -t
sudo sshd -T | grep -E "passwordauthentication|kbdinteractiveauthentication|pubkeyauthentication|permitrootlogin"</code></pre>
<p>Confirm the output prints:</p>
<pre><code>pubkeyauthentication yes
passwordauthentication no
kbdinteractiveauthentication no
permitrootlogin prohibit-password</code></pre>
<p>If <code>passwordauthentication</code> still prints <code>yes</code>, one of your <code>/etc/ssh/sshd_config.d/*.conf</code> files or a <code>Match</code> block is winning—check <code>grep -rn PasswordAuthentication /etc/ssh/</code> and remove or override the conflicting file. Only when <code>sshd -t</code> returns zero output and <code>sshd -T</code> matches should you reload the service:</p>
<pre><code># Debian / Ubuntu (service name is ssh on Ubuntu 22.04+, sometimes sshd)
sudo systemctl reload ssh || sudo systemctl reload sshd</code></pre>
<p>Now open <strong>Terminal Window #2</strong> (while leaving Window #1 connected!) and run two verification tests:</p>
<ol>
  <li><strong>Test Key Login:</strong> <code>ssh homelab</code> &rarr; Must succeed cleanly.</li>
  <li><strong>Test Password Rejection:</strong> <code>ssh -o PubkeyAuthentication=no -o PreferredAuthentications=password user@your-server-ip</code> &rarr; Must immediately fail with <code>Permission denied (publickey).</code></li>
</ol>

<h2>6. Add UFW Rate Limiting &amp; Fail2Ban Log Hygiene</h2>
<p>Even with passwords disabled, internet scanners waste CPU cycles opening TCP sockets and bloating system logs. Layer two lightweight defenses—or better yet, place administrative SSH entirely behind a private tunnel as covered in our <a href="/how-to/how-to-set-up-wireguard-vpn-at-home-router-access-lan-securely">WireGuard home VPN setup guide</a>.</p>
<pre><code># UFW connection rate-limiting (blocks >6 connections in 30s per IP)
sudo ufw limit 22/tcp comment 'Rate-limit SSH'
sudo ufw enable
sudo ufw status verbose

# Fail2Ban for Ubuntu 24.04+ (systemd journal backend)
sudo apt update &amp;&amp; sudo apt install -y fail2ban
sudo tee /etc/fail2ban/jail.d/sshd.local &lt;&lt; 'EOF'
[sshd]
enabled = true
backend = systemd
maxretry = 4
bantime = 1h
findtime = 10m
EOF
sudo systemctl enable --now fail2ban
sudo fail2ban-client status sshd</code></pre>

<h2>7. Windows OpenSSH Agent, Non-Standard Ports &amp; Lockout Recovery</h2>
<p>If your primary workstation runs <strong>Windows 11</strong>, enable the native OpenSSH Authentication Agent service once so you are not forced to retype your Ed25519 passphrase on every terminal tab:</p>
<pre><code># Run once in elevated Windows PowerShell
Set-Service -Name ssh-agent -StartupType Automatic
Start-Service ssh-agent
ssh-add $env:USERPROFILE\.ssh\id_ed25519_homelab</code></pre>
<p>Some admins also move SSH off port 22 (for instance, <code>Port 2222</code> inside <code>00-hardening.conf</code>) to cut automated scanner noise by 95%. While port shifting is never a substitute for key authentication, it keeps journal logs cleaner—just remember two strict prerequisites before changing <code>Port</code>: first open the new port in your firewall (<code>sudo ufw allow 2222/tcp</code>) and update SELinux on Fedora/RHEL (<code>sudo semanage port -a -t ssh_port_t -p tcp 2222</code>), and only close port 22 after verifying a successful login on the new port in Tab #2.</p>

<div class="callout">
  <strong>Emergency Recovery If You Already Locked Yourself Out:</strong> Do not panic or wipe your server. Every major VPS provider (Hetzner, DigitalOcean, Vultr, AWS EC2 Serial Console, Linode LISH) and self-hosted hypervisor (Proxmox VNC Console, Raspberry Pi HDMI + USB keyboard) provides an out-of-band serial or KVM console that bypasses SSH networking entirely. Log in locally through that console, check <code>sudo journalctl -u ssh -n 50 --no-pager</code> to read the exact rejection reason (almost always bad <code>~/.ssh</code> permissions, a missing public key line, or a typo in <code>/etc/ssh/sshd_config.d/</code>), fix it, verify with <code>sshd -t</code>, and reload.
</div>

<h3>8. Auditing Ongoing SSH Logs, Hardware FIDO2 Keys &amp; User Scoping</h3>
<p>After deployment, tighten access even further if your server hosts multiple local system accounts (such as database or web service users that should never receive remote shells). Add <code>AllowUsers aditya</code> or <code>AllowGroups sshusers</code> plus <code>AuthenticationMethods publickey</code> inside <code>/etc/ssh/sshd_config.d/00-hardening.conf</code>, then re-run <code>sudo sshd -t</code> before reloading. If you use a YubiKey 5 or Nitrokey for hardware-backed logins, generate a resident FIDO2 key with <code>ssh-keygen -t ed25519-sk -O resident -O verify-required</code>—requiring physical touch and a FIDO2 PIN on every login so even a compromised workstation disk cannot leak an unlocked private key.</p>
<p>Review authentication telemetry periodically to verify only key-based logins succeed and confirm Fail2Ban bans noisy IP ranges cleanly:</p>
<pre><code># Inspect recent accepted and rejected SSH attempts (Ubuntu/Debian/Fedora)
sudo journalctl -u ssh -u sshd --since "24 hours ago" | grep -E "Accepted|Failed|Invalid|Disconnected"

# Verify active authorized keys per user and check host key fingerprints
cat ~/.ssh/authorized_keys
ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub</code></pre>
<p>Record your server's <code>ssh_host_ed25519_key.pub</code> SHA-256 fingerprint once right after provisioning. Whenever you connect from a new workstation or after a VPN change, comparing that fingerprint defeats man-in-the-middle host-key spoofing. Keep a backup Ed25519 key (or secondary FIDO2 token) stored safely in an encrypted vault alongside your primary workstation key so losing a single laptop never cuts off access to your production servers.</p>

<h2>9. SSH Key &amp; Lockout Troubleshooting Matrix</h2>
<table>
  <thead>
    <tr>
      <th>Error / Symptom</th>
      <th>Root Cause</th>
      <th>Diagnostic Command</th>
      <th>Verified Fix</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Server ignores key &amp; asks password</strong></td>
      <td><code>~/.ssh</code> or <code>authorized_keys</code> permissions too open</td>
      <td><code>ssh -vvv homelab</code> + server <code>ls -ld ~ ~/.ssh</code></td>
      <td><code>chmod 700 ~/.ssh &amp;&amp; chmod 600 ~/.ssh/authorized_keys</code></td>
    </tr>
    <tr>
      <td><strong><code>PasswordAuthentication no</code> ignored</strong></td>
      <td><code>50-cloud-init.conf</code> parsed first in <code>.d/</code></td>
      <td><code>sudo sshd -T | grep passwordauthentication</code></td>
      <td>Put settings in <code>/etc/ssh/sshd_config.d/00-hardening.conf</code></td>
    </tr>
    <tr>
      <td><strong>Too many authentication failures</strong></td>
      <td>SSH agent offers 6+ keys before right key</td>
      <td><code>ssh -v homelab</code> shows offered identities</td>
      <td>Set <code>IdentitiesOnly yes</code> in <code>~/.ssh/config</code></td>
    </tr>
    <tr>
      <td><strong>Key rejected on Fedora / RHEL only</strong></td>
      <td>Missing SELinux <code>ssh_home_t</code> context</td>
      <td><code>ls -Z ~/.ssh/authorized_keys</code></td>
      <td>Run <code>restorecon -Rv ~/.ssh</code></td>
    </tr>
    <tr>
      <td><strong><code>sshd -t</code> fails after edit</strong></td>
      <td>Typo or deprecated directive name</td>
      <td><code>sudo sshd -t</code> prints exact line number</td>
      <td>Fix line in Window #1 before reloading daemon</td>
    </tr>
  </tbody>
</table>
""",
    },
    {
        "id": 631,
        "slug": "how-to-fix-monitor-blurry-text-scaling-cleartype-fractional-dpi-windows-linux",
        "title": "How to Fix Blurry Text and Fuzzy Apps on 1440p and 4K Monitors (Windows & Linux 2026)",
        "metaTitle": "Fix Blurry Text & Fractional DPI Scaling on Windows 11 & Linux",
        "metaDescription": "Fix blurry Windows 11 125%/150% DPI apps, OLED ClearType color fringing, MacType rendering, and fuzzy Electron/XWayland apps on Linux Wayland scaling.",
        "metaKeywords": "fix blurry text windows 11 scaling 125 150, windows 11 dpi scaling override blurry apps, qd-oled woled cleartype color fringing fix, linux wayland fractional scaling blurry electron, xwayland-native-scaling gnome kde, ozone-platform-hint auto vscode discord, cttune cleartype windows 11",
        "description": "Eliminate fuzzy app windows, washed-out fonts, and purple or green OLED text fringing on 1440p and 4K monitors across both Windows 11 and Linux Wayland. Modern fractional DPI scaling at 125%, 150%, or 175% routinely forces legacy Win32 desktop utilities and Linux XWayland programs—including VS Code, Discord, Slack, and older installers—through blurry bitmap upscaling or 2x downsampling. Meanwhile, Windows ClearType assumes flat RGB LCD stripes, creating severe color halos on triangular QD-OLED and RWBG WOLED subpixels. Follow these per-app DPI overrides, ClearType and MacType adjustments, chroma 4:4:4 checks, and native Wayland Ozone flags for razor-sharp typography.",
        "excerpt": "Upgrading to a crisp 27-inch 1440p or 4K monitor only to see fuzzy legacy apps, uneven multi-monitor fonts, or green-and-magenta color fringing around black text is a classic scaling pipeline mismatch. On Windows 11, 125% or 150% DPI scaling upscales non-DPI-aware Win32 apps as blurred bitmaps, while RGB ClearType clashes with triangular QD-OLED and RWBG WOLED subpixels. On Linux Wayland, fractional scaling downsamples XWayland apps unless native scaling and Chromium/Electron Ozone flags are enabled. Fix every layer step by step with Windows DPI overrides, ClearType/MacType tweaks, and native Wayland flags.",
        "publishedAt": "2026-12-08T04:10:00.000Z",
        "updatedAt": "2026-12-08T04:10:00.000Z",
        "category": CATEGORY,
        "tags": ["Display Scaling", "Windows 11", "Linux Wayland", "ClearType", "OLED"],
        "author": ADITYA,
        "altImage": "Four-stage high-DPI display fix diagram covering native resolution timing, Windows 11 per-app DPI overrides, OLED ClearType tuning, and Wayland native Ozone flags",
        "svg_badge": "SHARP DISPLAY SCALING",
        "svg_title_1": "Fix Blurry Text & Fractional",
        "svg_title_2": "DPI on Windows 11 & Linux",
        "svg_sub_1": "Stop Win32 bitmap upscaling, eliminate QD-OLED/WOLED color fringing,",
        "svg_sub_2": "and enable native Wayland scaling for Electron, VS Code, and Chrome.",
        "svg_cards": [
            {
                "title": "1. Windows 11 DPI",
                "sub": "Win32 Override Fix",
                "b1": "Fix blurry apps toggle ON",
                "b2": "Compatibility High DPI override",
                "b3": "Use Application vs Sys Enhanced",
            },
            {
                "title": "2. Subpixel & OLED",
                "sub": "ClearType & MacType",
                "b1": "Tune cttune.exe per monitor",
                "b2": "Disable RGB on QD-OLED/WOLED",
                "b3": "Grayscale AA stops color halo",
            },
            {
                "title": "3. Wayland Native",
                "sub": "Kill XWayland Blur",
                "b1": "GNOME xwayland-native-scaling",
                "b2": "KDE Plasma App-controlled DPI",
                "b3": "Electron --ozone-platform=auto",
            },
        ],
        "diagram_title": "High-DPI Sharp Text Pipeline for Windows 11 & Linux Wayland",
        "diagram_subtitle": "Fix bitmap upscaling, OLED subpixel fringing, and blurry XWayland Electron windows",
        "diagram_steps": [
            {
                "title": "1. Signal & Cable",
                "line1": "Verify native 1440p/4K EDID",
                "line2": "Force RGB 4:4:4 Full Range",
                "metric": "Stops Chroma Subsampling",
            },
            {
                "title": "2. Windows DPI",
                "line1": "Use System (Enhanced) mode",
                "line2": "Fix legacy Win32 GDI apps",
                "metric": "Re-Renders Vector Fonts",
            },
            {
                "title": "3. OLED Subpixels",
                "line1": "Tune cttune.exe or MacType",
                "line2": "Switch QD-OLED to Grayscale",
                "metric": "Eliminates Color Fringing",
            },
            {
                "title": "4. Wayland Ozone",
                "line1": "Enable XWayland native scale",
                "line2": "Set ELECTRON_OZONE_PLATFORM",
                "metric": "1:1 Crisp Linux Apps",
            },
        ],
        "diagram_takeaway": "Force RGB 4:4:4 chroma first, override Win32 DPI per app, and run Electron natively.",
        "faq": [
            {
                "title": "Why are some apps crystal clear at 150% scaling in Windows 11 while older installers look blurry?",
                "description": "Windows 11 lets DPI-aware frameworks (UWP, WinUI 3, modern Chromium, Qt 6) render natively at 150% pixel density. Legacy Win32/GDI apps declare themselves DPI-unaware, so the Desktop Window Manager renders them at 100% (96 DPI) into an offscreen buffer and stretches that bitmap up by 1.5x. Enabling System (Enhanced) in High DPI Settings forces GDI text primitives to re-rasterize crisply."
            },
            {
                "title": "Why does text look outlined in pink and green fringes on my new QD-OLED or WOLED monitor?",
                "description": "Windows ClearType assumes a horizontal Red-Green-Blue (RGB) LCD stripe layout. QD-OLED monitors use a triangular RGB subpixel arrangement and LG WOLED panels use RWBG stripes, causing ClearType's subpixel color shifts to spill onto adjacent pixels as pink top edges and green bottom edges. Tuning ClearType off (grayscale antialiasing) or using MacType grayscale profiles removes the color halo."
            },
            {
                "title": "Why do VS Code, Discord, and Slack look blurry at 125% or 150% scaling on Ubuntu/Fedora Wayland?",
                "description": "By default, Electron and older Chromium builds run through XWayland instead of native Wayland. Under fractional scaling, compositors render X11 windows at 1x and stretch them—or render at 2x and downsample—creating mushy text. Setting ELECTRON_OZONE_PLATFORM_HINT=auto or passing --ozone-platform-hint=auto switches them to native Wayland rendering."
            },
            {
                "title": "Should I use HDMI 4:2:0 chroma subsampling or DisplayPort RGB 4:4:4 for sharp text?",
                "description": "Never use YCbCr 4:2:2 or 4:2:0 on a desktop monitor if avoidable. Chroma subsampling halves horizontal color resolution, turning thin 1-pixel colored fonts and IDE syntax highlighting fuzzy. Always select RGB 4:4:4 Full Dynamic Range in NVIDIA Control Panel, AMD Adrenalin, or Intel Graphics Command Center."
            }
        ],
        "html": r"""
<p class="lead">Nothing spoils a crisp 27-inch 1440p or 32-inch 4K monitor upgrade faster than <strong>blurry app windows, fuzzy text at 125% or 150% fractional scaling</strong>, or neon green-and-magenta color fringing around dark fonts. Whenever fractional DPI scaling collides with DPI-unaware Win32 desktop software, chroma-subsampled HDMI signals, <a href="/tech/display-subpixel-layout-rgb-stripe-pentile-diamond-cleartype-explained">non-standard QD-OLED and WOLED subpixel layouts</a>, or Linux XWayland downsampling, desktop compositors stretch low-resolution bitmaps instead of rasterizing native vector glyphs. Follow this cross-platform diagnostic guide covering Windows 11 per-app DPI overrides, ClearType and MacType subpixel fixes, and native Wayland Electron/Chrome flags to restore sharp text everywhere.</p>

<h2>1. Pre-Check: Eliminate Chroma Subsampling &amp; Non-Native Signal Blur First</h2>
<p>Before tweaking OS scaling, verify that your GPU is not sending a compressed color signal or scaling the desktop resolution at the monitor hardware level—a frequent culprit over older HDMI 1.4/2.0 cables at 4K 60Hz+ or 1440p 144Hz+. Learn how display links negotiate timings in our <a href="/how-to/how-to-fix-hdmi-no-signal-black-screen-refresh-rate-edid-handshake">EDID and cable bandwidth troubleshooting guide</a>.</p>
<ul>
  <li><strong>Confirm Native Resolution:</strong> In Windows <strong>Settings &rarr; System &rarr; Display &rarr; Display resolution</strong> (or Linux Display Settings), select the exact native panel dimensions (e.g., <code>2560 x 1440</code> or <code>3840 x 2160</code>). Never lower resolution to make UI elements bigger; keep resolution native and adjust <strong>Scale</strong> instead.</li>
  <li><strong>Enforce RGB 4:4:4 (Never YCbCr 4:2:0):</strong> Open <strong>NVIDIA Control Panel &rarr; Change resolution &rarr; Use NVIDIA color settings</strong> (or <strong>AMD Software &rarr; Display &rarr; Pixel Format</strong>) and force <strong>RGB</strong> with <strong>Full</strong> output dynamic range. Chroma 4:2:0 halves color resolution and smears thin colored IDE text instantly.</li>
  <li><strong>Check Monitor Sharpness Slider:</strong> Many gaming monitors ship with artificial <em>Sharpness</em> or <em>Super Resolution</em> set above default (creating white ringing halos around black letters). Reset Sharpness to its neutral zero/50% baseline and verify panel health with <a href="/apps/best-color-calibration-monitor-testing-displaycal-utilities">monitor diagnostic test patterns</a>.</li>
</ul>

<h2>2. Fix Blurry Legacy Apps on Windows 11 (125%, 150%, 175% Scaling)</h2>
<p>Windows 11 handles modern UWP, WinUI, and updated browsers cleanly, yet older installers, MMCs (<code>devmgmt.msc</code>, <code>services.msc</code>), Java Swing utilities, and legacy Win32 tools declare themselves <em>DPI-unaware</em>. Windows draws them at 96 DPI (100%) and stretches the bitmap to 150%, creating instant blur—especially when dragging windows between a 4K laptop screen and a 1080p/1440p external monitor.</p>

<h3>Step A: Enable Windows 11 Automatic DPI Blur Correction</h3>
<ol>
  <li>Open <strong>Settings &rarr; System &rarr; Display &rarr; Scale</strong> (click the little arrow next to Scale).</li>
  <li>Toggle <strong>Let Windows try to fix apps so they're not blurry</strong> to <strong>ON</strong>.</li>
  <li>If you changed scaling recently without signing out, click <strong>Sign out</strong> and sign back in—Windows explorer and tray icons cache DPI metrics at login and stay fuzzy until a fresh session starts.</li>
</ol>

<h3>Step B: Apply Per-App High DPI Scaling Overrides</h3>
<p>When a specific desktop program stays blurry even after signing out, override its DPI behavior manually:</p>
<ol>
  <li>Right-click the app's shortcut or <code>.exe</code> file (or find its executable via <strong>Task Manager &rarr; Right-click &rarr; Open file location</strong>).</li>
  <li>Select <strong>Properties &rarr; Compatibility</strong> tab &rarr; click <strong>Change high DPI settings</strong>.</li>
  <li>Check <strong>Override high DPI scaling behavior</strong> and choose one of two modes under <em>Scaling performed by</em>:
    <ul>
      <li><strong>System (Enhanced):</strong> Best first choice for classic Win32/GDI apps (Device Manager, older Steam installers, legacy accounting tools). Windows re-renders GDI fonts and dialogs sharply at the monitor's native DPI while scaling non-vector icons cleanly.</li>
      <li><strong>Application:</strong> Use this for cross-platform apps (Java/Qt/older games) that actually know how to scale when Windows stops stretching them. If everything turns microscopic, switch back to <em>System (Enhanced)</em>.</li>
    </ul>
  </li>
</ol>

<h3>Step C: Avoid Custom Scaling Numbers &amp; Mixed-Monitor DPI Drift</h3>
<p>Inside <strong>Settings &rarr; System &rarr; Display &rarr; Scale</strong>, avoid typing a manual <em>Custom scaling</em> value (which forces Windows into legacy XP-style global DPI scaling across every monitor simultaneously, breaking crisp per-monitor scaling when you plug in a projector or second display). Instead, pick standard per-monitor presets (<code>100%</code>, <code>125%</code>, <code>150%</code>, <code>175%</code>, <code>200%</code>). If you pair a 150%-scaled 14-inch laptop screen with a 100%-scaled 27-inch 1440p monitor, always make your primary work monitor the <strong>Main display</strong>—Windows anchors legacy Win32 DPI context to whichever display sits as Main at sign-in.</p>
<p>For stubborn Java desktop utilities (older JetBrains plugins, Burp Suite, or STM32 Cube utilities), force crisp JVM scaling by appending <code>-Dsun.java2d.uiScale.enabled=true</code> to the app's VM options rather than letting DWM stretch the window.</p>

<figure class="my-6"><img src="/posts/how-to-fix-monitor-blurry-text-scaling-cleartype-fractional-dpi-windows-linux-diagram.svg" alt="Four-stage Windows 11 and Linux Wayland sharp text workflow showing RGB 4:4:4 verification, Win32 High DPI override, OLED ClearType grayscale fixes, and Wayland Ozone flags" width="1200" height="460" /><figcaption>Cross-platform sharpness pipeline: lock native RGB 4:4:4 signal first, override Windows 11 GDI scaling with System (Enhanced), switch OLED monitors off RGB ClearType, and run Linux Electron/Chrome apps natively on Wayland.</figcaption></figure>

<h2>3. ClearType Tuner &amp; Eliminating OLED Subpixel Color Fringing</h2>
<p>Even at 100% scaling, text can look uneven or fringed with pink/green shadows if Windows ClearType mismatches your monitor's physical subpixels—an increasingly common headache on 27-inch and 32-inch <strong>QD-OLED</strong> (triangular RGB) and <strong>LG WOLED</strong> (RWBG stripe) monitors.</p>

<h3>Option A: Tune ClearType on Standard RGB LCD Monitors</h3>
<ol>
  <li>Press <code>Win + R</code>, type <code>cttune.exe</code>, and press <strong>Enter</strong>.</li>
  <li>Keep <strong>Turn on ClearType</strong> checked, select each monitor individually, and pick the sharpest-looking text sample across all five steps.</li>
</ol>

<h3>Option B: Fix QD-OLED &amp; WOLED Color Fringing (Grayscale Antialiasing)</h3>
<p>ClearType's RGB subpixel rendering shifts red, green, and blue subpixels horizontally assuming a flat LCD RGB stripe. On triangular QD-OLED or 4-subpixel WOLED panels, those subpixel offsets create unmistakable pink/magenta top edges and green bottom edges on small UI fonts. You can minimize this in two ways:</p>
<ul>
  <li><strong>Quick Test (Disable ClearType):</strong> Run <code>cttune.exe</code> and <strong>uncheck Turn on ClearType</strong>. Windows reverts to pure grayscale antialiasing, eliminating color fringing immediately (though thin fonts in legacy GDI dialogs may look slightly jagged at 100% scaling).</li>
  <li><strong>Superior Fix (MacType Grayscale Profile):</strong> Install the open-source <strong>MacType</strong> renderer in Service/Registry mode with a dedicated <em>Grayscale / No-Subpixel</em> profile (popular in OLED communities alongside <a href="/tech/oled-burn-in-pixel-shifting-tft-compensation-tandem-oled-physics">OLED panel longevity settings</a>). MacType uses FreeType grayscale hinting across DirectWrite/GDI without RGB color bleed. You can also test crisp high-DPI typefaces with <a href="/apps/best-open-source-font-manager-preview-apps-windows-mac-linux-fontbase">open-source font preview managers</a>.</li>
</ul>

<h2>4. Fix Blurry Text Under Linux Wayland Fractional Scaling (125% / 150%)</h2>
<p>On Linux (Ubuntu 24.04/26.04, Fedora Workstation, Arch), Wayland fractional scaling is sharp for native GTK4 and Qt6 apps—but historically turned every X11/XWayland app (VS Code, Discord, Slack, Obsidian, Steam, JetBrains IDEs) into blurry soup because XWayland rendered at 100% and let the compositor stretch the pixels.</p>

<h3>Enable Native XWayland Scaling on GNOME &amp; KDE Plasma</h3>
<ul>
  <li><strong>GNOME (Ubuntu 24.04+ / Fedora 41+):</strong> Enable both fractional scaling and the modern <code>xwayland-native-scaling</code> experimental flag so XWayland apps render at native framebuffer density instead of upscaling:
<pre><code>gsettings set org.gnome.mutter experimental-features "['scale-monitor-framebuffer', 'xwayland-native-scaling']"</code></pre>
    Log out and back in for the Mutter compositor flag to take effect.</li>
  <li><strong>KDE Plasma 6:</strong> Open <strong>System Settings &rarr; Display &amp; Monitor &rarr; Display Configuration</strong>, set your fractional scale (e.g., 125% or 150%), and under <strong>Legacy applications (X11)</strong> select <strong>Apply scaling themselves</strong> instead of <em>Scaled by the system</em>.</li>
</ul>

<h3>Force Chromium &amp; Electron Apps Onto Native Wayland (Ozone Flags)</h3>
<p>Even with XWayland fixes, running Chrome, Brave, VS Code, Obsidian, Discord, or Slack natively via Wayland Ozone delivers noticeably sharper subpixel-aware text and zero fractional blur. Add this global environment variable to <code>~/.config/environment.d/wayland.conf</code> (or <code>/etc/environment</code>):</p>
<pre><code>mkdir -p ~/.config/environment.d
cat &lt;&lt; 'EOF' &gt; ~/.config/environment.d/wayland.conf
ELECTRON_OZONE_PLATFORM_HINT=auto
NIXOS_OZONE_WL=1
EOF</code></pre>
<p>For Chromium/Edge/Brave and Electron apps that ignore the environment variable, create flag files in <code>~/.config/</code>:</p>
<pre><code>echo "--ozone-platform-hint=auto" &gt;&gt; ~/.config/chromium-flags.conf
echo "--ozone-platform-hint=auto" &gt;&gt; ~/.config/code-flags.conf
echo "--ozone-platform-hint=auto" &gt;&gt; ~/.config/electron-flags.conf</code></pre>
<p>Confirm an app switched off XWayland by opening <strong>Chrome/VS Code &rarr; DevTools</strong> or running <code>xeyes</code> / <code>xlsclients</code> in terminal—if the window no longer appears in <code>xlsclients</code>, it is rendering natively at crisp 1:1 Wayland DPI.</p>

<h3>Flatpak Apps &amp; Qt5/Qt6 Environment Variables on Linux</h3>
<p>If you install Discord, Obsidian, Slack, or Steam via <strong>Flatpak</strong>, your host <code>~/.config/environment.d/</code> variables are sandboxed out by default. Grant native Wayland socket and Ozone access cleanly using <code>flatpak override</code> (or the Flatseal GUI):</p>
<pre><code>flatpak override --user --socket=wayland --env=ELECTRON_OZONE_PLATFORM_HINT=auto com.discordapp.Discord
flatpak override --user --socket=wayland --env=ELECTRON_OZONE_PLATFORM_HINT=auto md.obsidian.Obsidian</code></pre>
<p>For older Qt5 applications ignoring GNOME scaling, verify <code>QT_AUTO_SCREEN_SCALE_FACTOR=1</code> and <code>QT_ENABLE_HIGHDPI_SCALING=1</code> are exported in your session environment. Legacy X11 toolkits (Tkinter, Motif, Wine GUIs, and older Xpdf viewers) also read <code>Xft.dpi</code> from <code>~/.Xresources</code>; setting <code>Xft.dpi: 144</code> (for 150% scaling) and running <code>xrdb -merge ~/.Xresources</code> at login prevents tiny 96-DPI fonts inside XWayland windows.</p>
<p>On Windows 11, if you want to verify whether a specific executable is truly <em>Per-Monitor v2 DPI-aware</em> versus relying on DWM bitmap stretching, open <strong>Sysinternals Process Explorer</strong>, right-click the column header &rarr; <strong>Select Columns &rarr; Process Image &rarr; DPI Awareness</strong>. Any app listed as <em>Unaware</em> will look blurry at 125%/150% until you apply the <strong>System (Enhanced)</strong> compatibility override above. Also check whether Windows <strong>HDR</strong> is inadvertently toggled on for an SDR-only or low-contrast monitor—Windows maps SDR desktop white levels poorly under uncalibrated HDR, lowering text contrast until you run the <strong>Windows HDR Calibration</strong> app or disable HDR for coding and reading.</p>
<p>Finally, inside MacType on Windows 11, always add anti-cheat games (Valorant, EasyAntiCheat, BattlEye) to MacType's <code>[UnloadDll]</code> exclusion list so font-hooking DLLs never trigger anti-cheat warnings, and re-run <code>cttune.exe</code> whenever you swap DisplayPort monitors or switch between SDR and HDR desktop modes. On GNOME Linux, if you ever want to revert experimental fractional scaling back to clean integer 100%/200% defaults, run <code>gsettings reset org.gnome.mutter experimental-features</code> and log back in.</p>

<h2>5. Display Sharpness Matrix: Matching Symptom to Exact Fix</h2>
<table>
  <thead>
    <tr>
      <th>Platform &amp; App Type</th>
      <th>Visual Symptom</th>
      <th>Underlying Cause</th>
      <th>Exact Configuration Fix</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Any OS (HDMI / DP)</strong></td>
      <td>Colored text looks smeared or fuzzy globally</td>
      <td>YCbCr 4:2:0 / 4:2:2 chroma subsampling</td>
      <td>Force <strong>RGB 4:4:4 Full</strong> in GPU control panel</td>
    </tr>
    <tr>
      <td><strong>Windows 11 Legacy Win32</strong></td>
      <td>Whole app window looks stretched &amp; soft</td>
      <td>DWM 1x bitmap upscaling at 125%/150%</td>
      <td>Properties &rarr; Compatibility &rarr; <strong>System (Enhanced)</strong></td>
    </tr>
    <tr>
      <td><strong>Windows 11 on QD-OLED / WOLED</strong></td>
      <td>Pink/green fringes on black text edges</td>
      <td>ClearType RGB stripe offset mismatch</td>
      <td>Uncheck ClearType or use <strong>MacType Grayscale</strong></td>
    </tr>
    <tr>
      <td><strong>Linux GNOME / KDE X11 Apps</strong></td>
      <td>Blur at 125%/150% fractional scaling</td>
      <td>XWayland compositor bitmap stretch</td>
      <td><code>xwayland-native-scaling</code> (GNOME) or Plasma 6 toggle</td>
    </tr>
    <tr>
      <td><strong>Linux Electron / Chromium</strong></td>
      <td>Blurry VS Code, Discord, Chrome under Wayland</td>
      <td>Defaulting to XWayland backend</td>
      <td>Set <code>ELECTRON_OZONE_PLATFORM_HINT=auto</code></td>
    </tr>
  </tbody>
</table>
""",
    },
]


if __name__ == "__main__":
    check_svg_limits(POSTS)
    errs = check_meta_and_word_counts(POSTS)
    if errs:
        sys.exit(1)
    save_batch(POSTS, PLANNED_ROUTES)
