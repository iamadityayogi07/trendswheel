from batch_common import *

S1 = "apple-find-my-offline-finding-ble-rotating-keys-uwb-airtag-cryptography-explained"
S2 = "dlss-frame-generation-vs-fsr-optical-flow-reflex-latency-explained"
S3 = "linux-eevdf-vs-cfs-scheduler-latency-nice-virtual-deadline-explained"
S4 = "post-quantum-tls-ml-kem-x25519-hybrid-key-exchange-harvest-now-decrypt-later"
S5 = "amd-3d-v-cache-l3-latency-x3d-gaming-cpu-cache-hierarchy-explained"

POSTS = [
mk(817, 25, TECH, DEEPAK, S1,
"Apple Find My Offline Finding Explained: AirTag Rotating Keys, BLE and UWB Privacy",
"Find My Offline Finding Explained: AirTag Keys, BLE and UWB",
"How Apple Find My locates offline AirTags and iPhones: Bluetooth beacons, rotating public keys, encrypted location reports, UWB precision and anti-stalking alerts.",
"find my offline finding explained, airtag rotating keys, how airtag works bluetooth, airtag privacy encryption, ultra wideband precision finding, airtag stalking alert android, find my network cryptography, offline iphone tracking",
"Apple's Find My network can locate a lost AirTag or a powered down iPhone without GPS or internet on the item itself. Nearby Apple devices hear a Bluetooth beacon, encrypt their own location with the advertised public key, and upload it, so only the owner can read it. This explainer covers rotating keys, how reports are stored, what Ultra Wideband adds for close range finding, the anti-stalking protections for iPhone and Android, the limits of accuracy, and how to use the feature safely without giving up privacy.",
"A lost tracker has no cellular radio, yet it can appear on your map because strangers' iPhones act as anonymous relays. The trick is public key cryptography with identifiers that change over time, so eavesdroppers cannot follow a device and Apple cannot read the location. This article walks through the protocol in plain language, explains Precision Finding with UWB, lists the alerts that warn about unwanted tracking, and suggests sensible settings for families, travellers, and anyone worried about being followed.",
["AirTag", "Find My", "Bluetooth", "UWB", "Privacy", "Cryptography"],
"Four-stage diagram of offline finding showing BLE beacon, nearby iPhone relay, encrypted report upload and owner decryption",
"PRIVACY TECH", "How Find My Works:", "Keys, Beacons & UWB",
"Rotating public keys let strangers' phones report a lost item's location that",
"only its owner can decrypt, with alerts to discourage stalking.",
[card("BLE Beacon","Silent Broadcast","Low power signal","Rotating identifier","No GPS inside"),
 card("Relay Network","Nearby iPhones","Add own location","Encrypt for owner","Upload anonymously"),
 card("Owner Device","Decrypts Reports","Holds private keys","Shows last position","UWB guides close")],
"Offline Finding From Beacon to Map Pin",
"A lost item broadcasts, passers-by encrypt a location, and only the owner can read it",
[step("1. Beacon","Item advertises a key","derived public value","Signal Out"),
 step("2. Relay","Nearby iPhone notes its","own GPS position","Location Added"),
 step("3. Encrypt","Position sealed with the","public key and uploaded","Unreadable Server"),
 step("4. Decrypt","Owner's devices fetch and","open reports privately","Pin on Map")],
"The relay and the server never learn whose item it was or where it is.",
f"""<p class="lead">Apple's <strong>Find My offline finding</strong> locates a lost <strong>AirTag</strong>, AirPods, or powered down iPhone without a network connection on the item. It broadcasts a short <strong>Bluetooth Low Energy</strong> signal containing a public key that changes over time. Nearby Apple devices record their own location, encrypt it with that key, and upload it, so only the owner can decrypt it. This explainer covers the rotating keys, the relay network, Ultra Wideband precision finding, anti-stalking alerts, accuracy limits, and the privacy settings worth checking.</p>

<h2>The Problem Offline Finding Solves</h2>
<p>A small tracker has no GPS receiver or cellular modem. Adding them would mean a bigger battery and a monthly plan. Instead it relies on the crowd: hundreds of millions of devices that already have location services and internet access. The challenge is making that crowd helpful without turning it into a surveillance system. The relay should not learn who owns the item, the owner should get a position, and an eavesdropper should not be able to track the item over days.</p>

<h2>Keys That Rotate</h2>
<p>When you set up an item, your devices generate a secret key pair and a shared secret, synchronised between your devices through end to end encrypted iCloud Keychain. From that secret, the item derives a series of public keys that change on a schedule, roughly every several minutes when away from the owner for some items and less often in other states. The advertisement carries the current public key, not a fixed serial number. An observer who hears two advertisements from different times cannot link them without the secret, while the owner can compute every past key and know which ones to ask for.</p>
<table>
  <thead><tr><th>Party</th><th>What it learns</th></tr></thead>
  <tbody>
    <tr><td>Item</td><td>Nothing about finders</td></tr>
    <tr><td>Finder iPhone</td><td>A public key, not the owner</td></tr>
    <tr><td>Apple server</td><td>Encrypted blobs keyed by a hash</td></tr>
    <tr><td>Owner</td><td>Decrypted time and position</td></tr>
  </tbody>
</table>

<h2>The Report and Upload Step</h2>
<p>When an iPhone hears the beacon, it generates a fresh ephemeral key, performs an elliptic curve key agreement with the advertised public key, and uses the result to encrypt its current coordinates and accuracy. The encrypted report is uploaded under an identifier derived from the advertised key. The finder's identity is not included in the report content. Later your device computes the identifiers for the recent keys, asks for matching reports, and decrypts them locally with the private key. Because the private key never leaves your devices, the operator stores only unreadable data.</p>

{fig(S1, "Offline finding flow from Bluetooth beacon to relay iPhone, encrypted upload and owner decryption", "Beacon, relay, encrypt, and only the owner decrypts.")}

<h2>Ultra Wideband Precision Finding</h2>
<p>Bluetooth signal strength gives only a rough sense of distance. <strong>Ultra Wideband (UWB)</strong> radios measure the time a pulse takes to travel between devices, giving much finer range, and with multiple antennas an estimate of direction. That is why a supported iPhone can point an arrow toward an AirTag within a few metres. UWB works only at short range and only with compatible hardware. It complements the Bluetooth network rather than replacing it. We discuss radar style sensing with UWB in <a href="@tech:tof-radar-mmwave-60ghz-presence">mmWave and UWB presence sensing</a>.</p>

<h2>Anti-Stalking Protections</h2>
<p>Trackers can be misused, so phones alert you if an unfamiliar item appears to be travelling with you. iPhones can notify you and let you play a sound, and Android phones gained unknown tracker alerts through a cross-industry approach, with manual scan options in settings. An AirTag separated from its owner can also emit a sound after some time. These measures are helpful but not perfect: a determined abuser may modify a device, and alerts can be delayed.</p>
<div class="callout"><strong>If you are being tracked:</strong> do not destroy the tag immediately if you are at risk. Note its serial information, photograph it, and contact police or a support organisation. Plan your safety first.</div>

<h2>Accuracy and Limits</h2>
<p>A pin reflects where a passing phone was, not necessarily where the item is, so allow for tens of metres of error, more indoors. No nearby Apple device means no update, which matters in remote areas. A powered down iPhone can still be findable for a time on supported models when the feature is enabled. The battery in an AirTag lasts about a year under typical use and can be replaced. The system is meant for lost objects, not for live tracking of people or pets moving through quiet places.</p>

<h2>Settings Worth Checking</h2>
<ol>
  <li>Open <strong>Settings &rarr; [your name] &rarr; Find My</strong> and enable Find My iPhone and the Find My network.</li>
  <li>Turn on <strong>Send Last Location</strong> so the phone reports before the battery dies.</li>
  <li>Keep two-factor authentication on your Apple account.</li>
  <li>Name items clearly and remove ones you sold or gave away.</li>
  <li>Use family sharing of items only with people you trust.</li>
</ol>
<p>Device theft protections matter too; see <a href="@how-to:how-to-fix-iphone-face-id-disabled">Face ID and attention features</a> for biometric settings that protect the device that controls your items.</p>

<h2>Travel and Everyday Use</h2>
<p>For luggage, place the tag inside the bag, not on the outside where it can be torn off. Check airline rules on batteries. Recovery depends on phones nearby, which airports usually provide. For keys and wallets, set up separation alerts to be told when you leave something behind, with exceptions for home and office to avoid nagging. Never attach a tracker to someone without their knowledge; in many places it is illegal.</p>

<h2>Why the Design Matters Beyond Apple</h2>
<p>The broader idea, rotating identifiers combined with encryption to a key only the owner holds, appears in other systems. It shows that useful crowd sourced services need not reveal who is who. The trade-off is that the network's size determines usefulness, and privacy still depends on the integrity of your own account and devices. For related encryption concepts, read our article on <a href="@tech:end-to-end-encryption-signal-double-ratchet">end to end encryption and forward secrecy</a>.</p>

<h2>Common Questions From Users</h2>
<p>People often ask why a tag shows an old location. It means no Apple device has passed nearby since, or the report has not yet been fetched. Others ask why the sound does not play: you must be within Bluetooth range, and the battery may be weak. A tag shown near home but not found may be inside furniture; walk the area slowly while playing a sound. If an item was lost abroad or in a remote place, leave Lost Mode enabled so a passing device can update it, and add a contact message so an honest finder can reach you. Lost Mode also lets you know the moment it is reported again, which saves you from checking the map repeatedly.</p>
<pre><code># Conceptual view of the identifiers (not Apple's exact algorithm)
shared_secret  -> derive key_i for time window i
advertise(public_key_i)
report = encrypt(public_key_i, location, time)
server[hash(public_key_i)] = report
owner  : fetch hash(public_key_i), decrypt with private_key_i</code></pre>

<h2>Practical Takeaways</h2>
<p>Offline finding is a clever use of cryptography and a large device network. It recovers lost items in busy places, protects owner privacy by design, and includes alerts to limit misuse. Keep your account secure, understand its delay and accuracy, and treat unexpected tracker alerts seriously. That is enough to get the benefit while respecting other people.</p>
""",
[("Does an AirTag need internet or GPS?",
  "No. It only broadcasts Bluetooth. Nearby Apple devices add their location and upload encrypted reports."),
 ("Can Apple see where my AirTag is?",
  "The design encrypts locations so only your devices holding the private keys can read them. The server stores unreadable reports."),
 ("How accurate is Find My?",
  "It depends on the finder's GPS and distance, often within tens of metres. UWB gives fine direction at short range on supported phones."),
 ("Will I be warned if someone tracks me?",
  "iPhones alert for unknown trackers, and Android has similar alerts. Check settings and keep software updated."),
 ("Does Find My work when the iPhone is off?",
  "On supported models it can remain findable for a period when the Find My network is enabled."),
 ("Can others follow my tag by its signal?",
  "Rotating keys prevent simple long term tracking by eavesdroppers, though short term proximity can still be observed.")]),

mk(818, 26, TECH, SIMNAN, S2,
"DLSS Frame Generation vs FSR Explained: Optical Flow, Reflex and Input Latency",
"DLSS Frame Generation vs FSR: Optical Flow, Reflex and Latency",
"How DLSS and FSR frame generation create extra frames, why input latency can rise, how Reflex helps, and which settings to use for smooth, responsive gaming.",
"dlss frame generation explained, fsr frame generation vs dlss, frame generation input lag, nvidia reflex, optical flow accelerator, dlss 4 multi frame generation, upscaling vs frame generation, should i enable frame generation",
"Frame generation inserts AI or algorithm generated frames between rendered ones to make motion look smoother. It can raise the frame counter sharply, but it does not make the game respond faster. This explainer separates upscaling from frame generation, describes motion vectors and optical flow, compares DLSS and FSR approaches, explains Reflex and latency, and gives practical settings for single player and competitive play. You will learn how to measure frame pacing and when turning the feature off is the better choice.",
"Upscaling renders fewer pixels and reconstructs detail, while frame generation invents whole intermediate images. Smoothness improves, yet input is still sampled at the base rate, and artifacts can appear around the HUD and fast objects. This guide explains how DLSS and FSR work, what latency technologies like Reflex do, which base frame rate makes generation feel good, and how to test your own system instead of trusting a counter.",
["DLSS", "FSR", "Frame Generation", "Gaming", "GPU", "Latency"],
"Four-stage diagram of frame generation from rendered frames to motion estimation, synthesized frame and paced display",
"GPU RENDERING", "Frame Generation:", "Smoothness vs Latency",
"Motion vectors and optical flow create in-between frames, while input lag depends",
"on your base frame rate and latency reduction.",
[card("Upscaling","Render Fewer","Reconstruct detail","Lower GPU load","Real frames"),
 card("Frame Gen","Add Frames","Motion estimation","Smoother motion","Same input rate"),
 card("Reflex","Cut Queue","Just-in-time CPU","Lower latency","Pairs with gen")],
"How a Generated Frame Reaches Your Screen",
"Rendered frames plus motion data produce synthetic frames, then pacing shows them evenly",
[step("1. Render","Game draws real frames","with motion vectors","Base Frames"),
 step("2. Estimate","Optical flow and vectors","track pixel movement","Motion Field"),
 step("3. Generate","Network or algorithm","builds in-between image","Synthetic Frame"),
 step("4. Pace","Display shows frames at","even intervals","Smooth Output")],
"Generated frames improve motion clarity, not reaction time, so base frame rate matters.",
f"""<p class="lead"><strong>Frame generation</strong> in <strong>DLSS</strong> and <strong>FSR</strong> creates extra images between frames the GPU actually renders, making motion look much smoother. It does not make your inputs register faster, and it can add latency, which is why <strong>NVIDIA Reflex</strong> and similar tools matter. This explainer separates upscaling from generation, describes motion vectors and optical flow, compares the two ecosystems, explains artifacts and frame pacing, and recommends settings for single player and competitive games, with a method to test your own system.</p>

<h2>Upscaling Is Not Frame Generation</h2>
<p><strong>Upscaling</strong> renders the game at a lower internal resolution and reconstructs a higher resolution image using information from previous frames. It improves real frame rate, because the GPU does less work per frame. <strong>Frame generation</strong> takes finished frames and synthesises new ones between them. The counter goes up, but the game simulation and input sampling still happen at the base rate. Mixing the terms leads to disappointment: a game rendering 40 frames per second may display 80, yet control still feels like 40.</p>
<table>
  <thead><tr><th>Technique</th><th>Real frames</th><th>Latency effect</th><th>Visual gain</th></tr></thead>
  <tbody>
    <tr><td>Native rendering</td><td>All</td><td>Baseline</td><td>Reference</td></tr>
    <tr><td>Upscaling</td><td>More than native</td><td>Usually lower</td><td>Higher fps</td></tr>
    <tr><td>Frame generation</td><td>Same as base</td><td>Can rise</td><td>Smoother motion</td></tr>
    <tr><td>Both together</td><td>More base frames</td><td>Balanced</td><td>Best of each</td></tr>
  </tbody>
</table>

<h2>How Frames Are Invented</h2>
<p>The game provides <em>motion vectors</em> that say where each pixel moved. Vectors miss things such as shadows, reflections, and particles, so frame generation also analyses the two images themselves, a process called <strong>optical flow</strong>. A model or algorithm then warps and blends content to construct the intermediate picture. Interpolation requires the next real frame before it can show the in-between one, so it holds back a frame and adds delay. NVIDIA has used a hardware optical flow unit on some generations and moved to model driven methods in others; AMD's FSR 3 uses an open approach that runs on a range of GPUs. Features and hardware support change quickly, so check the game and driver notes.</p>

<h2>Multi Frame Generation</h2>
<p>Newer versions can produce more than one synthetic frame per real one, giving larger numbers on screen. The more frames invented per real frame, the more reliance on prediction, and artifacts can be easier to spot in fast scenes. A high displayed rate helps only if your monitor can show it; beyond the refresh rate the extra frames are wasted, unless variable refresh and capping are used correctly. See our explainer on <a href="@tech:variable-refresh-rate-vrr-freesync-gsync">variable refresh rate and frame pacing</a>.</p>

{fig(S2, "Frame generation pipeline from rendered frames and motion vectors to synthetic frame and even pacing", "Render, estimate motion, generate, and pace evenly.")}

<h2>Latency and Reflex</h2>
<p>Total input delay includes mouse polling, CPU simulation, the render queue, GPU rendering, frame generation holdback, and display response. <strong>Reflex</strong> reduces the queue by having the CPU submit work just in time, so frames are not stacked waiting for the GPU. With frame generation enabled, games typically require it. AMD offers Anti-Lag, and some engines have their own settings. Reducing the queue offsets part of the added delay but does not make the combination as responsive as a high native frame rate.</p>

<h2>Where Artifacts Appear</h2>
<ul>
  <li>Text and crosshairs that shimmer or ghost, especially in fast camera turns.</li>
  <li>Disocclusion, when an object moves and reveals background the game never rendered.</li>
  <li>Thin elements such as fences, hair, and wires.</li>
  <li>Scene cuts and menus, where interpolation makes no sense and should pause.</li>
</ul>
<p>Good integrations draw the interface after generation to keep it stable. Judge by playing, not by screenshots, since artifacts last one frame and are easier to see in motion.</p>

<h2>Practical Settings</h2>
<table>
  <thead><tr><th>Game type</th><th>Suggestion</th></tr></thead>
  <tbody>
    <tr><td>Story or open world</td><td>Upscaling plus frame generation, base fps around 60</td></tr>
    <tr><td>Competitive shooter</td><td>Generation off, Reflex on, high native fps</td></tr>
    <tr><td>Simulation or strategy</td><td>Generation often fine</td></tr>
    <tr><td>Base below 40 fps</td><td>Lower settings first</td></tr>
  </tbody>
</table>
<ol>
  <li>Set your monitor refresh correctly in Windows display settings.</li>
  <li>Enable upscaling in quality mode and find a comfortable base frame rate.</li>
  <li>Turn on frame generation and Reflex.</li>
  <li>Cap the displayed rate slightly below the refresh rate with variable refresh enabled.</li>
  <li>Play several minutes, compare with it off, and keep what feels better.</li>
</ol>

<h2>Measure It Yourself</h2>
<p>Frame counters overstate the benefit. Use a tool that records frame times and, if possible, latency metrics, such as an overlay from your GPU vendor or PresentMon. Look at the consistency of frame intervals, not only the average. A smooth line with similar spacing matters more than a high number with spikes.</p>
<pre><code># Capture presented frames with PresentMon (run as administrator)
PresentMon.exe --process_name game.exe --output_file frames.csv
# Then inspect the frame time column for spikes and average</code></pre>
<p>If your machine shows stutter unrelated to generation, check temperatures and drivers. Our guide to <a href="@how-to:how-to-enable-hardware-accelerated-gpu-scheduling-resiz">GPU scheduling and Resizable BAR</a> covers settings that influence frame delivery, and hardware acceleration behaviour on hybrid CPUs is discussed in <a href="@tech:intel-thread-director">Thread Director</a>.</p>

<div class="callout"><strong>Rule of thumb:</strong> generated frames make a good experience smoother; they rarely rescue a poor one.</div>

<h2>Power, Heat and Laptops</h2>
<p>Because frame generation can reach a smooth look with less rendering work per displayed frame, some players use it to lower power use and fan noise. Combine a frame cap with generation to hold the GPU at a modest load. On laptops check that the game is running on the discrete GPU and that the power mode matches your goal. If the fans roar with generation enabled, you may be running an uncapped rate far above the refresh, which wastes energy for no visual benefit.</p>

<h2>Choosing Between Vendors</h2>
<p>Do not choose a graphics card for one feature. Check which technologies your favourite games support, the supported GPU generations, driver maturity, price, memory capacity, and independent reviews. FSR's broader hardware support helps older cards, while DLSS integration is widespread in many titles and often praised for image quality. Both improve over time, so a current review is more useful than old comparisons. Intel's XeSS offers a third option in some games.</p>

<h2>Bottom Line</h2>
<p>Use upscaling to raise real performance, add frame generation when your base rate is already comfortable, keep Reflex or its equivalent on, and disable generation for competitive play. Trust your eyes and hands as much as the counter, and revisit settings after driver updates, because implementations keep changing.</p>
""",
[("Does frame generation reduce input lag?",
  "No. It can add a small delay. Latency reduction tools help, but responsiveness is tied to the base frame rate."),
 ("Is FSR frame generation only for AMD cards?",
  "No. FSR's frame generation is designed to work across a range of GPUs, subject to game support."),
 ("What base frame rate is needed?",
  "Around 60 is a comfortable target; below 40 the result often feels sluggish even if the counter is high."),
 ("Why do I see ghosting around the crosshair?",
  "Interpolation struggles with fine static elements over moving backgrounds. Update the game and drivers or disable generation."),
 ("Should competitive players use it?",
  "Generally no, because low latency matters more than a higher displayed rate."),
 ("Does it help if my monitor is only 60 Hz?",
  "Limited benefit. Frames above the refresh rate are not visible and generation adds delay.")]),

mk(819, 27, TECH, ADITYA, S3,
"Linux EEVDF vs CFS Scheduler Explained: Virtual Deadlines, Lag and Latency",
"Linux EEVDF vs CFS Scheduler: Virtual Deadlines and Latency",
"Linux replaced CFS behaviour with EEVDF from kernel 6.6. Learn virtual runtime, lag, deadlines, nice values, latency nice and how to observe scheduling.",
"linux eevdf scheduler explained, cfs vs eevdf, kernel 6.6 scheduler, virtual deadline scheduling, vruntime lag, nice values linux, sched debug, desktop latency linux",
"The Linux scheduler decides which task runs next on each CPU. For years the Completely Fair Scheduler picked the task with the least virtual runtime. EEVDF, Earliest Eligible Virtual Deadline First, merged around kernel 6.6, adds eligibility and deadlines so latency sensitive tasks can be served sooner without breaking fairness. This explainer covers virtual time, lag, slices, nice values, cgroups, how to observe behaviour with standard tools, and when tuning is useful or pointless.",
"CFS tried to give each task an equal share of CPU by running whichever had the least virtual runtime. It lacked a clean way to express that a task wants shorter, more frequent turns. EEVDF keeps the fairness goal while selecting among eligible tasks by earliest virtual deadline. This article explains both in plain language, shows commands to check kernel version and task weights, and offers measurement techniques for responsive desktops and busy servers.",
["Linux", "Kernel", "EEVDF", "CFS", "Scheduling", "Performance"],
"Four-stage diagram of Linux scheduling showing virtual runtime accounting, eligibility, deadline selection and preemption",
"LINUX KERNEL", "EEVDF vs CFS:", "Scheduling Explained",
"Virtual runtime, lag and deadlines decide who runs next, balancing fair CPU",
"share with quicker response for latency sensitive tasks.",
[card("CFS","Least vruntime","Fair share ideal","Red-black tree","Heuristic latency"),
 card("EEVDF","Eligible First","Lag aware choice","Earliest deadline","Cleaner latency"),
 card("Tuning","Nice & cgroups","Weights set share","Slice requests","Measure results")],
"How EEVDF Picks the Next Task",
"Account for consumed time, find eligible tasks, then choose the nearest virtual deadline",
[step("1. Account","Track virtual runtime","scaled by task weight","Fairness Ledger"),
 step("2. Eligible","Tasks owed time are","allowed to compete","Lag Check"),
 step("3. Deadline","Compute request size as","a virtual deadline","Urgency Ranked"),
 step("4. Run","Earliest deadline runs,","preempt when needed","CPU Assigned")],
"EEVDF keeps fairness as the rule and uses deadlines to decide order among the fair.",
f"""<p class="lead">The Linux scheduler moved from <strong>CFS</strong>, the Completely Fair Scheduler, to <strong>EEVDF</strong>, Earliest Eligible Virtual Deadline First, starting with kernel 6.6. CFS always ran the task with the smallest <em>virtual runtime</em>. EEVDF also tracks whether a task is owed CPU time, its eligibility, and picks the eligible task with the earliest virtual deadline, giving latency sensitive work a principled path. This explainer covers lag, slices, nice values, cgroups, observation commands, and when tuning helps or wastes your time.</p>

<h2>Why a Scheduler Is Needed</h2>
<p>A machine often has more runnable tasks than cores. The scheduler must share time fairly, keep interactive programs responsive, use all cores, and avoid switching so often that overhead dominates. These goals conflict. A long batch job wants long uninterrupted slices; an audio daemon wants to run immediately but briefly.</p>

<h2>How CFS Worked</h2>
<p>CFS models an ideal processor that runs every task at once in proportion to its weight. It records virtual runtime, which advances slower for higher weight tasks. Runnable tasks are kept in a balanced tree ordered by that value, and the leftmost, meaning the least served, runs next. It was robust and simple to reason about. Latency behaviour, however, relied on tunables and heuristics, such as wakeup preemption rules, that were hard to tune universally.</p>

<h2>The Ideas Behind EEVDF</h2>
<p>EEVDF comes from research on proportional share scheduling. It keeps the fair share concept and adds two quantities. <strong>Lag</strong> is the difference between the CPU time a task should have had and what it actually received. A task with non negative lag is <em>eligible</em>: it has not taken more than its share. Each task also requests a slice, and from that request and its eligibility the scheduler computes a <strong>virtual deadline</strong>. Among eligible tasks, the earliest deadline wins. A task asking for a short slice gets an earlier deadline and runs sooner, yet cannot exceed its share over time.</p>
<table>
  <thead><tr><th>Aspect</th><th>CFS</th><th>EEVDF</th></tr></thead>
  <tbody>
    <tr><td>Selection</td><td>Smallest vruntime</td><td>Earliest eligible deadline</td></tr>
    <tr><td>Latency control</td><td>Heuristics and tunables</td><td>Slice requests and deadlines</td></tr>
    <tr><td>Fairness</td><td>Weighted by nice</td><td>Weighted by nice with lag</td></tr>
    <tr><td>Availability</td><td>Before kernel 6.6</td><td>6.6 and later</td></tr>
  </tbody>
</table>
<p>Implementation details have continued to change across releases, so read your kernel's documentation when behaviour matters.</p>

{fig(S3, "Linux scheduling flow from virtual runtime accounting to eligibility check, deadline ranking and preemption", "Account, check eligibility, rank deadlines, then run.")}

<h2>Nice Values and Weights</h2>
<p>Nice values range from -20 to 19. Lower numbers mean larger weight and a bigger share of CPU when contention exists. When the machine is idle, nice makes little difference. Each step changes the share by roughly ten percent relative to neighbours. Use it for background jobs:</p>
<pre><code># Start a batch job at low priority
nice -n 10 ./encode.sh
# Raise the priority of a running process (needs privileges)
sudo renice -n -5 -p 1234
# Inspect priority and scheduler policy
ps -o pid,ni,cls,pcpu,comm -p 1234
chrt -p 1234</code></pre>
<p>I/O priority is separate; use <code>ionice</code> for disk heavy jobs.</p>

<h2>Cgroups and Fair Shares Between Groups</h2>
<p>Modern distributions place services and user sessions in control groups. CPU time is divided between groups first, then among tasks inside them, so a compile job that spawns many processes does not starve a desktop session. The relevant cgroup v2 files are <code>cpu.weight</code> and <code>cpu.max</code>. For containers the same mechanism applies, which we explain in <a href="@tech:linux-cgroups-v2-namespaces-overlayfs">cgroups and namespaces</a>.</p>
<pre><code># Limit a unit to two CPUs worth of time with systemd
sudo systemctl set-property myjob.service CPUQuota=200%
cat /sys/fs/cgroup/system.slice/myjob.service/cpu.max</code></pre>

<h2>Observing What Happens</h2>
<p>Check your kernel and watch run queues:</p>
<pre><code>uname -r
vmstat 1 5
cat /proc/schedstat | head
sudo perf sched record -- sleep 10
sudo perf sched latency | head -30</code></pre>
<p><code>perf sched latency</code> reports how long tasks waited before running, which is the number users feel. High values with idle cores suggest a different problem, such as locks or power saving. If your desktop stutters only under disk load, the scheduler may not be the culprit; our guide to <a href="@how-to:how-to-check-linux-server-disk-io-memory-oom-kills">checking disk I/O and OOM kills</a> helps.</p>

<h2>Should You Tune Anything</h2>
<p>For most desktops and servers the defaults are good. Before changing parameters, measure a real symptom. Some gamers and audio users adjust priorities, use real time policies for audio threads, or isolate cores, but these have risks: a runaway real time task can freeze the system. The kernel also offers pluggable schedulers through newer mechanisms such as <code>sched_ext</code>, which some distributions experiment with. Treat those as advanced options.</p>
<div class="callout"><strong>Tip:</strong> change one setting at a time, record a baseline with the same workload, and keep the old value so you can revert.</div>

<h2>Scheduling on Multiple Cores</h2>
<p>Each CPU has its own run queue, and a load balancer moves tasks between them while trying to respect cache and topology. On hybrid or multi-die processors, placement matters as much as selection. Tools such as <code>taskset</code> and <code>cpuset</code> cgroups can restrict a job to certain cores, which is useful for benchmarks and isolation, but can also leave capacity idle. Check topology with <code>lscpu --extended</code>, and remember that a busy sibling hardware thread reduces performance.</p>

<h2>Interactive Desktops and Servers</h2>
<p>A desktop values responsiveness: the compositor, audio server, and input handling must run promptly even while a compile runs. Servers value throughput and tail latency under load. EEVDF's deadline idea helps both express what matters, but workload design remains important. Limiting concurrency, using fewer build jobs, and placing noisy jobs in separate groups often does more than any kernel knob. If latency spikes persist, look for memory pressure, interrupts, and slow storage before blaming the scheduler.</p>
<pre><code># Build with fewer parallel jobs to keep the desktop responsive
make -j"$(($(nproc) - 2))"
# Run a heavy job in its own low-weight scope
systemd-run --user --scope -p CPUWeight=20 ./heavy-task</code></pre>

<h2>Takeaway</h2>
<p>EEVDF refines Linux scheduling by combining fair shares with deadlines, offering cleaner latency behaviour than the older heuristics. Know your kernel version, use nice and cgroups for intent, measure with perf before tuning, and let the defaults work unless data shows a problem.</p>

<h2>A Small Mental Model With Numbers</h2>
<p>Picture two tasks of equal weight sharing one core. Over 100 milliseconds each should receive 50. If task A has run for 60 and task B for 40, A has negative lag and is not eligible, while B is owed time and may run. If B also asked for short slices, its virtual deadline comes sooner, so it is picked again quickly when it wakes. Add a third task with a higher weight and the ideal share changes, but the rules stay the same. This model is simplified, since the real implementation works in virtual time and handles sleeping tasks specially, yet it explains why a short sleeping task can still respond fast without being able to take more than its fair share.</p>
""",
[("Which kernel introduced EEVDF?",
  "EEVDF was merged for the Linux 6.6 kernel as the replacement for the CFS task selection logic, with refinements in later releases."),
 ("Do I need to change my applications?",
  "No. Existing programs work as before. Behaviour differences are mostly in latency and preemption."),
 ("What is lag in scheduling?",
  "It is the gap between the CPU time a task should have received and what it got. Eligible tasks have not exceeded their share."),
 ("Does nice still work?",
  "Yes. Nice values change task weight, which affects share under contention."),
 ("How do I check scheduling latency?",
  "Use perf sched record and perf sched latency to see how long tasks waited before running."),
 ("Should I tune the scheduler on my desktop?",
  "Usually not. Measure first, use nice and cgroups for priorities, and only then consider advanced options.")]),

mk(820, 28, TECH, DEEPAK, S4,
"Post-Quantum TLS Explained: ML-KEM, X25519 Hybrid Key Exchange and Harvest Now Attacks",
"Post-Quantum TLS Explained: ML-KEM and X25519 Hybrid Exchange",
"Post-quantum TLS explained: why ML-KEM is paired with X25519, what harvest now decrypt later means, how to check your browser and server, and what changes next.",
"post quantum tls explained, ml-kem, x25519mlkem768, hybrid key exchange, harvest now decrypt later, kyber, quantum computers encryption, check post quantum browser",
"Encrypted traffic recorded today could be decrypted years from now if large quantum computers arrive. To counter that, browsers and servers are adopting hybrid key exchange that combines the classical X25519 curve with ML-KEM, a NIST standardised lattice based mechanism. This explainer covers the TLS 1.3 handshake, why hybrid designs matter, message size costs, how to check whether your connection uses it, what certificates still need, and practical steps for site owners and security teams planning migration.",
"Post-quantum TLS protects the secrecy of sessions against a future quantum computer without giving up today's proven cryptography. A hybrid exchange mixes a classical shared secret with an ML-KEM secret, so an attacker must break both. This guide explains the handshake, the threat of harvesting encrypted traffic, client and server support, testing commands, the separate question of signatures, and the order in which organisations should upgrade their systems and libraries.",
["Post-Quantum", "TLS", "ML-KEM", "X25519", "Cryptography", "Web Security"],
"Four-stage diagram of hybrid TLS key exchange combining X25519 and ML-KEM shared secrets into session keys",
"CRYPTOGRAPHY", "Post-Quantum TLS:", "Hybrid Key Exchange",
"Combine X25519 with ML-KEM so recorded traffic stays secret even if quantum",
"computers one day break classical elliptic curves.",
[card("Threat","Harvest Now","Record traffic today","Decrypt years later","Long-lived secrets"),
 card("Hybrid","X25519 + ML-KEM","Two shared secrets","Mixed into one key","Safe if one holds"),
 card("Migrate","Plan Upgrades","Inventory libraries","Test handshake size","Watch certificates")],
"Hybrid Key Exchange in a TLS 1.3 Handshake",
"The client offers both key shares, the server replies, and both secrets form the session keys",
[step("1. ClientHello","Sends X25519 share and","ML-KEM public key","Bigger First Flight"),
 step("2. ServerHello","Returns X25519 share and","ML-KEM ciphertext","Two Secrets"),
 step("3. Derive","Both secrets feed the","TLS key schedule","Hybrid Keys"),
 step("4. Protect","Application data is","encrypted as usual","Future Resistant")],
"Hybrid means an attacker has to break both the classical and the lattice component.",
f"""<p class="lead"><strong>Post-quantum TLS</strong> protects web traffic against an attacker who records encrypted sessions now and decrypts them later with a powerful quantum computer, often called <strong>harvest now, decrypt later</strong>. The leading approach is a <strong>hybrid key exchange</strong> that combines classical <strong>X25519</strong> with <strong>ML-KEM</strong>, a lattice based method standardised by NIST. This explainer walks through the TLS 1.3 handshake, why hybrid designs are chosen, the size and speed costs, how to check your connection, what signatures still need, and a practical migration order.</p>

<h2>Why the Threat Matters Now</h2>
<p>A large enough fault tolerant quantum computer running Shor's algorithm could break the elliptic curve and RSA problems that protect today's key exchange. No such machine exists publicly, and timelines are uncertain. The risk is that data with a long secrecy lifetime, such as health records, state communications, or trade secrets, can be captured today and stored. Symmetric encryption like AES-256 is considered much more resistant, so the weak point is how the session key is agreed.</p>

<h2>TLS 1.3 in Brief</h2>
<p>The client sends a ClientHello listing supported groups and key shares. The server picks one and replies with its share, a certificate, and a signature proving identity. Both sides derive a shared secret and then encrypt application data. The key exchange gives confidentiality with forward secrecy, while the certificate signature gives authentication. These are separate problems with separate upgrade paths, which is why key exchange moved first. Our explainer on <a href="@tech:quic-ech-encrypted-client-hello">Encrypted Client Hello</a> covers another handshake privacy upgrade.</p>

<h2>How the Hybrid Exchange Works</h2>
<p>ML-KEM is a key encapsulation mechanism. The client generates a key pair and sends the public key. The server creates a random secret, encapsulates it to that public key, and returns the ciphertext. The client decapsulates it. In the hybrid group <code>X25519MLKEM768</code>, the client sends both an X25519 share and an ML-KEM public key, and the server answers with both. The two secrets are concatenated and fed into the TLS key schedule. If either component remains secure, the session stays secret.</p>
<table>
  <thead><tr><th>Component</th><th>Basis</th><th>Quantum resistance</th><th>Size impact</th></tr></thead>
  <tbody>
    <tr><td>X25519</td><td>Elliptic curve</td><td>Broken by Shor</td><td>Very small</td></tr>
    <tr><td>ML-KEM-768</td><td>Module lattices</td><td>Believed resistant</td><td>About a kilobyte or more each way</td></tr>
    <tr><td>Hybrid</td><td>Both</td><td>Holds if either holds</td><td>Sum of both</td></tr>
  </tbody>
</table>

{fig(S4, "Hybrid TLS handshake where client and server combine X25519 and ML-KEM secrets into session keys", "Two key shares are mixed so both must be broken.")}

<h2>Costs and Compatibility</h2>
<p>The computation of ML-KEM is fast. The main cost is bandwidth: the ClientHello grows enough that it may span more than one packet. Some old middleboxes and servers mishandle large or split handshakes, which caused failures during early rollouts. Clients usually offer classical groups too, so negotiation falls back if a server lacks support. Site owners should test after enabling it, particularly behind corporate proxies and load balancers.</p>

<h2>Check Your Connection</h2>
<p>Recent versions of major browsers support hybrid key exchange, and many large sites and CDNs have turned it on. To check in a browser, open developer tools, go to the Security panel, and look for the key exchange name. On a terminal, with a recent OpenSSL:</p>
<pre><code># List supported groups in your OpenSSL build
openssl list -kem-algorithms
# Test a server with the hybrid group (needs a recent OpenSSL)
openssl s_client -connect example.com:443 -groups X25519MLKEM768 -tls1_3 &lt; /dev/null | grep -i "group\\|protocol"</code></pre>
<p>If the command reports an unknown group, your library is too old. Do not patch cryptography by hand; upgrade through your vendor.</p>

<h2>What About Certificates and Signatures</h2>
<p>Quantum computers would also threaten signatures, which authenticate servers. But an attacker cannot forge a past handshake after the fact, so the urgency is lower than for confidentiality. NIST has standardised post quantum signature schemes such as ML-DSA and SLH-DSA, whose signatures and keys are much larger. The web's certificate system will need changes to carry them efficiently, so expect a longer transition. Certificate authorities, browsers, and standards bodies are still working out the path. Related reading: <a href="@tech:acme-protocol-ct-logs">ACME, certificate transparency and short lived certificates</a>.</p>

<h2>Migration Plan for Organisations</h2>
<ol>
  <li>Inventory where TLS, VPNs, SSH, and backups use public key cryptography.</li>
  <li>Rank data by how long it must stay secret.</li>
  <li>Update libraries and platforms that already support hybrid key exchange.</li>
  <li>Test handshake failures, packet fragmentation, and latency in staging.</li>
  <li>Track vendor roadmaps for signatures, hardware modules, and embedded devices.</li>
</ol>
<div class="callout"><strong>Do not invent your own scheme.</strong> Use standardised algorithms in maintained libraries, and keep the ability to change algorithms without rewriting your applications.</div>

<h2>SSH, VPNs and Messaging</h2>
<p>TLS is not the only place. Recent OpenSSH releases offer hybrid key exchange methods by default or as options, so keeping it updated helps administrators. Some messaging protocols have added post quantum elements to initial key agreement, as discussed in our article on <a href="@tech:end-to-end-encryption-signal-double-ratchet">forward secrecy and PQXDH</a>. VPN products differ, with some adding post quantum pre shared keys as a bridge. Check each product's documentation and avoid assuming that an updated browser protects your tunnel.</p>
<pre><code># Show key exchange algorithms your OpenSSH supports
ssh -Q kex | grep -i -E "mlkem|sntrup"
# See what was negotiated for a connection
ssh -vv user@host 2&gt;&amp;1 | grep -i "kex:"</code></pre>

<h2>Misunderstandings to Avoid</h2>
<p>Quantum computing does not mean all encryption is broken tomorrow. Longer symmetric keys and hashes remain strong for practical purposes. Hybrid key exchange does not protect against phishing, malware, or a compromised server, and it does not replace certificate validation. It addresses one specific, long horizon risk. That is still worth doing, because upgrading is mostly a matter of keeping software current, and it removes the possibility that today's captured traffic becomes tomorrow's leak.</p>

<h2>Bottom Line</h2>
<p>Hybrid ML-KEM key exchange is the practical first step of the post quantum migration and already widely available. Update browsers and servers, verify with a test, plan separately for signatures, and prioritise long lived secrets.</p>

<h2>What Site Owners Should Check This Month</h2>
<p>If a CDN or reverse proxy terminates TLS for you, check its dashboard or documentation to see whether hybrid key exchange is enabled toward visitors, and whether the connection from the CDN to your origin also uses it. A secure edge does not protect an origin hop that still uses only classical exchange over a public network. For self hosted servers, confirm the TLS library version behind your web server, since the web server alone does not determine which groups are available. Then monitor handshake errors for a few weeks after any change. Keep a rollback plan, and document which groups are enabled so auditors and future colleagues can see the decision. None of this requires new certificates, which keeps the first stage of migration low risk.</p>
""",
[("What is ML-KEM?",
  "It is a lattice based key encapsulation mechanism standardised by NIST, derived from Kyber, designed to resist quantum attacks."),
 ("Why combine it with X25519?",
  "A hybrid stays secure if either component holds, protecting against unforeseen weaknesses in the newer algorithm."),
 ("Is my browser using post-quantum TLS?",
  "Many recent browsers support it. Check the security panel in developer tools for the negotiated key exchange group."),
 ("Does it make websites slower?",
  "The computation is fast. The main effect is a larger handshake, which rarely matters on good connections."),
 ("Are certificates post-quantum too?",
  "Not yet on most of the public web. Signature migration is still being worked out."),
 ("Is current encryption broken?",
  "No. The concern is future quantum computers decrypting recorded traffic, so sensitive long lived data should be protected early.")]),

mk(821, 29, TECH, SIMNAN, S5,
"AMD 3D V-Cache Explained: Why X3D CPUs Win Games With More L3 Cache",
"AMD 3D V-Cache Explained: Why X3D CPUs Win in Games",
"3D V-Cache stacks extra L3 memory on AMD CPUs, cutting RAM trips and boosting many games. Learn cache latency, trade-offs, scheduling and who should buy X3D.",
"amd 3d v-cache explained, x3d cpu gaming, l3 cache latency, cache hierarchy explained, ryzen x3d vs non x3d, 3d stacked cache thermals, x3d scheduling windows, ccd parking",
"AMD 3D V-Cache adds a slice of extra SRAM stacked on the processor die, greatly increasing L3 cache. Many games and some simulations benefit because their working data fits in cache instead of going to slower RAM. This explainer covers the cache hierarchy, latency numbers in context, how stacking works, thermal and clock trade-offs, dual chiplet scheduling, BIOS and driver settings, how to measure the gain yourself, and whether an X3D processor is worth buying for your workload.",
"More cache is not universally faster, but for workloads with large, scattered data such as open world games, simulations, and some engineering tools, it can deliver large gains because fewer requests travel to system memory. This guide explains L1, L2, L3, and RAM latency, what stacked cache costs in clock speed and heat, how Windows handles chips where only one chiplet carries the extra cache, and how to decide using your own benchmarks.",
["AMD", "3D V-Cache", "CPU Cache", "X3D", "Gaming", "Hardware"],
"Four-stage diagram of CPU memory hierarchy showing L1 and L2 caches, stacked L3 and system memory with latency outcome",
"CPU CACHE", "3D V-Cache:", "Why X3D Wins Games",
"Stacked L3 memory keeps more data close to the cores, so fewer requests wait",
"on system RAM, with trade-offs in clocks and price.",
[card("Cache Ladder","L1, L2, L3, RAM","Each step slower","Misses add delay","Locality matters"),
 card("Stacked SRAM","Extra L3","Stacked silicon","Larger hit rate","Thermal limits"),
 card("Choosing","Workload Fit","Games gain often","Render less so","Benchmark yours")],
"How a Memory Request Climbs the Hierarchy",
"A hit close to the core is fast, a miss to memory is slow, and more L3 cuts misses",
[step("1. Core Asks","Look in L1 and L2","within a few cycles","Fastest Path"),
 step("2. Try L3","Shared cache, larger","with stacked layer","More Hits"),
 step("3. Go to RAM","Miss reaches memory,","many times slower","Costly Wait"),
 step("4. Return Data","Line fills caches for","future reuse","Fewer Stalls")],
"Cache helps when your data is reused and fits, not when the work is raw compute.",
f"""<p class="lead"><strong>AMD 3D V-Cache</strong> stacks additional SRAM on a Ryzen or EPYC processor to multiply its <strong>L3 cache</strong>. The <strong>X3D</strong> chips often lead in games because more working data stays close to the cores, so fewer requests wait on slower system memory. The benefit depends on the workload, and stacking brings trade-offs in clocks, heat, and price. This explainer covers the cache hierarchy, why latency matters, how stacking works, dual chiplet scheduling, measurement methods, and who should buy an X3D part.</p>

<h2>The Memory Hierarchy in One Picture</h2>
<p>Cores are far faster than main memory, so processors keep copies of recently used data in small fast caches. Each level is larger and slower than the one before.</p>
<table>
  <thead><tr><th>Level</th><th>Typical size per core or CCD</th><th>Approximate latency</th></tr></thead>
  <tbody>
    <tr><td>L1</td><td>Tens of kilobytes</td><td>About 1 ns</td></tr>
    <tr><td>L2</td><td>Around 1 MB per core</td><td>A few ns</td></tr>
    <tr><td>L3</td><td>Tens of MB shared, far more with stacking</td><td>Around 10 ns</td></tr>
    <tr><td>DRAM</td><td>Gigabytes</td><td>Tens of ns or more</td></tr>
  </tbody>
</table>
<p>These are rough figures that vary by generation. The point is the ratio: a trip to memory costs far more than a cache hit, and a core that waits cannot do useful work. Faster memory helps a little, as described in our explainer on <a href="@tech:ddr5-memory-training-timings">DDR5 timings</a>, but avoiding the trip helps more.</p>

<h2>Why Games Benefit</h2>
<p>A game loop touches many scattered objects: entities, physics, animation, scripts, draw calls, and engine structures. Access patterns are irregular, so prefetchers cannot predict them well. A larger L3 captures more of that working set. This raises average frame rate in some titles and often improves the lowest frame times, which is what you feel as smoothness. Some simulation, chip design, and database workloads benefit similarly. Pure compute tasks that fit in L1 and L2, such as many renderers, see little change.</p>

<h2>How the Stacking Works</h2>
<p>The extra cache is a separate thin die bonded to the processor using dense vertical connections, commonly called through silicon vias and hybrid bonding. It adds capacity without enlarging the footprint. Because the added layer affects how heat leaves the chip, early designs ran lower voltage and clock limits. Newer generations have changed the stacking order to improve thermals and allow more headroom. Check current specifications for the exact model you consider.</p>

{fig(S5, "CPU memory hierarchy showing L1 and L2 hits, stacked L3 cache and slow trips to system memory", "Hits stay close to the core, while misses travel to RAM.")}

<h2>Trade-offs to Know</h2>
<ul>
  <li><strong>Clocks and productivity:</strong> in heavy rendering or compilation, a non X3D chip at higher frequency can match or beat it.</li>
  <li><strong>Price:</strong> you pay a premium that only some workloads repay.</li>
  <li><strong>Cooling:</strong> use a capable cooler and keep case airflow good.</li>
  <li><strong>Overclocking:</strong> options may be more limited than on standard parts.</li>
</ul>

<h2>Dual Chiplet Models and Scheduling</h2>
<p>Some processors with two core chiplets put the extra cache on only one. Games usually want threads on the cache chiplet, while other work may prefer higher clocks. Windows relies on chipset drivers and vendor services to steer threads, sometimes using game mode to park cores on the other chiplet. If performance seems odd:</p>
<ol>
  <li>Install the latest chipset drivers from the vendor and update Windows.</li>
  <li>Update the BIOS to a recent version.</li>
  <li>Keep Windows Game Mode enabled and the recommended power plan selected.</li>
  <li>Verify in Task Manager that the game's load sits mostly on the expected cores.</li>
  <li>Avoid registry hacks; use measured, reversible changes only.</li>
</ol>
<p>Similar ideas apply to other hybrid designs, explained in <a href="@tech:intel-thread-director">Intel Thread Director</a>.</p>

<h2>Measure the Benefit Yourself</h2>
<p>Reviews that test at 1080p with a fast GPU show processor differences most clearly. At 4K the graphics card usually limits frame rate, so the CPU matters less. Test your own games at your settings, record average and 1 percent low frame times, and compare. For synthetic understanding, a latency tool shows the step up when data exceeds cache size:</p>
<pre><code># Linux: show cache sizes per level
lscpu | grep -i "cache"
# Windows PowerShell
Get-CimInstance Win32_Processor | Select Name, L2CacheSize, L3CacheSize
# Measure memory latency with sysbench as a rough comparison
sysbench memory --memory-block-size=1M --memory-total-size=10G run</code></pre>

<h2>Who Should Buy X3D</h2>
<table>
  <thead><tr><th>User</th><th>Verdict</th></tr></thead>
  <tbody>
    <tr><td>High refresh gamer</td><td>Strong choice</td></tr>
    <tr><td>4K gamer with mid GPU</td><td>Spend on the GPU first</td></tr>
    <tr><td>Video editing and rendering</td><td>Consider higher clock or more cores</td></tr>
    <tr><td>Simulation and CAD</td><td>Benchmark your software</td></tr>
  </tbody>
</table>
<div class="callout"><strong>Buying tip:</strong> match the CPU with a motherboard that supports it out of the box or after a BIOS update, and make sure your cooler fits the socket and height limits.</div>

<h2>Memory Settings With X3D</h2>
<p>Because the large cache hides many memory accesses, X3D systems are often less sensitive to RAM speed than others, though memory still matters. A moderate, stable profile is usually enough. Do not chase extreme speeds at the risk of crashes. Test stability after any change, and keep a record of working settings. If you run a small home server or database, more cache can help latency sensitive queries, but verify with your real data size since a working set far bigger than the cache gains less.</p>

<h2>Common Myths</h2>
<p>More cache does not automatically mean faster everything. L3 size cannot be compared across different architectures without context, because latency, bandwidth, and inclusion policy differ. A CPU with a huge cache can still be limited by the graphics card or storage. And the extra cache is not extra RAM: you cannot use it as storage. It is a transparent buffer the hardware manages automatically, which is why software needs no changes to benefit.</p>

<h2>Bottom Line</h2>
<p>3D V-Cache is a smart way to close the gap between fast cores and slow memory. For many games it is the best upgrade a processor can offer, and for some professional tasks a helpful one. Decide with your own workload in mind, check drivers and BIOS, and keep expectations grounded.</p>

<h2>Upgrading an Existing AM5 System</h2>
<p>If you already own a compatible board, a drop in X3D upgrade can be a sensible way to extend the life of a build without replacing memory or the motherboard. First update the BIOS to a version that lists the new processor, using the current chip, and suspend BitLocker if it is enabled. Check the cooler mount and apply fresh thermal paste. After installing, load default settings, enable the memory profile again, and run a stress test while watching temperatures. Compare a few games before and after using the same settings, so you can see whether the change delivered what you expected. Keep the old processor in its packaging in case you need to troubleshoot.</p>
""",
[("What does 3D V-Cache do?",
  "It adds more L3 cache by stacking extra SRAM, so frequently used data can be read from the chip rather than from slower system memory."),
 ("Is X3D always faster for games?",
  "No. Gains vary by title and resolution. At 4K the GPU often limits performance."),
 ("Is X3D good for video editing?",
  "It works well but higher clocked or many core non X3D chips may be equal or better for rendering."),
 ("Do I need special software?",
  "Single cache chiplet designs work transparently. Dual chiplet parts benefit from current chipset drivers and Windows updates."),
 ("Does faster RAM still matter?",
  "Less than on other chips, but stable sensible memory is still recommended."),
 ("Do X3D chips run hotter?",
  "Stacking affects heat flow, so use adequate cooling. Newer designs have improved thermals.")]),
]

ADD_LEAD = {
 817: " It is written for tracker owners, frequent travellers, and anyone curious or worried about how a tiny tag can appear on a map.",
 818: " It is written for players who see a bigger frame counter but are not sure the game actually feels any better to control.",
 819: " It is written for developers, system administrators, and desktop users who want to understand latency without reading kernel source code.",
 820: " It is written for developers, site owners, and security teams who want clear facts and practical next steps without alarmist claims.",
 821: " It is written for people planning a gaming or workstation build who want to know whether the premium is justified for them.",
}
ADD_DESC = {
 817: " It is useful reading before you hand a tracker to a family member.",
 818: " It also covers frame caps, variable refresh, and how to compare results fairly on your own hardware.",
 819: " It also covers cgroup weights, priority commands, and the measurements that reveal whether scheduling is really the cause of a slowdown.",
 820: " It also explains what remains unsolved for certificates, and which parts of your systems deserve attention first.",
 821: " It also explains how to judge reviews, check your current processor cache, and decide whether an upgrade fits your budget and games.",
}
ADD_EXC = {
 817: " Understanding the design helps you decide which features to enable and what to do when a warning appears.",
 818: " It also covers artifacts around the interface, frame pacing, variable refresh, and the settings that suit single player games versus competitive matches where responsiveness matters most.",
 819: " It also explains lag and eligibility with a small worked example, and shows how to separate real scheduler delay from slow disks, memory pressure, or power saving before you change anything.",
 820: " It separates confidentiality from authentication, explains why the two migrate on different timelines, and gives commands to test your own servers before relying on any vendor claim.",
 821: " It also describes drop in upgrades, cooling needs, and memory settings, so you can judge whether the extra cost will actually change what you experience.",
}
ADD_MD = {817: "How Apple Find My locates offline AirTags and iPhones: Bluetooth beacons, rotating keys, encrypted reports, UWB precision finding and anti-stalking alerts."}

E = {}
E[817] = """
<h2>Sharing, Selling and Removing Items</h2>
<p>A tracker stays linked to the Apple account that set it up until it is removed. Before selling or giving one away, open the Find My app, choose the item, and select remove, ideally while it is nearby so it resets properly. A second hand tag that still appears linked cannot be paired by the new owner, which is a deliberate theft deterrent. Recent versions also allow sharing an item with trusted people, so family members can see a shared set of keys or a bag without swapping accounts. Review shared access periodically and remove people who no longer need it, because anyone with access can see the location history that the item reports.</p>
<h2>What an Honest Finder Sees</h2>
<p>If someone finds your tagged bag, they can hold their phone near the tag to read a page with its serial information and, if you enabled Lost Mode, a contact number and message you chose. This works with NFC on most smartphones, not only iPhones. Keep the message short and avoid sensitive details such as your address. A generic number or a secondary email is enough. The finder does not receive your identity from the network itself, only what you decided to share. That split, automatic location for the owner and voluntary contact information for a finder, is a good example of privacy by design.</p>
<h2>Comparing With Other Trackers</h2>
<p>Several companies offer similar tags that use their own networks, including networks built around Android devices. Coverage depends on how many phones participate in that network in your area, and privacy practices differ. Check which network your family uses, whether unwanted tracker alerts work across platforms, and what account data the vendor keeps. A tracker that works with the phones around you is far more useful than one with better specifications but few nearby relays. If you travel between countries, remember that availability of features may vary and that some places restrict radio equipment.</p>
<h2>Protecting the Account That Holds the Keys</h2>
<p>Because the private keys sync through your account, the security of that account is the real foundation. Use a long unique password, enable two-factor authentication, and keep your trusted phone numbers current. Never share verification codes with anyone who calls or messages you claiming to be support. Phishing pages that imitate the Find My sign in are common after a phone is stolen, so type the address yourself. If a message says your lost device was found and asks you to log in through a link, treat it as a scam, as we describe in our guide to <a href="@how-to:how-to-verify-email-headers-spf-dkim-spot-spoofed">spotting spoofed messages</a>.</p>
"""
E[818] = """
<h2>Frame Caps and Variable Refresh Together</h2>
<p>Smoothness depends as much on even spacing as on speed. An uncapped game can swing between very fast and slow frames, which feels uneven even when the average is high. With variable refresh rate enabled, set a cap slightly below the display maximum so the output never exceeds it and tearing does not return. When frame generation is on, remember that the displayed rate is what the cap applies to in most titles, while the underlying base rate is half or less of it. If the base dips too low under load, the experience degrades even though the counter still looks healthy. Lower one demanding setting such as shadows or ray tracing before raising generation.</p>
<h2>Ray Tracing and Why Generation Is Popular</h2>
<p>Ray traced lighting can cut frame rates sharply, and upscaling plus generation is how many games make it playable. Denoisers and reconstruction models clean up the noisy result. The more of the image that is inferred, the more the final picture depends on the quality of those models. If reflections smear or lights flicker, try a higher internal resolution or switch ray tracing to a lower level. A sharp, stable image at a lower setting often looks better than a heavy one full of artifacts. Test scenes with water, glass, and neon signs, which tend to expose problems first.</p>
<h2>Streaming and Recording</h2>
<p>Capture software may record generated frames or only the rendered ones, depending on the method, which can make a stream look different from what you see. Recording also uses GPU resources that reduce the base rate. If you stream, check your clip afterwards and lower the encoder load if necessary. Keep overlays minimal, since each adds work and may conflict with the game's presentation. When something behaves strangely, disable overlays first and test again before changing graphics settings.</p>
<h2>A Fair Way to Compare</h2>
<p>Pick a repeatable scene, run it three times with generation off and three with it on, and record average and low frame times. Then play it for ten minutes in each mode without looking at the counter and note how aiming and camera turns feel. If you cannot tell the difference, choose the setting that uses less power. If input feels heavy with generation on, the base rate is too low or the game's implementation is weak, and no amount of counter improvement will fix that. Trust what your hands report as much as the numbers, since the purpose is enjoyment and control.</p>
<h2>Drivers, Game Patches and Updates</h2>
<p>Implementations improve through updates. A game that shimmered at launch may be fine after a patch, and a new driver can change latency behaviour. Read patch notes, and if something worsens, roll back the driver using the steps in our guide to <a href="@apps:best-free-driver-cleaner-installer-apps">driver cleanup tools</a>. Keep one stable driver installer on disk so you can return to it quickly. Avoid updating right before an important match or a long session with friends.</p>
"""
E[819] = """
<h2>Sleeping Tasks and Wakeups</h2>
<p>Interactive programs spend most of their time waiting for input, disk, or network. When such a task wakes, the scheduler must decide whether it should preempt the currently running task. EEVDF treats a waking task fairly by considering the lag it carried when it went to sleep, so it cannot hoard an unlimited credit by sleeping for a long time, yet it is not punished for brief waits either. This matters for audio servers and compositors, which wake often and need to run within milliseconds. If a program feels sluggish right after being idle, check power saving and CPU frequency scaling, because waking a core from a deep sleep state takes time that no scheduler can hide.</p>
<h2>Real Time Classes Are Different</h2>
<p>EEVDF applies to normal tasks. Real time policies such as <code>SCHED_FIFO</code> and <code>SCHED_RR</code> always run before them, and deadline scheduling with <code>SCHED_DEADLINE</code> provides explicit guarantees. These are powerful and dangerous: a runaway high priority loop can lock up a machine. Audio software typically requests them carefully with limits. Use them only for well understood workloads, and set resource limits so that a mistake can be recovered.</p>
<pre><code># See scheduling class and real time priority
ps -eo pid,cls,rtprio,ni,comm | awk '$2 != "TS"' | head
# Limits for real time priority of the current user
ulimit -r</code></pre>
<h2>Containers and Virtual Machines</h2>
<p>Inside a virtual machine, the guest scheduler only controls virtual processors, while the host scheduler decides when those run. A guest can look idle while waiting for the host, shown as steal time in tools such as <code>top</code>. If steal time is high, the problem is host contention, and tuning inside the guest will not help. Containers share the host kernel, so they inherit its scheduler and are limited by cgroup settings. A container with a tight CPU quota can be throttled in bursts, which appears as periodic latency spikes. Inspect the <code>cpu.stat</code> file for throttled counts before blaming the algorithm.</p>
<pre><code>cat /sys/fs/cgroup/system.slice/myjob.service/cpu.stat | grep -E "throttled|nr_periods"</code></pre>
<h2>Benchmarking Without Fooling Yourself</h2>
<p>Benchmarks vary with temperature, background services, and frequency scaling. Set the governor consistently, close unneeded programs, run several iterations, and report medians and worst values. Compare the same kernel configuration except for the factor under test. Tools such as <code>hackbench</code> and <code>schbench</code> stress scheduling paths but do not represent your application, so include a real workload too. A change that improves a microbenchmark but makes your editor stutter is not an improvement.</p>
<h2>When a New Kernel Behaves Differently</h2>
<p>After a kernel upgrade, latency sensitive setups sometimes need attention. Record your previous version, read the distribution notes, and report reproducible regressions with the output of the tools above. Booting the older kernel from the bootloader is a quick way to confirm whether the change came from the kernel or from something else in the update. Our guide to <a href="@how-to:how-to-fix-grub-rescue-missing-bootloader">GRUB rescue</a> helps if a boot menu goes wrong, and <a href="@how-to:how-to-fix-ubuntu-linux-apt-held-back">fixing held back packages on Ubuntu</a> covers update problems that can leave a system half upgraded.</p>
"""
E[820] = """
<h2>Where Symmetric Cryptography Stands</h2>
<p>Grover's algorithm offers a quadratic speed up for searching keys, which in theory halves the effective strength of a symmetric key. In practice the cost of running it at scale is enormous, and using AES with a 256 bit key leaves a comfortable margin. Hash functions with large outputs are similarly in good shape. So the urgent work concerns public key methods used for key agreement and signatures. Knowing this helps teams focus effort and avoid replacing things that do not need replacing. Password storage is a separate topic, where memory hard functions matter far more than quantum concerns.</p>
<h2>Performance in Real Numbers, Carefully</h2>
<p>ML-KEM operations take microseconds on modern processors, often comparable to or faster than elliptic curve operations. The visible cost is bytes: each side adds roughly a kilobyte to the handshake. On a fast connection this is invisible. On slow or lossy mobile links, a larger first flight that needs a second packet can add a round trip if it is lost. Connection reuse and session resumption reduce how often full handshakes happen. Measure your own handshake times before and after, using real user networks where possible, instead of relying on laboratory figures.</p>
<pre><code># Time a TLS handshake with curl
curl -w "connect %{time_connect}s  tls %{time_appconnect}s\n" -o /dev/null -s https://example.com</code></pre>
<h2>Crypto Agility as a Habit</h2>
<p>Algorithms will change again. Design systems so that the list of allowed groups and ciphers lives in configuration, not hard coded logic, and keep an inventory of which libraries each service uses. Test upgrades in staging with the same network gear as production. Avoid pinning old library versions without a reason and a plan to revisit. Vendors of embedded devices are often the slowest, so ask about their roadmap before buying long lived hardware. A device expected to serve for ten years should not be locked to today's algorithms.</p>
<h2>What to Tell Non-Technical Stakeholders</h2>
<p>Explain it simply: someone might save today's locked boxes and try to open them with a much better tool later, so we are adding a second kind of lock now. The change mostly arrives through normal software updates. The work that remains is finding old systems, testing for compatibility, and planning certificate changes later. That framing avoids alarm while securing budget for the unglamorous inventory work. Report progress as a short list: services updated, services pending, and the reason each pending item is waiting. Review the list quarterly and adjust as standards and browser behaviour evolve.</p>
<h2>Testing Behind Proxies and Firewalls</h2>
<p>Corporate security appliances that inspect TLS may not yet understand the larger handshake or the new group and can reset the connection. If users report failures only from the office network, test from a phone on mobile data. Update the appliance firmware, or ask the vendor for a timeline. Do not disable certificate checks or downgrade protocol versions as a workaround, since that trades a future risk for an immediate one. Our explainer on <a href="@tech:dns-over-https-doh-vs-dot">encrypted DNS</a> covers related network inspection challenges.</p>
"""
E[821] = """
<h2>Cache Hit Rate and Why Averages Mislead</h2>
<p>Performance depends on how often requests find their data in cache. A small improvement in hit rate can matter a great deal because each miss costs many times more than a hit. Imagine that a hit takes 10 nanoseconds and a miss 80. Moving the hit rate from 70 to 85 percent lowers the average from 31 to 20.5 nanoseconds, a significant saving on a path the game travels billions of times. That is a simplified model, but it shows why some titles leap ahead with more cache while others barely move, since their hit rate was already high.</p>
<h2>Where Stacked Cache Shows Up Beyond Games</h2>
<p>Server versions of the technology target workloads such as electronic design automation, computational fluid dynamics, and large in memory databases, where huge data structures are accessed repeatedly. Home users may see benefits in emulators, some strategy and simulation titles with many entities, and compile jobs with large shared headers. Do not expect gains in video playback, web browsing, or office work, which are already limited by other things. If your heaviest task is a game at high resolution with a modest graphics card, upgrading the GPU will usually make a bigger difference.</p>
<h2>Reading Reviews Intelligently</h2>
<p>Look for tests in the games you play, the resolution you use, and similar graphics hardware. Prefer reviews that report 1 percent lows and frame time graphs, not only averages. Check the memory configuration and driver versions, because both can shift results. Be wary of a single benchmark presented as proof of general superiority. Comparing two or three independent reviewers gives a far better picture than any one chart, and it takes only a few minutes before spending a significant sum.</p>
<h2>Platform Longevity and Cooling Choices</h2>
<p>A motherboard platform that will accept future processors can make an X3D purchase easier to justify, although support depends on the vendor and BIOS updates. Choose a cooler sized for the chip's rated power and verify clearance for tall memory and graphics cards. Good airflow matters more than extreme coolers: a front intake and rear exhaust, clean filters, and sensible fan curves keep temperatures reasonable. Monitor temperatures for a week after building, and reseat the cooler if readings are far higher than reviewers report. That simple check catches most mounting mistakes before they cause throttling or instability in long sessions.</p>
"""
for p in POSTS:
    i = p["id"]
    if i == 818:
        p["svg_sub_1"] = "Motion vectors and optical flow create in-between frames, while input lag"
        p["svg_sub_2"] = "depends on your base frame rate and latency reduction."
    p["description"] += ADD_DESC.get(i, "")
    p["excerpt"] += ADD_EXC.get(i, "")
    p["metaDescription"] = ADD_MD.get(i, p["metaDescription"])
    p["html"] = p["html"].replace("</p>", ADD_LEAD.get(i, "") + "</p>", 1)
    p["html"] += E.get(i, "")

F = {}
F[817] = """
<h2>A Short Privacy Checklist for Households</h2>
<p>Once a year, open Find My with each family member and confirm that every listed item and device is still theirs and still wanted. Remove old phones, sold watches, and tags that were lost long ago. Check which people can see each other's location and whether that is still agreed, especially for teenagers and after relationship changes. Location sharing should be something everyone understands and can switch off, never something set up quietly. If you discover sharing that you did not authorise, change your account password first, then review trusted devices and sessions, and only then remove the sharing so the other party cannot simply add it again.</p>
"""
F[818] = """
<h2>Common Setup Mistakes</h2>
<p>Several problems that look like poor frame generation are really configuration errors. A monitor left at 60 Hz in Windows while it supports far more will hide most of the benefit, so check <strong>Settings &rarr; System &rarr; Display &rarr; Advanced display</strong>. Vertical sync combined with generation can add noticeable delay, so follow the game's recommendation and use a frame cap with variable refresh instead. A laptop running on battery often limits the GPU, which drops the base rate below a comfortable level. Finally, some games need a restart after changing generation settings, so compare only after relaunching. Fix these basics before judging the technology, and write down the settings that felt best for each game you play.</p>
"""
F[819] = """
<h2>Summary for Troubleshooting</h2>
<p>When something feels slow, walk through the layers in order: is the CPU actually busy, is memory under pressure, is storage stalling, is the machine throttling from heat or power limits, and only then is scheduling order the issue. Most reports of a bad scheduler turn out to be one of the earlier items. Gathering a two minute recording with perf and a quick look at free memory usually settles the question faster than any change to kernel parameters.</p>
"""
F[820] = """
<h2>Keeping Records</h2>
<p>Note the date you enabled hybrid key exchange, which endpoints negotiated it in testing, and which clients fell back to classical groups. That record helps during incident reviews and audits, and it shows where older software still needs replacement. A simple spreadsheet is enough, updated when a server or library is upgraded.</p>
"""
F[821] = """
<h2>Checking Your Own Bottleneck First</h2>
<p>Before buying, confirm the processor is what limits you. Lower the game resolution or render scale: if the frame rate barely rises, the CPU or its memory access is the limit and more cache may help. If the frame rate climbs sharply, the graphics card is the limit and a new processor will change little. Monitoring tools that show per core load and GPU usage support the same conclusion, and our roundup of <a href="@apps:best-hardware-temperature-fan-control-apps">hardware monitoring apps</a> covers options for recording them. Also close background downloads and recorders while testing, since they consume processor time and distort the picture. Ten minutes of this check can save the cost of an upgrade that would not have helped your particular games.</p>
<h2>Keeping the System Tidy</h2>
<p>After any processor change, update chipset drivers and remove leftover monitoring utilities that loaded at startup for the old setup. For Windows users who notice odd behaviour, our guide on <a href="@how-to:how-to-fix-windows-11-kernel-security-check-failure">kernel security check blue screens</a> explains how to tell unstable memory from a software fault, which is the most common surprise after a hardware swap.</p>
"""
for p in POSTS:
    p["html"] += F.get(p["id"], "")

G = {
 818: """
<p>If a title offers both vendors' options, try each in the same scene, because image quality differences are often visible only in motion and depend on how well that particular game was integrated.</p>
""",
 820: """
<p>Finally, share the plan with whoever manages your vendors, so that new contracts ask for hybrid key exchange support and a clear date for post-quantum signatures.</p>
""",
}
for p in POSTS:
    p["html"] += G.get(p["id"], "")

if __name__ == "__main__":
    run(POSTS)
