import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rich_post_helper import save_batch, strip_tags, count_words

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(os.path.join(ROOT, "scripts", "planned_routes_60_howto_social.json"), encoding="utf-8") as fp:
    PLANNED_ROUTES = json.load(fp)

CATEGORY = {"name": "How-To", "slug": "how-to"}
ADITYA = {"name": "Aditya Yogi", "slug": "aditya-yogi"}
DEEPAK = {"name": "Deepak Singh", "slug": "deepak-singh"}


def check_svg_limits(posts):
    """Validate featured and diagram SVG string lengths against layout bounds."""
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
    """Enforce SEO metadata bounds, zero double quotes in headings, and word count targets."""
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
        "id": 747,
        "slug": "how-to-fix-smart-tv-wifi-slow-buffering-dns-5ghz-ethernet-usb-adapter",
        "title": "How to Fix Slow Smart TV Wi-Fi & 4K Buffering: 5 GHz DFS Channels, DNS & USB 3.0 Gigabit Ethernet (2026)",
        "metaTitle": "Fix Smart TV Wi-Fi Buffering: 5 GHz, DNS & USB Gigabit LAN",
        "metaDescription": "Stop 4K Netflix, YouTube, and Hotstar buffering on LG webOS, Samsung Tizen, and Sony Google TVs: bypass 100 Mbps RJ45 limits via USB 3.0 LAN and fix 5 GHz DFS.",
        "metaKeywords": "smart tv slow wifi buffering 4k, smart tv 100mbps ethernet limit, usb gigabit ethernet adapter lg webos sony google tv, rtl8153 ax88179 smart tv, router 5ghz dfs channel smart tv not connecting, change dns on samsung tizen lg tv, fix netflix buffering 300mbps fiber, smart tv wifi drops",
        "description": "Eliminate 4K Netflix, YouTube, and JioHotstar buffering on LG webOS, Samsung Tizen, and Sony Bravia Google TVs even when your 300 Mbps fiber connection tests full speed on phones. Most televisions still ship with budget 100 Mbps Fast Ethernet RJ45 ports and single-stream Wi-Fi modules that drop connections whenever a router switches to 5 GHz DFS channels 100 through 144. This guide explains how to lock router 5 GHz onto non-DFS channels 36 through 48, replace slow ISP DNS resolvers, and unlock 300+ Mbps wired throughput using Realtek RTL8153 or ASIX AX88179 USB 3.0 Gigabit Ethernet adapters.",
        "excerpt": "Your smartphone pulls 300 Mbps on speed tests, yet your living room 4K Smart TV still stalls at 720p or buffers mid-movie on Netflix, YouTube, and Hotstar. Manufacturers quietly equip almost every LG webOS, Samsung Tizen, and Google TV panel with a 100 Mbps Fast Ethernet port and picky 5 GHz Wi-Fi firmware that chokes on DFS radar channels. Follow this step-by-step troubleshooting playbook to force non-DFS 5 GHz channels, replace laggy ISP DNS servers, disable hidden IPv6 stalls, and bypass the 100 Mbps RJ45 ceiling with a compatible Realtek RTL8153 or ASIX AX88179 USB Gigabit adapter.",
        "publishedAt": "2026-12-13T03:10:00.000Z",
        "updatedAt": "2026-12-13T03:10:00.000Z",
        "category": CATEGORY,
        "tags": ["Smart TV", "Wi-Fi", "Gigabit Ethernet", "LG webOS", "Google TV", "Networking"],
        "author": ADITYA,
        "altImage": "Smart TV network bottleneck optimization workflow showing 100 Mbps RJ45 port limits, non-DFS 5 GHz channel locking, DNS tuning, and USB 3.0 Gigabit Ethernet adapter upgrade",
        "svg_badge": "SMART TV NETWORKING",
        "svg_title_1": "Fix Smart TV 4K Buffering",
        "svg_title_2": "5 GHz DFS, DNS & USB Gigabit",
        "svg_sub_1": "Bypass 100 Mbps TV Ethernet ports with RTL8153 or AX88179 USB adapters,",
        "svg_sub_2": "escape 5 GHz DFS drops, and replace slow ISP DNS resolvers.",
        "svg_cards": [
            {
                "title": "100M RJ45 Trap",
                "sub": "Built-in port bottleneck",
                "b1": "Most TVs cap LAN at 100M",
                "b2": "USB 3.0 RTL8153 hits 300M+",
                "b3": "Check TV USB kernel support",
            },
            {
                "title": "5 GHz DFS Fix",
                "sub": "Channel 36-48 stability",
                "b1": "Avoid DFS channels 100-144",
                "b2": "Split 2.4G and 5G SSIDs",
                "b3": "Set 80 MHz width cleanly",
            },
            {
                "title": "DNS & Playback",
                "sub": "Zero-stutter 4K HDR",
                "b1": "Switch to 1.1.1.1 / 9.9.9.9",
                "b2": "Fix CDN IPv6 route stalls",
                "b3": "Smooth Plex & 4K remuxes",
            },
        ],
        "diagram_title": "Smart TV 4K Throughput & Connection Recovery Pipeline",
        "diagram_subtitle": "Fix TV Wi-Fi drops, DFS blindness, and 100 Mbps RJ45 caps across webOS, Tizen, and Google TV",
        "diagram_takeaway": "USB 3.0 RTL8153/AX88179 adapters + non-DFS 5 GHz ch 36-48 eliminate 90% of Smart TV 4K stalls.",
        "diagram_steps": [
            {
                "title": "1. Find Bottleneck",
                "line1": "Compare Netflix network",
                "line2": "check vs phone speedtest",
                "metric": "Spot 90M RJ45 or Wi-Fi",
            },
            {
                "title": "2. Fix 5 GHz Wi-Fi",
                "line1": "Move off DFS ch 100-144",
                "line2": "Lock ch 36-48 & split SSID",
                "metric": "Stop 5 GHz disconnects",
            },
            {
                "title": "3. USB Gigabit LAN",
                "line1": "Plug RTL8153 / AX88179",
                "line2": "adapter into TV USB port",
                "metric": "Unlock 280-480 Mbps wired",
            },
            {
                "title": "4. DNS & IPv6 Tune",
                "line1": "Set static 1.1.1.1 DNS",
                "line2": "Disable broken TV IPv6",
                "metric": "Instant 4K HDR CDN lock",
            },
        ],
        "faq": [
            {
                "title": "Why does my expensive 4K OLED TV still only have a 100 Mbps Ethernet port?",
                "description": "Almost every LG, Samsung, Sony, Hisense, and TCL television uses a 10/100 Mbps Fast Ethernet PHY because mainstream streaming services like Netflix, Prime Video, and Disney+ require 15 to 25 Mbps for 4K HDR streams. Manufacturers save a few cents per mainboard by omitting a Gigabit PHY, which only becomes a problem when you stream high-bitrate 4K Blu-ray remuxes over local Jellyfin/Plex servers (which spike above 110 Mbps) or run Sony Pictures Core at 80+ Mbps."
            },
            {
                "title": "Which USB Ethernet adapters actually work on LG webOS and Sony Google TV without drivers?",
                "description": "Because Smart TVs run locked-down Linux or Android TV kernels, only adapters whose chipsets have built-in kernel modules work plug-and-play. The ASIX AX88179 (USB 3.0) and Realtek RTL8153 (USB 3.0) are the most widely supported chipsets across LG webOS 5+, Sony Bravia Android/Google TV, and Shield TV. Avoid newer 2.5GbE RTL8156 adapters, as almost no TV kernel ships the r8152/r8156 driver revisions required for 2.5G."
            },
            {
                "title": "Will a USB 3.0 Gigabit Ethernet adapter work on a Samsung Tizen TV?",
                "description": "Most Samsung Tizen TVs (2018 through 2026) strip USB Ethernet kernel drivers from their production firmware, meaning a USB-to-RJ45 dongle usually will not register on Tizen. On Samsung TVs, your fastest path to 300+ Mbps is fixing 5 GHz Wi-Fi: bind the router to non-DFS channels 36–48 or 149–161 at 80 MHz channel width and keep the TV on a dedicated 5 GHz SSID."
            },
            {
                "title": "Why does my Smart TV refuse to see my router's 5 GHz Wi-Fi network at all?",
                "description": "Routers set to Auto Channel frequently pick Dynamic Frequency Selection (DFS) channels between 52 and 144 to avoid neighbor congestion. Many Smart TV Wi-Fi cards either lack regional DFS certification or fail to scan DFS channels quickly, making the 5 GHz SSID disappear randomly after router reboots. Manually locking your router to channel 36, 40, 44, or 48 immediately brings the 5 GHz signal back."
            },
            {
                "title": "Should I change DNS on the Smart TV itself or on my home router?",
                "description": "Changing DNS on your router's LAN DHCP settings covers every device automatically, unless your ISP router locks DHCP DNS fields—in which case configuring static IPv4 DNS (1.1.1.1 or 9.9.9.9) directly in the TV's network menu works reliably. Note that some Google TV / Chromecast firmware still hardcodes fallback checks to 8.8.8.8."
            }
        ],
        "html": """<p class="lead">Nothing ruins movie night faster than watching a Rs 1,20,000 4K OLED television drop into blurry 720p pixels or spin a buffering wheel while your phone pulls 300 Mbps on the exact same sofa. Before blaming your fiber ISP or buying an expensive mesh kit, inspect how Smart TVs actually handle networking. Nearly every LG webOS, Samsung Tizen, and Google TV model ships with a <strong>100 Mbps Fast Ethernet port</strong> and conservative 5 GHz Wi-Fi firmware that chokes on DFS channels, bad ISP DNS caches, and metal wall mounts. This guide fixes every bottleneck cleanly.</p>

<h2>Why Your Smart TV Buffers on 300 Mbps Fiber (4 Hidden Hardware Limits)</h2>
<p>Smartphones and laptops ship with 2x2 MIMO Wi-Fi 6/6E radios, high-gain internal antennas, and Gigabit or 2.5G networking. Televisions, by contrast, are built to hit razor-thin hardware margins. Even flagship panels compromise on four specific network layers:</p>
<ul>
  <li><strong>The 100 Mbps RJ45 Ceiling:</strong> Virtually all consumer TVs use a 10/100 Mbps Fast Ethernet port. While 94 Mbps of real TCP throughput handles Netflix 4K (15–25 Mbps), local 4K UHD Blu-ray remuxes in Plex or Jellyfin routinely burst to 110–140 Mbps, causing immediate frame drops—and Sony Pictures Core streams at up to 80 Mbps with heavy cache bursts.</li>
  <li><strong>DFS Channel Blindness on 5 GHz:</strong> When your router uses <em>Auto</em> channel selection, it often jumps onto DFS (Dynamic Frequency Selection) channels 52–144. Many TV Wi-Fi modules drop off DFS channels completely or suffer 30-second radar rescan disconnects.</li>
  <li><strong>Wi-Fi Band Steering Backfires:</strong> Combining 2.4 GHz and 5 GHz under one SSID encourages TVs behind drywall or metal VESA brackets to cling to congested 2.4 GHz (capped around 35–50 Mbps real-world throughput).</li>
  <li><strong>Laggy ISP DNS &amp; Broken IPv6 Routes:</strong> Default ISP resolvers frequently route Netflix, Hotstar, or YouTube CDN lookups to suboptimal or overloaded edge nodes, and half-configured IPv6 on Smart TVs introduces 5-second connection timeouts before falling back to IPv4.</li>
</ul>

<figure class="my-6"><img src="/posts/how-to-fix-smart-tv-wifi-slow-buffering-dns-5ghz-ethernet-usb-adapter-diagram.svg" alt="Four-stage Smart TV network recovery diagram showing bottleneck measurement, non-DFS 5 GHz channel locking, USB 3.0 Gigabit Ethernet installation, and DNS tuning" width="1200" height="460" /><figcaption>Smart TV throughput optimization flow: benchmark real streaming throughput first, stabilize 5 GHz onto non-DFS channels 36-48, upgrade compatible TVs via USB 3.0 RTL8153/AX88179 Ethernet, and replace laggy ISP DNS.</figcaption></figure>

<h2>Step 1: Benchmark Real TV Throughput Inside Streaming Apps</h2>
<p>Skip generic browser speed-test websites inside the TV's sluggish web browser—TV browsers run single-threaded JavaScript engines that underreport speeds by 40%. Instead, measure what the media hardware decoder actually receives:</p>
<ol>
  <li><strong>Netflix Network Test:</strong> Open Netflix &rarr; navigate left to <strong>Get Help &rarr; Check your Network</strong>. Netflix tests direct connectivity to its Open Connect CDN servers and prints exact Mbps throughput.</li>
  <li><strong>YouTube Stats for Nerds:</strong> Play any 4K 60fps HDR video, press Down to open the player menu &rarr; click the <strong>Settings gear</strong> (or three dots) &rarr; enable <strong>Stats for nerds</strong>. Watch the <strong>Connection Speed</strong> line (you want at least <code>40,000 Kbps+</code> for smooth 4K60 AV1/VP9 playback).</li>
  <li><strong>Router Link Speed Check:</strong> Log into your router's admin dashboard (<code>192.168.1.1</code>) and check the connected client table. If your TV shows <code>2.4 GHz / 72 Mbps PHY</code> or <code>100M Full Duplex</code>, you have located the culprit.</li>
</ol>

<p>If your TV sits next to your router or an Ethernet wall jack and you want a clean look at your Smart TV operating system's networking quirks, compare platform behavior in our <a href="/tech/google-tv-vs-samsung-tizen-vs-lg-webos-comparison">Google TV vs. Samsung Tizen vs. LG webOS breakdown</a>.</p>

<h2>Step 2: Fix 5 GHz Wi-Fi Drops (Escape DFS Channels &amp; Split SSIDs)</h2>
<p>If you rely on Wi-Fi—especially on Samsung TVs or wall-mounted OLEDs—two router changes deliver the biggest immediate jump in stability and speed:</p>

<h3>Lock 5 GHz to Non-DFS Channels (36–48 or 149–161)</h3>
<ol>
  <li>Open your router's web interface and navigate to <strong>Wireless &rarr; 5 GHz Settings</strong>.</li>
  <li>Change <strong>Control Channel</strong> from <code>Auto</code> to a standard non-DFS channel: <strong>36, 40, 44, or 48</strong> (or <strong>149, 153, 157, 161</strong> if supported in your region—avoid channels 52–144).</li>
  <li>Set <strong>Channel Bandwidth</strong> to <strong>80 MHz</strong> (avoid 160 MHz, which forces DFS usage and causes frequent disconnects on 802.11ac TV radios).</li>
</ol>

<h3>Separate 2.4 GHz and 5 GHz (Or Create a Media SSID)</h3>
<p>Smart Connect / Band Steering constantly demotes stationary living-room TVs to 2.4 GHz whenever microwave ovens or Bluetooth soundbars spike interference. Rename your 5 GHz network (for example, <code>HomeWiFi-5G</code>), forget the old combined SSID on your TV, and join the dedicated 5 GHz SSID exclusively. Keep at least 6 inches of clearance behind metal wall mounts if possible, or place a wired access point nearby using our <a href="/how-to/how-to-extend-wifi-range-ethernet-backhaul-ap-mode-vs-repeater">wired Access Point vs. Repeater setup guide</a>.</p>

<h2>Step 3: Unlock 300+ Mbps Wired Speed With a USB 3.0 Gigabit Ethernet Adapter</h2>
<p>This is the single best hardware upgrade for LG webOS and Sony/Hisense/TCL Google TV owners. Even though the built-in RJ45 jack is capped at 100 Mbps, the TV's SoC communicates with its USB ports over a faster internal bus—and Linux/Android kernels include drivers for specific USB-to-Ethernet chips.</p>

<table>
  <thead>
    <tr>
      <th>TV Brand / OS</th>
      <th>Built-in RJ45 Speed</th>
      <th>USB Ethernet Support</th>
      <th>Recommended Chipset &amp; Realistic Speed</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>LG webOS (2019–2026)</strong></td>
      <td>100 Mbps</td>
      <td>Yes (most models, plug-and-play)</td>
      <td><strong>Realtek RTL8153</strong> or <strong>ASIX AX88179</strong> (~280–340 Mbps via USB 2.0 bus)</td>
    </tr>
    <tr>
      <td><strong>Sony Bravia / Google TV</strong></td>
      <td>100 Mbps</td>
      <td>Yes (USB 3.0 blue port recommended)</td>
      <td><strong>ASIX AX88179</strong> or <strong>RTL8153</strong> (~350–850 Mbps on USB 3.0)</td>
    </tr>
    <tr>
      <td><strong>NVIDIA Shield / Fire TV Cube</strong></td>
      <td>1000 Mbps (Shield) / 100M (Fire)</td>
      <td>Yes (via OTG / USB 3.0)</td>
      <td><strong>RTL8153</strong> / <strong>AX88179</strong> (~300–940 Mbps)</td>
    </tr>
    <tr>
      <td><strong>Samsung Tizen TVs</strong></td>
      <td>100 Mbps</td>
      <td>Usually No (drivers stripped)</td>
      <td>Use dedicated non-DFS 5 GHz Wi-Fi (250–450 Mbps)</td>
    </tr>
  </tbody>
</table>

<div class="callout">
  <strong>Hardware Buying Trap:</strong> Do <em>not</em> buy generic 2.5GbE (<code>RTL8156</code>) or newer USB-C-only adapters expecting backward compatibility. Smart TVs ship frozen Linux kernels (often 4.14–5.15) that only carry drivers for <strong>Realtek RTL8153</strong> (1 Gbps) or <strong>ASIX AX88179</strong> (1 Gbps). Cable Matters and TP-Link UE300 (specifically hardware v1–v3 RTL8153; verify chipset before buying) are widely verified on LG and Sony panels.
</div>

<h3>How to Switch Your TV Cleanly to the USB Gigabit Adapter</h3>
<ol>
  <li>Unplug any cable from the TV's built-in RJ45 Ethernet port and turn off TV Wi-Fi completely (two active interfaces cause routing loops).</li>
  <li>Plug the <strong>USB 3.0 Gigabit Ethernet adapter</strong> into the TV's blue <strong>USB 3.0</strong> port (if your TV only has white USB 2.0 ports, USB 2.0 still delivers ~320 Mbps real-world—over triple the built-in 100 Mbps RJ45 jack!).</li>
  <li>Connect a verified Cat5e or Cat6 patch cable from your router or gigabit switch to the adapter (if your link still caps at 100 Mbps on a Gigabit port, check our <a href="/how-to/how-to-test-ethernet-cat5e-cat6-cable-speed-stuck-at-100mbps-gigabit">Cat5e/Cat6 100 Mbps cable fault guide</a>).</li>
  <li>Reboot the TV completely by holding the power button for 5 seconds (or unplugging power for 30 seconds). Note that LG webOS often leaves the Wired Network menu showing <em>Disconnected</em> even while the USB adapter actively passes traffic—open Netflix <em>Check your Network</em> or YouTube <em>Stats for nerds</em> to confirm your new 280+ Mbps speed!</li>
</ol>

<h2>Step 4: Replace Slow ISP DNS &amp; Fix IPv6 Stalls on the TV</h2>
<p>When a Smart TV takes 12 seconds just to load thumbnails or starts every Hotstar/Prime stream at 480p before ramping up, DNS resolution latency or broken IPv6 fallback is frequently responsible.</p>

<h3>Set Fast Static DNS on LG webOS, Samsung Tizen &amp; Google TV</h3>
<ul>
  <li><strong>LG webOS:</strong> Go to <strong>All Settings &rarr; General &rarr; Network &rarr; Wi-Fi / Wired Connection &rarr; Other Network Settings &rarr; Advanced Wi-Fi Settings &rarr; Edit</strong>. Uncheck <em>Set Automatically</em>, keep your TV's IP address, Subnet Mask, and Gateway unchanged, and set <strong>DNS Server</strong> to <code>1.1.1.1</code> (Cloudflare) or <code>9.9.9.9</code> (Quad9). Turn <strong>IPv6</strong> OFF on the TV if your ISP's IPv6 DNS stalls CDN connections.</li>
  <li><strong>Samsung Tizen:</strong> Open <strong>Settings &rarr; General &rarr; Network &rarr; Network Status &rarr; IP Settings</strong>. Switch <strong>DNS Setting</strong> from <em>Get automatically</em> to <strong>Enter manually</strong> and enter <code>1.1.1.1</code>.</li>
  <li><strong>Sony / TCL / Hisense Google TV:</strong> Go to <strong>Settings &rarr; Network &amp; Internet</strong>, click your active Wi-Fi or Ethernet connection, select <strong>IP Settings &rarr; Static</strong>, walk through your LAN IP/Gateway/Prefix (typically <code>24</code>), and set <strong>DNS 1</strong> to <code>1.1.1.1</code> and <strong>DNS 2</strong> to <code>9.9.9.9</code>.</li>
</ul>

<p>If you want to go further and block bloated home-screen banner ads and Smart TV ACR telemetry at the same time, follow our <a href="/how-to/how-to-block-smart-tv-acr-tracking-ads-lg-samsung-sony">Smart TV ACR tracking removal guide</a> or apply encrypted DNS filtering via our <a href="/how-to/how-to-install-custom-dns-adblocker-on-android-tv-chromecast-adb">Android TV Private DNS setup</a>.</p>

<h2>Step 5: Verify Audio/Video Hardware Decode &amp; Buffer Settings</h2>
<p>Occasionally, what looks like Wi-Fi buffering is actually the TV's weak quad-core ARM processor choking on high-bitrate AV1 software decoding or bloated local app caches. Check these final safeguards:</p>
<ul>
  <li><strong>Clear Streaming App Caches (Google TV):</strong> Navigate to <strong>Settings &rarr; Apps &rarr; See all apps</strong>, select Netflix/YouTube/Hotstar, and click <strong>Clear cache</strong> (do not click Clear data unless you want to sign in again). Low free eMMC storage (&lt; 1 GB left) slows down adaptive ABR buffer writes.</li>
  <li><strong>Disable TV Quick Start+ / Fast Boot Once a Week:</strong> Standby modes keep fragmented memory and stale DHCP leases alive for months. Perform a full cold power cycle whenever Wi-Fi throughput degrades mysteriously.</li>
  <li><strong>Bluetooth Soundbar Interference Check:</strong> If your TV buffers only when wireless headphones or a Bluetooth rear-speaker dongle connects, your TV is stuck on 2.4 GHz Wi-Fi sharing the exact 2.4 GHz radio band with Bluetooth—moving the TV onto 5 GHz (or USB Ethernet) eliminates wireless coexistence drops completely (and fixes <a href="/how-to/how-to-fix-audio-video-sync-delay-bluetooth-tv-soundbar-lip-sync">Bluetooth TV lip-sync audio lag</a>).</li>
</ul>

<h3>Router Wi-Fi &amp; Google TV ADB Diagnostics for Stubborn Stalls</h3>
<p>If your TV still stutters during local Jellyfin/Plex 4K streaming or high-motion sports broadcasts after switching to 5 GHz or USB Gigabit Ethernet, check two deeper variables:</p>
<ul>
  <li><strong>Verify Codec Hardware Decode vs. Server Transcoding:</strong> Older 2019–2021 Smart TVs lack hardware AV1 decoders (explored in our <a href="/tech/av1-vs-hevc-h265-vs-vvc-video-codec-compression-hardware-decode">AV1 vs. HEVC codec architecture guide</a>). If a local media server forces software transcoding or sends PGS image subtitles over Wi-Fi, playback stalls regardless of internet bandwidth—switch subtitles to SRT or enable Direct Play.</li>
  <li><strong>Enable WMM (Wi-Fi Multimedia) on Your Router:</strong> Never disable WMM QoS inside your router's wireless settings; disabling WMM forces 802.11ac/ax clients down to legacy 802.11a/g 54 Mbps speeds!</li>
  <li><strong>Inspect Google TV Link Speed &amp; Private DNS via ADB:</strong> On Sony, TCL, or Chromecast with Google TV, enable Developer Options (click Build 7 times under <em>Settings &rarr; System &rarr; About</em>), turn on USB/Network Debugging, and inspect the negotiated PHY link rate and DNS mode from your laptop:</li>
</ul>

<pre><code># Connect to Google TV / Android TV over LAN and inspect Wi-Fi link + DNS
adb connect 192.168.1.45:5555
adb shell dumpsys wifi | grep -E "mWifiInfo|LinkSpeed|Frequency"
adb shell settings get global private_dns_mode
adb shell settings put global private_dns_mode hostname
adb shell settings put global private_dns_specifier one.one.one.one</code></pre>

<p>Once your TV sits on non-DFS 5 GHz channels 36–48 or a plug-and-play RTL8153/AX88179 USB Gigabit adapter with clean DNS, 4K Dolby Vision and HDR10+ streams snap straight to maximum bitrate within two seconds of pressing play—matching the full speed of your fiber plan.</p>
""",
        "faq": [
            {
                "title": "Why does my expensive 4K OLED TV still only have a 100 Mbps Ethernet port?",
                "description": "Almost every LG, Samsung, Sony, Hisense, and TCL television uses a 10/100 Mbps Fast Ethernet PHY because mainstream streaming services like Netflix, Prime Video, and Disney+ require 15 to 25 Mbps for 4K HDR streams. Manufacturers save a few cents per mainboard by omitting a Gigabit PHY, which only becomes a problem when you stream high-bitrate 4K Blu-ray remuxes over local Jellyfin/Plex servers (which spike above 110 Mbps) or run Sony Pictures Core at 80+ Mbps."
            },
            {
                "title": "Which USB Ethernet adapters actually work on LG webOS and Sony Google TV without drivers?",
                "description": "Because Smart TVs run locked-down Linux or Android TV kernels, only adapters whose chipsets have built-in kernel modules work plug-and-play. The ASIX AX88179 (USB 3.0) and Realtek RTL8153 (USB 3.0) are the most widely supported chipsets across LG webOS 5+, Sony Bravia Android/Google TV, and Shield TV. Avoid newer 2.5GbE RTL8156 adapters, as almost no TV kernel ships the r8152/r8156 driver revisions required for 2.5G."
            },
            {
                "title": "Will a USB 3.0 Gigabit Ethernet adapter work on a Samsung Tizen TV?",
                "description": "Most Samsung Tizen TVs (2018 through 2026) strip USB Ethernet kernel drivers from their production firmware, meaning a USB-to-RJ45 dongle usually will not register on Tizen. On Samsung TVs, your fastest path to 300+ Mbps is fixing 5 GHz Wi-Fi: bind the router to non-DFS channels 36-48 or 149-161 at 80 MHz channel width and keep the TV on a dedicated 5 GHz SSID."
            },
            {
                "title": "Why does my Smart TV refuse to see my router 5 GHz Wi-Fi network at all?",
                "description": "Routers set to Auto Channel frequently pick Dynamic Frequency Selection (DFS) channels between 52 and 144 to avoid neighbor congestion. Many Smart TV Wi-Fi cards either lack regional DFS certification or fail to scan DFS channels quickly, making the 5 GHz SSID disappear randomly after router reboots. Manually locking your router to channel 36, 40, 44, or 48 immediately brings the 5 GHz signal back."
            },
            {
                "title": "Should I change DNS on the Smart TV itself or on my home router?",
                "description": "Changing DNS on your router LAN DHCP settings covers every device automatically, unless your ISP router locks DHCP DNS fields—in which case configuring static IPv4 DNS (1.1.1.1 or 9.9.9.9) directly in the TV network menu works reliably. Note that some Google TV / Chromecast firmware still hardcodes fallback checks to 8.8.8.8."
            }
        ],
    },
    {
        "id": 748,
        "slug": "how-to-set-up-adguard-home-local-dns-filtering-mini-pc-raspberry-pi",
        "title": "How to Set Up AdGuard Home on Raspberry Pi, Mini-PC or Docker: Encrypted DoH/DoQ, Parental Controls & Failover (2026)",
        "metaTitle": "Set Up AdGuard Home on Pi, Mini-PC or Docker (DoQ & Rules)",
        "metaDescription": "Deploy AdGuard Home on Raspberry Pi, mini-PC, or Docker: fix Ubuntu port 53 systemd-resolved conflicts, enable DoQ/DoH, bedtime rules, and DNS failover.",
        "metaKeywords": "adguard home docker compose setup, adguard home raspberry pi ubuntu port 53, systemd resolved port 53 conflict adguard, adguard home doq doh quad9 cloudflare, adguard home parental controls schedule tiktok, adguard home secondary dns failover, adguard home vs pi-hole 2026, local dns ad blocker mini pc",
        "description": "Deploy AdGuard Home on a Raspberry Pi, old mini-PC, or Ubuntu Docker server in ten minutes for fast network-wide ad blocking, encrypted upstream DNS, and household parental controls. Unlike basic resolvers, AdGuard Home ships as a single binary with native DNS-over-HTTPS (DoH) and DNS-over-QUIC (DoQ) support built directly into the admin dashboard. This engineering guide walks through resolving Ubuntu systemd-resolved port 53 conflicts cleanly, configuring Docker network_mode host containers, enabling Quad9 or Cloudflare DoQ upstreams, scheduling per-client TikTok and YouTube Shorts bedtime blocks, and building dual-DNS failover so server reboots never kill internet.",
        "excerpt": "Complementing our Pi-hole walkthrough, AdGuard Home gives homelabs a single-binary local DNS filter with native DNS-over-QUIC, SafeSearch enforcement, and one-click app blocking without extra daemon glue. Running it on Ubuntu or Debian Docker hosts still trips beginners over one recurring trap: port 53 already bound by systemd-resolved. Follow this complete guide to carve out a clean systemd-resolved drop-in config, launch AdGuard Home with Docker network_mode host, configure encrypted DoQ/DoH upstreams, enforce per-device bedtime schedules for kids tablets, and sync a secondary backup instance so family Wi-Fi never goes dark during server updates.",
        "publishedAt": "2026-12-13T03:00:00.000Z",
        "updatedAt": "2026-12-13T03:00:00.000Z",
        "category": CATEGORY,
        "tags": ["AdGuard Home", "Docker", "Raspberry Pi", "DNS", "Home Lab", "Privacy"],
        "author": DEEPAK,
        "altImage": "AdGuard Home local DNS architecture showing systemd-resolved port 53 fix, Docker host container, encrypted DoQ upstream, and secondary failover sync",
        "svg_badge": "HOMELAB DNS FILTER",
        "svg_title_1": "Deploy AdGuard Home",
        "svg_title_2": "DoQ, Docker & Client Rules",
        "svg_sub_1": "Fix Ubuntu port 53 systemd-resolved locks, enable DoH/DoQ upstream privacy,",
        "svg_sub_2": "schedule per-device app blocks, and pair secondary DNS failover.",
        "svg_cards": [
            {
                "title": "Port 53 Unblock",
                "sub": "systemd-resolved fix",
                "b1": "Disable DNSStubListener=no",
                "b2": "Use Docker network_mode host",
                "b3": "Verify with ss -tulpn :53",
            },
            {
                "title": "Encrypted DNS",
                "sub": "Native DoQ & DoH",
                "b1": "quic://dns.quad9.net",
                "b2": "Parallel upstream queries",
                "b3": "Optimistic cache pre-fetch",
            },
            {
                "title": "Rules & Failover",
                "sub": "Zero-downtime family LAN",
                "b1": "Block TikTok/Shorts by MAC",
                "b2": "Enforce SafeSearch per kid",
                "b3": "Sync secondary AdGuard node",
            },
        ],
        "diagram_title": "AdGuard Home Encrypted DNS & High-Availability LAN Pipeline",
        "diagram_subtitle": "From freeing Linux port 53 and Docker host binding to DoQ upstreams and secondary failover",
        "diagram_takeaway": "Keep systemd-resolved disabled on port 53 and sync two AdGuard nodes so LAN DNS never fails.",
        "diagram_steps": [
            {
                "title": "1. Free Port 53",
                "line1": "Set DNSStubListener=no",
                "line2": "in resolved.conf.d drop-in",
                "metric": "0.0.0.0:53 ready to bind",
            },
            {
                "title": "2. Host Container",
                "line1": "Run Docker host network",
                "line2": "Preserve real client IPs",
                "metric": "Per-device query tracking",
            },
            {
                "title": "3. DoQ Upstream",
                "line1": "Enable quic://dns.quad9.net",
                "line2": "Turn on optimistic cache",
                "metric": "< 2 ms cached lookups",
            },
            {
                "title": "4. Rules & Sync",
                "line1": "Apply client app schedules",
                "line2": "Mirror config to backup DNS",
                "metric": "99.99% household uptime",
            },
        ],
        "faq": [
            {
                "title": "Why should I use Docker network_mode: host instead of mapping ports 53:53?",
                "description": "Standard Docker bridge port forwarding (53:53) masquerades incoming LAN packets through Docker's internal NAT gateway (such as 172.17.0.1). As a result, AdGuard Home's Query Log sees every phone, laptop, and Smart TV as coming from 172.17.0.1, breaking per-client parental schedules and custom bypass rules. Using network_mode: host preserves real client LAN IPs and MAC addresses cleanly."
            },
            {
                "title": "How is AdGuard Home different from Pi-hole if I already read the Pi-hole guide?",
                "description": "As covered in our Pi-hole setup guide (#380), Pi-hole requires installing extra tools like Unbound or cloudflared if you want encrypted DNS. AdGuard Home compiles native DNS-over-HTTPS (DoH), DNS-over-TLS (DoT), and DNS-over-QUIC (DoQ) directly into one Go binary, and includes built-in one-click service blocks (TikTok, Roblox, YouTube, Discord) and SafeSearch enforcement per client."
            },
            {
                "title": "Should I pick DNS-over-QUIC (DoQ) or DNS-over-HTTPS (DoH) for AdGuard upstream?",
                "description": "DNS-over-QUIC (quic://) is faster than DoH over lossy or busy connections because QUIC runs over UDP with 0-RTT session resumption and avoids TCP head-of-line blocking. If your ISP throttles or blocks UDP port 853, fall back to DoH (https:// on port 443), which blends with normal HTTPS web traffic."
            },
            {
                "title": "Can I put 1.1.1.1 as Secondary DNS in my router alongside AdGuard Home?",
                "description": "No! Operating systems like Windows, Android, and macOS query Primary and Secondary DNS servers simultaneously or round-robin—not strictly on failure. Putting 1.1.1.1 as Secondary DNS lets 30% to 50% of ad and tracker queries bypass AdGuard Home completely. Leave Secondary DNS blank, or point it to a second AdGuard Home instance on another device."
            },
            {
                "title": "What happens if I disable systemd-resolved DNSStubListener and my container stops?",
                "description": "Because the host Linux machine still needs DNS to pull Docker images or run apt updates even if AdGuard Home is stopped, keep /etc/resolv.conf pointed to a clean upstream resolver (like 1.1.1.1 or 9.9.9.9) inside the host OS while letting AdGuard Home handle LAN clients on port 53."
            }
        ],
        "html": """<p class="lead">If you want network-wide ad blocking without stitching together multiple daemons, <strong>AdGuard Home</strong> is the cleanest self-hosted DNS sinkhole you can deploy on a Raspberry Pi, old Intel mini-PC, or Docker server. Complementing our <a href="/how-to/how-to-set-up-pi-hole-network-wide-ad-blocker-home-router-dns">Pi-hole network ad-blocker guide</a>, AdGuard Home packs native <strong>DNS-over-HTTPS (DoH)</strong>, <strong>DNS-over-QUIC (DoQ)</strong>, per-client bedtime schedules, and one-click app blocking into a single lightweight binary. In this guide, you will eliminate the infamous Ubuntu port 53 conflict, deploy a host-network Docker stack, configure encrypted Quad9/Cloudflare upstreams, and build dual-node failover so household Wi-Fi stays rock-solid.</p>

<h2>AdGuard Home vs. Pi-hole: Architectural Differences That Matter</h2>
<p>Both tools intercept tracker domains at the DNS layer by returning <code>0.0.0.0</code> or <code>NXDOMAIN</code>, and both run happily on 512 MB of RAM. Choosing between them comes down to native encryption and client management—topics we also benchmark in our <a href="/apps/best-privacy-dns-parental-control-dashboard-apps-nextdns-controld-adguard-home">DNS parental control dashboard comparison</a>:</p>

<table>
  <thead>
    <tr>
      <th>Feature</th>
      <th>AdGuard Home</th>
      <th>Pi-hole v6</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Encrypted Upstream (DoH/DoT/DoQ)</strong></td>
      <td>Built natively into core binary &amp; UI</td>
      <td>Requires external <code>cloudflared</code> or <code>Unbound</code></td>
    </tr>
    <tr>
      <td><strong>Per-App Service Blocking</strong></td>
      <td>One-click toggles (TikTok, Roblox, YouTube, Meta)</td>
      <td>Manual domain/regex lists per group</td>
    </tr>
    <tr>
      <td><strong>SafeSearch &amp; Parental Schedules</strong></td>
      <td>Native per-client SafeSearch + time rules</td>
      <td>Manual CNAME overrides</td>
    </tr>
    <tr>
      <td><strong>DNS Rewrite Engine</strong></td>
      <td>Wildcard homelab rewrites (<code>*.lan.home</code>)</td>
      <td>Exact hostnames + CNAMEs</td>
    </tr>
  </tbody>
</table>

<figure class="my-6"><img src="/posts/how-to-set-up-adguard-home-local-dns-filtering-mini-pc-raspberry-pi-diagram.svg" alt="AdGuard Home local DNS filtering architecture showing port 53 systemd-resolved unblock, Docker host networking, DoQ upstream resolvers, and secondary failover" width="1200" height="460" /><figcaption>AdGuard Home deployment pipeline: free port 53 cleanly via a systemd-resolved drop-in, preserve real LAN client IPs with Docker host mode, encrypt upstream traffic with DoQ/DoH, and pair a secondary backup node.</figcaption></figure>

<h2>Step 1: Lock a Static LAN IP &amp; Free Port 53 From systemd-resolved</h2>
<p>Before launching AdGuard Home, assign your Raspberry Pi or mini-PC a permanent wired Ethernet IP (for example, <code>192.168.1.10</code>) via DHCP IP Reservation in your router. Never run a household DNS server over Wi-Fi if an Ethernet port is available.</p>

<p>Next, if your host runs Ubuntu 22.04/24.04 or modern Debian, <code>systemd-resolved</code> binds a stub listener to <code>127.0.0.53:53</code>, causing AdGuard Home to crash on startup with <code>listen udp :53: bind: address already in use</code>. Fix this properly with a drop-in override rather than deleting system services blindly:</p>

<pre><code># 1. Confirm what currently holds port 53
sudo ss -tulpn | grep :53

# 2. Create a clean drop-in config disabling the stub listener
sudo mkdir -p /etc/systemd/resolved.conf.d
cat &lt;&lt;'EOF' | sudo tee /etc/systemd/resolved.conf.d/adguardhome.conf
[Resolve]
DNS=1.1.1.1 9.9.9.9
DNSStubListener=no
EOF

# 3. Point /etc/resolv.conf directly to resolved's non-stub file
sudo ln -sf /run/systemd/resolve/resolv.conf /etc/resolv.conf
sudo systemctl reload-or-restart systemd-resolved

# 4. Verify port 53 is now completely free
sudo ss -tulpn | grep :53</code></pre>

<p>Because <code>/run/systemd/resolve/resolv.conf</code> points to <code>1.1.1.1</code> and <code>9.9.9.9</code>, your Linux host retains working internet access even while AdGuard Home is stopped for container updates.</p>

<h2>Step 2: Deploy AdGuard Home via Docker Compose (Why Host Mode Matters)</h2>
<p>Create a dedicated directory and launch AdGuard Home using <code>network_mode: host</code>. Avoid bridge port mapping (<code>53:53</code>) here: Docker bridge NAT rewrites incoming LAN source IPs to <code>172.17.0.1</code>, making every phone, laptop, and Smart TV look like the same client in AdGuard's dashboard.</p>

<pre><code>mkdir -p ~/docker/adguardhome/work ~/docker/adguardhome/conf
cd ~/docker/adguardhome

cat &lt;&lt;'EOF' &gt; compose.yml
services:
  adguardhome:
    image: adguard/adguardhome:latest
    container_name: adguardhome
    restart: unless-stopped
    network_mode: host
    volumes:
      - ./work:/opt/adguardhome/work
      - ./conf:/opt/adguardhome/conf
EOF

docker compose up -d</code></pre>

<p>Now open <code>http://192.168.1.10:3000</code> in your browser to run the five-step setup wizard:</p>
<ol>
  <li>Set the <strong>Admin Web Interface</strong> listen interface to your LAN IP (or All Interfaces) on port <code>8080</code> (avoiding port 80 collisions if you run Caddy or Nginx on the same host).</li>
  <li>Set the <strong>DNS Server</strong> listen interface to All Interfaces on port <code>53</code>.</li>
  <li>Create a strong admin username and password, then finish the wizard and log into <code>http://192.168.1.10:8080</code>.</li>
</ol>

<p><em>Prefer bare metal on a tiny Raspberry Pi Zero 2 W?</em> Skip Docker and install the official binary in one line with <code>curl -s -S -L https://raw.githubusercontent.com/AdguardTeam/AdGuardHome/master/scripts/install.sh | sh -s -- -v</code>.</p>

<h2>Step 3: Configure Encrypted DoQ / DoH Upstreams &amp; Optimistic Caching</h2>
<p>Out of the box, AdGuard Home may default to plaintext UDP upstream DNS, allowing your ISP to log every domain your house resolves—a privacy gap explained in our <a href="/tech/dns-over-https-doh-vs-dot-vs-dnscrypt-isp-snooping-explained">DoH vs. DoT vs. DNSCrypt protocol guide</a>. Encrypt all upstream traffic in two minutes:</p>

<ol>
  <li>Open <strong>Settings &rarr; DNS settings</strong>.</li>
  <li>Replace the <strong>Upstream DNS servers</strong> list with fast encrypted DoQ (DNS-over-QUIC) and DoH resolvers:
    <pre><code>quic://dns.quad9.net
https://dns.cloudflare.com/dns-query
tls://dns.quad9.net</code></pre>
  </li>
  <li>Select <strong>Parallel requests</strong> so AdGuard races your encrypted upstreams and returns whichever answers first, cutting tail latency.</li>
  <li>Set <strong>Bootstrap DNS servers</strong> to <code>9.9.9.9</code> and <code>1.1.1.1</code> (used solely to resolve <code>dns.quad9.net</code> on boot).</li>
  <li>Scroll down to <strong>DNS cache configuration</strong>, set Cache size to <code>4194304</code> bytes (4 MB), enable <strong>Optimistic caching</strong> (serves slightly expired cache entries instantaneously in &lt;1 ms while refreshing in the background), and click <strong>Save</strong>.</li>
</ol>

<p>Click <strong>Test upstreams</strong> to verify green checkmarks. If your ISP firewall throttles UDP port 853 (blocking DoQ), stick to <code>https://dns.cloudflare.com/dns-query</code> and <code>https://dns.quad9.net/dns-query</code> over standard TCP/HTTPS port 443, and verify against ISP tampering using our <a href="/how-to/how-to-stop-isp-dns-hijacking-throttling-encrypted-dns-windows-router">ISP DNS hijacking test guide</a>.</p>

<h2>Step 4: Tune Blocklists Without Breaking Banking or Work Apps</h2>
<p>Open <strong>Filters &rarr; DNS blocklists</strong>. AdGuard ships with its solid default filter enabled; add <strong>HaGeZi's Normal DNS Blocklist</strong> (<code>https://cdn.jsdelivr.net/gh/hagezi/dns-blocklists@latest/adblock/multi.txt</code>) or <strong>OISD Big</strong> for wide tracker coverage with minimal false positives. Avoid stacking 15 overlapping mega-lists—overblocking breaks Flipkart/Amazon order links, bank OTP redirects, and work Microsoft Teams calls.</p>

<p>Whenever a household member says a link failed, open <strong>Query Log</strong>, filter by <em>Blocked</em>, and click <strong>Unblock</strong> on the exact red domain from 10 seconds ago.</p>

<h2>Step 5: Per-Client Parental Schedules, SafeSearch &amp; App Blocks</h2>
<p>AdGuard Home shines for families because you do not need to filter everyone with the same strict hammer:</p>
<ol>
  <li>Go to <strong>Settings &rarr; Client settings &rarr; Add client</strong>.</li>
  <li>Enter a friendly name (for example, <code>Kids-iPad</code>) and identify it by <strong>MAC address</strong> or DHCP static IP (remember to disable randomized private Wi-Fi MAC addresses for your home SSID on kids' tablets, or reserve static IPs).</li>
  <li>Inside the client's <strong>Settings</strong> tab, uncheck <em>Use global settings</em> and enable <strong>Enable SafeSearch</strong> (forces Google, Bing, and YouTube Restricted Mode).</li>
  <li>Open the client's <strong>Blocked services</strong> tab, toggle <strong>Use global blocked services</strong> OFF, and select services to restrict—such as <strong>TikTok</strong>, <strong>Roblox</strong>, or <strong>YouTube</strong>—and apply a <strong>Schedule</strong> (for example, pause social/video apps between 21:30 and 07:00 on school nights).</li>
</ol>

<p>You can also place Smart TVs and IoT cameras on an isolated VLAN using our <a href="/how-to/how-to-secure-home-wifi-router-guest-iot-vlan-isolation-firewall">home VLAN IoT isolation guide</a> while still routing their DNS cleanly to AdGuard Home.</p>

<h2>Step 6: Seal Browser Secure DNS &amp; IPv6 Bypass Leaks</h2>
<p>Even with AdGuard Home active on your router, modern clients sneak past local DNS through two silent escape hatches:</p>
<ul>
  <li><strong>IPv6 RDNSS / DHCPv6 Router Advertisements:</strong> If your ISP provides native IPv6, your router often advertises your ISP's IPv6 DNS server alongside your IPv4 AdGuard address. Phones prefer IPv6 DNS and skip local filtering entirely. Open your router's IPv6 LAN panel and enter your AdGuard host's static IPv6 ULA or link-local address (check with <code>ip -6 addr show</code>), or disable IPv6 DNS advertisement if your ISP router lacks custom IPv6 DNS fields.</li>
  <li><strong>Chrome, Edge &amp; Firefox Built-In Secure DNS (DoH):</strong> Desktop browsers increasingly enable <em>Use Secure DNS</em> automatically, tunneling lookups directly to Google or Cloudflare over port 443 and bypassing AdGuard Home completely. On household laptops, toggle <em>Use Secure DNS</em> OFF when inside your home LAN, or block known canary domains like <code>use-application-dns.net</code> (Firefox honors <code>NXDOMAIN</code> on this domain by automatically disabling DoH on that Wi-Fi network!).</li>
</ul>

<h2>Step 7: Add Wildcard Homelab DNS Rewrites (*.home.arpa)</h2>
<p>One killer feature separating AdGuard Home from basic DNS tools is native wildcard rewrites. Instead of memorizing port numbers like <code>192.168.1.20:8096</code> for Jellyfin or <code>192.168.1.20:9000</code> for Portainer, pair AdGuard Home with a local reverse proxy like Caddy or Nginx Proxy Manager:</p>
<ol>
  <li>Open <strong>Filters &rarr; DNS rewrites &rarr; Add DNS rewrite</strong>.</li>
  <li>Enter <code>*.home.arpa</code> (or <code>*.lan.yourdomain.com</code>) in the Domain field and your reverse proxy server IP (<code>192.168.1.20</code>) in the Answer field.</li>
  <li>Every subdomain—<code>jellyfin.home.arpa</code>, <code>nas.home.arpa</code>, <code>proxmox.home.arpa</code>—now resolves internally in under 1 millisecond without hairpinning through your public WAN IP.</li>
</ol>

<h2>Step 8: Point Router DHCP to AdGuard Home &amp; Build Zero-Downtime Failover</h2>
<p>Log into your router's <strong>LAN &rarr; DHCP Settings</strong> (never WAN DNS unless your router blocks LAN editing) and set Primary DNS to <code>192.168.1.10</code>. Crucially, <strong>do not enter <code>1.1.1.1</code> or <code>8.8.8.8</code> as Secondary DNS</strong>—devices query Secondary DNS continuously in parallel, leaking half your ads past AdGuard Home.</p>

<div class="callout">
  <strong>Zero-Downtime High Availability Tip:</strong> What happens when you reboot your mini-PC for Linux kernel updates? If you only run one DNS server, household browsing pauses for 60 seconds. Spin up a second tiny AdGuard Home instance on an old Raspberry Pi Zero 2 W or spare VM (<code>192.168.1.11</code>), put <code>192.168.1.11</code> in your router's Secondary DHCP DNS slot, and deploy <code>adguardhome-sync</code> so blocklists, custom rewrites, and kids' schedules mirror automatically every 10 minutes.
</div>

<pre><code># Automated Primary-to-Secondary sync via Docker Compose (adguardhome-sync)
services:
  adguardhome-sync:
    image: ghcr.io/bakito/adguardhome-sync:latest
    container_name: adguardhome-sync
    restart: unless-stopped
    environment:
      CRON: "*/10 * * * *"
      ORIGIN_URL: "http://192.168.1.10:8080"
      ORIGIN_USERNAME: "admin"
      ORIGIN_PASSWORD: "YourPrimaryPassword"
      REPLICA1_URL: "http://192.168.1.11:8080"
      REPLICA1_USERNAME: "admin"
      REPLICA1_PASSWORD: "YourReplicaPassword"</code></pre>

<h3>Verify Filtering, Upstream DoQ Latency &amp; Prevent Docker Log Bloat</h3>
<ul>
  <li><strong>Test From Any Terminal:</strong> Run <code>nslookup doubleclick.net 192.168.1.10</code> (or <code>dig @192.168.1.10 doubleclick.net</code>) and confirm it returns <code>0.0.0.0</code> in under <code>3 ms</code>, then query <code>example.com</code> to verify healthy upstream DoQ resolution. Inside AdGuard's <strong>Dashboard &rarr; Average processing time</strong>, healthy DoQ + optimistic cache setups routinely average <strong>8 to 20 ms</strong> globally and <strong>&lt;1 ms</strong> for cached repeats.</li>
  <li><strong>Verify DNSSEC Validation:</strong> Enable <strong>Enable DNSSEC</strong> inside <em>Settings &rarr; DNS settings</em> so AdGuard Home verifies cryptographic signatures from authoritative zones and rejects spoofed records cleanly without adding noticeable delay.</li>
  <li><strong>Limit SD Card &amp; Disk Wear:</strong> In <strong>Settings &rarr; General settings</strong>, set <strong>Query logs retention</strong> to <code>7 days</code> (or <code>24 hours</code> on Raspberry Pi microSD cards) and configure log rotation if running a busy homelab.</li>
  <li>If running multiple containers on a mini-PC, keep Docker storage lean with our <a href="/how-to/how-to-fix-docker-disk-full-overlay2-build-cache-log-bloat-linux">Docker overlay2 &amp; log cleanup guide</a>.</li>
  <li>Back up <code>~/docker/adguardhome/conf/AdGuardHome.yaml</code> to your NAS or Git—your entire DNS configuration, client schedules, and homelab rewrites live in that single portable YAML file.</li>
</ul>
""",
        "faq": [
            {
                "title": "Why should I use Docker network_mode: host instead of mapping ports 53:53?",
                "description": "Standard Docker bridge port forwarding (53:53) masquerades incoming LAN packets through Docker internal NAT gateway (such as 172.17.0.1). As a result, AdGuard Home Query Log sees every phone, laptop, and Smart TV as coming from 172.17.0.1, breaking per-client parental schedules and custom bypass rules. Using network_mode: host preserves real client LAN IPs and MAC addresses cleanly."
            },
            {
                "title": "How is AdGuard Home different from Pi-hole if I already read the Pi-hole guide?",
                "description": "As covered in our Pi-hole setup guide (#380), Pi-hole requires installing extra tools like Unbound or cloudflared if you want encrypted DNS. AdGuard Home compiles native DNS-over-HTTPS (DoH), DNS-over-TLS (DoT), and DNS-over-QUIC (DoQ) directly into one Go binary, and includes built-in one-click service blocks (TikTok, Roblox, YouTube, Discord) and SafeSearch enforcement per client."
            },
            {
                "title": "Should I pick DNS-over-QUIC (DoQ) or DNS-over-HTTPS (DoH) for AdGuard upstream?",
                "description": "DNS-over-QUIC (quic://) is faster than DoH over lossy or busy connections because QUIC runs over UDP with 0-RTT session resumption and avoids TCP head-of-line blocking. If your ISP throttles or blocks UDP port 853, fall back to DoH (https:// on port 443), which blends with normal HTTPS web traffic."
            },
            {
                "title": "Can I put 1.1.1.1 as Secondary DNS in my router alongside AdGuard Home?",
                "description": "No! Operating systems like Windows, Android, and macOS query Primary and Secondary DNS servers simultaneously or round-robin—not strictly on failure. Putting 1.1.1.1 as Secondary DNS lets 30% to 50% of ad and tracker queries bypass AdGuard Home completely. Leave Secondary DNS blank, or point it to a second AdGuard Home instance on another device."
            },
            {
                "title": "What happens if I disable systemd-resolved DNSStubListener and my container stops?",
                "description": "Because the host Linux machine still needs DNS to pull Docker images or run apt updates even if AdGuard Home is stopped, keep /etc/resolv.conf pointed to a clean upstream resolver (like 1.1.1.1 or 9.9.9.9) inside the host OS while letting AdGuard Home handle LAN clients on port 53."
            }
        ],
    },
    {
        "id": 749,
        "slug": "how-to-fix-discord-zoom-google-meet-audio-echo-mic-cutting-out-windows-mac",
        "title": "How to Fix Discord, Zoom & Google Meet Audio Echo, Muddy Bluetooth & Mic Cutting Out on Windows 11 & Mac",
        "metaTitle": "Fix Discord, Zoom & Meet Echo, Bluetooth & Mic Cutting Out",
        "metaDescription": "Fix muddy audio, echo, and mic cutouts in Discord, Zoom, and Meet on Windows 11 & Mac: stop Bluetooth HFP drops, double AI noise filters, and 48 kHz drift.",
        "metaKeywords": "discord audio robotic bluetooth headphones windows 11, disable hands free telephony bluetooth hfp, zoom google meet mic cutting out words, double noise cancellation krisp windows voice focus, audio echo feedback discord macbook, fix sample rate 48khz discord audio, bluetooth headset mic kills stereo sound, meet audio crackling",
        "description": "Fix robotic voice chat, sudden stereo-to-mono Bluetooth drops, self-echo feedback, and clipped quiet words on Windows 11 and macOS across Discord, Zoom, and Google Meet. Whenever a conference app activates the built-in microphone on Sony, Bose, or AirPods Bluetooth headphones, classic Bluetooth forces the link out of high-bitrate A2DP stereo into 8 or 16 kHz Hands-Free Profile (HFP) mono telephony. This troubleshooting guide explains how to decouple your mic from Bluetooth headphones, disable stacked AI noise suppression (Windows Voice Focus plus Discord Krisp), lock uniform 48 kHz sample rates, and eliminate acoustic or loopback echo cleanly.",
        "excerpt": "Joining a Discord call or Zoom meeting with wireless headphones should not suddenly turn rich game or music audio into a muffled AM-radio tin can—yet Bluetooth Hands-Free Profile (HFP) forces that exact 8 to 16 kHz mono downgrade the millisecond any app opens your headset mic. Worse, stacking Windows Voice Focus, Realtek console effects, and Discord Krisp clips soft consonants mid-sentence while mismatched 44.1 vs 48 kHz sample rates trigger crackles and echo. Follow this Windows 11 and macOS audio engineering checklist to isolate your input mic, stop stacked AI suppression, lock 48 kHz clocks, and kill loopback echo permanently.",
        "publishedAt": "2026-12-13T02:50:00.000Z",
        "updatedAt": "2026-12-13T02:50:00.000Z",
        "category": CATEGORY,
        "tags": ["Audio Troubleshooting", "Discord", "Zoom", "Bluetooth HFP", "Windows 11", "macOS"],
        "author": ADITYA,
        "altImage": "Windows 11 and macOS voice chat audio repair pipeline showing Bluetooth HFP vs A2DP separation, single-layer noise suppression, 48 kHz sample rate lock, and echo cancellation",
        "svg_badge": "VOICE CHAT AUDIO FIX",
        "svg_title_1": "Fix Discord & Zoom Audio",
        "svg_title_2": "Bluetooth HFP, Echo & Clips",
        "svg_sub_1": "Stop Bluetooth mono telephony downgrades, disable stacked AI noise filters,",
        "svg_sub_2": "and lock uniform 48 kHz sample rates across Windows 11 and macOS.",
        "svg_cards": [
            {
                "title": "Kill BT HFP Drop",
                "sub": "Keep A2DP stereo crisp",
                "b1": "Split USB/laptop mic input",
                "b2": "Disable Hands-Free Telephony",
                "b3": "48 kHz stereo stays intact",
            },
            {
                "title": "Stop Word Clips",
                "sub": "Single AI noise filter",
                "b1": "Disable OS Voice Focus",
                "b2": "Avoid stacked Krisp + Zoom",
                "b3": "Set manual mic sensitivity",
            },
            {
                "title": "48 kHz & Echo Fix",
                "sub": "Clean voice loopbacks",
                "b1": "Match 48 kHz input/output",
                "b2": "Disable Stereo Mix loopback",
                "b3": "Use headphones over speakers",
            },
        ],
        "diagram_title": "Discord, Zoom & Meet Voice Audio Signal Chain Repair",
        "diagram_subtitle": "Isolate Bluetooth A2DP stereo, remove stacked noise gates, and lock 48 kHz audio clocks",
        "diagram_takeaway": "Never stack OS AI noise filters with Krisp, and avoid Bluetooth headset mics during calls.",
        "diagram_steps": [
            {
                "title": "1. Separate Mic",
                "line1": "Use laptop or USB mic",
                "line2": "Disable BT Hands-Free HFP",
                "metric": "Restore full A2DP stereo",
            },
            {
                "title": "2. One Noise Filter",
                "line1": "Keep Krisp OR OS Voice",
                "line2": "Disable Realtek/OEM effects",
                "metric": "Zero clipped consonants",
            },
            {
                "title": "3. Lock 48 kHz",
                "line1": "Set 24-bit 48000 Hz across",
                "line2": "input and output devices",
                "metric": "Stop sample-rate crackle",
            },
            {
                "title": "4. Kill Echo Loop",
                "line1": "Turn off Listen to device",
                "line2": "Enable app AEC once",
                "metric": "Crystal-clear call voice",
            },
        ],
        "faq": [
            {
                "title": "Why does all sound on my Bluetooth headphones turn muffled and mono when I join Discord or Zoom?",
                "description": "Classic Bluetooth cannot carry high-bitrate stereo music (A2DP) and a microphone channel simultaneously. The instant Discord, Zoom, or Meet requests microphone input from your wireless headset, Windows or macOS switches the entire headset into Hands-Free Telephony (HFP), collapsing audio quality to 8 kHz or 16 kHz mono phone quality until you switch your mic input to a wired/USB or laptop microphone."
            },
            {
                "title": "Why does my voice cut off at the start or end of sentences even with a good microphone?",
                "description": "Stacked noise gates and AI voice suppressors are the #1 cause. When Windows Studio Effects / Realtek Noise Reduction, Discord Krisp, and Discord's automatic input sensitivity gate all process your mic in series, quiet first syllables get mistaken for keyboard taps and muted mid-word. Leave only one noise suppressor active and set input sensitivity manually."
            },
            {
                "title": "How do I stop friends on Discord or Meet from hearing my YouTube or game audio echoing back?",
                "description": "Digital loopback echo occurs either because headphone audio is leaking physically into a sensitive condenser mic, Windows 'Listen to this device' or 'Stereo Mix' is enabled, or a splitter/headset cable shares a loose ground sleeve (TRRS crosstalk). Wear closed-back headphones, disable Stereo Mix in mmsys.cpl, and check Echo Cancellation inside Discord/Zoom."
            },
            {
                "title": "Does changing Windows audio format to 192 kHz make Discord or Zoom sound better?",
                "description": "No—in fact, it frequently causes robotic stuttering, latency spikes, and pitch glitches. Discord, Zoom, Google Meet, and WebRTC voice pipelines natively process audio at 48 kHz (Opus codec). Locking both your microphone and playback device to 24-bit, 48000 Hz (Studio Quality) eliminates unnecessary real-time resampling."
            },
            {
                "title": "Why does my AirPods mic keep hijacking my Mac audio input even when I select my USB mic?",
                "description": "macOS automatically switches both input and output to AirPods whenever they wake from the case or connect over Handoff. Open System Settings > Sound > Input and lock your USB mic or MacBook built-in mic, or create a tiny background utility rule / check Sound Input after connecting AirPods before starting Zoom."
            }
        ],
        "html": """<p class="lead">Joining a Discord voice channel, Zoom standup, or Google Meet call should take one click—not five minutes of teammates shouting that you sound robotic, underwater, or completely cut off mid-sentence. Three recurring audio engineering traps cause almost every call failure on Windows 11 and macOS: Bluetooth <strong>Hands-Free Profile (HFP)</strong> collapsing stereo audio to 16 kHz mono, <strong>stacked AI noise suppression</strong> (Windows Voice Focus plus Discord Krisp) swallowing quiet words, and mismatched <code>44.1 kHz / 48 kHz</code> sample rates introducing crackles and echo. Here is how to fix all three permanently.</p>

<h2>Trap 1: Why Bluetooth Headphones Turn Muddy the Instant a Call Starts</h2>
<p>If you launch Valorant or Spotify with Sony WH-1000XM5, Bose QC, or AirPods connected, audio sounds rich and wide—until Discord or Meet opens your microphone. Instantly, background game audio drops to tinny mono AM-radio quality.</p>

<p>That happens because classic Bluetooth profiles cannot run high-quality stereo playback (<strong>A2DP</strong>) and a microphone channel simultaneously. The millisecond any app opens the headset mic, Windows and macOS switch the headset into <strong>Hands-Free Telephony (HFP)</strong>, squeezing both input and output through a narrow 8 kHz or 16 kHz mono pipe (a physical limitation separate from high-bitrate codecs covered in our <a href="/how-to/how-to-fix-bluetooth-audio-stutter-delay-android-developer-codecs">Bluetooth codec guide</a>).</p>

<h3>The Permanent Fix: Separate Your Mic From Your Bluetooth Headphones</h3>
<ol>
  <li><strong>Pick a Non-Bluetooth Input Device:</strong> In Discord (<strong>User Settings &rarr; Voice &amp; Video &rarr; Input Device</strong>), Zoom, and Google Meet, never select <em>Headset (Hands-Free)</em> as your microphone. Instead, select your laptop's built-in microphone array or a dedicated USB mic. Keep <strong>Output Device</strong> set strictly to <em>Headphones (Stereo)</em>.</li>
  <li><strong>Disable Hands-Free Telephony in Windows 11 (Stops Automatic Hijacks):</strong>
    <ul>
      <li>Press <code>Win + R</code>, type <code>control printers</code>, and press Enter (or open <strong>Settings &rarr; Bluetooth &amp; devices &rarr; Devices &rarr; More devices and printer settings</strong>).</li>
      <li>Right-click your Bluetooth headphones &rarr; <strong>Properties &rarr; Services</strong> tab.</li>
      <li>Uncheck <strong>Handsfree Telephony</strong> &rarr; click <strong>Apply &rarr; OK</strong>, then reconnect the headphones.</li>
    </ul>
  </li>
  <li><strong>macOS AirPods HFP Lock:</strong> Open <strong>System Settings &rarr; Sound &rarr; Input</strong> and explicitly select <strong>MacBook Pro Microphone</strong> or your USB microphone. Keeping input off the AirPods leaves output pinned to crisp AAC stereo.</li>
</ol>

<p>If your Bluetooth toggle vanished completely or refuses to switch profiles cleanly, inspect your driver stack using our <a href="/how-to/how-to-fix-windows-11-bluetooth-missing-toggle-disappeared-device-manager">Windows 11 Bluetooth recovery guide</a> or <a href="/how-to/how-to-fix-macos-keyboard-mouse-bluetooth-lag-interference-hid-reset">macOS Bluetooth HID reset steps</a>.</p>

<figure class="my-6"><img src="/posts/how-to-fix-discord-zoom-google-meet-audio-echo-mic-cutting-out-windows-mac-diagram.svg" alt="Voice chat audio signal chain repair diagram showing Bluetooth HFP isolation, single-layer noise reduction, 48 kHz clock alignment, and echo elimination" width="1200" height="460" /><figcaption>Voice chat clarity pipeline: decouple Bluetooth stereo playback from HFP mic channels, disable stacked AI noise filters, match 48 kHz clocks across input/output, and remove acoustic/loopback echo.</figcaption></figure>

<h2>Trap 2: Stop Stacked AI Noise Cancellation From Clipping Your Words</h2>
<p>When teammates say your sentences vanish halfway through—especially soft endings or laughter—you are usually running <strong>two or three noise suppressors in series</strong>. Each neural filter deletes more low-level frequencies until normal speech gets treated like fan hum.</p>

<table>
  <thead>
    <tr>
      <th>Platform / Layer</th>
      <th>Default Filter Running</th>
      <th>Recommended Setting When Using Krisp/Zoom</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Windows 11 Audio Enhancements</strong></td>
      <td>Voice Focus / Realtek AI Noise Reduction</td>
      <td>Turn <strong>Audio enhancements: Off</strong> in Sound Properties</td>
    </tr>
    <tr>
      <td><strong>OEM Bloatware (Acer/ASUS/Dell/HP)</strong></td>
      <td>PurifiedVoice, Waves MaxxAudio, DTS</td>
      <td>Disable mic noise gate inside OEM audio console</td>
    </tr>
    <tr>
      <td><strong>Discord</strong></td>
      <td>Krisp + Auto Input Sensitivity</td>
      <td>Keep <strong>Krisp</strong> ON, turn Auto Sensitivity OFF (manual -55 dB)</td>
    </tr>
    <tr>
      <td><strong>Zoom / Google Meet</strong></td>
      <td>Auto / Studio Noise Cancellation</td>
      <td>Keep app filter on <strong>Low/Medium</strong>; disable OS filters</td>
    </tr>
  </tbody>
</table>

<h3>Fix Windows 11 Audio Enhancements &amp; Discord Gate Clipping</h3>
<ol>
  <li>Open <strong>Windows Settings &rarr; System &rarr; Sound</strong>, scroll to <strong>Input</strong>, and click the arrow beside your active microphone.</li>
  <li>Change <strong>Audio enhancements</strong> from <em>Device Default Effects</em> to <strong>Off</strong> (this disables aggressive OEM Realtek/Intel Smart Sound noise gates—if your mic disappears entirely, check our <a href="/how-to/how-to-fix-no-sound-audio-device-missing-windows-11-realtek-drivers">Windows 11 Realtek/Intel SST audio guide</a>).</li>
  <li>Disable <strong>Automatic Gain Control (AGC)</strong> in Discord/Meet if your mic volume suddenly drops whenever you cough or laugh: inside Discord &rarr; <strong>Voice &amp; Video</strong>, turn OFF <em>Automatic Gain Control</em>, turn OFF <em>Automatically determine input sensitivity</em>, and drag the manual gate slider left to roughly <strong>-55 dB to -60 dB</strong> so the green bar lights reliably on soft whispers.</li>
  <li>If using <strong>macOS Sonoma/Sequoia</strong>, click the orange <strong>Mic</strong> icon in the top menu bar during a call and verify <strong>Voice Isolation</strong> is not stacked on top of Discord Krisp—pick <em>Standard</em> on macOS if Krisp is enabled, or <em>Voice Isolation</em> with Krisp OFF.</li>
</ol>

<h2>Trap 3: Lock Consistent 48 kHz Sample Rates to Stop Crackling &amp; Sync Drift</h2>
<p>WebRTC voice engines inside Discord, Zoom, and Google Meet process Opus audio strictly at <strong>48,000 Hz</strong>. Running a USB DAC at <code>192,000 Hz</code> or a cheap mic at <code>44,100 Hz</code> forces Windows WASAPI or macOS CoreAudio to resample packets continuously, introducing robotic jitter and buffer underruns under CPU load.</p>

<pre><code># Windows quick launch to classic Sound Control Panel
Win + R -&gt; mmsys.cpl</code></pre>

<ol>
  <li>In <code>mmsys.cpl</code>, open the <strong>Playback</strong> tab &rarr; double-click your primary speakers/headphones &rarr; <strong>Advanced</strong> tab &rarr; set Default Format to <strong>24 bit, 48000 Hz (Studio Quality)</strong> (or 16-bit 48000 Hz if 24-bit is unavailable).</li>
  <li>Uncheck <strong>Allow applications to take exclusive control of this device</strong> if Discord freezes audio when launching games.</li>
  <li>Switch to the <strong>Recording</strong> tab &rarr; double-click your microphone &rarr; <strong>Advanced</strong> tab &rarr; match it to <strong>48000 Hz</strong> (1 channel or 2 channels as listed).</li>
  <li>On <strong>macOS</strong>, press <code>Cmd + Space</code>, open <strong>Audio MIDI Setup</strong>, select both your input mic and output headphones, and set <strong>Format</strong> to <code>48,000 Hz</code>.</li>
</ol>

<h2>Step 4: Kill Self-Echo, Game Audio Leaks &amp; TRRS Ground Loops</h2>
<p>If other callers hear their own voices echoing back 300 milliseconds later, or hear your YouTube video louder than you do, trace the feedback path systematically:</p>
<ul>
  <li><strong>Turn Off Windows Loopback Monitoring:</strong> Inside <code>mmsys.cpl &rarr; Recording</code>, right-click empty space and enable <em>Show Disabled Devices</em>. Ensure <strong>Stereo Mix</strong> is <strong>Disabled</strong>. Also open your microphone's <strong>Listen</strong> tab and confirm <strong>Listen to this device</strong> is unchecked.</li>
  <li><strong>Enable App Echo Cancellation (AEC) Once:</strong> Keep <strong>Echo Cancellation</strong> turned ON inside Discord, Zoom, and Google Meet when anyone in the room uses laptop speakers—never disable AEC unless everyone is wearing closed-back headphones in a silent studio.</li>
  <li><strong>Inspect 3.5mm Y-Splitters for Analog Crosstalk:</strong> On wired gaming headsets using a single 3.5mm TRRS plug into a cheap PC front-panel splitter, shared ground return resistance leaks right/left headphone voltage directly onto the mic wire. Plugging the headset into the motherboard's rear green/pink jacks—or a $10 USB-C Apple/CX31993 dongle—separates grounds cleanly and removes digital game bleed instantly.</li>
  <li><strong>Disable Chrome/Edge Hardware Audio Offload Echo (Google Meet):</strong> If Google Meet specifically glitches on Windows laptops, open <code>chrome://settings/system</code> and toggle <strong>Use graphics acceleration when available</strong>, or check if <a href="/social/discord-voice-end-to-end-encryption-dave-protocol-server-opsec">Discord DAVE end-to-end audio</a> requires updating an outdated desktop client.</li>
</ul>

<div class="callout">
  <strong>Linux Dual-Boot Note:</strong> Running Discord or Zoom on Ubuntu/Fedora with PipeWire and seeing Bluetooth LDAC crackle or missing mic nodes? Our <a href="/how-to/how-to-fix-linux-audio-pipewire-no-sound-bluetooth-ldac-crackling">Linux PipeWire audio &amp; Bluetooth guide</a> covers <code>wpctl</code> profile switching and quantum buffer tuning.
</div>

<h2>Step 5: Platform-Specific Fixes for Windows Ducking, Zoom &amp; Google Meet</h2>
<p>Even with hardware sample rates locked to 48 kHz and Bluetooth HFP disabled, each operating system and conferencing client hides automatic audio hijacks that degrade clarity mid-meeting:</p>

<h3>Stop Windows 11 From Muting Background Audio by 80%</h3>
<p>By default, Windows lowers Spotify, browser tabs, and game volume by 80% the moment Discord or Zoom opens a voice stream—making teammates think your audio cut out when Windows actually ducked the stream.</p>
<ol>
  <li>Press <code>Win + R</code>, type <code>mmsys.cpl</code>, and open the <strong>Communications</strong> tab.</li>
  <li>Switch from <em>Reduce the volume of other sounds by 80%</em> to <strong>Do nothing</strong> &rarr; click <strong>Apply</strong>.</li>
  <li>Also disable <strong>Bluetooth Hands-Free AG Audio</strong> cleanly via Device Manager (<em>Sound, video and game controllers</em>) or inspect active audio endpoints in PowerShell:</li>
</ol>

<pre><code># List active Windows audio &amp; Bluetooth endpoints via PowerShell
Get-PnpDevice -Class AudioEndpoint | Select-Object Status, FriendlyName, InstanceId
Get-PnpDevice -Class MEDIA | Where-Object {$_.FriendlyName -match "Hands-Free"}</code></pre>

<h3>Zoom &amp; Google Meet Specific Audio Toggles</h3>
<ul>
  <li><strong>Zoom (Fix Music/Speech Pumping &amp; Voice Dropouts):</strong> Open <strong>Settings &rarr; Audio</strong>, uncheck <em>Automatically adjust microphone volume</em> (which blasts gain during silence and clips your first syllable when you speak), and set <strong>Zoom background noise suppression</strong> to <strong>Low</strong>. If you teach music, podcast, or use an XLR interface with hardware noise gating, pick <strong>Original sound for musicians</strong> and toggle it on in the top-left corner of the meeting window.</li>
  <li><strong>Google Meet (Browser WebRTC Gain &amp; Echo):</strong> Click the three dots &rarr; <strong>Settings &rarr; Audio</strong>, toggle <strong>Noise cancellation</strong> OFF if your desktop mic or macOS Voice Isolation is already filtering room fans, and turn OFF <strong>Adaptive audio</strong> when two people are not sharing one laptop in a conference room.</li>
  <li><strong>Discord Hardware Subsystem Toggle:</strong> If Discord specifically crackles on Windows 11 after a GPU driver update while Zoom works fine, go to <strong>Discord &rarr; Voice &amp; Video &rarr; Audio Subsystem</strong> and switch from <em>Standard</em> to <strong>Legacy</strong> (or back to Standard after testing), and turn OFF <em>Attenuation</em> so Discord stops ducking your other apps.</li>
</ul>

<h2>Step 6: Hardware Mic Gain Staging &amp; Acoustic Room Hygiene</h2>
<p>Software DSP can only rescue so much bad physics. Follow three microphone placement rules to give your codec clean raw input before any algorithm touches it:</p>
<ul>
  <li><strong>Keep 15–20 cm Distance With Cardioid Mics:</strong> Sitting 60 cm away from a laptop mic forces AGC to crank +24 dB of digital gain, amplifying mechanical keyboards and ceiling fans. Bring a USB or boom mic within one hand-span (15–20 cm) at a 45-degree angle off-axis from your mouth to eliminate harsh <em>p/b</em> plosives naturally.</li>
  <li><strong>Set Physical Dial Gain to 60–70% Peak:</strong> Speak loudly into Discord Mic Test and adjust the physical knob on your Blue Yeti, Fifine, or Focusrite interface so peaks land cleanly in the yellow/upper-green zone (<code>-12 dBFS</code> to <code>-6 dBFS</code>) without ever slamming into clipping red.</li>
  <li><strong>Understand ANC Sidetone Limits:</strong> Active noise cancellation earbuds mask your own voice physically (see our <a href="/tech/active-noise-cancellation-anc-phase-inversion-feedforward-feedback">ANC phase inversion physics breakdown</a>), causing people to shout unconsciously—enable subtle ambient/transparency sidetone if your headset supports it without engaging HFP.</li>
</ul>

<h2>Quick 60-Second Pre-Call Diagnostic Checklist</h2>
<ol>
  <li>Open <strong>Discord Mic Test</strong> (<em>Voice &amp; Video &rarr; Let's Check</em>) or Zoom <strong>Settings &rarr; Audio &rarr; Test Mic</strong> and read one normal sentence aloud without raising your voice.</li>
  <li>Confirm your playback music stays wide stereo while Mic Test runs—if music collapses to mono, Bluetooth HFP is still active.</li>
  <li>Verify no consonants clip at the beginning of words—if they do, turn off Windows Audio Enhancements or disable one layer of noise reduction.</li>
  <li>Confirm the loopback meter stays flat at zero when tapping your desk or playing a short YouTube clip in headphones.</li>
</ol>
""",
        "faq": [
            {
                "title": "Why does all sound on my Bluetooth headphones turn muffled and mono when I join Discord or Zoom?",
                "description": "Classic Bluetooth cannot carry high-bitrate stereo music (A2DP) and a microphone channel simultaneously. The instant Discord, Zoom, or Meet requests microphone input from your wireless headset, Windows or macOS switches the entire headset into Hands-Free Telephony (HFP), collapsing audio quality to 8 kHz or 16 kHz mono phone quality until you switch your mic input to a wired/USB or laptop microphone."
            },
            {
                "title": "Why does my voice cut off at the start or end of sentences even with a good microphone?",
                "description": "Stacked noise gates and AI voice suppressors are the #1 cause. When Windows Studio Effects / Realtek Noise Reduction, Discord Krisp, and Discord automatic input sensitivity gate all process your mic in series, quiet first syllables get mistaken for keyboard taps and muted mid-word. Leave only one noise suppressor active and set input sensitivity manually."
            },
            {
                "title": "How do I stop friends on Discord or Meet from hearing my YouTube or game audio echoing back?",
                "description": "Digital loopback echo occurs either because headphone audio is leaking physically into a sensitive condenser mic, Windows Listen to this device or Stereo Mix is enabled, or a splitter/headset cable shares a loose ground sleeve (TRRS crosstalk). Wear closed-back headphones, disable Stereo Mix in mmsys.cpl, and check Echo Cancellation inside Discord/Zoom."
            },
            {
                "title": "Does changing Windows audio format to 192 kHz make Discord or Zoom sound better?",
                "description": "No—in fact, it frequently causes robotic stuttering, latency spikes, and pitch glitches. Discord, Zoom, Google Meet, and WebRTC voice pipelines natively process audio at 48 kHz (Opus codec). Locking both your microphone and playback device to 24-bit, 48000 Hz (Studio Quality) eliminates unnecessary real-time resampling."
            },
            {
                "title": "Why does my AirPods mic keep hijacking my Mac audio input even when I select my USB mic?",
                "description": "macOS automatically switches both input and output to AirPods whenever they wake from the case or connect over Handoff. Open System Settings > Sound > Input and lock your USB mic or MacBook built-in mic, and verify Sound Input after connecting AirPods before starting Zoom."
            }
        ],
    },
    {
        "id": 750,
        "slug": "how-to-check-fiber-ont-router-optical-signal-power-rx-dbm-fix-los",
        "title": "How to Check Fiber ONT Optical Power (Rx dBm) & Fix Blinking Red LOS on Airtel, JioFiber & BSNL FTTH",
        "metaTitle": "Check Fiber ONT Optical Rx Power (dBm) & Fix Blinking Red LOS",
        "metaDescription": "Read Airtel Xstream, JioFiber, ACT, and BSNL FTTH ONT diagnostics: check Rx Optical Power (-15 to -25 dBm), Tx dBm, fiber bends, and SC/APC ferrule care.",
        "metaKeywords": "check fiber ont rx optical power dbm, airtel xstream jiofiber blinking red los fix, healthy rx power range ftth ont, -28 dbm fiber internet micro drops, sc apc green vs sc upc blue fiber connector, clean fiber optic patch cord ont, ont pon light blinking registration, tx optical power ftth",
        "description": "Inspect your Airtel Xstream, JioFiber, ACT, or BSNL FTTH ONT optical telemetry before waiting days for a broadband technician visit. Random Wi-Fi freezes, packet loss spikes, and a blinking red LOS LED usually trace straight to weak laser light arriving at your home ONT transceiver. This field guide explains how to log into your GPON/XGS-PON ONT diagnostics page, interpret Rx Optical Power (-15 dBm to -25 dBm healthy vs -28 dBm borderline failure) and Tx Power (+1.5 to +5 dBm), spot sharp indoor fiber bends, handle green SC/APC versus blue SC/UPC ferrules safely, and distinguish physical fiber cuts from OLT PON registration blocks.",
        "excerpt": "When your fiber broadband blinks a red LOS light or drops video calls every twenty minutes, ISP customer care almost always starts with a scripted router reboot. Logging directly into your Airtel Xstream, JioFiber, ACT, or BSNL FTTH ONT web diagnostics lets you see the exact laser health inside the glass fiber in thirty seconds. Learn how to read Rx Optical Power (-15 to -25 dBm healthy versus -28 to -32 dBm micro-drops), verify Tx Power, rescue tightly kinked white indoor simplex pigtails, tell green SC/APC apart from blue SC/UPC connectors without scratching ferrules, and identify OLT PON authentication blocks.",
        "publishedAt": "2026-12-13T02:40:00.000Z",
        "updatedAt": "2026-12-13T02:40:00.000Z",
        "category": CATEGORY,
        "tags": ["Fiber Broadband", "FTTH", "ONT", "Optical Power", "Networking", "Troubleshooting"],
        "author": DEEPAK,
        "altImage": "FTTH fiber ONT optical diagnostics workflow showing Rx dBm power scale, indoor fiber bend inspection, SC/APC ferrule care, and OLT PON status check",
        "svg_badge": "FTTH ONT DIAGNOSTICS",
        "svg_title_1": "Check Fiber ONT Rx Power",
        "svg_title_2": "dBm Ranges & Fix Red LOS",
        "svg_sub_1": "Read Airtel, JioFiber & BSNL ONT optical levels (-15 to -25 dBm healthy),",
        "svg_sub_2": "spot tight fiber bends, and separate dirty ferrules from OLT drops.",
        "svg_cards": [
            {
                "title": "Read Rx & Tx dBm",
                "sub": "Optical laser budget",
                "b1": "-15 to -25 dBm = Healthy",
                "b2": "-28 to -32 dBm = Micro-drops",
                "b3": "Tx +1.5 to +5 dBm normal",
            },
            {
                "title": "Inspect Patch Cord",
                "sub": "Indoor glass protection",
                "b1": "Fix sharp 90-degree kinks",
                "b2": "Green SC/APC vs Blue UPC",
                "b3": "Never blow spit on ferrule",
            },
            {
                "title": "LOS vs PON LEDs",
                "sub": "Pinpoint exact fault",
                "b1": "Red LOS = No laser light",
                "b2": "Blinking PON = OLT block",
                "b3": "Attach screenshot to ticket",
            },
        ],
        "diagram_title": "FTTH Fiber ONT Optical Signal & Red LOS Triage Pipeline",
        "diagram_subtitle": "Diagnose Airtel, JioFiber & BSNL fiber drops via Rx dBm, bend radius, and OLT sync",
        "diagram_takeaway": "Healthy GPON Rx sits between -15 and -25 dBm; worse than -27 dBm demands line repair.",
        "diagram_steps": [
            {
                "title": "1. Open ONT UI",
                "line1": "Login to 192.168.1.1 / .29.1",
                "line2": "Open Optical Info status",
                "metric": "Read Rx, Tx & Temp values",
            },
            {
                "title": "2. Check LED State",
                "line1": "Red LOS = physical dark",
                "line2": "Blinking PON = OLT sync",
                "metric": "Physical vs auth fault",
            },
            {
                "title": "3. Trace Patch Cord",
                "line1": "Loosen tight cable ties",
                "line2": "Match green SC/APC plug",
                "metric": "Recover 2-6 dBm light",
            },
            {
                "title": "4. Escalate Cleanly",
                "line1": "Log Rx dBm & ONT serial",
                "line2": "Request splitter splice fix",
                "metric": "Skip Tier-1 reboot loops",
            },
        ],
        "faq": [
            {
                "title": "What is the healthy Rx Optical Power range for Airtel Xstream, JioFiber, and BSNL FTTH?",
                "description": "For standard GPON and XGS-PON residential fiber connections, healthy Rx Optical Power sits between -15 dBm and -25 dBm (note that -18 dBm is stronger than -26 dBm because the scale is negative). Readings between -26 dBm and -27.9 dBm run marginally, while -28 dBm to -32 dBm triggers CRC frame errors, micro-drops, and a blinking red LOS light."
            },
            {
                "title": "Can I plug a blue SC/UPC fiber patch cord into a green SC/APC port on my ONT?",
                "description": "Never mix green SC/APC (angled 8-degree polish) and blue SC/UPC (flat polish) connectors! Forcing a flat blue plug against an angled green ferrule leaves an air gap that causes massive back-reflection (3 to 8 dB signal loss) and can permanently chip or crack the ceramic ferrule inside your ONT."
            },
            {
                "title": "What is the difference between a blinking red LOS light and a blinking green PON light?",
                "description": "A blinking red LOS (Loss of Signal) LED means zero or insufficient laser light is reaching the ONT optical receiver—caused by a cut outdoor drop cable, snapped indoor patch cord, disconnected wall rosette, or faulty splitter port. A blinking green PON/AUTH light with LOS off means laser light is arriving cleanly, but the ISP's OLT is rejecting your ONT's serial number, LOID, or MAC registration."
            },
            {
                "title": "Is it safe to blow on a dirty fiber optic connector or wipe it with my shirt?",
                "description": "No—never blow on a fiber ferrule with your mouth (microscopic saliva droplets bake onto the glass core under laser heat) and never rub it on a shirt. Use an alcohol-free fiber clean clicker pen or a lint-free optical wipe lightly moistened with 99% isopropyl alcohol, then re-seat until you feel a crisp click."
            },
            {
                "title": "Can optical power be too strong (for example -5 dBm) and damage my ONT?",
                "description": "Yes. Standard GPON Class B+ ONTs expect Rx power no hotter than -8 dBm (some max at -7 dBm). If you live right next to an unattenuated OLT port and see Rx stronger than -8 dBm, the laser can saturate or degrade the photodiode; technicians add a 5 dB or 10 dB inline optical attenuator."
            }
        ],
        "html": """<p class="lead">When your fiber internet drops every fifteen minutes or suddenly flashes a <strong>blinking red LOS</strong> light, calling ISP customer support usually traps you in twenty minutes of scripted router reboots. Before booking a technician, open your <strong>ONT (Optical Network Terminal)</strong> web diagnostics page. In thirty seconds, you can read the exact laser light level arriving through the glass strand—<strong>Rx Optical Power (dBm)</strong>—along with <strong>Tx Power</strong>, module temperature, and PON registration state. Knowing whether your signal sits at a healthy <code>-19 dBm</code> or a failing <code>-29 dBm</code> lets you fix simple indoor kinks immediately or escalate a street splice fault with hard proof.</p>

<h2>How to Access Your Airtel, JioFiber, ACT, or BSNL ONT Diagnostics</h2>
<p>Connect a laptop or phone to your ONT router via Ethernet or Wi-Fi and open the gateway admin page in a browser. If you put your ISP ONT into bridge mode behind your own router, plug directly into an ONT LAN port or use your bridge management route (learn more about bridge mode in our <a href="/how-to/how-to-fix-strict-nat-double-nat-router-cgnat-gaming-port-forwarding">Double NAT &amp; CGNAT router guide</a>):</p>

<ul>
  <li><strong>Airtel Xstream Fiber (Nokia / Huawei / Sercomm / ZTE):</strong> Open <code>http://192.168.1.1</code> &rarr; log in (default credentials printed on the ONT sticker) &rarr; navigate to <strong>Status &rarr; Optical Information</strong> or <strong>Network &rarr; GPON / WAN Status</strong>.</li>
  <li><strong>JioFiber (JCO / Arcadyan / Skyworth):</strong> Open <code>http://192.168.29.1</code> &rarr; sign in &rarr; go to <strong>Status &rarr; GPON / Optical Diagnostics</strong> (some locked firmware builds hide Rx power inside <em>System &rarr; WAN / Fibre Status</em>).</li>
  <li><strong>BSNL / RailWire / Local FTTH (Syrotech / Netlink / TP-Link / Genexis):</strong> Open <code>http://192.168.1.1</code> (or <code>192.168.1.254</code>) &rarr; open <strong>Status &rarr; PON</strong> or <strong>Optical Power Info</strong>.</li>
</ul>

<figure class="my-6"><img src="/posts/how-to-check-fiber-ont-router-optical-signal-power-rx-dbm-fix-los-diagram.svg" alt="FTTH ONT optical signal diagnostics diagram showing Rx power thresholds, LOS vs PON LED triage, patch cord bend inspection, and ticket escalation" width="1200" height="460" /><figcaption>FTTH troubleshooting flow: log into your ONT Optical Info panel, read Rx/Tx dBm against GPON thresholds, distinguish red LOS from blinking PON auth drops, and check indoor fiber bends safely.</figcaption></figure>

<h2>Reading Rx Optical Power, Tx Power &amp; Laser Bias Voltage</h2>
<p>Remember that <code>dBm</code> is a logarithmic negative scale for received fiber power: <strong>-18 dBm is much stronger light than -27 dBm</strong>. Every <code>3 dB</code> drop cuts received optical laser intensity in half.</p>

<table>
  <thead>
    <tr>
      <th>Rx Optical Power (GPON / XGS-PON)</th>
      <th>Signal Health</th>
      <th>Real-World Behavior</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>-8 dBm to -14 dBm</strong></td>
      <td>Hot / Very Strong</td>
      <td>Works fine down to -8 dBm; hotter than -7 dBm risks saturating photodiode (needs attenuator)</td>
    </tr>
    <tr>
      <td><strong>-15 dBm to -24 dBm</strong></td>
      <td><strong>Optimal / Healthy</strong></td>
      <td>Zero optical packet loss; full fiber speed and stable latency</td>
    </tr>
    <tr>
      <td><strong>-25 dBm to -27.5 dBm</strong></td>
      <td>Marginal / Aging Splice</td>
      <td>Usually stays online, but temperature swings or wind cause random CRC errors and jitter</td>
    </tr>
    <tr>
      <td><strong>-28 dBm to -32 dBm</strong></td>
      <td><strong>Critical / Failing</strong></td>
      <td>Frequent PPPoE drops, VoIP freezes, and blinking red <code>LOS</code> during peak heat</td>
    </tr>
    <tr>
      <td><strong>-40 dBm / N/A / -inf</strong></td>
      <td>Dark Fiber / Cut</td>
      <td>Zero laser light arriving—severed drop cable, unplugged wall box, or dead OLT port</td>
    </tr>
  </tbody>
</table>

<p>Check three companion metrics on the exact same screen:</p>
<ul>
  <li><strong>Tx Optical Power:</strong> Healthy ONT transmit power sits between <strong>+0.5 dBm and +5.0 dBm</strong>. If Tx reads <code>-40 dBm</code> or <code>0.00</code> while Rx looks normal, the ONT's own transmit laser diode has failed—the ISP must swap the ONT unit.</li>
  <li><strong>Transceiver Temperature:</strong> Normal passive-cooled ONTs run between <strong>38&deg;C and 62&deg;C</strong>. Above <strong>72&deg;C</strong> (common inside closed wooden TV cabinets), laser bias current spikes and triggers thermal disconnects.</li>
  <li><strong>Voltage &amp; Bias Current:</strong> Supply voltage should stay near <code>3.2V–3.4V</code>; erratic drops point to a failing 12V DC wall power brick rather than a fiber cut!</li>
</ul>

<p>Once optical levels are verified healthy, if gaming or Zoom still lags, run an MTR trace using our <a href="/how-to/how-to-diagnose-packet-loss-jitter-fiber-internet-pingplotter-mtr">fiber packet loss &amp; jitter MTR guide</a> or fix upstream congestion via our <a href="/how-to/how-to-stop-router-bufferbloat-fix-gaming-ping-spikes-sqm">router SQM bufferbloat guide</a>.</p>

<h2>LED Triage: Blinking Red LOS vs. Blinking Green PON</h2>
<p>Before touching any cable, inspect the front LEDs on the ONT:</p>
<ul>
  <li><strong>Blinking Red <code>LOS</code> (Loss of Signal):</strong> Physical optical failure. Either no light reaches the receiver or Rx dropped below the sensitivity floor (~-28 to -30 dBm). Check indoor patch cords first, then check outdoor splices.</li>
  <li><strong><code>LOS</code> Off + Blinking Green <code>PON</code> / <code>AUTH</code>:</strong> Light is reaching the ONT fine, so your glass cable is intact—but the ISP's street-side <strong>OLT (Optical Line Terminal)</strong> is refusing registration. Common causes include an unpaid/suspended billing state, a rogue ONT transmitting continuously on your shared splitter (blocking the PON tree), or a mismatched ONT serial/MAC after swapping routers without ISP MAC binding.</li>
  <li><strong>Solid Green <code>PON</code> + Red/Off <code>Internet</code> / <code>WAN</code>:</strong> Optical link and OLT registration are 100% healthy! The issue is strictly PPPoE credentials, DHCP lease, or DNS upstream at the ISP BNG router—do <em>not</em> let a technician cut your fiber splice for a PPPoE timeout.</li>
</ul>

<h2>Step-by-Step Physical Inspection: Fix Indoor Micro-Bends &amp; Dirty Connectors</h2>
<p>That thin white or yellow simplex patch cord running from your white wall junction box (ATB / rosette) to the bottom of your ONT contains a hair-thin strand of glass. Even if the plastic jacket looks unbroken, sharp bends leak light straight out of the fiber cladding (macro-bending attenuation).</p>

<h3>1. Check Minimum Bend Radius (The 3 cm Rule)</h3>
<ol>
  <li>Unplug or gently move your TV stand/desk away from the wall and trace the entire white patch cord from the wall rosette to the ONT.</li>
  <li>Look for <strong>tight 90-degree corners</strong> stapled behind furniture, cable ties cinching the fiber flat, or heavy power strips resting on the cord.</li>
  <li>Keep every fiber loop wider than a <strong>5 cm (2-inch) diameter</strong>—roughly the size of a soda can or coffee cup rim. Straightening one pinched corner behind a sofa regularly recovers <strong>3 dBm to 8 dBm</strong> of Rx signal instantly!</li>
</ol>

<h3>2. Match Green SC/APC vs. Blue SC/UPC Connectors</h3>
<p>Look at the plastic connector housing plugged into the bottom of your ONT and inside your wall rosette:</p>
<ul>
  <li><strong>Green Housing (SC/APC):</strong> Features an 8-degree angled ferrule endface designed to prevent back-reflection on FTTH GPON networks.</li>
  <li><strong>Blue Housing (SC/UPC):</strong> Features a flat-polished endface common on older media converters and Ethernet switches.</li>
</ul>

<div class="callout">
  <strong>Never Mix Green and Blue Plugs—and Never Blow With Your Mouth:</strong> Plugging a blue flat SC/UPC cord into a green angled SC/APC socket crushes the angled tip against a flat surface, causing 4–8 dB loss and permanent glass scratches. Similarly, never blow spit onto a fiber tip or wipe it on a T-shirt: invisible moisture and oil films scorch under the 1490 nm laser and turn a quick clean into a dead port.
</div>

<h3>3. Safe Connector Re-Seat &amp; Cleaning</h3>
<ol>
  <li><strong>Never stare directly into the fiber cord or ONT optical port</strong>—1310/1490 nm infrared lasers are completely invisible to the human eye yet can damage retinal tissue.</li>
  <li>Unplug the green SC/APC boot gently by the square outer sleeve (never yank the thin white cord).</li>
  <li>If you own a 1.25 mm/2.5 mm <strong>SC Fiber Optic Cleaner Click Pen</strong> (under Rs 500 / $8), click it twice into the ferrule and once into the ONT adapter sleeve. Otherwise, lightly dab the ceramic tip only with a lint-free microfiber optical cloth dampened with 99% isopropyl alcohol and let it dry for 15 seconds.</li>
  <li>Push the plug firmly back into the ONT until you hear a crisp mechanical <strong>click</strong>, then refresh the Optical Status page to see if Rx dBm improved.</li>
</ol>

<h2>Understanding GPON Optical Budgets &amp; Bridge Mode Access</h2>
<p>Every FTTH connection shares a single laser at the ISP's central office OLT across 32 or 64 homes through passive optical splitters. A standard GPON Class B+ link provides roughly <code>28 dB</code> of total optical budget: the OLT launches at <code>+3 dBm</code>, each 1:32 passive splitter consumes <code>~16–17 dB</code>, and field fusion splices plus mechanical SC connectors consume another <code>2–4 dB</code>, leaving your home ONT right around <code>-18 dBm</code> to <code>-21 dBm</code>. Because seasonal heat expands plastic splitter couplers and rainwater seeps into unsealed pole FAT boxes, a borderline <code>-25 dBm</code> installation in winter frequently crosses into <code>-28.5 dBm</code> packet loss during peak summer afternoons.</p>

<h3>Accessing ONT Diagnostics When Running Bridge Mode</h3>
<p>If you disabled Wi-Fi on your Airtel or BSNL ONT and bridged it to your own OpenWrt, ASUS, or UniFi router, typing <code>192.168.1.1</code> hits your personal router instead of the ONT:</p>
<ul>
  <li><strong>Direct Laptop Test:</strong> Unplug the Ethernet patch cable from your personal router's WAN port, plug it straight into your laptop, assign a static IPv4 address on the ONT's subnet (such as <code>192.168.1.50 / 255.255.255.0</code>), and open <code>http://192.168.1.1</code>.</li>
  <li><strong>Permanent OpenWrt/Router Alias:</strong> Add an extra IP alias (<code>192.168.1.2/24</code>) on your router's physical WAN interface with Masquerade NAT enabled—you can then open the ONT Optical Info page anytime from any phone on your Wi-Fi without unplugging cables.</li>
</ul>

<h3>Separate ONT Power Reboots From Fiber Drops in 10 Seconds</h3>
<p>Before blaming the outdoor drop cable, check the <strong>System Uptime</strong> counter on the ONT status page and run a quick dual-ping check from a wired terminal:</p>
<pre><code># Ping your ONT gateway and an external resolver simultaneously
ping -t 192.168.1.1        # Windows continuous ping to ONT
mtr -r -c 30 1.1.1.1       # Linux/macOS path trace to spot hop 1 vs hop 3 loss</code></pre>
<p>If <strong>System Uptime</strong> reset to <code>00:02:15</code> right after your internet dropped, a sagging 12V DC adapter or overheating ONT CPU rebooted the hardware—swap the 12V 1.5A power brick or move the ONT out of an unventilated cabinet.</p>

<h2>When to Escalate to Your ISP (And Exactly What to Write)</h2>
<p>If your indoor patch cord has gentle curves, sits snugly clicked in place, and your ONT still reports <code>Rx Optical Power: -29.4 dBm</code> (or <code>-40 dBm</code>) while neighbors on your building splitter also lost service, the fault lies in an outdoor fusion splice, a bent pole enclosure, or water ingress inside the street FAT box.</p>

<p>Take a screenshot of the <strong>Optical Info</strong> screen showing your Rx/Tx dBm and ONT Serial Number, and paste those exact numbers into your Airtel Thanks, MyJio, or ISP support ticket: <em>ONT Rx Optical Power dropped to -29.8 dBm causing intermittent LOS; indoor patch cord inspected with no kinks—please dispatch splicer to check FAT/splitter port attenuation.</em> Technicians immediately skip Tier-1 Wi-Fi scripts and bring an optical power meter and fusion splicer on the first visit. While waiting on line repair, you can also review our <a href="/tech/fiber-broadband-vs-5g-airfiber-which-is-better">Fiber vs. 5G AirFiber reliability comparison</a> or optimize internal home coverage with a <a href="/how-to/how-to-extend-wifi-range-ethernet-backhaul-ap-mode-vs-repeater">wired Access Point setup</a>.</p>
""",
        "faq": [
            {
                "title": "What is the healthy Rx Optical Power range for Airtel Xstream, JioFiber, and BSNL FTTH?",
                "description": "For standard GPON and XGS-PON residential fiber connections, healthy Rx Optical Power sits between -15 dBm and -25 dBm (note that -18 dBm is stronger than -26 dBm because the scale is negative). Readings between -26 dBm and -27.9 dBm run marginally, while -28 dBm to -32 dBm triggers CRC frame errors, micro-drops, and a blinking red LOS light."
            },
            {
                "title": "Can I plug a blue SC/UPC fiber patch cord into a green SC/APC port on my ONT?",
                "description": "Never mix green SC/APC (angled 8-degree polish) and blue SC/UPC (flat polish) connectors! Forcing a flat blue plug against an angled green ferrule leaves an air gap that causes massive back-reflection (3 to 8 dB signal loss) and can permanently chip or crack the ceramic ferrule inside your ONT."
            },
            {
                "title": "What is the difference between a blinking red LOS light and a blinking green PON light?",
                "description": "A blinking red LOS (Loss of Signal) LED means zero or insufficient laser light is reaching the ONT optical receiver—caused by a cut outdoor drop cable, snapped indoor patch cord, disconnected wall rosette, or faulty splitter port. A blinking green PON/AUTH light with LOS off means laser light is arriving cleanly, but the ISP OLT is rejecting your ONT serial number, LOID, or MAC registration."
            },
            {
                "title": "Is it safe to blow on a dirty fiber optic connector or wipe it with my shirt?",
                "description": "No—never blow on a fiber ferrule with your mouth (microscopic saliva droplets bake onto the glass core under laser heat) and never rub it on a shirt. Use an alcohol-free fiber clean clicker pen or a lint-free optical wipe lightly moistened with 99% isopropyl alcohol, then re-seat until you feel a crisp click."
            },
            {
                "title": "Can optical power be too strong (for example -5 dBm) and damage my ONT?",
                "description": "Yes. Standard GPON Class B+ ONTs expect Rx power no hotter than -8 dBm (some max at -7 dBm). If you live right next to an unattenuated OLT port and see Rx stronger than -8 dBm, the laser can saturate or degrade the photodiode; technicians add a 5 dB or 10 dB inline optical attenuator."
            }
        ],
    },
    {
        "id": 751,
        "slug": "how-to-configure-ups-battery-backup-auto-shutdown-pc-nas-nut-apcupsd",
        "title": "How to Configure UPS Auto-Shutdown for PC, Synology, TrueNAS & Proxmox With NUT & apcupsd (2026)",
        "metaTitle": "Configure UPS Auto-Shutdown for PC & NAS (NUT & apcupsd)",
        "metaDescription": "Automate UPS power-cut shutdowns on Windows, TrueNAS, Synology, and Proxmox with NUT & apcupsd: set 25% thresholds, order VM/NAS halt, and fix USB drops.",
        "metaKeywords": "nut network ups tools setup ubuntu proxmox truenas, apcupsd windows linux auto shutdown ups, ups battery charge low 25 percent threshold, synology nas ups server nut client, usb selective suspend ups hid disconnect windows, graceful shutdown order vm zfs nas router, cyberpower apc eaton linux nut driver, ups auto shutdown",
        "description": "Protect your desktop PC, Synology or TrueNAS ZFS storage pool, and Proxmox homelab against sudden power cuts by automating graceful UPS shutdowns with Network UPS Tools (NUT) and apcupsd. Simply plugging a tower or NAS into an APC, CyberPower, or Eaton battery backup buys runtime, not data safety—without USB HID telemetry, machines crash the moment lead-acid batteries collapse under load. This guide covers wiring USB HID cables, configuring a NUT upsd primary server with client agents, setting safe 25% charge thresholds, sequencing shutdowns from VMs to ZFS pools to your router last, and disabling Windows USB Selective Suspend.",
        "excerpt": "A UPS battery backup without a USB monitoring cable is just a delayed hard crash—once the battery hits voltage collapse, open Windows filesystems, Proxmox VMs, and TrueNAS ZFS pools lose inflight writes instantly. Using Network UPS Tools (NUT) or apcupsd, one primary server reads live charge percentage and runtime over USB HID and broadcasts clean shutdown commands to every machine on your LAN. Follow this homelab guide to wire APC, CyberPower, or Eaton UPS units, set safe 25% low-battery thresholds, enforce proper VM-to-NAS-to-router shutdown sequencing, and prevent Windows USB Selective Suspend from dropping your UPS monitor.",
        "publishedAt": "2026-12-13T02:30:00.000Z",
        "updatedAt": "2026-12-13T02:30:00.000Z",
        "category": CATEGORY,
        "tags": ["UPS", "Homelab", "NUT", "apcupsd", "TrueNAS", "Proxmox"],
        "author": DEEPAK,
        "altImage": "Network UPS Tools (NUT) automated blackout shutdown pipeline showing USB HID telemetry, 25 percent battery threshold, VM and ZFS NAS shutdown order, and router last-off",
        "svg_badge": "HOMELAB POWER SAFETY",
        "svg_title_1": "UPS Auto-Shutdown Setup",
        "svg_title_2": "NUT, apcupsd, PC & ZFS NAS",
        "svg_sub_1": "Automate blackout shutdowns across Windows, Proxmox, and TrueNAS via NUT",
        "svg_sub_2": "with 25% safe battery thresholds and clean VM-to-router sequencing.",
        "svg_cards": [
            {
                "title": "USB HID Telemetry",
                "sub": "NUT upsd & apcupsd",
                "b1": "Bind usbhid-ups driver",
                "b2": "Disable Win USB suspend",
                "b3": "Verify upsc live metrics",
            },
            {
                "title": "25% Safe Floor",
                "sub": "Beat lead-acid drop",
                "b1": "Set battery.charge.low=25",
                "b2": "Avoid 5% voltage collapse",
                "b3": "Account for battery aging",
            },
            {
                "title": "Ordered Shutdown",
                "sub": "VMs -> NAS -> Router",
                "b1": "Halt Proxmox VMs first",
                "b2": "Export TrueNAS ZFS cleanly",
                "b3": "Keep switch/ONT up last",
            },
        ],
        "diagram_title": "Blackout Graceful Shutdown Sequence With NUT & apcupsd",
        "diagram_subtitle": "USB HID monitoring, 25% battery threshold, and ordered VM, ZFS NAS, and PC shutdowns",
        "diagram_takeaway": "Shut down at 25% charge or 300s runtime—never wait for 5% lead-acid voltage collapse.",
        "diagram_steps": [
            {
                "title": "1. USB HID Link",
                "line1": "Connect APC/CyberPower USB",
                "line2": "NUT upsd reads charge & load",
                "metric": "ONBATT event triggered",
            },
            {
                "title": "2. Safe Threshold",
                "line1": "Set battery.charge.low=25",
                "line2": "Wait 60s for short blips",
                "metric": "Avoids battery collapse",
            },
            {
                "title": "3. Ordered Clients",
                "line1": "Halt VMs & Windows PC first",
                "line2": "Flush & unmount ZFS NAS",
                "metric": "FINALDELAY 60-90s sync",
            },
            {
                "title": "4. UPS Power-Off",
                "line1": "Primary issues upsdrvctl",
                "line2": "Auto-boot on AC return",
                "metric": "Zero ZFS/NTFS corruption",
            },
        ],
        "faq": [
            {
                "title": "Should I use Network UPS Tools (NUT) or apcupsd for my home setup?",
                "description": "Use apcupsd if you own a single APC Smart-UPS or Back-UPS connected to one Windows or Linux PC and want five-minute setup. Choose NUT (Network UPS Tools) whenever you run mixed hardware (CyberPower, Eaton, APC, Vertiv) or want a Raspberry Pi, Synology NAS, or Proxmox server to act as a central upsd network server broadcasting shutdown alerts to multiple PCs and VMs."
            },
            {
                "title": "Why is waiting until 5% UPS battery dangerous for a NAS or gaming PC?",
                "description": "Sealed Lead-Acid (SLA) batteries inside consumer UPS units do not discharge linearly like smartphone lithium batteries. As SLA cells age past 18 months, battery percentage can plunge from 28% straight to 0% inverter cut-off in ten seconds—killing power mid-shutdown while TrueNAS is still flushing ZFS transaction groups. Set your shutdown trigger at 25% to 30% battery (or 300 seconds runtime remaining)."
            },
            {
                "title": "Why does my Windows 11 PC stop seeing the CyberPower or APC UPS over USB after sleeping?",
                "description": "Windows USB Selective Suspend frequently puts the HID Battery Monitor interface to sleep after idle periods, causing apcupsd or WinNUT to report COMMLOST. Disabling Selective Suspend in Power Options and unchecking 'Allow the computer to turn off this device to save power' on the HID UPS Battery device in Device Manager fixes the drop permanently."
            },
            {
                "title": "In what order should devices shut down when the UPS battery runs low?",
                "description": "Always shut down compute workloads and hypervisor VMs first (Proxmox guests, Docker stacks, Windows desktops) while your NAS and network switch remain online so VMs can unmount iSCSI/NFS shares cleanly. Shut down your TrueNAS or Synology storage pool second-to-last, and keep the router/ONT/switch powered until the very end so NUT shutdown packets reach every client."
            },
            {
                "title": "How do my servers turn back on automatically after electricity returns?",
                "description": "Enter each machine's BIOS/UEFI Power Management settings and set 'Restore on AC/Power Loss' (sometimes labeled AC Power Recovery) to Power On or Last State. Crucially, your primary NUT host must also command the UPS itself to power-cycle outlets once clients finish halting—otherwise, if AC returns while the UPS is still on battery, servers stay off until manually pressed."
            }
        ],
        "html": """<p class="lead">Plugging a gaming tower, TrueNAS box, or Proxmox mini-PC into an APC, CyberPower, or Eaton battery backup solves only half of a power outage. Without a USB data cable and automated shutdown daemon, a blackout simply delays a hard crash by ten minutes—and once lead-acid batteries hit voltage collapse, open Windows NTFS partitions and copy-on-write ZFS datasets suffer abrupt power loss mid-write. By deploying <strong>Network UPS Tools (NUT)</strong> or <strong>apcupsd</strong>, a single primary host reads live USB HID battery telemetry, enforces a safe <strong>25% battery threshold</strong>, and orchestrates clean shutdowns across every PC, hypervisor, and NAS on your LAN.</p>

<h2>NUT vs. apcupsd: Which UPS Daemon Fits Your Setup?</h2>
<p>Before wiring cables, match the daemon to your hardware mix. Both are lightweight, open-source, and rock-solid across Linux, Windows, and NAS appliances:</p>

<table>
  <thead>
    <tr>
      <th>Feature</th>
      <th>Network UPS Tools (NUT)</th>
      <th>apcupsd</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Supported Brands</strong></td>
      <td>APC, CyberPower, Eaton, Tripp Lite, Vertiv, Microtek/Luminous HID</td>
      <td>Strictly APC UPS hardware (USB, Serial, Modbus, PCNET)</td>
    </tr>
    <tr>
      <td><strong>Synology &amp; TrueNAS Native UI</strong></td>
      <td>Built natively into DSM &amp; TrueNAS SCALE/CORE</td>
      <td>Requires manual CLI or container workarounds on non-APC</td>
    </tr>
    <tr>
      <td><strong>Multi-Machine LAN Sync</strong></td>
      <td>Native <code>upsd</code> server + lightweight <code>upsmon</code> clients</td>
      <td>Master/slave NIS daemon (great for homogeneous APC fleets)</td>
    </tr>
    <tr>
      <td><strong>Best For</strong></td>
      <td>Homelabs, Proxmox + NAS + PC mixes, non-APC UPS units</td>
      <td>Single Windows/Linux desktop + APC Back-UPS / Smart-UPS</td>
    </tr>
  </tbody>
</table>

<figure class="my-6"><img src="/posts/how-to-configure-ups-battery-backup-auto-shutdown-pc-nas-nut-apcupsd-diagram.svg" alt="Automated UPS blackout shutdown pipeline using NUT and apcupsd showing USB HID monitoring, 25 percent battery threshold, ordered VM to NAS shutdown, and UPS outlet power-off" width="1200" height="460" /><figcaption>Blackout automation workflow: read USB HID battery telemetry on one NUT primary host, absorb brief brownouts, trigger shutdowns cleanly at 25% charge from VMs down to ZFS pools, and keep the switch/router powered until last.</figcaption></figure>

<h2>Step 1: Wire the UPS &amp; Plan Physical Outlet Priority</h2>
<p>Connect the UPS <strong>USB-B / RJ45-to-USB</strong> telemetry cable directly into the machine that will act as your <strong>NUT Primary (Server)</strong>—ideally an always-on Raspberry Pi, Proxmox node, or Synology NAS plugged into a reliable USB 2.0 port (avoid unpowered USB hubs). Keep these physical wiring rules in mind:</p>
<ul>
  <li><strong>Battery + Surge Outlets Only for Compute &amp; Switch:</strong> Plug your NAS, Proxmox host, PC, router/ONT, and the Ethernet switch connecting them into <strong>Battery Backup + Surge</strong> outlets. If your switch sits on a Surge-Only outlet, the NUT server cannot send shutdown packets across the LAN once power drops!</li>
  <li><strong>Surge-Only for Laser Printers &amp; Monitors:</strong> Laser printers pull 800W+ fuser spikes that instantly trip UPS overloads. Secondary monitors only waste battery runtime during unattended blackouts.</li>
  <li><strong>Enable BIOS AC Power Recovery:</strong> Set <em>Restore on AC Power Loss = Power On</em> (or <em>Last State</em> for desktops) inside BIOS/UEFI so servers boot automatically once utility power stabilizes.</li>
</ul>

<h2>Step 2: Configure NUT (upsd Server) on Ubuntu, Debian, or Proxmox</h2>
<p>Install NUT on the Linux host attached directly to your UPS USB cable and verify the Linux kernel detects the HID device:</p>

<pre><code># 1. Install NUT and check USB device ID
sudo apt update &amp;&amp; sudo apt install -y nut nut-client nut-server
lsusb | grep -iE "APC|Cyber|Eaton|Tripp|American Power"

# 2. Scan connected UPS hardware automatically
sudo nut-scanner -U</code></pre>

<p>Edit the four core NUT configuration files under <code>/etc/nut/</code> cleanly:</p>

<h3>1. Set Mode in <code>/etc/nut/nut.conf</code></h3>
<pre><code>MODE=netserver</code></pre>

<h3>2. Define Driver &amp; 25% Safe Threshold in <code>/etc/nut/ups.conf</code></h3>
<p>Never rely on a 5% or 10% low-battery firmware default. Lead-acid UPS batteries lose voltage steeply once below 30% under heavy load; overriding <code>battery.charge.low = 25</code> and <code>battery.runtime.low = 300</code> gives Proxmox VMs and ZFS pools five full minutes of margin to flush dirty caches cleanly—protecting copy-on-write integrity covered in our <a href="/tech/apfs-vs-ntfs-vs-ext4-vs-btrfs-copy-on-write-filesystems-explained">copy-on-write filesystems guide</a> and <a href="/tech/erasure-coding-reed-solomon-vs-raid5-raid6-zfs-raidz-scrub-math">ZFS RAIDZ architecture breakdown</a>.</p>

<pre><code>pollinterval = 5
maxretry = 3

[homelabups]
  driver = usbhid-ups
  port = auto
  desc = "Homelab UPS"
  ignorelb
  override.battery.charge.low = 25
  override.battery.runtime.low = 300</code></pre>

<h3>3. Expose LAN Telemetry in <code>/etc/nut/upsd.conf</code> &amp; <code>/etc/nut/upsd.users</code></h3>
<pre><code># /etc/nut/upsd.conf
LISTEN 127.0.0.1 3493
LISTEN 192.168.1.20 3493   # Primary server LAN IP

# /etc/nut/upsd.users
[upsadmin]
  password = StrongAdminPassword
  actions = SET
  instcmds = ALL

[monuser]
  password = ClientReadPassword
  upsmon secondary

[primarymon]
  password = PrimaryLocalPassword
  upsmon primary</code></pre>

<h3>4. Configure Ordered Delays in <code>/etc/nut/upsmon.conf</code></h3>
<pre><code>MONITOR homelabups@localhost 1 primarymon PrimaryLocalPassword primary
MINSUPPLIES 1
SHUTDOWNCMD "/sbin/shutdown -h +0"
HOSTSYNC 30
FINALDELAY 75
POWERDOWNFLAG /etc/killpower</code></pre>

<p>Setting <code>FINALDELAY 75</code> on the primary host is the secret to clean sequencing: when the battery drops to 25%, NUT broadcasts the forced shutdown (<code>FSD</code>) flag immediately to all LAN clients, then pauses 75 seconds so Proxmox VMs, Windows PCs, and NAS pools finish shutting down <em>before</em> the primary node turns itself and the UPS outlets off.</p>

<pre><code># Start &amp; verify live UPS telemetry
sudo systemctl restart nut-driver.target nut-server nut-monitor
upsc homelabups@localhost</code></pre>

<p>Confirm <code>ups.status: OL</code> (Online), realistic <code>battery.charge</code>, and <code>ups.load</code> percentage. Keep an eye on UPS temperature and status over time with dashboards from our <a href="/apps/best-open-source-network-uptime-status-dashboard-apps-uptime-kuma-beszel">homelab uptime monitoring guide</a>.</p>

<h2>Step 3: Connect TrueNAS, Synology, and Windows Clients (Proper Shutdown Order)</h2>
<p>Sequence shutdown order deliberately so storage never vanishes out from under running virtual machines:</p>
<ol>
  <li><strong>Stage 1 (0–15 seconds after <code>FSD</code>):</strong> Proxmox / Hypervisor VMs and Windows desktop PCs begin shutting down immediately (<code>FINALDELAY 5</code> on client machines).</li>
  <li><strong>Stage 2 (20–60 seconds):</strong> <strong>TrueNAS SCALE / Synology DSM</strong> flushes ARC/ZFS buffers and unmounts storage pools cleanly:
    <ul>
      <li>On <strong>TrueNAS</strong>: Go to <strong>System Settings &rarr; Services &rarr; UPS</strong>, set Mode to <strong>Slave</strong>, Identifier to <code>homelabups</code>, Remote Host to <code>192.168.1.20</code>, Username <code>monuser</code>, and Shutdown Mode to <strong>UPS reaches low battery</strong>.</li>
      <li>On <strong>Synology DSM</strong>: Open <strong>Control Panel &rarr; Hardware &amp; Power &rarr; UPS</strong>, enable UPS support, choose <strong>Synology UPS server</strong> (if Synology itself holds the USB cable, Synology creates a built-in NUT server using user <code>monuser</code> and password <code>secret</code> automatically!).</li>
    </ul>
  </li>
  <li><strong>Stage 3 (Windows 11 PC Client):</strong> Install <strong>WinNUT-Client</strong> (pointing to <code>homelabups@192.168.1.20</code> with <code>monuser</code>) or, if the UPS is plugged straight into your Windows PC, install <strong>apcupsd</strong> for Windows (for APC units) and set <code>BATTERYLEVEL 25</code> and <code>MINUTES 5</code> inside <code>C:\\apcupsd\\etc\\apcupsd\\apcupsd.conf</code>. Once your NAS shuts down and restarts cleanly, verify mapped drives using our <a href="/how-to/how-to-access-home-nas-shared-folders-smb3-windows-11-24h2-error">Windows 11 SMB3 NAS troubleshooting guide</a>.</li>
  <li><strong>Stage 4 (Last Off):</strong> Your router, fiber ONT, and Ethernet switch stay powered until the NUT primary finishes <code>FINALDELAY 75</code> and commands the UPS inverter off.</li>
</ol>

<h3>Quick apcupsd Setup for Single APC Units (Windows &amp; Linux)</h3>
<p>If you only protect one workstation or one Linux server with an APC USB unit, <code>apcupsd</code> takes three minutes to configure and requires no multi-file user matrix:</p>
<pre><code># /etc/apcupsd/apcupsd.conf (Linux) or C:\\apcupsd\\etc\\apcupsd\\apcupsd.conf (Windows)
UPSNAME homelab-apc
UPSCABLE usb
UPSTYPE usb
DEVICE
BATTERYLEVEL 25
MINUTES 5
TIMEOUT 0
NETSERVER on
NISIP 0.0.0.0
NISPORT 3551</code></pre>
<p>Verify live battery charge, load percentage, and remaining minutes anytime with <code>apcaccess status</code>. Look closely at <code>LOADPCT</code> (keep peak draw below 70% of the UPS's rated Watts, noting that a 1000VA UPS typically delivers only 600W real power) and <code>BCHARGE</code>.</p>

<h3>Sizing UPS Capacity &amp; Spotting Dying Lead-Acid Batteries Early</h3>
<p>Many homelab users buy a 600VA UPS assuming it delivers 600W, then wonder why it screams overload or drops instantaneously when a gaming GPU spikes or a 4-bay NAS spins up four HDDs simultaneously. Always size by <strong>Watts (real power)</strong> rather than VA, and watch <code>ups.load</code> inside <code>upsc</code>:</p>
<table>
  <thead>
    <tr>
      <th>UPS Rating (VA / Real Watts)</th>
      <th>Typical Homelab Load</th>
      <th>Realistic Runtime Before 25% Threshold</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>600VA / 360W</strong></td>
      <td>Fiber ONT + Router + Raspberry Pi (~25W)</td>
      <td>45–75 minutes (ideal for dedicated network rack)</td>
    </tr>
    <tr>
      <td><strong>1100VA / 660W</strong></td>
      <td>4-bay TrueNAS + Mini-PC + Switch (~90W)</td>
      <td>25–40 minutes (ample margin for clean ZFS export)</td>
    </tr>
    <tr>
      <td><strong>1500VA / 900W</strong></td>
      <td>Workstation + Dual Monitors + NAS (~350W)</td>
      <td>10–16 minutes (triggers shutdown safely around 3–4 min left)</td>
    </tr>
  </tbody>
</table>
<p>If <code>upsc homelabups@localhost</code> shows <code>battery.charge: 100</code> yet <code>battery.runtime</code> drops by half over a year—or if voltage sags immediately below <code>11.5V</code> (on a 12V single-cell unit) during a 10-second plug pull—the internal sealed lead-acid cell has sulfated and requires replacement before trusting it with unattended shutdowns.</p>

<h3>Proxmox VM Timeout &amp; Early Outage Timer Tuning (upssched)</h3>
<p>Two homelab edge cases trip up real-world NUT deployments during long blackouts:</p>
<ul>
  <li><strong>Proxmox Guest Shutdown Hangs:</strong> If a Windows VM inside Proxmox waits on an active Windows Update screen or lacks the QEMU Guest Agent, Proxmox's default shutdown waits 180 seconds before force-stopping—exceeding NUT's <code>FINALDELAY 75</code>. Install <code>qemu-guest-agent</code> inside every VM and tune guest shutdown timeouts under <strong>Datacenter &rarr; Node &rarr; System &rarr; Options &rarr; Start/Shutdown Order</strong> so critical VMs halt within 45 seconds.</li>
  <li><strong>Stop Re-Booting on 15-Minute Flickers (Early Timer via upssched):</strong> If your neighborhood suffers repeated 3-minute outages where you want VMs powered off after 90 seconds on battery rather than draining the battery down to 25% every time, add <code>NOTIFYCMD /usr/sbin/upssched</code> inside <code>upsmon.conf</code> with a 90-second timer inside <code>/etc/nut/upssched.conf</code>:</li>
</ul>

<pre><code># /etc/nut/upssched.conf — Halt gracefully after 90s continuous blackout
CMDSCRIPT /usr/local/bin/upssched-cmd
PIPEFN /run/nut/upssched.pipe
LOCKFN /run/nut/upssched.lock
AT ONBATT * START-TIMER early-shutdown 90
AT ONLINE * CANCEL-TIMER early-shutdown</code></pre>

<p>Canceling the timer automatically when <code>AT ONLINE</code> fires ignores brief utility brownouts while preserving 80%+ battery reserve if the grid drops twice in one evening.</p>

<div class="callout">
  <strong>Windows 11 USB Selective Suspend Fix:</strong> If your Windows PC randomly logs <code>COMMLOST</code> or stops seeing your APC/CyberPower USB cable after monitor sleep, open <strong>Control Panel &rarr; Power Options &rarr; Change plan settings &rarr; Advanced power settings &rarr; USB settings &rarr; USB selective suspend setting</strong> and set it to <strong>Disabled</strong>. Also open <strong>Device Manager &rarr; Batteries &rarr; HID UPS Battery</strong> &rarr; <em>Power Management</em> and uncheck <em>Allow the computer to turn off this device to save power</em>—the exact technique detailed in our <a href="/how-to/how-to-fix-windows-11-external-hard-drive-keeps-disconnecting-usb-suspend">Windows 11 USB disconnect fix guide</a>.
</div>

<h2>Step 4: Run a Live Pull-the-Plug Test Safely</h2>
<p>Never trust an untested UPS script during a real storm. Once you have a verified offline backup (follow our <a href="/how-to/how-to-follow-3-2-1-encrypted-backup-strategy-for-family-photos-docs">3-2-1 encrypted backup guide</a> before stress-testing production drives):</p>
<ol>
  <li>First test NUT's software trigger without cutting wall power by running <code>sudo upsmon -c fsd</code>—confirm Windows PCs, VMs, and NAS halt in clean order and check logs via <code>journalctl -u nut-monitor</code>.</li>
  <li>Next, unplug the UPS wall cord briefly while watching <code>upsc homelabups@localhost</code> to verify <code>ups.status</code> flips from <code>OL</code> to <code>OB DISCHRG</code> within 5 seconds, then plug wall power back in to confirm clean recovery.</li>
  <li>Replace UPS SLA batteries every <strong>2.5 to 3 years</strong> and run a 2-minute calibration discharge every quarter—swollen or high-resistance cells are the #1 reason <em>working</em> UPS units still drop servers instantly.</li>
</ol>
""",
        "faq": [
            {
                "title": "Should I use Network UPS Tools (NUT) or apcupsd for my home setup?",
                "description": "Use apcupsd if you own a single APC Smart-UPS or Back-UPS connected to one Windows or Linux PC and want five-minute setup. Choose NUT (Network UPS Tools) whenever you run mixed hardware (CyberPower, Eaton, APC, Vertiv) or want a Raspberry Pi, Synology NAS, or Proxmox server to act as a central upsd network server broadcasting shutdown alerts to multiple PCs and VMs."
            },
            {
                "title": "Why is waiting until 5% UPS battery dangerous for a NAS or gaming PC?",
                "description": "Sealed Lead-Acid (SLA) batteries inside consumer UPS units do not discharge linearly like smartphone lithium batteries. As SLA cells age past 18 months, battery percentage can plunge from 28% straight to 0% inverter cut-off in ten seconds—killing power mid-shutdown while TrueNAS is still flushing ZFS transaction groups. Set your shutdown trigger at 25% to 30% battery (or 300 seconds runtime remaining)."
            },
            {
                "title": "Why does my Windows 11 PC stop seeing the CyberPower or APC UPS over USB after sleeping?",
                "description": "Windows USB Selective Suspend frequently puts the HID Battery Monitor interface to sleep after idle periods, causing apcupsd or WinNUT to report COMMLOST. Disabling Selective Suspend in Power Options and unchecking Allow the computer to turn off this device to save power on the HID UPS Battery device in Device Manager fixes the drop permanently."
            },
            {
                "title": "In what order should devices shut down when the UPS battery runs low?",
                "description": "Always shut down compute workloads and hypervisor VMs first (Proxmox guests, Docker stacks, Windows desktops) while your NAS and network switch remain online so VMs can unmount iSCSI/NFS shares cleanly. Shut down your TrueNAS or Synology storage pool second-to-last, and keep the router/ONT/switch powered until the very end so NUT shutdown packets reach every client."
            },
            {
                "title": "How do my servers turn back on automatically after electricity returns?",
                "description": "Enter each machine BIOS/UEFI Power Management settings and set Restore on AC/Power Loss (sometimes labeled AC Power Recovery) to Power On or Last State. Crucially, your primary NUT host must also command the UPS itself to power-cycle outlets once clients finish halting—otherwise, if AC returns while the UPS is still on battery, servers stay off until manually pressed."
            }
        ],
    },
]


if __name__ == "__main__":
    svg_errs = check_svg_limits(POSTS)
    meta_errs = check_meta_and_word_counts(POSTS)
    if svg_errs or meta_errs:
        sys.exit(1)
    save_batch(POSTS, PLANNED_ROUTES)
