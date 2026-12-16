from batch_common import *

S1 = "how-to-fix-windows-11-kernel-security-check-failure-0x139-memory-driver-dump"
S2 = "how-to-fix-microsoft-store-not-downloading-apps-stuck-pending-windows-11"
S3 = "how-to-fix-windows-11-right-click-slow-restore-classic-context-menu"
S4 = "how-to-stop-bitlocker-recovery-key-prompt-every-boot-after-bios-update"
S5 = "how-to-fix-google-play-store-download-pending-error-android"

POSTS = [
mk(792, 0, HOWTO, ADITYA, S1,
"How to Fix Windows 11 KERNEL_SECURITY_CHECK_FAILURE (0x139) Blue Screen",
"Fix Windows 11 Kernel Security Check Failure 0x139 BSOD",
"Fix Windows 11 KERNEL_SECURITY_CHECK_FAILURE 0x139: read the minidump, test RAM, remove bad drivers, repair system files and stop random blue screen restarts.",
"kernel security check failure windows 11, 0x139 bsod fix, kernel_security_check_failure memory dump, windbg analyze minidump, driver verifier windows 11, memtest86 windows 11 blue screen, sfc dism blue screen, ntoskrnl.exe bsod",
"Fix the Windows 11 KERNEL_SECURITY_CHECK_FAILURE blue screen (stop code 0x139) by identifying which driver or memory fault corrupted a kernel data structure. This guide shows how to read the minidump with WinDbg and BlueScreenView, test RAM with Windows Memory Diagnostic and MemTest86, remove the faulty storage, antivirus, or VPN driver, run DISM and SFC repairs, and use Driver Verifier safely. You will also learn how XMP overclocks, outdated NVMe firmware, and failing SSD cables trigger 0x139 crashes, so your laptop or desktop stops rebooting during games, video calls, or idle sleep resume.",
"A KERNEL_SECURITY_CHECK_FAILURE blue screen with stop code 0x139 means Windows detected corrupted kernel data, usually caused by a buggy driver, unstable RAM, or damaged system files. Instead of reinstalling Windows, follow this diagnostic path: collect the minidump, read the faulting module with WinDbg, run a real memory test, remove recently updated drivers, repair the component store with DISM and SFC, and disable unstable XMP or overclock profiles. Each step includes exact commands, menu paths, and a decision table so you fix the root cause permanently.",
["Windows 11", "BSOD", "0x139", "Kernel Security Check Failure", "Drivers", "Memory Diagnostics"],
"Four-stage Windows 11 0x139 blue screen workflow covering minidump analysis, RAM testing, driver removal and system file repair",
"WINDOWS 11 BSOD", "Fix Kernel Security Check", "Failure (Stop Code 0x139)",
"Read the minidump, isolate the faulty driver or RAM module, then repair system",
"files so random blue screens and restart loops stop for good.",
[card("Read the Dump","Minidump Analysis","Open C:\\Windows\\Minidump","WinDbg !analyze -v","Note faulting module"),
 card("Test Hardware","RAM, SSD & XMP","Run MemTest86 passes","Disable XMP profile","Check SSD SMART health"),
 card("Repair Software","Drivers & Files","DISM RestoreHealth + SFC","Roll back bad driver","Clean-boot to confirm")],
"Windows 11 0x139 Blue Screen Diagnosis Pipeline",
"From a raw minidump to the exact driver, memory fault, or system file causing corruption",
[step("1. Collect Dump","Enable minidump logging","Copy C:\\Windows\\Minidump","Evidence Saved"),
 step("2. Name the Culprit","WinDbg !analyze -v finds","MODULE_NAME and stack","Faulting .sys Found"),
 step("3. Test Hardware","MemTest86 plus SMART","Drop XMP to JEDEC speed","RAM / SSD Verdict"),
 step("4. Repair & Verify","DISM, SFC, driver rollback","Driver Verifier stress run","Zero New Crashes")],
"A 0x139 crash is corruption detected, not the cause - the dump names the guilty module.",
f"""<p class="lead">The Windows 11 <strong>KERNEL_SECURITY_CHECK_FAILURE</strong> blue screen, stop code <strong>0x139</strong>, appears when the kernel detects corrupted data such as a damaged linked list or stack cookie. The usual culprits are a faulty driver, unstable RAM from an XMP overclock, a failing SSD, or damaged system files. Do not reinstall Windows yet. Read the minidump to name the faulting module, run a proper memory test, remove or roll back the offending driver, then repair the component store with DISM and SFC. This guide gives exact commands and menu paths for every step on laptops and desktops.</p>

<h2>What Stop Code 0x139 Actually Means</h2>
<p>Windows protects critical kernel structures with integrity checks. When a driver writes past the end of a buffer, frees memory twice, or when a flipped bit in RAM corrupts a list pointer, the next consistency check fails and Windows deliberately halts the machine to prevent data loss. The blue screen is therefore the <em>detector</em>, not the <em>cause</em>. That is why generic advice such as running a registry cleaner never works: the fix lives in whatever corrupted the memory in the first place.</p>
<p>The first parameter shown in the bug check tells you the type of corruption. Value <code>0x3</code> means a LIST_ENTRY corruption (typical of a driver double-free), <code>0x2</code> a stack cookie or security-cookie mismatch, and <code>0x1D</code> a guarded-list corruption. You can see these numbers in the minidump even when the screen reboots too fast to photograph.</p>

<div class="callout"><strong>Before you start:</strong> if Windows reboots in a loop, hold the power button for 10 seconds three times to enter Windows Recovery Environment, then choose <strong>Troubleshoot &rarr; Advanced options &rarr; Startup Settings &rarr; Restart &rarr; 4 (Safe Mode)</strong>. Every step below works from Safe Mode.</div>

<h2>Step 1: Make Sure Windows Saves a Minidump</h2>
<p>Without a dump you are guessing. Open <strong>Control Panel &rarr; System &rarr; Advanced system settings &rarr; Startup and Recovery &rarr; Settings</strong> and set <strong>Write debugging information</strong> to <strong>Automatic memory dump</strong> (or <em>Small memory dump</em> on small SSDs). Keep <strong>Automatically restart</strong> unchecked while you troubleshoot so the stop screen stays visible. Confirm the page file is system-managed, because a dump cannot be written without one.</p>
<pre><code># Verify crash dump settings from an elevated PowerShell
Get-CimInstance Win32_OSRecoveryConfiguration | Format-List DebugInfoType, AutoReboot, DebugFilePath

# List the newest dumps
Get-ChildItem C:\\Windows\\Minidump | Sort-Object LastWriteTime -Descending | Select-Object -First 5 Name, Length, LastWriteTime</code></pre>

<h2>Step 2: Read the Dump to Name the Faulting Module</h2>
<p>The fastest no-install option is the free <strong>BlueScreenView</strong> utility, which lists every dump and highlights drivers found on the stack. For a precise answer, install <strong>WinDbg</strong> from the Microsoft Store, open the newest <code>.dmp</code> file with <strong>File &rarr; Open dump file</strong>, and run:</p>
<pre><code>!analyze -v
lmvm &lt;module_name_from_MODULE_NAME_line&gt;
.bugcheck</code></pre>
<p>Look at <code>MODULE_NAME</code>, <code>IMAGE_NAME</code>, and <code>PROCESS_NAME</code>. If the image is a vendor driver such as <code>nvlddmkm.sys</code>, <code>rtwlane.sys</code>, <code>iaStorAC.sys</code>, or an antivirus filter like <code>klif.sys</code>, you have your culprit. If the image is <code>ntoskrnl.exe</code> with no third-party driver, the corruption was likely caused by hardware (RAM, SSD, CPU overclock) and the stack simply landed in the kernel. Use the table below to decide your next move.</p>

<table>
  <thead><tr><th>What the dump shows</th><th>Most likely cause</th><th>First action</th></tr></thead>
  <tbody>
    <tr><td><code>nvlddmkm.sys</code> / <code>amdkmdag.sys</code></td><td>GPU driver corruption or overclock</td><td>Clean install with DDU, reset GPU clocks</td></tr>
    <tr><td><code>stornvme.sys</code> / <code>iaStorAC.sys</code></td><td>NVMe firmware or Intel RST driver bug</td><td>Update SSD firmware, use Microsoft inbox driver</td></tr>
    <tr><td><code>ndis.sys</code> / VPN or Wi-Fi <code>.sys</code></td><td>Network filter driver (VPN, firewall)</td><td>Uninstall VPN client, update Wi-Fi driver</td></tr>
    <tr><td>Antivirus filter driver</td><td>Third-party security suite conflict</td><td>Remove with vendor cleanup tool</td></tr>
    <tr><td><code>ntoskrnl.exe</code> only, varied stacks</td><td>Unstable RAM, XMP, or CPU undervolt</td><td>Reset BIOS to defaults, run MemTest86</td></tr>
  </tbody>
</table>

{fig(S1, "Windows 11 0x139 blue screen diagnosis pipeline from minidump collection to driver or RAM verdict and repair", "Collect the dump, name the faulting module, test hardware, then repair software.")}

<h2>Step 3: Test RAM Properly (Not Just Windows Memory Diagnostic)</h2>
<p>Because 0x139 is so often caused by flipped bits, memory is the second suspect after drivers. Start with the built-in tool: press <code>Win + R</code>, type <code>mdsched.exe</code>, choose <strong>Restart now and check for problems</strong>, and select <em>Extended</em> test mode with <code>F1</code>. It catches blatant faults but misses many timing errors. For a trustworthy verdict, create a USB stick with <strong>MemTest86</strong> (or MemTest86+) and run at least <strong>four full passes</strong>, ideally overnight. One red error line means a bad module or an unstable memory setting.</p>
<ol>
  <li><strong>Enter BIOS/UEFI</strong> and load <strong>Optimized Defaults</strong>. This disables XMP/EXPO, Precision Boost Overdrive, and manual voltages, returning memory to JEDEC speed.</li>
  <li><strong>Run MemTest86 again.</strong> If errors disappear, your XMP profile was unstable. Re-enable it and raise DRAM voltage by one small step, or lower the frequency one notch.</li>
  <li><strong>Test one stick at a time</strong> in slot A2 (the usual primary slot) if errors persist, to isolate a bad DIMM. Reseat modules and clean contacts with a dry lint-free cloth.</li>
  <li><strong>Laptops with soldered RAM</strong> cannot be swapped, so a failing result means a warranty or board-level repair.</li>
</ol>
<p>If you recently upgraded memory, our guide on <a href="@how-to:how-to-upgrade-laptop-ram">upgrading laptop RAM and checking channels and XMP</a> explains why mixed kits are a classic 0x139 trigger.</p>

<h2>Step 4: Check the SSD and Its Cable or Firmware</h2>
<p>A drive that stalls or returns corrupt data can crash the storage stack. Open PowerShell as administrator and read the drive's reliability counters:</p>
<pre><code>Get-PhysicalDisk | Get-StorageReliabilityCounter | Format-List DeviceId, Temperature, Wear, ReadErrorsTotal, WriteErrorsTotal, PowerOnHours
Get-PhysicalDisk | Select FriendlyName, HealthStatus, OperationalStatus, MediaType</code></pre>
<p>Any non-zero <code>ReadErrorsTotal</code>, wear above 90 percent, or a <em>Warning</em> health status justifies an immediate backup. Install <strong>CrystalDiskInfo</strong> for SMART attributes such as reallocated sectors and media errors, and update the SSD firmware with the manufacturer's utility (Samsung Magician, WD Dashboard, Crucial Storage Executive). On desktops with SATA drives, replace the data cable, because a loose connector causes intermittent corruption that looks exactly like a software bug. Our <a href="@how-to:how-to-check-used-laptop-battery-ssd-health">SSD health checklist</a> covers the SMART numbers worth worrying about.</p>

<h2>Step 5: Remove or Roll Back the Guilty Driver</h2>
<p>If the dump named a driver, identify the package that owns it. Run this in an elevated terminal to list third-party driver packages with dates:</p>
<pre><code>pnputil /enum-drivers
driverquery /v /fo table | findstr /i "&lt;modulename&gt;"</code></pre>
<p>Then open <strong>Device Manager</strong>, right-click the device, choose <strong>Properties &rarr; Driver &rarr; Roll Back Driver</strong> if available, or <strong>Uninstall device</strong> and tick <em>Attempt to remove the driver for this device</em>. Reboot so Windows installs its inbox driver, which is slower but extremely stable. Only after the crashes stop should you install the vendor's latest WHQL driver, preferably downloaded from the hardware vendor and not a driver-updater app.</p>
<ul>
  <li><strong>Graphics:</strong> use Display Driver Uninstaller in Safe Mode, then install one stable driver release, and reset any manual overclock in MSI Afterburner.</li>
  <li><strong>Storage controllers:</strong> on Intel systems the Intel RST/VMD driver is a known source of 0x139 on new Windows builds; test with the Microsoft <code>StorNVMe</code> driver by switching the SATA mode only if you understand BitLocker implications (see our <a href="@how-to:how-to-stop-bitlocker-recovery-key-prompt-every-boot">BitLocker recovery prompt guide</a> first).</li>
  <li><strong>Security and VPN software:</strong> remove third-party antivirus, firewall, and VPN clients using the vendor's removal tool, then test with only Microsoft Defender.</li>
  <li><strong>Peripherals:</strong> unplug docks, capture cards, and RGB controllers for a day. USB filter drivers corrupt kernel lists more often than people expect.</li>
</ul>

<h2>Step 6: Repair System Files With DISM and SFC</h2>
<p>If the dump points to <code>ntoskrnl.exe</code> or a Microsoft driver, repair Windows itself. Always run DISM first so SFC has a healthy source to copy from:</p>
<pre><code>DISM /Online /Cleanup-Image /CheckHealth
DISM /Online /Cleanup-Image /ScanHealth
DISM /Online /Cleanup-Image /RestoreHealth
sfc /scannow
chkdsk C: /scan</code></pre>
<p>If <code>RestoreHealth</code> fails with a source error, mount a Windows 11 ISO and point DISM at it: <code>DISM /Online /Cleanup-Image /RestoreHealth /Source:WIM:D:\\sources\\install.wim:1 /LimitAccess</code>. When SFC reports unfixable files, check <code>C:\\Windows\\Logs\\CBS\\CBS.log</code> for the failing component. If you also see the <em>Critical Process Died</em> stop code, follow our <a href="@how-to:how-to-fix-windows-11-bsod-critical-process-died">Critical Process Died repair guide</a>, because both share the same repair chain.</p>

<h2>Step 7: Stress the Suspect Safely With Driver Verifier</h2>
<p>When the dump is inconclusive, <strong>Driver Verifier</strong> forces suspect drivers to misbehave loudly so the blue screen names them. Use it carefully, because it can cause boot loops on a bad driver.</p>
<ol>
  <li>Create a restore point and note how to reach Safe Mode.</li>
  <li>Run <code>verifier</code>, choose <strong>Create custom settings</strong>, tick <em>Special pool</em>, <em>Force IRQL checking</em>, <em>Pool tracking</em>, and <em>Deadlock detection</em>.</li>
  <li>Select <strong>Select driver names from a list</strong> and tick only non-Microsoft drivers.</li>
  <li>Reboot and use the PC normally. The next crash will show <code>DRIVER_VERIFIER_DETECTED_VIOLATION</code> with the exact driver.</li>
  <li>Turn it off afterward with <code>verifier /reset</code>, then reboot.</li>
</ol>

<div class="callout"><strong>Warning:</strong> never leave Driver Verifier enabled for daily use. It slows the system and is a diagnostic tool only. Always run <code>verifier /reset</code> once you have a verdict.</div>

<h2>Step 8: Clean Boot and Windows Update Checks</h2>
<p>Use <code>msconfig</code> to hide Microsoft services, disable all remaining ones, and disable startup items in Task Manager. If the blue screens vanish, re-enable groups in halves until the crash returns. Also open <strong>Settings &rarr; Windows Update &rarr; Update history &rarr; Uninstall updates</strong> and remove any cumulative update installed just before the first crash. Then pause updates for a week while you confirm stability. Laptops should also receive the latest BIOS, since AGESA and microcode fixes resolve many memory-training bugs, which is the theme of our deeper explainer on <a href="@tech:ddr5-memory-training-timings">DDR5 memory training and stability</a>.</p>

<h2>When to Reset or Reinstall</h2>
<p>If hardware tests pass, no driver is named, and DISM repairs finish cleanly, use <strong>Settings &rarr; System &rarr; Recovery &rarr; Reset this PC &rarr; Keep my files</strong> as a last software step. A crash that survives a clean reset points to hardware, so back up your files and contact the manufacturer. For related startup problems after a fresh install, see how to <a href="@how-to:how-to-enable-secure-boot-tpm-2-windows-11">enable Secure Boot and TPM 2.0</a> correctly, because misconfigured firmware settings sometimes accompany unstable boots.</p>
<p>Keep a short log of every change and the date of each crash. Once you have gone seven days without a stop code after a single change, you have found the fix. Resist changing five things at once, since that hides the real cause and tends to bring the blue screen back the next time Windows updates a driver silently.</p>
""",
[("Is KERNEL_SECURITY_CHECK_FAILURE 0x139 caused by hardware or software?",
  "Either. The code means the kernel found corrupted data. Faulty drivers and damaged system files are the most common software causes, while unstable RAM, XMP overclocks, and failing SSDs are the hardware causes. The minidump names the faulting module and tells you which path to follow."),
 ("Where is the minidump file stored in Windows 11?",
  "Minidumps are saved in C:\\Windows\\Minidump, while a full or automatic dump is saved as C:\\Windows\\MEMORY.DMP. Open them with WinDbg or BlueScreenView after enabling dump creation under Startup and Recovery settings."),
 ("Can I fix 0x139 by running only sfc /scannow?",
  "Sometimes, but SFC works best after DISM RestoreHealth repairs the component store. If the crash is caused by a bad driver or unstable memory, SFC will report no integrity violations and the blue screen will return, so analyze the dump first."),
 ("Should I disable XMP to stop random blue screens?",
  "Yes, as a test. Load default BIOS settings so RAM runs at JEDEC speed, then run MemTest86. If errors disappear, your XMP profile was unstable and needs a small voltage increase or a lower frequency."),
 ("Is it safe to use Driver Verifier on my main PC?",
  "It is safe if you create a restore point and know how to enter Safe Mode, because a bad driver can cause a boot loop. Use it only temporarily on non-Microsoft drivers and always run verifier /reset after you identify the culprit."),
 ("When does 0x139 mean I need a new SSD or motherboard?",
  "If SMART data shows media errors or rising reallocated sectors, replace the SSD. If MemTest86 fails on every stick in a known-good slot, or crashes continue after a clean Windows reset, suspect the motherboard or CPU memory controller.")]),

mk(793, 1, HOWTO, DEEPAK, S2,
"How to Fix Microsoft Store Not Downloading Apps or Stuck on Pending in Windows 11",
"Fix Microsoft Store Not Downloading or Stuck Pending Windows 11",
"Fix Microsoft Store downloads stuck on Pending or Waiting in Windows 11: reset the Store cache, repair services, clear SoftwareDistribution and fix error 0x80131500.",
"microsoft store not downloading apps, microsoft store stuck on pending, wsreset windows 11, microsoft store error 0x80131500, windows store download waiting, re-register microsoft store powershell, store licensing service, windows update services store",
"Microsoft Store apps stuck on Pending, Waiting, or Starting download in Windows 11 usually trace back to a corrupted Store cache, stopped Windows Update services, broken time or region settings, or a damaged app package registration. This guide gives the exact order to fix it: run WSReset, restart the BITS and Windows Update services, clear the Store LocalCache, re-register Microsoft Store with PowerShell, and repair errors like 0x80131500 and 0x80073D12. You will also learn how Delivery Optimization, proxy settings, and low disk space silently block downloads and how to confirm each fix quickly.",
"When the Microsoft Store shows Pending, Waiting, or a spinning circle forever, the download pipeline is blocked somewhere between the Store cache, the Windows Update and BITS services, the licensing service, or your network settings. Do not reinstall Windows. Work through a short sequence: reset the Store cache with WSReset, restart the supporting services, clear stale download folders, re-register the Store package with PowerShell, and check date, region, proxy, and free space. Each fix includes the exact commands and how to verify it worked before moving on.",
["Windows 11", "Microsoft Store", "WSReset", "0x80131500", "App Downloads", "Troubleshooting"],
"Four-stage Windows 11 Microsoft Store download repair workflow covering cache reset, services, package re-registration and network checks",
"MICROSOFT STORE FIX", "Fix Store Downloads Stuck", "On Pending or Waiting",
"Reset the cache, restart update services and re-register the Store package",
"so apps and games download and install again on Windows 11.",
[card("Reset Cache","WSReset & Sign-in","Run wsreset.exe","Sign out, sign in","Check date and region"),
 card("Fix Services","BITS & Updates","Restart wuauserv, bits","Clear Download folder","Start Install Service"),
 card("Re-register","Package & Network","Get-AppxPackage repair","Disable proxy and VPN","Free 10 GB on C:")],
"Windows 11 Microsoft Store Download Repair Pipeline",
"Clear the cache, restart services, rebuild the Store package, then verify the network path",
[step("1. Reset the Cache","Run wsreset.exe from","Win + R as normal user","Fresh Store Cache"),
 step("2. Restart Services","BITS, Windows Update,","InstallService, ClipSVC","Services Running"),
 step("3. Re-register","Get-AppxPackage Store","Add-AppxPackage manifest","Package Rebuilt"),
 step("4. Verify Network","No proxy, correct time,","10 GB free on system drive","Download Starts")],
"Pending almost always means a blocked service or stale cache, not a broken internet link.",
f"""<p class="lead">If the Microsoft Store in Windows 11 will not download apps and every item sits on <strong>Pending</strong>, <strong>Waiting</strong>, or <strong>Starting download</strong>, the problem is rarely your internet speed. The cause is usually a corrupted Store cache, stopped Windows Update or BITS services, a damaged Microsoft Store package registration, or wrong date, region, proxy, or free space settings. This guide fixes the issue in a safe order: reset the cache with WSReset, restart services, clear the download folders, re-register the Store with PowerShell, and confirm the network path, without reinstalling Windows or losing any installed apps.</p>

<h2>Why Store Downloads Hang on Pending</h2>
<p>A Store download is not a simple file transfer. When you click Get, the Store asks the <strong>Microsoft Store Install Service</strong> (<code>InstallService</code>) to queue a package, the <strong>Client License Service</strong> (<code>ClipSVC</code>) to validate your entitlement, and the <strong>Background Intelligent Transfer Service</strong> (<code>BITS</code>) plus <strong>Delivery Optimization</strong> to fetch the bytes. If any link in that chain is stopped or holds stale data, the queue shows Pending without an error message. Knowing the chain explains why the fixes below work in this exact order.</p>
<table>
  <thead><tr><th>Symptom</th><th>Likely broken component</th><th>Fix section</th></tr></thead>
  <tbody>
    <tr><td>Stuck on Pending, nothing moves</td><td>Store cache or InstallService</td><td>Steps 1 and 2</td></tr>
    <tr><td>Spinner, then error 0x80131500</td><td>Cache, time, or network proxy</td><td>Steps 1, 5, 6</td></tr>
    <tr><td>Error 0x80073D12 or 0x80070005</td><td>Package registration, drive permissions</td><td>Steps 3 and 7</td></tr>
    <tr><td>Starts then stops at 99 percent</td><td>Low disk space or corrupted download</td><td>Steps 4 and 7</td></tr>
    <tr><td>Only one game fails</td><td>Gaming Services package</td><td>Step 8</td></tr>
  </tbody>
</table>

<h2>Step 1: Run WSReset and Re-Sign In</h2>
<p>The Store keeps a local cache of listings, tokens, and queued downloads. A corrupted cache is the number one cause of endless Pending. Close the Store completely, press <code>Win + R</code>, type <code>wsreset.exe</code>, and press Enter. A blank black window opens for about 30 seconds and the Store launches by itself when finished. Do not close the black window early.</p>
<p>After it opens, click your profile picture and <strong>Sign out</strong>, then sign in again with your Microsoft account. Next open <strong>Settings &rarr; Time &amp; language &rarr; Date &amp; time</strong>, switch <em>Set time automatically</em> off and on, and click <strong>Sync now</strong>, because a skewed clock invalidates the Store's security tokens. Also check <strong>Time &amp; language &rarr; Language &amp; region</strong> and make sure the <em>Country or region</em> matches the region of your Microsoft account, since a mismatch blocks purchases and some downloads.</p>

<h2>Step 2: Restart the Services Behind Downloads</h2>
<p>Open an elevated PowerShell (right-click Start, choose <strong>Terminal (Admin)</strong>) and run the following. It stops the services, restarts them, and sets the important ones to start normally:</p>
<pre><code>Stop-Service wuauserv, bits, InstallService, ClipSVC -Force -ErrorAction SilentlyContinue
Start-Service bits
Start-Service wuauserv
Start-Service InstallService
Start-Service ClipSVC
Get-Service wuauserv, bits, InstallService, ClipSVC, DoSvc | Select Name, Status, StartType</code></pre>
<p>If any service refuses to start or shows <em>Disabled</em>, open <code>services.msc</code>, double-click it, and set <strong>Startup type</strong> to <strong>Manual</strong> or <strong>Automatic (Delayed Start)</strong> for BITS and Windows Update, then click Start. Disabled services are common after privacy or debloat scripts, so also review our guide to <a href="@how-to:how-to-disable-windows-11-recall-copilot-telemetry">disabling Windows 11 telemetry safely</a> so you do not break the update pipeline again.</p>

<h2>Step 3: Re-Register the Microsoft Store Package</h2>
<p>If the cache reset did not help, the Store app registration may be damaged. Re-registering rebuilds it without deleting your installed apps:</p>
<pre><code>Get-AppxPackage -AllUsers Microsoft.WindowsStore | ForEach-Object {{ Add-AppxPackage -DisableDevelopmentMode -Register "$($_.InstallLocation)\\AppXManifest.xml" }}
Get-AppxPackage -AllUsers Microsoft.StorePurchaseApp | ForEach-Object {{ Add-AppxPackage -DisableDevelopmentMode -Register "$($_.InstallLocation)\\AppXManifest.xml" }}
Get-AppxPackage -AllUsers Microsoft.DesktopAppInstaller | ForEach-Object {{ Add-AppxPackage -DisableDevelopmentMode -Register "$($_.InstallLocation)\\AppXManifest.xml" }}</code></pre>
<p>Red error text about packages already in use is normal for some items. Restart the PC and test a small download such as Windows Terminal. If the Store itself fails to open, use <strong>Settings &rarr; Apps &rarr; Installed apps &rarr; Microsoft Store &rarr; Advanced options &rarr; Repair</strong>, and only if that fails choose <strong>Reset</strong>, which clears Store data but keeps your purchases tied to your account.</p>

{fig(S2, "Windows 11 Microsoft Store download repair pipeline from cache reset to service restart, package re-registration and network verification", "Four repairs in order: cache, services, package registration, network checks.")}

<h2>Step 4: Clear the Stale Download Folders</h2>
<p>A half-downloaded or corrupted package can stall the whole queue. Stop the services first, then delete the cached files. Windows rebuilds the folders automatically.</p>
<pre><code>Stop-Service wuauserv, bits, InstallService -Force
Remove-Item C:\\Windows\\SoftwareDistribution\\Download\\* -Recurse -Force -ErrorAction SilentlyContinue
Remove-Item "$env:LOCALAPPDATA\\Packages\\Microsoft.WindowsStore_8wekyb3d8bbwe\\LocalCache\\*" -Recurse -Force -ErrorAction SilentlyContinue
Start-Service bits, wuauserv, InstallService</code></pre>
<p>After this, open the Store, go to <strong>Library &rarr; Get updates</strong>, and let it re-queue downloads. If you are short on space, use our guide to <a href="@how-to:how-to-free-up-c-drive-winsxs-hibernation-windows-old">free up the C drive safely</a>, because Store installs need at least 10 GB free on the system drive even when you install apps to another disk.</p>

<h2>Step 5: Check Proxy, VPN, DNS, and Delivery Optimization</h2>
<p>Store traffic uses system proxy settings, not only your browser. Open <strong>Settings &rarr; Network &amp; internet &rarr; Proxy</strong> and make sure <em>Automatically detect settings</em> is on and no manual proxy is configured. Disconnect any VPN and try again, since many VPNs block Microsoft content delivery hosts. In an elevated terminal run <code>netsh winhttp show proxy</code>; if it shows a proxy you do not use, reset it with <code>netsh winhttp reset proxy</code>.</p>
<p>Next open <strong>Settings &rarr; Windows Update &rarr; Advanced options &rarr; Delivery Optimization</strong>, and toggle <em>Allow downloads from other PCs</em> off. Peer downloads sometimes hang on managed networks. If your DNS is slow or filtered, switch to an encrypted public resolver as explained in our guide on <a href="@how-to:how-to-stop-isp-dns-hijacking-throttling-encrypted-dns">stopping ISP DNS hijacking with encrypted DNS</a>, then run <code>ipconfig /flushdns</code> and retry the download.</p>

<h2>Step 6: Fix Error 0x80131500 and Similar Codes</h2>
<p>The <strong>0x80131500</strong> error means the Store cannot reach its servers or its token is invalid. After WSReset and a clock sync, run <code>sfc /scannow</code> and <code>DISM /Online /Cleanup-Image /RestoreHealth</code> to repair system files, then restart. Disable <strong>Settings &rarr; Network &amp; internet &rarr; Advanced network settings</strong> options such as metered connection, which pauses large downloads. For error <strong>0x80073D12</strong>, the target drive is the problem, so open <strong>Settings &rarr; System &rarr; Storage &rarr; Advanced storage settings &rarr; Where new content is saved</strong> and set new apps to <strong>C:</strong> temporarily. Error <strong>0x80070005</strong> is a permissions fault; fix it by running the Store reset above and checking that your account is an administrator.</p>

<h2>Step 7: Verify Disk Space and Drive Health</h2>
<p>Store apps unpack into <code>C:\\Program Files\\WindowsApps</code>, a protected folder. If the drive is nearly full, downloads reach 99 percent and fail. Check free space, then check for file system errors:</p>
<pre><code>Get-PSDrive C | Select Used, Free
chkdsk C: /scan
Get-AppxLog | Select -First 20</code></pre>
<p>If you moved the default save location to a secondary drive, confirm that drive uses NTFS and is not set to read-only. Removable or exFAT drives cannot host Store apps reliably, which is a frequent reason a game installs to D: and then fails.</p>

<h2>Step 8: Repair Gaming Services and Xbox App Downloads</h2>
<p>Game Pass and Xbox titles depend on <strong>Gaming Services</strong>. If only games hang, remove and reinstall it from an elevated terminal, then reinstall it from the Store:</p>
<pre><code>Get-AppxPackage *gamingservices* -AllUsers | Remove-AppxPackage -AllUsers
Remove-Item "HKLM:\\SYSTEM\\CurrentControlSet\\Services\\GamingServices" -Recurse -Force -ErrorAction SilentlyContinue
Remove-Item "HKLM:\\SYSTEM\\CurrentControlSet\\Services\\GamingServicesNet" -Recurse -Force -ErrorAction SilentlyContinue
start ms-windows-store://pdp/?productid=9MWPM2CQNLHN</code></pre>
<div class="callout"><strong>Tip:</strong> install the new Gaming Services entry only after restarting once. If the Xbox app also loops on sign-in, sign out of both apps, run WSReset again, and then sign in to the Microsoft Store first.</div>

<h2>Alternative: Install Apps With winget When the Store Is Broken</h2>
<p>You do not need the Store to get most software. The built-in Windows Package Manager can install Store catalog apps and regular programs from the terminal and often works even when the Store UI hangs:</p>
<pre><code>winget search "Windows Terminal"
winget install --id Microsoft.WindowsTerminal --source msstore --accept-package-agreements
winget upgrade --all --include-unknown</code></pre>
<p>If <code>winget</code> reports a source error, run <code>winget source reset --force</code> and try again. This workaround keeps you productive while you finish the repairs above, and it is a clean way to confirm the network and services are healthy.</p>

<h2>Final Verification Checklist</h2>
<ul>
  <li>The date, time zone, and region match your account and the clock is synced.</li>
  <li><code>wuauserv</code>, <code>bits</code>, <code>InstallService</code>, and <code>ClipSVC</code> show Running or Manual start without errors.</li>
  <li>No proxy or VPN is intercepting traffic and DNS resolves normally.</li>
  <li>At least 10 GB is free on the system drive and chkdsk reports no errors.</li>
  <li>A small test app installs, followed by the larger app you originally wanted.</li>
</ul>
<p>If the Store still fails after all of this, create a fresh local administrator account and test there. If it works, your original profile is corrupted and you can migrate your files. Otherwise use <strong>Settings &rarr; System &rarr; Recovery &rarr; Fix problems using Windows Update</strong>, which reinstalls the current build while keeping apps and files.</p>
""",
[("What does Pending mean in the Microsoft Store?",
  "Pending means the Store queued your download but the install service, license service, or BITS has not started the transfer. A stale cache, stopped services, wrong clock or region, or low disk space are the usual reasons, so reset the cache and restart the services first."),
 ("Will wsreset.exe delete my installed apps or purchases?",
  "No. WSReset clears only the Store cache. Your installed apps, saved files, and purchases remain tied to your Microsoft account. You may need to sign in to the Store again afterward."),
 ("Why does Microsoft Store show error 0x80131500?",
  "Error 0x80131500 usually means the Store cannot validate its token or reach Microsoft servers because of a bad cache, wrong system time, proxy, or VPN. Reset the cache, sync the clock, disable the proxy or VPN, and run DISM and SFC if it persists."),
 ("Is it safe to delete the SoftwareDistribution Download folder?",
  "Yes, if you stop Windows Update, BITS, and InstallService first. Windows recreates the folder and redownloads what it needs, which clears corrupted partial updates and Store packages."),
 ("Can I install Store apps without opening the Microsoft Store?",
  "Yes. Use winget with the msstore source, for example winget install with the app ID, to install many Store catalog apps from the terminal even when the Store interface hangs."),
 ("Why do only Xbox or Game Pass games fail to download?",
  "Those titles rely on Gaming Services and the Xbox app. Remove and reinstall Gaming Services, make sure the target drive uses NTFS, and sign in to the Microsoft Store before the Xbox app.")]),

mk(794, 2, HOWTO, SIMNAN, S3,
"How to Fix a Slow Windows 11 Right-Click Menu and Restore the Classic Context Menu",
"Fix Slow Windows 11 Right-Click Menu & Restore Classic Menu",
"Windows 11 right-click menu slow or freezing? Remove broken shell extensions, fix Explorer lag and restore the full classic context menu with one registry command.",
"windows 11 right click slow, windows 11 context menu delay, restore classic context menu windows 11, show more options removal, shell extension cleanup, shexview, explorer.exe freezing right click, nvidia context menu slow",
"A slow Windows 11 right-click menu is almost always caused by third-party shell extensions that hook into File Explorer, not by weak hardware. This guide shows how to find the exact extension delaying the context menu with ShellExView and Autoruns, disable cloud, GPU, and archiver handlers, repair Explorer with SFC and DISM, and tune folder view settings that trigger lag. You will also learn the registry command that restores the classic full context menu and removes the extra Show more options click, plus how to undo it safely and make it permanent for every user profile.",
"If right-clicking a file or the desktop in Windows 11 takes several seconds, freezes Explorer, or forces the extra Show more options click, shell extensions and the new context menu design are to blame. The fix is to identify slow extensions with ShellExView or Autoruns, disable the offenders from graphics drivers, cloud clients, and archivers, repair Explorer with SFC and DISM, and optionally restore the classic menu with one registry key. Every step below includes exact commands, the rollback command, and a table of common culprits to speed up your diagnosis.",
["Windows 11", "Context Menu", "Shell Extensions", "File Explorer", "Registry", "Performance"],
"Four-stage Windows 11 right-click menu repair covering shell extension audit, Explorer repair, classic menu registry key and view tuning",
"WINDOWS 11 SHELL", "Fix Slow Right-Click &", "Restore Classic Menu",
"Find the shell extension that delays the menu, repair Explorer and bring back",
"the full classic right-click menu without the Show more options step.",
[card("Find the Culprit","Shell Extension Audit","Run ShellExView","Sort by third-party","Disable in small groups"),
 card("Repair Explorer","System & Folder Fixes","DISM RestoreHealth + SFC","Reset folder views","Restart explorer.exe"),
 card("Classic Menu","Registry Switch","Add one CLSID key","Restart Explorer","Undo with one delete")],
"Windows 11 Right-Click Lag and Classic Menu Pipeline",
"Audit extensions, repair Explorer, apply the classic menu key and confirm the result",
[step("1. Audit Extensions","ShellExView lists every","context menu handler","Slow Handler Found"),
 step("2. Disable & Test","Turn off third-party items","in halves, restart Explorer","Menu Opens Fast"),
 step("3. Repair Explorer","DISM, SFC and reset the","folder view templates","Clean System Files"),
 step("4. Classic Menu","Add CLSID key under HKCU","Restart explorer.exe","Full Menu Restored")],
"Right-click lag is a third-party shell extension problem far more often than a hardware one.",
f"""<p class="lead">A slow <strong>Windows 11 right-click menu</strong> that hangs for seconds, flashes, or makes you click <strong>Show more options</strong> is usually caused by third-party shell extensions loaded into File Explorer, such as graphics driver menus, cloud sync clients, archive tools, and antivirus handlers. This guide shows how to find the exact handler delaying the context menu with ShellExView and Autoruns, disable it safely, repair Explorer with DISM and SFC, and use a single registry command to restore the full classic context menu in Windows 11. Each change includes a rollback so you can test confidently and keep your system stable.</p>

<h2>Why the Windows 11 Context Menu Feels Slow</h2>
<p>When you right-click, Explorer asks every registered <em>context menu handler</em> to add its items before it draws the menu. Each handler is a DLL that runs inside Explorer itself. If one of them is waiting on a network share, a cloud sync status, or a stalled graphics driver call, the whole menu waits. Windows 11 added a new, simplified menu, and anything that has not been updated for it is pushed behind <strong>Show more options</strong>, which loads the legacy handlers on demand and creates the second delay.</p>
<p>That architecture explains three common symptoms: the menu appears instantly on the desktop but lags in folders with many files, the first right-click after boot freezes while later ones are quick, and the menu only lags on certain file types. Each pattern points to a different handler, so test in a few places before you start disabling things.</p>
<table>
  <thead><tr><th>Common culprit</th><th>Typical symptom</th><th>Safe action</th></tr></thead>
  <tbody>
    <tr><td>NVIDIA / AMD / Intel graphics menu</td><td>Desktop right-click lags several seconds</td><td>Disable the control panel desktop context entry</td></tr>
    <tr><td>OneDrive, Dropbox, Google Drive overlays</td><td>Freeze in synced folders</td><td>Pause sync or limit offline files</td></tr>
    <tr><td>7-Zip, WinRAR, PeaZip</td><td>Lag on archives and large folders</td><td>Turn off cascaded integration</td></tr>
    <tr><td>Antivirus scan on right-click</td><td>Delay on any file</td><td>Disable shell integration in the AV settings</td></tr>
    <tr><td>Old Notepad++, Git, TortoiseSVN handlers</td><td>Menu appears only after Show more options</td><td>Update or remove stale handlers</td></tr>
  </tbody>
</table>

<h2>Step 1: Find the Slow Extension With ShellExView</h2>
<p>Download <strong>ShellExView</strong> from NirSoft and run it as administrator. Click the <em>Type</em> column to group by <strong>Context Menu</strong>, then sort by <em>Company</em> to push Microsoft entries out of the way. Entries highlighted in pink are third-party. Work in halves: select the first half of the non-Microsoft context menu handlers, press <code>F7</code> to disable them, then restart Explorer from Task Manager (<strong>Windows Explorer &rarr; Restart</strong>). If the menu is now fast, the culprit is in that half; re-enable items one at a time until the lag returns.</p>
<p>For a deeper audit, use <strong>Sysinternals Autoruns</strong>, open the <strong>Explorer</strong> tab, and uncheck suspicious entries instead of deleting them. Autoruns shows publisher, signature status, and file path, which helps you spot leftovers from software you uninstalled long ago. Our overview of <a href="@apps:best-free-windows-startup-service-inspector">free Windows startup and service inspector apps</a> compares Autoruns with several alternatives.</p>

<div class="callout"><strong>Safe practice:</strong> disable, restart Explorer, test, and only then uninstall. Never delete DLLs from <code>System32</code> manually. If Explorer becomes unstable, re-enable the last item you disabled in ShellExView and restart it again.</div>

<h2>Step 2: Disable Specific Offenders at the Source</h2>
<p>Disabling an extension in a utility works, but fixing it in the owning application survives updates. Use these targeted changes:</p>
<ul>
  <li><strong>NVIDIA:</strong> open the NVIDIA Control Panel, choose <strong>Desktop</strong> in the menu bar, and uncheck <em>Add Desktop Context Menu</em>. For Intel and AMD, disable the equivalent entry in the Graphics Command Center or Adrenalin settings.</li>
  <li><strong>7-Zip:</strong> open <code>7-Zip File Manager</code>, go to <strong>Tools &rarr; Options &rarr; 7-Zip</strong>, and untick <em>Cascaded context menu</em> and rarely used items such as the CRC SHA submenu.</li>
  <li><strong>OneDrive and cloud drives:</strong> pause sync, or use <strong>Settings &rarr; Sync and backup</strong> to reduce folders actively tracked, because overlay icon handlers query status per file.</li>
  <li><strong>Antivirus:</strong> look for <em>Scan with...</em> shell integration and disable it. Microsoft Defender's <em>Scan with Microsoft Defender</em> entry rarely causes delay.</li>
  <li><strong>Windows 10-era tools:</strong> update Git for Windows, TortoiseGit, and editors. Newer builds register the Windows 11 compact menu natively.</li>
</ul>

{fig(S3, "Windows 11 right-click menu repair pipeline from shell extension audit to Explorer repair and classic menu registry key", "Audit, disable, repair, then restore the classic menu if you prefer it.")}

<h2>Step 3: Repair Explorer and System Files</h2>
<p>If the menu is slow even with all third-party handlers disabled, check for damage to Explorer or Windows components. Open Terminal as administrator:</p>
<pre><code>DISM /Online /Cleanup-Image /RestoreHealth
sfc /scannow
Get-AppxPackage -AllUsers Microsoft.Windows.ShellExperienceHost | ForEach-Object {{ Add-AppxPackage -DisableDevelopmentMode -Register "$($_.InstallLocation)\\AppXManifest.xml" }}
taskkill /f /im explorer.exe &amp; start explorer.exe</code></pre>
<p>Folders with thousands of items or <em>Pictures</em> and <em>Videos</em> templates can make the menu stutter because Explorer builds thumbnails and metadata on right-click. Right-click the folder, choose <strong>Properties &rarr; Customize</strong>, and set <em>Optimize this folder for</em> to <strong>General items</strong>. Also open <strong>File Explorer &rarr; View &rarr; Show &rarr; Options &rarr; View</strong> and tick <em>Always show icons, never thumbnails</em> on slow hard drives or network shares. Full-drive problems can also cause stalls, so if the system disk is at 100 percent usage, read our guide to <a href="@how-to:how-to-fix-windows-11-100-percent-disk-usage">fixing 100 percent disk usage on NVMe and SATA</a>.</p>

<h2>Step 4: Restore the Classic Full Context Menu</h2>
<p>Once the slow handlers are gone, you can remove the extra click by restoring the old-style menu. The change is per user and lives in <code>HKEY_CURRENT_USER</code>, so it does not touch system files. Run this in a normal (non-admin) Command Prompt or PowerShell:</p>
<pre><code>reg add "HKCU\\Software\\Classes\\CLSID\\{{86ca1aa0-34aa-4e8b-a509-50c905bae2a2}}\\InprocServer32" /f /ve
taskkill /f /im explorer.exe &amp; start explorer.exe</code></pre>
<p>Right-click anything and the full menu now appears immediately, with no <em>Show more options</em> entry. To undo it at any time, delete the key and restart Explorer:</p>
<pre><code>reg delete "HKCU\\Software\\Classes\\CLSID\\{{86ca1aa0-34aa-4e8b-a509-50c905bae2a2}}" /f
taskkill /f /im explorer.exe &amp; start explorer.exe</code></pre>
<p>You can also hold <code>Shift</code> while right-clicking, or press <code>Shift + F10</code> after selecting a file, to open the classic menu one time without changing the registry. A Windows feature update may occasionally reset the key, so keep the two commands saved in a text file. Because this is a user-level change, apply it for every account that wants it, and confirm the registry path with <code>reg query</code> if the new menu returns.</p>

<h2>Step 5: Tame the New Menu Without Going Fully Classic</h2>
<p>If you like the compact Windows 11 design, keep it and trim its content instead. Right-click in Explorer and use the icons at the top for Cut, Copy, Rename, and Delete. Items you rarely need, such as <em>Share</em>, <em>Send to</em> extras, and <em>Edit with Clipchamp</em>, can be hidden by removing their registered handlers in Autoruns, or by uninstalling the app that adds them. Pin custom actions you often use to the Windows Terminal or PowerToys instead of polluting the menu, which also keeps right-click fast.</p>
<ol>
  <li>Open <strong>Settings &rarr; Apps &rarr; Installed apps</strong> and remove tools you no longer use, since each can leave a handler behind.</li>
  <li>Use <strong>Settings &rarr; Personalization &rarr; Start &rarr; Folders</strong> only for Start items, not menus; the context menu is controlled by handlers, not these toggles.</li>
  <li>Test in a clean boot via <code>msconfig</code> (hide Microsoft services, disable all others) to prove whether a background service, not a handler, is responsible.</li>
</ol>

<h2>Step 6: Check for Network Shares, Libraries, and Disk Issues</h2>
<p>A menu that lags only in specific folders often involves slow storage. Right-clicking a mapped network drive that is offline makes Explorer wait for a timeout. Disconnect dead drives with <code>net use * /delete</code>, remove unused <em>Quick access</em> pins, and clear the Explorer history under <strong>Folder Options &rarr; General &rarr; Clear</strong>. For external USB drives that spin down or disconnect, review <a href="@how-to:how-to-fix-windows-11-external-hard-drive-keeps-disconnecting">fixing external drives that keep disconnecting</a>, because a sleeping device freezes the menu while Windows wakes it.</p>
<p>Finally, check that the Explorer process is not being injected by overlay software. Overlay icon handlers for cloud services are limited to 15 slots, and exceeding that can make icons and menus behave erratically. In the registry, look under <code>HKLM\\SOFTWARE\\Microsoft\\Windows\\CurrentVersion\\Explorer\\ShellIconOverlayIdentifiers</code> and remove entries from uninstalled products, or use Autoruns to disable them.</p>

<h2>Quick Troubleshooting Table</h2>
<table>
  <thead><tr><th>Observation</th><th>Probable cause</th><th>Action</th></tr></thead>
  <tbody>
    <tr><td>Lag only on the desktop</td><td>Graphics driver menu entries</td><td>Disable in the GPU control panel</td></tr>
    <tr><td>Lag in synced folders</td><td>Cloud overlay or status queries</td><td>Pause sync, reduce tracked folders</td></tr>
    <tr><td>Lag only after Show more options</td><td>Legacy handlers</td><td>Update or remove old tools</td></tr>
    <tr><td>Explorer crashes on right-click</td><td>Faulty extension DLL</td><td>Check Reliability Monitor, disable in ShellExView</td></tr>
    <tr><td>Everything lags system-wide</td><td>Disk, RAM, or malware</td><td>Check disk usage and run a Defender offline scan</td></tr>
  </tbody>
</table>
<p>If Explorer repeatedly crashes, open <strong>Reliability Monitor</strong> (search for it in Start) and look at the faulting module in the <em>Windows Explorer stopped working</em> entries. The DLL name in that report points straight at the offending extension, which you can then remove using the steps above.</p>
""",
[("Why is the Windows 11 right-click menu so slow?",
  "Most often a third-party shell extension, such as a graphics driver entry, cloud sync overlay, archiver, or antivirus handler, delays the menu because Explorer waits for every handler to respond. Auditing handlers with ShellExView or Autoruns finds the one responsible."),
 ("How do I get the old right-click menu back in Windows 11?",
  "Run reg add with the CLSID 86ca1aa0-34aa-4e8b-a509-50c905bae2a2 under HKCU\\Software\\Classes\\CLSID and an InprocServer32 default value, then restart Explorer. Deleting that key restores the new menu."),
 ("Is the classic context menu registry tweak safe?",
  "Yes. It only creates a key under the current user hive and does not change system files. You can undo it by deleting the key and restarting Explorer, but keep a note of the commands in case a feature update resets it."),
 ("Can I open the full menu without changing the registry?",
  "Yes. Hold Shift while right-clicking or press Shift + F10 on a selected item to show the legacy menu once, or click Show more options at the bottom of the compact menu."),
 ("Does disabling shell extensions break my programs?",
  "No. Disabling context menu handlers removes only the menu entries, not the applications. You can re-enable any handler in ShellExView or Autoruns and restart Explorer to restore it."),
 ("What if the menu is still slow after removing extensions?",
  "Run DISM RestoreHealth and SFC, check disk usage and network drives, and test in a clean boot. If the lag persists system-wide, scan for malware and check storage health, because a failing drive slows every Explorer action.")]),

mk(795, 3, HOWTO, ADITYA, S4,
"How to Stop BitLocker Asking for the Recovery Key at Every Boot After a BIOS Update",
"Stop BitLocker Recovery Key Prompt Every Boot After BIOS Update",
"BitLocker asking for the recovery key after a BIOS or Windows update? Find your key, suspend protection, reseal the TPM and stop the prompt on every boot.",
"bitlocker recovery key every boot, bitlocker asks recovery key after bios update, find bitlocker recovery key microsoft account, suspend bitlocker bios update, manage-bde protectors, tpm pcr bitlocker, secure boot bitlocker recovery",
"BitLocker asking for the 48-digit recovery key on every boot after a BIOS update, Secure Boot change, or Windows feature update means the TPM measurements no longer match what BitLocker sealed against. This guide shows where to find your recovery key in a Microsoft account, Entra ID, or printed backup, how to unlock the drive, and how to suspend and resume protection correctly. You will learn the manage-bde commands to rebuild TPM protectors, which PCR registers cause the prompt, how to stop the loop after BIOS changes, and how to prevent it before the next firmware update.",
"If BitLocker demands your recovery key every time the PC starts, the TPM sees a different boot state than the one BitLocker trusted. A BIOS or firmware update, Secure Boot or boot order change, new hardware, or a Windows feature update can trigger it. First find the key, unlock the drive, then suspend and resume BitLocker or rebuild the TPM protector with manage-bde so the new measurements are trusted. This guide gives the exact commands, a table of triggers, and a safe procedure for the next BIOS update.",
["BitLocker", "TPM", "BIOS Update", "Windows 11", "Recovery Key", "Secure Boot"],
"Four-stage BitLocker recovery loop fix covering key retrieval, unlock, TPM protector rebuild and safe BIOS update suspension",
"BITLOCKER RECOVERY", "Stop the Recovery Key", "Prompt on Every Boot",
"Find your key, unlock the drive and reseal BitLocker to the new TPM state",
"so a BIOS update no longer locks you out at every startup.",
[card("Find the Key","Where It Is Stored","Microsoft account page","Entra ID or work portal","Printed or USB backup"),
 card("Unlock & Reseal","Suspend and Resume","manage-bde -protectors","Delete old TPM protector","Add fresh TPM protector"),
 card("Prevent Repeats","Before BIOS Updates","Suspend for 1 reboot","Keep Secure Boot stable","Save key in two places")],
"BitLocker Recovery Prompt Fix Pipeline",
"Recover access, rebuild the TPM binding and make future firmware updates safe",
[step("1. Get the Key","Microsoft account or Entra","48-digit recovery password","Drive Unlocked"),
 step("2. Check State","manage-bde -status and","-protectors -get C:","Know the Protectors"),
 step("3. Rebuild TPM","Disable then enable the","TPM protector for C:","New PCR Baseline"),
 step("4. Prevent Repeat","Suspend before firmware","updates, store keys safely","No More Prompts")],
"BitLocker is not broken - it no longer trusts the boot state until you reseal it.",
f"""<p class="lead">When <strong>BitLocker asks for the recovery key on every boot</strong> after a <strong>BIOS update</strong>, Secure Boot change, new hardware, or a Windows feature update, the TPM is reporting a different boot state than the one BitLocker sealed the volume against. Your data is safe, but you must first retrieve the 48-digit key, unlock the drive, and then rebuild the TPM protector with <code>manage-bde</code> so the new measurements become trusted. This guide covers where to find the key, how to stop the loop, which settings trigger the prompt, and how to suspend protection safely before future firmware updates.</p>

<h2>Why BitLocker Suddenly Wants the Recovery Key</h2>
<p>BitLocker does not store its encryption key in plain form. With a TPM protector, the key is sealed so that the TPM only releases it when the boot chain measurements, stored in Platform Configuration Registers (PCRs), match the values recorded when BitLocker was enabled. A BIOS update changes the firmware measurements, so PCR 0 and 7 no longer match and the TPM refuses to release the key. BitLocker then falls back to the recovery key. This is a feature that protects against tampering, not a bug, but it feels like one when it happens on every start.</p>
<p>The loop happens when the new measurement is never accepted. If you keep entering the recovery key, Windows unlocks the drive for that session but never re-seals the TPM protector to the new state, so the next boot asks again. The solution is to explicitly reseal. Understanding which event changed your PCR values tells you how to avoid repeating it.</p>
<table>
  <thead><tr><th>Trigger</th><th>PCR affected</th><th>Prevention</th></tr></thead>
  <tbody>
    <tr><td>BIOS / UEFI firmware update</td><td>PCR 0 (firmware), 7 (Secure Boot state)</td><td>Suspend BitLocker before updating</td></tr>
    <tr><td>Secure Boot toggled or keys changed</td><td>PCR 7</td><td>Suspend before changing settings</td></tr>
    <tr><td>Boot order or legacy/CSM change</td><td>PCR 4, 7</td><td>Leave UEFI mode and order stable</td></tr>
    <tr><td>Dock, eGPU, or hardware change</td><td>PCR 2, 11</td><td>Add hardware after reseal</td></tr>
    <tr><td>Windows feature or boot manager update</td><td>PCR 11</td><td>Normally auto-suspended by Windows</td></tr>
  </tbody>
</table>

<h2>Step 1: Find Your BitLocker Recovery Key</h2>
<p>You need the key before anything else. Check these locations in this order:</p>
<ol>
  <li><strong>Microsoft account:</strong> on another device, open the recovery keys page for your Microsoft account at <code>account.microsoft.com/devices/recoverykey</code> and sign in. Match the <em>Key ID</em> shown on the blue recovery screen with the ID listed online.</li>
  <li><strong>Work or school account:</strong> if the PC is managed, sign in at the organization's My Account portal or ask IT. Entra ID (Azure AD) stores keys for joined devices.</li>
  <li><strong>Printed or saved copy:</strong> check a printout, a text file on a USB drive, or a password manager entry created when BitLocker was first enabled.</li>
  <li><strong>Active Directory:</strong> domain administrators can read it from the computer object.</li>
</ol>
<p>On the blue screen, type the 48 digits in groups of six and press Enter. If you cannot find the key, you cannot decrypt the volume, so do not reset or reinstall Windows before exhausting every location, because those actions destroy the data permanently. If a Microsoft account sign-in itself is the problem, our guide on <a href="@how-to:how-to-protect-aadhaar-pan-bank-accounts-kyc-fraud">protecting accounts and recovery options</a> covers securing the recovery email and phone first.</p>

<h2>Step 2: Inspect the Current BitLocker State</h2>
<p>After Windows starts, open Terminal as administrator and look at what BitLocker believes about the drive:</p>
<pre><code>manage-bde -status C:
manage-bde -protectors -get C:
Get-Tpm
Confirm-SecureBootUEFI</code></pre>
<p>In the protectors output you should see a <strong>TPM</strong> protector and a <strong>Numerical Password</strong> (the recovery key). If <code>Confirm-SecureBootUEFI</code> returns <em>False</em> or throws an error, Secure Boot is off or the machine is in legacy mode, which changed PCR 7 relative to when BitLocker was enabled. If <code>Get-Tpm</code> shows <em>TpmReady : False</em>, open <code>tpm.msc</code> and read the status message; a TPM that was cleared in the BIOS invalidates the sealed key.</p>

{fig(S4, "BitLocker recovery prompt fix pipeline from key retrieval to TPM protector rebuild and safe BIOS update suspension", "Get the key, check protectors, reseal the TPM and plan future updates.")}

<h2>Step 3: Suspend and Resume to Reseal the TPM</h2>
<p>The simplest fix is to suspend protection and resume it after a reboot. Suspension keeps the drive encrypted but temporarily stores the key in clear form so the next boot is accepted without measurement checks. When you resume, BitLocker reseals against the new boot state:</p>
<pre><code>manage-bde -protectors -disable C: -RebootCount 1
shutdown /r /t 0
# After the next normal boot
manage-bde -protectors -enable C:
manage-bde -status C:</code></pre>
<p>If the prompt returns, the TPM protector is stale. Rebuild it by removing and re-adding the TPM protector, which seals the key to the current measurements:</p>
<pre><code>manage-bde -protectors -get C: -Type TPM
manage-bde -protectors -delete C: -Type TPM
manage-bde -protectors -add C: -TPM
manage-bde -protectors -get C:</code></pre>
<div class="callout"><strong>Important:</strong> before deleting anything, make sure a Numerical Password protector exists and that you have a copy of the key. Run <code>manage-bde -protectors -add C: -RecoveryPassword</code> to create a new one and back it up to your Microsoft account, a USB drive, and a password manager.</div>

<h2>Step 4: Fix the Cases That Suspend and Reseal Cannot</h2>
<ul>
  <li><strong>Secure Boot disabled or custom keys:</strong> enable Secure Boot in the BIOS and restore default keys, then suspend and resume once more. If you need help enabling it, see our guide to <a href="@how-to:how-to-enable-secure-boot-tpm-2-windows-11">enabling Secure Boot and TPM 2.0 for Windows 11</a>.</li>
  <li><strong>TPM cleared in BIOS:</strong> the sealed key was destroyed, so enter the recovery key, then rebuild protectors as above.</li>
  <li><strong>fTPM firmware bugs (AMD and Intel PTT):</strong> some firmware versions generate unstable measurements. Update to the newest BIOS and try again, or switch to a TPM PIN protector for stability.</li>
  <li><strong>Group Policy forcing different PCRs:</strong> check <em>Configure TPM platform validation profile</em> in <code>gpedit.msc</code> under <strong>Computer Configuration &rarr; Administrative Templates &rarr; Windows Components &rarr; BitLocker Drive Encryption &rarr; Operating System Drives</strong>. Leave it <em>Not configured</em> unless you manage it deliberately.</li>
  <li><strong>Dual boot with Linux:</strong> changing the bootloader changes the measurements. Suspend BitLocker before running GRUB repair, and read our guide to <a href="@how-to:how-to-dual-boot-ubuntu-linux-with-windows-11-bitlocker">dual booting Ubuntu with Windows 11 and BitLocker</a>.</li>
</ul>

<h2>Step 5: Safe Procedure for Future BIOS and Firmware Updates</h2>
<p>Follow this checklist every time you flash firmware, change Secure Boot, or add a boot-affecting device so the prompt never returns:</p>
<ol>
  <li>Confirm your recovery key is stored in at least two places and that the Key ID matches the one in your account.</li>
  <li>Run <code>manage-bde -protectors -disable C: -RebootCount 2</code> to suspend protection for two reboots.</li>
  <li>Apply the BIOS or firmware update and let the machine restart fully, including any extra update reboots.</li>
  <li>Boot into Windows, then run <code>manage-bde -protectors -enable C:</code> and confirm <em>Protection On</em> in <code>manage-bde -status C:</code>.</li>
  <li>Store a fresh copy of the key if the protector was rebuilt, and record the date.</li>
</ol>
<p>On laptops, vendor tools such as Lenovo Vantage, Dell Command Update, and HP Support Assistant often suspend BitLocker automatically, but do not rely on that. Verify manually.</p>

<h2>Understanding Device Encryption vs BitLocker</h2>
<p>Many Windows 11 Home and Pro laptops use <strong>Device Encryption</strong>, a simplified BitLocker variant that turns on silently when you sign in with a Microsoft account. It backs up the key to that account automatically, which is why retrieving it online usually works. You can check which mode you use in <strong>Settings &rarr; Privacy &amp; security &rarr; Device encryption</strong> or <strong>Control Panel &rarr; BitLocker Drive Encryption</strong>. If you do not need encryption, you can turn it off, but doing so lowers protection if the device is lost, so only disable it on a machine that holds no sensitive data. Pair encryption with a strong backup routine as described in our <a href="@how-to:how-to-follow-3-2-1-encrypted-backup-strategy-for-family">3-2-1 encrypted backup strategy</a> so a lost key does not mean lost files.</p>

<h2>Step 6: Check Hardware and Firmware Stability</h2>
<p>If the prompt appears at random, without a BIOS change, look for unstable firmware or hardware. A dying CMOS battery resets BIOS settings and changes measurements on every cold start. Replace the coin cell if the clock or BIOS settings reset repeatedly. Power loss during POST, a flaky dock, or a changing USB boot device can also vary PCR values. Remove external drives and docks as a test, and keep a fixed boot order with the Windows Boot Manager first. For the underlying architecture of measured boot and attestation, our explainer on <a href="@tech:tpm-2-0-measured-boot-pcr-registers-bitlocker">TPM 2.0 measured boot and PCR registers</a> goes deeper.</p>
<p>When everything is stable, verify the result by restarting twice. A normal start without the blue recovery screen, and <code>manage-bde -status C:</code> showing <em>Protection On</em> with a TPM protector, confirms the fix is complete. Keep the recovery key somewhere you can reach even if your main device is unavailable, such as a password manager on your phone.</p>
""",
[("Why does BitLocker ask for the recovery key after a BIOS update?",
  "A BIOS update changes the firmware measurements recorded in the TPM PCR registers. BitLocker sealed your key against the old values, so the TPM refuses to release it and BitLocker asks for the 48-digit recovery key as a safety measure."),
 ("Where can I find my BitLocker recovery key?",
  "Check your Microsoft account recovery keys page, your work or school Entra ID portal, a printout or USB file saved earlier, or Active Directory for domain devices. Match the Key ID on the blue screen with the ID listed online."),
 ("How do I stop the BitLocker recovery prompt on every boot?",
  "After unlocking, run manage-bde -protectors -disable C: -RebootCount 1, reboot, then run manage-bde -protectors -enable C:. If it persists, delete the TPM protector and add a fresh one with manage-bde -protectors -add C: -TPM."),
 ("Is it safe to suspend BitLocker?",
  "Yes, for a short time. Suspension keeps the drive encrypted but allows the next boot without TPM validation. Resume protection right after the update so the drive is sealed to the new boot state."),
 ("Can I recover data if I lose the BitLocker recovery key?",
  "No. Without the key or a working TPM protector the volume cannot be decrypted. Never reset or reinstall Windows until you have searched every account, printout, and backup for the key."),
 ("How can I avoid this before the next firmware update?",
  "Back up the key in two places, suspend BitLocker for two reboots before flashing the BIOS, resume protection afterward, and confirm with manage-bde -status that protection is on.")]),

mk(796, 4, HOWTO, DEEPAK, S5,
"How to Fix Google Play Store Download Pending, Stuck or Failing on Android",
"Fix Google Play Store Download Pending or Stuck on Android",
"Play Store apps stuck on Download pending or Waiting for Wi-Fi? Clear cache, fix storage and queue limits, free space and resolve DF-DFERH-01 and error 495.",
"play store download pending, google play store stuck on downloading, play store waiting for wi-fi, df-dferh-01 error, play store error 495, clear play store cache android, google play services reset, play store queue stuck",
"When the Google Play Store shows Download pending, Waiting for Wi-Fi, or fails with errors like DF-DFERH-01 and 495, the cause is usually a stuck download queue, corrupted Play Store or Play Services cache, wrong date and time, low storage, or network settings. This guide gives the exact order to fix it on any Android phone: cancel the queue, clear cache and data, check Download Manager, fix storage and background restrictions, remove and re-add your Google account, and check DNS, VPN, and Private DNS. You will also learn quick workarounds, including manual updates and installing from a computer.",
"Download pending in the Play Store usually means another download is blocking the queue, or Play Store, Play Services, or Download Manager has stale data. Start by clearing the queue and cache, then check storage, date and time, network type, battery restrictions, and Private DNS. If errors like DF-DFERH-01 or 495 appear, reset the Google account sync. This guide walks through each fix with exact menu paths and a table that maps error codes to the right solution, so you can get apps updating again without a factory reset.",
["Android", "Google Play Store", "Download Pending", "DF-DFERH-01", "Play Services", "Troubleshooting"],
"Four-stage Android Play Store download pending repair covering queue reset, cache clearing, storage and network checks and account re-sync",
"PLAY STORE FIX", "Fix Download Pending &", "Stuck Play Store Updates",
"Cancel the stuck queue, clear Play Store and Services caches, free storage",
"and fix date, network and account sync on any Android phone.",
[card("Clear the Queue","Cancel and Retry","Stop the first download","Clear Play Store cache","Force stop and reopen"),
 card("Fix Core Apps","Play Services","Clear Services cache","Reset Download Manager","Sync date and time"),
 card("Network & Account","Final Checks","Disable VPN, Private DNS","Free 2 GB storage","Re-add Google account")],
"Android Play Store Download Pending Repair Pipeline",
"Unblock the queue, refresh the core Google apps, then verify storage, network and account",
[step("1. Clear the Queue","Cancel the first stuck app","Clear Play Store cache","Queue Unblocked"),
 step("2. Reset Core Apps","Play Services and Download","Manager cache and data","Fresh Download Stack"),
 step("3. Check Basics","Storage, date, time, data","saver and Private DNS","Clean Environment"),
 step("4. Re-sync Account","Remove and add Google","account, restart phone","Downloads Start")],
"Pending is a queue and cache problem more often than a connection problem.",
f"""<p class="lead">If the <strong>Google Play Store</strong> says <strong>Download pending</strong>, <strong>Waiting for Wi-Fi</strong>, or stops with errors such as <strong>DF-DFERH-01</strong> or <strong>495</strong>, your internet is rarely the root cause. The usual culprits are a stuck download queue, corrupted Play Store, Google Play Services, or Download Manager data, a wrong date or time, low storage, or a restrictive network setting such as Private DNS or a VPN. This guide walks through the exact fixes in order on any Android phone, from clearing the queue to re-adding your Google account, so apps download and update normally again.</p>

<h2>What Download Pending Really Means</h2>
<p>The Play Store processes downloads one after another. If the first item in the queue is stuck, every other app shows <em>Download pending</em> behind it, even if your connection is fast. The queue is managed by the Play Store together with <strong>Google Play Services</strong> and the system <strong>Download Manager</strong>, so a fault in any one of the three produces the same symptom. Knowing that lets you target the fix instead of randomly reinstalling apps.</p>
<table>
  <thead><tr><th>Message or code</th><th>Meaning</th><th>Start here</th></tr></thead>
  <tbody>
    <tr><td>Download pending</td><td>Queue blocked by a stuck item</td><td>Steps 1 and 2</td></tr>
    <tr><td>Waiting for Wi-Fi</td><td>Setting limits downloads to Wi-Fi only</td><td>Step 3</td></tr>
    <tr><td>DF-DFERH-01</td><td>Play Store server data or cache issue</td><td>Steps 2 and 6</td></tr>
    <tr><td>Error 495 / RH-01</td><td>Cache, DNS, or proxy problem</td><td>Steps 2 and 5</td></tr>
    <tr><td>Error 910 or 920</td><td>Account or cache problem</td><td>Step 6</td></tr>
    <tr><td>Insufficient storage</td><td>Not enough free space to unpack</td><td>Step 4</td></tr>
  </tbody>
</table>

<h2>Step 1: Clear the Queue and Restart the Play Store</h2>
<p>Open the Play Store, tap your profile picture, then <strong>Manage apps &amp; device &rarr; Manage</strong>, and look at the <em>Updating</em> and <em>Pending</em> items. Tap the small <strong>X</strong> next to the first pending app to cancel it, then retry a single small app first. If that works, the original app is corrupted and can be retried later after clearing its data.</p>
<p>If nothing moves, force-stop the Store: long-press its icon, choose <strong>App info &rarr; Force stop</strong>, then open <strong>Storage &amp; cache &rarr; Clear cache</strong>. Restart the phone once afterward. Many phones also hold hidden queued items from background updates, so toggle <strong>Settings &rarr; Network preferences &rarr; Auto-update apps</strong> to <em>Don't auto-update apps</em> temporarily while you troubleshoot to stop competing downloads.</p>

<h2>Step 2: Clear Play Store, Play Services, and Download Manager Data</h2>
<p>Corrupted cache is the most common cause of both pending downloads and DF-DFERH-01. On most Android 12 to 15 phones the path is <strong>Settings &rarr; Apps &rarr; See all apps</strong>. Do the following, restarting the phone at the end:</p>
<ol>
  <li><strong>Google Play Store:</strong> <em>Storage &amp; cache</em> &rarr; <strong>Clear cache</strong>, then <strong>Clear storage</strong> (or Manage space). This signs out of nothing important and only resets Store data.</li>
  <li><strong>Google Play services:</strong> <em>Storage &amp; cache</em> &rarr; <strong>Clear cache</strong>. Avoid clearing all data unless needed, because it resets app permissions for Google features; if you do, expect a short re-sync.</li>
  <li><strong>Download Manager:</strong> tap the three-dot menu, enable <em>Show system apps</em>, find <strong>Download Manager</strong> (or <em>Downloads</em>), then clear cache and storage.</li>
  <li><strong>Google Services Framework:</strong> clear cache if the problem persists, then restart. This rebuilds the device registration with Google.</li>
</ol>
<div class="callout"><strong>Note:</strong> the exact labels differ between Samsung One UI, Pixel, Xiaomi HyperOS, and OnePlus OxygenOS, but all use the same <em>App info &rarr; Storage</em> structure. If you cannot find an app, use the search box at the top of the app list.</div>

{fig(S5, "Android Play Store download pending repair pipeline from queue clearing to core app reset, basic checks and account re-sync", "Unblock the queue, refresh the core apps, then confirm storage, network and account.")}

<h2>Step 3: Fix Network Preferences and Data Saver</h2>
<p>If the message says <em>Waiting for Wi-Fi</em>, the Store is restricted to unmetered networks. Open the Play Store, tap your profile, choose <strong>Settings &rarr; Network preferences &rarr; App download preference</strong>, and select <strong>Over any network</strong> or <strong>Ask me every time</strong>. Also check <strong>Settings &rarr; Network &amp; internet &rarr; Data Saver</strong> and make sure the Play Store and Play Services are allowed under <em>Unrestricted data</em>.</p>
<p>Next check date and time: open <strong>Settings &rarr; System &rarr; Date &amp; time</strong> and enable <em>Set time automatically</em> and <em>Set time zone automatically</em>. A clock that is off by even a few minutes breaks the secure connection used by Google servers. Then switch networks to test: toggle Airplane mode, move from Wi-Fi to mobile data, or restart the router. If the router is the problem, you may also find our guide on <a href="@how-to:how-to-fix-android-mobile-data-not-working-5g-connected">fixing Android mobile data that shows connected but does not work</a> useful.</p>

<h2>Step 4: Free Up Storage and Check Install Location</h2>
<p>An install needs free space for the download and the unpacked app, often two to three times the displayed size. Open <strong>Settings &rarr; Storage</strong> and aim for at least 2 to 3 GB free. Use <strong>Files by Google</strong> or the built-in cleaner to delete junk, and offload unused apps. If you store media on a memory card, see our guide on <a href="@how-to:how-to-move-photos-videos-to-sd-card-safely-android">moving photos and videos to an SD card safely</a>, which frees internal space without losing files. Remember that an unreliable or failing card can also cause errors, so eject it temporarily as a test if downloads keep failing near the end.</p>

<h2>Step 5: Check VPN, Private DNS, and Proxy</h2>
<p>Network layers that rewrite DNS or traffic often break Play Store connections. Turn off any VPN, ad-blocking DNS app, or firewall app and retest. Then open <strong>Settings &rarr; Network &amp; internet &rarr; Private DNS</strong> and set it to <strong>Off</strong> or <strong>Automatic</strong>. If you use a custom hostname, make sure it is spelled correctly, since a typo blocks all resolution and results in a spinning Store. Check <strong>Wi-Fi &rarr; your network &rarr; Proxy</strong> and set it to <em>None</em>. If you rely on filtered DNS at home, review our guide to <a href="@how-to:how-to-install-custom-dns-adblocker-on-android-tv-chromecast">custom DNS ad blocking on Android TV and Chromecast</a> to confirm the filter list is not blocking Google domains used by the Store.</p>

<h2>Step 6: Remove and Re-Add Your Google Account</h2>
<p>If errors like DF-DFERH-01, 910, or 920 persist, refresh the account link. Make sure you know your password and have a backup of the 2-step verification method before you start. Then open <strong>Settings &rarr; Passwords &amp; accounts</strong> (or <em>Accounts</em>), select your Google account, choose <strong>Remove account</strong>, restart the phone, and add the account again with <strong>Add account &rarr; Google</strong>. This rebuilds the authentication token and often clears persistent errors. If you use an authenticator app for 2-step codes, keep it handy; our walkthrough on <a href="@how-to:how-to-transfer-authenticator-2fa-codes-safely-to-new-android">moving authenticator codes safely to a new phone</a> explains how to avoid being locked out.</p>

<h2>Step 7: Update or Reinstall the Play Store and Services</h2>
<ul>
  <li><strong>Update the Store:</strong> open the Play Store, tap your profile, choose <strong>Settings &rarr; About &rarr; Update Play Store</strong>, and let it install.</li>
  <li><strong>Remove Store updates:</strong> in <em>App info</em> for the Google Play Store, tap the three-dot menu and choose <strong>Uninstall updates</strong>, then reopen and let it update again.</li>
  <li><strong>Update Play services:</strong> search for <em>Google Play services</em> in the Play Store or check <strong>Settings &rarr; Security &amp; privacy &rarr; System &amp; updates &rarr; Google Play system update</strong>.</li>
  <li><strong>Check Play Protect:</strong> in the Store settings open <strong>Play Protect</strong> and confirm scanning is not stuck.</li>
</ul>

<h2>Step 8: Workarounds While You Fix the Root Cause</h2>
<p>You do not have to wait. Open <code>play.google.com</code> on a computer, sign in with the same Google account, and install the app remotely; the phone receives the request on its own. For apps with an open-source build, check alternative app stores covered in our guide to <a href="@apps:best-android-app-store-alternatives-f-droid-aurora">Android app store alternatives</a>. Developers and advanced users can also install over ADB:</p>
<pre><code>adb devices
adb install -r app-name.apk
adb shell pm clear com.android.vending
adb shell pm clear com.google.android.gms</code></pre>
<p>Only install APK files from the developer's official site or a trusted store, and verify the signature or checksum before installing. Avoid random APK mirror sites, which are a common malware route.</p>

<h2>When a Factory Reset Is Not Needed</h2>
<p>Almost all pending and error cases resolve with Steps 1 through 6. A factory reset should be the final option, only after a full backup, and only if multiple apps on the phone also show errors with a fresh Google account. Before that, boot into Safe Mode by holding the power button, long-pressing <em>Power off</em>, and tapping <strong>OK</strong> to see whether a third-party app, such as a firewall, cleaner, or ad blocker, is interfering. If downloads work in Safe Mode, uninstall recent apps one at a time.</p>
<p>After the fix, keep the phone healthy: leave at least 10 percent storage free, leave automatic date and time on, and avoid cleaner apps that kill background services. If you want to reduce unwanted background update traffic, set auto-update to Wi-Fi only and update large apps manually.</p>
""",
[("Why does Google Play Store say Download pending?",
  "Download pending means the Play Store queued the app but cannot start the download, usually because another item is stuck, the cache is corrupted, storage is low, or the network is restricted to Wi-Fi only. Cancel the first stuck item and clear the Store cache."),
 ("How do I fix error DF-DFERH-01 on Android?",
  "Clear the cache and storage of Google Play Store and Google Play services, check the date and time, remove and re-add your Google account, and restart the phone. Disable any VPN or custom Private DNS while testing."),
 ("Will clearing Play Store data delete my apps?",
  "No. Clearing Play Store data resets its settings and cache only. Installed apps and purchases stay linked to your Google account and reappear in your library."),
 ("Why does it say Waiting for Wi-Fi when I am connected?",
  "The Store may be set to download only over Wi-Fi, or the network may be marked as metered or have Data Saver enabled. Change App download preference to Over any network and allow unrestricted data."),
 ("How much free storage does the Play Store need?",
  "Keep at least 2 to 3 GB free, because the download and the unpacked installation can need two to three times the listed app size. Low space often causes failures near the end of an install."),
 ("Can I install apps without the Play Store working?",
  "Yes. Install remotely from play.google.com on a computer, use a trusted alternative store, or sideload a verified APK with ADB. Always verify files from the official developer before installing.")]),
]

EXTRA_EXC = {
 792: " Back up important files before you begin.",
 793: " No files or installed apps are removed by these steps.",
 794: " Test after each change.",
 795: " Never reset Windows before you have the key.",
 796: " No factory reset is needed for most cases.",
}
EXTRA_MD = {
 793: "Fix Microsoft Store downloads stuck on Pending in Windows 11: reset the Store cache, restart services, clear SoftwareDistribution and fix error 0x80131500.",
 794: "Windows 11 right-click menu slow or freezing? Remove broken shell extensions, fix Explorer lag and restore the classic context menu with one command.",
}
EXTRA_HTML = {
793: """
<h2>Read the Store Logs to See Exactly Where It Fails</h2>
<p>If the queue still stalls, stop guessing and read the event log. Open <strong>Event Viewer</strong>, expand <strong>Applications and Services Logs &rarr; Microsoft &rarr; Windows &rarr; Store &rarr; Operational</strong>, and reproduce the failed download. Errors logged at that moment usually name the failing package family and an HRESULT code you can search precisely. Delivery and BITS problems appear under <strong>Bits-Client &rarr; Operational</strong>, while packaging failures appear under <strong>AppXDeployment-Server &rarr; Operational</strong>. You can collect the same information from PowerShell, which is handy when you are helping someone remotely:</p>
<pre><code>Get-WinEvent -LogName Microsoft-Windows-Store/Operational -MaxEvents 25 | Format-Table TimeCreated, Id, Message -Wrap
Get-WinEvent -LogName Microsoft-Windows-AppXDeploymentServer/Operational -MaxEvents 25 | Where-Object LevelDisplayName -eq "Error"
Get-BitsTransfer -AllUsers | Select DisplayName, JobState, BytesTransferred, BytesTotal</code></pre>
<p>A BITS job in <em>TransientError</em> state with no byte progress confirms a network or proxy problem, so return to Step 5. An AppXDeployment error that mentions a dependency means a framework package such as VCLibs or .NET Native is missing or damaged; running Windows Update or re-registering the Desktop App Installer usually restores it. Write down the code before changing anything, then change only one thing at a time and retry the same small app, so you know which action actually fixed the queue. If a corporate or school policy disables the Store, the log will show an access policy message, and only the administrator can lift it; see our guide to <a href="@how-to:how-to-fix-windows-11-wifi-connected-no-internet">repairing Windows 11 network connectivity</a> if the log shows name resolution failures instead.</p>
""",
794: """
<h2>Measure the Delay Instead of Guessing</h2>
<p>When disabling handlers does not clearly change the feel, measure it. <strong>Process Monitor</strong> from Sysinternals can show exactly what Explorer touches during a right-click. Start it, add a filter for <code>Process Name is explorer.exe</code>, clear the list, right-click once on the problem file, and stop the capture. Sort by the <em>Duration</em> column or scan for long gaps in timestamps. Repeated <em>NAME NOT FOUND</em> results against a missing DLL, or slow reads from a mapped drive, point straight at the source. Windows Performance Recorder is another option for power users who want a full UI delay trace.</p>
<pre><code># List context menu handlers registered for all files
reg query "HKCR\\*\\shellex\\ContextMenuHandlers"
# Folder and background (desktop) handlers
reg query "HKCR\\Directory\\shellex\\ContextMenuHandlers"
reg query "HKCR\\Directory\\Background\\shellex\\ContextMenuHandlers"</code></pre>
<p>Compare the output with the applications you still have installed. Keys pointing to software you removed long ago are prime suspects and can be exported before you delete them, using <code>reg export</code> so you have a way back. Restart Explorer after every change. If a handler cannot be removed because it reappears after a reboot, the owning application is re-registering it at startup, so change the setting inside that program or uninstall it. For a broader cleanup of leftovers from removed programs, the tools in our guide to <a href="@apps:best-windows-debloater-uninstaller-apps">Windows debloater and uninstaller apps</a> can scan the registry for orphaned entries, and our guide to fixing a <a href="@how-to:how-to-fix-windows-11-taskbar-start-menu-not-opening">Start menu and taskbar that will not open</a> covers the related shell components.</p>
""",
795: """
<h2>Add a Startup PIN for a More Predictable Setup</h2>
<p>TPM-only protection is convenient but depends entirely on stable measurements. Adding a <strong>TPM plus PIN</strong> protector does not remove that dependency, yet it defends against physical attacks on the TPM bus and makes the security state visible to you at boot. On Pro and Enterprise editions, enable <em>Require additional authentication at startup</em> in the same Group Policy folder mentioned above, then run:</p>
<pre><code>manage-bde -protectors -add C: -TPMAndPIN
manage-bde -protectors -get C:</code></pre>
<p>Choose a PIN you will remember, since forgetting it sends you back to the recovery key. Home edition users cannot configure this through Group Policy and should simply keep TPM protection plus a well-stored recovery key.</p>
<h2>Common Mistakes That Prolong the Loop</h2>
<ul>
  <li>Entering the key at every boot without resealing, which never teaches the TPM the new state.</li>
  <li>Clearing the TPM in the BIOS to fix it, which destroys the sealed key and can remove Windows Hello credentials.</li>
  <li>Decrypting the whole drive unnecessarily. Suspension is faster and safer than a full decrypt and re-encrypt cycle.</li>
  <li>Switching between UEFI and legacy boot modes to test things, which changes the measurements again.</li>
  <li>Keeping the only copy of the key on the encrypted drive itself, where it cannot be read when you need it.</li>
</ul>
<p>If you must decrypt before a risky hardware job, run <code>manage-bde -off C:</code> and wait until <code>manage-bde -status C:</code> reports <em>Fully Decrypted</em>. Re-enable protection afterward with <code>manage-bde -on C: -RecoveryPassword</code> and store the new key immediately, because the old one no longer works.</p>
""",
796: """
<h2>Check Battery Optimization and Background Limits</h2>
<p>Several Android skins aggressively stop background processes to save battery, which can pause downloads the moment the screen turns off. Open <strong>Settings &rarr; Apps &rarr; Google Play Store &rarr; Battery</strong> and choose <strong>Unrestricted</strong>, then repeat for <strong>Google Play services</strong> and <strong>Download Manager</strong>. On Xiaomi, enable <em>Autostart</em> and set battery saver to <em>No restrictions</em>; on OnePlus, Oppo, and Vivo, allow background activity and lock the Store in the recent apps screen. Samsung users should remove the three apps from <em>Sleeping apps</em> and <em>Deep sleeping apps</em> under <strong>Battery &rarr; Background usage limits</strong>.</p>
<p>Turn off <em>Battery saver</em> and <em>Ultra power saving</em> while you test, and keep the phone on the charger with the screen on for a few minutes during a large game download. If the download then succeeds, a power management rule was the cause, and you can leave only those three Google apps unrestricted while keeping everything else optimized. Work profiles and device management apps can also block installs, so check whether your employer controls the phone before assuming the Store is broken. A device that shows <em>Your administrator has not allowed this</em> needs a policy change, not a cache wipe. Finally, confirm the Android system itself is up to date under <strong>Settings &rarr; System &rarr; System update</strong>, since an outdated security patch level can occasionally break certificate checks used by the Store, and delayed notifications are covered in our guide on <a href="@how-to:how-to-fix-android-notifications-delayed-until-unlocking">Android notifications arriving late</a>.</p>
""",
}
for p in POSTS:
    i = p["id"]
    p["excerpt"] += EXTRA_EXC.get(i, "")
    p["metaDescription"] = EXTRA_MD.get(i, p["metaDescription"])
    p["html"] += EXTRA_HTML.get(i, "")

if __name__ == "__main__":
    run(POSTS)
