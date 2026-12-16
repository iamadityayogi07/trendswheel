from batch_common import *

S1 = "tcp-bbr-vs-cubic-congestion-control-bufferbloat-pacing-throughput-explained"
S2 = "ddr5-memory-training-timings-xmp-expo-boot-time-trfc-stability-explained"
S3 = "wi-fi-7-mlo-multi-link-operation-4k-qam-320mhz-preamble-puncturing-explained"
S4 = "intel-thread-director-hybrid-p-core-e-core-scheduling-windows-11-explained"
S5 = "smr-vs-cmr-hdd-shingled-magnetic-recording-hamr-rebuild-nas-explained"

POSTS = [
mk(812, 20, TECH, ADITYA, S1,
"TCP BBR vs CUBIC Explained: Congestion Control, Bufferbloat and Real Throughput",
"TCP BBR vs CUBIC: Congestion Control and Bufferbloat Explained",
"How TCP CUBIC and BBR decide how fast to send, why bufferbloat ruins video calls, and how to enable BBR with fq on Linux, then measure the real difference.",
"tcp bbr vs cubic, tcp congestion control explained, enable bbr linux, bufferbloat, bbr pacing fq qdisc, cubic window growth, bbr v3, latency under load test",
"TCP congestion control decides how fast a connection sends data without overwhelming the network. This explainer compares loss based CUBIC with model based BBR, covering congestion windows, slow start, bufferbloat, pacing, fairness, and why BBR can sustain throughput on lossy long distance links. You will learn how to check and enable BBR on Linux with the fq queue discipline, test latency under load, interpret iperf3 results, decide when CUBIC is better, and combine sender algorithms with router queue management to keep video calls and games responsive during heavy uploads.",
"CUBIC treats packet loss as a sign of congestion, while BBR builds a model of bottleneck bandwidth and round trip time and paces packets to match. The difference matters on lossy, long distance, or deeply buffered paths, where CUBIC can stall or inflate latency. This article explains the mechanics with simple examples, shows Linux commands to enable and verify BBR, outlines measurement methods with iperf3 and ping, and lists the situations where changing algorithms helps, does nothing, or even hurts competing traffic.",
["TCP", "BBR", "CUBIC", "Congestion Control", "Bufferbloat", "Linux Networking"],
"Four-stage diagram of TCP congestion control showing slow start, loss or model based rate control, queueing and measured outcome",
"NETWORK INTERNALS", "TCP BBR vs CUBIC:", "How Speed Is Decided",
"Loss signals, bandwidth models, pacing and queues explain why one path flies",
"with BBR while another behaves better with CUBIC.",
[card("CUBIC","Loss Based","Window grows cubically","Backs off on drops","Linux default"),
 card("BBR","Model Based","Estimates bandwidth","Paces packets","Less loss sensitive"),
 card("Bufferbloat","Queue Delay","Large router buffers","Latency under load","Fix with AQM")],
"How a TCP Sender Chooses Its Rate",
"From slow start to steady state: loss signals versus a bandwidth and RTT model",
[step("1. Slow Start","Window doubles each","round trip at first","Probe Capacity"),
 step("2. Signal","CUBIC watches loss,","BBR measures delivery","Different Inputs"),
 step("3. Control","Cut window on drop or","pace to modeled rate","Set Send Rate"),
 step("4. Queue Effect","Full buffers add delay,","paced flows fill less","Latency Outcome")],
"BBR optimises for the path's capacity, but the router queue still decides your latency.",
f"""<p class="lead"><strong>TCP BBR</strong> and <strong>CUBIC</strong> are congestion control algorithms that decide how fast a sender transmits. CUBIC, the common Linux default, grows its window until it detects packet loss and then backs off. BBR estimates the bottleneck bandwidth and minimum round trip time, then paces packets to match that model, so random loss hurts it far less. This explainer covers congestion windows, bufferbloat, pacing, fairness, how to enable BBR on Linux, how to measure real latency under load, and when switching algorithms makes no difference.</p>

<h2>Why Congestion Control Exists</h2>
<p>A sender does not know the capacity of the path between itself and the receiver. Send too slowly and you waste bandwidth; send too fast and a router queue fills and drops packets, which affects everyone sharing the link. TCP limits unacknowledged data using a <em>congestion window</em>. Throughput is roughly window size divided by round trip time, so long distance connections need large windows. The algorithm that adjusts the window is the congestion control.</p>
<p>Every connection begins with slow start, where the window roughly doubles each round trip until it reaches a threshold or sees trouble. After that, the two algorithms diverge completely. Because the decision is made by the <strong>sender</strong>, changing your own computer only affects the data you upload, not downloads served by someone else.</p>

<h2>How CUBIC Works</h2>
<p>CUBIC sizes its window using a cubic function of the time since the last loss. After a drop it reduces the window, then grows quickly toward the previous maximum, flattens as it approaches it, and finally probes beyond. This shape is stable and scales well on fast long links compared with older Reno. The weakness is that CUBIC interprets loss as congestion. On Wi-Fi, mobile, or noisy long distance links, packets may be lost for reasons unrelated to congestion, and CUBIC slows unnecessarily.</p>
<p>CUBIC also fills buffers. If a router has a very large buffer, CUBIC keeps growing until the buffer overflows. All those queued packets add delay, which is called <strong>bufferbloat</strong>: a download runs fine while your video call stutters.</p>

<h2>How BBR Works</h2>
<p>BBR, developed at Google, builds a model with two measurements: the maximum delivery rate seen recently and the minimum round trip time seen recently. Multiplying them gives the bandwidth delay product, the amount of data that can be in flight without building a queue. BBR paces transmissions at the estimated rate and periodically probes upward for more bandwidth, then drains any queue it created. It also occasionally lowers its in flight data to refresh the minimum round trip time.</p>
<p>Because loss is not the primary signal, BBR can keep high throughput across paths with some random loss. Newer versions of BBR respond more to loss and explicit congestion signals to behave more fairly with other flows. Behaviour differs between versions, so note which one your kernel ships.</p>

<table>
  <thead><tr><th>Property</th><th>CUBIC</th><th>BBR</th></tr></thead>
  <tbody>
    <tr><td>Main signal</td><td>Packet loss</td><td>Delivery rate and RTT</td></tr>
    <tr><td>Random loss tolerance</td><td>Low</td><td>Much higher</td></tr>
    <tr><td>Buffer use</td><td>Tends to fill</td><td>Aims to keep queue small</td></tr>
    <tr><td>Fairness with others</td><td>Well understood</td><td>Depends on version and buffers</td></tr>
    <tr><td>Deployment</td><td>Default on many systems</td><td>Opt-in on Linux</td></tr>
  </tbody>
</table>

{fig(S1, "TCP congestion control flow from slow start to loss or model based rate control and resulting queue latency", "CUBIC reacts to loss while BBR paces to a modelled rate.")}

<h2>Pacing and the Queue Discipline</h2>
<p>Sending a whole window in a burst creates small queue spikes. Pacing spreads packets evenly across the round trip. BBR relies on pacing, which Linux can provide with the <code>fq</code> queue discipline or through internal TCP pacing on recent kernels. Pacing reduces drops at shallow buffered switches and smooths video delivery. The receiver still needs large enough socket buffers to accept a high bandwidth delay product.</p>

<h2>Enable and Verify BBR on Linux</h2>
<p>Check what is available and active:</p>
<pre><code>sysctl net.ipv4.tcp_available_congestion_control
sysctl net.ipv4.tcp_congestion_control
uname -r</code></pre>
<p>Load the module if needed and apply persistent settings:</p>
<pre><code>sudo modprobe tcp_bbr
printf "net.core.default_qdisc=fq\\nnet.ipv4.tcp_congestion_control=bbr\\n" | sudo tee /etc/sysctl.d/99-bbr.conf
sudo sysctl --system
ss -tin | grep -m5 bbr</code></pre>
<p>The <code>ss</code> output shows per connection details such as pacing rate and RTT. If BBR is not listed, your kernel was built without it or your provider uses a restricted container where sysctl settings cannot be changed. To revert, delete the file and set the control back to <code>cubic</code>.</p>

<h2>Measure the Difference Properly</h2>
<p>Do not judge by a single speed test. Use a controlled server you own, and test several times in each direction:</p>
<pre><code># On the server
iperf3 -s
# On the client, upload with each algorithm
iperf3 -c SERVER -t 30 -C cubic
iperf3 -c SERVER -t 30 -C bbr
# In another terminal, watch latency while the upload runs
ping -i 0.5 SERVER</code></pre>
<p>Record average throughput, retransmissions, and ping during load. A good result shows similar or higher throughput with less latency inflation. To generate artificial loss for learning, use <code>tc netem</code> on a test machine only. Our guide on <a href="@how-to:how-to-run-local-speed-test-lan-iperf3">running local iperf3 tests</a> covers the basics, and <a href="@how-to:how-to-diagnose-packet-loss-jitter-fiber-internet">diagnosing packet loss and jitter</a> helps find where loss happens.</p>

<h2>Bufferbloat and Home Routers</h2>
<p>Changing the sender algorithm helps only your uploads. To protect all devices, use router queue management such as <strong>SQM</strong> with CAKE or FQ-CoDel, available in OpenWrt and some consumer firmware. Set the shaper slightly below your real upload and download speeds so the queue forms in your router, which manages it fairly, rather than in the modem. This often improves gaming and calls more than any endpoint tweak. Our article on <a href="@how-to:how-to-fix-slow-wifi-one-device-only-mtu">fixing slow Wi-Fi on one device</a> covers other causes of lag.</p>

<h2>When BBR Helps and When It Does Not</h2>
<p>BBR tends to help on servers sending large files or video across long distances, on lossy mobile or satellite paths, and across the public internet with deep buffers. It changes little on a clean local network where CUBIC already fills the link. With shallow buffers and many competing flows, some BBR versions can be aggressive and cause loss for others. Datacenters often use different algorithms with explicit congestion notification. Test with your own traffic before rolling it out widely.</p>
<div class="callout"><strong>Note:</strong> QUIC, used by HTTP/3, also implements its own congestion control inside the application library, often CUBIC or BBR variants. Kernel TCP settings do not change it.</div>
<p>For how newer transport protocols evolve beyond TCP, see our explainer on <a href="@tech:http3-quic-protocol">HTTP/3 and QUIC</a>. Multipath transports, which combine links, are covered in <a href="@tech:mptcp-multipath-tcp">multipath TCP</a>.</p>

<h2>Common Misconceptions</h2>
<ul>
  <li><strong>BBR makes your internet faster than your plan.</strong> It cannot exceed the bottleneck; it can only use it better.</li>
  <li><strong>Enabling it on a laptop speeds downloads.</strong> Downloads are controlled by the server's sender.</li>
  <li><strong>Loss is always congestion.</strong> Radio noise and faulty cables also drop packets.</li>
  <li><strong>Bigger buffers are better.</strong> Unmanaged large buffers inflate latency.</li>
  <li><strong>One ping tells the story.</strong> Latency under load is what users feel.</li>
</ul>

<h2>Practical Takeaway</h2>
<p>Choose the algorithm by path: keep CUBIC where it performs well, try BBR for long or lossy sending paths, and fix home bufferbloat at the router. Measure before and after with repeatable tests, watch retransmissions as well as speed, and revert if competing flows suffer. Congestion control is one lever among many, and the right answer depends on the network you actually have, not on a benchmark from someone else's server. Write down your results so the next change starts from evidence.</p>

<h2>A Worked Example With Numbers</h2>
<p>Imagine a 100 megabit per second path with a 200 millisecond round trip. The bandwidth delay product is 100,000,000 bits per second multiplied by 0.2 seconds, which is 20 megabits, or about 2.5 megabytes. To fill the pipe, the sender needs roughly that much data unacknowledged at once. If random loss makes CUBIC halve its window repeatedly, it spends long stretches far below that figure, and with a long round trip it takes many seconds to climb back. BBR keeps sending at its measured bandwidth unless the model changes, which is why long, imperfect paths show the biggest gap between the two.</p>
<p>The same numbers explain why TCP window scaling and socket buffer limits matter. If the receive buffer is smaller than 2.5 megabytes, neither algorithm can fill the link. On Linux, <code>net.ipv4.tcp_rmem</code> and <code>tcp_wmem</code> control these limits, and modern defaults are generally adequate for home speeds. Change them only after measuring that the window is the limit.</p>
""",
[("Is BBR always faster than CUBIC?",
  "No. On clean, short paths they perform similarly. BBR often wins on long or lossy paths, and can be less fair in some shallow buffer situations."),
 ("Does enabling BBR speed up my downloads?",
  "Not usually. Congestion control applies to the sender, so your setting mainly affects uploads. Download speed depends on the server's algorithm."),
 ("How do I check which algorithm Linux uses?",
  "Run sysctl net.ipv4.tcp_congestion_control, and see available options with tcp_available_congestion_control."),
 ("What is bufferbloat?",
  "It is excessive queueing delay from oversized buffers, causing lag during heavy transfers. Router queue management such as CAKE or FQ-CoDel fixes it."),
 ("Does Windows support BBR?",
  "Recent Windows versions have been adding BBR support in some builds, but configuration differs from Linux, so check current Microsoft documentation."),
 ("Should servers switch to BBR?",
  "Test it first with realistic traffic. Measure throughput, latency, and retransmissions, then decide based on results.")]),

mk(813, 21, TECH, SIMNAN, S2,
"DDR5 Memory Training Explained: Timings, XMP, EXPO, tRFC and Slow Boot Times",
"DDR5 Memory Training, Timings, XMP and EXPO Boot Delays Explained",
"Why DDR5 PCs boot slowly after RAM changes: memory training, CL and tRFC timings, XMP vs EXPO profiles, stability testing and safe BIOS settings explained.",
"ddr5 memory training slow boot, xmp vs expo, ddr5 cl timing explained, trfc trefi, ddr5 stability test, memory context restore, four dimm ddr5 speed, mcr am5 boot time",
"DDR5 systems can sit on a black screen for a long time after a memory change because the motherboard is training the signals between the controller and modules. This explainer covers training, frequency versus latency, CL, tRCD, tRP, tRFC and tREFI, XMP and EXPO overclocking profiles, gear modes, four DIMM limits, Memory Context Restore, and safe stability testing. You will learn why a profile can fail on your CPU even if the RAM is rated for it, how to reduce boot delay, and when to lower speed instead of adding voltage.",
"Memory training is the process where your board tunes timing and voltage to each DDR5 module so data arrives cleanly. It can take minutes after a new kit, BIOS update, or CMOS reset. This article explains the key timings in plain language, shows how XMP and EXPO profiles work, why four sticks often run slower, what Memory Context Restore does, and how to test stability with proper tools. It also lists safe troubleshooting steps before you assume the hardware is faulty.",
["DDR5", "RAM", "XMP", "EXPO", "BIOS", "PC Hardware"],
"Four-stage DDR5 memory training workflow showing detection, signal tuning, profile application and stability verification",
"PC HARDWARE", "DDR5 Memory Training", "And Timing Explained",
"Why first boots are slow, how XMP and EXPO change timings, and how to keep",
"high-speed memory stable without risky voltage guesses.",
[card("Training","Signal Tuning","Read and write eyes","Voltage references","Repeats after changes"),
 card("Timings","Latency Math","CL, tRCD, tRP","tRFC and tREFI","Real nanoseconds"),
 card("Profiles","XMP & EXPO","Overclock presets","CPU dependent","Test before trust")],
"DDR5 Boot Training and Stability Pipeline",
"From power-on detection to a verified memory profile",
[step("1. Detect","Board reads SPD data","from each module","Know the Kit"),
 step("2. Train","Tune delays and voltage","for every lane","Clean Signals"),
 step("3. Apply","XMP or EXPO sets speed","and tighter timings","Higher Performance"),
 step("4. Verify","Run memory tests for","hours, watch errors","Proven Stable")],
"A rated speed on the box is an overclock claim, not a promise for every CPU and board.",
f"""<p class="lead">A new or changed <strong>DDR5</strong> memory kit can leave a PC on a black screen for a while because the motherboard is performing <strong>memory training</strong>: it tunes timing delays and reference voltages so each module communicates reliably. Speeds above the processor's official rating come from <strong>XMP</strong> or <strong>EXPO</strong> profiles, which are overclocks. This explainer covers training, CL and tRFC timings, latency in nanoseconds, gear modes, four stick limits, Memory Context Restore, stability testing, and what to try before blaming faulty hardware.</p>

<h2>What Memory Training Does</h2>
<p>DDR5 signals run so fast that tiny differences in trace length, temperature, and silicon variation matter. During training the memory controller sends test patterns and adjusts when to sample each data bit, how strongly to drive signals, and what voltage threshold separates a one from a zero. It does this for reads, writes, and commands, across every byte lane. The result is stored so later boots can be faster, but it must be repeated after changes such as new modules, a BIOS update, altered settings, or clearing CMOS.</p>
<p>That is why a freshly built machine can seem dead for several minutes, sometimes restarting more than once. Wait patiently on the first boot, check the board's debug LEDs or codes, and do not repeatedly force power off unless the manual says so.</p>

<h2>Frequency and Latency in Plain Terms</h2>
<p>A module labelled DDR5-6000 transfers data 6000 million times per second, with a clock of 3000 MHz. The CAS latency, or CL, counts clock cycles before data begins to return. To compare kits, convert to time: <em>latency in nanoseconds = CL &times; 2000 &divide; data rate</em>. DDR5-6000 CL30 gives 10 ns, while DDR5-6400 CL36 gives about 11.25 ns. So higher speed is not automatically lower latency, although it brings more bandwidth.</p>
<table>
  <thead><tr><th>Timing</th><th>Meaning</th><th>Effect</th></tr></thead>
  <tbody>
    <tr><td>CL</td><td>Column access delay</td><td>Read latency</td></tr>
    <tr><td>tRCD</td><td>Row to column delay</td><td>Cost of opening a row</td></tr>
    <tr><td>tRP</td><td>Row precharge time</td><td>Switching rows</td></tr>
    <tr><td>tRFC</td><td>Refresh cycle time</td><td>Time memory is busy refreshing</td></tr>
    <tr><td>tREFI</td><td>Refresh interval</td><td>Longer means fewer refreshes, more heat sensitivity</td></tr>
  </tbody>
</table>
<p>DDR5 also splits each module into two 32 bit subchannels and adds on-die error correction, which protects against internal cell errors but is not the same as full ECC. We compare these in <a href="@tech:ecc-ram-vs-on-die-ecc-ddr5">ECC versus on-die ECC</a>.</p>

<h2>XMP and EXPO Profiles</h2>
<p>The base JEDEC settings stored on the module are conservative and widely compatible. Intel's XMP and AMD's EXPO are stored overclock profiles that set higher speed, tighter timings, and more voltage with one click in the BIOS. Kits are tested on certain platforms, yet your CPU memory controller and motherboard may not reach the same speed. Enabling a profile is overclocking, and it can affect warranty terms and stability, so treat it as something to verify.</p>

{fig(S2, "DDR5 boot training and stability pipeline from module detection to signal tuning, profile application and verification", "Detect, train, apply a profile, then verify with testing.")}

<h2>Gear Modes and Controller Ratios</h2>
<p>At high frequencies the memory controller often runs at a fraction of the memory clock, called gear 2 on Intel or a 1:2 ratio elsewhere. That raises bandwidth but adds some latency, so very high rated kits do not always beat a moderate kit running in the lower ratio. Many users find a sweet spot around the platform's recommended speed, which differs by generation. Check your CPU vendor's documentation and board qualified vendor list rather than chasing the highest number.</p>

<h2>Why Four DIMMs Run Slower</h2>
<p>Two modules per channel load the signal lines more heavily, which reduces achievable speed. Many boards officially support a lower data rate with four sticks, and dual rank modules add further load. If you need capacity, prefer two larger modules over four smaller ones when possible. If you already have four, lower the speed, loosen timings, or raise the voltage only within vendor limits.</p>

<h2>Memory Context Restore and Boot Time</h2>
<p>Some platforms offer a setting that reuses previous training results, often called Memory Context Restore on AMD boards, which shortens boot time considerably. It may cause instability on certain BIOS versions, sometimes paired with a Power Down Enable setting to improve it. If you see random crashes after enabling it, disable it and accept the longer boot, or update the BIOS, which frequently improves training speed and compatibility.</p>
<pre><code># Windows: show installed memory speed and configured voltage
Get-CimInstance Win32_PhysicalMemory | Select BankLabel, Capacity, Speed, ConfiguredClockSpeed, ConfiguredVoltage, Manufacturer, PartNumber</code></pre>

<h2>Test Stability Before You Trust It</h2>
<ol>
  <li>Enable the profile and confirm the speed in the BIOS and operating system.</li>
  <li>Run MemTest86 or MemTest86+ for at least four passes.</li>
  <li>Inside the OS, run a stress tool such as TestMem5 with a reputable config or y-cruncher for several hours.</li>
  <li>Watch for Windows event logs, application crashes, and corrupted files over the following week.</li>
  <li>If any error appears, lower speed one step or return to JEDEC.</li>
</ol>
<p>Temperature matters because DDR5 modules run warm, especially in cramped cases. Add airflow if errors appear only after long sessions. Our guide on <a href="@how-to:how-to-upgrade-laptop-ram">upgrading laptop RAM</a> covers matching kits.</p>

<h2>Troubleshooting a Failed Boot</h2>
<div class="callout"><strong>If the screen stays black:</strong> wait several minutes, then power off, clear CMOS using the jumper or button described in your manual, and boot with one module in the recommended slot (often A2). Update the BIOS before retrying XMP or EXPO.</div>
<p>Reseat modules firmly; a partially seated stick is a classic cause. Check that the clips lock at both ends. Do not mix kits of different brands or speeds and expect a profile to work. Random blue screens with stop codes often trace to unstable memory, as discussed in our <a href="@how-to:how-to-fix-windows-11-kernel-security-check-failure">0x139 guide</a>. Laptop modules may use the newer CAMM2 form factor, explained in <a href="@tech:camm2-vs-sodimm">CAMM2 versus SO-DIMM</a>.</p>

<h2>Does Faster RAM Matter for You</h2>
<p>For many office and web tasks, the difference between a sensible mid speed kit and a fast one is hard to notice. Integrated graphics benefit greatly from bandwidth, since they share system memory. Some games and simulations gain from lower latency, especially on CPUs without large caches, while processors with extra stacked cache depend less on memory speed, as described in our explainer on <a href="@tech:amd-3d-v-cache">3D V-Cache</a>. Capacity matters more than speed once you run out, because swapping is dramatically slower than any memory timing. Buy enough first, then optimise.</p>

<h2>Voltage and Heat Safety</h2>
<p>DDR5 modules carry their own power management chip, and profiles raise DRAM and controller related voltages. Stay within the values the vendor provides, avoid copying extreme settings from forum screenshots, and monitor temperatures with a hardware monitoring tool. Elevated temperature can make a marginal setup fail only in summer. If you want a quiet, dependable system, run the rated profile only when it passes testing, and otherwise use a slightly lower speed that is rock solid.</p>

<h2>Reading the SPD and Kit Specifications</h2>
<p>Each module carries a small chip with its supported profiles, called SPD. Utilities such as CPU-Z or HWiNFO show the JEDEC entries and any XMP or EXPO profile, with the voltage each needs. Compare that with what the BIOS actually applied. A mismatch, such as memory still running at the default speed, usually means the profile was never enabled or the board fell back after a failed training attempt. After a failed boot many boards reset to safe values silently, so check the speed again after each BIOS update. Also record your working settings with screenshots, because an update can wipe them and you will want to restore exactly what proved stable.</p>
""",
[("Why does my DDR5 PC take so long to boot the first time?",
  "The motherboard is training the memory, tuning timing and voltages. It can take several minutes after new RAM, a BIOS update, or a CMOS reset. Later boots are usually faster."),
 ("Is XMP or EXPO safe?",
  "They are manufacturer profiles but still overclocking. Most systems run them fine, yet test for errors and return to defaults if unstable."),
 ("What is a good CAS latency for DDR5?",
  "Compare real latency in nanoseconds using CL times 2000 divided by the data rate. Around 10 ns is common for mainstream performance kits."),
 ("Why do four sticks run slower?",
  "Two modules per channel add electrical load and reduce signal margin, so boards often support lower speeds with four DIMMs."),
 ("What is Memory Context Restore?",
  "It reuses previous training data to speed boot. Some setups become unstable with it, so disable it if crashes appear."),
 ("How long should I test memory?",
  "At least several passes of MemTest and a few hours of an OS stress tool. Errors of any kind mean the settings are not stable.")]),

mk(814, 22, TECH, DEEPAK, S3,
"Wi-Fi 7 Explained: MLO, 4K-QAM, 320 MHz Channels and Preamble Puncturing",
"Wi-Fi 7 Explained: MLO, 4K-QAM, 320 MHz and Real-World Speeds",
"What Wi-Fi 7 really adds: Multi-Link Operation, 4096-QAM, 320 MHz channels and puncturing, which devices benefit, and whether upgrading your router is worth it.",
"wifi 7 explained, multi link operation mlo, 802.11be features, 4096 qam, 320 mhz channel 6ghz, preamble puncturing, wifi 7 vs wifi 6e, wifi 7 router worth it india",
"Wi-Fi 7, based on the IEEE 802.11be standard, promises higher speed and lower latency through Multi-Link Operation, wider 320 MHz channels, 4096-QAM, preamble puncturing, and improved multi resource units. This explainer covers what each feature does in plain terms, why the 6 GHz band matters and where it is restricted, which devices can use it, how real speeds compare with marketing numbers, and how to decide if an upgrade makes sense. You will also get a testing method and setup tips to get the best from a new router.",
"Wi-Fi 7 is about using more spectrum at once and using it more reliably. MLO lets a device transmit across multiple bands, 320 MHz channels double the widest width, and denser modulation squeezes more bits per symbol when signal is excellent. Puncturing avoids noisy slices instead of abandoning a wide channel. Real gains depend on client support, regulations, and distance. This guide compares it with Wi-Fi 6 and 6E and explains when an upgrade is worth the money and when it is not.",
["Wi-Fi 7", "802.11be", "MLO", "6 GHz", "Networking", "Routers"],
"Four-stage diagram of Wi-Fi 7 features showing multi-link operation, wider channels, denser modulation and puncturing outcomes",
"WIRELESS TECH", "Wi-Fi 7 Explained:", "What Really Changes",
"Multi-link operation, 320 MHz channels, 4K-QAM and puncturing, plus the",
"real limits of distance, spectrum rules and client support.",
[card("MLO","Multi-Link","Uses several bands","Lower latency","Failover between"),
 card("Wide & Dense","320 MHz, 4K-QAM","Doubles channel width","12 bits per symbol","Needs strong signal"),
 card("Puncturing","Skip Interference","Cuts noisy slices","Keeps wide channel","Better efficiency")],
"How Wi-Fi 7 Moves Data Faster",
"More spectrum, smarter use of noisy channels and multiple links at once",
[step("1. Discover","Client and access point","negotiate capabilities","Know What Works"),
 step("2. Link","MLO sets up paths on","2.4, 5 and 6 GHz","Parallel Options"),
 step("3. Modulate","Wide channel and 4K-QAM","when signal is strong","More Bits Per Second"),
 step("4. Adapt","Puncture interference and","shift traffic between","Steadier Latency")],
"Headline speeds need a short range, clean 6 GHz and a client that supports the features.",
f"""<p class="lead"><strong>Wi-Fi 7</strong>, the IEEE <strong>802.11be</strong> generation, improves speed and latency with <strong>Multi-Link Operation (MLO)</strong>, <strong>320 MHz channels</strong>, <strong>4096-QAM</strong>, and <strong>preamble puncturing</strong>. The headline numbers assume a strong signal, clean 6 GHz spectrum, and a client that supports the features, so everyday results are lower. This explainer covers each technology in plain language, compares it with Wi-Fi 6 and 6E, explains regional spectrum rules, shows how to test your network, and helps you decide whether upgrading your router is worthwhile.</p>

<h2>Wi-Fi 7 Versus Earlier Generations</h2>
<table>
  <thead><tr><th>Feature</th><th>Wi-Fi 6</th><th>Wi-Fi 6E</th><th>Wi-Fi 7</th></tr></thead>
  <tbody>
    <tr><td>Bands</td><td>2.4 and 5 GHz</td><td>adds 6 GHz</td><td>2.4, 5 and 6 GHz</td></tr>
    <tr><td>Max channel width</td><td>160 MHz</td><td>160 MHz</td><td>320 MHz</td></tr>
    <tr><td>Highest modulation</td><td>1024-QAM</td><td>1024-QAM</td><td>4096-QAM</td></tr>
    <tr><td>Multi-link</td><td>No</td><td>No</td><td>Yes</td></tr>
  </tbody>
</table>
<p>Actual support depends on the specific chipset and firmware, and some features are optional. Read the specification sheet of both the router and the client, not just the label on the box.</p>

<h2>Multi-Link Operation</h2>
<p>Older Wi-Fi associates on one band at a time. MLO lets a capable device hold connections across multiple bands or channels and use them together or switch quickly. In the simultaneous modes it can add throughput. In other modes it chooses the clearest link for each packet, which lowers latency and reduces stalls when one band is congested. For calls and games, the steadiness matters more than peak speed. MLO has several operating modes, and support varies, so the same router can behave differently with different phones.</p>

<h2>320 MHz Channels and the 6 GHz Band</h2>
<p>A wider channel carries more data per unit of time, much like adding lanes to a road. 320 MHz channels exist only in the 6 GHz band, which has room where regulators allow it. Availability differs by country: some have opened the full band, others a portion, and others are still deciding. In India, the rules for unlicensed use of 6 GHz have been evolving, so check current regulations and what your router permits in your region before expecting 320 MHz operation. Higher frequencies also penetrate walls less, so 6 GHz works best in the same room.</p>

<h2>4096-QAM: More Bits, Tighter Margin</h2>
<p>Modulation encodes bits into signal states. 4096-QAM carries 12 bits per symbol, compared with 10 for 1024-QAM, a theoretical 20 percent gain. It requires a very clean signal, so it applies mostly at short range with little interference. As you walk away, the link drops to lower modulation automatically. Do not expect this gain through two walls.</p>

{fig(S3, "Wi-Fi 7 data path from capability negotiation to multi-link setup, dense modulation and puncturing", "Negotiate, link, modulate, then adapt around interference.")}

<h2>Preamble Puncturing and Resource Units</h2>
<p>Interference in one part of a wide channel previously forced the whole transmission to use a narrower width. Puncturing lets the access point cut out the affected slice and use the rest, preserving most of the capacity. Wi-Fi 7 also allows a client to receive multiple resource units at once, improving efficiency when many devices share airtime. These features pay off most in crowded apartments where neighbours occupy parts of the spectrum.</p>

<h2>What Real Speeds Look Like</h2>
<p>Marketing adds the theoretical maximum of every band together. A single phone rarely has enough antennas or spatial streams to approach those figures. Most phones use two streams, while the router may advertise many. Real throughput is often a fraction of the label rate after protocol overhead. Your internet plan is also a ceiling: a 300 Mbps broadband connection will not feel faster on Wi-Fi 7, though local transfers to a NAS may.</p>
<pre><code># Measure actual throughput to a wired computer on your LAN
iperf3 -s                 # on the wired server
iperf3 -c 192.168.1.20 -t 20 -P 4   # on the wireless client
# Windows: see link rate and band
netsh wlan show interfaces</code></pre>
<p>Our guide to <a href="@how-to:how-to-run-local-speed-test-lan-iperf3">LAN speed testing with iperf3</a> explains how to interpret results.</p>

<h2>Do Your Devices Support It</h2>
<p>A Wi-Fi 7 router is backward compatible, so older devices work, but they gain only what their own radios support. Check each client: recent flagship phones and new laptop adapters may support it, while budget devices may not. Upgrading one laptop's card is possible on some models, but verify antenna connections and driver support first. Operating system support matters too; MLO needs recent drivers and, on some platforms, a minimum OS version.</p>

<h2>Is an Upgrade Worth It</h2>
<ul>
  <li><strong>Upgrade</strong> if you move large files to a NAS, own multiple Wi-Fi 7 clients, or need low latency in a congested building.</li>
  <li><strong>Wait</strong> if your devices are Wi-Fi 5 or 6, your broadband is modest, or 6 GHz is not yet available where you live.</li>
  <li><strong>Fix placement first</strong> if rooms have weak signal; a mesh or wired access point helps more than a new standard.</li>
</ul>
<p>Our guide to <a href="@how-to:how-to-extend-wifi-range-ethernet-backhaul">extending range with Ethernet backhaul</a> is usually the better first investment.</p>

<h2>Setup Tips After Buying</h2>
<ol>
  <li>Update router firmware and client drivers.</li>
  <li>Use WPA3, which is required for 6 GHz operation.</li>
  <li>Enable MLO in router settings if it is off by default.</li>
  <li>Place the router centrally and in the open, not in a cabinet.</li>
  <li>Use a wired 2.5 or 10 Gb port for the NAS so the wireless link is not limited.</li>
</ol>
<p>Secure the network properly by following our <a href="@tech:wpa3-sae-vs-wpa2-psk">WPA3 versus WPA2 explainer</a>.</p>
<div class="callout"><strong>Reality check:</strong> a single excellent wall can cost more speed than any standard adds. Test where you actually sit before judging a purchase.</div>

<h2>Compatibility Problems to Watch</h2>
<p>Some older clients struggle with mixed security modes or a combined network name across bands. If a smart device refuses to connect, create a separate 2.4 GHz network with WPA2 for IoT. Early firmware may have MLO bugs that cause drops; disabling MLO temporarily is a fair workaround until an update. Keep notes on which settings you changed. If a laptop refuses to join 6 GHz, check the adapter capability, driver version, and country setting in the router, since a wrong region can hide channels altogether.</p>

<h2>Bottom Line</h2>
<p>Wi-Fi 7 is a meaningful step for latency and spectrum use, not a magic speed multiplier. Buy it when your devices and spectrum can use it, and measure results at your desk. Otherwise, a well placed Wi-Fi 6 setup with a wired backbone will serve most homes very well for years.</p>

<h2>Spatial Streams and Antennas Matter</h2>
<p>Speed depends on how many independent streams both ends support. A two stream phone cannot use a router's extra antennas for itself, although the router can use them to serve several devices at once through multi user techniques. When comparing routers, look at the streams per band rather than the single large total printed on the front. A router with strong radios and a good antenna layout often beats a flashier one with a higher label number. Also consider wired ports: a single 1 Gbps port will cap a wireless link that could otherwise exceed it, so choose 2.5 Gbps or faster where your modem and switch allow it.</p>
""",
[("What is MLO in Wi-Fi 7?",
  "Multi-Link Operation lets a device use multiple bands or channels together or switch quickly between them, improving throughput and latency."),
 ("Do I need 6 GHz for Wi-Fi 7?",
  "No, but 320 MHz channels require 6 GHz. Other features work on 2.4 and 5 GHz, though benefits are smaller."),
 ("Will Wi-Fi 7 make my broadband faster?",
  "Only up to your plan's speed. It mainly helps local transfers, congestion, and latency."),
 ("Are older devices compatible?",
  "Yes, Wi-Fi 7 routers work with older clients, which connect using the standard they support."),
 ("What is preamble puncturing?",
  "It lets the access point exclude a noisy slice of a wide channel while still using the rest, which improves efficiency in crowded areas."),
 ("Is 4096-QAM important?",
  "It adds about 20 percent at very strong signal levels only. It has little effect farther from the router.")]),

mk(815, 23, TECH, ADITYA, S4,
"Intel Thread Director Explained: How Windows Schedules P-Cores and E-Cores",
"Intel Thread Director: How Windows 11 Uses P-Cores and E-Cores",
"How hybrid CPUs work: Thread Director hints, Windows 11 scheduling, background tasks on E-cores, EcoQoS, affinity pitfalls and how to see core use yourself.",
"intel thread director explained, p cores vs e cores, windows 11 scheduler hybrid cpu, ecoqos efficiency mode, processor affinity games, core parking, task manager cpu graphs hybrid, performance per watt",
"Modern hybrid processors combine fast performance cores with compact efficiency cores, and the operating system must decide where each thread runs. This explainer covers Intel Thread Director hardware feedback, how Windows 11 weighs priority, foreground status, and power mode, what EcoQoS and Efficiency mode do, why some games or tools misbehave, and when manual affinity helps or hurts. You will learn how to observe core usage with Task Manager and PowerShell, choose power settings, update firmware, and troubleshoot stutter without disabling cores blindly.",
"Hybrid CPUs do not treat all cores the same, so scheduling matters. Performance cores handle latency sensitive work, efficiency cores handle background and parallel tasks, and Thread Director supplies real time hints about what each thread is doing. Windows 11 combines those hints with priority and power mode. This article explains the pieces, shows how to check behaviour, describes why affinity tweaks often backfire, and offers practical steps for stutter, slow background jobs, and battery life on laptops with hybrid chips.",
["Intel", "Thread Director", "Windows 11", "CPU Scheduling", "P-Cores", "E-Cores"],
"Four-stage diagram of hybrid CPU scheduling from thread classification to Windows core placement and power outcome",
"CPU ARCHITECTURE", "Thread Director:", "Scheduling Hybrid CPUs",
"How hardware hints and Windows 11 decide whether a thread runs on a fast or",
"an efficient core, and how to observe or tune the result.",
[card("P-Cores","Fast Threads","Games and UI","High single speed","Hyper-Threading varies"),
 card("E-Cores","Efficient Work","Background tasks","Parallel loads","Saves power"),
 card("Director","Hardware Hints","Watches instructions","Ranks core suitability","Feeds the OS")],
"Hybrid CPU Thread Placement Pipeline",
"Hardware observes threads, Windows decides placement using priority and power mode",
[step("1. Run","Threads execute and","hardware samples them","Behaviour Seen"),
 step("2. Hint","Director ranks cores for","each thread type","Guidance Sent"),
 step("3. Schedule","Windows adds priority and","power plan choices","Core Chosen"),
 step("4. Adapt","Threads migrate as load","and mode change","Balanced Result")],
"The hardware advises, the operating system decides, and apps can express intent.",
f"""<p class="lead"><strong>Intel Thread Director</strong> is hardware feedback built into hybrid processors that tells the operating system which threads benefit most from <strong>performance cores (P-cores)</strong> and which can run well on <strong>efficiency cores (E-cores)</strong>. <strong>Windows 11</strong> combines those hints with thread priority, foreground status, and power mode to place work. This explainer describes the mechanism, EcoQoS and Efficiency mode, why manual affinity often backfires, how to watch core behaviour, and what to check if games stutter or background jobs seem slow.</p>

<h2>Why Hybrid Designs Exist</h2>
<p>A large high performance core delivers quick single thread speed but uses more silicon area and power. A small efficiency core does less work per clock but much more per watt and per square millimetre. Mixing them lets a chip handle a responsive foreground app and a pile of background tasks at once. The same idea has long existed on phones. The hard part is deciding which thread goes where, because the wrong choice can make a game hitch or waste battery.</p>

<h2>What Thread Director Provides</h2>
<p>While threads execute, the processor monitors instruction mix and behaviour and writes feedback that the operating system can read. It includes how much each thread would gain from a P-core versus an E-core, and how those relative capabilities change with power and temperature limits. It does not itself move threads. The scheduler uses the data along with its own policy. Operating systems need support for this interface, which Windows 11 includes and Linux has progressively added.</p>

<h2>How Windows 11 Decides</h2>
<ul>
  <li><strong>Priority and foreground status:</strong> interactive work tends to receive P-cores first.</li>
  <li><strong>Quality of Service:</strong> applications can declare threads as background or efficiency oriented.</li>
  <li><strong>Power mode:</strong> Best power efficiency favours E-cores and lower clocks; Best performance relaxes that.</li>
  <li><strong>Current load:</strong> when P-cores are busy, other threads spill to E-cores.</li>
  <li><strong>Core parking:</strong> idle cores sleep to save power.</li>
</ul>
<table>
  <thead><tr><th>Workload</th><th>Typical placement</th></tr></thead>
  <tbody>
    <tr><td>Game main thread</td><td>P-core</td></tr>
    <tr><td>Video export with many threads</td><td>All cores</td></tr>
    <tr><td>Indexing and updates</td><td>E-cores</td></tr>
    <tr><td>Background browser tab</td><td>Often E-cores</td></tr>
    <tr><td>Antivirus scan</td><td>E-cores unless urgent</td></tr>
  </tbody>
</table>

{fig(S4, "Hybrid CPU thread placement from hardware sampling to Director hints and Windows scheduling decisions", "Hardware hints guide, Windows decides, and placement adapts over time.")}

<h2>EcoQoS and Efficiency Mode</h2>
<p>EcoQoS is a scheduling hint that asks Windows to run work in an energy efficient manner, typically on E-cores at lower frequency. In Task Manager you can right-click some processes and choose <strong>Efficiency mode</strong>, which lowers priority and applies this hint. It is useful for a noisy background sync or a long download, not for something you need quickly. Some applications opt in themselves, which explains why a process can show a leaf icon.</p>

<h2>See It for Yourself</h2>
<p>Open Task Manager, go to <strong>Performance &rarr; CPU</strong>, right-click the graph, and choose <strong>Change graph to &rarr; Logical processors</strong>. Start a game and then a compression job, and watch which graphs light up. For more detail:</p>
<pre><code># Show core and logical processor counts
Get-CimInstance Win32_Processor | Select Name, NumberOfCores, NumberOfLogicalProcessors
# Current power plan
powercfg /getactivescheme
# Processor time per core
Get-Counter '\\Processor(*)\\% Processor Time' -SampleInterval 2 -MaxSamples 3</code></pre>
<p>Resource Monitor and tools from our list of <a href="@apps:best-hardware-temperature-fan-control-apps">hardware temperature and fan apps</a> can show per core clock and thermal data.</p>

<h2>Why Affinity Tweaks Often Backfire</h2>
<p>Setting processor affinity pins an application to chosen cores. It can help an old program that misbehaves on E-cores, but it also removes the scheduler's flexibility, may force threads to queue on fewer cores, and resets when the process restarts. Some anti-cheat or licensing systems dislike it too. Prefer updates to the application, game, BIOS, and Windows. If you try affinity, change one application, measure frame times, and revert if no improvement.</p>

<h2>Troubleshooting Stutter and Slowness</h2>
<ol>
  <li>Update Windows, chipset drivers, and BIOS, since scheduler and microcode fixes arrive regularly.</li>
  <li>Set Windows power mode to <strong>Balanced</strong> or <strong>Best performance</strong> while gaming.</li>
  <li>Check temperatures; throttling can push work onto slower cores.</li>
  <li>Close overlay and RGB utilities that wake cores constantly.</li>
  <li>Disable Efficiency mode on the affected app if set.</li>
  <li>Only as a test, disable E-cores in BIOS to see whether behaviour changes, then re-enable them.</li>
</ol>
<p>Laptops that drain quickly while asleep may have different causes; see <a href="@how-to:how-to-stop-windows-11-sleep-battery-drain-modern-stand">Modern Standby battery drain</a>. Excessive fan noise is covered in <a href="@how-to:how-to-reduce-laptop-fan-noise-undervolt">reducing laptop fan noise</a>.</p>

<h2>Virtual Machines, Compilers and Heavy Parallel Jobs</h2>
<p>Workloads that split into many equal threads can be held back by the slowest one, so tools that assume identical cores may scale unevenly. Recent compilers, renderers, and virtualization software handle this better with work stealing, where idle cores take more tasks. In virtual machines, the host decides where virtual processors run, and guests may not see the difference. If a build or export is important, compare timings with different thread counts instead of assuming maximum is fastest. Watch the thermals during long runs, since sustained power limits matter more than peak specifications.</p>

<h2>Linux and Other Platforms</h2>
<p>Linux uses capacity aware scheduling and has been integrating hardware feedback, so results depend on kernel version. Distribution power profiles influence placement. You can inspect core types in <code>lscpu --all --extended</code> and watch per core load with <code>htop</code>. For a deeper look at kernel scheduling, see our <a href="@tech:linux-eevdf-vs-cfs">EEVDF versus CFS explainer</a>.</p>
<div class="callout"><strong>Practical advice:</strong> measure before you modify. A frame time graph or a repeatable export timing tells you more than a forum recommendation.</div>

<h2>What to Look For When Buying</h2>
<p>Core counts alone mislead. A chip with more E-cores can excel at multitasking and heavy parallel work yet match a smaller chip in a lightly threaded game. Check reviews that test your actual applications, laptop cooling, and sustained power limits, since a thin chassis can throttle a powerful processor. For everyday use, a mid range hybrid chip with good cooling and enough memory usually feels faster than a top chip in a cramped body.</p>

<h2>Key Takeaways</h2>
<p>Hybrid scheduling is a cooperation between hardware hints, operating system policy, and application intent. Keep software current, let the scheduler work, and use Efficiency mode for tasks that can wait. Intervene with affinity or BIOS changes only after measurement shows a real problem, and undo anything that does not help.</p>

<h2>How Hyper-Threading and SMT Interact</h2>
<p>On some hybrid chips the performance cores run two hardware threads each, while efficiency cores run one; newer designs have changed this arrangement, so check your exact model. The scheduler usually prefers filling separate physical cores before doubling up on one, because two threads sharing a core compete for its execution units. That is why a heavily loaded machine can show lower per thread speed even with free logical processors. For latency sensitive work, a physical core to itself is what you want, and Windows tries to provide it when demand allows.</p>
""",
[("What is Intel Thread Director?",
  "It is hardware that monitors running threads and gives the operating system guidance on which core type suits each one. The scheduler makes the final decision."),
 ("Do I need Windows 11 for hybrid CPUs?",
  "Windows 10 works, but Windows 11 has better support for Thread Director hints and hybrid scheduling."),
 ("Should I disable E-cores for gaming?",
  "Usually no. Test only if you have a specific problem, measure the difference, and re-enable if there is no clear benefit."),
 ("What does Efficiency mode do?",
  "It lowers process priority and asks Windows to run it in an energy efficient way, typically on E-cores, which suits background tasks."),
 ("Why is a background task slow on my laptop?",
  "It may be assigned to E-cores due to power mode or Efficiency mode. Check the power setting and remove Efficiency mode if the task is urgent."),
 ("Can I pin games to P-cores with affinity?",
  "You can, but it may reduce flexibility or conflict with anti-cheat. Measure frame times and revert if it does not help.")]),

mk(816, 24, TECH, SIMNAN, S5,
"SMR vs CMR Hard Drives Explained: Shingled Recording, HAMR and NAS Rebuild Risk",
"SMR vs CMR HDD: Shingled Recording, HAMR and NAS Rebuild Risks",
"SMR, CMR and HAMR hard drives explained: why shingled disks stall on writes, how to identify them, NAS and RAID rebuild risks and which drive to buy for backups.",
"smr vs cmr hdd, shingled magnetic recording explained, identify smr drive, nas raid rebuild smr, hamr hard drive, drive managed smr, host managed smr, best hdd for nas backup",
"Hard drives store data with different recording methods that change how they behave. This explainer compares conventional magnetic recording (CMR), shingled magnetic recording (SMR), and heat assisted recording (HAMR), shows why some SMR drives slow dramatically during sustained writes or RAID rebuilds, how to identify the technology before buying, and which workloads each suits. You will get commands to check drive details, a buying checklist for NAS and backup use, and steps to migrate safely if you discover shingled drives already sitting in an array.",
"Shingled drives overlap tracks to fit more data, which is fine for archives but can stall on heavy random or sustained writes because the drive must rewrite neighbouring zones. CMR drives avoid that overlap and behave predictably, while HAMR uses a laser to raise density further. This guide explains the mechanics, identifies the warning signs, shows how to check model numbers, and helps you pick drives for NAS, RAID, or cold storage without nasty surprises during a rebuild.",
["SMR", "CMR", "HAMR", "Hard Drives", "NAS", "Storage"],
"Four-stage diagram comparing hard drive recording methods, write caching, zone rewrite and rebuild behaviour",
"STORAGE TECH", "SMR vs CMR Drives:", "Why Writes Can Stall",
"Overlapping tracks save space but force zone rewrites, which matters for RAID",
"rebuilds, NAS workloads and choosing a backup disk.",
[card("CMR","Separate Tracks","Predictable writes","Best for NAS","Random IO friendly"),
 card("SMR","Overlapping Tracks","Higher density","Cache then rewrite","Fine for archive"),
 card("HAMR","Laser Assisted","Heats tiny spot","Higher capacity","Newer drives")],
"Why Shingled Drives Slow Down Under Load",
"Writes land in cache, then the drive rewrites whole zones in the background",
[step("1. Write","Data arrives from the","computer or array","Incoming Load"),
 step("2. Cache","Drive buffers it in a","conventional area","Fast Briefly"),
 step("3. Rewrite","Zones are merged and","shingled tracks rebuilt","Background Work"),
 step("4. Stall","Cache fills under long","writes, speed drops","Rebuild Risk")],
"SMR can be fine for archives, but it is a poor surprise inside a RAID array.",
f"""<p class="lead"><strong>CMR</strong> (conventional magnetic recording) hard drives write separate tracks, so writes are predictable. <strong>SMR</strong> (shingled magnetic recording) drives overlap tracks like roof shingles to increase capacity, then must rewrite neighbouring data in zones, which can make sustained or random writes crawl. <strong>HAMR</strong> uses heat from a laser to pack data even more densely. This explainer shows how each works, why SMR hurts NAS rebuilds, how to identify a drive before buying, and what to do if you already own shingled disks.</p>

<h2>How Magnetic Recording Works</h2>
<p>A spinning platter is coated with a magnetic film. A write head flips tiny regions, and a much narrower read head senses them. The write head is wider than the read head, so manufacturers have to decide how close tracks can be. In CMR, each track has its own space. In SMR, the next track partly overwrites the edge of the previous one, leaving a narrower strip that the read head can still read. Density rises, but you cannot rewrite one track without disturbing those that overlap it.</p>

<h2>Why SMR Writes Can Stall</h2>
<p>SMR drives group tracks into zones or bands. To change data inside a zone, the drive must read the zone, modify it, and write it back. To hide this, drive managed SMR keeps a conventional cache region. Small or bursty writes land there quickly, and the drive reorganises in idle time. During a long copy, a database workload, or a RAID rebuild, the cache fills and the drive is forced to rewrite while still accepting data. Throughput can fall sharply and latency spikes into seconds, which some controllers interpret as a failed drive.</p>
<table>
  <thead><tr><th>Type</th><th>How managed</th><th>Typical use</th></tr></thead>
  <tbody>
    <tr><td>Drive managed SMR</td><td>Firmware hides zones</td><td>Desktop archive, external disks</td></tr>
    <tr><td>Host managed SMR</td><td>Software writes zones in order</td><td>Data centres</td></tr>
    <tr><td>Host aware SMR</td><td>Mixed behaviour</td><td>Specialised systems</td></tr>
    <tr><td>CMR</td><td>Plain random access</td><td>NAS, desktops, databases</td></tr>
  </tbody>
</table>

{fig(S5, "Shingled drive write path from incoming data to cache, zone rewrite and slowdown under sustained load", "Data is cached first, then zones are rewritten, which can stall long writes.")}

<h2>The RAID and NAS Problem</h2>
<p>A rebuild reads every block from surviving drives and writes the whole replacement. An SMR replacement receives a continuous stream and may slow to a fraction of normal speed, extending the rebuild from hours to days. The longer the array runs degraded, the greater the chance another drive fails. ZFS resilvering with drive managed SMR has been especially problematic. Some vendors once shipped SMR in NAS oriented lines without clear labelling, which led to public criticism and better disclosure, so do not assume a NAS label guarantees CMR: check the model number.</p>
<p>For how parity schemes compare, see our explainer on <a href="@tech:erasure-coding-reed-solomon-vs-raid5">erasure coding and RAID-Z</a>.</p>

<h2>How to Identify a Drive</h2>
<ul>
  <li>Search the exact model number on the manufacturer's datasheet, where recording technology is often listed.</li>
  <li>Check community maintained lists, but confirm with the vendor where possible.</li>
  <li>Be cautious with very cheap high capacity external drives, which frequently contain SMR disks.</li>
  <li>TRIM support on a hard disk is a strong hint of SMR, since shingled drives use it to manage zones.</li>
</ul>
<pre><code># Linux: model and rotation
lsblk -d -o NAME,MODEL,ROTA,SIZE
sudo smartctl -i /dev/sda
# Check whether the drive reports TRIM support
sudo hdparm -I /dev/sda | grep -i trim
# Windows PowerShell
Get-PhysicalDisk | Select FriendlyName, MediaType, Size, HealthStatus</code></pre>

<h2>What About HAMR</h2>
<p>As grains shrink, they become unstable at room temperature. HAMR uses a more stable material and heats a tiny spot with a laser at the moment of writing, so it can be flipped and then stays stable as it cools. It raises capacity without shingling. Drives using it are typically aimed at large scale storage first. A related approach, microwave assisted recording (MAMR), uses an energy assist from a different source. For buyers, what matters is the recording layout: a HAMR drive can also be CMR or SMR.</p>

<h2>Which Drive Should You Buy</h2>
<table>
  <thead><tr><th>Use</th><th>Recommendation</th></tr></thead>
  <tbody>
    <tr><td>NAS or RAID</td><td>CMR, NAS rated</td></tr>
    <tr><td>Video editing scratch</td><td>SSD, or CMR</td></tr>
    <tr><td>Infrequent cold backup</td><td>SMR acceptable if writes are sequential</td></tr>
    <tr><td>Operating system</td><td>SSD</td></tr>
  </tbody>
</table>
<p>Our guide to <a href="@how-to:how-to-follow-3-2-1-encrypted-backup-strategy-for-family">3-2-1 backups</a> explains how a slow but large disk can still fit a plan. SSD buyers should read about <a href="@tech:nvme-qlc-vs-tlc-nand-flash">QLC versus TLC flash</a>, which has its own cache cliff.</p>

<h2>If You Already Have SMR in an Array</h2>
<ol>
  <li>Back up the data first and verify it.</li>
  <li>Plan a staged replacement with CMR drives of equal or larger size.</li>
  <li>Replace one disk at a time, waiting for each resilver to finish and checking health.</li>
  <li>Schedule rebuilds when the system is idle and temperatures are low.</li>
  <li>Reuse SMR drives as cold backup targets for large sequential copies.</li>
</ol>
<div class="callout"><strong>Warning:</strong> RAID is not a backup. A controller fault, ransomware, or a mistaken delete affects every disk at once.</div>

<h2>Monitoring Drive Health</h2>
<p>Run scheduled SMART tests and watch reallocated and pending sectors, interface CRC errors, and temperature. A rising pending count is a warning to copy data now. Schedule periodic scrubs on ZFS or Btrfs to detect silent corruption, described in our comparison of <a href="@tech:apfs-vs-ntfs-vs-ext4-vs-btrfs">copy on write filesystems</a>. Set alerts so a failing disk notifies you instead of being discovered during a restore. Keep a spare if downtime is expensive.</p>
<pre><code>sudo smartctl -t long /dev/sda
sudo smartctl -a /dev/sda | grep -E "Reallocated|Pending|Temperature|CRC"</code></pre>

<h2>Performance Habits for Shingled Disks</h2>
<p>If you must use SMR, write large files in one pass rather than many tiny updates, leave some free space, and allow idle time after big copies so the drive can tidy its cache. Avoid running virtual machines or databases on it. Copying a photo archive once and reading it later is a good fit. Continuous surveillance recording or torrent seeding with many small writes is not. Set expectations accordingly and the technology is perfectly serviceable.</p>

<h2>Reading Spec Sheets Without Being Misled</h2>
<p>Look beyond capacity and price. Check the recording method, rotation speed, workload rating in terabytes per year, warranty length, and whether the drive supports time limited error recovery, which helps arrays by preventing a drive from retrying a bad sector for so long that the controller drops it. Desktop drives often lack this. Two disks with identical capacity can behave very differently in a NAS, so spend a little more on the model designed for the job. A drive that is cheap per terabyte can become expensive once a slow rebuild or a lost array is counted.</p>

<h2>Bottom Line</h2>
<p>CMR is the safe default whenever writes matter, SMR is a sensible cost saving for cold data, and HAMR is simply a density technology that will steadily raise capacities. Read the model datasheet, back up independently of your array, and monitor health. Those habits matter more than any single acronym on the box. Finally, label each disk with its model, purchase date, and role, so that when one fails you know at once which unit to pull and whether it is still under warranty.</p>
""",
[("How can I tell if my drive is SMR or CMR?",
  "Look up the exact model in the vendor datasheet. TRIM support on a hard disk is a clue for SMR, but confirm with official information."),
 ("Is SMR bad?",
  "Not for archive use with sequential writes. It is poor for NAS rebuilds, random writes, and busy workloads."),
 ("Can I mix SMR and CMR in a RAID array?",
  "It is not advisable. The SMR drive can slow the whole array, especially during rebuilds or heavy writes."),
 ("What is HAMR?",
  "Heat assisted magnetic recording uses a laser to briefly heat the platter so higher density media can be written."),
 ("Why did my copy speed suddenly drop?",
  "On SMR drives the cache may have filled. On other drives, check for errors, heat, or a fragmented or nearly full disk."),
 ("Is RAID enough to protect my data?",
  "No. Keep a separate backup, ideally offline or off site, because RAID only covers drive failure.")]),
]

ADD_LEAD = {
 812: " It is aimed at developers, administrators, and curious users who want evidence rather than folklore.",
 813: " It is written for builders and upgraders who want speed without random crashes or lost evenings.",
 814: " It is written for home users comparing routers, and it separates useful features from marketing numbers.",
 815: " It is written for gamers, developers, and laptop owners who want to understand what they see in Task Manager before changing anything.",
 816: " It is written for home NAS owners, backup planners, and anyone about to buy a large disk without being surprised.",
}
ADD_DESC = {812: " Examples use standard Linux tools you already have.", 815: " It also covers safe checks to run before changing BIOS settings.",
 814: " No specialist equipment is needed to check your own setup.", 816: " The advice applies to home NAS boxes, desktop arrays, and external backup disks."}
ADD_EXC = {812: " The commands are safe to try on a test machine first, and each change can be reverted quickly.",
 813: " It helps you decide between chasing speed and keeping a quiet, reliable computer that boots every time.",
 814: " It also explains how to measure your own network before spending money on a new router or mesh kit.",
 815: " It helps you understand what you see in monitoring tools before changing any setting on a healthy machine.",
 816: " It also covers safe migration if shingled disks are already sitting inside a working array at home or office."}
ADD_MD = {816: "SMR, CMR and HAMR hard drives explained: why shingled disks stall on writes, how to identify them, NAS rebuild risks and which drive to buy for backups."}

E = {}
E[812] = """
<h2>Explicit Congestion Notification and Modern Queues</h2>
<p>Loss and delay are not the only ways a network can signal trouble. <strong>Explicit Congestion Notification (ECN)</strong> lets a router mark packets instead of dropping them, so the sender learns about a filling queue before data is lost. It requires support along the path, and on many consumer links it is absent or ignored. Data center variants and newer proposals use fine grained marking to keep queues tiny. For home users the practical point is that queue management in the router, which may mark or drop early, often delivers most of the benefit without changing anything on the endpoints.</p>
<h2>How Fairness Plays Out in a Shared Link</h2>
<p>Imagine one household member uploading a large video while another joins a meeting. With an unmanaged deep buffer, the upload fills the queue and the meeting stutters regardless of the algorithm. If the uploader uses BBR, the queue may stay shorter, but a second CUBIC upload can still fill it. A router with fair queueing gives each flow its own share, so the meeting stays responsive even while both uploads run. That is why experts recommend fixing the bottleneck device first. Endpoint algorithms can reduce self inflicted delay, but they cannot police other people's traffic on the same line.</p>
<h2>Testing Checklist</h2>
<ol>
  <li>Record baseline ping to a stable host with no transfers running.</li>
  <li>Upload a large file for thirty seconds and record the ping again.</li>
  <li>Switch algorithm or enable queue management, changing one thing only.</li>
  <li>Repeat the same test at the same time of day, at least three times.</li>
  <li>Compare median throughput, retransmissions, and worst latency.</li>
</ol>
<p>Treat a single run with suspicion, because internet paths change minute to minute. If differences are smaller than the variation between runs, the change probably did nothing. Keep the configuration simple and document it so you can undo it after a kernel upgrade changes default behaviour.</p>
<h2>Cloud Servers and Containers</h2>
<p>On a virtual server, check whether your provider's kernel includes BBR and whether containers can change network settings. Many containers share the host kernel, so sysctl values inside them may be read only. Apply the setting on the host where possible. If a service sits behind a proxy or CDN, the algorithm that matters for end users is the one on the edge server, not on your origin, so measure from real client locations before drawing conclusions about your users' experience.</p>
"""
E[813] = """
<h2>Buying Memory That Will Actually Work</h2>
<p>Start with the motherboard's qualified vendor list and the processor's official memory support. A kit listed there has been tested in that combination, although it is not a guarantee. Buy capacity as a matched kit rather than adding sticks bought months apart, because chips can differ even with the same model number. Check the height of heat spreaders against your CPU cooler. For laptops, confirm the maximum supported capacity and whether memory is soldered, since many thin models cannot be upgraded at all.</p>
<h2>BIOS Updates and Their Effect on Training</h2>
<p>Vendors frequently improve memory compatibility in firmware. An update can reduce boot time, raise achievable speed, or fix instability, especially during the first year of a new platform. Read the release notes and update when you have a reason. Before updating, save your BIOS settings profile if the board supports it and remember that an update usually resets custom values and triggers a fresh training cycle. Suspend BitLocker first, as a firmware change can trigger recovery prompts on encrypted systems.</p>
<h2>Symptoms That Point to Memory</h2>
<table>
  <thead><tr><th>Symptom</th><th>Possible memory link</th></tr></thead>
  <tbody>
    <tr><td>Random blue screens</td><td>Unstable timings or bad module</td></tr>
    <tr><td>Files fail checksum</td><td>Bit errors during writes</td></tr>
    <tr><td>Games crash to desktop</td><td>Marginal profile under load</td></tr>
    <tr><td>Boot loops after change</td><td>Training failure</td></tr>
  </tbody>
</table>
<p>None of these is proof, since drivers, storage, and power supplies can produce similar behaviour. Change one variable at a time, returning to default settings first. If defaults are stable and the profile is not, you have found the cause, and a slightly lower speed is a sensible permanent compromise.</p>
<h2>Keeping Perspective</h2>
<p>Memory tuning is enjoyable for enthusiasts, but the gains above a sensible profile are usually small compared with the time spent. If your computer is used for work, stability is worth far more than a few percent. Settle on a configuration that passes testing, write it down, and stop adjusting. Revisit only after a major platform change or when a new workload, such as large local models or heavy video editing, makes memory the clear bottleneck.</p>
"""
E[814] = """
<h2>Mesh Systems and Wired Backhaul</h2>
<p>Wi-Fi 7 mesh kits use the new features between nodes, sometimes dedicating links for backhaul. That helps, but a cable between nodes remains more reliable than any wireless hop, especially through thick walls. If your home has Ethernet or coax adapters, connect the nodes that way and reserve wireless capacity for your devices. Placement still matters: a node put inside the dead zone itself cannot relay what it cannot receive. Position nodes halfway toward weak areas, not at the far end.</p>
<h2>Power, Heat and Cost</h2>
<p>High end routers with many radios draw more power and run warmer. Keep vents clear and avoid sealed cabinets. Price varies widely, and early models often carry a premium that shrinks within a year or two. If you only need reliable coverage for streaming and calls, a mid range router plus sensible placement may outperform an expensive one placed badly. Consider how long the vendor promises security updates, because an unpatched router is a larger risk than a slower one.</p>
<h2>Testing Before and After</h2>
<ul>
  <li>Measure speed and latency in the three places you use most, with the old router.</li>
  <li>Record the link rate shown by your device and the number of dropped calls in a week.</li>
  <li>Install the new router with the same network name and place it in the same spot.</li>
  <li>Repeat the measurements at similar times of day.</li>
  <li>Keep the receipt and return window in mind if results barely change.</li>
</ul>
<p>Honest comparison prevents the common disappointment of paying for theoretical speed that your walls and broadband plan never allow. If the improvement is small, relocate the router or add a wired access point before blaming the standard.</p>
<h2>Security Settings Worth Changing</h2>
<p>Enable WPA3 where all devices support it, or transition mode where they do not. Turn off WPS, change the default admin password, disable remote management, and update firmware automatically if the vendor offers it. Put smart home devices on a separate network so that a weak gadget cannot reach your laptop. These steps cost nothing and protect you regardless of which Wi-Fi generation you run.</p>
<h2>Where the Latency Gains Show Up</h2>
<p>Latency matters more than peak speed for games, calls, and remote desktop. In a busy apartment the biggest delays come from waiting for a clear moment to transmit. By offering more than one link and more usable spectrum, Wi-Fi 7 gives a device more chances to send promptly. You may notice fewer hitches even when a speed test looks unchanged. Measure with a continuous ping while someone else streams to see the difference.</p>
"""
E[815] = """
<h2>Power Limits, Thermals and Sustained Performance</h2>
<p>Laptop processors run under short and long term power limits. A burst of speed lasts seconds, then the chip settles to what the cooler can sustain. In that steady state, many threads on efficiency cores can deliver strong throughput per watt, while a few performance cores keep the interface responsive. If an export slows after a minute, check temperature and power readings before assuming scheduling is wrong. Cleaning dust from fans and raising the back of the laptop for airflow can restore more performance than any software tweak.</p>
<h2>Gaming Specific Notes</h2>
<p>Games typically have one or two heavy threads and several lighter ones. Updates from developers often improve how they behave on hybrid chips, so patch the game and graphics driver first. Overlays, capture software, and browser tabs competing in the background can steal performance cores at unlucky moments. Close what you do not need and set Windows Game Mode on. If stutter persists, record frame times with a capture tool and compare before and after each change, which is far more honest than average frame rate.</p>
<h2>Battery Life Settings That Matter</h2>
<table>
  <thead><tr><th>Setting</th><th>Effect</th></tr></thead>
  <tbody>
    <tr><td>Best power efficiency mode</td><td>Lower clocks, more E-core use</td></tr>
    <tr><td>Balanced mode</td><td>Good default for most days</td></tr>
    <tr><td>Refresh rate reduction</td><td>Saves display power</td></tr>
    <tr><td>Startup app cleanup</td><td>Fewer background wake ups</td></tr>
  </tbody>
</table>
<p>Display brightness and the discrete graphics chip often drain more than the CPU cores. Check battery usage per app in Windows settings and focus on the biggest consumers. Vendor utilities may also offer a silent or battery mode that changes limits, so know which profile is active before comparing results.</p>
<h2>Myths to Drop</h2>
<p>E-cores are not fake cores: they do useful work and handle many tasks well. Disabling them does not automatically raise game performance and can hurt multitasking. More cores do not guarantee faster applications, because software must use them. And registry tweaks that promise to force everything onto performance cores often stop working after updates or create new problems. Trust measured results from your own machine over sweeping claims, and keep a restore point before experimenting with system settings so you can return to a known good state.</p>
<h2>Reading Core Behaviour Calmly</h2>
<p>Watching graphs can tempt you to intervene when nothing is wrong. Threads migrate frequently, and a core that looks idle one second may be busy the next. Judge the outcome you care about: responsiveness, export time, battery hours, or frame pacing. If those are acceptable, the scheduler is doing its job. When they are not, write down what you observe, change one thing, and compare.</p>
"""
E[816] = """
<h2>A Practical Buying Checklist</h2>
<ol>
  <li>Write down the job: array member, backup target, or desktop storage.</li>
  <li>Find the exact model number and confirm the recording method on an official document.</li>
  <li>Check the workload rating and warranty, and whether it is a NAS or surveillance model.</li>
  <li>Prefer the same speed class across an array, without buying identical batches if you can avoid it.</li>
  <li>Test new drives with a full SMART long test before trusting them with data.</li>
</ol>
<h2>External Drives and Shucking</h2>
<p>External hard drives are often cheaper per terabyte than bare internal ones, and some people remove the disk from the enclosure. The model inside can vary between production batches and may be SMR, may lack certain features, and removing it usually voids the warranty. For an archive that sits on a shelf it can be a fair choice, but for a NAS it is a gamble. If you use an external drive as is, connect it with its own power supply and avoid moving it while it spins.</p>
<h2>Temperature, Vibration and Placement</h2>
<p>Drives dislike heat and shock. Keep them within the maker's temperature range, typically by allowing airflow across the bays. In a multi bay enclosure, vibration from neighbouring disks can reduce performance, which is one reason NAS rated models include vibration tolerance. Do not stack bare disks, and let a drive that arrived from a cold delivery warm to room temperature before powering it, to avoid condensation.</p>
<h2>When to Replace a Drive</h2>
<p>Replace when pending or reallocated sector counts keep climbing, when the drive makes unusual clicking, or when it repeatedly drops from the array. Do not wait for total failure. Order a replacement early, copy data while the drive still reads, and securely erase the old disk before disposal. Keeping a labelled spare on the shelf turns an emergency into a routine task.</p>
<h2>Planning Capacity Sensibly</h2>
<p>Buy for two to three years of growth rather than the largest model available. Very large disks take longer to rebuild, which widens the window in which a second failure can occur, so arrays with big drives often warrant two drive redundancy. Combine that with an offline copy, and test a restore at least once a year. Redundancy keeps you running, while backups bring your files back after the mistakes and disasters that redundancy cannot help with.</p>
"""
for p in POSTS:
    i = p["id"]
    p["description"] += ADD_DESC.get(i, "")
    p["excerpt"] += ADD_EXC.get(i, "")
    p["metaDescription"] = ADD_MD.get(i, p["metaDescription"])
    p["html"] = p["html"].replace("</p>", ADD_LEAD.get(i, "") + "</p>", 1)
    p["html"] += E.get(i, "")

F = {
813: """
<h2>A Simple Decision Path</h2>
<p>Start at defaults and confirm the machine is stable. Enable the vendor profile and test. If errors appear, update the BIOS and retest. If they persist, drop the data rate by one step while keeping the profile voltages, and test again. If a lower speed passes, stay there. If even default settings fail, test modules one at a time and suspect a faulty stick or slot, then use the warranty. Following this order avoids the common trap of raising voltage repeatedly to rescue a setting that the processor was never going to run reliably.</p>
""",
814: """
<h2>Questions to Ask Before Buying</h2>
<p>Which of my devices actually support Wi-Fi 7, and which features do they implement. Is 6 GHz permitted and enabled where I live. What is my broadband speed, and do I transfer large files inside the home. Does the router provide 2.5 Gbps ports. How long will the maker ship security updates. Answering these five questions usually makes the decision obvious. If most answers point to modest needs, a well placed Wi-Fi 6 router or a wired access point is the better use of money, and you can revisit the question when your next phone and laptop both support the newer standard. You can also check our guide to <a href="@how-to:how-to-secure-home-wifi-router-guest-iot-vlan-isolation">isolating guest and IoT devices</a> while you set up the new network.</p>
""",
815: """
<h2>A Short Troubleshooting Example</h2>
<p>Suppose a video encode takes far longer on a new laptop than expected. First check the power mode and whether the charger is connected, because battery mode limits power sharply. Next check Task Manager for an Efficiency mode icon on the encoder. Then watch temperatures during the run and see whether clocks fall after a minute. Finally compare the same file with the encoder's thread setting left on automatic. In most cases one of those explains the difference, and no affinity change is needed. Write down each result so that the next driver or BIOS update can be judged fairly against the same test file and settings.</p>
""",
816: """
<h2>What to Tell Family About Backup Disks</h2>
<p>If someone else keeps the family archive on an external disk, explain two things in plain words. A single disk can fail without warning, so there must be a second copy. And a large copy to a shingled disk may slow down partway without being broken, so do not unplug it in impatience. Label the drive with its purpose and the date of the last successful backup. Once or twice a year, plug it in, open a few old photos, and confirm the files still read. That small ritual catches problems while there is still time to recover from the other copy.</p>
""",
}
for p in POSTS:
    p["html"] += F.get(p["id"], "")

for p in POSTS:
    if p["id"] == 816:
        p["html"] += """
<p>One more habit helps: keep a short inventory of every disk you own, noting capacity, recording type, and what it holds. When you buy the next drive, that list shows at a glance which jobs still rely on shingled models and which data exists in only one place.</p>
"""

if __name__ == "__main__":
    run(POSTS)
