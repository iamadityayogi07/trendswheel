from batch_common import *

S1 = "how-to-fix-whatsapp-google-drive-backup-stuck-android-restore-chats"
S2 = "how-to-clear-iphone-system-data-storage-huge-ios-cache-purge"
S3 = "how-to-open-router-admin-page-192-168-1-1-not-loading-reset-password"
S4 = "how-to-fix-chrome-aw-snap-status-access-violation-out-of-memory-crashes"
S5 = "how-to-free-up-google-account-storage-gmail-drive-photos-15gb"

POSTS = [
mk(797, 5, HOWTO, SIMNAN, S1,
"How to Fix a WhatsApp Google Drive Backup Stuck and Restore Chats on Android",
"Fix WhatsApp Google Drive Backup Stuck & Restore Chats on Android",
"WhatsApp backup stuck at 0% or not restoring? Fix Google account, storage, Play services and network issues, then restore chats safely on a new Android phone.",
"whatsapp backup stuck android, whatsapp google drive backup not working, whatsapp restore chats new phone, whatsapp backup stuck at 0, whatsapp end to end encrypted backup password, whatsapp local backup msgstore, google drive backup failed whatsapp",
"Fix a WhatsApp Google Drive backup stuck at 0 percent or failing on Android, and restore your chats safely on a new phone. This guide covers checking the linked Google account and storage quota, updating Google Play services, fixing background and data restrictions, clearing WhatsApp cache without losing messages, and choosing what to back up. You will also learn how end-to-end encrypted backup passwords work, how to copy the local msgstore database when the cloud fails, and the exact restore order on a new device so WhatsApp finds your history and media.",
"A WhatsApp backup that never finishes is usually blocked by a full Google account, a stale Play services cache, battery or data restrictions, or a very large video library. Before you reinstall anything, protect your local database, confirm the linked account and free space, then work through the fixes in order. This guide shows the exact menu paths, explains encrypted backup passwords, gives a local backup method when Google Drive fails, and lays out the correct restore sequence on a new phone so chats and media come back.",
["WhatsApp", "Android", "Backup", "Google Drive", "Restore Chats", "Troubleshooting"],
"Four-stage WhatsApp backup repair workflow covering local copy, account and storage checks, network fixes and restore on a new phone",
"WHATSAPP BACKUP FIX", "Fix Stuck WhatsApp", "Backups & Restore Chats",
"Protect the local database, clear storage and network blockers, then restore",
"your chats and media on a new Android phone without losing history.",
[card("Protect Data","Local Copy First","Find msgstore files","Copy to computer","Never uninstall first"),
 card("Unblock Backup","Account & Network","Check Google storage","Update Play services","Allow background data"),
 card("Restore Chats","New Phone Order","Same number and account","Accept restore prompt","Enter backup password")],
"WhatsApp Backup Repair and Restore Pipeline",
"Protect the local copy first, then fix the cloud path and restore in the correct order",
[step("1. Copy Local Data","Back up msgstore and media","to a computer first","Safety Net Ready"),
 step("2. Check Account","Same Google ID, free space","and Drive connection","Quota Confirmed"),
 step("3. Unblock Upload","Play services, data and","battery restrictions","Backup Completes"),
 step("4. Restore","Verify number, accept","restore, enter password","Chats Return")],
"Always copy the local database before clearing data or reinstalling anything.",
f"""<p class="lead">If your <strong>WhatsApp Google Drive backup is stuck</strong> at 0 percent, fails halfway, or your <strong>chats will not restore on a new Android phone</strong>, the cause is usually a full Google account, the wrong linked account, outdated Google Play services, restricted background data, or an oversized media library. Protect your local database before doing anything else, then fix the upload path and restore in the right order. This guide gives exact menu paths, explains encrypted backup passwords, shows a computer-based local copy, and lists the restore steps that make WhatsApp find your history again without risking a single message.</p>

<h2>How WhatsApp Backups Actually Work</h2>
<p>WhatsApp keeps your messages in an encrypted database on the phone and, if enabled, uploads a copy to Google Drive under the account you chose. Media files upload separately, and videos are included only if you turn that option on. A new phone restores from Drive during the first registration, before you start chatting. If you skip the restore prompt, the app creates a fresh empty database and you usually have to reinstall to get the prompt again. That single detail causes most cases of seemingly lost history.</p>
<table>
  <thead><tr><th>Symptom</th><th>Likely cause</th><th>First check</th></tr></thead>
  <tbody>
    <tr><td>Stuck at 0 percent</td><td>Play services or network blocked</td><td>Steps 3 and 4</td></tr>
    <tr><td>Stops midway repeatedly</td><td>Storage quota or large videos</td><td>Step 2</td></tr>
    <tr><td>Says backup complete but not found</td><td>Different Google account or number</td><td>Step 5</td></tr>
    <tr><td>Asks for a password or 64-digit key</td><td>End-to-end encrypted backup</td><td>Step 6</td></tr>
    <tr><td>Restore shows no backup</td><td>Skipped prompt or account mismatch</td><td>Step 7</td></tr>
  </tbody>
</table>

<h2>Step 1: Protect the Local Database First</h2>
<p>On the old phone, open WhatsApp, go to <strong>Settings &rarr; Chats &rarr; Chat backup</strong> and tap <strong>Back up</strong> once to create a fresh local database, even if the Drive upload is failing. Local files live in internal storage at <code>Android/media/com.whatsapp/WhatsApp/Databases</code>. The newest file is usually <code>msgstore.db.crypt14</code> or <code>crypt15</code>, with older dated copies beside it. Copy the whole <code>WhatsApp</code> folder to a computer over USB so you have a safety net. If file transfer does not show on your PC, see our guide to <a href="@how-to:how-to-fix-android-usb-file-transfer-mtp">fixing Android USB file transfer and MTP</a>.</p>
<div class="callout"><strong>Do not uninstall WhatsApp or clear its data</strong> until you have copied the Databases folder. Uninstalling can delete local data on some devices, and clearing storage removes the only copy if the cloud backup is incomplete.</div>

<h2>Step 2: Check the Google Account and Free Space</h2>
<p>In <strong>Chat backup &rarr; Google Account</strong>, confirm the address is the one you expect. Many people have two accounts and back up to one while restoring from another. Then open <strong>one.google.com/storage</strong> and check free space. Google accounts share 15 GB across Gmail, Drive, and Photos, and a WhatsApp backup counts against it. A full account fails quietly or stalls. Our walkthrough on <a href="@how-to:how-to-free-up-google-account-storage-gmail-drive-photos">freeing Google account storage</a> shows how to reclaim space without deleting important mail.</p>
<p>To shrink the upload, turn off <strong>Include videos</strong> in Chat backup, and open <strong>Settings &rarr; Storage and data &rarr; Manage storage</strong> to delete large forwarded videos and duplicates from specific chats. A backup of 2 GB uploads far more reliably than one of 20 GB.</p>

<h2>Step 3: Update Google Play Services and Clear Caches</h2>
<p>Backups depend on Play services to authenticate with Drive. Update it from the Play Store or through <strong>Settings &rarr; Security &amp; privacy &rarr; System &amp; updates &rarr; Google Play system update</strong>. Then open <strong>Settings &rarr; Apps &rarr; Google Play services &rarr; Storage &amp; cache &rarr; Clear cache</strong>, and do the same for Google Drive. For WhatsApp, clear <strong>cache only</strong>, never storage. Restart the phone afterward and start a manual backup again. If the Play Store itself is stuck, follow our guide to <a href="@how-to:how-to-fix-google-play-store-download-pending">fixing Play Store pending downloads</a> first, since both rely on the same Google components.</p>

{fig(S1, "WhatsApp backup repair pipeline from local database copy to account checks, network fixes and restore on a new phone", "Copy locally, confirm the account, unblock the upload, then restore in order.")}

<h2>Step 4: Remove Network and Battery Restrictions</h2>
<ul>
  <li>In <strong>Chat backup</strong>, set <em>Back up over</em> to <strong>Wi-Fi or cellular</strong> if you want to test, or keep Wi-Fi only and use a stable network.</li>
  <li>Open <strong>Settings &rarr; Apps &rarr; WhatsApp &rarr; Battery</strong> and select <strong>Unrestricted</strong> so uploads continue with the screen off.</li>
  <li>Allow unrestricted data under <strong>Mobile data &amp; Wi-Fi</strong>, and turn off Data Saver temporarily.</li>
  <li>Disable VPNs, ad-blocking DNS apps, and custom Private DNS, which can block Google endpoints.</li>
  <li>Keep the phone plugged in, unlocked, and on a single network until the progress bar finishes.</li>
</ul>
<p>Very slow uploads are common on congested broadband. A large first backup can take hours; later incremental backups are far quicker. If it stalls on one network only, try a mobile hotspot to separate a router problem from a phone problem.</p>

<h2>Step 5: Confirm the Right Number and Account on the New Phone</h2>
<p>A backup is linked to both your phone number and your Google account. On the new device, add the same Google account under <strong>Settings &rarr; Passwords &amp; accounts</strong> before installing WhatsApp. Register using the identical number in the same international format. If you changed your number, use <strong>Settings &rarr; Account &rarr; Change number</strong> on the old phone before migrating, so that the backup follows you. If your phone number is moving between operators, the steps for <a href="@how-to:how-to-port-mobile-number-mnp-jio-airtel-vi">porting a mobile number</a> keep your number active while you switch.</p>

<h2>Step 6: Understand Encrypted Backup Passwords</h2>
<p>If you enabled <strong>End-to-end encrypted backup</strong>, the Drive copy is protected by a password you chose or a 64-digit key. Neither Google nor WhatsApp can recover it. During restore you must enter it exactly. If you have forgotten the password while the old phone still works, go to <strong>Chat backup &rarr; End-to-end encrypted backup &rarr; Turn off</strong> or change it, then create a fresh backup. If you lost both the old phone and the password, the encrypted copy is unreadable, which is the point of the design. Store the password in a password manager, not inside WhatsApp.</p>

<h2>Step 7: Restore in the Correct Order</h2>
<ol>
  <li>Install WhatsApp on the new phone, with the old phone still available and charged.</li>
  <li>Verify your number. If prompted, you can transfer directly by scanning the QR code on the old phone using <strong>Transfer chats</strong>, which works over local Wi-Fi and avoids the cloud entirely.</li>
  <li>If restoring from Drive, grant Contacts, Files, and Notifications permissions, then accept the <strong>Restore</strong> prompt when it appears.</li>
  <li>Enter the backup password if asked, and wait for messages to load before opening chats.</li>
  <li>Media continues downloading in the background on Wi-Fi, so keep the phone charging for a while.</li>
</ol>
<p>If you skipped the prompt, back up nothing from the new empty install, uninstall, and reinstall to trigger the prompt again. Be careful not to let the empty install overwrite your good Drive backup: disable auto backup until the restore is confirmed.</p>

<h2>Step 8: Restore From a Local File When Drive Fails</h2>
<p>If the cloud copy is missing but you saved the Databases folder, place the folder back in <code>Android/media/com.whatsapp/WhatsApp/</code> on the new phone before first launch, sign out of the Google account temporarily so the local backup is offered, then install WhatsApp and verify. The app detects the local database and offers to restore it. Encrypted database files are tied to your account key and number, so this method works only for the same number. Avoid third-party tools that claim to decrypt backups, since many are scams that steal your messages.</p>

<h2>Keep Future Backups Healthy</h2>
<p>Set automatic backup to <strong>Daily</strong>, review the last backup time under Chat backup once a month, and keep at least a few gigabytes free in your Google account. Export especially important chats from the chat menu with <strong>More &rarr; Export chat</strong> as an extra copy, and combine that with a wider <a href="@how-to:how-to-follow-3-2-1-encrypted-backup-strategy-for-family">3-2-1 backup plan</a> for photos and documents. A backup you have never tested is only a hope, so after a phone upgrade confirm that chats, media, and groups are all present before wiping the old device.</p>
""",
[("Why is my WhatsApp backup stuck at 0 percent?",
  "Common reasons are outdated or stale Google Play services, restricted background data or battery settings, a VPN or private DNS blocking Google, or a full Google account. Update and clear cache for Play services, remove restrictions, and free up space."),
 ("Does clearing WhatsApp cache delete my chats?",
  "Clearing cache does not delete chats. Clearing storage or data does. Only clear cache, and copy the Databases folder to a computer before making any other change."),
 ("Why does WhatsApp say no backup found on my new phone?",
  "The backup is linked to your phone number and Google account. Add the same Google account before installing, verify the same number, and confirm the backup exists on the old phone."),
 ("What if I forgot my encrypted backup password?",
  "Turn off or change encrypted backup on the old phone while you still have it, then create a new backup. Without the old phone and the password or key, the encrypted backup cannot be recovered."),
 ("Can I move chats without using Google Drive?",
  "Yes. Use the built-in Transfer chats option by scanning a QR code from the old phone, or copy the local Databases folder to the new phone before first launch."),
 ("How long does a WhatsApp backup take?",
  "It depends on size and upload speed. A first backup with videos can take hours, while later incremental backups usually finish in minutes. Excluding videos speeds it up considerably.")]),

mk(798, 6, HOWTO, ADITYA, S2,
"How to Clear Huge iPhone System Data Storage Without Erasing Your Phone",
"Clear Huge iPhone System Data Storage Without Erasing Your Phone",
"iPhone System Data taking 30GB or more? Trim Safari and app caches, clear streaming downloads and message attachments, reset logs and reclaim space safely.",
"iphone system data huge, clear system data ios, iphone storage other category, how to reduce system data iphone, safari cache iphone, message attachments storage, offline downloads netflix spotify iphone, iphone storage full",
"iPhone System Data can balloon past 30 GB because of streaming caches, Safari website data, message attachments, Siri voices, logs, and stuck update files. You cannot delete System Data with one button, but you can force iOS to purge it. This guide explains what the category contains, then shows the safest fixes in order: restart and wait, clear Safari and app caches, offload and reinstall heavy apps, remove streaming downloads and old message media, reset update files, adjust Mail and Photos settings, and finally use a computer backup and restore only when nothing else works.",
"If iPhone Storage shows a giant System Data bar, you are looking at caches, logs, streaming buffers, Siri assets, and temporary files that iOS has not yet released. It is not a virus, and most of it can be reclaimed without erasing the phone. Start with a restart and a low-storage trigger, then clear Safari and app caches, delete and reinstall caching apps, purge old message attachments, remove offline media, and check for a stuck iOS update. A full backup and restore is the last resort, with exact steps included.",
["iPhone", "iOS", "System Data", "Storage", "Safari Cache", "Troubleshooting"],
"Four-stage iPhone System Data cleanup workflow covering storage analysis, cache clearing, media removal and a safe backup and restore",
"IPHONE STORAGE", "Shrink Huge iPhone", "System Data Safely",
"Clear Safari and app caches, message media and stuck update files to reclaim",
"gigabytes without erasing your iPhone or losing photos and chats.",
[card("Measure First","Storage Screen","Wait for graph to load","Note largest apps","Restart the iPhone"),
 card("Purge Caches","Safari & Apps","Clear website data","Offload heavy apps","Delete old downloads"),
 card("Deep Clean","Media & Updates","Trim Messages history","Remove update file","Backup and restore")],
"iPhone System Data Cleanup Pipeline",
"Measure, purge the easy caches, remove hidden media, then restore only if nothing else works",
[step("1. Measure","Open iPhone Storage and","let the graph finish","Baseline Recorded"),
 step("2. Clear Caches","Safari data, app caches","and reinstall heavy apps","Easy Gigabytes"),
 step("3. Purge Media","Attachments, downloads,","update file, mail cache","Hidden Space Freed"),
 step("4. Last Resort","Encrypted backup, then","erase and restore","Fresh System Data")],
"System Data is mostly reclaimable cache; you rarely need to erase the phone.",
f"""<p class="lead">A huge <strong>iPhone System Data</strong> bar, sometimes 20 to 60 GB, is normally cached streaming video, Safari website data, message attachments, Siri voices, logs, and leftover update files, not a virus. iOS releases some of it automatically when space runs low, but you can speed that up. This guide shows how to measure it properly, clear Safari and app caches, reinstall heavy caching apps, delete old downloads and attachments, remove stuck iOS updates, and, only as a last resort, back up and restore your iPhone without losing photos, messages, or passwords.</p>

<h2>What System Data Actually Contains</h2>
<p>Apple groups everything that does not fit neatly into Apps, Photos, or Messages under System Data. That includes browser caches, streaming buffers, downloaded voices and dictionaries, temporary files from apps, local snapshots, diagnostic logs, and files staged for software updates. It is designed to shrink when the phone needs room, which is why the number jumps around. You cannot tap into it and delete individual files, so the strategy is to remove the things that feed it.</p>
<table>
  <thead><tr><th>Source</th><th>Typical size</th><th>Where to clear it</th></tr></thead>
  <tbody>
    <tr><td>Streaming and social app caches</td><td>2 to 15 GB</td><td>Offload or reinstall the app</td></tr>
    <tr><td>Safari website data</td><td>0.2 to 3 GB</td><td>Settings &rarr; Apps &rarr; Safari</td></tr>
    <tr><td>Message attachments</td><td>1 to 20 GB</td><td>Settings &rarr; General &rarr; iPhone Storage &rarr; Messages</td></tr>
    <tr><td>Stuck iOS update file</td><td>2 to 8 GB</td><td>iPhone Storage list</td></tr>
    <tr><td>Mail and offline sync data</td><td>0.5 to 5 GB</td><td>Re-add the account</td></tr>
  </tbody>
</table>

<h2>Step 1: Measure Properly and Restart</h2>
<p>Open <strong>Settings &rarr; General &rarr; iPhone Storage</strong> and wait a full minute while the graph finishes calculating. The numbers shown in the first seconds are often wrong. Note System Data and the biggest apps. Then restart the phone by holding a volume button and the side button until the slider appears, power off, wait 30 seconds, and power on. A restart clears temporary files and lets iOS reclaim memory-mapped caches. Check the screen again, since it may already have dropped by several gigabytes.</p>
<div class="callout"><strong>Tip:</strong> iOS purges caches when storage gets tight. Some users temporarily download a large video to force that cleanup, then delete it. It works sometimes, but it is not reliable, so use the targeted steps below instead.</div>

<h2>Step 2: Clear Safari and Browser Data</h2>
<p>Open <strong>Settings &rarr; Apps &rarr; Safari</strong> (older versions: <strong>Settings &rarr; Safari</strong>) and choose <strong>Clear History and Website Data</strong>. This signs you out of websites but keeps saved passwords. To keep history, use <strong>Advanced &rarr; Website Data &rarr; Remove All Website Data</strong>. In Chrome or Firefox, clear cached images and files from the browser's own privacy settings. If Safari keeps showing odd pop-ups or calendar spam, clean that up with our guide to <a href="@how-to:how-to-stop-iphone-safari-popups-calendar-spam">stopping Safari pop-ups and calendar spam</a> while you are here.</p>

<h2>Step 3: Offload or Reinstall Caching Apps</h2>
<p>Social, video, and messaging apps often store gigabytes of cache that iOS counts partly as app data and partly as System Data. In iPhone Storage, tap a large app and compare <em>App Size</em> with <em>Documents &amp; Data</em>. If documents dwarf the app, delete and reinstall it. For apps you want to keep signed in, use the in-app cache button when available. <strong>Offload App</strong> keeps documents and data, so it does not clear cache; you must <strong>Delete App</strong> to reset it. Before deleting anything that stores work locally, confirm your data syncs to the cloud.</p>
<ul>
  <li><strong>Spotify:</strong> <em>Settings and privacy &rarr; Storage &rarr; Clear cache</em>.</li>
  <li><strong>Telegram:</strong> <em>Settings &rarr; Data and Storage &rarr; Storage Usage &rarr; Clear Cache</em>.</li>
  <li><strong>WhatsApp:</strong> <em>Settings &rarr; Storage and data &rarr; Manage storage</em>.</li>
  <li><strong>TikTok and similar:</strong> <em>Settings &rarr; Free up space &rarr; Clear cache</em>.</li>
  <li><strong>Netflix, YouTube, Prime Video:</strong> delete downloaded episodes inside each app.</li>
</ul>

{fig(S2, "iPhone System Data cleanup pipeline from storage measurement to cache clearing, media removal and backup restore", "Measure first, purge caches and media, and restore only as a last resort.")}

<h2>Step 4: Purge Message Attachments and Old Threads</h2>
<p>Years of photos, voice notes, and videos in Messages accumulate quickly. In <strong>iPhone Storage &rarr; Messages</strong>, review <em>Large Attachments</em>, <em>Videos</em>, and <em>Photos</em>, then delete what you no longer need. Set <strong>Settings &rarr; Apps &rarr; Messages &rarr; Keep Messages</strong> to <em>1 Year</em> or <em>30 Days</em> if you are comfortable losing older history. If you want to keep it, enable Messages in iCloud first so the phone can offload older media. If iCloud itself is nearly full, our guide on <a href="@how-to:how-to-free-up-icloud-storage-stop-paywall">freeing iCloud storage without paying</a> helps you make room.</p>

<h2>Step 5: Remove Stuck iOS Updates, Voices, and Logs</h2>
<p>A downloaded but uninstalled iOS update shows as its own entry in iPhone Storage. Tap it and choose <strong>Delete Update</strong>, then download a fresh copy later over Wi-Fi. Check <strong>Settings &rarr; Accessibility &rarr; Spoken Content &rarr; Voices</strong> and remove enhanced voices you do not use. Delete unused <strong>keyboard languages</strong> and offline dictionaries under <strong>General &rarr; Dictionary</strong>. Analytics files under <strong>Privacy &amp; Security &rarr; Analytics &amp; Improvements &rarr; Analytics Data</strong> are tiny and not worth chasing.</p>

<h2>Step 6: Reset Mail, Photos, and Sync Caches</h2>
<p>Mail can store large attachment caches. Removing and re-adding the account under <strong>Settings &rarr; Apps &rarr; Mail &rarr; Accounts</strong> resets it, with mail downloading again from the server. For Photos, turn on <strong>Optimize iPhone Storage</strong> under <strong>Settings &rarr; Apps &rarr; Photos</strong> so full-resolution originals live in iCloud; thumbnails still take space. Photos that show as stuck syncing can also inflate caches, which our guide to <a href="@how-to:how-to-fix-icloud-photos-stuck-syncing">fixing stuck iCloud Photos uploads</a> covers. Also empty <strong>Recently Deleted</strong> in Photos and Files, because those items still occupy storage for up to 30 days.</p>

<h2>Step 7: Last Resort Backup and Restore</h2>
<p>If System Data stays enormous after everything, a clean restore rebuilds the caches from scratch. Follow this carefully:</p>
<ol>
  <li>Back up with an <strong>encrypted</strong> backup on a Mac or PC (Finder or iTunes), which keeps Health data, passwords, and Wi-Fi settings, or use iCloud Backup.</li>
  <li>Note your Apple ID password and ensure two-factor codes are reachable on another device.</li>
  <li>Choose <strong>Settings &rarr; General &rarr; Transfer or Reset iPhone &rarr; Erase All Content and Settings</strong>.</li>
  <li>During setup, restore from that backup.</li>
  <li>Let apps and media re-download over Wi-Fi and give the system a day to settle before judging storage.</li>
</ol>
<p>You can also back up to an external drive if your Mac is short on space; see <a href="@how-to:how-to-backup-iphone-to-external-ssd">backing up an iPhone to an external SSD</a>.</p>

<h2>Keep System Data Under Control</h2>
<p>Restart the phone every week or two, clear browser data monthly, keep at least 10 percent free space for updates and caches, and review offline downloads after trips. Avoid cleaner apps that promise to delete System Data; iOS sandboxing prevents third-party apps from touching it, so those claims are marketing. If a specific app repeatedly balloons, report it to the developer or look for an alternative that manages its cache sensibly.</p>
""",
[("What is System Data on iPhone?",
  "It is a catch-all category for caches, logs, streaming buffers, Siri voices, temporary files, update packages, and local snapshots. iOS manages it automatically and shrinks it when space is needed."),
 ("Can I delete System Data directly?",
  "No. There is no delete button. You reduce it by clearing browser data, deleting and reinstalling caching apps, removing downloads and attachments, and restarting. A backup and restore rebuilds it."),
 ("Do iPhone cleaner apps remove System Data?",
  "No. Because of sandboxing, third-party apps cannot access other apps' caches or system files. Most cleaner apps can only delete photos or contacts you approve, so be skeptical of bold claims."),
 ("Does offloading an app clear its cache?",
  "No. Offloading keeps documents and data. To reset a cache you need to delete the app and reinstall it, or use the app's own clear cache button."),
 ("Is System Data growth a sign of malware?",
  "Almost never. Large sizes come from caches and update files. If you see unexplained pop-ups or unknown profiles, check Settings for configuration profiles, but the storage number alone is not evidence of infection."),
 ("Will restoring my iPhone lose photos?",
  "Not if you back up correctly. Keep an encrypted computer backup or iCloud Backup, and make sure iCloud Photos or a separate copy exists before erasing.")]),

mk(799, 7, HOWTO, DEEPAK, S3,
"How to Open Your Router Admin Page When 192.168.1.1 Is Not Loading",
"192.168.1.1 Not Loading? Open Your Router Admin Page and Reset",
"Cannot open 192.168.1.1 or 192.168.0.1? Find the right gateway IP, fix HTTPS and subnet errors, recover the admin password and factory reset the router safely.",
"192.168.1.1 not opening, router admin page not loading, find default gateway ip, forgot router admin password, factory reset router, 192.168.0.1 login, jio fiber admin page, airtel router login, router login https error",
"If 192.168.1.1 or 192.168.0.1 will not load, you are probably using the wrong gateway address, the wrong network, HTTPS redirection, or a VPN. This guide shows how to find your real router IP on Windows, macOS, Android, and iPhone, how to set a temporary static address, clear browser HSTS and cache problems, and reach Jio, Airtel, and TP-Link style interfaces. It also covers recovering or resetting a forgotten admin password with the reset button, what to back up first, and how to secure the router afterward so strangers cannot change settings.",
"A router page that will not load usually means the address is wrong, your device is on mobile data or a VPN, the browser is forcing HTTPS, or you are on a guest or secondary network. Find the true default gateway, connect directly by Ethernet or the main Wi-Fi, and open the plain http address. If the password is lost, a factory reset restores the label credentials, but wipes your settings. This guide gives exact commands, a table of common addresses, a safe reset procedure, and a hardening checklist.",
["Router", "192.168.1.1", "Wi-Fi", "Admin Password", "Networking", "Troubleshooting"],
"Four-stage router admin access workflow covering gateway discovery, connection fixes, browser fixes and safe factory reset and hardening",
"ROUTER ACCESS", "Open Router Admin", "When 192.168.1.1 Fails",
"Find the real gateway, fix browser and subnet problems, then reset and",
"secure the router if the admin password is forgotten.",
[card("Find Gateway","Real Router IP","ipconfig or ip route","Check phone Wi-Fi details","Read router label"),
 card("Fix Access","Browser & Network","Use main Wi-Fi or LAN","Disable VPN and data","Type http:// manually"),
 card("Reset & Secure","Password Recovery","Hold reset 10-15 seconds","Restore ISP settings","Change default login")],
"Router Admin Page Recovery Pipeline",
"From finding the gateway to a secured router after a reset",
[step("1. Find Gateway","ipconfig shows the Default","Gateway address","Correct IP Known"),
 step("2. Fix Connection","Main Wi-Fi or cable, no","VPN, no mobile data","Page Reachable"),
 step("3. Fix Browser","Plain http, private tab,","clear HSTS entry","Login Screen Shows"),
 step("4. Reset & Harden","Factory reset if needed,","change admin and Wi-Fi","Secured Router")],
"The gateway address varies by router, so always read it from your own network.",
f"""<p class="lead">When <strong>192.168.1.1 is not loading</strong>, the router is usually fine. You may be using the wrong gateway address such as 192.168.0.1 or 192.168.29.1, connected through mobile data, a VPN, or a guest network, or the browser may be forcing HTTPS. This guide shows how to find the true router IP on Windows, macOS, Android, and iPhone, fix browser and subnet problems, recover or reset a forgotten admin password safely, and then secure the router so strangers cannot change your settings. Every step includes exact commands, menu paths, and a troubleshooting table.</p>

<h2>Step 1: Find Your Real Default Gateway</h2>
<p>Routers do not all use 192.168.1.1. Read the address from your own device rather than guessing:</p>
<ul>
  <li><strong>Windows:</strong> open Command Prompt and run <code>ipconfig</code>, then look for <em>Default Gateway</em> under your active adapter.</li>
  <li><strong>macOS:</strong> run <code>netstat -rn | grep default</code> in Terminal, or open <strong>System Settings &rarr; Wi-Fi &rarr; Details &rarr; TCP/IP</strong>.</li>
  <li><strong>Android:</strong> open <strong>Settings &rarr; Wi-Fi</strong>, tap the gear next to the network, and read <em>Gateway</em>.</li>
  <li><strong>iPhone:</strong> tap the <strong>i</strong> next to the network and read <em>Router</em>.</li>
</ul>
<pre><code># Windows PowerShell: show the gateway quickly
Get-NetRoute -DestinationPrefix 0.0.0.0/0 | Select-Object NextHop, InterfaceAlias
# Linux
ip route | grep default</code></pre>
<table>
  <thead><tr><th>Common gateway</th><th>Often used by</th></tr></thead>
  <tbody>
    <tr><td>192.168.1.1</td><td>Many ISP fiber routers, ASUS, Linksys</td></tr>
    <tr><td>192.168.0.1</td><td>TP-Link, D-Link, Netgear models</td></tr>
    <tr><td>192.168.29.1</td><td>JioFiber home gateways</td></tr>
    <tr><td>192.168.31.1</td><td>Xiaomi and Mi routers</td></tr>
    <tr><td>10.0.0.1</td><td>Some cable and mesh systems</td></tr>
  </tbody>
</table>
<p>These are typical defaults, not guarantees, so trust your gateway reading over any list. Many modern routers also answer to a name such as <code>router.asus.com</code> or <code>tplinkwifi.net</code>, printed on the label.</p>

<h2>Step 2: Connect the Right Way</h2>
<p>Admin pages are reachable only from inside your local network. Connect to the router's main Wi-Fi or plug in an Ethernet cable. Guest networks usually block access on purpose. On a phone, turn off mobile data, because Android and iOS may route traffic over the cellular link when the Wi-Fi has no internet. Disable any VPN and third-party DNS apps. If you have two routers chained together, such as an ISP modem and your own router, each has its own page, and you may be opening the wrong one. Our article on <a href="@how-to:how-to-fix-strict-nat-double-nat-router-cgnat">double NAT and CGNAT</a> explains how to tell which box is which.</p>

<h2>Step 3: Fix Browser and HTTPS Problems</h2>
<p>Browsers increasingly upgrade addresses to HTTPS, which fails on routers without a certificate. Type the full address with the scheme, for example <code>http://192.168.1.1</code>. If you see a certificate warning on <code>https</code>, that is expected for many devices using self-signed certificates; continue only on your own network. Other fixes:</p>
<ol>
  <li>Open a private or incognito window to avoid stale cookies.</li>
  <li>In Chrome, open <code>chrome://net-internals/#hsts</code>, delete the router's domain or IP under <em>Delete domain security policies</em>.</li>
  <li>Turn off <em>Always use secure connections</em> temporarily in browser security settings.</li>
  <li>Disable ad blockers and antivirus web shields for the local address.</li>
  <li>Try another browser or device to isolate the problem.</li>
</ol>
<div class="callout"><strong>Check reachability first:</strong> run <code>ping 192.168.1.1</code>, replacing the address with your gateway. If pings time out, you are on the wrong subnet or cable, and no browser change will help. If pings succeed but the page does not load, the web interface may be disabled or restricted to certain devices.</div>

{fig(S3, "Router admin page recovery pipeline from gateway discovery to connection and browser fixes and a secured factory reset", "Find the gateway, connect correctly, fix the browser, then reset and harden.")}

<h2>Step 4: Fix Subnet and Static IP Conflicts</h2>
<p>If your computer has a manual IP on a different range, it cannot reach the router. Open <strong>Settings &rarr; Network &amp; internet &rarr; Wi-Fi/Ethernet &rarr; IP assignment</strong> and set it to <strong>Automatic (DHCP)</strong>. An address starting with 169.254 means DHCP failed; renew it with <code>ipconfig /release</code> then <code>ipconfig /renew</code>. After a router reset, some devices keep old addresses, so toggle Wi-Fi off and on. For further Windows connectivity faults, see <a href="@how-to:how-to-fix-windows-11-wifi-connected-no-internet">Wi-Fi connected but no internet on Windows 11</a>.</p>

<h2>Step 5: Recover the Admin Password</h2>
<p>Try the credentials printed on the router label, which many vendors now make unique per unit. Check the original manual, your browser's saved passwords, and your password manager. ISP-supplied routers may use a provider-specific login, and some lock out certain settings; contact support for bridge mode or credentials. Never use random websites that offer to unlock router passwords. If nothing works, only a factory reset recovers access.</p>

<h2>Step 6: Factory Reset Safely</h2>
<p>A reset erases Wi-Fi name, password, PPPoE login, port forwards, and custom DNS. Gather these first:</p>
<ul>
  <li>PPPoE username and password, or confirm your ISP uses automatic DHCP.</li>
  <li>VLAN ID for fiber connections, often needed for VoIP or IPTV.</li>
  <li>A photo of the current settings, if you can still view them.</li>
</ul>
<ol>
  <li>Power on the router and wait a minute.</li>
  <li>Hold the recessed reset button with a pin for 10 to 15 seconds until the lights blink.</li>
  <li>Wait two to three minutes for reboot.</li>
  <li>Connect with the default Wi-Fi name and password on the label.</li>
  <li>Open the gateway address and complete the setup wizard.</li>
</ol>

<h2>Step 7: Secure the Router Afterward</h2>
<p>An open admin page with a default password is an invitation. Change the admin password to a long unique one, switch Wi-Fi to <strong>WPA2 or WPA3 with a strong passphrase</strong>, disable <strong>WPS</strong>, turn off <strong>remote management</strong> from the internet, update the firmware, and create a guest network for visitors and smart devices. Our guide to <a href="@how-to:how-to-secure-home-wifi-router-guest-iot-vlan-isolation">securing your router with guest and IoT isolation</a> gives the full layout. If you suspect unknown devices, use <a href="@how-to:how-to-find-who-is-stealing-home-wifi">this method to find who is on your Wi-Fi</a>.</p>

<h2>Common Errors and Their Fixes</h2>
<table>
  <thead><tr><th>What you see</th><th>Cause</th><th>Fix</th></tr></thead>
  <tbody>
    <tr><td>This site can't be reached</td><td>Wrong IP or network</td><td>Recheck gateway, use main Wi-Fi</td></tr>
    <tr><td>Connection is not private</td><td>Self-signed certificate</td><td>Proceed only on your LAN or use http</td></tr>
    <tr><td>Login loops back to start</td><td>Stale cookie or cache</td><td>Private window, clear cookies</td></tr>
    <tr><td>Access denied from this device</td><td>Admin access restricted</td><td>Use a wired device or reset</td></tr>
    <tr><td>Blank page</td><td>Script blocker</td><td>Disable extensions</td></tr>
  </tbody>
</table>
<p>Once logged in, note the settings in a secure place, and schedule a firmware check every few months, because router flaws are a common target. For better speed after setup, try moving DNS to an encrypted resolver or running a <a href="@how-to:how-to-run-local-speed-test-lan-iperf3">local LAN speed test with iperf3</a> to confirm your Wi-Fi is performing as expected.</p>
""",
[("Why is 192.168.1.1 not opening?",
  "The router may use a different gateway, you may be on mobile data, a VPN, or a guest network, or your browser may force HTTPS. Read the gateway from ipconfig and type the address with http:// while connected to the main network."),
 ("How do I find my router IP address?",
  "On Windows run ipconfig and read Default Gateway. On Android and iPhone tap your Wi-Fi network details to see Gateway or Router. The label on the router often shows it too."),
 ("How do I reset a forgotten router admin password?",
  "Try the credentials on the label. If they fail, hold the reset button for 10 to 15 seconds to restore factory settings, then log in with defaults and set a new password."),
 ("Will a factory reset delete my internet settings?",
  "Yes. PPPoE credentials, VLAN IDs, Wi-Fi name and password, and port forwards are erased. Collect them from your ISP or take screenshots before resetting."),
 ("Is it safe to bypass the certificate warning on a router page?",
  "On your own local network with the correct gateway address it is usually fine, because many routers use self-signed certificates. Do not bypass warnings for public websites."),
 ("Can someone outside my home open my router page?",
  "Only if remote management is enabled or the router is exposed. Disable remote administration, change the default password, and keep firmware updated.")]),

mk(800, 8, HOWTO, SIMNAN, S4,
"How to Fix Chrome Aw Snap Errors, STATUS_ACCESS_VIOLATION and Memory Crashes",
"Fix Chrome Aw Snap STATUS_ACCESS_VIOLATION and Memory Crashes",
"Stop Chrome Aw Snap crashes: fix STATUS_ACCESS_VIOLATION and out of memory errors by testing extensions, GPU acceleration, profiles, antivirus hooks and RAM.",
"chrome aw snap fix, status_access_violation chrome, chrome out of memory error, chrome tabs crashing windows 11, chrome high ram usage, disable hardware acceleration chrome, chrome profile corrupted, status_breakpoint",
"Chrome Aw, Snap pages with codes like STATUS_ACCESS_VIOLATION, STATUS_BREAKPOINT, or Out of Memory usually come from a faulty extension, graphics acceleration bugs, a corrupted profile, antivirus injection, or unstable RAM. This guide isolates the cause using Task Manager for Chrome, incognito and new profile tests, hardware acceleration and graphics backend switches, Site Isolation and memory saver settings, conflicting software checks, and a RAM test. You will also learn how to read crash IDs, reset settings without losing bookmarks, and reduce memory pressure on 8 GB machines.",
"If Chrome tabs crash with Aw, Snap, the error code tells you where to look. Access violations often mean an extension, antivirus DLL, or bad RAM; out of memory means too many heavy tabs or a leak; breakpoint errors usually follow corrupted caches or GPU drivers. Test in incognito and a clean profile, switch off hardware acceleration, update drivers, remove injecting software, and check memory. This guide gives the exact order, commands, and a table matching each code to its fix, so you stop guessing and keep your bookmarks and passwords safe.",
["Chrome", "Aw Snap", "STATUS_ACCESS_VIOLATION", "Out of Memory", "Browser", "Troubleshooting"],
"Four-stage Chrome crash repair workflow covering extension isolation, GPU settings, profile reset and memory testing",
"CHROME CRASH FIX", "Stop Aw Snap Errors", "And Memory Crashes",
"Isolate extensions, graphics acceleration, profile damage and RAM faults so",
"tabs stop crashing with access violation or out of memory codes.",
[card("Read the Code","Match the Error","ACCESS_VIOLATION","OUT_OF_MEMORY","BREAKPOINT types"),
 card("Isolate Cause","Clean Profile Test","Incognito and new profile","Disable extensions","GPU acceleration off"),
 card("Repair Deep","System Checks","Remove injecting software","Run memory test","Reset browser profile")],
"Chrome Crash Diagnosis Pipeline",
"Classify the crash code, isolate extensions and GPU, then verify profile and hardware",
[step("1. Read Code","Note code under Aw Snap","and chrome://crashes","Crash Type Known"),
 step("2. Isolate","Incognito, new profile and","extensions off in halves","Culprit Narrowed"),
 step("3. GPU & Software","Disable acceleration and","injecting security tools","Stable Rendering"),
 step("4. Hardware","Test RAM, free memory and","repair system files","Crashes Gone")],
"Repeated crashes on every site usually mean software or hardware, not the website.",
f"""<p class="lead">Chrome <strong>Aw, Snap</strong> pages with <strong>STATUS_ACCESS_VIOLATION</strong>, <strong>Out of Memory</strong>, or <strong>STATUS_BREAKPOINT</strong> mean a tab process died. The usual causes are a faulty extension, graphics acceleration bugs, a corrupted profile, antivirus software injecting code, or unstable RAM. Do not reinstall Windows. First read the code, then test incognito and a clean profile, switch off hardware acceleration, remove injecting software, check memory, and reset the profile without losing bookmarks. This guide gives the exact settings, commands, and decision tables needed to find the real cause quickly on Windows, macOS, or Linux.</p>

<h2>What Each Crash Code Tells You</h2>
<p>Chrome runs tabs, extensions, and the GPU in separate processes. When one dies, you see a code below the sad face. It narrows the search dramatically.</p>
<table>
  <thead><tr><th>Error code</th><th>Common meaning</th><th>Look first at</th></tr></thead>
  <tbody>
    <tr><td>STATUS_ACCESS_VIOLATION</td><td>Process touched invalid memory</td><td>Extensions, antivirus DLLs, RAM</td></tr>
    <tr><td>STATUS_BREAKPOINT</td><td>Internal assertion or corruption</td><td>Cache, profile, GPU driver</td></tr>
    <tr><td>STATUS_STACK_BUFFER_OVERRUN</td><td>Security check tripped</td><td>Injected software, drivers</td></tr>
    <tr><td>Out of Memory</td><td>Process could not allocate</td><td>Tab count, leaks, page file</td></tr>
    <tr><td>RESULT_CODE_HUNG</td><td>Tab stopped responding</td><td>Heavy scripts, extensions</td></tr>
  </tbody>
</table>
<p>Open <code>chrome://crashes</code> to see crash IDs and times. If the list is empty, enable crash reporting in settings temporarily. Note whether it happens on one site or every site: a single site points to that page or an extension acting on it; all sites points to your system.</p>

<h2>Step 1: Run Chrome's Own Task Manager</h2>
<p>Press <code>Shift + Esc</code> to open Chrome Task Manager, then sort by <strong>Memory footprint</strong> and <strong>CPU</strong>. Find tabs or extensions consuming gigabytes. End them and see whether crashes stop. Memory that climbs steadily over an hour in one tab suggests a leak in that web app. The <em>GPU Process</em> line is worth watching; if it spikes, graphics settings matter.</p>

<h2>Step 2: Test Incognito and a New Profile</h2>
<p>Press <code>Ctrl + Shift + N</code> to open incognito, where most extensions are disabled. If the problem disappears, an extension or cookie is likely. Next, click the profile icon, choose <strong>Add</strong>, and create a fresh profile without signing in. If the new profile is stable, your old one is damaged. To find the bad extension, open <code>chrome://extensions</code>, turn half off, restart Chrome, and repeat until you find the offender. Remove unused extensions entirely, especially coupon, download, and toolbar add-ons. If you separate work and personal use, our guide on <a href="@how-to:how-to-split-personal-work-chrome-firefox-profiles">splitting browser profiles and containers</a> helps keep problem extensions away from important work.</p>

<h2>Step 3: Disable Hardware Acceleration and Switch the Graphics Backend</h2>
<p>Buggy GPU drivers are a classic source of access violations. Go to <strong>Settings &rarr; System</strong> and switch off <strong>Use graphics acceleration when available</strong>, then restart. If stable, update the GPU driver from NVIDIA, AMD, Intel, or your laptop maker, then try turning it on again. You can also try <code>chrome://flags</code> and change <em>Choose ANGLE graphics backend</em> to <em>D3D11</em> or <em>OpenGL</em>. Change one flag at a time and reset flags afterward with <em>Reset all</em>.</p>
<pre><code># Start Chrome with GPU and extensions disabled for a test
"C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe" --disable-gpu --disable-extensions --user-data-dir="%TEMP%\\chrome-test"</code></pre>
<p>Using a temporary user data directory leaves your real profile untouched, which makes it a very safe experiment.</p>

{fig(S4, "Chrome crash diagnosis pipeline from reading the error code to profile isolation, GPU settings and hardware checks", "Read the code, isolate, fix graphics and software, then check hardware.")}

<h2>Step 4: Remove Injecting Software</h2>
<p>Some antivirus suites, screen recorders, overlay tools, RGB utilities, and download managers inject DLLs into browser processes. Visit <code>chrome://conflicts</code> where available, or use <strong>Process Explorer</strong> to inspect loaded modules in a chrome.exe process. Disable web protection in your antivirus, or remove the suite with its vendor cleanup tool and rely on Microsoft Defender. Also uninstall unknown programs under <strong>Settings &rarr; Apps</strong>. If you suspect malware, run a full offline scan, and see <a href="@how-to:how-to-fix-windows-defender-offline-scan-stuck">fixing a stuck Defender offline scan</a> if it will not finish.</p>

<h2>Step 5: Fix Out of Memory Crashes</h2>
<ul>
  <li>Enable <strong>Memory Saver</strong> under <strong>Settings &rarr; Performance</strong> so inactive tabs unload.</li>
  <li>Let Windows manage the page file: <strong>System Properties &rarr; Advanced &rarr; Performance &rarr; Virtual memory &rarr; Automatically manage</strong>. A disabled or tiny page file causes allocation failures.</li>
  <li>Keep 10 GB or more free on the system drive, because the page file must grow.</li>
  <li>Make sure you use the 64-bit build, visible at <code>chrome://settings/help</code>.</li>
  <li>Pin important tabs, bookmark the rest, and close web apps you are not using.</li>
</ul>
<p>Laptops with 8 GB benefit from upgrading if possible; our article on <a href="@how-to:how-to-upgrade-laptop-ram">upgrading laptop RAM</a> explains how to check whether slots are free.</p>

<h2>Step 6: Test Memory and System Files</h2>
<p>If every browser and app crashes randomly, suspect hardware. Run <code>mdsched.exe</code> for a quick check, then MemTest86 for several passes. Disable XMP or overclocking in BIOS and retest. Repair Windows components with:</p>
<pre><code>DISM /Online /Cleanup-Image /RestoreHealth
sfc /scannow</code></pre>
<p>Blue screens alongside browser crashes strongly suggest hardware or driver problems; see our <a href="@how-to:how-to-fix-windows-11-kernel-security-check-failure">0x139 blue screen guide</a>.</p>

<h2>Step 7: Reset or Recreate the Profile Without Losing Data</h2>
<p>If only your profile crashes, first sync bookmarks and passwords or export them from <code>chrome://bookmarks</code> and the password manager. Then use <strong>Settings &rarr; Reset settings &rarr; Restore settings to their original defaults</strong>, which disables extensions and clears temporary data but keeps bookmarks and history. For a deeper fix, close Chrome, rename <code>%LOCALAPPDATA%\\Google\\Chrome\\User Data\\Default</code> to <code>Default.old</code>, and start Chrome to create a clean one. Copy <code>Bookmarks</code> from the old folder if required. Do not copy the whole old profile back, or you bring the corruption with it.</p>

<h2>Verify the Fix</h2>
<p>Use the browser normally for a few days with one change at a time. Re-enable acceleration and extensions gradually, and stop at the first step that brings crashes back. Keep Chrome updated, because many crash bugs are fixed in point releases, and keep your graphics driver current. If only one website fails, clear its site data under <strong>Settings &rarr; Privacy &amp; security &rarr; Site settings</strong> and report the problem to the site owner with the crash code. A short log of dates, codes, and changes turns a frustrating mystery into a two-evening fix.</p>
""",
[("What causes STATUS_ACCESS_VIOLATION in Chrome?",
  "It means a tab process touched memory it should not. Common causes are a faulty extension, antivirus code injection, buggy GPU drivers, a corrupted profile, or unstable RAM. Test a clean profile and disable acceleration to narrow it down."),
 ("How do I fix Chrome Out of Memory crashes?",
  "Use Memory Saver, close heavy tabs, make sure the page file is system managed with free disk space, run the 64-bit build, and check extensions in Chrome Task Manager for leaks."),
 ("Should I disable hardware acceleration?",
  "Disable it as a test. If crashes stop, update the graphics driver and try again later. Leaving it off is acceptable but may increase CPU use for video."),
 ("Will resetting Chrome delete my bookmarks?",
  "Restoring settings to defaults keeps bookmarks, history, and saved passwords, but disables extensions. Syncing or exporting bookmarks first is still a sensible precaution."),
 ("Can bad RAM crash only Chrome?",
  "Yes. Chrome uses lots of memory and many processes, so it often exposes faulty RAM first. Run MemTest86 and disable XMP if crashes appear across unrelated sites."),
 ("Is Aw Snap a sign of a virus?",
  "Usually not. It can be caused by unwanted software, so scan if you see strange extensions or redirects, but most cases are driver, extension, or profile issues.")]),

mk(801, 9, HOWTO, ADITYA, S5,
"How to Free Up Google Account Storage Across Gmail, Drive and Photos",
"Free Up Google Storage: Clear Gmail, Drive and Photos Safely",
"Google storage almost full? Find large Gmail messages, clear Drive trash and hidden app data, shrink Photos backups and reclaim 15GB without paying for Google One.",
"google account storage full, free up gmail storage, gmail search larger attachments, google drive hidden app data, google photos storage saver, google one storage manager, whatsapp backup google storage, gmail full cannot receive emails",
"A full Google account stops new Gmail, blocks Drive uploads, and pauses Photos and WhatsApp backups. You can usually reclaim gigabytes without buying Google One. This guide shows how to use the storage manager, find large and old Gmail messages with search operators, empty Trash and Spam, delete hidden Drive app data, review shared files you own, compress or remove Google Photos originals safely, handle WhatsApp backups, and automate filters so the mailbox does not fill again. Download anything important first, because deletion is permanent after Trash empties.",
"When Google says storage is full, the 15 GB is shared by Gmail, Drive, and Photos, so cleaning only one rarely helps. Start with the storage manager to see what uses space, then search Gmail for big and old mail, empty Trash, remove large Drive files and hidden app backups, review Photos videos, and set filters to stop the growth. This guide gives the exact search operators, safe download steps with Google Takeout, a comparison table, and a monthly maintenance routine that keeps you below the limit without a subscription.",
["Google Account", "Gmail", "Google Drive", "Google Photos", "Storage", "Productivity"],
"Four-stage Google storage cleanup workflow covering storage audit, Gmail cleanup, Drive and hidden data removal and Photos management",
"GOOGLE STORAGE", "Free Up 15 GB Across", "Gmail, Drive & Photos",
"Audit what fills your account, delete the big items safely and set filters",
"so email and backups keep working without a paid plan.",
[card("Audit Space","Storage Manager","See Gmail, Drive, Photos","Find the biggest user","Back up before deleting"),
 card("Clean Mail","Gmail Operators","larger:10M search","older_than:2y","Empty Trash and Spam"),
 card("Trim Files","Drive & Photos","Sort Drive by size","Delete hidden app data","Review large videos")],
"Google Account Storage Cleanup Pipeline",
"Audit usage, clean Gmail, remove hidden Drive data, then manage Photos and prevention",
[step("1. Audit","Open the storage manager","and back up with Takeout","Usage Understood"),
 step("2. Clean Gmail","Search large and old mail,","empty Trash and Spam","Mail Space Freed"),
 step("3. Clean Drive","Sort by size, remove app","data and duplicates","Files Trimmed"),
 step("4. Photos & Rules","Remove heavy videos and","add auto-filters","Stays Under Limit")],
"Deleted items still count until Trash is emptied, so finish every cleanup there.",
f"""<p class="lead">If <strong>Google storage is full</strong>, new Gmail can bounce, Drive uploads stop, and Photos or WhatsApp backups pause, because one 15 GB pool is shared across all three. You usually do not need to pay for Google One. Check the storage manager, search Gmail for large and old messages, empty Trash and Spam, remove big Drive files and hidden app data, trim heavy Photos videos, and add filters so the space stays free. Back up anything important with Google Takeout first, since emptied Trash cannot be recovered. This guide gives exact operators and steps.</p>

<h2>How Google Counts Your Storage</h2>
<p>Gmail messages and attachments, files you own in Drive, and photos and videos backed up at original or storage saver quality all count. Files shared with you by others do not count against you; they count against the owner. Items in Trash still count until deleted. Device and app backups, including WhatsApp, also use the quota. Understanding this prevents wasted effort, because deleting shared files you do not own changes nothing.</p>
<table>
  <thead><tr><th>Area</th><th>Typical big items</th><th>Fastest win</th></tr></thead>
  <tbody>
    <tr><td>Gmail</td><td>Attachments, newsletters</td><td>Search by size and date</td></tr>
    <tr><td>Drive</td><td>Videos, installers, duplicates</td><td>Sort by size</td></tr>
    <tr><td>Photos</td><td>Long 4K videos</td><td>Review large files</td></tr>
    <tr><td>Hidden app data</td><td>Old app backups</td><td>Manage apps in Drive settings</td></tr>
    <tr><td>Device backups</td><td>Old phone backups</td><td>Delete stale backups</td></tr>
  </tbody>
</table>

<h2>Step 1: Audit With the Storage Manager and Back Up</h2>
<p>Sign in and open <code>one.google.com/storage/management</code>. It shows the split between services and offers review lists for large items, spam, trash, and device backups. Note which area dominates. Before deleting important data, create an export at <code>takeout.google.com</code>, selecting Mail, Drive, and Photos, and download the archives to a local or external drive. For long-term safety, keep a second copy, as described in our <a href="@how-to:how-to-follow-3-2-1-encrypted-backup-strategy-for-family">3-2-1 backup strategy</a>.</p>

<h2>Step 2: Delete Large and Old Gmail Messages</h2>
<p>Gmail search operators are the fastest tool. Type these into the search box, review the results, then select all matching conversations and delete:</p>
<pre><code>larger:10M
larger:5M older_than:1y
has:attachment larger:3M
category:promotions older_than:6m
category:social older_than:6m
from:noreply older_than:1y
filename:zip larger:5M</code></pre>
<p>After selecting the checkbox at the top, click the link to <em>Select all conversations that match this search</em> to cover more than one page. Unsubscribe from senders you never read using the Unsubscribe button near the sender name. Before removing bank statements, tax records, or legal mail, download the attachments. Empty <strong>Trash</strong> and <strong>Spam</strong> afterward, otherwise the space is not released immediately.</p>
<div class="callout"><strong>Careful:</strong> search results include Sent mail. Attachments you sent years ago often take as much space as received ones. Check the results before mass deleting.</div>

{fig(S5, "Google account storage cleanup pipeline from storage audit to Gmail, Drive and Photos cleanup with prevention filters", "Audit, clean mail, clean files, then manage media and set filters.")}

<h2>Step 3: Clean Google Drive and Hidden App Data</h2>
<p>Open <code>drive.google.com/drive/quota</code> to list your files by size. Delete old installers, duplicate video exports, and abandoned zip archives. Then open <strong>Settings &rarr; Manage apps</strong>, where some apps store hidden data that does not appear in your file list. For each app, choose <strong>Options &rarr; Delete hidden app data</strong> or disconnect it if you no longer use it. Also check <strong>Settings &rarr; Manage apps</strong> for old editors or scanners that keep caches. Finally, empty the Drive <strong>Trash</strong>.</p>
<p>Files you shared with others still count to you if you own them. If a friend needs a large file, transfer it another way rather than keeping it forever. For quick local transfers, tools in our roundup of <a href="@apps:best-cross-platform-clipboard-file-drop-apps">cross-platform file drop apps</a> avoid using cloud space at all.</p>

<h2>Step 4: Manage Google Photos Without Losing Memories</h2>
<p>In Photos, open the storage management view and review <strong>Large photos and videos</strong>, <strong>Blurry photos</strong>, and <strong>Screenshots</strong>. Long 4K clips are the largest offenders. Download keepers to your computer, then delete them online and empty the bin. In <strong>Backup settings</strong>, choose <strong>Storage saver</strong> for future uploads to reduce size at modest quality loss. Note that changing the setting does not recompress existing originals unless you use the compression option offered in the storage manager, so read the warning first. Videos and photos from older phones may duplicate, so check the date views carefully.</p>
<p>If you would rather keep originals at home, see our list of <a href="@apps:best-self-hosted-photo-backup-apps-immich-ente">self-hosted photo backup apps</a> such as Immich and Ente. Strip location data before sharing with our guide to <a href="@how-to:how-to-strip-exif-gps-location-metadata-photos">removing EXIF metadata from photos and videos</a>.</p>

<h2>Step 5: Handle WhatsApp and Device Backups</h2>
<p>Old phone backups linger long after you replace the device. In the storage manager, open <strong>Device backups</strong> and delete those for phones you no longer own. For WhatsApp, reduce the backup by excluding videos and cleaning large chats; our guide to <a href="@how-to:how-to-fix-whatsapp-google-drive-backup-stuck">fixing a stuck WhatsApp backup</a> explains where those settings live. Keep at least one recent backup of your current phone, and do not delete it just to save space.</p>

<h2>Step 6: Set Filters So It Stays Clean</h2>
<ol>
  <li>Search a noisy sender, click the filter icon in the search box, then <strong>Create filter</strong>.</li>
  <li>Choose <strong>Skip the Inbox</strong>, <strong>Delete it</strong>, or apply a label.</li>
  <li>Tick <strong>Also apply filter to matching conversations</strong> for existing mail.</li>
  <li>Set calendar reminders to run the <code>larger:10M</code> search monthly.</li>
</ol>
<p>Use an email alias for shopping and newsletters so your main inbox stays lean, and review connected apps occasionally. Account security matters too: enable two-step verification or passkeys, because a compromised account can be filled with junk or abused.</p>

<h2>When Paying Makes Sense</h2>
<p>If your archive is mostly irreplaceable family media and you dislike managing files, a small Google One plan is reasonable and shares across family members. Otherwise, a local drive plus occasional cleanup covers most households. Whatever you choose, never leave your only copy of important photos in a single place. Verify downloads open correctly before deleting online copies, and keep track of what you removed. A ten-minute monthly tidy is far easier than a panic when mail starts bouncing and backups silently stop.</p>
""",
[("Why is my Google storage full when I rarely use Drive?",
  "Gmail attachments, Google Photos videos, old device and WhatsApp backups, and hidden app data all share the same 15 GB. The storage manager shows which service is using the most."),
 ("How do I find the largest emails in Gmail?",
  "Search larger:10M, or combine it with older_than:1y. Review results, select all matching conversations, delete them, and then empty Trash and Spam."),
 ("Do deleted files free space immediately?",
  "No. Items in Gmail, Drive, or Photos Trash still count until you empty it or Google removes them after the retention period. Empty Trash after deleting."),
 ("Do files shared with me use my storage?",
  "No. Only files you own count against your quota. Deleting a shared file from your view does not free space."),
 ("Is it safe to delete hidden app data?",
  "It removes saved settings or backups for that app, so only delete data for apps you no longer use. Check first that you do not need it for restoring a phone or game."),
 ("What happens if my storage stays full?",
  "New mail may not arrive, uploads and backups stop, and after long periods of being over quota Google may remove content following notice. Clean up or upgrade to avoid that.")]),
]

EXTRA_EXC = {
 797: " It works on any recent Android version.",
 799: " Most fixes take under ten minutes.",
 800: " No paid tools are needed for any step.",
 801: " Nothing here requires a paid Google One plan.",
}
EXTRA_DESC = {
 800: " Every step works without paid software.",
 801: " Each step is safe and reversible until Trash is emptied.",
}
EXTRA_MD = {801: "Google storage almost full? Find large Gmail messages, clear Drive trash and hidden app data, shrink Photos backups and reclaim 15GB without Google One."}
EXTRA_HTML = {}

EXTRA_HTML[797] = """
<h2>Use a Chat Transfer When the Cloud Keeps Failing</h2>
<p>If the Drive upload refuses to finish, you can skip it entirely when both phones are in your hands. On the new phone, install WhatsApp and verify your number until the transfer option appears. On the old phone, open <strong>Settings &rarr; Chats &rarr; Transfer chats</strong> and scan the QR code shown on the new device. The data moves over a direct local Wi-Fi link, so your internet speed and Google quota do not matter. Keep both devices charged, within a few metres of each other, with Wi-Fi switched on and VPNs disabled, and leave WhatsApp open until the progress bar completes on both screens. Very large libraries can take a long time, so plan it when you can leave the phones undisturbed.</p>
<p>Transfer works best when both devices run recent Android versions and have enough free space for the whole chat archive. If it fails partway, restart both phones and try again with media excluded where that option is offered, then copy the WhatsApp media folder separately over USB. Moving from iPhone to Android or the reverse uses a different official path, so follow the in-app prompts for your platform pair and do not rely on unofficial conversion utilities.</p>
<h2>Troubleshooting Checklist Before You Give Up</h2>
<ol>
  <li>Confirm WhatsApp is updated on both devices and you are using the genuine app, not a modified build, which can lose backups and get accounts banned.</li>
  <li>Check that the Google Drive app is installed and signed in to the same account, then open it once so it refreshes its permissions.</li>
  <li>Verify the backup date in <strong>Chat backup</strong>. A date from months ago means automatic backups have been failing silently.</li>
  <li>Restart the phone, connect to a different Wi-Fi network, and run the manual backup with the app kept in the foreground.</li>
  <li>If the same backup fails everywhere, archive the Databases folder, then remove and re-add the Google account and try once more.</li>
</ol>
<div class="callout"><strong>Scam alert:</strong> no genuine support agent will ask for your six-digit registration code or encrypted backup key. Anyone requesting them is trying to take over your account. Turn on <strong>two-step verification</strong> under Settings &rarr; Account and add an email address for recovery before you migrate, so a lost SIM does not lock you out.</div>
<h2>What Gets Restored and What Does Not</h2>
<p>A normal restore brings back one-to-one chats, groups, and media captured in the backup. It will not bring back messages sent or received after the last backup, disappearing messages that already expired, or media you excluded, such as videos. Linked devices such as WhatsApp Web need to be linked again. Chat lock and app lock settings may need to be set up afresh. Spend a minute after restore opening your most important conversations and playing a voice note or video to confirm media is present, because some media downloads in the background and appears later.</p>
"""

EXTRA_HTML[798] = """
<h2>Track Down the Specific App That Feeds System Data</h2>
<p>Sometimes one app is quietly responsible. After noting your System Data figure, use your phone normally for a day, then check it again and compare against <strong>Settings &rarr; Battery</strong> to see which apps ran the most. Video editors, maps with offline regions, podcast players, and music apps are frequent offenders. Maps apps store entire regions for offline use, so open their offline map manager and delete areas you no longer visit. Podcast apps often keep every episode forever unless you set an automatic deletion rule. Video editors keep project caches and rendered previews that can reach several gigabytes; export finished projects and delete the drafts.</p>
<p>Siri, keyboard, and on-device intelligence features also download language models. If you do not use a feature, turning it off can release its assets after a restart, although iOS may keep them for a while. Developers and beta testers should note that beta releases tend to leave unusually large logs, so moving back to a stable release through a restore can shrink the number considerably.</p>
<h2>How to Read the Numbers Without Panicking</h2>
<p>iOS calculates storage categories lazily, and totals can disagree for a short period. A few realistic expectations help:</p>
<table>
  <thead><tr><th>Phone size</th><th>Typical System Data range</th><th>When to act</th></tr></thead>
  <tbody>
    <tr><td>64 GB</td><td>5 to 10 GB</td><td>Above 12 GB with low free space</td></tr>
    <tr><td>128 GB</td><td>8 to 15 GB</td><td>Above 20 GB</td></tr>
    <tr><td>256 GB and more</td><td>10 to 25 GB</td><td>Above 35 GB or steadily growing</td></tr>
  </tbody>
</table>
<p>These are rough guides, not limits set by Apple. The more free space a phone has, the less aggressively iOS purges caches, so a large number on a mostly empty 256 GB model is usually harmless. What matters is whether you can still install updates, take photos, and use apps. If you can, leave it alone.</p>
<h2>Protect Your Data While Cleaning</h2>
<p>Before deleting any app, confirm where its data lives. Banking apps usually re-verify your device after reinstall and may need your SIM and a one-time password. Authenticator apps can lose your two-factor codes if they are not backed up, which can lock you out of accounts, so export or enable sync first. Messaging apps should have a recent backup. Note apps that store content only on the device must be exported. Spending five minutes on this check is far cheaper than recovering lost data. After the cleanup, restart once more and leave the phone plugged in on Wi-Fi overnight so indexing and Photos analysis finish, then look at the storage screen again the next morning for the true result.</p>
"""

EXTRA_HTML[799] = """
<h2>Special Cases: Fiber Gateways, Mesh Systems and Apps</h2>
<p>Many fiber connections put two devices in the chain: the ONT that terminates the fiber and your own Wi-Fi router. The ONT often has its own page, sometimes at an address such as 192.168.100.1 or 192.168.1.1, while your router sits on another range. If you cannot reach the one you want, connect a laptop straight to that device with an Ethernet cable and set the adapter to automatic DHCP so it receives an address in the right subnet. Some ONTs restrict administrator functions to the provider, showing only status information to users. You can still read optical signal levels there, which helps when the internet drops.</p>
<p>Mesh systems such as Deco, Nest Wifi, and Eero frequently have no web interface at all and are managed only through a phone app. In that case opening 192.168.x.x will do nothing or show a minimal page, and that is expected. Use the vendor app signed in to the account that set the mesh up. If you lost access to that account, reset each node and set up the network again.</p>
<h2>Advanced Checks With the Command Line</h2>
<p>If the address responds to ping but the browser fails, test whether the web service is listening and which ports are open:</p>
<pre><code># Windows: test HTTP and HTTPS ports on the gateway
Test-NetConnection 192.168.1.1 -Port 80
Test-NetConnection 192.168.1.1 -Port 443
curl.exe -I http://192.168.1.1
# Show the hardware address of the gateway
arp -a 192.168.1.1</code></pre>
<p>A closed port 80 with an open 443 means only HTTPS is offered, so use <code>https://</code> and accept the local certificate. Some routers move the panel to a custom port such as 8080, written as <code>http://192.168.1.1:8080</code>. If both ports are closed, the web server may have crashed; power-cycle the router by unplugging it for thirty seconds, then retry. An unexpected MAC address on your gateway, or a login page that looks different from the one you remember, deserves caution, since a hijacked router or rogue access point can imitate the real one. Never enter your admin password on a page you reached through an emailed link.</p>
<h2>Document Your Network Once</h2>
<p>After you get back in, write down the gateway address, the admin username, the Wi-Fi names, the ISP connection type, and any port forwards. Store this in a password manager, not on a sticky note on the router. Export the configuration file if your model supports backup, so a future reset takes minutes instead of an evening. This small habit saves enormous time whenever something breaks or a new family member needs access.</p>
"""

EXTRA_HTML[800] = """
<h2>Isolate Network and DNS Related Page Failures</h2>
<p>Not every broken page is a crash. If you see network errors rather than Aw, Snap, the cause lies elsewhere. Confirm with a second browser. If Edge or Firefox also fails, look at DNS, proxy settings, or your router. Clear Chrome's own resolver cache at <code>chrome://net-internals/#dns</code> and flush Windows with <code>ipconfig /flushdns</code>. Check <strong>Settings &rarr; System &rarr; Open your computer's proxy settings</strong> and disable unexpected proxies, which some unwanted programs add.</p>
<h2>Check Shared Memory, Extensions Policies and Updates</h2>
<p>Visit <code>chrome://policy</code> to see whether any policy forces extensions or settings onto your browser. On a personal computer, unexpected policies often mean unwanted software installed a forced extension that keeps returning after you remove it. Uninstall the responsible program, then delete the related policy keys, or reinstall the browser after removing the software. Also check <code>chrome://version</code> and confirm you are not running a Canary or Beta build if stability matters to you; switching to Stable often solves recurring breakpoint errors.</p>
<pre><code># Look for Chrome policies set on this PC
reg query "HKLM\\SOFTWARE\\Policies\\Google\\Chrome" /s
reg query "HKCU\\SOFTWARE\\Policies\\Google\\Chrome" /s
# Watch memory while you browse
Get-Process chrome | Sort-Object WorkingSet -Descending | Select-Object -First 8 Id, @{{n="MB";e={{[int]($_.WorkingSet/1MB)}}}}</code></pre>
<h2>Keep Memory Pressure Low on 8 GB Machines</h2>
<p>A handful of habits prevent most out-of-memory crashes on modest laptops. Run one browser rather than several. Close video calls and editors when you research with dozens of tabs open. Replace heavy extensions with lighter ones, and keep the total number small. Turn on Memory Saver and add only the sites you truly need to the exception list. Avoid leaving live dashboards and streaming tabs open overnight. Check startup programs in Task Manager so background utilities do not eat memory before Chrome even starts. If crashes occur only when memory is near full, the fix is capacity and discipline, not settings.</p>
<h2>When to Report the Bug</h2>
<p>If a specific site or feature reliably crashes a clean profile with acceleration off on a healthy machine, it is probably a browser bug. Note the Chrome version, the exact error code, and the steps to reproduce, then report it through <strong>Help &rarr; Report an issue</strong>. Attach the crash ID from <code>chrome://crashes</code>. Clear reproduction steps get fixed far faster than vague complaints, and in the meantime you can use another browser for that one site.</p>
"""

EXTRA_HTML[801] = """
<h2>Understand Quality Settings and Compression Trade-offs</h2>
<p>Storage saver in Google Photos keeps images at a resolution suited to screens and modest prints, while videos are reduced to a lower maximum resolution. For most phone snapshots the difference is hard to notice, but professional photographers and anyone who prints large posters should keep originals elsewhere. Express options and limits change over time, so read the current descriptions in the settings screen before switching. A sensible pattern is to back up originals to a local drive and let the cloud hold the compressed copy for easy sharing.</p>
<h2>Shared Albums, Family Plans and Workspace Accounts</h2>
<p>Photos added to a shared album by others generally do not count against you unless you save them to your library. If you save them, they become your copies. Family members can share a paid plan, but each account still has its own content, so cleaning is individual. School or company Workspace accounts follow administrator limits, and you should not delete organizational data without permission. Ask your administrator about retention rules before bulk removal, since some messages may be kept for legal reasons.</p>
<h2>A Ten Minute Monthly Routine</h2>
<ol>
  <li>Open the storage manager and note the three numbers for Gmail, Drive, and Photos.</li>
  <li>Run <code>larger:10M older_than:6m</code> in Gmail, review, and delete.</li>
  <li>Sort Drive by quota use and remove anything you downloaded only temporarily.</li>
  <li>Check the large videos list in Photos and archive keepers locally.</li>
  <li>Empty Trash in all three services and confirm the total drops.</li>
</ol>
<div class="callout"><strong>Before deleting at scale:</strong> confirm that Takeout archives open and that videos play. Keep the export on a drive you can plug in, and label it with the date. If you later find you deleted something important, that archive is the only way back once the retention window has passed.</div>
<p>If you frequently run low, review why: perhaps an app auto-backs up screen recordings, or your camera defaults to 4K at sixty frames per second. Changing the camera to 1080p for everyday clips can cut future growth by more than half, which matters far more than any one-time cleanup. Also disable backup for folders like messaging app images if you do not want forwarded memes stored forever, and check the folders backed up list after every new phone setup.</p>
"""

for p in POSTS:
    i = p["id"]
    p["excerpt"] += EXTRA_EXC.get(i, "")
    p["description"] += EXTRA_DESC.get(i, "")
    p["metaDescription"] = EXTRA_MD.get(i, p["metaDescription"])
    p["html"] += EXTRA_HTML.get(i, "")

EXTRA2 = {}
EXTRA2[798] = """
<h2>When the Number Keeps Growing Again</h2>
<p>If System Data returns to the same high level within days, something is actively refilling it. Check <strong>Settings &rarr; General &rarr; Software Update</strong> first, because installing pending updates often fixes caching bugs. Then review apps installed or updated just before the growth began and remove them one at a time, watching the figure for a day after each removal. A VPN or content-blocking app that logs traffic, or a sync client stuck retrying a failed upload, can write continuously. Open each sync app and confirm uploads finish. If the problem survives a clean restore without reinstalling those apps, but returns when you add one of them back, you have found the culprit and can report it to the developer with the sizes you observed.</p>
<p>Finally, keep expectations realistic. No iPhone will show zero System Data, and chasing the last few gigabytes costs more time than it saves. Aim for enough free space to update iOS comfortably, usually around 10 GB, and let the system manage the rest.</p>
"""
EXTRA2[799] = """
<h2>Accessing the Router From a Phone Only</h2>
<p>If a phone is your only device, the same rules apply. Join the router's main Wi-Fi, switch off mobile data, and type the full address into the browser. Android may warn that the network has no internet; choose to stay connected. On iPhone, turn off Wi-Fi Assist under <strong>Settings &rarr; Cellular</strong> so it does not fall back to cellular and lose the local page. Many vendors also publish an official app that finds the router automatically, which avoids guessing addresses altogether. Download it only from the official app store and check the publisher name, because imitation router apps exist. If the app and browser both fail, restart the router once by unplugging it for thirty seconds and wait several minutes before trying again, since a stalled web service often recovers after a power cycle.</p>
<p>Lastly, if the page still refuses to load while the internet works normally, the provider may have locked local administration. Ask support whether your plan allows access or bridge mode, and request the credentials in writing. Keeping their reply helps if you later need to troubleshoot port forwarding or replace the hardware with your own router.</p>
"""
EXTRA2[800] = """
<h2>Linux and macOS Differences</h2>
<p>The same logic applies outside Windows. On macOS, check Activity Monitor for memory pressure, turn off acceleration in settings, and test a new profile. If crashes follow a system update, check for a Chrome update and remove third-party kernel or network extensions. On Linux, GPU driver combinations matter a great deal; try <code>--disable-gpu</code> from a terminal and watch the output for driver errors. Running Chrome from the terminal shows messages that the window hides:</p>
<pre><code>google-chrome --enable-logging=stderr --v=1 2&gt;&amp;1 | grep -i -E "crash|gpu|fatal"
dmesg | grep -i -E "oom|segfault|chrome" | tail -n 20</code></pre>
<p>A kernel message about the out-of-memory killer means the system, not Chrome alone, ran short, so add swap space or close other programs. Messages about segmentation faults in a specific library point to a damaged or incompatible package that you can reinstall through your package manager. Snap and Flatpak builds add their own sandbox layers, so testing the official package from Google helps separate packaging problems from browser bugs.</p>
<h2>Protect Your Passwords While Experimenting</h2>
<p>Before renaming profile folders or resetting anything, make sure passwords are safe in sync or exported to a password manager. Passwords saved only in a local profile cannot be recovered if the profile is damaged. Treat an exported password file as highly sensitive: import it, then delete it securely. If you are unsure whether sync is working, open your account's password page from another device and confirm recent entries appear. This simple check turns a risky repair into a safe one, and it takes less than a minute to do before you begin.</p>
"""
EXTRA2[801] = """
<h2>Find Space Hogs You Might Forget</h2>
<p>Google Forms file upload responses, old recorded meetings, and exported design files often sit unnoticed in Drive. Search Drive using the filters for <strong>type</strong> and <strong>modified</strong> to surface videos and archives older than a year. Meeting recordings in particular can be hundreds of megabytes each. Old Android backups of apps you no longer use also sit in the storage manager. If you collaborate with others, check files you created for past projects, ask whether anyone still needs them, then transfer ownership or delete. Ownership transfer moves the quota burden to the new owner, which is a fair way to hand over a project.</p>
<h2>Keep Email Deliverable While You Clean</h2>
<p>If mail has already started bouncing, act on the fastest wins first: empty Spam and Trash, then delete the largest twenty messages from a <code>larger:10M</code> search. That usually frees enough room to receive new mail within minutes to a few hours while you do the thorough cleanup later. Tell important contacts if messages may have bounced, and ask them to resend anything time sensitive such as tickets, invoices, or verification links. Check your recovery email and phone at the same time, so that a storage problem never turns into an access problem. Once you are comfortably below the limit, set a monthly reminder and you are unlikely to face this scramble again.</p>
"""
for p in POSTS:
    p["html"] += EXTRA2.get(p["id"], "")

EXTRA3 = {
800: """
<h2>Sandbox and Security Software on Managed PCs</h2>
<p>On work laptops, endpoint protection and data loss prevention agents sometimes hook browser processes and trigger access violations after an agent update. You usually cannot remove them yourself, so collect the crash code, the Chrome version, and the time of several crashes and give them to your IT team. Ask whether an agent update arrived just before the problem began. They can add a browser exclusion or update the agent, which is safer than disabling protection on your own.</p>
""",
801: """
<h2>Check Third-Party Apps With Access to Your Account</h2>
<p>Scanner apps, automation services, and backup tools you authorized once may still be writing files into Drive. Open your Google Account, go to <strong>Security</strong>, then review third-party apps and services with access. Remove any you no longer recognize or use. This stops silent growth and reduces the risk of someone misusing an old permission. Afterward, search Drive for folders created by those services and delete what you do not need. If a tool syncs your desktop or downloads folder to Drive, narrow it to only the folders you truly want in the cloud, since installers and temporary exports can consume gigabytes without you noticing.</p>
<p>Finally, remember that the goal is not a perfectly empty account but enough headroom for mail and backups to run unattended. Keeping two or three gigabytes free is a comfortable margin for most people, and it gives you time to react before anything stops working or a backup is silently skipped during a busy week.</p>
""",
}
for p in POSTS:
    p["html"] += EXTRA3.get(p["id"], "")

if __name__ == "__main__":
    run(POSTS)
