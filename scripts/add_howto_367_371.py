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
        "id": 367,
        "slug": "how-to-check-iphone-battery-cycle-count-real-health-analytics",
        "title": "How to Check Your iPhone Battery Cycle Count & Real Capacity Using Analytics Logs (2026)",
        "metaTitle": "Check iPhone Battery Cycle Count & Real mAh via Analytics (2026)",
        "metaDescription": "iPhone Settings still says 99% after a year? Learn how to read Apple Analytics-2026 logs, coconutBattery, and iPhone 15/16/17 Settings to uncover true mAh capacity and cycle count.",
        "metaKeywords": "iphone battery cycle count analytics, check real iphone battery health, maximumfcc nominalchargecapacity, analytics-2026 ips file, iphone battery capacity mah",
        "excerpt": "Apple's Maximum Capacity percentage in Settings often stays artificially frozen at 100% for months because new iPhones ship above rated mAh, then plunges abruptly. Here is how to extract your exact fuel-gauge cycle count and real mAh capacity straight from iOS Analytics logs.",
        "description": "Step-by-step guide to reading iPhone battery cycle counts, NominalChargeCapacity, MaximumFCC, and internal resistance via iOS Analytics logs, iPhone 15/16 Settings, Apple Shortcuts, and desktop coconutBattery/3uTools diagnostics.",
        "publishedAt": "2026-12-02T05:15:00.000Z",
        "updatedAt": "2026-12-02T05:15:00.000Z",
        "category": {"name": "How-To", "slug": "how-to"},
        "tags": ["iPhone Battery", "Cycle Count", "iOS Analytics", "Battery Health", "Diagnostics"],
        "author": {"name": "Aditya Yogi", "slug": "aditya-yogi"},
        "altImage": "Diagram showing how to extract true iPhone battery cycle count and raw mAh capacity from iOS Analytics JSON logs",
        "faq": [
            {
                "title": "Why does iPhone Battery Health stay at 100% for 8 months and then drop to 92% quickly?",
                "description": "Apple ships batteries with a manufacturing tolerance slightly above the official Design Capacity (for instance, 3,420 mAh actual capacity on a cell rated at 3,274 mAh). iOS caps the Settings percentage at 100% until real capacity drops below the nominal design floor, masking the first 3–5% of normal chemical wear."
            },
            {
                "title": "Which iPhones show battery cycle count directly in Settings without reading Analytics logs?",
                "description": "All iPhone 15, iPhone 15 Pro, iPhone 16, iPhone 16e, and newer models running iOS 17.4 or later display Cycle Count directly inside Settings > Battery > Battery Health. Older models (iPhone 14 Pro and earlier, plus many iPads) still require reading Analytics logs or using a Mac/PC USB utility."
            },
            {
                "title": "Why is the Analytics folder empty when I check Settings > Privacy & Security > Analytics Data?",
                "description": "If 'Share iPhone Analytics' was turned off, iOS stops writing daily Analytics-*.ips telemetry files. Turn the toggle ON and wait 24 to 48 hours overnight while charging on Wi-Fi for iOS to generate the next daily aggregate telemetry log."
            },
            {
                "title": "How many charge cycles is an iPhone battery rated for before needing replacement?",
                "description": "Apple rates iPhone 14 and earlier batteries to retain 80% of original capacity at 500 complete charge cycles, while iPhone 15 and newer models use updated cathode chemistry rated for 80% retention at 1,000 complete charge cycles under normal ambient temperatures."
            }
        ],
        "svg_badge": "IOS BATTERY LAB",
        "svg_title_1": "iPhone Real Battery Health",
        "svg_title_2": "Cycle Count & mAh Logs",
        "svg_sub_1": "Bypass the smoothed Settings percentage using iOS Analytics-2026 JSON logs,",
        "svg_sub_2": "raw NominalChargeCapacity vs DesignCapacity ratios, and USB fuel-gauge tools.",
        "svg_cards": [
            {
                "title": "Native Settings",
                "sub": "iPhone 15 & newer",
                "b1": "Settings > Battery > Health",
                "b2": "View Cycle Count directly",
                "b3": "Check Manufacture Date",
            },
            {
                "title": "Analytics Logs",
                "sub": "Any iPhone / iPad",
                "b1": "Open Analytics-2026-*.ips",
                "b2": "Read last_value_CycleCount",
                "b3": "Compare MaximumFCC vs Design",
            },
            {
                "title": "True Wear Ratio",
                "sub": "Real % calculation",
                "b1": "Divide NominalCap / DesignCap",
                "b2": "Spot sudden cell voltage sag",
                "b3": "Verify before buying used iPhone",
            },
        ],
        "diagram_title": "Extracting True iPhone Battery Telemetry from iOS Fuel-Gauge Logs",
        "diagram_subtitle": "How to read raw BMS cycle count and mAh health instead of the smoothed Settings UI percentage",
        "diagram_takeaway": "Divide NominalChargeCapacity by Apple DesignCapacity to get your unsmoothed hardware battery %.",
        "diagram_steps": [
            {
                "title": "1. Enable Telemetry",
                "line1": "Privacy > Analytics & Improv",
                "line2": "Enable Share iPhone Analytics",
                "metric": "Wait 24h if folder empty",
            },
            {
                "title": "2. Locate Daily Log",
                "line1": "Open Analytics Data list",
                "line2": "Pick latest Analytics-2026*",
                "metric": "Daily .ips.ca.synced JSON",
            },
            {
                "title": "3. Parse BMS Keys",
                "line1": "Find last_value_CycleCount",
                "line2": "Read NominalChargeCapacity",
                "metric": "Raw mAh + cycle total",
            },
            {
                "title": "4. Compute Real %",
                "line1": "Nominal mAh / Design mAh",
                "line2": "Inspect MaxFCC vs Qmax",
                "metric": "Exact hardware wear %",
            },
        ],
        "html": r"""
<p class="lead">Open <strong>Settings &gt; Battery &gt; Battery Health &amp; Charging</strong> on a year-old iPhone and you might see an encouraging <strong>100% Maximum Capacity</strong>—only for it to plummet to 94% over the following six weeks. Apple's UI percentage is heavily smoothed and capped at 100%, hiding real chemical degradation whenever a factory cell ships slightly over-spec. Worse, on iPhone 14 and older models (or when buying a second-hand iPhone), Settings refuses to tell you how many charge cycles the battery has already endured.</p>

<p>Fortunately, iOS's Battery Management System (BMS) logs raw Texas Instruments fuel-gauge telemetry—including exact <strong>Cycle Count</strong>, real-time <strong>mAh capacity</strong>, and <strong>peak voltage/temperature history</strong>—every single night. Here is how to read those numbers directly on your iPhone in under two minutes without installing sketchy third-party apps.</p>

<h2>Method 1: Native Settings View (iPhone 15, 16 &amp; Newer Only)</h2>
<p>Starting with iOS 17.4 on the iPhone 15 lineup and continuing across iPhone 16 and newer devices, Apple unlocked native cycle reporting inside Settings:</p>

<ol>
  <li>Open <strong>Settings &gt; Battery &gt; Battery Health</strong>.</li>
  <li>Scroll past Maximum Capacity to see <strong>Cycle Count</strong>, <strong>Manufacture Date</strong>, and <strong>First Use</strong>.</li>
</ol>

<p>Even on an iPhone 15 or 16, however, Settings still caps <em>Maximum Capacity</em> at 100% and hides raw milliamp-hour (mAh) numbers. To uncover whether your brand-new phone actually holds 104% or 99.1% of design capacity—or if you own an iPhone 14 Pro, 13, 12, or SE—use Method 2 below.</p>

<figure class="my-6"><img src="/posts/how-to-check-iphone-battery-cycle-count-real-health-analytics-diagram.svg" alt="Workflow for extracting iPhone battery cycle count and raw mAh capacity from iOS Analytics logs" width="1200" height="460" /><figcaption>iOS BMS telemetry pipeline: enabling Analytics Data captures daily .ips.ca.synced JSON snapshots containing raw CycleCount, MaximumFCC, and NominalChargeCapacity values.</figcaption></figure>

<h2>Method 2: Read Raw BMS Data via iOS Analytics Logs (Any iPhone or iPad)</h2>
<p>Every night while connected to Wi-Fi and power, iOS compiles an aggregate diagnostic JSON file named <code>Analytics-YYYY-MM-DD-XXXXXX.ips.ca.synced</code>. Inside sits the exact hardware report from the battery gas gauge.</p>

<h3>Step 1: Verify Analytics Logging Is Enabled</h3>
<ol>
  <li>Go to <strong>Settings &gt; Privacy &amp; Security &gt; Analytics &amp; Improvements</strong>.</li>
  <li>Check that <strong>Share iPhone Analytics</strong> is switched <strong>ON</strong>. (If it was previously OFF, turn it ON now; iOS will generate your first daily <code>Analytics-</code> log after overnight charging or within 24 hours.)</li>
</ol>

<h3>Step 2: Open the Latest Daily Analytics File</h3>
<ol>
  <li>Still inside <strong>Analytics &amp; Improvements</strong>, tap <strong>Analytics Data</strong>.</li>
  <li>Scroll down past files starting with <code>AGDD</code> or <code>JetsamEvent</code> until you reach the alphabetical <strong>A</strong> section for <strong><code>Analytics-2026-...</code></strong> (choose the file with the most recent date—avoid files named <code>Analytics-Never</code> or <code>Analytics-90d</code> unless recent).</li>
  <li>Tap the newest <code>Analytics-2026-MM-DD-....ips.ca.synced</code> file to open it.</li>
  <li>Tap the <strong>Share</strong> icon (square with upward arrow) in the top-right corner, tap <strong>Save to Files</strong> (or copy all text into Notes/Quick Look search). Saving to the Files app lets you open it and tap the magnifying glass or <kbd>Cmd</kbd>/<kbd>Ctrl</kbd>+<kbd>F</kbd> cleanly.</li>
</ol>

<h3>Step 3: Decode the Exact Keys Inside the JSON Log</h3>
<p>Search inside the saved text for the string <code>last_value_CycleCount</code>. Surrounding that key in the JSON dictionary, you will find your battery's true hardware telemetry:</p>

<table>
  <thead>
    <tr>
      <th>Analytics JSON Key</th>
      <th>What It Measures</th>
      <th>Example Value &amp; Interpretation</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>last_value_CycleCount</code></td>
      <td>Total full 0%&rarr;100% equivalent discharge cycles recorded by the BMS chip</td>
      <td><code>342</code> = 342 full charge cycles completed</td>
    </tr>
    <tr>
      <td><code>last_value_NominalChargeCapacity</code></td>
      <td>Current calibrated usable capacity (in mAh) at standard room temperature</td>
      <td><code>3115</code> = 3,115 mAh currently usable</td>
    </tr>
    <tr>
      <td><code>last_value_MaximumFCC</code></td>
      <td>Full Charge Capacity (highest mAh achieved during recent full-charge calibrations)</td>
      <td><code>3180</code> = 3,180 mAh peak observed capacity</td>
    </tr>
    <tr>
      <td><code>last_value_DesignCapacity</code> (or <code>ChemDesignCap</code>)</td>
      <td>Apple's official rated capacity for that model's battery</td>
      <td><code>3274</code> (iPhone 14 Pro) or <code>4422</code> (iPhone 15 Pro Max)</td>
    </tr>
    <tr>
      <td><code>last_value_MaximumCapacityPercent</code></td>
      <td>Unsmoothed OS-calculated health percentage (may differ from Settings UI by 1–4%)</td>
      <td><code>95</code> = 95% raw health vs. Settings UI</td>
    </tr>
    <tr>
      <td><code>last_value_MaximumQmax</code></td>
      <td>Chemical maximum charge capacity of the cell (before internal impedance limits)</td>
      <td>Drops slower than <code>NominalChargeCapacity</code>; big gap indicates high resistance/aging</td>
    </tr>
  </tbody>
</table>

<h3>Step 4: Calculate Your True Unsmoothed Battery Health %</h3>
<p>Use this simple formula for the honest chemical state of your cell:</p>

<pre><code>Real Battery Health (%) = (last_value_NominalChargeCapacity / DesignCapacity) * 100</code></pre>

<p>For example, if you own an <strong>iPhone 15 Pro</strong> (Design Capacity: <code>3,274 mAh</code>) and your Analytics log shows <code>NominalChargeCapacity = 3140</code>, your true health is <code>(3140 / 3274) * 100 = 95.9%</code>—even if Settings still optimistically reads 98% or 99%. Conversely, if a brand-new iPhone shows <code>MaximumFCC = 3410</code> against a <code>3274 mAh</code> spec, that explains why Settings stays pinned at 100% for the first ~140 cycles.</p>

<h2>Method 3: 1-Tap Apple Shortcut &amp; Desktop USB Tools (coconutBattery)</h2>
<p>If scrolling through tens of thousands of lines of raw JSON feels tedious, you have two faster alternatives:</p>

<ul>
  <li><strong>Battery Stats Apple Shortcut:</strong> Trusted community shortcuts (such as <em>Battery Stats</em> or <em>PowerUtil</em>) parse the local <code>Analytics-*.ips</code> file completely offline on-device when you tap <strong>Share &gt; Battery Stats</strong> from inside Analytics Data, instantly displaying Cycle Count, Design mAh, and Real Capacity %.</li>
  <li><strong>coconutBattery (macOS) or iMazing (Mac/Windows):</strong> Plug your iPhone into a Mac via USB-C/Lightning, tap <em>Trust This Computer</em>, and launch the lightweight Mac utility <strong>coconutBattery</strong>. It reads the live Texas Instruments SMBus gas gauge directly over <code>lockdownd</code> in real time—no Analytics wait required—showing exact Manufacture Date, Current Charge mAh, Design Capacity mAh, Battery Temperature in Celsius, and Loadcycles.</li>
</ul>

<h2>Spotting Tampered or "Boosted" Batteries on Used iPhones</h2>
<p>In the refurbished smartphone market, unscrupulous resellers use third-party EEPROM programmers to rewrite the BMS board's cycle count back to <code>0</code> and force iOS Settings to show <strong>100% Battery Health</strong> on an aging 600-cycle battery. Analytics logs expose boosted cells quickly:</p>

<ol>
  <li>Compare <code>last_value_CycleCount</code> against <code>last_value_NominalChargeCapacity</code>. A genuinely new cell with <code>5</code> cycles will measure 99–104% of Design Capacity, never 84%.</li>
  <li>Check <strong>Settings &gt; General &gt; About &gt; Parts &amp; Service History</strong>. On iOS 18+, Apple reports whether a replaced battery is <em>Genuine Apple Part</em>, <em>Used</em>, or <em>Unknown Part</em>.</li>
  <li>Compare <code>MaximumQmax</code> against <code>NominalChargeCapacity</code>: on a worn cell with elevated internal resistance, usable <code>NominalChargeCapacity</code> plunges rapidly under heavy load even if the programmer spoofed the percentage register.</li>
</ol>

<h2>Reference: Official iPhone Design Capacities (mAh) for Analytics Math</h2>
<p>Some iOS 18/19 Analytics logs omit the explicit <code>DesignCapacity</code> key in favor of raw <code>NominalChargeCapacity</code> and <code>MaximumFCC</code>. Match your exact model below when calculating true unsmoothed battery health:</p>

<table>
  <thead>
    <tr>
      <th>iPhone Model</th>
      <th>Rated Design Capacity</th>
      <th>Apple 80% Cycle Spec</th>
      <th>Healthy Replacement Threshold</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>iPhone 13 / 13 Pro</strong></td>
      <td>3,227 mAh / 3,095 mAh</td>
      <td>500 cycles</td>
      <td>&lt; 2,580 mAh / &lt; 2,475 mAh</td>
    </tr>
    <tr>
      <td><strong>iPhone 14 / 14 Pro / 14 Pro Max</strong></td>
      <td>3,279 / 3,200 / 4,323 mAh</td>
      <td>500 cycles</td>
      <td>&lt; 2,620 / &lt; 2,560 / &lt; 3,455 mAh</td>
    </tr>
    <tr>
      <td><strong>iPhone 15 / 15 Pro / 15 Pro Max</strong></td>
      <td>3,349 / 3,274 / 4,422 mAh</td>
      <td>1,000 cycles</td>
      <td>&lt; 2,680 / &lt; 2,620 / &lt; 3,535 mAh</td>
    </tr>
    <tr>
      <td><strong>iPhone 16 / 16 Pro / 16 Pro Max</strong></td>
      <td>3,561 / 3,582 / 4,685 mAh</td>
      <td>1,000 cycles</td>
      <td>&lt; 2,848 / &lt; 2,865 / &lt; 3,748 mAh</td>
    </tr>
  </tbody>
</table>

<h3>Bonus Telemetry Keys Worth Checking in the Same Log</h3>
<p>Right near <code>last_value_CycleCount</code>, the daily <code>Analytics-*.ips.ca.synced</code> file also records lifetime abuse indicators that help diagnose sudden shutdowns or rapid wear:</p>
<ul>
  <li><code>last_value_MaximumTemperature</code> &amp; <code>last_value_MinimumTemperature</code>: Stored in tenths of a degree Celsius (e.g., <code>440</code> means the battery reached 44.0&deg;C—well into accelerated lithium-plating territory).</li>
  <li><code>last_value_FlashWriteCount</code>: Tracks how frequently the TI gas gauge has committed state-of-health snapshots to internal non-volatile memory.</li>
  <li><code>last_value_AverageTemperature</code>: Lifetime operating temperature average; healthy phones stay around 26&deg;C–31&deg;C (<code>260</code>–<code>310</code>). Anything above <code>350</code> indicates heavy fast charging in hot rooms or gaming in thick insulating cases.</li>
</ul>

<p>Note for <strong>iPad</strong> and <strong>Apple Watch</strong> owners: paired Apple Watch battery analytics also sync into your iPhone's Analytics Data list as separate files, letting you audit watch wear using the exact same <code>CycleCount</code> and <code>NominalChargeCapacity</code> search terms.</p>

<h2>Why Batteries Degrade Faster—and How to Preserve Cycles</h2>
<p>Lithium-ion degradation is driven primarily by two variables: <strong>heat above 35&deg;C</strong> and <strong>prolonged dwell time at 100% state-of-charge</strong>. Review our engineering deep dives on <a href="/tech/does-fast-charging-damage-smartphone-battery-health">fast charging heat physics</a> and <a href="/tech/qi2-magnetic-wireless-charging-mpp-physics-efficiency">Qi2 magnetic wireless charging thermal efficiency</a>, plus next-gen <a href="/tech/silicon-carbon-battery-anodes-smartphone-energy-density">silicon-carbon battery chemistry</a>.</p>

<ul>
  <li><strong>Enable 80%–90% Charge Limit (iPhone 15 &amp; Newer):</strong> Under <strong>Settings &gt; Battery &gt; Charging</strong>, capping daily top-offs to 85% or 90% when you work near a charger dramatically lowers cathode voltage stress and cuts capacity fade per cycle in half.</li>
  <li><strong>Keep 10%+ Storage Free:</strong> As covered in our <a href="/how-to/how-to-fix-iphone-storage-system-data-bloated-clear-cache">iPhone System Data cleanup guide</a>, nearly full NAND storage causes background APFS indexing retries that keep the SoC warm and waste battery cycles daily.</li>
  <li><strong>Avoid MagSafe Gaming / Car Dashboard Sun:</strong> Wireless charging losses plus direct sunlight easily push battery temperature past 42&deg;C, accelerating permanent capacity loss even on low cycle counts.</li>
</ul>

<h2>Troubleshooting Common Analytics &amp; Battery Calibration Myths</h2>
<ul>
  <li><strong>"My Analytics Data folder only has 3 files and none start with Analytics-2026":</strong> Make sure <em>Share iPhone Analytics</em> has been enabled for at least 24 hours, and leave the iPhone plugged in on Wi-Fi overnight. iOS schedules the <code>agglog</code> rollup job only during idle charging windows. Also confirm you have not disabled <em>Improve Siri &amp; Dictation</em> or corporate MDM telemetry policies that block local log retention.</li>
  <li><strong>"Should I drain my iPhone to 0% and charge to 100% every month to calibrate the cycle count?"</strong> No. Deep 0% discharges stress lithium-ion electrodes and accelerate capacity fade. If your battery percentage jumps erratically (for example, dropping from 18% straight to 4%), one gentle calibration cycle from ~10% up to 100% plus an extra 30 minutes on the charger lets the BMS recalculate <code>Qmax</code> and internal impedance without hurting the cell—doing it monthly is unnecessary.</li>
  <li><strong>"Does Low Power Mode hurt battery cycle life?"</strong> Not at all. Low Power Mode throttles background app refresh, mail fetch, 120Hz ProMotion frame rates, and 5G radio polling, which directly lowers average discharge current and heat—extending real-world cycle longevity whenever you are away from a wall outlet.</li>
</ul>
""",
    },
    {
        "id": 368,
        "slug": "how-to-stop-router-bufferbloat-fix-gaming-ping-spikes-sqm",
        "title": "How to Fix Router Bufferbloat and High Gaming Ping Spikes with SQM QoS (2026)",
        "metaTitle": "Fix Router Bufferbloat & Gaming Ping Spikes with SQM QoS (2026)",
        "metaDescription": "Ping jumps from 18ms to 280ms whenever someone streams 4K or uploads photos? Learn how to score an A+ on Waveform Bufferbloat using CAKE SQM QoS on OpenWrt, ASUS, or EdgeRouter.",
        "metaKeywords": "fix router bufferbloat, sqm qos gaming ping spikes, cake sqm openwrt setup, waveform bufferbloat test grade a+, fq_codel router settings, stop lag when downloading",
        "excerpt": "Paying for 300 Mbps fiber does not stop your Valorant or Warzone ping from spiking to 250 ms the moment someone starts an iCloud backup or Steam download. That jitter is router bufferbloat—and legacy 'Gaming Priority' QoS rarely fixes it. Here is how SQM (CAKE / FQ-CoDel) eliminates it.",
        "description": "Technical guide to eliminating home network bufferbloat and latency spikes under load using Smart Queue Management (CAKE and FQ-CoDel), Waveform Bufferbloat testing, and exact WAN shaper tuning.",
        "publishedAt": "2026-12-02T05:30:00.000Z",
        "updatedAt": "2026-12-02T05:30:00.000Z",
        "category": {"name": "How-To", "slug": "how-to"},
        "tags": ["Bufferbloat", "SQM QoS", "Gaming Latency", "OpenWrt", "Networking"],
        "author": {"name": "Aditya Yogi", "slug": "aditya-yogi"},
        "altImage": "Network architecture diagram illustrating bufferbloat FIFO queue buildup vs. SQM CAKE fair queuing for low gaming ping",
        "faq": [
            {
                "title": "Why does upgrading from 100 Mbps to 500 Mbps internet not fix ping spikes during uploads?",
                "description": "Bufferbloat happens at whichever bottleneck link transitions from fast to slower bandwidth—most often your residential upload pipe (frequently 10–50 Mbps on cable/DSL, or even on fiber when a device saturates the ONT queue). Without active queue management, oversized FIFO buffers hold thousands of packets in line behind bulk uploads, adding 100–500 ms of delay regardless of plan speed."
            },
            {
                "title": "Why do I have to sacrifice 5% to 15% of my maximum download/upload speed when enabling SQM?",
                "description": "Your home router can only control packet scheduling if IT is the tightest bottleneck on the link. If your ISP modem/ONT owns the bottleneck, packets pile up in the ISP's dumb FIFO buffer before your router ever sees them. Shaping SQM slightly below real-world ISP throughput (85%–95%) forces the queue onto your router's smart CAKE/FQ-CoDel scheduler."
            },
            {
                "title": "Should I use CAKE or FQ-CoDel in SQM settings?",
                "description": "Choose CAKE (Common Applications Kept Enhanced) with piece_of_cake.qos whenever your router CPU can handle your line speed. CAKE improves on FQ-CoDel with built-in per-host fairness (so one torrenting PC cannot starve everyone else), ATM/DOCSIS/PPPoE framing compensation, and ACK filtering for asymmetric cable connections."
            }
        ],
        "svg_badge": "ZERO-JITTER QOS",
        "svg_title_1": "Eliminate Router Bufferbloat",
        "svg_title_2": "Lock Gaming Ping with SQM",
        "svg_sub_1": "Stop 200ms ping spikes during uploads and downloads by replacing bloated",
        "svg_sub_2": "FIFO modem buffers with CAKE / FQ-CoDel Smart Queue Management.",
        "svg_cards": [
            {
                "title": "Measure Load",
                "sub": "Waveform & ping",
                "b1": "Test unloaded vs loaded ms",
                "b2": "Spot +100ms upload spikes",
                "b3": "Use wired Ethernet first",
            },
            {
                "title": "Move Bottleneck",
                "sub": "85%-95% bandwidth cap",
                "b1": "Take queue control off ISP",
                "b2": "Disable HW NAT / CTF offload",
                "b3": "Tune PPPoE / DOCSIS overhead",
            },
            {
                "title": "Enable CAKE SQM",
                "sub": "A+ Bufferbloat Grade",
                "b1": "Select cake + piece_of_cake",
                "b2": "Enable per-host NAT fairness",
                "b3": "Hold < +5ms under 100% load",
            },
        ],
        "diagram_title": "How SQM (CAKE) Eliminates Bufferbloat Ping Spikes Under Load",
        "diagram_subtitle": "Replacing oversized ISP FIFO queues with sub-millisecond fair-queuing at the home router",
        "diagram_takeaway": "Shape SQM to 85-92% of your lowest speedtest so your router—not your ISP—owns the queue.",
        "diagram_steps": [
            {
                "title": "1. Baseline Audit",
                "line1": "Run Waveform Bufferbloat",
                "line2": "Record idle vs loaded ping",
                "metric": "C/F grade = +80ms bloat",
            },
            {
                "title": "2. Pick SQM Engine",
                "line1": "OpenWrt / Merlin / IQrouter",
                "line2": "Choose CAKE (piece_of_cake)",
                "metric": "Turn off HW NAT offload",
            },
            {
                "title": "3. Set 88% Shaper",
                "line1": "Cap Down & Up below ISP",
                "line2": "Set WAN link layer overhead",
                "metric": "Move bottleneck to router",
            },
            {
                "title": "4. Verify A+ Ping",
                "line1": "Re-test under full upload",
                "line2": "Check per-host fairness",
                "metric": "< +5ms jitter (Grade A+)",
            },
        ],
        "html": r"""
<p class="lead">Your fiber or cable connection clocks 300 Mbps on Speedtest, and your idle ping to game servers sits at a crisp 16 ms. Yet the moment a family member uploads 4K photos to Google Photos, or Steam starts downloading a patch in the background, your in-game latency detonates to 240 ms and Zoom audio turns robotic. That maddening jitter is not a "slow internet plan"—it is <strong>Bufferbloat</strong>.</p>

<p>Traditional consumer routers try to look helpful with marketing toggles like <em>"Gaming Mode"</em> or <em>"Prioritize PS5"</em>, which classify a handful of port numbers while leaving massive multi-hundred-millisecond FIFO queues untouched. The real engineering cure is <strong>Smart Queue Management (SQM)</strong> using modern algorithms like <strong>CAKE</strong> or <strong>FQ-CoDel</strong>—and once tuned properly, your ping stays flat within &plusmn;3 ms even while someone saturates your upload pipe at 100%.</p>

<h2>The Physics of Bufferbloat: Why Fast Internet Still Lags</h2>
<p>Modems, ONTs, and older routers contain oversized memory buffers designed to never drop a single packet during brief bursts. When a bulk TCP flow (like an iCloud backup or OneDrive sync) fills your ISP's upload or download pipe, it keeps shoving packets into that buffer until the queue holds 50 to 500 milliseconds worth of queued data. Because the buffer operates on a dumb <strong>First-In, First-Out (FIFO)</strong> basis, your tiny 60-byte gaming UDP packet or DNS query gets stuck waiting at the back of a giant queue behind 1,500-byte video upload frames.</p>

<p><strong>SQM (FQ-CoDel and CAKE)</strong> solves this in two brilliant ways:</p>
<ul>
  <li><strong>Flow Isolation &amp; Fair Queuing:</strong> Every active network conversation gets its own micro-queue, and sparse/interactive packets (VoIP, gaming UDP, SSH, DNS, TCP ACKs) automatically jump to the front ahead of heavy bulk transfers.</li>
  <li><strong>Controlled Delay (CoDel):</strong> Instead of letting queues swell indefinitely, the router tracks how long packets sit waiting and gently drops or ECN-marks an occasional bulk packet early—signaling the sender's TCP congestion control to back off smoothly before latency ever climbs.</li>
</ul>

<figure class="my-6"><img src="/posts/how-to-stop-router-bufferbloat-fix-gaming-ping-spikes-sqm-diagram.svg" alt="SQM CAKE bufferbloat mitigation diagram showing baseline audit, bottleneck shifting, and A+ latency" width="1200" height="460" /><figcaption>How SQM CAKE stops bufferbloat: shaping WAN traffic slightly below your ISP's physical ceiling moves the queue off the ISP modem's giant FIFO buffer onto your router's fair-queuing scheduler.</figcaption></figure>

<h2>Step 1: Measure Your Current Bufferbloat (Wired First!)</h2>
<p>Never tune SQM over shaky Wi-Fi—you must separate wireless airtime contention from WAN bufferbloat first. Plug your PC or laptop directly into your router via Cat5e/Cat6 Ethernet (check our <a href="/how-to/how-to-enable-wake-on-lan-remote-boot-pc-over-internet">wired Ethernet setup guide</a> and compare wireless airtime differences in <a href="/tech/wi-fi-7-vs-wi-fi-6e-320mhz-mlo-latency-explained">Wi-Fi 7 vs Wi-Fi 6E MLO latency</a>).</p>

<ol>
  <li>Pause all downloads, torrents, and cloud backups on your home network.</li>
  <li>Open the <strong>Waveform Bufferbloat Test</strong> (<code>waveform.com/tools/bufferbloat</code>) or <strong>Cloudflare Speed Test</strong>.</li>
  <li>Record three numbers:
    <ul>
      <li><strong>Unloaded Latency:</strong> e.g., <code>14 ms</code></li>
      <li><strong>Download Active Latency:</strong> e.g., <code>+95 ms</code> (Grade C)</li>
      <li><strong>Upload Active Latency:</strong> e.g., <code>+280 ms</code> (Grade F—this is where most home networks fail horribly!)</li>
    </ul>
  </li>
</ol>

<h2>Step 2: Check Which Router Firmware Supports True SQM</h2>
<p>Not every ISP-supplied gateway can run CAKE or FQ-CoDel. Look up your hardware below before attempting configuration:</p>

<table>
  <thead>
    <tr>
      <th>Router Platform / Firmware</th>
      <th>SQM Algorithm Available</th>
      <th>Max Throughput Ceiling (Approx.)</th>
      <th>Setup Difficulty</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>OpenWrt</strong> (<code>luci-app-sqm</code>) / <strong>GL.iNet</strong></td>
      <td><strong>CAKE</strong> (<code>piece_of_cake.qos</code>) &amp; FQ-CoDel</td>
      <td>~250 Mbps on budget MIPS/ARM; 900+ Mbps on Filogic 830 / x86_64</td>
      <td>Easy GUI via LuCI</td>
    </tr>
    <tr>
      <td><strong>ASUSWRT-Merlin</strong> (ASUS AX/Pro models)</td>
      <td><strong>Adaptive QoS + CAKE / FQ-CoDel</strong></td>
      <td>~300–500 Mbps (CAKE disables Broadcom Runner HW acceleration)</td>
      <td>Built-in Adaptive QoS tab</td>
    </tr>
    <tr>
      <td><strong>Ubiquiti UniFi / EdgeRouter / OPNsense</strong></td>
      <td>FQ-CoDel (Smart Queues) / OPNsense FQ-CoDel + Dummynet</td>
      <td>1 Gbps+ on UCG-Ultra / OPNsense N100</td>
      <td>Moderate</td>
    </tr>
    <tr>
      <td><strong>Eero</strong> ("Optimize for Conferencing &amp; Gaming")</td>
      <td>CAKE / FQ-CoDel (automatic)</td>
      <td>Line-rate up to ~1 Gbps depending on generation</td>
      <td>1-Click toggle in Labs</td>
    </tr>
    <tr>
      <td><strong>TP-Link / Netgear Stock Firmware</strong></td>
      <td>Usually legacy priority lists only (No true AQM)</td>
      <td>N/A—fails loaded ping tests</td>
      <td>Flash OpenWrt or add dedicated SQM router</td>
    </tr>
  </tbody>
</table>

<h2>Step 3: Configure SQM CAKE Step-by-Step (OpenWrt Example)</h2>
<p>OpenWrt's <code>sqm-scripts</code> package is the gold standard for eliminating bufferbloat. If you run stock OpenWrt or a GL.iNet router (under <em>System &gt; Advanced LuCI</em>):</p>

<ol>
  <li>Install the SQM packages via SSH or <strong>System &gt; Software</strong>:
    <pre><code>opkg update
opkg install luci-app-sqm sqm-scripts kmod-sched-cake</code></pre>
  </li>
  <li>Navigate to <strong>Network &gt; SQM QoS</strong> in LuCI.</li>
  <li><strong>Basic Settings tab:</strong>
    <ul>
      <li>Check <strong>Enable this SQM instance</strong>.</li>
      <li><strong>Interface name:</strong> Select your WAN interface (<code>wan</code>, <code>eth0.2</code>, or <code>pppoe-wan</code> if your fiber ISP uses PPPoE).</li>
      <li><strong>Download speed (kbit/s):</strong> Set to <strong>88%</strong> of your consistent minimum real-world speedtest (e.g., for a 200 Mbps connection, enter <code>176000</code>).</li>
      <li><strong>Upload speed (kbit/s):</strong> Set to <strong>88%</strong> of your consistent upload speed (e.g., for 40 Mbps upload, enter <code>35200</code>).</li>
    </ul>
  </li>
  <li><strong>Queue Discipline tab:</strong>
    <ul>
      <li><strong>Queuing discipline:</strong> Select <code>cake</code>.</li>
      <li><strong>Queue setup script:</strong> Select <code>piece_of_cake.qos</code> (or <code>layer_cake.qos</code> if you want DSCP priority lanes).</li>
      <li>Check <strong>Show and Use Advanced Configuration</strong> and add to <em>Advanced option string</em>:
        <br />Upload: <code>nat dual-srchost ack-filter</code> (if asymmetric upload &lt; 1/10th of download, <code>ack-filter</code> helps tremendously!)
        <br />Download: <code>nat dual-dsthost ingress</code>
      </li>
    </ul>
  </li>
  <li><strong>Link Layer Adaptation tab:</strong>
    <ul>
      <li><strong>Fiber / Cable Ethernet (DHCP/IPoE):</strong> Select <strong>Ethernet</strong> and set Per-Packet Overhead to <code>18</code> (Cable DOCSIS) or <code>44</code> (conservative Fiber/PPPoE/VLAN safe default; pure PPPoE-over-VLAN is <code>34</code> or <code>44</code>).</li>
      <li><strong>VDSL2 / DSL:</strong> Select <strong>Ethernet</strong> with overhead <code>22</code>–<code>34</code> (or ATM <code>44</code> for legacy ADSL).</li>
    </ul>
  </li>
  <li>Click <strong>Save &amp; Apply</strong>.</li>
</ol>

<h2>Step 4: Critical Gotcha—Hardware NAT Offloading &amp; CPU Bottlenecks</h2>
<p>If you turn on SQM and your Waveform Bufferbloat score stays a <strong>C</strong> or <strong>D</strong>, check these two hidden traps immediately:</p>

<ul>
  <li><strong>Disable Software/Hardware Flow Offloading:</strong> On OpenWrt (<strong>Network &gt; Firewall</strong>) and ASUS routers, Hardware NAT / Flow Offloading bypasses the Linux kernel traffic control (<code>tc</code>) queue completely—meaning packets skip SQM altogether! Disable Hardware/Software Flow Offloading when using SQM, or accept that SQM only shapes traffic traversing the CPU.</li>
  <li><strong>Watch Router CPU Saturation:</strong> CAKE runs on a single CPU core per queue on many ARM routers. SSH into your router during a speedtest and run <code>top</code> or <code>htop</code>. If <code>%sirq</code> (software interrupt) hits 100%, your router's CPU is too weak for CAKE at that gigabit rate. Switch <code>cake</code> to <code>fq_codel</code> + <code>simplest_tbf.qos</code> (which uses ~40% less CPU), or upgrade the router front-end to an inexpensive dual-2.5G Intel N100 mini PC running OpenWrt/OPNsense.</li>
</ul>

<h2>Step 5: Dialing In Your Exact A+ Sweet Spot &amp; Link Overhead</h2>
<p>Run the Waveform Bufferbloat test again over Ethernet and tune your kbit/s sliders using binary search:</p>

<ol>
  <li>If loaded ping still spikes by <code>+15 ms</code> or more, your ISP's real throughput dips below your current SQM cap during peak hours. Lower the Download or Upload kbit/s value by <strong>5%</strong> and re-test until loaded latency stays within <strong>+0 ms to +5 ms</strong> of unloaded ping (Grade <strong>A+</strong>).</li>
  <li>Once Grade A+ is locked in, bump the cap upward in 2% increments until latency begins to creep above +6 ms, then step back one notch. That is your maximum line efficiency.</li>
  <li>Remember that wireless interference can still add jitter between your PC and router—check our <a href="/tech/wifi-5-vs-wifi-6-vs-wifi-7-router-upgrade-worth-it">Wi-Fi 5 vs Wi-Fi 6 vs Wi-Fi 7 router guide</a> and <a href="/tech/cloud-gaming-network-latency-architecture-geforce-now-xbox">cloud gaming network latency breakdown</a> for optimal 5 GHz / 6 GHz channel width setup.</li>
</ol>

<h3>WAN Link Layer Overhead Cheat Sheet</h3>
<p>Every ISP encapsulation adds extra header bytes around your IP packets. If SQM assumes 1,500 bytes when your ISP actually sends 1,544 bytes on the wire, your shaper slowly leaks extra packets into the ISP modem queue during bursts of small packets:</p>

<table>
  <thead>
    <tr>
      <th>Connection Type</th>
      <th>SQM Link Layer Mode</th>
      <th>Per-Packet Overhead (Bytes)</th>
      <th>Extra CAKE Keyword</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Fiber ONT (DHCP / IPoE)</strong></td>
      <td>Ethernet</td>
      <td><code>38</code> or <code>44</code> (conservative safe)</td>
      <td><code>ether-vlan</code> if VLAN tagged</td>
    </tr>
    <tr>
      <td><strong>Fiber ONT (PPPoE + VLAN, e.g., Jio/Airtel/BT)</strong></td>
      <td>Ethernet</td>
      <td><code>44</code> (exact PPPoE+VLAN+GPON safe)</td>
      <td><code>pppoe-ptm</code> or <code>overhead 44</code></td>
    </tr>
    <tr>
      <td><strong>Cable Modem (DOCSIS 3.0 / 3.1)</strong></td>
      <td>Ethernet</td>
      <td><code>18</code> (or <code>docsis</code> keyword)</td>
      <td><code>docsis ack-filter</code> on upload</td>
    </tr>
    <tr>
      <td><strong>VDSL2 (FTTC)</strong></td>
      <td>Ethernet</td>
      <td><code>34</code> (with PPPoE/VLAN) or <code>22</code></td>
      <td><code>ptm</code></td>
    </tr>
  </tbody>
</table>

<h2>Step 6: What If Your ISP Forces You to Keep Their Combo ONT/Modem?</h2>
<p>Many fiber ISPs supply a locked combo ONT/Wi-Fi box with zero SQM support. You do <em>not</em> have to live with F-grade bufferbloat:</p>
<ul>
  <li><strong>Best Option—Bridge Mode:</strong> Put the ISP ONT/modem into <strong>Bridge Mode</strong> (sometimes called IP Passthrough), plug its LAN1 port into the WAN port of an OpenWrt/GL.iNet/ASUS router running CAKE SQM, and connect all home Wi-Fi and Ethernet clients exclusively behind your SQM router.</li>
  <li><strong>Fallback—DMZ + Wi-Fi Off on ISP Box:</strong> If your ISP forbids Bridge Mode, disable Wi-Fi radios on the ISP box, give your SQM router a static WAN IP on the ISP subnet, place that IP in the ISP box's <strong>DMZ</strong>, and connect <em>every</em> device in the house to your SQM router so 100% of traffic passes through CAKE.</li>
</ul>

<h2>Step 7: Handling Variable-Speed Links (5G / Cable Peak Congestion) &amp; DSCP</h2>
<p>Static SQM works effortlessly on consistent fiber lines, because a 300/300 Mbps GPON circuit delivers virtually identical throughput at 3 PM and 10 PM. On <strong>DOCSIS cable</strong> or <strong>5G Home Internet (FWA)</strong>, real ISP bandwidth can sag from 250 Mbps at noon down to 90 Mbps during 8 PM neighborhood congestion. If your SQM shaper stays pinned at 220 Mbps when the ISP can only push 90 Mbps, bufferbloat returns during prime time.</p>

<ul>
  <li><strong>For Variable Connections:</strong> Shape to <strong>85% of your worst-case evening speedtest</strong> (not your noon best-case!), or on OpenWrt install the community <strong>CAKE-autorate</strong> service, which continuously pings multiple reflectors (<code>1.1.1.1</code>, <code>8.8.8.8</code>, <code>9.9.9.9</code>) every 50 ms and dynamically lowers/raises CAKE bandwidth ceilings whenever latency rises.</li>
  <li><strong>Do You Need Manual Port Forwarding or DSCP Rules for Gaming?</strong> With <code>piece_of_cake.qos</code>, almost never—because sparse gaming UDP packets already receive instant front-of-line scheduling inside CAKE's flow-isolation hashes. Only switch to <code>layer_cake.qos</code> if you run heavy multi-stream local backups alongside competitive VoIP/gaming and want explicit DSCP diffserv tin prioritization (<code>EF</code> / <code>CS4</code>).</li>
</ul>
""",
    },
    {
        "id": 369,
        "slug": "how-to-configure-split-tunneling-vpn-windows-android-local-lan",
        "title": "How to Set Up VPN Split Tunneling so Banking Apps and Local Printers Still Work (2026)",
        "metaTitle": "Configure VPN Split Tunneling for Banking Apps & Local LAN (2026)",
        "metaDescription": "VPN breaking your HP printer, NAS, UPI/banking apps, or Netflix? Learn how to configure IP/CIDR and per-app VPN split tunneling cleanly on Windows 11, Android, and WireGuard.",
        "metaKeywords": "vpn split tunneling windows 11, vpn local lan printer not working, wireguard allowedips split tunnel, android vpn bypass banking apps, exclude local subnet vpn",
        "excerpt": "Turning on a full-tunnel VPN often breaks your local laser printer, disconnects your Synology NAS, and locks banking or UPI apps behind fraud blocks. Proper VPN split tunneling fixes all three without exposing your traffic to leaks.",
        "description": "Step-by-step guide to configuring per-app and IP/CIDR split tunneling across commercial VPN clients, WireGuard AllowedIPs, Windows 11 routing tables, and Android VPN exclusions.",
        "publishedAt": "2026-12-02T05:45:00.000Z",
        "updatedAt": "2026-12-02T05:45:00.000Z",
        "category": {"name": "How-To", "slug": "how-to"},
        "tags": ["VPN Split Tunneling", "WireGuard", "Windows 11", "Android", "Local LAN"],
        "author": {"name": "Aditya Yogi", "slug": "aditya-yogi"},
        "altImage": "Routing architecture diagram showing VPN split tunneling separating local LAN and banking traffic from encrypted VPN flows",
        "faq": [
            {
                "title": "Why does my Wi-Fi printer or NAS disappear as soon as I connect to a VPN?",
                "description": "In full-tunnel mode (0.0.0.0/0), the VPN client overrides your default gateway and sometimes enables strict Kill Switch firewall rules that block non-tunnel interfaces—meaning packets bound for 192.168.1.50 get swallowed or routed out to the remote VPN server instead of your local router."
            },
            {
                "title": "Is VPN split tunneling safe for banking apps?",
                "description": "Yes, on trusted home or cellular networks, because modern banking apps already enforce strict TLS 1.3 and certificate pinning. In fact, many banks immediately freeze accounts or trigger endless OTP challenges if your IP teleports to a commercial VPN exit node in another city or country. On untrusted airport/hotel Wi-Fi, keep banking inside a clean encrypted tunnel or use cellular data."
            },
            {
                "title": "Why does my WireGuard AllowedIPs exclusion still fail to block DNS leaks or break local LAN?",
                "description": "Because WireGuard replaces your system DNS resolver with the tunnel's internal DNS server (such as 10.64.0.1). If your local printer or NAS is addressed by hostname (e.g., nas.local) rather than IP, or if your AllowedIPs excludes RFC1918 subnets without preserving local DNS/mDNS, host discovery fails."
            }
        ],
        "svg_badge": "NETWORK ROUTING",
        "svg_title_1": "Master VPN Split Tunneling",
        "svg_title_2": "Keep LAN & Banking Working",
        "svg_sub_1": "Route local printers, NAS shares, low-ping games, and strict banking apps",
        "svg_sub_2": "cleanly around your encrypted tunnel on Windows 11, Android, and WireGuard.",
        "svg_cards": [
            {
                "title": "LAN Exclusion",
                "sub": "Printers, NAS & Casting",
                "b1": "Toggle Allow LAN traffic",
                "b2": "Exclude 192.168.0.0/16",
                "b3": "Preserve mDNS / SMB discovery",
            },
            {
                "title": "App Bypass",
                "sub": "Windows & Android",
                "b1": "Exclude banking & UPI apps",
                "b2": "Bypass anti-cheat FPS games",
                "b3": "Route browsers through VPN",
            },
            {
                "title": "WireGuard CIDR",
                "sub": "Precision AllowedIPs",
                "b1": "Calculate non-LAN subnets",
                "b2": "Keep Kill Switch leak-free",
                "b3": "Verify with tracert & DNS check",
            },
        ],
        "diagram_title": "VPN Split Tunneling Packet Routing Architecture",
        "diagram_subtitle": "Separating trusted RFC1918 LAN & sensitive banking apps from encrypted remote VPN traffic",
        "diagram_takeaway": "Always match split tunneling mode (Include vs Exclude) with your DNS and Kill Switch policy.",
        "diagram_steps": [
            {
                "title": "1. Classify Flows",
                "line1": "Identify LAN (192.168.x.x)",
                "line2": "List banking/game binaries",
                "metric": "3 distinct traffic tiers",
            },
            {
                "title": "2. Unlock Local LAN",
                "line1": "Enable LAN Access in client",
                "line2": "Or carve RFC1918 out of WG",
                "metric": "Printer/NAS stays visible",
            },
            {
                "title": "3. Apply App Rules",
                "line1": "Exclude mobile bank/UPI apps",
                "line2": "Bypass anti-cheat executables",
                "metric": "Zero fraud IP lockouts",
            },
            {
                "title": "4. Audit Leaks",
                "line1": "Test printer IP + tracert",
                "line2": "Run dnsleaktest on VPN tab",
                "metric": "Clean split verification",
            },
        ],
        "html": r"""
<p class="lead">You flip on your VPN for privacy, and within ten seconds three everyday workflows break: your wireless Brother printer goes <em>Offline</em>, your local Jellyfin/Plex server stops buffering, and your banking or UPI app throws a suspicious-location security error. That happens because default <strong>Full-Tunnel (<code>0.0.0.0/0</code>)</strong> VPN configurations hijack every packet leaving your device—even traffic meant for a printer sitting three feet away on your desk.</p>

<p><strong>Split tunneling</strong> solves this cleanly by carving out two lanes: trusted local subnet traffic and specific apps take your direct ISP/LAN path, while browsers, downloads, and everything else stay encrypted inside the VPN tunnel. Here is how to configure it properly across Windows 11, Android, and raw WireGuard configs without introducing DNS leaks.</p>

<h2>Understanding the Two Types of Split Tunneling</h2>
<p>Before changing toggles, choose the right policy model for your threat model (if you run enterprise ZTNA or home mesh VPNs, see our <a href="/tech/why-traditional-vpns-are-being-replaced-by-zero-trust-ztna">Zero Trust vs. Traditional VPN architecture</a> and <a href="/apps/best-mesh-vpn-remote-access-apps-tailscale-zerotier-netbird">Tailscale / ZeroTier mesh VPN guide</a>):</p>

<table>
  <thead>
    <tr>
      <th>Split Tunnel Mode</th>
      <th>How It Routes Traffic</th>
      <th>Best Use Case</th>
      <th>Privacy / Security Trade-Off</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Exclude (Inverse Split Tunnel)</strong></td>
      <td>Everything goes through VPN <em>except</em> chosen apps or local IP ranges</td>
      <td>Everyday privacy: keep 95% of apps tunneled while unbreaking printers, banking apps, and low-ping games</td>
      <td>Safest default—newly installed apps are automatically protected</td>
    </tr>
    <tr>
      <td><strong>Include (Exclusive Split Tunnel)</strong></td>
      <td>Everything uses your normal ISP <em>except</em> chosen apps inside the VPN</td>
      <td>Routing only one browser, torrent client, or work tool through a VPN while leaving gaming/streaming untouched</td>
      <td>Zero disruption to daily apps, but unchosen tools bypass VPN</td>
    </tr>
    <tr>
      <td><strong>LAN / Subnet Bypass Only</strong></td>
      <td>Excludes private RFC1918 ranges (<code>192.168.0.0/16</code>, <code>10.0.0.0/8</code>, <code>172.16.0.0/12</code>)</td>
      <td>Fixes local printers, NAS SMB shares, Chromecast, and AirPlay while keeping all internet traffic tunneled</td>
      <td>Highest security; zero external internet traffic leaves the VPN</td>
    </tr>
  </tbody>
</table>

<figure class="my-6"><img src="/posts/how-to-configure-split-tunneling-vpn-windows-android-local-lan-diagram.svg" alt="VPN split tunneling packet routing diagram separating LAN, banking apps, and encrypted browser traffic" width="1200" height="460" /><figcaption>Clean split tunneling policy: RFC1918 local LAN devices stay directly reachable, strict banking/anti-cheat apps use your verified home ISP IP, and web browsing remains encrypted through the VPN tunnel.</figcaption></figure>

<h2>Part 1: Fix Local Printers &amp; NAS First (LAN Traffic Exclusion)</h2>
<p>Always fix local LAN access before setting up per-app exclusions. Most quality VPN clients (Mullvad, Proton VPN, IVPN, Windscribe, NordVPN) ship with a specific firewall toggle because Windows Filtering Platform (WFP) Kill Switches block local subnets by default:</p>

<ul>
  <li><strong>Mullvad VPN:</strong> Go to <strong>Settings (gear icon) &gt; VPN settings</strong> and enable <strong>Local network sharing</strong>.</li>
  <li><strong>Proton VPN:</strong> Go to <strong>Settings &gt; Connection</strong> and enable <strong>Allow LAN connections</strong>. (Note: enabling strict <em>Permanent Kill Switch</em> in some clients overrides LAN sharing unless explicitly allowed.)</li>
  <li><strong>Tailscale (When Using an Exit Node):</strong> If you route all traffic through a home or Mullvad exit node on Tailscale, local LAN access is blocked by default for safety. Re-enable local printers cleanly via CLI or menu:
    <pre><code>tailscale up --exit-node=&lt;node-ip&gt; --exit-node-allow-lan-access=true</code></pre>
  </li>
</ul>

<h3>Windows Firewall "Public Network" Trap</h3>
<p>Even with <em>Allow LAN</em> turned on in your VPN app, Windows 11 often marks the virtual VPN adapter or switches your Wi-Fi profile to <strong>Public</strong>, which silently blocks SMB file shares and printer discovery (mDNS/WSD). Press <kbd>Win</kbd> + <kbd>I</kbd> &gt; <strong>Network &amp; internet &gt; Wi-Fi / Ethernet &gt; Properties</strong> and confirm your home network profile is set to <strong>Private network</strong> (never Public on your own home router).</p>

<h2>Part 2: Per-App Split Tunneling on Windows 11</h2>
<p>Modern Windows VPN clients implement per-app split tunneling at the Windows Filtering Platform (WFP) socket layer. Use this workflow to exclude banking browsers, Steam games, or anti-cheat clients:</p>

<ol>
  <li>Open your VPN client's <strong>Settings &gt; Split Tunneling</strong> (in Proton VPN, Mullvad, Surfshark, or Windscribe).</li>
  <li>Select <strong>Exclude apps</strong> mode.</li>
  <li>Add the exact executable paths (<code>.exe</code>) you want routed outside the VPN. Common catches:
    <ul>
      <li><strong>Edge / Chrome Banking Profile:</strong> Exclude a dedicated secondary browser (e.g., <code>C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe</code>) strictly for banking while keeping Firefox/Brave inside the VPN for general browsing!</li>
      <li><strong>Games &amp; Launchers:</strong> If you exclude a game, you must exclude <em>both</em> the launcher (e.g., <code>steam.exe</code> or <code>RiotClientServices.exe</code>) and the actual game binary inside <code>steamapps\common\...</code>, otherwise the launcher inherits a VPN socket or blocks login.</li>
    </ul>
  </li>
  <li><strong>Important Restart Rule:</strong> Completely close excluded apps (check the system tray, not just the X button) and relaunch them <em>after</em> enabling split tunneling so Windows binds fresh sockets to your physical network adapter.</li>
</ol>

<h2>Part 3: Per-App Split Tunneling on Android (Banking, UPI &amp; Android Auto)</h2>
<p>Android natively supports per-app VPN exclusion via <code>VpnService.Builder.addDisallowedApplication()</code>, making Android split tunneling remarkably reliable:</p>

<ol>
  <li>Open your VPN app (Mullvad, Proton VPN, WireGuard official app, or AdGuard/RethinkDNS—see our <a href="/apps/best-dns-content-filter-apps-android-adguard-rethinkdns">Android DNS &amp; firewall comparison</a>) and navigate to <strong>Settings &gt; Split Tunneling</strong> (in the official WireGuard app, tap the <strong>Pencil icon</strong> on your tunnel &gt; <strong>All Applications</strong> &gt; <em>Exclude</em>).</li>
  <li>Check all apps that refuse VPN IPs or break local discovery:
    <ul>
      <li><strong>Banking &amp; Payment Apps:</strong> GPay, PhonePe, Paytm, Chase, HDFC, SBI YONO (prevents instant session logout or fraud holds).</li>
      <li><strong>Casting &amp; Smart Home:</strong> Google Home, Spotify (for Chromecast/Spotify Connect), Mi Home, Sonos.</li>
      <li><strong>Android Auto &amp; Maps:</strong> Wireless Android Auto relies on direct local 5 GHz Wi-Fi P2P sockets that many VPN Kill Switches break unless excluded.</li>
    </ul>
  </li>
  <li><strong>Pro Tip for Home Pi-hole Users:</strong> If your goal is blocking ads/trackers across apps rather than hiding your IP from websites, combine split tunneling with <a href="/how-to/how-to-set-up-pi-hole-network-wide-ad-blocker-home-router-dns">Pi-hole local DNS blocking</a> or a WireGuard home-DNS-only tunnel so banking apps see your real ISP IP while trackers remain blocked.</li>
</ol>

<h2>Part 4: Precision WireGuard <code>AllowedIPs</code> for Local LAN Access</h2>
<p>If you use the lightweight official <strong>WireGuard</strong> desktop client rather than a commercial GUI, notice that WireGuard does not have an "Allow LAN" checkbox on Windows/macOS. Setting <code>AllowedIPs = 0.0.0.0/0, ::/0</code> routes <em>everything</em> into the tunnel (though modern WireGuard Windows clients add a checkbox <em>"Block untunneled traffic (kill-switch)"</em> that kills LAN unless handled).</p>

<p>To route all public internet IPv4 traffic through WireGuard while leaving all private RFC1918 LAN subnets (<code>10.0.0.0/8</code>, <code>172.16.0.0/12</code>, <code>192.168.0.0/16</code>, and multicast/broadcast) completely outside the tunnel, replace <code>0.0.0.0/0</code> in your WireGuard <code>[Peer]</code> block with the exact non-private CIDR supernets:</p>

<pre><code>[Peer]
PublicKey = &lt;SERVER_PUBLIC_KEY&gt;
Endpoint = vpn.example.com:51820
AllowedIPs = 0.0.0.0/5, 8.0.0.0/7, 11.0.0.0/8, 12.0.0.0/6, 16.0.0.0/4, 32.0.0.0/3, 64.0.0.0/2, 128.0.0.0/3, 160.0.0.0/5, 168.0.0.0/6, 172.0.0.0/12, 172.32.0.0/11, 172.64.0.0/10, 172.128.0.0/9, 173.0.0.0/8, 174.0.0.0/7, 176.0.0.0/4, 192.0.0.0/9, 192.128.0.0/11, 192.160.0.0/13, 192.169.0.0/16, 192.170.0.0/15, 192.172.0.0/14, 192.176.0.0/12, 192.192.0.0/10, 193.0.0.0/8, 194.0.0.0/7, 196.0.0.0/6, 200.0.0.0/5, 208.0.0.0/4</code></pre>

<p><em>Uncheck</em> "Block untunneled traffic" inside the Windows WireGuard edit dialog if you need local subnet communication with that CIDR list, and verify your routing table cleanly with <code>route print</code> in Windows Terminal.</p>

<h2>Step 5: macOS, Windows Built-In VPNs &amp; Streaming App Gotchas</h2>
<p>Not every platform exposes split tunneling with the same level of control:</p>
<ul>
  <li><strong>macOS Apple Network Extension Limits:</strong> Because Apple tightened kernel extensions in modern macOS, several commercial VPN clients offer per-app split tunneling on Windows and Android while omitting it—or disabling it alongside Apple Private Relay—on macOS. If your Mac client lacks per-app exclusion, use IP/CIDR split routing inside WireGuard or run a dedicated browser container/SOCKS5 proxy inside your VPN client (such as Mullvad's SOCKS5 proxy at <code>10.64.0.1:1080</code>) so only Firefox goes over the VPN while Safari and AirDrop stay native.</li>
  <li><strong>Windows Built-In IKEv2 / L2TP Work VPNs:</strong> When connecting to an office VPN using Windows Settings, disable <em>Use default gateway on remote network</em> (via <code>ncpa.cpl</code> &gt; VPN Adapter &gt; Properties &gt; Networking &gt; IPv4 &gt; Advanced) and add only your company subnet in PowerShell so Netflix and YouTube stop saturating office bandwidth:
    <pre><code>Set-VpnConnection -Name "WorkVPN" -SplitTunneling $True
Add-VpnConnectionRoute -ConnectionName "WorkVPN" -DestinationPrefix "10.20.0.0/16" -PassThru</code></pre>
  </li>
  <li><strong>Streaming Services &amp; CDNs:</strong> Streaming platforms (Netflix, Prime Video, Hotstar) cache regional entitlement tokens and match DNS resolver geography against source IP. If you exclude a streaming app, also ensure its WebView helper or Smart TV Cast target is excluded, or keep a clean un-tunneled browser profile solely for DRM streaming.</li>
</ul>

<h2>Step 6: Verify Split Tunneling Without Leaks</h2>
<ol>
  <li><strong>Test LAN Reachability:</strong> Ping your printer or NAS IP (<code>ping 192.168.1.50</code>) with the VPN connected; latency should be <code>&lt; 3 ms</code>.</li>
  <li><strong>Test IP Separation:</strong> Visit <code>ipleak.net</code> inside your tunneled browser (must show the VPN exit IP and VPN DNS servers), and open your excluded banking browser to verify it sees your home ISP IP.</li>
  <li><strong>Check IPv6 Leaks:</strong> Many split-tunnel configurations exclude IPv4 cleanly while accidentally leaking IPv6 queries directly to your ISP. Either ensure your VPN tunnels IPv6 (<code>::/0</code>) or check <em>IPv6 Leak Protection</em> inside your client settings.</li>
  <li><strong>Verify Route Precedence:</strong> Run <code>tracert -d 1.1.1.1</code> and <code>tracert -d 192.168.1.1</code> in Windows Terminal—public traffic should hop into your VPN virtual gateway IP, while LAN traffic must hit your physical router directly in 1 hop.</li>
</ol>

<h2>Troubleshooting Stubborn Split-Tunneling Edge Cases</h2>
<ul>
  <li><strong>Excluded Windows App Still Uses VPN IP:</strong> Modern Electron and Chromium-based apps (Discord, Slack, Spotify, Edge) spawn multiple background child processes and reuse existing network helper services. Close the app completely via Task Manager (<strong>End task</strong> on all helper instances), disable <em>Startup Boost</em> / <em>Continue running background apps</em> inside browser settings, and restart it while the VPN is already connected.</li>
  <li><strong>Corporate VPN + Personal Privacy VPN Conflict:</strong> Running two kernel-level VPN drivers (for example, Cisco AnyConnect or GlobalProtect alongside WireGuard/Mullvad) on the same Windows host almost always triggers route collisions and DNS blackholes. Use split-tunneling on a single client or isolate one inside a lightweight VM / separate Windows user profile.</li>
  <li><strong>Local Hostname Resolution Fails While IP Works:</strong> If <code>\\192.168.1.50\media</code> mounts immediately while <code>\\nas.local\media</code> fails when VPN is active, your VPN adapter's DNS server is hijacking single-label or <code>.local</code> queries. Add static IP mappings inside <code>C:\Windows\System32\drivers\etc\hosts</code> (Windows) or enable your VPN's <em>Local Network Sharing</em> / <em>Custom Local DNS</em> option so private hostnames resolve locally.</li>
</ul>
""",
    },
    {
        "id": 370,
        "slug": "how-to-decrypt-bitlocker-drive-recover-lost-recovery-key",
        "title": "How to Unlock a BitLocker-Encrypted Drive and Find Your 48-Digit Recovery Key (2026)",
        "metaTitle": "Unlock BitLocker Drive & Find 48-Digit Recovery Key (2026)",
        "metaDescription": "Stuck on the blue BitLocker recovery screen after a BIOS update or SSD swap? Learn every official location to retrieve your 48-digit recovery key, decrypt via manage-bde, and rescue data.",
        "metaKeywords": "bitlocker recovery key find, unlock bitlocker drive without key, blue bitlocker screen after bios update, manage-bde unlock recovery password, microsoft account bitlocker key",
        "excerpt": "A routine BIOS update, TPM reset, or SSD swap can suddenly greet you with a blue screen demanding a 48-digit BitLocker recovery key you never remember turning on. Here is where Windows secretly hides that key—and how to decrypt or rescue your drive safely.",
        "description": "Comprehensive BitLocker recovery guide covering Windows 11 automatic Device Encryption, Microsoft Account, Entra ID, local Key ID matching, BIOS PCR rollback tricks, and manage-bde CLI decryption.",
        "publishedAt": "2026-12-02T06:00:00.000Z",
        "updatedAt": "2026-12-02T06:00:00.000Z",
        "category": {"name": "How-To", "slug": "how-to"},
        "tags": ["BitLocker", "Data Recovery", "Windows 11", "Encryption", "TPM 2.0"],
        "author": {"name": "Aditya Yogi", "slug": "aditya-yogi"},
        "altImage": "Diagram illustrating BitLocker TPM PCR validation, recovery key lookup paths, and manage-bde decryption workflow",
        "faq": [
            {
                "title": "Why is my Windows 11 laptop asking for a BitLocker recovery key if I never turned BitLocker on?",
                "description": "Windows 11 Home and Pro automatically activate 'Device Encryption' (a streamlined version of BitLocker) the moment you sign into a Modern Standby PC with a Microsoft account—silently backing up the 48-digit recovery key to that Microsoft account in the cloud."
            },
            {
                "title": "Can anyone crack or bypass a 48-digit BitLocker recovery key without the key?",
                "description": "No. BitLocker encrypts your volume with AES-128 or AES-256 XTS, and the 48-digit numeric key represents a 128-bit cryptographic recovery secret stored in the volume metadata. Without the 48-digit recovery key, a valid user password/PIN, or an intact TPM sealing state (such as reversing a BIOS setting that broke PCR validation), brute-forcing is mathematically impossible."
            },
            {
                "title": "Why did a BIOS update or enabling/disabling Secure Boot trigger the BitLocker screen?",
                "description": "By default, BitLocker seals the Volume Master Key to your motherboard's TPM 2.0 Platform Configuration Registers (PCR 7 and PCR 11). Updating UEFI firmware, clearing TPM, toggling Secure Boot, or switching SATA/NVMe modes alters those PCR hashes, causing TPM to refuse auto-unlock until you enter the 48-digit key once."
            }
        ],
        "svg_badge": "BITLOCKER RESCUE",
        "svg_title_1": "Unlock BitLocker Drives",
        "svg_title_2": "Find Your 48-Digit Key",
        "svg_sub_1": "Trace hidden Windows 11 Device Encryption keys across Microsoft accounts,",
        "svg_sub_2": "Entra ID, local backups, and TPM PCR fixes—then decrypt cleanly via CLI.",
        "svg_cards": [
            {
                "title": "Match Key ID",
                "sub": "First 8 hex digits",
                "b1": "Read Key ID on blue prompt",
                "b2": "Never guess wrong account",
                "b3": "Check work/school Entra ID",
            },
            {
                "title": "Locate 48 Digits",
                "sub": "Cloud, USB & printouts",
                "b1": "aka.ms/myrecoverykey",
                "b2": "myaccount.microsoft.com",
                "b3": "Check .BEK / .TXT backups",
            },
            {
                "title": "Unlock & Decrypt",
                "sub": "WinRE manage-bde CLI",
                "b1": "Unlock with -rp 48-digits",
                "b2": "Run -off if migrating SSD",
                "b3": "Revert BIOS PCR if locked",
            },
        ],
        "diagram_title": "BitLocker Recovery Key Lookup & Volume Decryption Workflow",
        "diagram_subtitle": "Diagnosing why TPM auto-unlock failed, locating the matching Key ID, and decrypting safely",
        "diagram_takeaway": "Match the 8-char Key ID on the blue screen first—and check BIOS settings if TPM tripped.",
        "diagram_steps": [
            {
                "title": "1. Capture Key ID",
                "line1": "Read 8-char Key ID prefix",
                "line2": "Note drive label & date",
                "metric": "Example: A3F91C04",
            },
            {
                "title": "2. Check Key Vaults",
                "line1": "aka.ms/myrecoverykey",
                "line2": "Work Entra ID / .txt file",
                "metric": "Match exact 48-digit key",
            },
            {
                "title": "3. TPM / BIOS Check",
                "line1": "Restore Secure Boot / TPM",
                "line2": "Undo recent BIOS toggle",
                "metric": "Re-seal PCR 7 if possible",
            },
            {
                "title": "4. Unlock / Decrypt",
                "line1": "Enter key or manage-bde",
                "line2": "Back up key & verify health",
                "metric": "Data 100% intact",
            },
        ],
        "html": r"""
<p class="lead">You reboot after a Windows Update, a motherboard BIOS flash, or simply swap your NVMe SSD into a USB enclosure to pull files off a broken laptop—and Windows greets you with a stark blue wall: <strong>"Enter the recovery key to get going again."</strong> Worse, you may swear you never turned BitLocker on in your life.</p>

<p>In Windows 11, Microsoft automatically turns on <strong>Device Encryption</strong> (BitLocker under the hood) on almost every modern laptop as soon as you complete initial setup with a Microsoft Account. That means your 48-digit recovery key usually <em>does</em> exist—you just need to know every place Windows stores it, how to match the 8-character Key ID, and what hardware/BIOS rollback tricks can sometimes restore TPM auto-unlock even before you find the key.</p>

<h2>First: Do Not Format Anything—Understand Why TPM Locked You Out</h2>
<p>Normally, BitLocker hides seamlessly behind your motherboard's <strong>TPM 2.0 (Trusted Platform Module)</strong> chip (learn how hardware security chips protect keys in our <a href="/tech/hardware-security-modules-titan-m2-knox-vault-tee">Hardware Security Modules &amp; TEE breakdown</a>). Each time you press the power button, UEFI measures the boot chain into TPM <strong>Platform Configuration Registers (PCRs)</strong>. If the measurements match yesterday's boot, the TPM hands the Volume Master Key to Windows automatically.</p>

<p>The blue recovery screen appears whenever something breaks that measurement chain:</p>
<ul>
  <li>A UEFI/BIOS update changed Secure Boot keys or firmware hashes (PCR 0 / PCR 7).</li>
  <li>You toggled <strong>Secure Boot</strong>, <strong>CSM/Legacy Boot</strong>, or <strong>Intel PTT / AMD fTPM</strong> inside BIOS.</li>
  <li>You moved the SSD into a different PC or external USB enclosure (the new machine's TPM does not possess the old motherboard's sealed key).</li>
  <li>A dock, Thunderbolt device, or Windows boot manager fault altered the pre-boot hardware map.</li>
</ul>

<p><strong>Immediate Quick Check:</strong> If the lock happened right after you manually changed a BIOS toggle (like turning off Secure Boot for Linux or tweaking TPM), go back into BIOS and <strong>restore that exact setting to its prior value</strong>. Very often, restoring the original PCR state causes TPM to unlock Windows automatically with zero recovery key required!</p>

<figure class="my-6"><img src="/posts/how-to-decrypt-bitlocker-drive-recover-lost-recovery-key-diagram.svg" alt="BitLocker recovery key lookup and decryption workflow diagram" width="1200" height="460" /><figcaption>BitLocker rescue pipeline: capture the 8-character Key ID prefix, audit personal and work/school Microsoft key vaults, check reversible BIOS PCR changes, and unlock or decrypt via manage-bde.</figcaption></figure>

<h2>Step 1: Read Your 8-Character Key ID Prefix</h2>
<p>Before logging into accounts, write down the <strong>Key ID</strong> displayed on the blue BitLocker prompt (or in Windows Disk Explorer when unlocking a secondary drive). It looks like a 32-character GUID starting with eight distinct characters, such as <code>A3F91C04-...</code>. You may have several old laptops saved in your cloud account; matching the first 8 characters guarantees you type the right 48-digit key.</p>

<h2>Step 2: Check All 5 Official BitLocker Recovery Key Locations</h2>
<p>Work through these exact locations systematically—people routinely forget they signed in with an alternate Gmail-linked Microsoft Account, a partner's account during initial store setup, or a university/employer email:</p>

<table>
  <thead>
    <tr>
      <th>Storage Location</th>
      <th>Exact URL or Path to Check</th>
      <th>When Windows Uses It</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Personal Microsoft Account</strong></td>
      <td><code>https://account.microsoft.com/devices/recoverykey</code> (or <code>aka.ms/myrecoverykey</code>)</td>
      <td>Default for almost all Windows 11 Home/Pro consumer laptops</td>
    </tr>
    <tr>
      <td><strong>Work / School Account (Entra ID)</strong></td>
      <td><code>https://myaccount.microsoft.com</code> &rarr; <strong>Devices</strong> &rarr; select device &rarr; <strong>View BitLocker keys</strong></td>
      <td>If you ever added a college/company email under <em>Access work or school</em></td>
    </tr>
    <tr>
      <td><strong>Active Directory (Corporate IT)</strong></td>
      <td>Contact your organization's IT Helpdesk with the 8-char Key ID</td>
      <td>Domain-joined enterprise laptops</td>
    </tr>
    <tr>
      <td><strong>USB Flash Drive / Local File</strong></td>
      <td>Search old USB sticks or another PC for <code>BitLocker Recovery Key *.txt</code> or hidden <code>.BEK</code> files</td>
      <td>Manual BitLocker setup where user chose <em>Save to a file</em></td>
    </tr>
    <tr>
      <td><strong>Password Manager / Paper Printout</strong></td>
      <td>Search Bitwarden / 1Password / Apple Passwords for <code>Recovery Key</code> or 48 digits</td>
      <td>Manual backup during setup (see <a href="/apps/best-password-manager-apps-for-android-2026">password manager security practices</a>)</td>
    </tr>
  </tbody>
</table>

<p><em>Tip for Multi-Account Users:</em> If <code>aka.ms/myrecoverykey</code> shows "You don't have any BitLocker recovery keys uploaded," sign out completely and test <strong>every</strong> Microsoft alias, Xbox account, Skype login, or family member's Microsoft account that was ever signed into that PC on Day 1.</p>

<h2>Step 3: Unlock &amp; Decrypt Using <code>manage-bde</code> (Windows Terminal / WinRE)</h2>
<p>Once you have the 48-digit recovery password (formatted as eight 6-digit groups separated by hyphens, e.g., <code>123456-123456-...</code>), you can unlock the drive directly on the blue screen, or—if Windows still fails to boot cleanly—unlock and decrypt it from the Windows Recovery Command Prompt or a second PC using <code>manage-bde</code>.</p>

<h3>Option A: Unlock &amp; Extract Files From a Secondary PC or WinRE</h3>
<ol>
  <li>On the BitLocker blue screen, press <kbd>Esc</kbd> for more recovery options &gt; <strong>Skip this drive</strong> &gt; <strong>Troubleshoot &gt; Advanced options &gt; Command Prompt</strong> (or boot a Windows 11 installer USB and press <kbd>Shift</kbd> + <kbd>F10</kbd>).</li>
  <li>Check which drive letter holds your encrypted volume (often <code>C:</code> or <code>D:</code> inside WinRE) and its protection status:
    <pre><code>manage-bde -status</code></pre>
  </li>
  <li>Unlock the locked volume using your 48-digit key:
    <pre><code>manage-bde -unlock C: -RecoveryPassword 123456-234567-345678-456789-567890-678901-789012-890123</code></pre>
  </li>
  <li><strong>Optional—Fully Decrypt Before Cloning or Reinstalling:</strong> If you are rescuing data or preparing for an <a href="/how-to/how-to-clone-nvme-ssd-to-larger-drive-without-reinstalling-windows">NVMe SSD upgrade clone</a>, turn BitLocker off cleanly so the OS finishes decrypting every sector:
    <pre><code>manage-bde -off C:</code></pre>
    Wait until <code>manage-bde -status C:</code> reports <strong>Percentage Encrypted: 0.0%</strong> (takes 10–40 minutes depending on NVMe speed and used capacity).
  </li>
</ol>

<h3>Option B: Unlocking a BitLocker Drive on Linux (Emergency Rescue)</h3>
<p>If your Windows installation itself is corrupted and you booted an Ubuntu or Rescuezilla live USB to rescue files, you can still mount an unlocked BitLocker volume on Linux using <code>dislocker</code> or modern <code>cryptsetup</code>:</p>

<pre><code>sudo cryptsetup bitlkOpen /dev/nvme0n1p3 bitlocker_vol
# Enter your 48-digit recovery password when prompted
sudo mkdir -p /mnt/rescue
sudo mount -o ro /dev/mapper/bitlocker_vol /mnt/rescue</code></pre>

<h2>Step 4: If the Key Is Truly Gone—Realistic Options</h2>
<p>Unlike corrupted partition tables on unencrypted flash storage (covered in our <a href="/how-to/how-to-fix-sd-card-raw-filesystem-write-protected-without-formatting">RAW SD card non-destructive recovery guide</a>), AES-XTS full-disk encryption leaves zero readable plaintext headers behind. Beware of scam software claiming to "crack BitLocker in 5 minutes"—no utility can bypass AES without a valid key protector.</p>

<ul>
  <li><strong>Check if the Old Motherboard Still Boots:</strong> If you pulled the SSD out of an older PC that still turns on, put the SSD <em>back</em> inside the original motherboard! Its TPM chip still holds the sealed key and may boot straight to Windows without the 48-digit key, letting you run <code>manage-bde -protectors -get C:</code> inside Windows to read and export the key.</li>
  <li><strong>Wait Before Formatting:</strong> If the data is irreplaceable, set the SSD aside in a drawer while you search old emails, printouts, and work IT portals. Only if you confirm the key never existed and accept total data loss should you wipe and clean-install Windows via <code>diskpart &gt; clean</code>.</li>
</ul>

<h2>Step 5: Windows 11 Home vs. Pro &amp; Fixing Post-Update Boot Loops</h2>
<p>Many users get confused because <strong>Device Encryption</strong> appears in Windows 11 Home Settings without the classic <em>Manage BitLocker</em> Control Panel applet. Under the hood, both Windows 11 Home Device Encryption and Windows 11 Pro full BitLocker use identical AES-XTS volume formats and the exact same <code>manage-bde</code> command-line utility inside WinRE:</p>

<ul>
  <li><strong>Windows 11 Home:</strong> Encrypts all fixed drives automatically once you sign in with a Microsoft Account on a TPM 2.0 + Modern Standby device. You cannot configure custom pre-boot PINs or USB startup keys in Home, only turn encryption On/Off under <strong>Settings &gt; Privacy &amp; security &gt; Device encryption</strong>.</li>
  <li><strong>Windows 11 Pro / Enterprise:</strong> Adds full <code>control /name Microsoft.BitLockerDriveEncryption</code> management, allowing <code>TPM + PIN</code> pre-boot passphrases, BitLocker To Go for external USB SSDs, and Group Policy escrow enforcement.</li>
</ul>

<h3>Fixing an Endless BitLocker Prompt After Every Reboot</h3>
<p>What if typing your 48-digit recovery key lets Windows boot today, only for the blue BitLocker prompt to reappear on <em>every single restart</em>? That happens when the TPM's PCR binding remains stale or a Windows Boot Manager update failed to re-seal:</p>

<ol>
  <li>Boot into Windows using your 48-digit key once.</li>
  <li>Open an elevated Windows Terminal and suspend, then immediately re-enable BitLocker protectors so Windows forces the TPM 2.0 to capture fresh PCR firmware measurements:
    <pre><code>manage-bde -protectors -disable C:
manage-bde -protectors -enable C:</code></pre>
  </li>
  <li>Reboot once normally to verify Windows unlocks automatically without asking for the 48-digit code again.</li>
</ol>

<h2>Step 6: Future-Proof Your Setup Right Now</h2>
<p>If your PC is currently unlocked, run this one-liner in an elevated PowerShell/Command Prompt right now to inspect and export your recovery key into your offline password manager:</p>

<pre><code>manage-bde -protectors -get C:</code></pre>

<p>Copy the 48-digit Numerical Password into a secure vault, and always click <strong>Suspend BitLocker</strong> (via Control Panel or <code>manage-bde -protectors -disable C:</code>) right before flashing a motherboard BIOS update or cloning your drive—it automatically re-arms cleanly on the next reboot after TPM measures the new firmware. Note: suspending protection takes one second and does <em>not</em> decrypt the disk, making it effortless insurance before hardware changes.</p>

<h2>Emergency Recovery Checklist (Before Taking Your PC to a Repair Shop)</h2>
<ol>
  <li><strong>Do Not Let a Technician "Quick Reset" Your PC:</strong> Repair desks routinely wipe BitLocker-locked laptops instead of checking Microsoft Account recovery vaults. Always verify every personal, family, and school/work Microsoft account at <code>aka.ms/myrecoverykey</code> first.</li>
  <li><strong>Check Other Drives in the Same PC:</strong> If your PC has a secondary D: data drive encrypted with BitLocker, unlocking C: inside Windows may reveal a saved <code>BitLocker Recovery Key.txt</code> for D: (or vice versa), or let Windows auto-unlock D: once C: boots.</li>
  <li><strong>Never Clear TPM Inside BIOS During a BitLocker Lockout:</strong> Clicking <em>Clear TPM</em> or <em>Reset fTPM to Factory Defaults</em> permanently erases the motherboard's sealed hardware key—making the 48-digit recovery password your sole remaining way in. Only clear TPM <em>after</em> you have decrypted the drive or verified your 48-digit key works!</li>
</ol>
""",
    },
    {
        "id": 371,
        "slug": "how-to-fix-sd-card-raw-filesystem-write-protected-without-formatting",
        "title": "How to Recover Data from a RAW or Write-Protected SD Card Without Formatting (2026)",
        "metaTitle": "Recover RAW / Write-Protected SD Card Without Formatting (2026)",
        "metaDescription": "Windows says 'You need to format the disk before you can use it' on your camera SD card? Learn how to image the card safely, rescue RAW files with TestDisk/PhotoRec, and diagnose NAND read-only lock.",
        "metaKeywords": "sd card raw filesystem fix without formatting, recover photos raw sd card, sd card write protected diskpart, testdisk repair partition table sd card, nand flash read only mode",
        "excerpt": "When Windows suddenly tells you to 'format the disk in drive E: before you can use it' and properties show 0 bytes RAW, clicking Format destroys your partition index and triggers TRIM/erase cycles. Here is the forensic sector-image workflow to rescue your photos first.",
        "description": "Step-by-step data recovery workflow for RAW or write-protected SD and microSD cards without formatting, covering byte-for-byte disk imaging, TestDisk partition repair, PhotoRec signature carving, CHKDSK caveats, and controller read-only lock diagnostics.",
        "publishedAt": "2026-12-02T06:15:00.000Z",
        "updatedAt": "2026-12-02T06:15:00.000Z",
        "category": {"name": "How-To", "slug": "how-to"},
        "tags": ["SD Card", "Data Recovery", "RAW Filesystem", "TestDisk", "Write Protection"],
        "author": {"name": "Aditya Yogi", "slug": "aditya-yogi"},
        "altImage": "Forensic recovery workflow diagram for RAW and write-protected SD cards using sector imaging and TestDisk/PhotoRec",
        "faq": [
            {
                "title": "Should I run chkdsk E: /f on a RAW SD card to get my photos back?",
                "description": "No—never run chkdsk /f directly on an unbacked-up RAW SD card! First, CHKDSK refuses to run on pure RAW volumes ('CHKDSK is not available for RAW drives'). Second, on partially corrupted FAT32/exFAT cards, CHKDSK aggressively truncates cross-linked directory chains into generic FILE0000.CHK fragments, sometimes destroying folder structures and video headers permanently. Always image the card first."
            },
            {
                "title": "Why did my microSD card suddenly become permanently write-protected even with no physical lock switch?",
                "description": "Modern SD/microSD controllers monitor NAND flash wear and ECC bit-error rates. When bad blocks exhaust spare reserve capacity or a voltage brownout corrupts internal FTL firmware tables, the SD controller permanently trips its hardware read-only flag to protect remaining readable data from total collapse. Software tools like diskpart attributes disk clear readonly cannot override a hardware controller lock."
            },
            {
                "title": "Is Quick Format safe to click if I plan to use recovery software afterward?",
                "description": "Avoid formatting at all if possible. While Quick Format primarily overwrites the FAT/exFAT allocation tables rather than zeroing every sector, many modern UHS-II / SD Express card readers and cameras issue SD ERASE / DISCARD commands during formatting that wipe flash translation blocks irreversibly. Always image or run TestDisk/PhotoRec against the RAW device before touching format."
            }
        ],
        "svg_badge": "FLASH DATA RESCUE",
        "svg_title_1": "Rescue RAW SD Cards",
        "svg_title_2": "Recover Files Without Format",
        "svg_sub_1": "Never click Format or run chkdsk blindly: clone a raw .img backup first,",
        "svg_sub_2": "repair exFAT/FAT32 boot sectors with TestDisk, and carve lost photos cleanly.",
        "svg_cards": [
            {
                "title": "Stop & Preserve",
                "sub": "Protect fragile NAND",
                "b1": "Cancel Format prompts now",
                "b2": "Never run chkdsk on raw card",
                "b3": "Check adapter lock & reader",
            },
            {
                "title": "Sector Image",
                "sub": "ddrescue / HDD Raw Copy",
                "b1": "Clone failing card to .img",
                "b2": "Work exclusively on the copy",
                "b3": "Bypass dying flash sectors",
            },
            {
                "title": "Rebuild or Carve",
                "sub": "TestDisk & PhotoRec",
                "b1": "Restore backup FAT/exFAT",
                "b2": "Carve JPG, CR3, MP4 intact",
                "b3": "Test Diskpart for SW lock",
            },
        ],
        "diagram_title": "Forensic RAW & Write-Protected SD Card Recovery Pipeline",
        "diagram_subtitle": "How to extract intact photos and videos from corrupted flash without risking total NAND failure",
        "diagram_takeaway": "Always clone a byte-for-byte .img file first; never write repairs onto a failing SD card.",
        "diagram_steps": [
            {
                "title": "1. Triage Hardware",
                "line1": "Ignore Windows Format popup",
                "line2": "Swap cheap USB card reader",
                "metric": "Check lock tab & contacts",
            },
            {
                "title": "2. Clone Raw Image",
                "line1": "ddrescue or HDD Raw Copy",
                "line2": "Save full .img to local SSD",
                "metric": "Zero writes to SD card",
            },
            {
                "title": "3. Repair or Carve",
                "line1": "TestDisk: restore boot sector",
                "line2": "PhotoRec: carve raw headers",
                "metric": "Recover JPG/RAW/MP4 files",
            },
            {
                "title": "4. Diagnose Lock",
                "line1": "Diskpart clear readonly test",
                "line2": "Retire card if HW-locked",
                "metric": "Card replaced safely",
            },
        ],
        "html": r"""
<p class="lead">You pull the SD card out of your mirrorless camera, drone, or dashcam, slide it into a Windows 11 reader, and instead of your <code>DCIM</code> folder, Windows throws a cold warning: <strong>"You need to format the disk in drive E: before you can use it."</strong> Opening Disk Management shows the card sitting as <strong>RAW</strong>—or worse, Windows refuses every write with <strong>"The disk is write protected."</strong></p>

<p>Your instinctive reaction might be clicking <em>Format</em> ("I'll recover it after") or running <code>chkdsk</code>. <strong>Stop immediately.</strong> Both actions write metadata onto a fragile flash memory controller that may be on the verge of dying—and modern readers issue SD Erase commands that permanently zero blocks during a format. Follow the non-destructive forensic workflow below to rescue your files safely first.</p>

<h2>Why SD Cards Suddenly Turn RAW or Write-Protected</h2>
<p>Unlike spinning magnetic hard drives, SD and microSD cards use cheap single-chip NAND flash controllers running a tiny <strong>Flash Translation Layer (FTL)</strong> (compare flash wear behavior in our <a href="/tech/nvme-qlc-vs-tlc-nand-flash-slc-cache-tbw-endurance-explained">NAND flash architecture guide</a>). Two distinct failure modes trigger the panic errors you see:</p>

<table>
  <thead>
    <tr>
      <th>Symptom</th>
      <th>Underlying Cause</th>
      <th>Recovery Outlook</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>RAW Filesystem</strong> (Capacity still reads 64 GB / 128 GB in Disk Management)</td>
      <td>Camera powered off mid-write or card was unplugged without Eject, corrupting the FAT32/exFAT boot sector or partition table</td>
      <td><strong>Excellent (90%+):</strong> Actual photo/video sectors are untouched; TestDisk or PhotoRec recovers almost everything</td>
    </tr>
    <tr>
      <td><strong>Write-Protected (Software / Adapter)</strong></td>
      <td>Physical gray slide-lock tab bumped into Lock position, Windows registry <code>WriteProtect</code> policy, or stale read-only Diskpart attribute</td>
      <td><strong>Easy Fix:</strong> Slide adapter tab up, swap adapter, or clear attribute in <code>diskpart</code></td>
    </tr>
    <tr>
      <td><strong>Permanent Controller Read-Only Lock</strong></td>
      <td>NAND flash wear/bad-block errors crossed threshold; SD controller locked writes permanently to save remaining data</td>
      <td><strong>Data Readable, Card Dead:</strong> Copy/image all files off immediately, then discard the card (cannot be unlocked by software)</td>
    </tr>
    <tr>
      <td><strong>0 MB / No Media / Descriptor Error</strong></td>
      <td>Dead controller IC or broken solder/monolith trace (see <a href="/how-to/how-to-fix-windows-usb-device-descriptor-request-failed-error">USB descriptor failure triage</a>)</td>
      <td><strong>Hardware Fault:</strong> Clean gold pins with isopropyl alcohol; if still 0 MB across readers, only chip-off lab recovery helps</td>
    </tr>
  </tbody>
</table>

<figure class="my-6"><img src="/posts/how-to-fix-sd-card-raw-filesystem-write-protected-without-formatting-diagram.svg" alt="RAW and write-protected SD card forensic recovery workflow showing sector imaging and TestDisk recovery" width="1200" height="460" /><figcaption>Safe SD card rescue sequence: never write to a RAW card directly—image all raw sectors onto your PC SSD first, then run TestDisk or PhotoRec against the image copy.</figcaption></figure>

<h2>Step 1: Hardware &amp; Card Reader Sanity Check</h2>
<p>Before running any recovery software, eliminate a flaky adapter or dusty contact:</p>
<ol>
  <li>Click <strong>Cancel</strong> on every Windows <em>"Format disk"</em> prompt.</li>
  <li>If using a microSD-to-SD adapter, check the tiny plastic notch on the left side—or better yet, plug the microSD card directly into a dedicated microSD slot on a USB 3.0 UHS-I/II card reader (adapters fail constantly).</li>
  <li>Gently wipe the gold copper contacts on the card with a lint-free cloth lightly dampened with 99% isopropyl alcohol and let dry for 60 seconds.</li>
  <li>Open <strong>Disk Management</strong> (<kbd>Win</kbd> + <kbd>X</kbd> &gt; <em>Disk Management</em>) and verify the card shows its true physical size (e.g., <code>59.48 GB</code> or <code>119.08 GB</code>), even if the partition says <strong>RAW</strong>.</li>
</ol>

<h2>Step 2: Create a Byte-for-Byte Image Backup First (Crucial Safety Net)</h2>
<p>If the SD card's NAND is actively failing, scanning it repeatedly with three different recovery apps can kill the controller completely before you rescue your photos. Instead, read every sector <strong>once</strong> into a raw <code>.img</code> file on your desktop/laptop SSD, and perform all recovery work on that image file:</p>

<ul>
  <li><strong>On Windows (GUI):</strong> Download <strong>HDD Raw Copy Tool</strong> (portable) or <strong>DMDE</strong>. Select your SD card as Source (double-check exact GB size!) and save to a <code>Raw File (.img)</code> on an SSD with more free space than the card's total size.</li>
  <li><strong>On Linux / macOS / WSL (Best for Bad Sectors—<code>ddrescue</code>):</strong> GNU <code>ddrescue</code> skips failing flash blocks on pass 1 to grab all healthy photos fast, then circles back to retry weak sectors:
    <pre><code># Identify device carefully with lsblk (e.g. /dev/sdb)
sudo ddrescue -d -r3 /dev/sdb sd_rescue.img sd_rescue.log</code></pre>
  </li>
</ul>

<h2>Step 3: Repair the RAW Partition In-Place on the Image Using TestDisk</h2>
<p>If the card only lost its FAT32/exFAT partition table or boot sector (the classic "unplugged without Safely Remove" corruption), free open-source <strong>TestDisk</strong> can often restore your original folders and filenames cleanly:</p>

<ol>
  <li>Download TestDisk (includes both <code>testdisk_win.exe</code> and <code>photorec_win.exe</code>) and extract it.</li>
  <li>Run TestDisk against your saved image file via terminal (safe, zero card wear):
    <pre><code>testdisk_win.exe sd_rescue.img</code></pre>
  </li>
  <li>Select <strong>Proceed</strong> &gt; choose partition table type (usually <strong>Intel/PC</strong> or <strong>None</strong> if superfloppy SD format) &gt; select <strong>Advanced &gt; Boot</strong>.</li>
  <li>If it reports <em>Boot sector: Bad</em> and <em>Backup boot sector: OK</em> (exFAT/FAT32 keeps a duplicate backup boot sector!), choose <strong>Backup BS</strong> to restore it, or use <strong>Analyse &gt; Quick Search</strong>.</li>
  <li>Press <kbd>P</kbd> while highlighting the found partition. If your real folder tree (<code>DCIM</code>, <code>PRIVATE</code>) appears intact, press <kbd>C</kbd> to copy every folder directly onto your PC hard drive immediately!</li>
</ol>

<h2>Step 4: Carve Raw Photos &amp; Videos With PhotoRec (or R-Photo)</h2>
<p>If the exFAT filesystem index is shredded beyond repair and TestDisk's <kbd>P</kbd> file list is empty, switch to signature file carving. Carving scans raw flash blocks for file headers (like <code>FF D8 FF</code> for JPEG, <code>CR3</code>, <code>ARW</code>, <code>NEF</code>, and <code>MP4</code>):</p>

<ol>
  <li>Launch <code>photorec_win.exe sd_rescue.img</code> (or the free Windows GUI tool <strong>R-Photo</strong> / <strong>DMDE Free</strong>, which handles fragmented MP4/MOV camera videos even better than PhotoRec).</li>
  <li>Select the RAW/exFAT partition &gt; choose <strong>[Other]</strong> (for FAT/exFAT/NTFS) &gt; select <strong>Whole</strong> or <strong>Free</strong>.</li>
  <li>Choose a destination folder on your <em>internal PC SSD</em> (never back onto the card) and let carving finish.</li>
  <li><em>Note on Fragmented 4K Video:</em> Drones and Sony/Canon cameras often write high-bitrate MP4/MOV clips alongside audio/telemetry streams, splitting frames across non-contiguous clusters. If PhotoRec outputs unplayable MP4s, try <strong>DMDE</strong> (handles exFAT cluster chains) or <strong>Untrunc</strong> using a healthy sample video shot by the exact same camera. For smartphone storage rescues, also review <a href="/how-to/recover-deleted-photos-android">Android photo recovery strategies</a>.</li>
</ol>

<h2>Step 5: Fixing Write-Protection Once Your Data Is Safe</h2>
<p>Only <strong>after</strong> your recovered photos are verified safe on your PC and backed up should you attempt to clear write-protection on the SD card:</p>

<ol>
  <li>Open an elevated Windows Terminal and launch <code>diskpart</code>:
    <pre><code>diskpart
list disk
select disk &lt;SD_CARD_NUM&gt;
attributes disk
attributes disk clear readonly
exit</code></pre>
  </li>
  <li>Also check Windows Registry write-block policy (sometimes enabled by corporate endpoint security):
    <pre><code>reg query "HKLM\SYSTEM\CurrentControlSet\Control\StorageDevicePolicies" /v WriteProtect</code></pre>
    If <code>WriteProtect</code> exists and equals <code>0x1</code>, set it to <code>0x0</code> as Administrator and replug the reader.
  </li>
  <li><strong>Test With Clean Format:</strong> Run <code>diskpart &gt; clean</code> followed by the official <strong>SD Association Memory Card Formatter</strong> (which aligns erase blocks properly for SD flash).</li>
  <li><strong>The Brutal Truth on Hardware Locks:</strong> If <code>attributes disk clear readonly</code> runs successfully yet <code>Current Read-only State: Yes</code> refuses to change—or formatting fails with <em>"The media is write protected"</em>—the card's internal flash controller has tripped its permanent end-of-life read-only fuse. Be grateful it froze in time for you to copy your photos off, snap the defective card in half so no one reuses it, and replace it with a high-endurance UHS-I/II card.</li>
</ol>

<h2>Step 6: Verify Fake Capacity Cards &amp; Prevent Future RAW Corruption</h2>
<p>Counterfeit SD cards sold online frequently advertise 512 GB or 1 TB while physically containing only 32 GB of cheap flash—meaning the moment your camera writes past gigabyte 32, the controller wraps around and overwrites the exFAT partition table, turning the entire card <strong>RAW</strong> instantly. Whenever you buy a new SD card (or reuse a repaired one):</p>

<ul>
  <li><strong>Run <code>H2testw</code> (Windows) or <code>F3</code> (macOS/Linux):</strong> These free tools fill the empty card with cryptographic test blocks and read them all back, catching fake-capacity cards and early bad-block corruption immediately.</li>
  <li><strong>Format Inside the Camera, Not Windows:</strong> After backing up photos to your PC or NAS, always format SD cards using your camera or drone's built-in <em>Format</em> menu rather than deleting individual folders on Windows—cameras align cluster boundaries to match their exact video-stream buffer sizes.</li>
  <li><strong>Always Use Safely Remove Hardware:</strong> exFAT writes directory metadata lazily into RAM cache on Windows and macOS. Pulling an SD reader out two seconds after copying files finishes is the #1 cause of sudden RAW boot-sector corruption.</li>
</ul>

<h2>Quick Decision Matrix: Which Tool Should You Run First?</h2>
<table>
  <thead>
    <tr>
      <th>Scenario</th>
      <th>Safest First Action</th>
      <th>Tool to Use</th>
      <th>What NOT to Do</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>RAW SD Card with Irreplaceable Photos</strong></td>
      <td>Clone full sector image to SSD</td>
      <td><code>ddrescue</code> / HDD Raw Copy &rarr; TestDisk / PhotoRec</td>
      <td>Do NOT click Format or run <code>chkdsk /f</code></td>
    </tr>
    <tr>
      <td><strong>MicroSD Adapter Won't Copy/Delete Files</strong></td>
      <td>Swap adapter or test dedicated USB microSD slot</td>
      <td>Physical lock check &rarr; <code>diskpart attributes disk clear readonly</code></td>
      <td>Do NOT force-pry plastic lock tabs aggressively</td>
    </tr>
    <tr>
      <td><strong>Write-Protected Even After Diskpart Clear</strong></td>
      <td>Copy all readable files off immediately</td>
      <td>Standard Explorer / <code>robocopy</code> read-only backup</td>
      <td>Do NOT waste hours on shady "SD Unlocker" EXEs</td>
    </tr>
  </tbody>
</table>

<h3>Special Case: Android "Adopted Internal Storage" &amp; Action Camera Chapter Splits</h3>
<ul>
  <li><strong>Android Adoptable Storage Cards:</strong> If you formatted a microSD card as <em>Internal / Adopted Storage</em> on an older Android phone, Windows will always display it as a RAW / unformatted GPT disk with an encrypted <code>android_expand</code> partition—that is not corruption, it is 128-bit AES encryption tied to the phone's <code>/data/misc/vold/expand_*.key</code> file. Do not format or overwrite it; you must either read it inside the original Android phone or extract the <code>.key</code> file (requires root/unlocked bootloader on the original handset) to decrypt it on Linux via <code>dmsetup</code>.</li>
  <li><strong>GoPro, DJI, and Sony <code>.LRV</code> / <code>.MP4</code> Recovery:</strong> If a drone or action camera crashed mid-flight and left an unplayable 3 GB <code>.MP4</code> file alongside a <code>.THM</code> or <code>.LRV</code> proxy, the video frames are intact—only the closing <code>moov</code> atom index at the end of the file was never written. Copy the broken MP4 and a healthy short test clip from the exact same camera settings, then run open-source <strong>Untrunc</strong> to rebuild the missing <code>moov</code> atom cleanly.</li>
</ul>
""",
    },
]

if __name__ == "__main__":
    check_svg_limits(posts)
    with open("scripts/planned_routes_80.json", encoding="utf-8") as fp:
        planned_routes = json.load(fp)
    save_batch(posts, valid_new_routes=planned_routes)
