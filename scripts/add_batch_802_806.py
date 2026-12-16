from batch_common import *

S1 = "best-free-screenshot-capture-apps-sharex-flameshot-greenshot-snipaste"
S2 = "best-free-video-converter-compressor-apps-handbrake-shutter-encoder-avidemux"
S3 = "best-open-source-android-launcher-apps-lawnchair-olauncher-kvaesitso"
S4 = "best-android-app-store-alternatives-f-droid-aurora-obtainium-accrescent"
S5 = "best-open-source-2fa-authenticator-apps-aegis-ente-auth-2fas"

POSTS = [
mk(802, 10, APPS, DEEPAK, S1,
"Best Free Screenshot Apps: ShareX, Flameshot, Greenshot and Snipaste Compared",
"Best Free Screenshot Apps: ShareX, Flameshot & More Compared",
"Compare the best free screenshot apps for Windows, Linux and macOS: ShareX, Flameshot, Greenshot and Snipaste with scrolling capture, OCR and annotation tips.",
"best free screenshot app, sharex tutorial, flameshot linux wayland, greenshot windows, snipaste pin screenshot, scrolling screenshot windows 11, screenshot annotation tool, snipping tool alternative",
"Looking for a better screenshot tool than the built-in Snipping Tool? This comparison covers ShareX, Flameshot, Greenshot, and Snipaste across region and scrolling capture, annotation, OCR, pinning, automation, privacy, and platform support. You will learn which app suits bug reports, documentation, tutorials, and design review, how to configure hotkeys that replace Print Screen, how to auto save and name files, how to blur sensitive data safely, and how to stop uploads from leaking private information. Practical setup steps and a feature table help you choose within minutes.",
"The best free screenshot app depends on your job. ShareX is a powerful Windows automation engine with scrolling capture and OCR, Flameshot gives fast annotation across Linux, Windows, and macOS, Greenshot stays simple for office reports, and Snipaste pins captures on top for reference work. This guide compares them by capture modes, editing tools, privacy, and resource use, then shows hotkey setup, redaction rules, and naming templates. It also explains when the built-in Windows or macOS tools are enough.",
["Screenshot Apps", "ShareX", "Flameshot", "Greenshot", "Snipaste", "Productivity"],
"Four-stage screenshot workflow covering capture, annotation, redaction and sharing across free screenshot apps",
"SCREENSHOT TOOLS", "Best Free Screenshot", "Apps for Every Workflow",
"Capture, scroll, annotate, redact and pin with ShareX, Flameshot, Greenshot",
"and Snipaste, and choose the right tool for your operating system.",
[card("ShareX","Windows Powerhouse","Scrolling capture","Built-in OCR","Custom workflows"),
 card("Flameshot","Cross-Platform","In-place annotation","Pin and blur tools","Lightweight tray app"),
 card("Snipaste","Pin on Screen","Float captures on top","Color picker","Image history")],
"Screenshot Workflow From Capture to Safe Sharing",
"Choose the capture mode, annotate clearly, redact sensitive data, then share deliberately",
[step("1. Capture","Region, window, monitor","or scrolling page","Right Mode Chosen"),
 step("2. Annotate","Arrows, numbers, text","and highlight boxes","Clear Message"),
 step("3. Redact","Solid boxes over secrets,","strip metadata","Privacy Safe"),
 step("4. Share","Save with date template","or copy to clipboard","No Accidental Upload")],
"A solid fill box hides data reliably, while light blur can sometimes be reversed.",
f"""<p class="lead">The <strong>best free screenshot app</strong> is the one that matches your work. <strong>ShareX</strong> offers scrolling capture, OCR, and automation on Windows, <strong>Flameshot</strong> delivers fast in-place annotation on Linux, Windows, and macOS, <strong>Greenshot</strong> stays light and predictable for office reports, and <strong>Snipaste</strong> pins captures above other windows for reference. All can replace the built-in Snipping Tool for bug reports, tutorials, documentation, and design reviews. This comparison explains capture modes, editing tools, privacy risks, hotkey setup, and safe redaction so you can choose quickly and configure it once.</p>

<h2>Quick Comparison</h2>
<table>
  <thead><tr><th>App</th><th>Platforms</th><th>Standout strength</th><th>Best for</th></tr></thead>
  <tbody>
    <tr><td><strong>ShareX</strong></td><td>Windows</td><td>Scrolling capture, OCR, workflows</td><td>Power users and developers</td></tr>
    <tr><td><strong>Flameshot</strong></td><td>Linux, Windows, macOS</td><td>Annotate while selecting</td><td>Cross-platform teams</td></tr>
    <tr><td><strong>Greenshot</strong></td><td>Windows (paid on macOS)</td><td>Simple editor, export targets</td><td>Office documentation</td></tr>
    <tr><td><strong>Snipaste</strong></td><td>Windows, macOS, Linux</td><td>Pin images on screen</td><td>Design and data entry</td></tr>
  </tbody>
</table>
<p>Licensing and pricing can change, so check each official site before installing. ShareX, Flameshot, and Greenshot are open source; Snipaste is free for personal use with an optional paid tier. Always download from the official project page or a trusted package manager.</p>

<h2>ShareX: Capture, Automate and Extract Text</h2>
<p>ShareX is the most feature-rich choice on Windows. It captures regions, windows, monitors, and long scrolling pages, records short GIF or MP4 clips, runs optical character recognition, and chains after-capture actions. For example, a region capture can automatically save to a dated folder, copy to the clipboard, and open the editor.</p>
<ol>
  <li>Install from the official site or with <code>winget install ShareX.ShareX</code>.</li>
  <li>Open <strong>Hotkey settings</strong> and bind <code>Print Screen</code> to region capture and <code>Ctrl + Print Screen</code> to full screen.</li>
  <li>In <strong>Task settings &rarr; Save</strong>, set a naming pattern such as <code>%y-%mo-%d_%h-%mi-%s</code>.</li>
  <li>Under <strong>After capture tasks</strong>, enable <em>Copy image to clipboard</em> and <em>Save image to file</em>.</li>
  <li>Disable upload destinations unless you really want them.</li>
</ol>
<p>Scrolling capture is found under <strong>Capture &rarr; Scrolling capture</strong>. Scroll speed and delay settings matter on heavy web pages, and some sticky headers repeat in the result, which you can crop afterward. OCR is useful for copying error messages from images, though it is worth proofreading the output for confused characters such as zero and the letter O.</p>

<h2>Flameshot: Fast Annotation on Every Desktop</h2>
<p>Flameshot shows editing tools around your selection as you drag it, so you can draw an arrow or number steps before saving. It is excellent for quick explanations in chat and issue trackers. Install with your package manager on Linux, for example <code>sudo apt install flameshot</code>, or from the project releases on other systems.</p>
<p>Linux users on Wayland need a working screenshot portal. If capture fails or shows a black screen, install the portal package for your desktop environment and try launching with <code>flameshot gui</code>. Bind that command to a keyboard shortcut in your desktop settings, because global hotkeys on Wayland are controlled by the compositor rather than by apps. On Windows, run it from the tray and assign <code>Print Screen</code> in its configuration, turning off the Windows setting that opens Snipping Tool with that key under <strong>Settings &rarr; Accessibility &rarr; Keyboard</strong>.</p>

{fig(S1, "Screenshot workflow from capture mode selection to annotation, redaction and safe sharing with free screenshot apps", "Capture, annotate, redact, and share deliberately.")}

<h2>Greenshot: Simple and Predictable</h2>
<p>Greenshot suits people who want the same four or five actions every day. After capturing, it offers destinations such as the editor, clipboard, file, printer, or an Office document. The editor provides shapes, text, numbered counters, highlighting, and obfuscation. It uses very little memory and behaves consistently in office environments. Development has been slower than some alternatives, so verify that the current version works with your display scaling. If you use mixed DPI monitors, test a capture across screens before relying on it.</p>

<h2>Snipaste: Keep Captures Visible While You Work</h2>
<p>Snipaste's signature feature is pinning: press the capture hotkey, then pin the selection as a small always-on-top window. You can zoom, rotate, adjust transparency, and hide it. This is wonderful when copying figures from a report into a spreadsheet or comparing two designs. It also includes a color picker and a history of past snips. Designers may pair it with tools from our list of <a href="@apps:best-free-screen-color-picker-ruler-ocr">free screen color picker and ruler utilities</a>.</p>

<h2>When the Built-In Tools Are Enough</h2>
<p>Windows 11 <strong>Snipping Tool</strong> handles region, window, full screen, basic markup, and text extraction with <code>Win + Shift + S</code>. macOS offers <code>Shift + Command + 4</code> and <code>5</code> with a toolbar, delays, and video capture. GNOME and KDE include capable capture utilities too. If you take a screenshot twice a week, you do not need anything extra. Install a third-party app when you need scrolling capture, automated naming, batch effects, pinning, or repeatable documentation.</p>

<h2>Redact Sensitive Information Properly</h2>
<p>Screenshots often expose email addresses, API keys, order numbers, and faces. Light pixelation or blur can sometimes be reconstructed, especially with fixed fonts, so use a <strong>solid opaque rectangle</strong> for secrets. Crop out unrelated tabs and notifications, and switch on Focus or Do Not Disturb before recording. Check the status bar for battery percentages, SSIDs, or file paths containing your name. If you publish photos or captures with location data, strip it first using the method in our guide to <a href="@how-to:how-to-strip-exif-gps-location-metadata-photos">removing EXIF metadata</a>.</p>
<div class="callout"><strong>Privacy tip:</strong> treat any upload button with care. A public image host link can be guessed or indexed. Prefer saving locally, then share through an encrypted channel or a private team drive.</div>

<h2>Build a Documentation Workflow</h2>
<p>For tutorials, consistency beats features. Set one capture size, one arrow color, and one font. Use numbered markers for steps, and name files after the step, such as <code>03-enable-sandbox.png</code>. Keep originals so you can re-annotate after UI changes. Compress PNG files before publishing; our review of <a href="@apps:best-free-batch-image-compressor-webp-converter">batch image compressors and WebP converters</a> can shrink them dramatically. For longer explanations, consider recording with a tool from our list of <a href="@apps:best-open-source-screen-recording-obs-alternatives">screen recording alternatives to OBS</a>.</p>
<table>
  <thead><tr><th>Task</th><th>Recommended tool</th><th>Why</th></tr></thead>
  <tbody>
    <tr><td>Bug report to developers</td><td>Flameshot or ShareX</td><td>Quick arrows and numbering</td></tr>
    <tr><td>Full web page capture</td><td>ShareX or browser DevTools</td><td>Reliable scrolling</td></tr>
    <tr><td>Office handbook</td><td>Greenshot</td><td>Direct Office export</td></tr>
    <tr><td>Reference while typing</td><td>Snipaste</td><td>Pinned overlays</td></tr>
  </tbody>
</table>

<h2>Performance, Hotkeys and Troubleshooting</h2>
<p>If a hotkey does nothing, another program has probably claimed it. Close cloud clients, which often grab Print Screen, or assign a different combination. If captures are blank in protected video players, that is intentional content protection and cannot be bypassed by screenshot tools. On high DPI displays, check scaling settings so lines look sharp. Portable editions are available for some tools, useful on locked-down machines where installers are blocked, though you should follow your organization's software policy. Disable start-on-boot if you only need a tool occasionally, and use the built-in one the rest of the time.</p>

<h2>Verdict</h2>
<p>Choose ShareX if you want maximum power on Windows, Flameshot for a consistent cross-platform experience, Greenshot for unfussy office screenshots, and Snipaste for pinned reference work. Many people keep two installed: one for annotation and one for scrolling capture. Whatever you choose, configure the hotkey, naming template, save folder, and upload settings on day one. That small investment turns screenshots from scattered desktop clutter into a searchable, private record you can rely on.</p>

<h2>Capturing Tricky Content</h2>
<p>Some screens resist normal capture. Context menus close when a hotkey steals focus, so use a delayed capture: ShareX offers a capture delay under task settings, and Flameshot can be launched with <code>flameshot gui -d 3000</code> to wait three seconds. Tooltips and drop-down lists are easiest to catch with a delay as well. For a whole web page, browser developer tools can export a full page image without any extension: open DevTools, press <code>Ctrl + Shift + P</code>, and run the command <em>Capture full size screenshot</em>. That method avoids sticky header repetition that scrolling capture sometimes produces.</p>
<pre><code># Flameshot command line examples
flameshot gui -p ~/Pictures/Shots
flameshot full -c        # copy whole desktop to clipboard
flameshot screen -n 1 -p ~/Pictures</code></pre>
<p>Multi-monitor setups with different scaling can shift coordinates, so test once with a window spanning both screens. On Linux, a compositor setting or portal permission may prompt each time; approve it, and remember that Wayland intentionally prevents apps from reading the screen without consent.</p>

<h2>Organizing and Finding Old Captures</h2>
<p>A year of screenshots becomes unsearchable fast. Save to year and month subfolders, which ShareX supports through naming patterns in the folder path. Delete throwaway captures weekly, and move reference images into a notes app where they can be titled and tagged. Desktop search tools can find files by name instantly, and OCR at capture time gives you text you can paste into the note beside the image. If you sync the folder to the cloud, check that it does not include sensitive captures such as recovery codes or bank balances, and exclude those folders from sync. A tidy, dated archive saves you the time of retaking screenshots whenever a client or teammate asks for evidence from last month.</p>
""",
[("What is the best free screenshot tool for Windows 11?",
  "ShareX is the most capable free choice, with scrolling capture, OCR, and automation. Greenshot is simpler, and the built-in Snipping Tool is enough for occasional captures."),
 ("Can these apps take scrolling screenshots?",
  "ShareX supports scrolling capture on Windows. Browser developer tools can also capture full pages. Results vary with sticky headers and lazy loaded content."),
 ("Does Flameshot work on Wayland?",
  "Yes on many desktops, but it depends on a screenshot portal and the compositor. Install the portal package and bind the flameshot gui command to a shortcut in system settings."),
 ("Is blurring enough to hide sensitive data?",
  "Not always. Weak blur or pixelation can sometimes be reversed. Use a solid opaque box for passwords, keys, and account numbers, and crop unrelated content."),
 ("How do I replace the Print Screen key behaviour?",
  "Turn off the Windows option that opens Snipping Tool with Print Screen, then assign that key inside your preferred app. Close other programs that may have claimed it."),
 ("Are screenshot apps safe to use?",
  "Official builds of well-known open source tools are generally safe. Download only from the project site or a trusted package manager, and check upload settings so nothing is shared automatically.")]),

mk(803, 11, APPS, SIMNAN, S2,
"Best Free Video Converter and Compressor Apps: HandBrake, Shutter Encoder and Avidemux",
"Best Free Video Converter & Compressor Apps Compared (2026)",
"Compare free video converters: HandBrake, Shutter Encoder and Avidemux. Shrink MP4 files, pick H.264, H.265 or AV1, keep quality and avoid watermark traps.",
"best free video converter, handbrake settings 1080p, shrink video file size, shutter encoder tutorial, avidemux lossless cut, h265 vs av1 compression, compress video for whatsapp email, video converter without watermark",
"Need to shrink a large video without a watermark or a subscription? This guide compares HandBrake, Shutter Encoder, and Avidemux, plus raw FFmpeg, for converting, compressing, trimming, and fixing files. You will learn which codec to choose between H.264, H.265, and AV1, how Constant Quality settings work, what hardware encoders trade for speed, how to keep subtitles and audio tracks, and how to reach a target size for email or messaging. Ready to use presets, a comparison table, and troubleshooting steps for stuttering output are included.",
"The best free video converter for most people is HandBrake, which compresses almost anything to MP4 or MKV using constant quality settings. Shutter Encoder adds a friendly interface for many professional formats and trimming tasks, and Avidemux cuts and joins without re-encoding. This comparison explains codecs, bitrate and quality choices, hardware acceleration, target size calculation, and subtitle handling. It also gives ready presets for phones, web uploads, and archiving, and warns about converter sites that add watermarks, bundled software, or privacy risks.",
["Video Converter", "HandBrake", "Shutter Encoder", "Avidemux", "Compression", "FFmpeg"],
"Four-stage video compression workflow covering source inspection, codec choice, quality settings and verification",
"VIDEO CONVERTERS", "Best Free Video Tools", "Convert and Compress",
"Shrink large videos with HandBrake, Shutter Encoder and Avidemux using the",
"right codec and quality setting, with no watermarks or paid plans.",
[card("HandBrake","Compression King","Constant quality slider","Batch queue","Presets for devices"),
 card("Shutter Encoder","Format Toolbox","Many input formats","Trim and crop","Friendly drag and drop"),
 card("Avidemux","Lossless Cuts","Cut without re-encode","Join matching clips","Simple filters")],
"Video Compression Decision Pipeline",
"Inspect the source, choose codec and quality, encode, then check the result",
[step("1. Inspect","Note resolution, codec,","frame rate and audio","Know the Source"),
 step("2. Choose Codec","H.264 for reach, H.265 or","AV1 for smaller files","Right Compatibility"),
 step("3. Set Quality","Constant quality RF, not","a guessed bitrate","Balanced Size"),
 step("4. Verify","Play key scenes, check","sync and file size","Keep the Original")],
"Constant quality encoding gives better results than guessing a bitrate for every clip.",
f"""<p class="lead">The <strong>best free video converter</strong> for most people is <strong>HandBrake</strong>, which compresses almost any file into MP4 or MKV with a single quality slider. <strong>Shutter Encoder</strong> offers a friendly toolbox for dozens of formats and editing tasks, and <strong>Avidemux</strong> trims and joins clips without losing quality. This guide explains H.264, H.265, and AV1 choices, Constant Quality settings, hardware encoding trade-offs, target file sizes for email or WhatsApp, and subtitle handling, with ready presets, a comparison table, and fixes for stuttering or out of sync output.</p>

<h2>Comparison at a Glance</h2>
<table>
  <thead><tr><th>Tool</th><th>Platforms</th><th>Strength</th><th>Limitation</th></tr></thead>
  <tbody>
    <tr><td><strong>HandBrake</strong></td><td>Windows, macOS, Linux</td><td>Excellent compression, batch queue</td><td>Always re-encodes video</td></tr>
    <tr><td><strong>Shutter Encoder</strong></td><td>Windows, macOS, Linux</td><td>Many formats and utilities</td><td>Busy interface at first</td></tr>
    <tr><td><strong>Avidemux</strong></td><td>Windows, macOS, Linux</td><td>Lossless cuts and copy mode</td><td>Older design, fewer presets</td></tr>
    <tr><td><strong>FFmpeg</strong></td><td>All</td><td>Full control and scripting</td><td>Command line only</td></tr>
  </tbody>
</table>
<p>All four are free to use. Check each project's official page for the current version and license, and avoid lookalike download sites that bundle unwanted software.</p>

<h2>Choose the Right Codec First</h2>
<p><strong>H.264</strong> plays on almost everything, including old TVs and phones, so it is the safe choice when you do not know the viewer's device. <strong>H.265 (HEVC)</strong> often delivers similar visual quality at noticeably smaller size, but some browsers and older devices struggle to play it. <strong>AV1</strong> compresses even better and is royalty free, yet software encoding is slow and decoding support depends on hardware age. Our deeper comparison of <a href="@tech:av1-vs-hevc-h265-vs-vvc-video-codec">AV1, HEVC, and VVC codecs</a> explains the trade-offs. The container matters too: MP4 is widely compatible, while MKV supports more subtitle and audio track types.</p>

<h2>HandBrake: The Everyday Compressor</h2>
<ol>
  <li>Open HandBrake and drag your video in.</li>
  <li>Pick a preset such as <strong>Fast 1080p30</strong> as a starting point.</li>
  <li>On the <strong>Video</strong> tab choose the encoder and use <strong>Constant Quality</strong>. For H.264, RF 20 to 23 is a sensible range for 1080p; H.265 often looks good around RF 22 to 26. Lower numbers mean higher quality and bigger files.</li>
  <li>Keep <em>Framerate</em> as <em>Same as source</em> to avoid judder.</li>
  <li>On <strong>Audio</strong>, choose AAC at 128 to 160 kbps for stereo, or pass through the original track.</li>
  <li>Add subtitles as soft tracks, or burn them in only if the player cannot show them.</li>
  <li>Use <strong>Add to Queue</strong> to process several files overnight.</li>
</ol>
<p>Run a short test with the preview feature on the hardest scene, such as fast motion or dark grain, before encoding the full file. Enabling a slower encoder preset such as <em>medium</em> or <em>slow</em> improves compression efficiency at the cost of time.</p>

{fig(S2, "Video compression decision pipeline from source inspection to codec choice, constant quality settings and verification", "Inspect, choose a codec, set quality, then verify before deleting the original.")}

<h2>Hardware Encoding: Speed Versus Efficiency</h2>
<p>NVIDIA NVENC, Intel Quick Sync, and AMD VCE encoders are many times faster than CPU encoding and keep your computer responsive. At the same file size, software encoders usually retain more detail, especially in dark or grainy footage. Use hardware encoding for quick shares, screen recordings, and gameplay clips, and software encoding when the file is an archive you will keep for years. If your GPU encoder option is missing, update the graphics driver and check that the laptop is not running on the integrated chip only.</p>

<h2>Shutter Encoder: A Practical Toolbox</h2>
<p>Shutter Encoder wraps powerful open-source engines in a drag and drop interface. You can convert to professional editing formats, extract audio, crop, trim, add timecode, and create image sequences. Choose a function from the list, set options, and press Start. It is handy when a camera produces files your editor dislikes, or when you need ProRes or DNxHR for smooth timeline editing. For full editing features, see our comparison of <a href="@apps:best-free-video-editors-without-watermark">free video editors without watermarks</a>.</p>

<h2>Avidemux: Cut Without Quality Loss</h2>
<p>If you only want to remove intro or ending footage, do not re-encode. Open the file in Avidemux, set <strong>Video Output</strong> and <strong>Audio Output</strong> to <em>Copy</em>, select an MP4 or MKV muxer, mark the start with <code>[</code> and end with <code>]</code>, and save. Cuts must land on keyframes, so navigate with the up and down arrow keys that jump between them. If your cut starts with a frozen or garbled frame, move to the previous keyframe.</p>

<h2>Useful FFmpeg Commands</h2>
<p>Command line users can automate everything. These cover the most common jobs:</p>
<pre><code># Compress to H.264 with constant quality
ffmpeg -i input.mov -c:v libx264 -crf 22 -preset medium -c:a aac -b:a 128k output.mp4

# Smaller H.265 file, tagged for Apple players
ffmpeg -i input.mp4 -c:v libx265 -crf 26 -tag:v hvc1 -c:a copy output_hevc.mp4

# Lossless trim from 1:00 for 90 seconds
ffmpeg -ss 00:01:00 -i input.mp4 -t 90 -c copy clip.mp4

# Scale to 720p while keeping aspect ratio
ffmpeg -i input.mp4 -vf scale=-2:720 -c:a copy small.mp4</code></pre>

<h2>Hit a Target File Size</h2>
<p>For email or messaging limits, calculate the bitrate. A rough formula is <em>total kilobits per second = target size in megabytes &times; 8192 &divide; duration in seconds</em>. Subtract about 128 for audio to get the video bitrate. For a two minute clip and 25 MB, that gives around 1700 kbps total. Use two-pass encoding in HandBrake with that average bitrate, and reduce resolution to 720p if quality looks blocky. Messaging apps often recompress videos anyway, so send as a document when you need the original quality preserved.</p>
<table>
  <thead><tr><th>Goal</th><th>Suggested setup</th></tr></thead>
  <tbody>
    <tr><td>Phone and TV playback</td><td>MP4, H.264, RF 22, AAC 128</td></tr>
    <tr><td>Long term archive</td><td>MKV, H.265 or AV1, slow preset</td></tr>
    <tr><td>Quick screen recording share</td><td>Hardware H.264, 720p or 1080p</td></tr>
    <tr><td>Editing in an NLE</td><td>ProRes or DNxHR via Shutter Encoder</td></tr>
  </tbody>
</table>

<h2>Common Problems and Fixes</h2>
<ul>
  <li><strong>Audio out of sync:</strong> variable frame rate sources such as phone or screen recordings cause it. Set constant frame rate in HandBrake.</li>
  <li><strong>Washed out colors:</strong> HDR footage needs tone mapping to SDR; HandBrake can do this automatically on recent versions, so update it.</li>
  <li><strong>Huge output:</strong> quality setting too low a number, or you converted an already compressed file. Re-encoding cannot restore lost detail.</li>
  <li><strong>Stutter on TV:</strong> use H.264 level 4.1 and a standard frame rate.</li>
</ul>
<div class="callout"><strong>Privacy and safety:</strong> avoid online converters for personal footage. You upload private video to an unknown server, and some add watermarks or bundled installers. Local tools keep files on your own machine.</div>
<p>Keep the original until you have checked the new file from start to end, then archive it with a plan such as our <a href="@how-to:how-to-follow-3-2-1-encrypted-backup-strategy-for-family">3-2-1 backup strategy</a>. If you also manage large photo libraries, a <a href="@apps:best-free-batch-image-compressor-webp-converter">batch image converter</a> handles stills the same way.</p>

<h2>Batch Processing and Automation</h2>
<p>If you record lectures or meetings often, build a repeatable pipeline. In HandBrake, configure one file, save the settings as a custom preset, then drag a whole folder into the queue and apply that preset to all. Shutter Encoder can watch folders so that files dropped in are converted automatically. With FFmpeg, a short script processes every file in a directory and writes outputs elsewhere, leaving sources untouched.</p>
<pre><code># PowerShell: convert every MOV in a folder to H.264 MP4
Get-ChildItem *.mov | ForEach-Object {{
  ffmpeg -i $_.FullName -c:v libx264 -crf 22 -preset medium -c:a aac "done\\$($_.BaseName).mp4"
}}</code></pre>
<p>Schedule long jobs overnight and disable sleep for the duration. Watch temperatures on thin laptops, because software encoding pushes all cores hard for hours. If fans roar, use a hardware encoder or a lighter preset.</p>

<h2>Verdict</h2>
<p>Install HandBrake first; it solves most compression needs. Add Shutter Encoder when you need unusual formats or quick edits, and Avidemux for lossless trims. Learn two FFmpeg commands for automation. With the right codec and a constant quality setting you can often cut a phone video to a fraction of its size with little visible change, without paying anything or sharing your files with a website. Always compare a few representative frames at full screen before deleting anything.</p>
""",
[("Which free video converter keeps the best quality?",
  "HandBrake with software encoding and a slow preset gives excellent quality for its size. For cutting without any quality loss use Avidemux or FFmpeg stream copy."),
 ("What RF value should I use in HandBrake?",
  "For 1080p H.264 start around RF 20 to 23, and for H.265 around RF 22 to 26. Lower numbers give better quality and larger files. Test a short difficult scene first."),
 ("Is H.265 better than H.264?",
  "H.265 usually gives smaller files at similar quality but is less universally supported and slower to encode. Use H.264 when compatibility matters most."),
 ("Why is my converted video out of sync?",
  "The source probably has a variable frame rate. Set HandBrake to constant frame rate or convert with a fixed rate in FFmpeg."),
 ("Can I compress video without a watermark for free?",
  "Yes. HandBrake, Shutter Encoder, Avidemux, and FFmpeg do not add watermarks. Avoid online converters and lookalike installers."),
 ("How do I make a video small enough to email?",
  "Calculate a target bitrate from file size and duration, use two-pass encoding, and lower resolution to 720p if needed. Or share a link from private cloud storage.")]),

mk(804, 12, APPS, ADITYA, S3,
"Best Open Source Android Launcher Apps: Lawnchair, Olauncher and Kvaesitso",
"Best Open Source Android Launchers: Lawnchair, Olauncher & More",
"Compare open source Android launchers: Lawnchair, Olauncher, Kvaesitso and KISS. Ad-free home screens with privacy, gestures, backup and battery saving tips.",
"best open source android launcher, lawnchair launcher, olauncher minimalist, kvaesitso search launcher, kiss launcher, android launcher no ads, set default launcher android, launcher battery usage",
"Stock launchers push ads, news feeds, and clutter onto many Android phones. This guide compares four open source alternatives, Lawnchair, Olauncher, Kvaesitso, and KISS Launcher, for privacy, speed, gestures, search, widgets, and backup. You will learn how to set a new default launcher, keep gesture navigation working, reduce screen time with a minimalist layout, move your setup to a new phone, and solve common issues like broken recents animations or disabled widgets. A feature table helps you pick the right one for your phone and habits.",
"Open source Android launchers give you an ad-free home screen that you control. Lawnchair looks close to Pixel with deep customization, Olauncher strips everything to text for focus, Kvaesitso puts search at the center, and KISS stays tiny and instant. This guide compares privacy, gestures, widgets, backup, and compatibility, then walks through setting the default launcher and fixing typical problems. It also explains permissions to check, why some features need extra access, and when to stay on the stock launcher.",
["Android Launcher", "Lawnchair", "Olauncher", "Kvaesitso", "FOSS", "Privacy"],
"Four-stage launcher setup workflow covering install, default selection, gestures and backup on Android",
"ANDROID LAUNCHERS", "Best Open Source Home", "Screens Without Ads",
"Compare Lawnchair, Olauncher, Kvaesitso and KISS for privacy, speed, gestures",
"and focus, then set one as default and back up your layout.",
[card("Lawnchair","Pixel-Style Power","Icon packs and grid","At a Glance style","Deep customization"),
 card("Olauncher","Minimal Focus","Text-only home","Few favorite apps","Less screen time"),
 card("Kvaesitso","Search First","Search apps and files","Widgets on demand","Privacy minded")],
"Android Launcher Setup and Backup Pipeline",
"Install safely, set default, tune gestures and permissions, then export your setup",
[step("1. Install","Use F-Droid or the","official project release","Trusted Build"),
 step("2. Set Default","Settings, Apps, Default","apps, Home app","Launcher Active"),
 step("3. Tune","Gestures, grid, icons and","permissions review","Fits Your Habits"),
 step("4. Back Up","Export settings to file","before updates","Easy Restore")],
"Grant only the permissions a feature truly needs, and revoke any you stop using.",
f"""<p class="lead">The <strong>best open source Android launcher</strong> depends on how you use your phone. <strong>Lawnchair</strong> looks like a Pixel launcher with far more options, <strong>Olauncher</strong> reduces the home screen to a few words for focus, <strong>Kvaesitso</strong> makes search the center of everything, and <strong>KISS</strong> stays tiny and instant on older phones. All avoid ads and news feeds. This comparison covers privacy, gestures, widgets, backup, battery use, and default app setup, plus fixes for common problems such as broken animations, missing widgets, or a launcher that keeps resetting.</p>

<h2>Comparison Table</h2>
<table>
  <thead><tr><th>Launcher</th><th>Style</th><th>Best feature</th><th>Good for</th></tr></thead>
  <tbody>
    <tr><td><strong>Lawnchair</strong></td><td>Classic grid</td><td>Pixel look with tuning</td><td>Most people</td></tr>
    <tr><td><strong>Olauncher</strong></td><td>Text minimal</td><td>Distraction control</td><td>Focus seekers</td></tr>
    <tr><td><strong>Kvaesitso</strong></td><td>Search centered</td><td>Unified search and widgets</td><td>Keyboard users</td></tr>
    <tr><td><strong>KISS</strong></td><td>Search bar and list</td><td>Very light and fast</td><td>Old or low-RAM phones</td></tr>
  </tbody>
</table>
<p>Features and Android version support change with each release, so read the project pages before installing. Get builds from F-Droid, the developer's GitHub releases, or a reputable store, and avoid modified APKs from unknown sites.</p>

<h2>Lawnchair: Familiar but Flexible</h2>
<p>Lawnchair is built on the Android open source launcher code, so it feels natural to anyone coming from a Pixel. You can change grid size, icon size, icon packs, folder behavior, search bar style, and whether the app drawer shows suggestions. It supports widgets and home screen pages, and its settings can be backed up to a file. Some integrations, such as recents animations with gesture navigation, depend on the Android version and may require extra setup on certain devices, so check the release notes for your phone model. If you like rich widget dashboards, our list of <a href="@apps:best-android-productivity-widget-calendar-apps">productivity widget and calendar apps</a> pairs well.</p>

<h2>Olauncher: Calm by Design</h2>
<p>Olauncher replaces icons with plain text and shows only the handful of apps you choose. Swipe up for a searchable list and use gestures for frequent actions. The goal is friction: you stop opening apps out of habit because they are not staring at you. Set up it like this:</p>
<ol>
  <li>Install and set it as the default home app.</li>
  <li>Long-press an empty slot to choose a favorite, limited to essentials such as Phone, Messages, Camera, and Maps.</li>
  <li>Assign swipe left and right to two useful tools.</li>
  <li>Enable a hidden apps list for tempting apps, then pair it with digital wellbeing timers.</li>
</ol>
<p>For more structured limits, see our review of <a href="@apps:best-screen-time-app-blocker-focus-apps-android">screen time and app blocker apps</a>. A minimalist launcher helps, but it does not replace honest limits.</p>

{fig(S3, "Android launcher setup pipeline from trusted install to default selection, gesture tuning and settings backup", "Install a trusted build, set it as default, tune it, and back it up.")}

<h2>Kvaesitso: Search First</h2>
<p>Kvaesitso centers on a search field that finds apps, contacts, files, calendar entries, unit conversions, and web queries in one place. Widgets sit on a scrollable page. It appeals to people who type faster than they swipe. Because unified search needs permissions such as contacts, calendar, and files, grant only the sources you actually want. If you also need to search files deeply on a desktop, compare our list of <a href="@apps:best-open-source-local-file-search-apps">local file search apps</a>.</p>

<h2>KISS Launcher: Small and Quick</h2>
<p>KISS shows recent and favorite items and a search bar. It uses little memory, which makes a visible difference on phones with 3 or 4 GB of RAM. Its design is deliberately plain: type two letters and launch. It suits people who do not want to organize folders at all.</p>

<h2>How to Set a New Default Launcher</h2>
<p>After installing, press Home and choose <em>Always</em> if Android asks. Otherwise open <strong>Settings &rarr; Apps &rarr; Default apps &rarr; Home app</strong> (the path varies slightly by brand) and select the launcher. Some manufacturers such as Xiaomi may revert to the stock launcher after updates or restrict gesture navigation with third-party launchers. If gestures stop working, switch to three-button navigation temporarily or check for an update. To go back, choose the stock launcher in the same menu; uninstalling the third-party app also restores the default.</p>

<h2>Permissions and Privacy Checklist</h2>
<ul>
  <li><strong>Notification access</strong> is only needed for dots or notification previews. Skip it if you do not want them.</li>
  <li><strong>Accessibility service</strong> is sometimes requested for double tap to lock. It is powerful, so enable it only for trusted apps and disable it if unused.</li>
  <li><strong>Internet permission:</strong> verify whether the launcher connects for wallpapers, weather, or search suggestions, and use app info or a firewall to block what you do not want.</li>
  <li><strong>Usage access</strong> powers suggestions; it reveals your app habits to the launcher.</li>
</ul>
<div class="callout"><strong>Tip:</strong> a launcher sees what you tap all day. Prefer open source projects with active maintenance, and review permissions again after major updates.</div>

<h2>Battery and Performance Expectations</h2>
<p>A launcher itself uses very little battery. Widgets that refresh constantly, live wallpapers, and weather updates use far more. If drain rises after switching, open <strong>Settings &rarr; Battery</strong> and check the launcher's share. Exempting it from aggressive battery optimization can stop it being killed and restarting, which causes a flash of the wallpaper when you go home. Our article on <a href="@how-to:how-to-fix-android-notifications-delayed-until-unlocking">delayed Android notifications</a> explains how battery managers interfere with apps.</p>

<h2>Back Up and Move Your Setup</h2>
<p>Use the backup or export function and store the file in cloud or computer storage. When moving to a new phone, install the same launcher, restore the file, and add widgets again, since widget contents often do not transfer. Keep a screenshot of the old home screen as a fallback. Icon packs and fonts must be installed separately before restore or the layout may show default icons.</p>

<h2>Troubleshooting</h2>
<table>
  <thead><tr><th>Problem</th><th>Likely cause</th><th>Fix</th></tr></thead>
  <tbody>
    <tr><td>Home opens stock launcher</td><td>Default reset by update</td><td>Set Home app again</td></tr>
    <tr><td>Widgets disappear</td><td>Battery optimization</td><td>Allow unrestricted background use</td></tr>
    <tr><td>Jerky back gesture</td><td>Manufacturer restriction</td><td>Update or use button navigation</td></tr>
    <tr><td>Slow app drawer</td><td>Too many apps and icon pack</td><td>Use default icons, hide unused apps</td></tr>
  </tbody>
</table>

<h2>Verdict</h2>
<p>Choose Lawnchair for a polished everyday home, Olauncher if your phone owns your attention, Kvaesitso if you search more than you swipe, and KISS for old hardware. Try each for a week, keep the stock launcher installed as a safety net, and remove permissions you never use. You can switch back at any time, so experimenting costs nothing but a few minutes of setup. The right launcher is the one that makes you open fewer apps by accident and reach the important ones faster.</p>

<h2>Design a Home Screen That Saves Time</h2>
<p>Whatever launcher you choose, layout matters more than features. Keep the first screen to the apps you open several times a day, ideally within thumb reach at the bottom. Put rarely used utilities in a single folder or rely on search. Use one or two widgets with real value, such as a calendar agenda or a note list, and avoid duplicating information that already appears in notifications. On large phones, leaving the top third empty makes one-handed use far easier.</p>
<p>Color and motion influence attention too. Grayscale icons or a plain text list reduce the pull of bright badges. Turn off notification dots for social apps if you find yourself tapping them reflexively. Review the layout after a month and move anything you never open. A home screen is a tool, and pruning it regularly keeps it working for you rather than the other way around.</p>

<h2>Security Considerations Before You Switch</h2>
<p>Because a launcher is central to your phone, verify its source. Check that the package name matches the official project, that updates arrive from the same signer, and that the repository shows recent activity. An abandoned launcher can break after an Android upgrade and leave you stuck on a black screen until you switch back. If that happens, boot into Safe Mode by holding the power button and long pressing <em>Power off</em>, then remove the app. Keep your stock launcher enabled so there is always a working fallback, and never disable system apps you do not understand just to force a new home screen.</p>
<p>Finally, remember that launchers do not change how apps collect data. They change your entry point, not the privacy of what you open. For real privacy gains, combine a calm launcher with careful permission reviews and a private DNS or tracker blocker.</p>
""",
[("Which is the best open source Android launcher?",
  "Lawnchair suits most people who want a familiar, customizable home screen. Olauncher is best for focus, Kvaesitso for search, and KISS for low-end phones."),
 ("Are open source launchers safe?",
  "They are generally safe when downloaded from official releases or reputable stores, and their code can be inspected. Still review permissions and avoid modified APKs."),
 ("Will a third-party launcher drain battery?",
  "The launcher itself uses little power. Widgets, live wallpapers, and weather refreshes matter more. Check battery usage and remove heavy widgets."),
 ("How do I change the default launcher?",
  "Open Settings, then Apps, Default apps, Home app, and pick the launcher. The menu names vary slightly between manufacturers."),
 ("Why did my launcher reset after an update?",
  "Some manufacturers restore the stock home app after system updates. Set the default again and exempt the launcher from battery optimization."),
 ("Can I move my layout to a new phone?",
  "Use the launcher export or backup feature, install the same icon pack first, then restore. Widgets usually need to be added again.")]),

mk(805, 13, APPS, DEEPAK, S4,
"Best Android App Store Alternatives: F-Droid, Aurora Store, Obtainium and Accrescent",
"Best Android App Store Alternatives: F-Droid, Aurora & More",
"Compare Android app store alternatives: F-Droid, Aurora Store, Obtainium and Accrescent. Install apps safely, verify signatures, and avoid fake APK malware.",
"android app store alternatives, f-droid vs aurora store, obtainium github apk updates, accrescent app store, install apk safely, verify apk signature, open source android apps, play store alternative privacy",
"You do not have to rely only on Google Play to install and update Android apps. This guide compares F-Droid, Aurora Store, Obtainium, and Accrescent, explaining where each gets apps, how updates work, and what trust you place in them. You will learn how to allow installs safely, check signing certificates and hashes, avoid fake APK sites, handle signature mismatch errors, and keep auto updates working. A decision table helps you pick the right source for open source utilities, privacy tools, and apps that are missing from your region or device.",
"Alternative Android app stores let you install open source and privacy friendly apps, but they differ in who builds and signs the software. F-Droid compiles from source, Aurora Store is an anonymous client for Google Play, Obtainium pulls releases straight from developers, and Accrescent focuses on security with a smaller catalog. This guide compares trust models, update behaviour, permissions, and common errors. Follow the safety checklist before installing any APK, because sideloading without checks is a common path for banking malware.",
["App Stores", "F-Droid", "Aurora Store", "Obtainium", "Android Security", "APK"],
"Four-stage safe sideloading workflow covering source choice, permission setup, signature verification and updates",
"APP STORE OPTIONS", "Android Store Choices", "Beyond Google Play",
"Compare F-Droid, Aurora, Obtainium and Accrescent by trust model and updates,",
"then install APKs safely with signature checks and clean permissions.",
[card("F-Droid","Built From Source","Curated open source","Reproducible builds","Extra repositories"),
 card("Aurora Store","Play Client","Anonymous sign-in","Same Play APKs","Check availability"),
 card("Obtainium","Direct Releases","GitHub and sites","Update notifications","You pick sources")],
"Safe Alternative App Installation Pipeline",
"Pick a trustworthy source, grant install rights narrowly, verify, then keep updated",
[step("1. Choose Source","Match the app to F-Droid,","developer or Play client","Known Publisher"),
 step("2. Allow Install","Grant unknown apps only","to that store app","Narrow Permission"),
 step("3. Verify","Compare signing cert or","checksum from developer","Tamper Check"),
 step("4. Update","Enable notifications and","patch promptly","Stay Secure")],
"A trusted source and a matching signature matter more than the store brand name.",
f"""<p class="lead">The best <strong>Android app store alternatives</strong> to Google Play are <strong>F-Droid</strong> for curated open source apps built from source, <strong>Aurora Store</strong> for anonymous access to Play APKs, <strong>Obtainium</strong> for installing and updating releases directly from developers, and <strong>Accrescent</strong> for a smaller security focused catalog. Each places trust in a different party. This guide compares how apps are built and signed, how updates arrive, which permissions to grant, and how to verify a download, so you can use alternative sources without inviting fake APK malware onto your phone.</p>

<h2>Comparison of Trust Models</h2>
<table>
  <thead><tr><th>Source</th><th>Who builds and signs</th><th>Catalog</th><th>Best for</th></tr></thead>
  <tbody>
    <tr><td><strong>F-Droid</strong></td><td>F-Droid builds, or developer with reproducible builds</td><td>Open source only</td><td>Privacy utilities</td></tr>
    <tr><td><strong>Aurora Store</strong></td><td>Original Play developer</td><td>Google Play mirror</td><td>Devices without Play</td></tr>
    <tr><td><strong>Obtainium</strong></td><td>Developer release files</td><td>Anything with releases</td><td>Fast updates</td></tr>
    <tr><td><strong>Accrescent</strong></td><td>Developer, with verification</td><td>Small curated set</td><td>Security minded users</td></tr>
  </tbody>
</table>
<p>Policies and features change, so read each project's documentation. The important question is always: who can change the file you install?</p>

<h2>F-Droid: Curated Open Source</h2>
<p>F-Droid's main repository includes only free and open source software, flags anti-features such as tracking or non-free services, and builds most apps itself from published source code. That reduces the chance of a hidden binary, although updates may arrive later than on Play because of the build process. You can add third-party repositories, such as developer-hosted ones, but each added repository is another party you trust. Install the client from the official website, then check for updates inside the app. If you prefer a more modern interface, several third-party F-Droid clients exist; evaluate them like any other app.</p>

<h2>Aurora Store: Google Play Without a Google Account</h2>
<p>Aurora Store downloads the same packages Google Play would serve, using an anonymous or personal account. It is useful on phones without Google services or when you do not want to link installs to your main identity. Apps that depend on Play services, licensing checks, or in-app purchases may fail or crash, and anonymous access can stop working if Google changes its systems. Using it may also conflict with Google's terms, so weigh that. For banking and payment apps, prefer the official store whenever possible because integrity checks are strict.</p>

<h2>Obtainium: Straight From the Developer</h2>
<p>Obtainium lets you add a link to a project's releases, such as a GitHub page, and then notifies you when a new version appears. It reduces delay and removes middlemen, but it places full trust in the developer account. If that account is compromised, a malicious release could be delivered.</p>
<ol>
  <li>Install Obtainium from its official releases.</li>
  <li>Tap <strong>Add App</strong> and paste the official repository address, copied from the project website.</li>
  <li>Filter for the APK matching your architecture, usually <code>arm64-v8a</code>.</li>
  <li>Install, then enable update notifications.</li>
</ol>
<p>Only add repositories you can identify with certainty. Typosquatted accounts that imitate popular projects are a real risk.</p>

{fig(S4, "Safe alternative app installation pipeline from source choice to permission setup, signature verification and updates", "Choose a source, grant narrowly, verify the signature, and keep patched.")}

<h2>Accrescent: Security First, Smaller Selection</h2>
<p>Accrescent aims to improve the security of distribution with signing verification and modern installation methods. Its catalog is much smaller than the others, so it complements rather than replaces them. Check which apps it currently offers before relying on it.</p>

<h2>Allow Installs Safely</h2>
<p>Android asks you to allow each app that installs packages. Go to <strong>Settings &rarr; Apps &rarr; Special app access &rarr; Install unknown apps</strong> and allow only the store clients you actually use. Turn it off for browsers and messaging apps, which is where most scam APKs arrive. Keep <strong>Google Play Protect</strong> enabled if your device has it. Beware of messages that pressure you to install an app for a refund, electricity bill, or parcel; they are a common method for stealing banking codes. Our guide to <a href="@how-to:how-to-enable-whatsapp-gpay-upi-screen-share-fraud-prot">stopping screen sharing fraud</a> covers related scams.</p>

<h2>Verify Signatures and Hashes</h2>
<p>When a developer publishes a certificate fingerprint or checksum, compare it. On a computer with Android build tools:</p>
<pre><code>apksigner verify --print-certs app.apk
# Compare the SHA-256 digest with the one published by the developer
sha256sum app.apk
# Windows PowerShell
Get-FileHash .\\app.apk -Algorithm SHA256</code></pre>
<p>An Android update must be signed with the same key as the installed app. If you see <em>App not installed</em> or a signature conflict when switching from one source to another, it is because builds are signed by different keys. Back up data, uninstall, then install from the new source; note that uninstalling can delete local data, so export it first.</p>

<h2>Common Errors and Fixes</h2>
<table>
  <thead><tr><th>Error</th><th>Cause</th><th>Fix</th></tr></thead>
  <tbody>
    <tr><td>App not installed</td><td>Signature mismatch or wrong ABI</td><td>Uninstall old build, pick correct APK</td></tr>
    <tr><td>Parse error</td><td>Corrupted or incompatible file</td><td>Re-download, check Android version</td></tr>
    <tr><td>Update never appears</td><td>Battery limits on store app</td><td>Allow background activity</td></tr>
    <tr><td>Insufficient storage</td><td>Low space</td><td>Free at least a few gigabytes</td></tr>
  </tbody>
</table>
<p>If Google Play itself is failing, follow our fix for <a href="@how-to:how-to-fix-google-play-store-download-pending">stuck Play Store downloads</a> before blaming your alternative source.</p>

<h2>What to Avoid</h2>
<p>Skip random APK mirror sites, cracked or modded apps, and Telegram or forum files that promise premium features. They frequently contain stealers or adware, and they can break banking apps. Do not disable Play Protect or grant Accessibility access to an unknown app, because that permission can read your screen and tap for you. If an app requests SMS or Accessibility without a clear reason, uninstall it. See also our guide on <a href="@how-to:how-to-verify-email-headers-spf-dkim-spot-spoofed">spotting spoofed bank messages</a>.</p>
<div class="callout"><strong>Simple rule:</strong> prefer the official Play listing or the developer's own release, then F-Droid, then other routes. If you cannot explain where a file came from, do not install it.</div>

<h2>Keeping It Manageable</h2>
<p>Using three stores at once creates confusion over which one updates what. Pick a primary source per app and record it. Review installed apps every few months, uninstall ones you no longer use, and check permissions. For privacy focused replacements across categories, explore our guides to <a href="@apps:best-open-source-2fa-authenticator-apps">open source authenticator apps</a> and launchers. Good hygiene, meaning few sources, verified files, and prompt updates, gives you the freedom of alternative stores with very little added risk. Start with one store and add others only when a specific app demands it.</p>

<h2>Managed Phones and Play Integrity</h2>
<p>Work phones with management software may block unknown sources entirely, and that policy exists for good reasons. Do not try to work around it. Some banking, payment, and streaming apps also check device integrity and may refuse to run when installed from an unofficial channel or on a modified system. If an app behaves strangely after sideloading, install it from the official store instead. Custom ROM users face additional limits, since certification affects which services function. Before changing sources for anything that holds money or identity documents, make sure you have account recovery options that do not depend on that single phone, and keep your recovery codes stored somewhere safe and offline.</p>
<p>Also think about update speed as a security property. An app that receives patches late, because of a slow build queue or a manual process, may remain exposed to a known bug. Check the last release date in the source you use, and if a critical fix is announced, confirm that your store actually delivered the new version. Obtainium and direct releases are usually quickest, while curated repositories trade a little delay for review.</p>
""",
[("Is F-Droid safer than the Play Store?",
  "F-Droid limits its main catalog to open source apps and often builds them from source, which adds transparency. Play has its own scanning and scale. Neither is perfect, so check app permissions and developer reputation."),
 ("Is Aurora Store legal and safe?",
  "Aurora is open source and downloads apps from Google Play servers, but using it may breach Google terms of service. Some apps that need Play services will not work."),
 ("What does a signature mismatch mean?",
  "The new APK is signed with a different key from the installed one, often because you switched sources. Back up data, uninstall the old app, then install the new build."),
 ("Should I enable Install unknown apps?",
  "Enable it only for the specific store apps you use, and leave it off for browsers and messengers. Disable it again if you stop using a source."),
 ("How can I verify an APK?",
  "Compare its SHA-256 checksum or signing certificate fingerprint with what the developer publishes using apksigner or a file hash command."),
 ("Which store gets updates fastest?",
  "Obtainium usually sees updates as soon as the developer publishes them. F-Droid may lag because of building and review.")]),

mk(806, 14, APPS, SIMNAN, S5,
"Best Open Source 2FA Authenticator Apps: Aegis, Ente Auth and 2FAS Compared",
"Best Open Source 2FA Authenticator Apps: Aegis, Ente & 2FAS",
"Compare open source authenticator apps: Aegis, Ente Auth, 2FAS and Bitwarden Authenticator. Encrypted backups, migration and recovery tips to avoid lockouts.",
"best open source authenticator app, aegis authenticator, ente auth, 2fas app, totp backup encrypted, google authenticator alternative, move 2fa codes new phone, recovery codes safe storage",
"Losing your phone should not lock you out of email, banking, and work accounts. This guide compares Aegis, Ente Auth, 2FAS, and Bitwarden Authenticator as open source alternatives for time based one time passwords, looking at encryption, backup and sync options, platform support, import tools, and recovery. You will learn how TOTP works, how to migrate safely from another app, how to store recovery codes, when a passkey or security key is better, and how to avoid phishing that steals codes in real time.",
"A good authenticator app encrypts your secrets, lets you export them, and never traps you. Aegis is a strong Android only choice with encrypted vaults, Ente Auth offers end to end encrypted sync across platforms, 2FAS is friendly with browser helpers, and Bitwarden Authenticator fits existing Bitwarden users. This guide compares backup, lock, and import features, shows a safe migration process, and explains recovery codes, device loss planning, and phishing resistance so two factor protection strengthens your accounts instead of becoming a lockout risk.",
["2FA", "Authenticator", "Aegis", "Ente Auth", "TOTP", "Account Security"],
"Four-stage authenticator migration workflow covering export, import, backup and recovery verification",
"AUTHENTICATOR APPS", "Open Source 2FA Apps", "Without Lockout Risk",
"Compare Aegis, Ente Auth, 2FAS and Bitwarden Authenticator for encryption,",
"backup and migration, and keep recovery codes safe before switching.",
[card("Aegis","Android Vault","Encrypted database","Manual exports","No account needed"),
 card("Ente Auth","Synced & Encrypted","End-to-end sync","Desktop and mobile","Optional account"),
 card("2FAS","Friendly Choice","Backup options","Browser extension","Easy import")],
"Safe Authenticator Migration Pipeline",
"Export or re-scan, verify codes, back up encrypted copies, then retire the old app",
[step("1. Inventory","List accounts with 2FA","and save recovery codes","No Surprises"),
 step("2. Import","Export or re-enrol each","account in new app","Codes Match"),
 step("3. Back Up","Encrypted export stored","off the phone","Survives Loss"),
 step("4. Retire Old","Delete only after logins","succeed with new codes","Zero Lockouts")],
"Keep recovery codes separate from the authenticator so one loss cannot take both.",
f"""<p class="lead">The <strong>best open source authenticator apps</strong> are <strong>Aegis</strong> for an encrypted, account-free vault on Android, <strong>Ente Auth</strong> for end to end encrypted sync across phone and desktop, <strong>2FAS</strong> for a friendly design with browser help, and <strong>Bitwarden Authenticator</strong> for people already in that ecosystem. All generate time based codes that work with most websites. This guide compares encryption, backups, migration, and recovery, so your two factor protection survives a lost or broken phone instead of locking you out of your own email, banking, or work accounts.</p>

<h2>How Authenticator Codes Work</h2>
<p>When you scan a QR code, the site and your app share a secret. Every 30 seconds both compute a short code from that secret and the current time. No internet connection is needed to generate codes. The secret is therefore the thing to protect: anyone with it can produce your codes, and if you lose every copy you cannot regenerate them. This is why backup design matters more than appearance.</p>
<table>
  <thead><tr><th>App</th><th>Platforms</th><th>Backup style</th><th>Account required</th></tr></thead>
  <tbody>
    <tr><td><strong>Aegis</strong></td><td>Android</td><td>Encrypted local export, automatic backup to folder</td><td>No</td></tr>
    <tr><td><strong>Ente Auth</strong></td><td>Android, iOS, desktop, web</td><td>Encrypted cloud sync, export</td><td>Optional for sync</td></tr>
    <tr><td><strong>2FAS</strong></td><td>Android, iOS, browser helper</td><td>Cloud or file backup</td><td>No</td></tr>
    <tr><td><strong>Bitwarden Authenticator</strong></td><td>Android, iOS</td><td>Local with export, ecosystem integration</td><td>No</td></tr>
  </tbody>
</table>
<p>Check official pages for current features, since sync options and platform support evolve.</p>

<h2>Aegis: Simple and Private on Android</h2>
<p>Aegis stores tokens in an encrypted vault protected by a password and optionally biometrics. It can export encrypted or plain files and automatically save backups to a folder you choose, which you can then sync with your own tool. It does not need the internet. The trade-off is that you manage the backup destination. If you want the folder mirrored to a computer, tools from our guide to <a href="@apps:best-automated-backup-sync-tools-rclone-restic-kopia">automated backup and sync utilities</a> work well.</p>

<h2>Ente Auth: Encrypted Sync Everywhere</h2>
<p>Ente Auth offers end to end encrypted synchronization so your codes appear on phone and computer. Your account password and recovery key protect the data, and the service cannot read the secrets. Store that recovery key outside the phone. It suits people who use several devices or often lose phones.</p>

<h2>2FAS and Bitwarden Authenticator</h2>
<p>2FAS provides a clean interface, cloud or file backups, and a browser extension that can request a code from your phone to fill a login form. Bitwarden Authenticator is convenient for users who already manage passwords in Bitwarden, although keeping passwords and second factors in the same vault reduces the separation between them. That is an acceptable trade-off for many, but high-value accounts benefit from keeping codes elsewhere. Related reading: our comparison of <a href="@apps:best-open-source-passwordless-passkey-managers-bitwarden">open source password and passkey managers</a>.</p>

{fig(S5, "Authenticator migration pipeline from account inventory to import, encrypted backup and retiring the old app", "Inventory, import, back up, then retire the old authenticator.")}

<h2>Migrate Without Getting Locked Out</h2>
<ol>
  <li>List every account protected by codes: email, cloud, banking, work, social, shopping.</li>
  <li>For each, download or regenerate <strong>recovery codes</strong> and store them offline or in a password manager.</li>
  <li>Export from your old app if it supports it. Aegis and several others can import from Google Authenticator transfer QR codes or exported files.</li>
  <li>If no export exists, visit each account's security page, turn off and re-enable 2FA, and scan the new QR code.</li>
  <li>Test a login with the new codes before deleting anything.</li>
  <li>Only then remove entries from the old app.</li>
</ol>
<p>Moving from one Android phone to another has extra pitfalls; our walkthrough on <a href="@how-to:how-to-transfer-authenticator-2fa-codes-safely-to-new-android">transferring 2FA codes safely</a> goes step by step.</p>

<h2>Back Up and Recover Properly</h2>
<p>Use an encrypted export with a strong unique passphrase. Keep one copy on a computer or encrypted USB drive and another in a safe cloud folder. Never store a plain text export in email or a photo gallery. Test a restore once on a spare device so you know it works. Write the vault password down and keep it somewhere physically secure. If your phone is stolen, sign in from another device, revoke sessions, and rotate secrets on your most sensitive accounts.</p>
<div class="callout"><strong>Lockout prevention:</strong> add at least two second factors to your primary email, such as an authenticator plus a hardware key or a second device, because email resets almost everything else.</div>

<h2>Know the Limits: Phishing</h2>
<p>TOTP codes protect against password reuse and simple attacks, but a fake login page can capture a code and use it immediately. Always check the address bar and never read codes to a caller. Passkeys and hardware security keys are phishing resistant because they are bound to the real website. Use them where offered, and keep the authenticator as a fallback. For a primer on why, see our article on <a href="@tech:passkeys-webauthn-fido2-cryptography">passkeys and WebAuthn cryptography</a>. SMS codes are weaker than app codes because of SIM swapping, so prefer an app whenever a site allows.</p>

<h2>Choosing the Right App</h2>
<table>
  <thead><tr><th>You want</th><th>Choose</th></tr></thead>
  <tbody>
    <tr><td>No accounts, Android only</td><td>Aegis</td></tr>
    <tr><td>Sync across many devices</td><td>Ente Auth</td></tr>
    <tr><td>Browser autofill convenience</td><td>2FAS</td></tr>
    <tr><td>Existing Bitwarden setup</td><td>Bitwarden Authenticator</td></tr>
  </tbody>
</table>

<h2>Common Problems</h2>
<p><strong>Codes rejected:</strong> the phone clock is wrong. Set time to automatic. Some apps offer a time correction setting. <strong>Duplicate entries:</strong> rename with account and email, and delete old ones only after testing. <strong>Lost app and no backup:</strong> use recovery codes, or contact the service's recovery process, which may require identity proof and can take days. <strong>Shared team accounts:</strong> use a business password manager rather than copying the secret to many phones. Finally, review the list every six months and remove accounts you have closed, so your vault stays accurate.</p>

<h2>Verdict</h2>
<p>There is no single winner: pick the backup model you will actually maintain. An authenticator with a tested restore is far better than a feature rich one you never back up. Set up recovery codes today, enable encrypted export, and add a phishing resistant method to your email. Those three steps prevent most of the painful stories people tell after losing a phone.</p>

<h2>Family and Emergency Planning</h2>
<p>Think about what happens if you are unable to access your own accounts, for example after an accident or illness. A sealed envelope with recovery codes and vault passwords, stored somewhere safe, or a trusted contact feature where a service offers it, can save relatives enormous trouble. Review it yearly and update it when you change your main email. For families, help each member set up their own app and recovery codes instead of putting everyone on one phone, which creates a single point of failure. Teach children and older relatives that no bank, courier, or government office will ever ask them to read out a code. That one rule blocks many of the most common scams in circulation today.</p>
<p>If you manage accounts for a small business, document who owns which factor. When an employee leaves, rotate shared secrets and remove their devices. Business password managers support this far better than personal authenticator apps, which were designed for one person.</p>

<h2>A Quick Migration Example</h2>
<p>Suppose you are moving from a closed app to Aegis. First, open your most important account, such as email, and generate fresh recovery codes. Next, in the old app use its export or transfer function if available. In Aegis choose <strong>Settings &rarr; Import &amp; Export &rarr; Import</strong>, select the source format, and pick the file or scan the transfer codes. Compare the six digit codes in both apps side by side; matching codes confirm the secrets moved correctly. Then log out of one account and log in again using the new app. Finally enable automatic encrypted backup to a folder, copy that folder to your computer, and only afterwards remove the old app. The whole process takes about twenty minutes for a dozen accounts and prevents weeks of recovery headaches.</p>
""",
[("Which authenticator app is safest?",
  "Aegis and Ente Auth are strong open source options with encrypted storage. Safety depends on your vault password, backups, and device security as much as the app."),
 ("What happens if I lose my phone?",
  "Restore from an encrypted backup or sync, or use saved recovery codes to sign in and re-enrol. Without either you must use each service's account recovery process."),
 ("Can I move codes from Google Authenticator?",
  "Several apps, including Aegis, can import Google Authenticator transfer QR codes. Verify codes work before deleting the originals."),
 ("Should I store 2FA codes in my password manager?",
  "It is convenient but reduces separation between password and second factor. For important accounts keep codes in a separate app or use a security key."),
 ("Why are my codes being rejected?",
  "Usually the device clock is out of sync. Turn on automatic time, then try again. Also check you selected the right account entry."),
 ("Are passkeys better than authenticator codes?",
  "Passkeys resist phishing because they only work on the real site. Codes can be captured by fake pages, so use passkeys where possible and keep codes as backup.")]),
]

# lead additions are inserted before the closing tag of the first paragraph
ADD_LEAD = {
 802: " It is written for students, support staff, writers, and developers alike.",
 803: " No watermarks, subscriptions, or uploads are needed for any of it.",
 804: " Every option here is free and can be removed at any time.",
 805: " It is aimed at people who want control without taking careless risks.",
 806: " You will also get a safe checklist for switching apps today.",
}
ADD_DESC = {802: " Every app listed offers a free edition you can try today.", 803: " Everything runs locally, so private footage never leaves your computer.",
 804: " No root access or paid upgrade is required for any step.", 806: " Each recommendation suits everyday users, not only experts."}
ADD_EXC = {802: " Each pick is free to try and takes only a few minutes to set up for daily work.",
 803: " All processing stays on your computer, so private footage is never uploaded anywhere.",
 804: " No root access is needed, and you can return to your old home screen at any moment.",
 805: " The goal is wider choice without giving up safety, privacy, or timely security updates.",
 806: " Follow the steps in order and you will not lose access to any account."}

EXTRA = {}
EXTRA[802] = """
<h2>Screenshots for Developers and Support Teams</h2>
<p>Support teams benefit from predictable captures. Agree on one naming pattern, include the ticket number in the file name, and always show the full window title so the reader knows which program is in view. ShareX custom workflows can chain region capture, an annotation step, and copy to clipboard into a single hotkey, which saves seconds hundreds of times a week. Developers can capture console errors as text instead of images when possible, because text is searchable and can be pasted into an issue tracker directly. When an image is necessary, add the exact error message in the description too.</p>
<p>For web layout bugs, note the browser, viewport width, and zoom level next to the image. A screenshot without that context often sends a developer hunting for a problem that only appears at one size. On Linux servers without a desktop, share terminal output with a pastebin your company controls or a simple log file rather than a photo of a screen.</p>
"""
EXTRA[803] = """
<h2>Audio Tracks, Subtitles and Chapters</h2>
<p>Films and recorded classes often carry several audio tracks and subtitles. In HandBrake, the <strong>Audio</strong> tab lets you keep multiple tracks, choose a mixdown, or pass through the original codec without quality loss. The <strong>Subtitles</strong> tab can scan for forced subtitles that only translate foreign dialogue. MP4 has limited subtitle support, so choose MKV if you want to keep many formats intact. Chapters are preserved by default when the source has them, which makes long recordings easier to navigate. For messy subtitle files that are out of sync, a dedicated editor is better than re-encoding repeatedly; see our overview of <a href="@apps:best-open-source-subtitle-media-tagging-apps">subtitle and media tagging apps</a>.</p>
<h2>Check Quality Before You Delete the Source</h2>
<p>Compare the output with the original using full screen playback on the display you actually use. Pause on dark scenes, faces, and fine textures such as hair or foliage, where compression artefacts show first. Check that audio stays aligned at the end of the file, not only the start, because drift grows over time. Verify the file plays on the device you made it for. If something looks soft, lower the quality number by two and encode a short sample again. Only remove the original once a second copy of the new file exists on another drive, and keep masters of anything irreplaceable such as family events. A minute of checking prevents the painful discovery, months later, that a batch job produced broken files.</p>
<h2>Hardware and Time Expectations</h2>
<p>Encoding time depends on codec, preset, resolution, and processor. A recent desktop with many cores can handle 1080p H.264 faster than real time, while AV1 software encoding can take several times the video length. Laptops throttle when hot, so keep vents clear. If a job must finish by morning, test a two minute sample, multiply the elapsed time by the ratio of total length, and pick a faster preset if the estimate is too long. Lower resolution cuts work dramatically, which is often acceptable for lectures or screen captures where text remains readable at 720p.</p>
"""
EXTRA[804] = """
<h2>Tablets, Foldables and Accessibility</h2>
<p>Launchers behave differently on large screens. Before committing on a tablet or foldable, check rotation, taskbar behaviour, and whether the grid keeps its arrangement when you fold the device. Some manufacturer features such as the taskbar, split screen shortcuts, or edge panels belong to the stock launcher and may disappear with a third-party one. If you depend on them, keep the stock launcher. Accessibility matters too: increase icon and label size, confirm that TalkBack reads labels correctly, and test that gestures do not interfere with magnification. A text based launcher such as Olauncher can be easier for some people and harder for others, so try it for a few days before judging.</p>
<h2>Keeping a Launcher Healthy Over Time</h2>
<p>Update through the same source you installed from, and read release notes before major version jumps. After an Android upgrade, check that recents animations, widgets, and the default app setting still behave. Back up settings before updating so you can roll back. If the launcher project slows down, plan an alternative early rather than discovering the problem when it stops opening. Watch for forks and new maintainers, and confirm the signing source when you switch builds, since a different signer means you must reinstall and reconfigure.</p>
<p>One more practical tip: take a screenshot of every home page before experimenting. Recreating a carefully arranged grid from memory is surprisingly hard, and that image becomes your blueprint if anything goes wrong during a migration.</p>
<h2>Gestures That Are Worth Learning</h2>
<p>Gestures reduce clutter because actions no longer need icons. A swipe down can open notifications or search, a double tap can lock the screen, and a two finger swipe can launch the camera. Assign only a few and use them consistently, since a long list of hidden shortcuts is forgotten within a week. Check that each gesture does not collide with the system back and home gestures, especially near the screen edges. If a case or screen protector makes edge swipes unreliable, move important actions to the middle of the display.</p>
"""
EXTRA[805] = """
<h2>Privacy: What Each Source Learns About You</h2>
<p>Every store learns something. Google knows installs tied to your account. F-Droid client downloads reveal your IP address to the repository mirror, though no account is required. Aurora's anonymous accounts share credentials across many users, while a personal login links activity to you. Obtainium contacts each project host you track, so those hosts see your address and the apps you follow. If this matters, a trusted VPN or private DNS can reduce what your network provider sees, but it does not hide activity from the store itself. Read the privacy notes and turn off optional telemetry where a client offers it.</p>
<h2>Set Up a Clean Baseline</h2>
<ol>
  <li>Back up the phone and confirm your Google account or equivalent can restore your data.</li>
  <li>Install one alternative client from its official site and check its signature if published.</li>
  <li>Install only a small utility first and confirm updates arrive.</li>
  <li>Add more apps gradually, writing down where each came from.</li>
  <li>After a month, remove clients you do not use and revoke their install permission.</li>
</ol>
<h2>Red Flags in Any Source</h2>
<p>Be suspicious of an app that demands Accessibility access, device administrator rights, or SMS permission without a clear purpose. A download page with countdown timers, fake virus warnings, or multiple large green buttons is not a legitimate source. File names ending in <code>.apk.zip</code>, mismatched package names, or a tiny file where you expected a large app are warning signs. If you installed something suspicious, disconnect from the network, uninstall it from Safe Mode, run Play Protect, change important passwords from another device, and call your bank if any payment app was active. Speed matters when credentials may be exposed, so act first and investigate later.</p>
<h2>Updating Open Source Apps Without Surprises</h2>
<p>Automatic updates are convenient but can change permissions or features. Review the changelog for apps that handle sensitive data, such as password managers and authenticators, before updating. Android shows newly requested permissions at install time for some categories, so read them. Keep a note of the last version that worked well, and export app data when the app allows it, so you can recover if an update introduces a bug. Rolling back usually requires uninstalling first, which erases local data unless it was exported.</p>
<p>If you maintain several phones for family members, standardize on one source per app and teach them not to approve install requests from links in chats. Consistency is what turns alternative stores from a source of confusion into a dependable part of your routine, and it makes troubleshooting far easier when something does go wrong on a relative's phone.</p>
"""
EXTRA[806] = """
<h2>Security Settings Inside the Authenticator</h2>
<p>Turn on every protection the app offers. Set a strong vault password rather than relying only on a fingerprint, because a password protects the file if someone copies it. Enable automatic lock after a short idle time and hide codes until tapped so a shoulder surfer sees nothing. Block screenshots inside the app where the option exists. Rename entries clearly with the service and account email, which prevents using the wrong code during a stressful login. Group work and personal entries so you can hand over or delete one group without touching the other.</p>
<h2>Where TOTP Fits Among Other Factors</h2>
<table>
  <thead><tr><th>Factor</th><th>Phishing resistance</th><th>Main risk</th></tr></thead>
  <tbody>
    <tr><td>SMS code</td><td>Low</td><td>SIM swap and interception</td></tr>
    <tr><td>Authenticator TOTP</td><td>Low to medium</td><td>Real time phishing page</td></tr>
    <tr><td>Push approval</td><td>Medium</td><td>Approval fatigue</td></tr>
    <tr><td>Passkey or security key</td><td>High</td><td>Losing every registered device</td></tr>
  </tbody>
</table>
<p>Use this table to prioritize. Protect email and financial accounts with the strongest factor available, then use authenticator codes for the rest. Never approve a push request you did not start, and report it if it repeats. Register at least two passkeys or keys so that one lost device does not end your access.</p>
<h2>Audit Once, Then Maintain</h2>
<p>Set aside an hour for a first audit. Open your password manager, find accounts that support two factor authentication but lack it, and enable it starting with the most valuable. Record recovery codes as you go. After that, add codes at sign up time for new accounts. Twice a year, verify that your backup still opens, that entries match live accounts, and that old devices no longer appear under signed in sessions. These small checks are far less painful than rebuilding access after a failure, and they keep your protection meaningful rather than theoretical.</p>
"""
for p in POSTS:
    i = p["id"]
    p["description"] += ADD_DESC.get(i, "")
    p["excerpt"] += ADD_EXC.get(i, "")
    p["html"] = p["html"].replace("</p>", ADD_LEAD.get(i, "") + "</p>", 1)
    p["html"] += EXTRA.get(i, "")

EXTRA2 = {
802: """
<h2>Accessibility and Readability Tips</h2>
<p>Captures are only useful if the reader can see them. Increase the system zoom before capturing small interface text, choose annotation colors with strong contrast, and avoid relying on color alone to mark success or failure. Add alt text when you publish images so screen reader users get the same information. Keep arrows thick enough to survive resizing on a phone screen, and limit each image to one idea, splitting complex procedures into a numbered series.</p>
""",
803: """
<h2>Keep a Simple Preset Library</h2>
<p>Once you find settings that work, save them with clear names such as Lecture 720p, Family Archive, or Phone Share. Export the presets to a file so a reinstall or a second computer gets the same results. Write a short note about why each preset exists, because six months later the numbers will not be obvious. Review presets after major application updates, since defaults and encoder behaviour can change and an old choice may no longer be the best one for your footage.</p>
""",
805: """
<h2>A Short Note for Developers</h2>
<p>If you publish your own app, offering signed releases with published fingerprints makes life safer for people who install outside Google Play. Keep one signing key, document it, and announce any change clearly. Provide reproducible build instructions when you can, so curated repositories can verify your binaries. Clear version numbers and honest changelogs help users decide whether to update, and they reduce support requests caused by mismatched builds from several sources.</p>
""",
806: """
<h2>Common Migration Mistakes to Avoid</h2>
<ul>
  <li>Deleting the old app before testing that every code works on the new one.</li>
  <li>Saving a plain text export in cloud photos, where it syncs to many devices.</li>
  <li>Forgetting work accounts that require approval from an administrator to re-enrol.</li>
  <li>Keeping recovery codes only inside the same phone you are about to replace.</li>
  <li>Assuming sync is a backup, when an accidental deletion can sync to every device.</li>
</ul>
<p>Take a slow, one account at a time approach for anything financial. If a login fails, stop and recover that account before moving on, so problems never pile up across services.</p>
""",
}
for p in POSTS:
    p["html"] += EXTRA2.get(p["id"], "")

if __name__ == "__main__":
    run(POSTS)
