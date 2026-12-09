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
        if not (50 <= len(p["metaTitle"]) <= 68): errs.append(f"{pid} metaTitle len {len(p['metaTitle'])} not in 50-68")
        if not (145 <= len(p["metaDescription"]) <= 160): errs.append(f"{pid} metaDescription len {len(p['metaDescription'])}")
        desc_w = len(strip_tags(p["description"]).split())
        exc_w = len(strip_tags(p["excerpt"]).split())
        m_first_p = re.search(r"<p[^>]*>([\s\S]*?)</p>", p["html"])
        first_p_w = len(strip_tags(m_first_p.group(1)).split()) if m_first_p else 0
        total_w = count_words(p["html"])
        print(f"Pre-check #{pid}: desc={desc_w}w, excerpt={exc_w}w, first_p={first_p_w}w, total={total_w}w, metaTitle={len(p['metaTitle'])}c, metaDesc={len(p['metaDescription'])}c")
        if not (90 <= desc_w <= 105): errs.append(f"{pid} description words {desc_w} out of 90-105")
        if not (90 <= exc_w <= 105): errs.append(f"{pid} excerpt words {exc_w} out of 90-105")
        if not (90 <= first_p_w <= 115): errs.append(f"{pid} first <p> words {first_p_w} out of 90-115")
        if total_w < 1660: errs.append(f"{pid} total html words {total_w} < 1660")
    if errs:
        print("META/WORD ERRORS:\n" + "\n".join(errs))
    return errs


POSTS = [
    {
        "id": 672,
        "slug": "how-to-fix-windows-11-black-screen-cursor-only-explorer-ddu-gpu-driver",
        "title": "How to Fix Windows 11 Black Screen With Cursor Only: Explorer, DDU & GPU Driver Recovery",
        "metaTitle": "Fix Windows 11 Black Screen With Cursor Only: DDU & Explorer",
        "metaDescription": "Fix Windows 11 black screen showing only a cursor after login or GPU updates via Win+Ctrl+Shift+B, Task Manager explorer.exe, Safe Mode DDU, and Registry.",
        "metaKeywords": "windows 11 black screen cursor only, win ctrl shift b gpu reset, explorer.exe black screen after login, display driver uninstaller safe mode, appreadiess black screen hang, winlogon shell userinit registry, wddm driver crash recovery, windows update gpu driver rollback",
        "description": "Fix a Windows 11 black screen showing only a movable mouse cursor after boot, sign-in, or a broken GPU driver update without wiping your PC or losing personal data. This step-by-step recovery guide covers instant WDDM display stack resets with Win+Ctrl+Shift+B, restarting explorer.exe via Task Manager, and disconnecting phantom secondary displays. You will also learn how to diagnose hanging AppReadiness services after cumulative updates, verify Winlogon Shell and Userinit Registry entries, disable corrupt Fast Startup caching, and perform a clean Safe Mode GPU wipe using Display Driver Uninstaller while blocking Windows Update from auto-reinstalling the same faulty driver.",
        "excerpt": "Booting into a Windows 11 black screen with nothing but a movable mouse cursor signals that the kernel and input subsystem are alive while either Desktop Window Manager, your WDDM graphics driver, or explorer.exe failed to initialize. Before forcing destructive hard shutdowns or reinstalling Windows, follow this structured triage path. We walk through instant GPU driver restarts via Win+Ctrl+Shift+B, launching explorer.exe through Ctrl+Shift+Esc Task Manager, resolving AppReadiness service stalls, auditing Winlogon Shell and Userinit Registry values, and wiping corrupted NVIDIA, AMD, or Intel drivers in Safe Mode with Display Driver Uninstaller.",
        "publishedAt": "2026-12-09T08:50:00.000Z",
        "updatedAt": "2026-12-09T08:50:00.000Z",
        "category": CATEGORY,
        "tags": ["Windows 11", "Black Screen", "GPU Driver", "DDU", "Troubleshooting"],
        "author": ADITYA,
        "altImage": "Four-stage Windows 11 black screen with cursor recovery pipeline covering WDDM GPU reset, explorer.exe restart, AppReadiness and Winlogon audit, and Safe Mode DDU clean install",
        "svg_badge": "WINDOWS 11 RECOVERY",
        "svg_title_1": "Windows 11 Black Screen Fix",
        "svg_title_2": "Cursor Only, Explorer & DDU",
        "svg_sub_1": "Recover a blank desktop after login or GPU updates with WDDM resets,",
        "svg_sub_2": "Task Manager shell restarts, AppReadiness fixes, and Safe Mode DDU.",
        "svg_cards": [
            {
                "title": "Instant Triage",
                "sub": "Reset WDDM & Shell",
                "b1": "Win+Ctrl+Shift+B GPU reset",
                "b2": "Ctrl+Shift+Esc Task Manager",
                "b3": "Restart explorer.exe cleanly",
            },
            {
                "title": "OS & Registry",
                "sub": "Fix Login Stall Loops",
                "b1": "Tame hung AppReadiness svc",
                "b2": "Verify Winlogon Shell value",
                "b3": "Check Userinit trailing comma",
            },
            {
                "title": "Safe Mode DDU",
                "sub": "Clean Driver Reinstall",
                "b1": "Boot WinRE Safe Mode (F4)",
                "b2": "Block Windows Update driver",
                "b3": "Install verified WHQL GPU",
            },
        ],
        "diagram_title": "Windows 11 Black Screen (Cursor Only) Triage & Recovery Flow",
        "diagram_subtitle": "Isolating WDDM GPU hangs, missing explorer.exe shells, and post-update AppReadiness delays",
        "diagram_steps": [
            {
                "title": "1. Display Reset",
                "line1": "Press Win+Ctrl+Shift+B and",
                "line2": "Win+P to test phantom screens",
                "metric": "Rebuilds WDDM Surface",
            },
            {
                "title": "2. Shell Launch",
                "line1": "Open Ctrl+Shift+Esc and run",
                "line2": "explorer.exe from File menu",
                "metric": "Restores Desktop UI",
            },
            {
                "title": "3. Service & Reg",
                "line1": "Audit AppReadiness delays",
                "line2": "and Winlogon Shell/Userinit",
                "metric": "Clears Login Stalls",
            },
            {
                "title": "4. Safe Mode DDU",
                "line1": "Wipe broken GPU drivers",
                "line2": "offline & block auto-push",
                "metric": "Clean WHQL Recovery",
            },
        ],
        "diagram_takeaway": "A live cursor proves Windows booted; fix WDDM, explorer.exe, or GPU drivers in order.",
        "faq": [
            {
                "title": "Why can I still move my mouse cursor on a Windows 11 black screen?",
                "description": "Because the Windows kernel, USB/PS2 HID input stack, and hardware cursor overlay are still running. The black screen happens one layer higher: either Desktop Window Manager (dwm.exe) and your WDDM GPU driver failed to draw the desktop frame buffer, or Winlogon never launched explorer.exe to render the taskbar and wallpaper."
            },
            {
                "title": "What does pressing Win+Ctrl+Shift+B actually do?",
                "description": "Win+Ctrl+Shift+B instructs the Windows Display Driver Model (WDDM) kernel subsystem (dxgkrnl.sys) to reset the graphics driver stack and rebuild the display surface without closing open applications. You will hear a short beep and see the screen flicker for one to two seconds if the driver responds."
            },
            {
                "title": "Why does my black screen fix itself after waiting 10 minutes following a Windows Update?",
                "description": "A 5-to-15 minute black screen with cursor right after signing in is commonly caused by the AppReadiness service stalling while provisioning UWP/Store app packages after a Patch Tuesday cumulative update. Setting AppReadiness to Manual or temporarily disabling it while repairing Windows Store packages eliminates the delay."
            },
            {
                "title": "Why did the black screen return right after I uninstalled my GPU driver?",
                "description": "If you stay connected to Wi-Fi or Ethernet without pausing driver updates, Windows Update automatically downloads and installs the exact same faulty OEM GPU driver from its catalog within minutes of rebooting. Always disable Windows Update driver downloads inside DDU options or unplug your network cable until your verified WHQL package finishes installing."
            },
            {
                "title": "What if Ctrl+Shift+Esc and Ctrl+Alt+Del do nothing at all on the black screen?",
                "description": "If neither shortcut responds and Caps Lock does not toggle the keyboard LED, the entire system is frozen at the kernel or ACPI power level rather than just the shell. Force a power-off, interrupt three consecutive boots to reach WinRE, boot into Safe Mode, and check for failing storage or corrupted boot files."
            }
        ],
        "html": r"""
<p class="lead">Seeing a solid black screen on Windows 11 with nothing on display except a movable mouse cursor is frustrating, yet that tiny cursor is actually your best diagnostic clue. It proves the Windows kernel, USB input drivers, and basic display output are alive; the failure sits specifically inside Desktop Window Manager (<code>dwm.exe</code>), a wedged WDDM GPU driver, or a missing <code>explorer.exe</code> user shell. Instead of wiping your drive or repeating hard power cuts, follow this ordered engineering workflow covering <strong>Win+Ctrl+Shift+B</strong> GPU resets, Task Manager shell recovery, <strong>AppReadiness</strong> and <strong>Winlogon</strong> Registry checks, and a clean Safe Mode <strong>Display Driver Uninstaller (DDU)</strong> wipe.</p>

<h2>1. Why You See a Cursor Without a Desktop</h2>
<p>Every black screen with a cursor falls into one of four concrete failure modes. Knowing which one applies prevents wasting hours on unrelated fixes:</p>
<ul>
  <li><strong>WDDM GPU Driver or Output Hang:</strong> After a Windows Update driver push, sleep wake, or display-port hot-plug, <code>nvlddmkm.sys</code> (NVIDIA), <code>amdkmdag.sys</code> (AMD), or <code>igdkmdn64.sys</code> (Intel) deadlocks or routes the primary desktop to a disconnected HDMI/VR output while leaving the hardware cursor active on your main monitor.</li>
  <li><strong>Crashed or Unlaunched <code>explorer.exe</code>:</strong> <code>winlogon.exe</code> completed authentication, but a corrupted shell extension, broken <a href="/how-to/how-to-fix-windows-11-taskbar-start-menu-not-opening-shell-restart">Taskbar or Start Menu shell component</a>, or tampered Registry <code>Shell</code> key prevented Windows Explorer from rendering the desktop.</li>
  <li><strong><code>AppReadiness</code> Service Stall:</strong> Following cumulative updates, the <code>AppReadiness</code> service blocks user logon completion for 5 to 20 minutes while re-registering Microsoft Store packages—leaving you staring at an empty black frame until it times out.</li>
  <li><strong>Corrupt Fast Startup (<code>hiberboot</code>) State:</strong> Windows 11 saves kernel and driver memory into <code>hiberfil.sys</code> during normal shutdowns; if a driver crashed during sleep or shutdown, every subsequent boot reloads that broken state.</li>
</ul>

<figure class="diagram-figure my-6">
  <img src="/posts/how-to-fix-windows-11-black-screen-cursor-only-explorer-ddu-gpu-driver-diagram.svg" alt="Four-stage Windows 11 black screen with cursor recovery pipeline covering WDDM GPU reset, explorer.exe restart, AppReadiness and Winlogon audit, and Safe Mode DDU clean install" width="1200" height="460" />
  <figcaption>Ordered Windows 11 black screen recovery pipeline: reset the live display stack and shell before entering Safe Mode for a DDU driver wipe.</figcaption>
</figure>

<h2>2. Stage 1: Instant Live Recovery Shortcuts (No Reboot Needed)</h2>
<p>Before touching the power button, run these keyboard shortcuts in exact sequence while looking at the black screen:</p>
<ol>
  <li><strong>Reset the WDDM Graphics Driver Stack:</strong> Press <code>Win + Ctrl + Shift + B</code>. Windows sends a reset command directly to <code>dxgkrnl.sys</code>, emits a single short beep, flashes the screen, and forces the GPU driver to re-enumerate connected monitors. Wait five full seconds to see if the lock screen or desktop paints.</li>
  <li><strong>Eliminate Phantom Displays:</strong> If you use a second monitor, TV, capture card, or VR headset, press <code>Win + P</code>, wait one second, press <code>Down Arrow</code> once or twice, and press <code>Enter</code> (or simply unplug all secondary HDMI/DisplayPort cables). Windows frequently renders the login prompt or desktop off-screen on a powered-off AVR or HDMI dummy plug—see our <a href="/how-to/how-to-fix-hdmi-no-signal-black-screen-refresh-rate-edid-handshake">HDMI handshake and EDID guide</a> if multi-monitor switching keeps dropping signals.</li>
  <li><strong>Open Task Manager Directly:</strong> Press <code>Ctrl + Shift + Esc</code>. If Task Manager fails to appear, press <code>Ctrl + Alt + Del</code>, click <strong>Task Manager</strong>, and choose <strong>More details</strong> if shown in compact mode.</li>
  <li><strong>Restart <code>explorer.exe</code> Manually:</strong> Inside Task Manager, click <strong>Run new task</strong> (top right on Windows 11 22H2/24H2, or <strong>File &rarr; Run new task</strong> on older builds), type <code>explorer.exe</code>, and press <code>Enter</code>. If the desktop icons and taskbar appear immediately, your GPU driver is fine and the issue is a startup shell crash or Registry entry.</li>
</ol>

<div class="callout">
  <strong>Restarting a Hung Explorer Process:</strong> Sometimes <code>explorer.exe</code> is already listed under Background Processes in Task Manager in a suspended or deadlocked state. Right-click <strong>Windows Explorer</strong> in Task Manager and choose <strong>End task</strong> first, then run <code>explorer.exe</code> via <strong>Run new task</strong>—or launch <code>cmd.exe</code> with <strong>Create this task with administrative privileges</strong> checked so you have a full repair terminal on screen.
</div>

<h2>3. Stage 2: Fix AppReadiness Hangs &amp; Winlogon Registry Keys</h2>
<p>If launching <code>explorer.exe</code> from Task Manager works temporarily—or if the black screen vanishes on its own after 10 minutes—use an elevated Command Prompt or PowerShell window launched from Task Manager (<strong>Run new task &rarr; <code>powershell</code></strong> with admin rights checked) to inspect the two classic post-login bottlenecks.</p>

<h3>Audit the AppReadiness Service</h3>
<p>Run the following commands to see if <code>AppReadiness</code> is stuck in <code>START_PENDING</code> or causing logon delays, and set it to Manual so it does not stall future sign-ins:</p>

<pre><code># Check AppReadiness status and recent Application log stalls
sc.exe query AppReadiness
Get-WinEvent -LogName Application -MaxEvents 25 |
  Where-Object { $_.ProviderName -match "Winlogon|AppReadiness|Shell" } |
  Format-Table TimeCreated, Id, LevelDisplayName, Message -Wrap

# Stop hanging AppReadiness and prevent automatic logon blocking
Stop-Service -Name AppReadiness -Force -ErrorAction SilentlyContinue
Set-Service -Name AppReadiness -StartupType Manual</code></pre>

<h3>Verify Winlogon Shell and Userinit Values</h3>
<p>Malware remnants, aggressive debloat scripts, or broken third-party shell replacements (like custom kiosk tools) occasionally alter the Windows <code>Winlogon</code> keys. When those strings point to a deleted executable, Windows signs you in to a permanent black void with a cursor. Verify both keys match Microsoft's exact defaults:</p>

<pre><code># Inspect critical Winlogon keys (Machine and Current User)
reg query "HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon" /v Shell
reg query "HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon" /v Userinit
reg query "HKCU\Software\Microsoft\Windows NT\CurrentVersion\Winlogon" /v Shell

# Expected output:
#   Shell     REG_SZ    explorer.exe
#   Userinit  REG_SZ    C:\Windows\system32\userinit.exe,

# Repair only if corrupted (notice the mandatory trailing comma in Userinit!)
reg add "HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon" /v Shell /t REG_SZ /d "explorer.exe" /f
reg add "HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon" /v Userinit /t REG_SZ /d "C:\Windows\system32\userinit.exe," /f</code></pre>

<p>Notice the trailing comma on <code>C:\Windows\system32\userinit.exe,</code>—omitting that comma can break startup script parsing on domain-joined or customized systems. Also check <code>HKCU\Software\Microsoft\Windows NT\CurrentVersion\Winlogon</code>; if a rogue <code>Shell</code> override exists under <code>HKCU</code>, delete it or inspect your startup hooks using <a href="/apps/best-free-windows-startup-service-inspector-apps-autoruns-process-explorer">Sysinternals Autoruns and Process Explorer</a>.</p>

<h2>4. Stage 3: Safe Mode Clean GPU Wipe With DDU</h2>
<p>If <code>Win + Ctrl + Shift + B</code> fails, Task Manager never appears, or Event Viewer shows repeated Display driver crashes (Event ID <code>4101</code> or <code>14</code> / <code>153</code>), your WDDM graphics driver package or shader cache is corrupted. Standard installer repair options leave stale registry keys and shader files behind. The reliable fix is wiping the driver completely offline in Safe Mode using <strong>Display Driver Uninstaller (DDU)</strong>.</p>

<h3>How to Enter Safe Mode From a Black Screen</h3>
<ul>
  <li><strong>From Ctrl+Alt+Del:</strong> Press <code>Ctrl + Alt + Del</code>, click the <strong>Power</strong> icon in the bottom-right corner, hold the <strong>Shift</strong> key on your keyboard, and click <strong>Restart</strong>.</li>
  <li><strong>From Forced Power Cycling (WinRE):</strong> If even <code>Ctrl + Alt + Del</code> produces nothing, hold the physical power button for 10 seconds to force off. Power the PC back on, and as soon as the spinning Windows dots appear, force-off again. On the third boot, Windows enters <strong>Automatic Repair</strong>.</li>
  <li><strong>Navigate WinRE:</strong> Choose <strong>Advanced options &rarr; Troubleshoot &rarr; Advanced options &rarr; Startup Settings &rarr; Restart</strong>. After rebooting, press <code>4</code> or <code>F4</code> for standard <strong>Safe Mode</strong> (avoid Safe Mode with Networking once you already downloaded DDU and your GPU driver!).</li>
</ul>

<h3>Clean Wipe Procedure Without Windows Update Hijacking</h3>
<ol>
  <li><strong>Pre-Stage Installers First:</strong> If you can still open a browser or use another PC and a USB stick, download the official <strong>Display Driver Uninstaller (DDU)</strong> archive from Wagnardsoft plus the latest WHQL driver installer directly from NVIDIA, AMD, or Intel. Extract DDU to <code>C:\Tools\DDU</code>.</li>
  <li><strong>Go Completely Offline:</strong> Unplug your Ethernet cable and turn off Wi-Fi (or toggle Airplane mode). Skipping this step is the number-one reason DDU repairs fail, because Windows Update immediately pushes an older OEM driver mid-reboot.</li>
  <li><strong>Configure DDU Options:</strong> Launch <code>Display Driver Uninstaller.exe</code> inside Safe Mode. Open <strong>Options</strong> and check <strong>Prevent downloads of drivers from Windows update when Windows search for a driver for a device</strong>.</li>
  <li><strong>Run Clean and Restart:</strong> Select <strong>Device type: GPU</strong>, choose your GPU vendor (NVIDIA, AMD, or Intel), and click <strong>Clean and restart</strong>. On laptops with hybrid graphics (e.g., Intel/AMD iGPU + NVIDIA dGPU), wipe the discrete GPU first, and only wipe the integrated GPU if the black screen persists after testing.</li>
  <li><strong>Install Clean WHQL Driver:</strong> Once back in normal Windows (still offline!), run your pre-downloaded NVIDIA/AMD/Intel installer using a clean install option, reboot once, and only then reconnect your network cable.</li>
</ol>

<div class="callout">
  <strong>Pause Automatic Windows Driver Updates Permanently if Needed:</strong> If Windows Update keeps replacing your stable GPU driver with a broken OEM version, disable driver inclusion via Group Policy (<code>Computer Configuration &rarr; Administrative Templates &rarr; Windows Components &rarr; Windows Update &rarr; Manage updates offered from Windows Update &rarr; Do not include drivers with Windows Updates</code>) or set <code>ExcludeWUDriversInQualityUpdate = 1</code> under <code>HKLM\SOFTWARE\Policies\Microsoft\Windows\WindowsUpdate</code>. If a broken Windows cumulative update triggered the issue, use our <a href="/how-to/how-to-fix-windows-update-stuck-downloading-error-0x80070002-0x800f081f">Windows Update repair guide</a> to roll back safely.
</div>

<h2>5. Stage 4: Disable Fast Startup &amp; Repair System Files</h2>
<p>Even after recovering your desktop, disable Windows Fast Startup and repair damaged OS component stores so the black screen does not return on the next reboot:</p>

<pre><code># 1. Disable Fast Startup (hiberboot) without disabling sleep
reg add "HKLM\SYSTEM\CurrentControlSet\Control\Session Manager\Power" /v HiberbootEnabled /t REG_DWORD /d 0 /f

# 2. Repair Windows 11 component store and protected system files
DISM /Online /Cleanup-Image /RestoreHealth
sfc /scannow

# 3. Check if explorer.exe or shell components crashed recently
Get-WinEvent -LogName Application -MaxEvents 20 |
  Where-Object { $_.Id -eq 1000 -and $_.Message -match "explorer|dwm" }</code></pre>

<p>If <code>sfc /scannow</code> cannot complete or you cannot reach Safe Mode at all due to boot-level corruption, run offline DISM and boot checks directly from WinRE Command Prompt following our <a href="/how-to/how-to-fix-windows-11-bsod-critical-process-died-dism-sfc-boot-repair">WinRE DISM, SFC, and boot repair tutorial</a>.</p>

<h2>6. Black Screen Diagnostic &amp; Fix Comparison Table</h2>
<table>
  <thead>
    <tr>
      <th>Observed Behavior</th>
      <th>Probable Subsystem</th>
      <th>Fastest Verification</th>
      <th>Permanent Fix</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Screen flickers or stays black; <code>Win+Ctrl+Shift+B</code> restores it</strong></td>
      <td>WDDM GPU driver / DWM deadlock</td>
      <td>Beep heard + Event ID <code>4101</code> in System log</td>
      <td>Safe Mode DDU wipe + offline WHQL GPU driver install</td>
    </tr>
    <tr>
      <td><strong>Task Manager opens; running <code>explorer.exe</code> restores desktop</strong></td>
      <td>Shell crash or hijacked Winlogon key</td>
      <td>Check <code>HKLM\...\Winlogon</code> <code>Shell</code> &amp; <code>Userinit</code></td>
      <td>Restore <code>explorer.exe</code> / <code>userinit.exe,</code> + remove bad shell extensions</td>
    </tr>
    <tr>
      <td><strong>Black screen disappears on its own after 5–15 minutes</strong></td>
      <td><code>AppReadiness</code> post-update stall</td>
      <td><code>AppReadiness</code> stuck in <code>START_PENDING</code></td>
      <td>Set <code>AppReadiness</code> to Manual + run <code>DISM /RestoreHealth</code></td>
    </tr>
    <tr>
      <td><strong>Cursor vanishes near screen edge; desktop never loads</strong></td>
      <td>Phantom secondary monitor / VR / AVR</td>
      <td>Unplug secondary cables or press <code>Win+P</code></td>
      <td>Disable unused display outputs and reset EDID/monitor cache</td>
    </tr>
    <tr>
      <td><strong><code>Ctrl+Shift+Esc</code> &amp; <code>Ctrl+Alt+Del</code> dead; Caps Lock frozen</strong></td>
      <td>Kernel / ACPI / Fast Startup hang</td>
      <td>Caps Lock LED unresponsive</td>
      <td>Force into WinRE Safe Mode, set <code>HiberbootEnabled=0</code>, run SFC/DISM</td>
    </tr>
  </tbody>
</table>
""",
    },
    {
        "id": 673,
        "slug": "how-to-shrink-extend-windows-partition-stuck-unmovable-files-recovery",
        "title": "How to Fix Windows 11 Shrink & Extend Volume Stuck: Unmovable Files & Recovery Partition",
        "metaTitle": "Fix Windows 11 Shrink & Extend Volume Greyed Out (WinRE)",
        "metaDescription": "Fix Disk Management Shrink Volume 0 MB available and Extend Volume greyed out by clearing unmovable NTFS files and safely moving the Windows Recovery Partition.",
        "metaKeywords": "shrink volume 0 mb available windows 11, extend volume greyed out disk management, unmovable files $mftmirr pagefile.sys, move windows recovery partition diskpart, reagentc disable enable winre, vssadmin delete shadows shrink, ntfs cluster shrink blocked, windows 11 partition contiguous unallocated space",
        "description": "Solve the two most frustrating Windows 11 Disk Management partition blocks without risking your bootloader or buying third-party partition tools. When Shrink Volume reports 0 MB available despite hundreds of free gigabytes, pinned NTFS metadata like $MFTMirr, pagefile.sys, hiberfil.sys, and shadow copies sit at the end of the volume. Conversely, when Extend Volume is greyed out beside unallocated space, the Windows Recovery Environment (WinRE) partition is sitting directly between C: and free space. Learn how to inspect Event ID 259, clear unmovable files, suspend BitLocker, and relocate WinRE cleanly using reagentc and diskpart.",
        "excerpt": "Trying to resize your C: drive in Windows 11 Disk Management frequently hits two roadblocks: Shrink Volume insists zero megabytes are available despite massive free space, or Extend Volume stays stubbornly greyed out even with unallocated space sitting right on the disk. Both failures stem from strict NTFS cluster pinning and GPT partition adjacency rules rather than hardware faults. This technical guide explains how to pinpoint pinned files via Event ID 259, clear pagefile.sys, hiberfil.sys, and shadow copies safely, and relocate a blocking Windows Recovery Partition using built-in reagentc and diskpart commands without corrupting boot.",
        "publishedAt": "2026-12-09T08:40:00.000Z",
        "updatedAt": "2026-12-09T08:40:00.000Z",
        "category": CATEGORY,
        "tags": ["Windows 11", "Disk Management", "Partitioning", "WinRE", "NTFS"],
        "author": ADITYA,
        "altImage": "Four-stage Windows 11 partition resize pipeline showing BitLocker suspension, Event ID 259 unmovable file cleanup, WinRE relocation with reagentc and diskpart, and contiguous NTFS expansion",
        "svg_badge": "NTFS & PARTITION FIX",
        "svg_title_1": "Fix Shrink & Extend Volume",
        "svg_title_2": "Unmovable Files & WinRE Move",
        "svg_sub_1": "Clear pinned NTFS clusters blocking Disk Management shrinks and safely",
        "svg_sub_2": "relocate the Windows Recovery Partition so C: can extend contiguously.",
        "svg_cards": [
            {
                "title": "Shrink Blocked",
                "sub": "0 MB Available Fix",
                "b1": "Inspect Event ID 259 logs",
                "b2": "Disable hiberfil & pagefile",
                "b3": "Purge old VSS shadow copies",
            },
            {
                "title": "Extend Greyed",
                "sub": "Contiguous Adjacency",
                "b1": "WinRE blocks right of C:",
                "b2": "Suspend BitLocker first",
                "b3": "Disable WinRE via reagentc",
            },
            {
                "title": "Clean Rebuild",
                "sub": "Safe Diskpart WinRE",
                "b1": "Delete old WinRE partition",
                "b2": "Extend C: leaving 1024 MB",
                "b3": "Recreate GPT Recovery ID",
            },
        ],
        "diagram_title": "Windows 11 Partition Shrink & WinRE Relocation Architecture",
        "diagram_subtitle": "Clearing pinned tail clusters for Shrink and removing the WinRE partition barrier for Extend",
        "diagram_steps": [
            {
                "title": "1. Pre-Flight Safety",
                "line1": "Check GPT layout & suspend",
                "line2": "BitLocker before disk edits",
                "metric": "Zero Boot Risk",
            },
            {
                "title": "2. Unpin Tail Files",
                "line1": "Read Event 259; pause",
                "line2": "hiberfil, pagefile & VSS",
                "metric": "Unlocks Shrink MB",
            },
            {
                "title": "3. Relocate WinRE",
                "line1": "Run reagentc /disable and",
                "line2": "remove blocking WinRE part",
                "metric": "Exposes Free Space",
            },
            {
                "title": "4. Extend & Rebuild",
                "line1": "Extend C: and recreate a",
                "line2": "1024 MB GPT WinRE volume",
                "metric": "WinRE Online Again",
            },
        ],
        "diagram_takeaway": "Disk Management needs contiguous space right of C:; move WinRE safely via reagentc.",
        "faq": [
            {
                "title": "Why does Disk Management show 0 MB available to shrink when my SSD has 200 GB free?",
                "description": "Windows built-in Shrink refuses to move certain system-locked NTFS clusters positioned near the high end of the partition—most commonly pagefile.sys, hiberfil.sys, System Restore Volume Shadow Copies, or the NTFS $MFTMirr metadata file. Even a single 4 KB pinned cluster near the end of C: caps shrinkable space at zero."
            },
            {
                "title": "Why is Extend Volume greyed out even though unallocated space is right next to C: visually?",
                "description": "Windows 10 and 11 almost always place a 500 MB to 1000 MB Recovery Partition immediately to the right of C:. Disk Management can only extend C: into contiguous unallocated space directly adjacent to its right boundary—it cannot jump across the Recovery Partition without deleting or relocating it first."
            },
            {
                "title": "Is it safe to delete the Windows Recovery Partition with diskpart?",
                "description": "Only if you run reagentc /disable first so Windows copies Winre.wim back into C:\\Windows\\System32\\Recovery, and then recreate a properly typed GPT Recovery partition (at least 1024 MB) at the end of the disk and run reagentc /enable afterward. Deleting WinRE permanently breaks Reset This PC, BitLocker WinRE prompts, and updates like KB5034441."
            },
            {
                "title": "How do I find out which exact file is blocking Shrink Volume?",
                "description": "Immediately after Disk Management finishes querying shrink space, open Event Viewer, go to Windows Logs -> Application, and look for Information Event ID 259 from source Defrag. Its message prints the exact file path and NTFS cluster offset of the last unmovable file."
            },
            {
                "title": "Do I need to pause BitLocker before deleting or moving partitions?",
                "description": "Yes. Changing partition tables or WinRE GUIDs alters measured boot and partition metadata, which can trigger a BitLocker 48-digit recovery key prompt at reboot. Always suspend BitLocker protection for one reboot and confirm you have your recovery key backed up first."
            }
        ],
        "html": r"""
<p class="lead">Opening Windows 11 Disk Management to resize your system drive often ends in one of two baffling dead ends: <strong>Shrink Volume</strong> reports <code>0 MB</code> of available shrink space despite 250 GB sitting free, or <strong>Extend Volume</strong> stays greyed out right beside a huge block of unallocated space. Neither error means your SSD is failing. Shrink stalls when pinned NTFS clusters—such as <code>pagefile.sys</code>, <code>hiberfil.sys</code>, shadow copies, or <code>$MFTMirr</code>—sit near the tail of the volume, while Extend fails because the Windows Recovery Partition sits directly between <code>C:</code> and unallocated space. Here is how to clear both blocks safely using native Windows tools.</p>

<h2>1. Why Shrink Volume and Extend Volume Fail Differently</h2>
<p>Before issuing any partition command, understand which architectural rule you are hitting, because the fixes are completely distinct:</p>
<ul>
  <li><strong>Shrink Volume Cap (Pinned NTFS Clusters):</strong> NTFS scatters files across logical cluster numbers (LCNs). Unlike offline partition utilities that relocate every block blindly, Windows' online shrink engine will not move system-locked files or specific NTFS metadata structures (read our <a href="/tech/apfs-vs-ntfs-vs-ext4-vs-btrfs-copy-on-write-filesystems-explained">APFS vs. NTFS vs. ext4 filesystem breakdown</a> to see how NTFS metadata layouts differ). If one pinned file sits at LCN 95% of your disk, you can only shrink the final 5%.</li>
  <li><strong>Extend Volume Greyed Out (Contiguous Adjacency):</strong> Disk Management can only expand a partition into <em>immediately contiguous unallocated space to its right</em>. On modern Windows 11 GPT disks—especially after cloning onto a larger SSD with <a href="/how-to/how-to-clone-nvme-ssd-to-larger-drive-without-reinstalling-windows">our NVMe cloning workflow</a>—the partition map looks like <code>[EFI] [C:] [Recovery (WinRE)] [Unallocated]</code>. Because the Recovery partition sits in the middle, <code>C:</code> cannot reach the unallocated space.</li>
  <li><strong>Legacy MBR 4-Partition Limit:</strong> If your disk is still MBR instead of GPT, a disk can hold at most four primary partitions (or three primary plus one extended), which also blocks creating new partitions after shrinking. Verify your style first and convert if needed via our <a href="/how-to/how-to-enable-secure-boot-tpm-2-windows-11-convert-mbr-to-gpt-no-data-loss">MBR to GPT zero-data-loss guide</a>.</li>
</ul>

<figure class="diagram-figure my-6">
  <img src="/posts/how-to-shrink-extend-windows-partition-stuck-unmovable-files-recovery-diagram.svg" alt="Four-stage Windows 11 partition resize pipeline showing BitLocker suspension, Event ID 259 unmovable file cleanup, WinRE relocation with reagentc and diskpart, and contiguous NTFS expansion" width="1200" height="460" />
  <figcaption>Safe resize architecture: suspend BitLocker, unpin tail clusters via Event ID 259 if shrinking, or move WinRE with reagentc and diskpart before extending C:.</figcaption>
</figure>

<h2>2. Pre-Flight Safety: Check Partition Style &amp; Suspend BitLocker</h2>
<p>Never modify Windows partitions without confirming whether BitLocker is active and backing up your 48-digit key. Open an elevated PowerShell window and inspect your disk layout and encryption status:</p>

<pre><code># 1. Confirm partition style (GPT vs MBR) and partition order
Get-Disk | Select-Object Number, FriendlyName, PartitionStyle, @{N="SizeGB";E={[math]::Round($_.Size/1GB,1)}}
Get-Partition -DiskNumber 0 | Sort-Object Offset | Format-Table PartitionNumber, DriveLetter, Type, @{N="SizeMB";E={[math]::Round($_.Size/1MB,0)}}

# 2. Check BitLocker status and suspend safely if enabled
Get-BitLockerVolume -MountPoint "C:"
Suspend-BitLocker -MountPoint "C:" -RebootCount 2</code></pre>

<p>If BitLocker is encrypted and you do not have your key saved, follow our <a href="/how-to/how-to-decrypt-bitlocker-drive-recover-lost-recovery-key">BitLocker recovery key guide</a> before deleting or moving any partition.</p>

<h2>3. Fix Shrink Volume Stuck With 0 MB Available (Event ID 259)</h2>
<p>First, find the exact file blocking Windows from shrinking <code>C:</code> rather than guessing. Right-click <code>C:</code> in Disk Management (<code>diskmgmt.msc</code>), click <strong>Shrink Volume</strong>, let it calculate, and cancel if the available space is too small. Immediately run this PowerShell query to read Event ID <code>259</code> from the Defrag engine:</p>

<pre><code># Print the exact unmovable file path blocking NTFS shrink
Get-WinEvent -FilterHashtable @{LogName='Application'; ProviderName='Microsoft-Windows-Defrag'; Id=259} -MaxEvents 3 |
  Format-List TimeCreated, Message</code></pre>

<p>Once Event ID <code>259</code> names the culprit (commonly <code>pagefile.sys</code>, <code>hiberfil.sys</code>, <code>System Volume Information</code>, or <code>$MFTMirr</code>), clear those locks temporarily in order:</p>
<ol>
  <li><strong>Disable Hibernation Temporarily:</strong> In an elevated Command Prompt, run <code>powercfg /h off</code>. This deletes <code>C:\hiberfil.sys</code> immediately and frees gigabytes of pinned clusters.</li>
  <li><strong>Disable the Paging File Temporarily:</strong> Press <code>Win + R</code>, run <code>sysdm.cpl</code>, go to <strong>Advanced &rarr; Performance Settings &rarr; Advanced &rarr; Virtual memory Change</strong>. Uncheck <em>Automatically manage paging file size</em>, select <code>C:</code>, choose <strong>No paging file</strong>, click <strong>Set</strong>, and reboot so Windows unlocks and removes <code>C:\pagefile.sys</code> and <code>C:\swapfile.sys</code>.</li>
  <li><strong>Delete Pinned Volume Shadow Copies:</strong> Open <code>sysdm.cpl &rarr; System Protection &rarr; Configure</code> to temporarily delete restore points, or inspect and trim shadows from an admin terminal:
    <pre><code>vssadmin list shadowstorage
vssadmin delete shadows /for=C: /oldest</code></pre>
  </li>
  <li><strong>Run Space Consolidation &amp; Shrink Immediately:</strong> After rebooting, run <code>defrag C: /X</code> (free-space consolidation—safe and targeted, unlike continuous HDD defrag loops) or retry <strong>Disk Management &rarr; Shrink Volume</strong> right away before new pagefiles grow.</li>
  <li><strong>Restore Your Safety Features:</strong> As soon as shrinking finishes, turn hibernation back on (<code>powercfg /h on</code>) and re-enable <strong>Automatically manage paging file size</strong> in <code>sysdm.cpl</code>, then reboot once.</li>
</ol>

<div class="callout">
  <strong>When Event ID 259 Points to <code>$MFTMirr</code> or <code>$Bitmap</code>:</strong> Unlike <code>pagefile.sys</code>, NTFS metadata files like <code>$MFTMirr</code> cannot be moved by Windows while the OS volume is mounted online. If you only need to dual-boot Linux or shrink past a pinned <code>$MFTMirr</code> cluster, disable Fast Startup (<code>powercfg /h off</code>) first—and if Windows still refuses, boot a verified offline WinPE/Linux GParted live environment (check our <a href="/how-to/how-to-dual-boot-ubuntu-linux-with-windows-11-bitlocker-secure-boot">dual-boot guide</a> for safe Linux/BitLocker shrink precautions) rather than forcing unsafe online tools.
</div>

<h2>4. Fix Extend Volume Greyed Out: Move WinRE Safely With reagentc &amp; diskpart</h2>
<p>When your partition table shows <code>[C:]</code> followed immediately by a <code>Recovery</code> partition and then <code>Unallocated</code> space, do <strong>not</strong> blindly delete the Recovery partition without disabling WinRE first—doing so leaves Windows pointing to a missing recovery image and breaks future security updates (like Microsoft's WinRE update KB5034441).</p>

<h3>Step 1: Verify and Disable WinRE</h3>
<p>Open an elevated Command Prompt (<code>cmd.exe</code> as Administrator) and run:</p>

<pre><code>reagentc /info</code></pre>

<p>Verify the output shows <code>Windows RE status: Enabled</code> and note the <code>Windows RE location</code> (for example, <code>harddisk0\partition4</code>). Now disable it cleanly, which moves <code>Winre.wim</code> back into <code>C:\Windows\System32\Recovery\Winre.wim</code>:</p>

<pre><code>reagentc /disable</code></pre>

<h3>Step 2: Delete Only the Blocking Recovery Partition</h3>
<p>Launch <code>diskpart</code> carefully and verify every disk and partition number twice before deleting:</p>

<pre><code>diskpart
list disk
select disk 0
list partition</code></pre>

<p>Inspect the table closely. You should see something like Partition 1 (System / EFI ~100–260 MB), Partition 2 (Reserved / MSR 16 MB), Partition 3 (Primary <code>C:</code>), and Partition 4 (Recovery ~500–1000 MB). Confirm the Recovery partition number (let's say Partition <code>4</code>) matches <code>reagentc /info</code>, then delete it:</p>

<pre><code>select partition 4
delete partition override
exit</code></pre>

<div class="callout">
  <strong>Double-Check Before Pressing Enter:</strong> <code>delete partition override</code> bypasses Windows' protection lock on Recovery and OEM partitions with zero confirmation prompt. Never run it unless you confirmed both the disk number and the exact Recovery partition size (typically 450 MB to 1024 MB). Never touch the <code>System</code> (EFI) or <code>Primary</code> OS partition!
</div>

<h3>Step 3: Extend C: Leaving 1024 MB for the New WinRE Partition</h3>
<p>Open <strong>Disk Management</strong> (<code>diskmgmt.msc</code>) or refresh it (<strong>Action &rarr; Refresh</strong>). Right-click <code>C:</code>—<strong>Extend Volume</strong> is now active! Run the wizard, but subtract <strong>1024 MB</strong> from the maximum extension size so you leave 1 GB of unallocated space at the very end of the disk for a modern, update-proof WinRE partition. (Alternatively, in <code>diskpart</code> after selecting the <code>C:</code> volume, check total unallocated MB and pass <code>extend size=&lt;total_minus_1024&gt;</code>.)</p>

<h3>Step 4: Recreate the GPT Recovery Partition &amp; Re-Enable WinRE</h3>
<p>Re-open <code>diskpart</code> as Administrator, select the disk, and build a properly tagged GPT Recovery partition in that remaining 1024 MB unallocated tail:</p>

<pre><code>diskpart
select disk 0
create partition primary id=de94bba4-06d1-4d40-a16a-bfd50179d6ac
gpt attributes=0x8000000000000001
format quick fs=ntfs label="Windows RE tools"
exit</code></pre>

<p>Notice two critical details: the exact Microsoft Recovery Partition Type GUID <code>de94bba4-06d1-4d40-a16a-bfd50179d6ac</code> hides the partition from File Explorer and tells Windows Update where WinRE lives, and <code>gpt attributes=0x8000000000000001</code> marks it as a required, non-automountable platform partition. (If your drive is legacy MBR instead of GPT, use <code>create partition primary id=27</code> without the <code>gpt attributes</code> line.)</p>

<p>Now re-enable WinRE and verify:</p>

<pre><code>reagentc /enable
reagentc /info</code></pre>

<p>Confirm <code>Windows RE status</code> reads <code>Enabled</code> and points to your newly created tail partition. Finally, if you suspended BitLocker earlier, run <code>Resume-BitLocker -MountPoint "C:"</code> in elevated PowerShell and test a clean reboot.</p>

<h2>5. Checking Partition Tables, OEM Partitions &amp; Missing <code>Winre.wim</code></h2>
<p>Sometimes moving or resizing partitions exposes two deeper disk-table problems that block <code>reagentc /enable</code> or leave unallocated gaps stranded:</p>
<ul>
  <li><strong>Distinguishing Essential Partitions From OEM Partitions:</strong> On laptops from Dell, HP, or Lenovo, <code>list partition</code> often displays both a 16 MB <strong>Microsoft Reserved (MSR)</strong> partition and a 10–20 GB vendor factory-reset image partition sitting right next to <code>C:</code>. Never delete the 100–260 MB <code>System</code> (EFI) or 16 MB <code>Reserved</code> partitions—deleting EFI breaks UEFI booting instantly. Only delete an OEM factory recovery partition if you already maintain an external cloud or full NVMe image backup.</li>
  <li><strong>Fixing <code>REAGENTC.EXE: The Windows RE image was not found</code>:</strong> If you previously deleted an old recovery partition without running <code>reagentc /disable</code> first, <code>Winre.wim</code> may be missing from <code>C:\Windows\System32\Recovery</code>. Mount a matching Windows 11 ISO, locate <code>sources\install.wim</code> (or <code>install.esd</code>), extract <code>Windows\System32\Recovery\Winre.wim</code> using 7-Zip or DISM mount, copy it into <code>C:\Windows\System32\Recovery\</code>, and run <code>reagentc /setreimage /path C:\Windows\System32\Recovery</code> before <code>reagentc /enable</code>.</li>
  <li><strong>Verify SSD Health Before Heavy Resizing:</strong> Moving gigabytes of NTFS clusters puts heavy sequential write load on flash storage. Before shrinking a cramped SSD, inspect SMART wear and bad-sector counters with <a href="/apps/best-free-ssd-nvme-benchmark-smart-health-apps-crystaldiskinfo-gsmartcontrol">CrystalDiskInfo or GSmartControl</a> so a failing NAND block does not stall partition edits mid-flight.</li>
</ul>

<pre><code># Verify WinRE image path, BCD boot pointer, and Partition GUID cleanly
reagentc /info
bcdedit /enum "{current}" | findstr /I "recoverysequence recoveryenabled"
Get-Partition -DiskNumber 0 | Format-Table PartitionNumber, Type, GptType, Offset, @{N="SizeMB";E={[math]::Round($_.Size/1MB,0)}}</code></pre>

<h2>6. Disk Management Partition Blocker Reference Table</h2>
<table>
  <thead>
    <tr>
      <th>Disk Management Symptom</th>
      <th>Root Cause</th>
      <th>Verification Command</th>
      <th>Safe Resolution</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Shrink Volume shows 0 MB available</strong></td>
      <td><code>hiberfil.sys</code>, <code>pagefile.sys</code>, or VSS pinned near tail</td>
      <td><code>Get-WinEvent</code> Event ID <code>259</code> (Defrag)</td>
      <td><code>powercfg /h off</code>, disable pagefile, trim VSS, shrink, restore</td>
    </tr>
    <tr>
      <td><strong>Event 259 cites <code>$MFTMirr</code> or <code>$LogFile</code></strong></td>
      <td>NTFS metadata cluster pinned while online</td>
      <td>Event ID <code>259</code> message lists <code>\$MFTMirr</code></td>
      <td>Turn off Fast Startup; resize offline via verified live media if needed</td>
    </tr>
    <tr>
      <td><strong>Extend Volume greyed out beside free space</strong></td>
      <td>500–1024 MB WinRE partition sits between <code>C:</code> and space</td>
      <td><code>Get-Partition | Sort Offset</code> shows Recovery right of <code>C:</code></td>
      <td><code>reagentc /disable</code>, delete WinRE, extend <code>C:</code>, recreate 1024 MB WinRE</td>
    </tr>
    <tr>
      <td><strong>Unallocated space cannot form a new partition</strong></td>
      <td>Legacy MBR disk already holds 4 primary partitions</td>
      <td><code>Get-Disk</code> shows <code>PartitionStyle: MBR</code></td>
      <td>Convert disk cleanly with <code>mbr2gpt /convert /allowFullOS</code></td>
    </tr>
  </tbody>
</table>
""",
    },
    {
        "id": 674,
        "slug": "how-to-fix-windows-11-wsl2-docker-slow-filesystem-vhdx-shrink-ram-limit",
        "title": "How to Fix Windows 11 WSL2 & Docker Slow I/O, vmmemWSL RAM Bloat & VHDX Size",
        "metaTitle": "Fix WSL2 & Docker Slow I/O, vmmemWSL RAM & Shrink VHDX",
        "metaDescription": "Fix vmmemWSL high RAM usage and slow WSL2 Docker builds by moving repos from /mnt/c to ext4, tuning .wslconfig autoMemoryReclaim, and compacting ext4.vhdx.",
        "metaKeywords": "vmmemwsl high memory usage windows 11, wsl2 slow filesystem mnt c, shrink wsl2 ext4.vhdx diskpart, optimize-vhd wsl2 ubuntu, .wslconfig automemoryreclaim sparsevhd, docker desktop wsl2 slow npm build, wsl.localhost performance fix, wsl2 compact vdisk",
        "description": "Eliminate vmmemWSL memory bloat, glacial npm and Docker builds, and runaway ext4.vhdx disk growth on Windows 11. Because WSL2 runs a real Linux kernel inside a lightweight Hyper-V utility VM, accessing source code under /mnt/c routes every syscall over a slow 9P network bridge, while Linux aggressively caches pages in RAM and never returns freed sectors inside virtual disks automatically. Learn how to move projects onto native ext4 via wsl.localhost, cap RAM cleanly with autoMemoryReclaim=gradual in .wslconfig, enable sparseVhd safely, and reclaim tens of gigabytes using wsl --shutdown with diskpart compact vdisk or Optimize-VHD.",
        "excerpt": "Watching vmmemWSL devour 16 GB of Windows 11 RAM while npm install, pytest, or Docker Compose crawls across your laptop usually comes down to two misconfigured boundaries: cross-OS filesystem translation and unthrottled Hyper-V memory and disk virtualization. Storing code under /mnt/c forces thousands of Plan 9 (9P) protocol round-trips per build, and deleting containers never shrinks ext4.vhdx or docker_data.vhdx on its own. This engineering guide shows how to migrate workflows into native ext4 via wsl.localhost, tune .wslconfig with memory caps and autoMemoryReclaim=gradual, enable sparse VHDs, and compact bloated virtual disks via diskpart or Optimize-VHD.",
        "publishedAt": "2026-12-09T08:30:00.000Z",
        "updatedAt": "2026-12-09T08:30:00.000Z",
        "category": CATEGORY,
        "tags": ["WSL2", "Docker", "Windows 11", "Performance", "VHDX"],
        "author": DEEPAK,
        "altImage": "Four-stage Windows 11 WSL2 and Docker optimization flow moving repos from /mnt/c to ext4, tuning .wslconfig RAM reclaim, pruning images, and compacting ext4.vhdx",
        "svg_badge": "WSL2 & DOCKER TUNING",
        "svg_title_1": "Fix Slow WSL2 & Docker I/O",
        "svg_title_2": "RAM Caps & Shrink ext4.vhdx",
        "svg_sub_1": "Stop vmmemWSL RAM hoarding, escape slow /mnt/c 9P cross-OS bottlenecks,",
        "svg_sub_2": "tune .wslconfig autoMemoryReclaim, and compact bloated virtual disks.",
        "svg_cards": [
            {
                "title": "Native Ext4 I/O",
                "sub": "Leave /mnt/c Behind",
                "b1": "9P bridge stalls npm/git",
                "b2": "Store repos in ~/projects",
                "b3": "Open via \\\\wsl.localhost",
            },
            {
                "title": ".wslconfig Tuning",
                "sub": "Tame vmmemWSL RAM",
                "b1": "Cap memory= & swap= size",
                "b2": "autoMemoryReclaim=gradual",
                "b3": "Enable sparseVhd=true",
            },
            {
                "title": "Compact VHDX",
                "sub": "Reclaim 30+ GB SSD",
                "b1": "Prune Docker & apt caches",
                "b2": "Run wsl --shutdown first",
                "b3": "diskpart compact / Optimize",
            },
        ],
        "diagram_title": "WSL2 & Docker Performance, Memory & VHDX Reclamation Flow",
        "diagram_subtitle": "Eliminating 9P filesystem stalls, vmmemWSL page-cache hoarding, and non-shrinking virtual disks",
        "diagram_steps": [
            {
                "title": "1. Relocate Repos",
                "line1": "Move projects from /mnt/c",
                "line2": "to native ext4 ~/code",
                "metric": "5x-20x Build Speed",
            },
            {
                "title": "2. Tune .wslconfig",
                "line1": "Set memory=, swap= and",
                "line2": "autoMemoryReclaim=gradual",
                "metric": "Stops RAM Hoarding",
            },
            {
                "title": "3. Prune & Shutdown",
                "line1": "Clear Docker build cache",
                "line2": "then run wsl --shutdown",
                "metric": "Unlocks VHDX File",
            },
            {
                "title": "4. Compact VHDX",
                "line1": "Run diskpart compact vdisk",
                "line2": "or Optimize-VHD -Mode Full",
                "metric": "Shrinks SSD Usage",
            },
        ],
        "diagram_takeaway": "Keep code in native ext4, set autoMemoryReclaim=gradual, and compact VHDX offline.",
        "faq": [
            {
                "title": "Why are npm install, git status, and Docker builds 10x slower inside /mnt/c?",
                "description": "Files under /mnt/c live on your Windows NTFS volume and must cross the Hyper-V boundary via a Plan 9 (9P) network filesystem server inside WSL2. Metadata-heavy workloads like Node.js node_modules or Python venvs issue tens of thousands of stat() and open() calls, turning local SSD microseconds into cross-VM protocol round-trips. Moving repos into Linux ext4 (/home/user/...) eliminates the 9P translation entirely."
            },
            {
                "title": "Why does vmmemWSL keep holding gigabytes of RAM even after I stop my containers?",
                "description": "The Linux kernel inside WSL2 treats free memory as filesystem page cache for faster repeated reads. Older WSL2 builds never returned freed cache pages back to Windows until the VM shut down. Enabling autoMemoryReclaim=gradual inside %UserProfile%\\.wslconfig tells WSL2 to gradually return cold page cache back to Windows during idle periods."
            },
            {
                "title": "Why didn't my SSD free space increase after running rm -rf or docker system prune?",
                "description": "WSL2 virtual disks (ext4.vhdx and docker_data.vhdx) dynamically grow up to 1 TB as you write blocks, but standard file deletions inside Linux only mark ext4 inodes as free without shrinking the host VHDX file—unless sparseVhd is enabled or you manually shut down WSL and run diskpart compact vdisk or Optimize-VHD."
            },
            {
                "title": "Can I shrink ext4.vhdx on Windows 11 Home if Optimize-VHD is missing?",
                "description": "Yes. Optimize-VHD requires the Hyper-V PowerShell module available only on Windows 11 Pro, Enterprise, and Education. On Windows 11 Home, shut down WSL with wsl --shutdown, then use the built-in diskpart command with attach vdisk readonly followed by compact vdisk and detach vdisk to reclaim empty sectors safely."
            },
            {
                "title": "Is sparseVhd=true completely safe to enable for Docker Desktop and backups?",
                "description": "Automatic sparse shrinking works reliably on modern Windows 11 WSL 2.0+ builds, though Microsoft warns that sparse VHDX files can occasionally fail to mount if you copy them with older backup utilities that do not preserve NTFS sparse flags. Always verify your distro mounts cleanly after enabling sparse mode, or stick to periodic manual compaction if you rely on raw VHDX file backups."
            }
        ],
        "html": r"""
<p class="lead">Developers on Windows 11 frequently hit three maddening WSL2 and Docker symptoms at once: <code>vmmemWSL</code> quietly swallowing half of system RAM, <code>npm install</code> or Docker builds crawling across project folders, and an SSD running dry because <code>ext4.vhdx</code> keeps swelling past 80 GB even after deleting containers. Every one of those headaches traces back to how WSL2's Hyper-V utility VM handles the 9P cross-OS bridge, Linux page caching, and virtual disk expansion. Here is how to move repos to native ext4 via <code>\\wsl.localhost</code>, tune <code>.wslconfig</code> with <code>autoMemoryReclaim</code>, and compact bloated VHDX images safely.</p>

<h2>1. Escape the <code>/mnt/c</code> 9P Bottleneck With Native ext4</h2>
<p>In WSL2, your Windows <code>C:\</code> drive is mounted at <code>/mnt/c</code> through a Plan 9 (<code>9P</code>) virtual network filesystem bridge. Whenever a tool like <code>npm</code>, <code>yarn</code>, <code>cargo</code>, <code>pytest</code>, or Docker Compose bind-mounts <code>/mnt/c/Users/.../project</code>, every single Linux <code>stat()</code>, <code>readdir()</code>, and small file write is serialized over a VM socket, translated to Windows Win32/NTFS calls, checked by real-time antivirus hooks, and sent back (see our <a href="/tech/apfs-vs-ntfs-vs-ext4-vs-btrfs-copy-on-write-filesystems-explained">NTFS vs. ext4 internals comparison</a> for why POSIX metadata operations differ so sharply).</p>
<p>Moving your active repositories inside the Linux distro's native <strong>ext4</strong> filesystem (<code>~/projects</code>) typically accelerates builds, <code>git status</code>, and Docker bind mounts by <strong>5&times; to 20&times;</strong>:</p>
<ol>
  <li><strong>Clone Directly Inside Linux:</strong> Open your Ubuntu or Debian WSL terminal and store repos under <code>~/code</code> (never under <code>/mnt/c</code>).</li>
  <li><strong>Open From Windows IDEs Without Copying Back:</strong> In VS Code on Windows, install the official <strong>WSL</strong> extension and run <code>code .</code> straight from the Linux terminal, or browse files in File Explorer and JetBrains IDEs via <code>\\wsl.localhost\Ubuntu\home\&lt;username&gt;\code</code>.</li>
  <li><strong>Check Container Engine Alternatives:</strong> If Docker Desktop itself adds excessive background overhead, evaluate lighter workflows in our <a href="/apps/best-free-docker-desktop-alternatives-podman-orbstack-colima-rancher">Docker Desktop alternatives guide</a> and clean runaway container layers using our <a href="/how-to/how-to-fix-docker-disk-full-overlay2-build-cache-log-bloat-linux">Docker overlay2 &amp; build cache cleanup checklist</a>.</li>
</ol>

<figure class="diagram-figure my-6">
  <img src="/posts/how-to-fix-windows-11-wsl2-docker-slow-filesystem-vhdx-shrink-ram-limit-diagram.svg" alt="Four-stage Windows 11 WSL2 and Docker optimization flow moving repos from /mnt/c to ext4, tuning .wslconfig RAM reclaim, pruning images, and compacting ext4.vhdx" width="1200" height="460" />
  <figcaption>WSL2 optimization sequence: keep code on native ext4, bound vmmemWSL memory with autoMemoryReclaim, prune guest caches, and compact the VHDX.</figcaption>
</figure>

<h2>2. Tame <code>vmmemWSL</code> RAM Usage With <code>.wslconfig</code></h2>
<p>By default, WSL2 allocates up to 50% of your total Windows RAM to the Linux utility VM, and Linux aggressively keeps recently read blocks in its kernel page cache. On Windows 11, that causes <code>vmmemWSL</code> to hold 8–16 GB long after your Docker containers exit—making the host PC feel sluggish alongside browsers and IDEs (if host non-paged pool memory also climbs, check our <a href="/how-to/how-to-fix-windows-11-high-ram-memory-leak-non-paged-pool">Windows 11 RAM leak diagnostic guide</a>).</p>
<p>First update WSL to the current Microsoft Store/GitHub release (<code>wsl --update</code> in elevated PowerShell, verifying version <code>2.0+</code> via <code>wsl --version</code>), then create or edit <code>%UserProfile%\.wslconfig</code> (for example, <code>C:\Users\Deepak\.wslconfig</code>—watch out for hidden <code>.txt</code> extensions if using Notepad):</p>

<pre><code># Save strictly as %UserProfile%\.wslconfig (UTF-8, no .txt extension)
[wsl2]
# Hard cap RAM and CPU cores available to all WSL2 distros + Docker
memory=8GB
processors=4
swap=2GB
# Keep swapfile on faster NVMe drive if needed:
# swapFile=C:\\Temp\\wsl-swap.vhdx

# Enable Windows 11 23H2/24H2 modern VPN-friendly networking
networkingMode=mirrored
dnsTunneling=true
autoProxy=true

[experimental]
# Gradually return unused Linux page cache RAM back to Windows when idle
autoMemoryReclaim=gradual
# Automatically reclaim freed disk blocks on supported sparse VHDX distros
sparseVhd=true</code></pre>

<p>Apply the new limits immediately by running <code>wsl --shutdown</code> in PowerShell and reopening your WSL terminal. Inside Linux, run <code>free -h</code> to confirm your new 8 GB memory cap and 2 GB swap limit took effect, and use <code>nproc</code> to confirm core limits.</p>

<div class="callout">
  <strong><code>gradual</code> vs. <code>dropcache</code> &amp; <code>sparseVhd</code> Caveats:</strong> Setting <code>autoMemoryReclaim=gradual</code> slowly trims cold page cache over idle minutes without tanking your next build, whereas <code>dropcache</code> dumps cached files instantly after 5 minutes of CPU inactivity. Regarding <code>sparseVhd=true</code>: new distros or existing ones toggled via <code>wsl --manage Ubuntu --set-sparse true</code> reclaim space automatically on TRIM, but avoid copying sparse <code>ext4.vhdx</code> files with legacy sync tools that strip NTFS sparse attributes.
</div>

<h2>3. Reclaim Gigabytes From Over-Grown <code>ext4.vhdx</code> &amp; Docker Disks</h2>
<p>WSL2 stores your entire Linux filesystem inside a dynamically expanding <code>ext4.vhdx</code> file, and Docker Desktop stores images and volumes inside <code>docker_data.vhdx</code> (or legacy <code>ext4.vhdx</code> under <code>docker-desktop-data</code>). Even if you delete a 40 GB dataset inside Ubuntu, Windows still sees a 60 GB file until you prune inside the guest and compact the virtual disk from the host.</p>

<h3>Step 1: Prune Inside Linux &amp; Docker First</h3>
<p>Compacting only reclaims blocks that the guest filesystem actually freed or zeroed. Inside your WSL terminal, clear unused Docker layers, apt archives, and journal logs, then run <code>fstrim</code> if supported:</p>

<pre><code># Inside WSL2 Ubuntu / Debian:
# 1. Remove dangling Docker images, build cache, and unused volumes
docker system df
docker builder prune -af
docker system prune -a --volumes

# 2. Clean package manager caches and old systemd logs
sudo apt-get clean
sudo rm -rf /var/lib/apt/lists/*

# 3. Ask ext4 to discard unmapped blocks back to the VHDX controller
sudo fstrim -av</code></pre>

<h3>Step 2: Locate Your VHDX Files and Shut Down WSL Completely</h3>
<p>Close Docker Desktop (right-click the whale icon in the system tray &rarr; <strong>Quit Docker Desktop</strong>) and terminate every running WSL instance cleanly from an elevated PowerShell prompt:</p>

<pre><code># Confirm everything is stopped before touching VHDX files!
wsl --shutdown
wsl --list --running

# Automatically locate all WSL distro & Docker VHDX files on your drive
Get-ChildItem "$env:LOCALAPPDATA\Packages", "$env:LOCALAPPDATA\Docker" -Recurse -Filter "*.vhdx" -ErrorAction SilentlyContinue |
  Select-Object FullName, @{N="SizeGB";E={[math]::Round($_.Length/1GB,2)}}</code></pre>

<p>You will typically see paths resembling <code>...\Packages\CanonicalGroupLimited.Ubuntu...\LocalState\ext4.vhdx</code> and <code>...\AppData\Local\Docker\wsl\disk\docker_data.vhdx</code>.</p>

<h3>Step 3A: Compact With <code>diskpart</code> (Works on Windows 11 Home &amp; Pro)</h3>
<p>If you run Windows 11 Home—or do not have the Hyper-V management tools installed—use built-in <code>diskpart</code>. Always include <code>readonly</code> when attaching so Windows does not alter ext4 metadata:</p>

<pre><code>diskpart
select vdisk file="C:\Users\YOURNAME\AppData\Local\Packages\CanonicalGroupLimited.Ubuntu_79rhkp1fndgsc\LocalState\ext4.vhdx"
attach vdisk readonly
compact vdisk
detach vdisk
exit</code></pre>

<h3>Step 3B: Compact With <code>Optimize-VHD</code> (Windows 11 Pro / Enterprise)</h3>
<p>On Windows 11 Pro or Enterprise with the Hyper-V PowerShell module enabled (<code>Enable-WindowsOptionalFeature -Online -FeatureName Microsoft-Hyper-V-Management-PowerShell</code>), a single PowerShell command handles full compaction cleanly:</p>

<pre><code># Replace path with your exact ext4.vhdx or docker_data.vhdx path
Optimize-VHD -Path "$env:LOCALAPPDATA\Docker\wsl\disk\docker_data.vhdx" -Mode Full</code></pre>

<div class="callout">
  <strong>If <code>compact vdisk</code> Reclaims Almost Nothing:</strong> First verify you ran <code>docker builder prune -af</code> and <code>sudo fstrim -av</code> inside the guest before shutting down, because deleted files whose blocks were never trimmed remain marked allocated inside the VHDX bitmap. Also check inside WSL with <code>df -h</code> and <code>du -xhd1 /</code> (or review our <a href="/how-to/how-to-check-linux-server-disk-io-memory-oom-kills-dmesg-iotop">Linux disk I/O and OOM diagnostic guide</a>) to make sure a giant log file or core dump isn't still actively sitting on disk.
</div>

<h2>4. Tune Guest <code>/etc/wsl.conf</code>, Antivirus Scans &amp; Relocate Distros Off <code>C:</code></h2>
<p>While <code>%UserProfile%\.wslconfig</code> controls global Hyper-V VM hardware across all distributions, each Linux distro also reads <code>/etc/wsl.conf</code> inside its root filesystem. Optimizing both prevents subtle permission bugs, DNS timeouts over corporate VPNs, and Windows Defender scanning conflicts:</p>

<pre><code># Inside Ubuntu / Debian: sudo nano /etc/wsl.conf
[boot]
systemd=true

[automount]
enabled=true
# Enable POSIX chmod/chown metadata only when touching Windows paths; disable if unused
options="metadata,umask=22,fmask=11"

[interop]
enabled=true
appendWindowsPath=true</code></pre>

<p>Notice one subtle security and performance interaction: when you store repositories in native ext4, Windows Defender does not intercept every Linux <code>open()</code> call like it does under <code>/mnt/c</code>, yet real-time antivirus can still stall whenever Defender scans huge virtual disk blobs (<code>ext4.vhdx</code>) synchronously. Configure safe, scoped VHDX exclusions following our <a href="/how-to/how-to-fix-windows-defender-offline-scan-stuck-high-cpu-antimalware">Windows Defender CPU &amp; Dev Drive guide</a> instead of turning off protection globally.</p>

<h3>Move a Bloated Distro Onto a Secondary NVMe SSD</h3>
<p>If your <code>C:</code> drive is chronically tight even after compacting <code>ext4.vhdx</code>, relocate your entire WSL2 distro onto a secondary NVMe drive (such as <code>D:\WSL\Ubuntu</code>) cleanly using WSL's built-in export/import commands—or in newer WSL 2.3+ builds, pass <code>--location</code> during setup:</p>

<pre><code># 1. Shut down WSL completely and export your Ubuntu distro to a tar archive
wsl --shutdown
mkdir D:\WSL\Backups
wsl --export Ubuntu D:\WSL\Backups\ubuntu-clean.tar

# 2. Import onto D:\WSL\Ubuntu (only unregister the old one AFTER verifying the new import!)
mkdir D:\WSL\Ubuntu
wsl --import Ubuntu-SSD D:\WSL\Ubuntu D:\WSL\Backups\ubuntu-clean.tar --version 2
wsl -d Ubuntu-SSD -- whoami

# 3. Set default user inside /etc/wsl.conf ([user] default=yourname), then clean up
wsl --set-default Ubuntu-SSD</code></pre>

<p>Finally, benchmark the before-and-after difference directly inside your Linux shell: compare <code>time npm ci</code> or <code>dd if=/dev/zero of=test.img bs=1M count=512 oflag=direct</code> inside <code>~/projects</code> versus <code>/mnt/c/temp</code> so you have hard numbers proving the 9P bottleneck is eliminated. Also verify Windows-side memory pressure with <code>Get-Process vmmemWSL | Select-Object WS, PM</code> after dropping Linux caches (<code>sudo sysctl -w vm.drop_caches=3</code>) on older kernels where <code>autoMemoryReclaim</code> is unavailable.</p>

<h3>Prevent Future Docker Log &amp; Overlay Bloat Inside WSL2</h3>
<p>Even after compacting <code>docker_data.vhdx</code>, unbounded container stdout logs can quietly eat tens of gigabytes again over a few weeks of microservice debugging. Inside Docker Desktop (<strong>Settings &rarr; Docker Engine</strong>) or Linux <code>/etc/docker/daemon.json</code>, enforce global JSON log rotation so containers never grow endlessly:</p>

<pre><code>{
  "log-driver": "json-file",
  "log-opts": {
    "max-size": "10m",
    "max-file": "3"
  }
}</code></pre>

<p>Whenever you relocate Docker Desktop's data store through <strong>Settings &rarr; Resources &rarr; Advanced &rarr; Disk image location</strong> or enable <code>wsl --manage Ubuntu --set-sparse true</code>, remember that sparse VHDX files reclaim space dynamically on Linux <code>fstrim</code> without shutting down—but if you ever need to roll back for legacy backup software, run <code>wsl --manage Ubuntu --set-sparse false</code> after terminating WSL.</p>

<h2>5. WSL2 Optimization &amp; Compaction Comparison Table</h2>
<table>
  <thead>
    <tr>
      <th>Bottleneck / Symptom</th>
      <th>Root Mechanism</th>
      <th>Key Setting or Command</th>
      <th>Measured Outcome</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Slow <code>npm</code>, <code>git</code> &amp; Docker bind mounts</strong></td>
      <td><code>/mnt/c</code> Plan 9 (9P) cross-VM syscall translation</td>
      <td>Move repos to <code>~/code</code> (ext4) via <code>\\wsl.localhost</code></td>
      <td>5&times; to 20&times; faster metadata &amp; build times</td>
    </tr>
    <tr>
      <td><strong><code>vmmemWSL</code> hoarding 12+ GB idle RAM</strong></td>
      <td>Uncapped Linux page cache inside Hyper-V VM</td>
      <td><code>memory=8GB</code> + <code>autoMemoryReclaim=gradual</code></td>
      <td>Predictable RAM ceiling &amp; automatic idle release</td>
    </tr>
    <tr>
      <td><strong>Bloated <code>ext4.vhdx</code> (Win 11 Home)</strong></td>
      <td>Dynamic VHDX never shrinks automatically</td>
      <td><code>wsl --shutdown</code> + <code>diskpart compact vdisk</code></td>
      <td>Reclaims freed guest blocks back to Windows SSD</td>
    </tr>
    <tr>
      <td><strong>Bloated <code>docker_data.vhdx</code> (Win 11 Pro)</strong></td>
      <td>Orphaned build caches &amp; un-compacted blocks</td>
      <td><code>docker builder prune -af</code> + <code>Optimize-VHD -Mode Full</code></td>
      <td>Drops Docker disk footprint cleanly in 1 command</td>
    </tr>
    <tr>
      <td><strong>Ongoing automatic VHDX trimming</strong></td>
      <td>Live sparse discard on Windows 11 WSL 2.0+</td>
      <td><code>sparseVhd=true</code> or <code>wsl --manage &lt;Distro&gt; --set-sparse true</code></td>
      <td>Continuously returns freed blocks without manual runs</td>
    </tr>
  </tbody>
</table>
""",
    },
    {
        "id": 675,
        "slug": "how-to-fix-windows-defender-offline-scan-stuck-high-cpu-antimalware",
        "title": "How to Fix Windows Defender Offline Scan Stuck & MsMpEng.exe High CPU Usage",
        "metaTitle": "Fix Windows Defender Offline Stuck & MsMpEng High CPU",
        "metaDescription": "Fix Antimalware Service Executable (MsMpEng.exe) 100% CPU or disk thrashing and Windows Defender Offline scans freezing at 80-90% with safe PowerShell commands.",
        "metaKeywords": "msmpeng.exe high cpu windows 11, antimalware service executable high disk, windows defender offline scan stuck 90 percent, mpcmdrun removedefinitions reset, set-mppreference scanavgcpuloadfactor, windows defender dev drive exclusion, windows defender winre offline fails, defender definition cache corrupt",
        "description": "Stop Antimalware Service Executable (MsMpEng.exe) from pegging your CPU or NVMe disk at 100% and fix Windows Defender Offline scans freezing at 80 to 90 percent. Rather than disabling Microsoft Defender altogether or carving dangerous exclusions like C:\\Users, this guide shows how to pinpoint exact scanned paths with Get-MpPerformanceReport, flush corrupted signature caches with MpCmdRun.exe -RemoveDefinitions, cap background scan load via PowerShell Set-MpPreference -ScanAvgCPULoadFactor, configure Windows 11 Dev Drive Performance Mode safely, and verify WinRE, Secure Boot, BitLocker, and OneDrive placeholder locks when Windows Defender Offline fails to launch or complete.",
        "excerpt": "When MsMpEng.exe spikes CPU and SSD usage to 100% during everyday coding or a Windows Defender Offline scan stalls endlessly at 85% before rebooting without results, disabling antivirus entirely leaves your machine wide open to infostealers and ransomware. Both failures almost always stem from corrupted intelligence definition caches, unrestricted background scan schedules, cloud placeholder rehydration loops, or a missing WinRE recovery partition. Follow these safe PowerShell, Get-MpPerformanceReport, and MpCmdRun.exe commands to flush stale signatures, throttle scan CPU usage cleanly, scope developer exclusions via ReFS Dev Drive, and repair Windows Defender Offline boot prerequisites.",
        "publishedAt": "2026-12-09T08:20:00.000Z",
        "updatedAt": "2026-12-09T08:20:00.000Z",
        "category": CATEGORY,
        "tags": ["Windows Defender", "Windows 11", "CPU Usage", "Security", "Troubleshooting"],
        "author": ADITYA,
        "altImage": "Four-stage Microsoft Defender repair pipeline covering MpCmdRun signature cache reset, PowerShell ScanAvgCPULoadFactor throttling, scoped Dev Drive exclusions, and WinRE Offline scan repair",
        "svg_badge": "DEFENDER PERFORMANCE",
        "svg_title_1": "Fix Defender Offline Stuck",
        "svg_title_2": "& MsMpEng.exe High CPU",
        "svg_sub_1": "Flush corrupt signature caches, cap MsMpEng CPU load with PowerShell,",
        "svg_sub_2": "use scoped Dev Drive exclusions, and repair WinRE Offline Scan stalls.",
        "svg_cards": [
            {
                "title": "Reset Signatures",
                "sub": "Fix Corrupt Cache",
                "b1": "MpCmdRun -RemoveDefinitions",
                "b2": "Pull clean -SignatureUpdate",
                "b3": "Stop infinite loop scans",
            },
            {
                "title": "Throttle & Scope",
                "sub": "Safe PowerShell Caps",
                "b1": "ScanAvgCPULoadFactor 20%",
                "b2": "Enable Dev Drive Perf Mode",
                "b3": "Never exclude C:\\Users!",
            },
            {
                "title": "Offline WinRE",
                "sub": "Fix 85% Scan Freeze",
                "b1": "Check reagentc & SecureBoot",
                "b2": "Pause OneDrive placeholders",
                "b3": "Fallback rescue USB option",
            },
        ],
        "diagram_title": "Microsoft Defender CPU Throttling & Offline Scan Repair Flow",
        "diagram_subtitle": "Resolving MsMpEng.exe thrashing and 80-90% WinRE Offline freezes without compromising security",
        "diagram_steps": [
            {
                "title": "1. Purge Bad Cache",
                "line1": "Run MpCmdRun to remove",
                "line2": "and re-pull clean defs",
                "metric": "Stops Scan Loops",
            },
            {
                "title": "2. Cap Scan CPU",
                "line1": "Set ScanAvgCPULoadFactor",
                "line2": "to 20% via PowerShell",
                "metric": "Caps MsMpEng Load",
            },
            {
                "title": "3. Scope Dev I/O",
                "line1": "Use ReFS Dev Drive or",
                "line2": "exact build-folder scopes",
                "metric": "Zero Broad Risks",
            },
            {
                "title": "4. Fix WinRE Boot",
                "line1": "Verify reagentc, SecureBoot",
                "line2": "& unmount bloated drives",
                "metric": "Offline Scan Finishes",
            },
        ],
        "diagram_takeaway": "Reset corrupt Defender definitions and cap scan CPU; never exclude C:\\Users or Temp.",
        "faq": [
            {
                "title": "Should I add MsMpEng.exe or C:\\ProgramData\\Microsoft\\Windows Defender to exclusions to fix high CPU?",
                "description": "No. That old internet myth does nothing because Microsoft Defender already excludes its own engine directory internally. Adding C:\\Users, Downloads, or MsMpEng.exe simply blinds real-time protection against ransomware and browser infostealers without fixing the underlying scan loop."
            },
            {
                "title": "Why does Windows Defender Offline Scan freeze at 85% or 90% and then reboot?",
                "description": "In the minimal WinRE offline environment, Defender scans raw NTFS volumes sequentially. It commonly stalls around 85-90% when encountering massive sparse VHDX virtual disks, nested multi-gigabyte ISO/archive blobs, slow USB HDDs, or OneDrive/iCloud placeholder rehydration stubs. Disconnecting external backup drives and clearing stale offline scanner caches fixes most stalls."
            },
            {
                "title": "Why does clicking Windows Defender Offline Scan just reboot normally without scanning?",
                "description": "Windows Defender Offline boots into the Windows Recovery Environment (WinRE) to scan before Windows loads. If WinRE is disabled, the Recovery partition was deleted, or UEFI Secure Boot/BCD boot entries are corrupted, the system skips WinRE and boots straight back to the desktop."
            },
            {
                "title": "Is Windows 11 Dev Drive Performance Mode safer than manual folder exclusions?",
                "description": "Yes. Dev Drive formats a VHDX or partition as ReFS and enables asynchronous Defender Performance Mode scanning. Files written to a Dev Drive are still scanned safely in the background without blocking compiler, git, or npm syscalls synchronously—whereas manual path exclusions leave folders completely unmonitored."
            },
            {
                "title": "Why do PowerShell Set-MpPreference commands return Access Denied even as Administrator?",
                "description": "Tamper Protection (enabled by default on Windows 11) blocks scripts from disabling core Defender features, though ScanAvgCPULoadFactor usually works in an elevated PowerShell prompt. If your PC is Intune-managed or Group Policy enforces scan settings, local overrides will be blocked by enterprise policy."
            }
        ],
        "html": r"""
<p class="lead">Watching <strong>Antimalware Service Executable</strong> (<code>MsMpEng.exe</code>) peg your CPU or NVMe disk at 100%—or watching a <strong>Windows Defender Offline scan</strong> freeze stubbornly at 85–90% before rebooting without a report—tempts many users into disabling antivirus altogether. Turning off Microsoft Defender or excluding your entire <code>C:\Users</code> folder leaves your PC exposed to infostealers and ransomware. Instead, you can eliminate both problems cleanly by flushing corrupted signature caches with <code>MpCmdRun.exe</code>, capping background scan CPU load in PowerShell, scoping developer I/O through Windows 11 <strong>Dev Drive</strong>, and fixing the WinRE and cloud-placeholder bottlenecks behind Offline scan hangs.</p>

<h2>1. Why <code>MsMpEng.exe</code> Thrashes CPU and Disk (Real Causes vs. Myths)</h2>
<p>First, ignore the widespread advice telling you to exclude <code>MsMpEng.exe</code> or <code>C:\ProgramData\Microsoft\Windows Defender</code>. Defender already excludes its own engine internals; adding those paths neither lowers CPU nor speeds up scans. Real <code>MsMpEng.exe</code> thrashing comes from three specific triggers:</p>
<ul>
  <li><strong>Corrupt Signature or Engine Cache:</strong> Partially downloaded intelligence updates cause Defender to re-evaluate the same system binaries continuously in a tight loop.</li>
  <li><strong>Synchronous Real-Time Inspection of Build Artifacts:</strong> Compiling Rust, C++, Java, or running <code>npm install</code> creates tens of thousands of tiny temporary files inside <code>node_modules</code> or <code>target\</code>. Every file handle close triggers synchronous kernel inspection (also check our <a href="/how-to/how-to-fix-windows-11-100-percent-disk-usage-nvme-sata-storahci">Windows 11 100% disk usage guide</a> if StorAHCI or SysMain compounds SSD spikes).</li>
  <li><strong>Unrestricted Catch-Up &amp; Scheduled Scans:</strong> By default, Windows allows scheduled scans to consume up to <strong>50% CPU</strong> (<code>ScanAvgCPULoadFactor = 50</code>) and immediately fires a catch-up scan if your laptop was asleep during the scheduled window.</li>
</ul>

<figure class="diagram-figure my-6">
  <img src="/posts/how-to-fix-windows-defender-offline-scan-stuck-high-cpu-antimalware-diagram.svg" alt="Four-stage Microsoft Defender repair pipeline covering MpCmdRun signature cache reset, PowerShell ScanAvgCPULoadFactor throttling, scoped Dev Drive exclusions, and WinRE Offline scan repair" width="1200" height="460" />
  <figcaption>Safe Microsoft Defender optimization: purge corrupt signatures, enforce a 20% scan CPU cap, isolate dev I/O safely, and fix WinRE Offline scan blockers.</figcaption>
</figure>

<h2>2. Profile What <code>MsMpEng.exe</code> Is Actually Scanning Right Now</h2>
<p>Before changing any exclusion or schedule, catch <code>MsMpEng.exe</code> in the act. Windows 11 includes a built-in Defender performance profiler (<code>New-MpPerformanceRecording</code> and <code>Get-MpPerformanceReport</code>) that records 30 seconds of kernel scan telemetry and tells you the exact process, file extension, and directory burning CPU cycles:</p>

<pre><code># Run in elevated PowerShell while MsMpEng.exe CPU is spiking
mkdir C:\Temp -Force | Out-Null
New-MpPerformanceRecording -RecordTo C:\Temp\defender.etl
# Let it record for 20-30 seconds while the spike reproduces, then press Ctrl+C or Enter to stop

# Summarize top scanned paths, extensions, and triggering processes
Get-MpPerformanceReport -Path C:\Temp\defender.etl -TopFiles 10 -TopProcesses 10 -TopExtensions 10</code></pre>

<p>If the report points straight at a compiler (<code>node.exe</code>, <code>rustc.exe</code>, <code>java.exe</code>) churning inside build directories, jump to the Dev Drive section below. If it points at Windows system folders, <code>C:\ProgramData\Microsoft\Windows Defender</code>, or loops endlessly on random temp files while the PC sits idle, reset the signature cache next.</p>

<h2>3. Reset Corrupt Defender Signature Caches Cleanly</h2>
<p>If <code>MsMpEng.exe</code> stays elevated even while your PC sits idle with no browser or compiler running, flush Defender's local intelligence definitions and force a clean download from Microsoft's CDN. Open an elevated Command Prompt (<code>cmd.exe</code> as Administrator) and run:</p>

<pre><code>REM 1. Purge all cached malware signatures safely
"%ProgramFiles%\Windows Defender\MpCmdRun.exe" -RemoveDefinitions -All

REM 2. Pull fresh security intelligence definitions immediately
"%ProgramFiles%\Windows Defender\MpCmdRun.exe" -SignatureUpdate

REM 3. Inspect current engine health and last scan times in PowerShell
powershell -Command "Get-MpComputerStatus | Select-Object AMRunningMode, AntivirusEnabled, RealTimeProtectionEnabled, AntivirusSignatureVersion, QuickScanAge, FullScanAge"</code></pre>

<p>If <code>MpCmdRun.exe -SignatureUpdate</code> fails with an update or network code (such as <code>0x80070002</code> or <code>0x80240022</code>), verify Windows Update health using our <a href="/how-to/how-to-fix-windows-update-stuck-downloading-error-0x80070002-0x800f081f">Windows Update repair steps</a> so signature delivery resumes normally.</p>

<h2>4. Cap Background Scan CPU Load &amp; Catch-Up Storms</h2>
<p>Rather than killing real-time protection, instruct Defender's scanner to sip CPU cycles gracefully and prevent catch-up scans from ambushing you the moment you open your laptop lid. Run these commands in an elevated PowerShell window:</p>

<pre><code># Inspect current throttling preferences
Get-MpPreference | Select-Object ScanAvgCPULoadFactor, DisableCatchupQuickScan, DisableCatchupFullScan, ScanOnlyIfIdleEnabled

# Cap scheduled scan CPU usage at 20% (valid range: 5 to 100)
Set-MpPreference -ScanAvgCPULoadFactor 20

# Stop missed scheduled scans from hammering your laptop right on wake
Set-MpPreference -DisableCatchupQuickScan $true
Set-MpPreference -DisableCatchupFullScan $true

# Require system idle state before scheduled scans start
Set-MpPreference -ScanOnlyIfIdleEnabled $true</code></pre>

<p>You can also confirm in <strong>Task Scheduler</strong> (<code>taskschd.msc</code>) under <strong>Task Scheduler Library &rarr; Microsoft &rarr; Windows &rarr; Windows Defender</strong> that <strong>Windows Defender Scheduled Scan</strong> has <em>Start the task only if the computer is idle</em> and <em>Start only if on AC power</em> configured cleanly. To inspect whether a third-party app is triggering non-stop file writes that force Defender to scan constantly, open <a href="/apps/best-free-windows-startup-service-inspector-apps-autoruns-process-explorer">Process Explorer or System Informer</a> and sort by I/O Writes.</p>

<h2>5. Safe Developer &amp; Build-Artifact Exclusions (Without Exposing <code>C:\Users</code>)</h2>
<p>Never add blanket exclusions for <code>C:\</code>, <code>C:\Users</code>, <code>Downloads</code>, or common script interpreters like <code>powershell.exe</code>. Malicious payloads specifically target user Downloads and Temp folders because amateur optimization guides tell people to exclude them.</p>
<ol>
  <li><strong>Best Option — Windows 11 Dev Drive (ReFS Performance Mode):</strong> On Windows 11 23H2/24H2, open <strong>Settings &rarr; System &rarr; Storage &rarr; Advanced storage settings &rarr; Disks &amp; volumes &rarr; Create Dev Drive</strong>. Create a 50+ GB ReFS virtual disk (or partition) exclusively for your Git repos, Cargo/Gradle caches, and <code>node_modules</code>. Windows automatically activates <strong>Defender Performance Mode</strong> on Dev Drives—switching real-time blocking into asynchronous scanning so builds fly while malware still gets caught before execution! Verify it anytime with:
    <pre><code>fsutil devdrv query D:</code></pre>
  </li>
  <li><strong>Fallback — Scoped Project Output Exclusions:</strong> If you cannot create a Dev Drive, limit exclusions strictly to compiled artifact subfolders inside a dedicated code directory (never <code>Downloads</code>!), or specific trusted VM virtual disk files:
    <pre><code># Safe, tightly scoped build-cache and WSL virtual disk exclusions
Add-MpPreference -ExclusionPath "C:\Dev\Repos\my-app\node_modules"
Add-MpPreference -ExclusionPath "C:\Dev\Repos\my-app\target"
Add-MpPreference -ExclusionPath "$env:LOCALAPPDATA\Docker\wsl\disk\docker_data.vhdx"</code></pre>
  </li>
</ol>

<h2>6. Fix Windows Defender Offline Scan Stuck at 80–90% or Failing to Boot</h2>
<p><strong>Windows Defender Offline</strong> reboots your PC into a tiny, trusted WinRE image to hunt rootkits and locked kernel drivers before Windows mounts normally. Under the hood, Defender stages a temporary offline scanner payload inside <code>C:\ProgramData\Microsoft\Windows Defender\Offline Scanner</code> and sets a one-time boot entry pointing to WinRE. When it either refuses to launch (rebooting straight back to desktop) or hangs endlessly around 80–90%, work through these five checks:</p>
<ul>
  <li><strong>Verify WinRE Partition &amp; Secure Boot State:</strong> Offline Scan literally cannot run if WinRE is disabled or its partition was removed during a resize. Check both in elevated PowerShell/CMD:
    <pre><code>reagentc /info
Confirm-SecureBootUEFI</code></pre>
    If <code>reagentc /info</code> reports <code>Disabled</code> or lacks a valid Recovery partition, rebuild it using our <a href="/how-to/how-to-shrink-extend-windows-partition-stuck-unmovable-files-recovery">WinRE partition recovery guide</a>; if Secure Boot is off on an MBR disk, review our <a href="/how-to/how-to-enable-secure-boot-tpm-2-windows-11-convert-mbr-to-gpt-no-data-loss">UEFI &amp; Secure Boot enablement tutorial</a>.</li>
  <li><strong>Expect BitLocker Unlock Prompts Inside WinRE:</strong> If you enabled BitLocker with a custom PIN or startup key rather than automatic TPM-only unlock, WinRE cannot mount <code>C:</code> automatically—meaning Windows Defender Offline either aborts or waits at a recovery prompt. Have your 48-digit BitLocker key ready, or temporarily suspend BitLocker for one reboot (`Suspend-BitLocker -MountPoint "C:" -RebootCount 1`) right before launching the Offline scan.</li>
  <li><strong>Clear Corrupt Offline Scanner Payloads:</strong> Delete stale staged offline scan binaries so Windows downloads a fresh WinRE scanner bundle on the next run:
    <pre><code>Remove-Item "C:\ProgramData\Microsoft\Windows Defender\Offline Scanner\*" -Recurse -Force -ErrorAction SilentlyContinue</code></pre>
  </li>
  <li><strong>Unplug External HDDs &amp; Pause Cloud Sync Stubs:</strong> At 80–90%, WinRE's single-threaded scanner often stalls chewing through 4 TB USB backup drives, 50 GB nested backup archives, or cloud sync placeholder folders (OneDrive Files On-Demand). Safely eject external drives, pause OneDrive sync, and shut down WSL (<code>wsl --shutdown</code>) before triggering <strong>Microsoft Defender Antivirus (offline scan)</strong>.</li>
  <li><strong>Inspect Offline Logs or Use a Bootable Rescue ISO:</strong> If WinRE still stalls past 45 minutes due to missing RAID/NVMe drivers, inspect <code>C:\Windows\Microsoft Antimalware\Support\MpBoot.log</code> and <code>C:\ProgramData\Microsoft\Windows Defender\Support\MPLog-*.log</code>, or verify clean second-opinion detection using our <a href="/apps/best-free-malware-rootkit-scanner-rescue-apps-windows-defender-emsisoft-kaspersky">bootable rescue USB and second-opinion malware scanner guide</a>.</li>
</ul>

<div class="callout">
  <strong>Where to Read Offline Scan Results Afterward:</strong> Unlike normal desktop scans, Windows Defender Offline does not always pop a toast notification after rebooting. Open <strong>Event Viewer &rarr; Applications and Services Logs &rarr; Microsoft &rarr; Windows &rarr; Windows Defender &rarr; Operational</strong> and filter for Event IDs <code>1001</code> (scan finished), <code>1116</code> (threat detected), and <code>2030</code> (Offline scan launch status).
</div>

<h2>7. Tamper Protection, Cloud Sample Loops &amp; Verification</h2>
<p>Two common surprises trip up power users tuning Microsoft Defender via PowerShell:</p>
<ul>
  <li><strong>Why Some Commands Succeed and Others Fail Under Tamper Protection:</strong> Windows 11 enables <strong>Tamper Protection</strong> by default so malware cannot turn off Real-Time Protection via Registry edits. Fortunately, safe performance tuning—like setting <code>ScanAvgCPULoadFactor</code>, configuring <code>DisableCatchupQuickScan</code>, or adding scoped exclusions via <code>Add-MpPreference</code>—works normally from an elevated PowerShell prompt unless your device is locked by corporate Intune or Group Policy. Verify protection health anytime without guessing:
    <pre><code># Confirm Tamper Protection and Real-Time Protection remain active after tuning
Get-MpComputerStatus | Select-Object IsTamperProtected, RealTimeProtectionEnabled, BehaviorMonitorEnabled, IoavProtectionEnabled
Get-ScheduledTask -TaskPath "\Microsoft\Windows\Windows Defender\" | Select-Object TaskName, State</code></pre>
  </li>
  <li><strong>Cloud-Delivered Sample Uploads on Huge Custom Binaries:</strong> If <code>MsMpEng.exe</code> stalls for 30–60 seconds every time you launch a newly compiled 500 MB game binary or proprietary installer, Defender's Cloud-Delivered Protection may be uploading large unknown PE headers for analysis. Keep Cloud-Delivered Protection enabled, and adjust sample submission only if needed (<code>Set-MpPreference -SubmitSamplesConsent SendSafeSamples</code>) while compiling inside a signed or Dev Drive directory.</li>
</ul>
<p>Once your definitions are reset and scan throttling is applied, test a manual quick pass via <code>Start-MpScan -ScanType QuickScan</code> in PowerShell while monitoring Task Manager. A healthy Quick Scan on an NVMe SSD should finish in under three minutes while holding total <code>MsMpEng.exe</code> CPU utilization neatly under your 20% ceiling.</p>

<h2>8. Defender Symptom &amp; Safe Resolution Table</h2>
<table>
  <thead>
    <tr>
      <th>Symptom</th>
      <th>Underlying Cause</th>
      <th>Diagnostic Check</th>
      <th>Safe Fix</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong><code>MsMpEng.exe</code> stuck high CPU at idle</strong></td>
      <td>Corrupt signature or engine cache loop</td>
      <td><code>Get-MpComputerStatus</code></td>
      <td><code>MpCmdRun.exe -RemoveDefinitions -All</code> then <code>-SignatureUpdate</code></td>
    </tr>
    <tr>
      <td><strong>PC lags during scheduled scans / wake</strong></td>
      <td>Default 50% CPU cap &amp; catch-up scans</td>
      <td><code>Get-MpPreference</code></td>
      <td>Set <code>ScanAvgCPULoadFactor 20</code> &amp; <code>DisableCatchupQuickScan $true</code></td>
    </tr>
    <tr>
      <td><strong>Slow <code>npm</code> / Rust / C++ compile times</strong></td>
      <td>Synchronous real-time I/O inspection</td>
      <td><code>fsutil devdrv query D:</code></td>
      <td>Move repos to Windows 11 ReFS <strong>Dev Drive</strong> (Performance Mode)</td>
    </tr>
    <tr>
      <td><strong>Offline Scan reboots straight to desktop</strong></td>
      <td>WinRE disabled or missing Recovery volume</td>
      <td><code>reagentc /info</code></td>
      <td>Re-enable or rebuild 1024 MB WinRE partition + enable Secure Boot</td>
    </tr>
    <tr>
      <td><strong>Offline Scan freezes at 80–90%</strong></td>
      <td>Massive external HDDs, sparse VHDX, or stale payload</td>
      <td>Event ID <code>2030</code> / <code>1001</code></td>
      <td>Purge <code>Offline Scanner</code> cache, unplug USB HDDs, retry</td>
    </tr>
  </tbody>
</table>
""",
    },
    {
        "id": 676,
        "slug": "how-to-enable-hardware-accelerated-gpu-scheduling-resizable-bar-bios-windows",
        "title": "How to Enable Resizable BAR & Hardware-Accelerated GPU Scheduling Safely on Windows 11",
        "metaTitle": "Enable Resizable BAR & HAGS on Windows 11 Safely (BIOS)",
        "metaDescription": "Enable Resizable BAR (Above 4G Decoding, CSM off) and Windows 11 HAGS safely without breaking MBR boot drives, verify Large Memory Range, and fix OBS stutter.",
        "metaKeywords": "enable resizable bar bios windows 11, above 4g decoding csm disabled mbr, hardware accelerated gpu scheduling hags, verify large memory range device manager, hags obs encoding vr stutter, smart access memory sam bios, convert mbr to gpt before disabling csm, dxdiag gpu-z resizable bar",
        "description": "Safely enable Resizable BAR (AMD Smart Access Memory) in UEFI BIOS alongside Windows 11 Hardware-Accelerated GPU Scheduling (HAGS) without stranding your PC on a non-booting legacy MBR drive. Disabling CSM and turning on Above 4G Decoding is mandatory for Resizable BAR, yet flipping CSM off on an MBR Windows installation instantly causes boot failures. Learn how to verify GPT partition status first, configure BIOS options across major motherboard vendors, confirm Large Memory Range in Device Manager and GPU-Z, and diagnose exact scenarios where disabling HAGS eliminates OBS encoding drops or VR micro-stutters.",
        "excerpt": "Unlocking Resizable BAR (ReBAR / AMD Smart Access Memory) and Windows 11 Hardware-Accelerated GPU Scheduling (HAGS) can boost PCIe VRAM throughput, unlock DLSS Frame Generation, and prevent catastrophic performance drops on Intel Arc GPUs—yet enabling them blindly carries a classic BIOS trap. Because Resizable BAR requires Above 4G Decoding and disabling legacy CSM, toggling CSM off on a legacy MBR boot disk will boot-loop straight into BIOS. This guide walks you through pre-flight GPT verification, BIOS settings, Device Manager Large Memory Range and GPU-Z validation, and knowing exactly when disabling HAGS fixes OBS or VR frame-pacing stutters.",
        "publishedAt": "2026-12-09T08:10:00.000Z",
        "updatedAt": "2026-12-09T08:10:00.000Z",
        "category": CATEGORY,
        "tags": ["GPU", "Resizable BAR", "HAGS", "BIOS", "Windows 11"],
        "author": ADITYA,
        "altImage": "Four-stage Windows 11 Resizable BAR and HAGS pipeline checking GPT partition safety, enabling Above 4G Decoding with CSM off, toggling HAGS, and verifying Large Memory Range",
        "svg_badge": "GPU & BIOS TUNING",
        "svg_title_1": "Resizable BAR & HAGS Setup",
        "svg_title_2": "Safe BIOS, Verify & OBS Fix",
        "svg_sub_1": "Enable Above 4G Decoding and CSM Off safely without breaking MBR boot,",
        "svg_sub_2": "verify Large Memory Range in Windows 11, and tune HAGS for OBS or VR.",
        "svg_cards": [
            {
                "title": "Pre-Flight GPT",
                "sub": "Prevent CSM Boot Failure",
                "b1": "Verify GPT before CSM=Off",
                "b2": "Backup BitLocker recovery",
                "b3": "Check GPU VBIOS support",
            },
            {
                "title": "BIOS & Windows",
                "sub": "Enable ReBAR + HAGS",
                "b1": "Above 4G Decoding: Enabled",
                "b2": "Re-Size BAR: Auto / Enabled",
                "b3": "HAGS On (WDDM 2.7+ req)",
            },
            {
                "title": "Verify & Tune",
                "sub": "Large Memory & OBS",
                "b1": "Check Large Memory Range",
                "b2": "Confirm in GPU-Z & dxdiag",
                "b3": "Toggle HAGS off if OBS lags",
            },
        ],
        "diagram_title": "Safe Resizable BAR & HAGS Enablement & Verification Pipeline",
        "diagram_subtitle": "Preventing MBR-to-CSM boot lockouts while enabling full-VRAM BAR mapping and WDDM scheduling",
        "diagram_steps": [
            {
                "title": "1. GPT & VBIOS Check",
                "line1": "Confirm disk is GPT before",
                "line2": "disabling legacy CSM",
                "metric": "Boot-Safe Guard",
            },
            {
                "title": "2. UEFI BIOS Config",
                "line1": "CSM=Disabled, Above 4G=On",
                "line2": "and Re-Size BAR=Enabled",
                "metric": "Maps Full VRAM BAR",
            },
            {
                "title": "3. Windows HAGS",
                "line1": "Toggle HAGS in Display >",
                "line2": "Graphics and reboot PC",
                "metric": "GPU Frame Scheduler",
            },
            {
                "title": "4. Verify & Audit",
                "line1": "Check Large Memory Range,",
                "line2": "GPU-Z & OBS/VR pacing",
                "metric": "Validated Throughput",
            },
        ],
        "diagram_takeaway": "Verify GPT before disabling CSM; confirm Large Memory Range and test HAGS in OBS/VR.",
        "faq": [
            {
                "title": "Why did my PC stop booting into Windows after I disabled CSM for Resizable BAR?",
                "description": "Disabling CSM (Compatibility Support Module) switches the motherboard to pure UEFI booting, which strictly requires a GPT-formatted boot drive with an EFI System Partition. If your Windows drive was originally installed on a legacy MBR partition table, turning off CSM makes the drive unbootable until you either re-enable CSM or convert the disk safely with mbr2gpt."
            },
            {
                "title": "What is the difference between Resizable BAR and Hardware-Accelerated GPU Scheduling (HAGS)?",
                "description": "Resizable BAR is a PCIe hardware/firmware feature that expands the CPU's VRAM access window from a legacy 256 MB aperture to your GPU's entire 8 GB to 24 GB framebuffer. HAGS is a Windows 10/11 WDDM 2.7+ driver feature that offloads GPU memory scheduling from the Windows CPU kernel onto a dedicated scheduling processor on the graphics card."
            },
            {
                "title": "How can I be 100% sure Resizable BAR is actually active in Windows 11?",
                "description": "Open Device Manager -> Display adapters -> right-click your GPU -> Properties -> Resources tab. When Resizable BAR is active, you will see a Large Memory Range entry spanning gigabytes of 64-bit address space alongside standard Memory Range entries. TechPowerUp GPU-Z and NVIDIA/AMD control panels also report Resizable BAR / SmartAccess Memory status."
            },
            {
                "title": "Why do some streamers and VR players disable HAGS even though it is recommended?",
                "description": "When a game saturates GPU compute at 99%, HAGS can starve background GPU tasks—causing OBS Studio NVENC encoder lag, dropped frames, or SteamVR / Virtual Desktop frame-pacing micro-stutters on certain driver versions. Disabling HAGS restores CPU-kernel GPU arbitration, though note that NVIDIA DLSS 3/4 Frame Generation requires HAGS enabled."
            },
            {
                "title": "Which GPUs actually require a VBIOS update before Resizable BAR turns on?",
                "description": "NVIDIA RTX 3060 Ti, 3070, 3080, and 3090 cards manufactured before March 2021 shipped without ReBAR-capable VBIOS firmware and require a manufacturer VBIOS flash before NVIDIA Control Panel reports Resizable BAR: Yes. RTX 3060, RTX 40/50 series, AMD RX 6000+, and Intel Arc GPUs support it out of the box."
            }
        ],
        "html": r"""
<p class="lead"><strong>Resizable BAR</strong> (also branded <strong>AMD Smart Access Memory</strong>) and Windows 11 <strong>Hardware-Accelerated GPU Scheduling (HAGS)</strong> unlock tangible GPU responsiveness—from preventing severe framerate collapses on Intel Arc graphics cards to enabling DLSS Frame Generation and lowering PCIe VRAM transfer overhead. Yet turning on Resizable BAR in BIOS involves a notorious boot trap: it requires <strong>Above 4G Decoding</strong> and disabling legacy <strong>CSM</strong>, which instantly breaks booting if your Windows drive still uses an MBR partition table. Follow this verified guide to validate GPT readiness, configure BIOS and HAGS safely, confirm <strong>Large Memory Range</strong> in Windows 11, and spot when HAGS hurts OBS or VR frame pacing.</p>

<h2>1. Resizable BAR vs. HAGS: Two Separate Subsystems</h2>
<p>Although guides often lump them together, Resizable BAR and HAGS operate at completely different layers of your PC stack:</p>
<ul>
  <li><strong>Resizable BAR (PCIe Base Address Register):</strong> Under legacy PCIe specifications, the CPU could only address a GPU's VRAM through a tiny <strong>256 MB window</strong> at a time, forcing textures, shaders, and geometry buffers to queue up sequentially. Enabling Resizable BAR maps the GPU's full 8 GB, 12 GB, 16 GB, or 24 GB framebuffer into 64-bit host address space above 4 GB—complementing fast <a href="/tech/pcie-5-vs-pcie-4-lanes-directstorage-gpu-nvme-bottlenecks">PCIe lane throughput and DirectStorage pipelines</a>.</li>
  <li><strong>Hardware-Accelerated GPU Scheduling (HAGS):</strong> Introduced with WDDM 2.7, HAGS moves high-frequency GPU memory management and queue scheduling from the Windows CPU kernel (<code>dxgkrnl.sys</code>) onto a hardware scheduler inside the GPU itself. That lowers scheduling overhead slightly and is a strict prerequisite for NVIDIA DLSS 3/4 Frame Generation.</li>
</ul>

<figure class="diagram-figure my-6">
  <img src="/posts/how-to-enable-hardware-accelerated-gpu-scheduling-resizable-bar-bios-windows-diagram.svg" alt="Four-stage Windows 11 Resizable BAR and HAGS pipeline checking GPT partition safety, enabling Above 4G Decoding with CSM off, toggling HAGS, and verifying Large Memory Range" width="1200" height="460" />
  <figcaption>Safe GPU optimization workflow: verify GPT boot compatibility first so disabling CSM never strands Windows, then validate Large Memory Range and HAGS stability.</figcaption>
</figure>

<h2>2. Pre-Flight Safety: Check GPT Partition Style &amp; GPU Firmware</h2>
<p>Do <strong>not</strong> reboot into BIOS and disable CSM until you confirm two prerequisites in Windows 11 first. Open an elevated PowerShell prompt and verify that your OS disk already uses <strong>GPT</strong> (not MBR) and check your WDDM driver version:</p>

<pre><code># 1. Confirm your Windows boot disk uses GPT (NOT MBR)
Get-Disk | Select-Object Number, FriendlyName, PartitionStyle, IsBoot

# 2. Check BitLocker status so you have your recovery key ready before BIOS changes
Get-BitLockerVolume | Select-Object MountPoint, ProtectionStatus

# 3. Check current WDDM level and HAGS registry setting (2 = On, 1 = Off)
Get-ItemProperty "HKLM:\SYSTEM\CurrentControlSet\Control\GraphicsDrivers" -Name HwSchMode -ErrorAction SilentlyContinue</code></pre>

<p>If <code>PartitionStyle</code> says <code>MBR</code> on your boot disk, turning off CSM in BIOS will produce a <em>Reboot and Select proper Boot device</em> error until you turn CSM back on. Convert cleanly first using <code>mbr2gpt</code> in our <a href="/how-to/how-to-enable-secure-boot-tpm-2-windows-11-convert-mbr-to-gpt-no-data-loss">MBR to GPT zero-data-loss tutorial</a>. Also note: early 2020–2021 NVIDIA RTX 3060 Ti, 3070, 3080, and 3090 cards require a vendor VBIOS update (plus a motherboard BIOS update on older Intel 400-series or AMD B450/X470 boards) before Resizable BAR activates.</p>

<h2>3. Enable Resizable BAR Safely in UEFI BIOS</h2>
<p>Reboot into your motherboard UEFI setup (<code>shutdown /r /fw /t 0</code> in an admin terminal jumps straight into BIOS without hammering <code>Del</code>/<code>F2</code>). Switch to <strong>Advanced Mode</strong> and apply these settings in exact order:</p>
<ol>
  <li><strong>Disable CSM (Compatibility Support Module):</strong> Under <strong>Boot &rarr; CSM (Compatibility Support Module)</strong>, set <strong>Launch CSM</strong> to <code>Disabled</code>. Save and reboot once to verify Windows 11 still boots cleanly in pure UEFI mode before enabling 4G decoding.</li>
  <li><strong>Enable Above 4G Decoding:</strong> Navigate to <strong>Advanced &rarr; PCI Subsystem Settings</strong> (ASUS), <strong>Settings &rarr; Advanced &rarr; PCIe/PCI Subsystem Settings</strong> (MSI), <strong>Settings &rarr; IO Ports</strong> (Gigabyte), or <strong>Advanced &rarr; Chipset Configuration</strong> (ASRock). Set <strong>Above 4G Decoding</strong> to <code>Enabled</code>.</li>
  <li><strong>Enable Resizable BAR:</strong> Right underneath Above 4G Decoding, set <strong>Re-Size BAR Support</strong> (or <strong>Resizable BAR</strong>) to <code>Auto</code> or <code>Enabled</code>. (On AMD platforms, it may appear alongside <strong>Above 4G Decoding</strong> as <strong>Re-Size BAR Support</strong>; leave <strong>SR-IOV Support</strong> disabled unless you run GPU virtualization.)</li>
  <li><strong>Save &amp; Exit (F10):</strong> Confirm changes and boot back into Windows 11.</li>
</ol>

<div class="callout">
  <strong>Don't Panic if BIOS Appears Blank or Loops:</strong> If you forgot to check MBR vs. GPT and Windows fails to boot after disabling CSM, simply re-enter BIOS, set <strong>Launch CSM = Enabled</strong>, boot back into Windows, run <code>mbr2gpt /validate /allowFullOS</code> and <code>mbr2gpt /convert /allowFullOS</code>, and then disable CSM safely. On rare older HDMI/DisplayPort GPUs lacking a UEFI GOP module, a DisplayPort firmware update from NVIDIA/AMD also resolves blank pre-boot BIOS screens when CSM is off.
</div>

<h2>4. Enable Windows 11 Hardware-Accelerated GPU Scheduling (HAGS)</h2>
<p>Once back inside Windows 11 with a WDDM 2.7+ driver installed, enable HAGS through Settings:</p>
<ol>
  <li>Open <strong>Settings</strong> (<code>Win + I</code>) &rarr; <strong>System &rarr; Display &rarr; Graphics</strong>.</li>
  <li>Click <strong>Default graphics settings</strong> (or <strong>Change default graphics settings</strong> on Windows 11 22H2/23H2).</li>
  <li>Toggle <strong>Hardware-accelerated GPU scheduling</strong> to <strong>On</strong>.</li>
  <li>Reboot your PC—HAGS changes do not take effect until the display driver stack restarts cleanly.</li>
</ol>

<p>If the toggle is completely missing from <strong>Default graphics settings</strong>, open <code>dxdiag</code> (<code>Win + R &rarr; dxdiag</code>), switch to the <strong>Display</strong> tab, and check <strong>Driver Model</strong> on the right. Your GPU driver must be <strong>WDDM 2.7 or newer</strong> (Windows 11 uses WDDM 3.0–3.2 for modern RTX/Radeon/Arc GPUs); update your graphics driver if it is stuck on Microsoft Basic Display Adapter or an outdated WDDM 2.6 release.</p>

<h2>5. Verify Resizable BAR &amp; HAGS in 3 Independent Tools</h2>
<p>Never assume a BIOS toggle actually activated full-BAR mapping—many older boards silently fall back to 256 MB if a VBIOS or chipset limitation is hit. Verify across all three layers:</p>
<ul>
  <li><strong>Windows Device Manager (Definitive OS Proof):</strong> Press <code>Win + X</code> &rarr; <strong>Device Manager &rarr; Display adapters</strong> &rarr; right-click your GPU &rarr; <strong>Properties &rarr; Resources</strong> tab. Scroll through <em>Resource settings</em>. You <strong>must</strong> see an entry labeled <strong>Large Memory Range</strong> (for example, <code>0000004000000000 - 00000043FFFFFFFF</code> for a 16 GB BAR) in addition to regular <code>Memory Range</code> rows. No Large Memory Range = Resizable BAR is not active!</li>
  <li><strong>Vendor Control Panels &amp; GPU-Z:</strong> Open <strong>TechPowerUp GPU-Z</strong> and check the main box <strong>Resizable BAR: Enabled</strong>—clicking it opens a diagnostic checklist showing every prerequisite (Above 4G Decoding, CSM Disabled, WDDM driver, VBIOS, and BAR0/BAR1 sizes in MB). Alternatively check <strong>NVIDIA Control Panel &rarr; System Information</strong> (<code>Resizable BAR: Yes</code>) or <strong>AMD Adrenalin &rarr; Performance &rarr; Tuning</strong> (<code>AMD SmartAccess Memory: Enabled</code>).</li>
  <li><strong>CLI Verification via <code>nvidia-smi</code> &amp; <code>dxdiag</code>:</strong> On NVIDIA GPUs, run <code>nvidia-smi -q | findstr /I "BAR1" -A 3</code> in Command Prompt to inspect total mapped BAR1 memory (showing your full VRAM instead of <code>256 MiB</code>). Confirm HAGS is live by checking <code>HwSchMode = 2</code> in Registry or generating a headless report with <code>dxdiag /whql:off /t C:\Temp\dxdiag.txt</code> and checking <code>HwSchMode: Enabled</code>. Pair these checks with <a href="/apps/best-hardware-temperature-fan-control-apps-hwinfo-fancontrol-macs-fan-control">HWiNFO64</a> and our <a href="/tech/variable-refresh-rate-vrr-freesync-gsync-lfc-frame-pacing-explained">VRR &amp; FreeSync frame-pacing architecture guide</a> when benchmarking smoothness.</li>
</ul>

<h2>6. Platform Compatibility Matrix, Multi-GPU &amp; Per-Game Overrides</h2>
<p>Before troubleshooting why GPU-Z still shows Resizable BAR disabled despite correct BIOS flags, verify your CPU, chipset, and VBIOS meet hardware requirements:</p>
<ul>
  <li><strong>NVIDIA GeForce:</strong> Supported on RTX 30/40/50 desktop and mobile GPUs paired with Intel 10th Gen+ (with motherboard BIOS update) or AMD Ryzen 3000/5000/7000/9000 CPUs. Early RTX 3060 Ti, 3070, 3080, and 3090 cards shipped before March 2021 require a vendor VBIOS flash; NVIDIA also maintains a driver-level whitelist so ReBAR only activates in validated games unless overridden per executable in NVIDIA Profile Inspector.</li>
  <li><strong>AMD Radeon (Smart Access Memory):</strong> Supported on RX 6000, RX 7000, and RX 9000 cards paired with AMD Ryzen 3000+ (excluding Zen+ Ryzen 3200G/3400G APUs) on 400/500/600/800-series motherboards, as well as modern Intel platforms.</li>
  <li><strong>Intel Arc (A-Series &amp; B-Series):</strong> Resizable BAR is effectively mandatory on Intel Arc discrete GPUs—running without ReBAR on older non-4G boards causes 30–60% framerate losses and severe shader hitching.</li>
  <li><strong>Multi-GPU, Capture Cards &amp; Thunderbolt eGPUs:</strong> Adding a second GPU, PCIe NVMe carrier card, or Thunderbolt eGPU requires extra 64-bit MMIO address space—so keep <strong>Above 4G Decoding</strong> enabled even if you disable Resizable BAR for troubleshooting. If an older PCIe capture card hangs POST after enabling 4G Decoding, update motherboard AGESA/ME firmware or test moving the add-in card to a chipset PCIe slot.</li>
</ul>
<p>Note also that once CSM is disabled for pure UEFI booting, confirm <strong>Secure Boot</strong> remains enabled (or set to Standard/Windows UEFI mode) so anti-cheat kernels and Windows 11 BitLocker PCR measurements remain intact across reboots without triggering recovery key prompts.</p>

<h2>7. When Disabling HAGS Fixes OBS Encoding &amp; VR Stutter</h2>
<p>While Resizable BAR is almost universally beneficial (and can always be disabled per-game if an old DirectX 11 title misbehaves), <strong>HAGS has real scheduling trade-offs</strong>. Keep Resizable BAR <strong>ON</strong>, but test turning HAGS <strong>OFF</strong> if you encounter any of these reproducible Windows 11 symptoms:</p>
<ul>
  <li><strong>OBS Studio Encoding Lag at 99% GPU Load:</strong> When a DX12 game pushes GPU usage to 99%, GPU-side scheduling under HAGS can starve OBS's scene compositing and NVENC queue, triggering <em>Encoding overloaded</em> dropped frames even when running OBS as Administrator. Turning HAGS <strong>Off</strong> restores CPU-kernel GPU priority arbitration cleanly (also see our <a href="/apps/best-open-source-screen-recording-obs-alternatives-simplescreenrecorder-sharex">OBS Studio recording optimization guide</a>).</li>
  <li><strong>PCVR Frame-Pacing Micro-Stutter:</strong> SteamVR, Meta Quest Link, and Virtual Desktop pipelines tightly synchronize compositor frames on exact VSync intervals; several NVIDIA/AMD driver branches exhibit periodic compositor spikes with HAGS On.</li>
  <li><strong>Browser Video Flicker &amp; Multi-Monitor Stalls:</strong> On dual-monitor setups mixing refresh rates (for instance, a 165 Hz primary display beside a 60 Hz secondary screen), HAGS combined with Windows Multi-Plane Overlay (MPO) occasionally causes Chromium/Edge black-box flickers or video stutter—disable HAGS first when isolating multi-monitor desktop lag.</li>
  <li><strong>Important Exception:</strong> If you rely on <strong>NVIDIA DLSS 3 or DLSS 4 Frame Generation</strong>, Windows requires HAGS set to <strong>On</strong>—toggling HAGS Off disables Frame Generation in supported games.</li>
</ul>

<h2>8. Resizable BAR vs. HAGS Reference Table</h2>
<table>
  <thead>
    <tr>
      <th>Feature</th>
      <th>Layer</th>
      <th>Mandatory Prerequisites</th>
      <th>How to Verify Active</th>
      <th>When to Turn Off</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Resizable BAR / AMD SAM</strong></td>
      <td>UEFI BIOS + PCIe BAR0 + VBIOS</td>
      <td>GPT boot drive, CSM Disabled, Above 4G Decoding On</td>
      <td>Device Manager shows <strong>Large Memory Range</strong>; GPU-Z <code>Enabled</code></td>
      <td>Rarely—only if an individual legacy DX11 game crashes (use driver profile instead)</td>
    </tr>
    <tr>
      <td><strong>HAGS</strong></td>
      <td>Windows 11 WDDM 2.7+ &amp; GPU Scheduler</td>
      <td>Settings &rarr; Display &rarr; Graphics &rarr; Default graphics settings</td>
      <td><code>HwSchMode = 2</code> in Registry or <code>dxdiag</code> report</td>
      <td>If OBS Studio drops NVENC frames at 99% GPU load or VR frame-pacing stutters</td>
    </tr>
  </tbody>
</table>
""",
    },
]

if __name__ == "__main__":
    svg_errs = check_svg_limits(POSTS)
    meta_errs = check_meta_and_word_counts(POSTS)
    if svg_errs or meta_errs:
        sys.exit(1)
    save_batch(POSTS, PLANNED_ROUTES)
    print("ALL 5 POSTS (672-676) SAVED SUCCESSFULLY!")
