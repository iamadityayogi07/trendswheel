import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rich_post_helper import save_batch


def validate_svg_limits(posts):
    for p in posts:
        assert len(p["svg_badge"]) <= 22, f"svg_badge too long on {p['id']}: {len(p['svg_badge'])}"
        assert len(p["svg_title_1"]) <= 38, f"svg_title_1 too long on {p['id']}: {len(p['svg_title_1'])}"
        assert len(p["svg_title_2"]) <= 38, f"svg_title_2 too long on {p['id']}: {len(p['svg_title_2'])}"
        assert len(p["svg_sub_1"]) <= 78, f"svg_sub_1 too long on {p['id']}: {len(p['svg_sub_1'])}"
        assert len(p["svg_sub_2"]) <= 78, f"svg_sub_2 too long on {p['id']}: {len(p['svg_sub_2'])}"
        assert len(p["svg_cards"]) == 3
        for idx, c in enumerate(p["svg_cards"]):
            assert len(c["title"]) <= 18, f"card {idx} title too long on {p['id']}: {c['title']} ({len(c['title'])})"
            assert len(c["sub"]) <= 24, f"card {idx} sub too long on {p['id']}: {c['sub']} ({len(c['sub'])})"
            for b in ("b1", "b2", "b3"):
                assert len(c[b]) <= 32, f"card {idx} {b} too long on {p['id']}: {c[b]} ({len(c[b])})"
        assert len(p["diagram_title"]) <= 65, f"diagram_title too long on {p['id']}: {len(p['diagram_title'])}"
        assert len(p["diagram_subtitle"]) <= 95, f"diagram_subtitle too long on {p['id']}: {len(p['diagram_subtitle'])}"
        assert len(p["diagram_takeaway"]) <= 95, f"diagram_takeaway too long on {p['id']}: {len(p['diagram_takeaway'])}"
        assert len(p["diagram_steps"]) == 4
        for idx, s in enumerate(p["diagram_steps"]):
            assert len(s["title"]) <= 20, f"step {idx} title too long on {p['id']}: {s['title']} ({len(s['title'])})"
            assert len(s["line1"]) <= 29, f"step {idx} line1 too long on {p['id']}: {s['line1']} ({len(s['line1'])})"
            assert len(s["line2"]) <= 29, f"step {idx} line2 too long on {p['id']}: {s['line2']} ({len(s['line2'])})"
            assert len(s["metric"]) <= 25, f"step {idx} metric too long on {p['id']}: {s['metric']} ({len(s['metric'])})"


CATEGORY = {"name": "Social", "slug": "social"}
ADITYA = {"name": "Aditya Yogi", "slug": "aditya-yogi"}
DEEPAK = {"name": "Deepak Singh", "slug": "deepak-singh"}


POSTS = [
    {
        "id": 522,
        "slug": "bluesky-custom-moderation-labelers-ozone-mutelists-privacy-guide",
        "title": "Bluesky Labelers, Mute Lists & Ozone Moderation: Filtering Feeds Without Centralized Censorship (2026)",
        "metaTitle": "Bluesky Labelers, Mute Lists & Ozone Moderation Guide (2026)",
        "metaDescription": "Technical guide to Bluesky's composable moderation stack: Ozone labelers, com.atproto.label.defs cryptographic signatures, mute list privacy leaks, and blocklist limits.",
        "metaKeywords": "bluesky custom labelers, ozone moderation bluesky, bluesky mute lists vs block lists, atproto labeler privacy, bluesky public blocklist scraping",
        "excerpt": "Bluesky separates hosting from moderation using cryptographically signed Labelers and Ozone workspaces—but every mute list and block record you publish lives in your public AT Protocol repository. Here is how composable moderation works and how to stop your blocklists from leaking your social graph.",
        "description": "Deep technical breakdown of Bluesky moderation architecture: Ozone labeler services, signed label streams, public vs private mute/block records, and anti-harassment configuration.",
        "publishedAt": "2026-12-03T04:20:00.000Z",
        "updatedAt": "2026-12-03T04:20:00.000Z",
        "category": CATEGORY,
        "tags": ["Bluesky", "AT Protocol", "Moderation", "Ozone", "Privacy"],
        "author": ADITYA,
        "altImage": "Diagram illustrating Bluesky Ozone labeler architecture, signed label hydration in AppView, and public repository blocklist exposure",
        "svg_badge": "ATPROTO MODERATION",
        "svg_title_1": "Bluesky Labelers, Ozone",
        "svg_title_2": "& Mute List Privacy Audit",
        "svg_sub_1": "How independent Ozone labelers filter feeds via signed records—and why",
        "svg_sub_2": "standard Bluesky blocks and lists remain publicly readable on the firehose.",
        "svg_cards": [
            {
                "title": "Ozone Labelers",
                "sub": "Composable Filtering",
                "b1": "Signed com.atproto.label",
                "b2": "Up to 20 third-party tiers",
                "b3": "Hide, warn, or blur locally",
            },
            {
                "title": "Public Records",
                "sub": "Firehose Visibility",
                "b1": "app.bsky.graph.block public",
                "b2": "Blocklists scraped via API",
                "b3": "Mute lists visible if curated",
            },
            {
                "title": "Private Hygiene",
                "sub": "Stealth Suppression",
                "b1": "Use private single mutes",
                "b2": "Audit subscribed labelers",
                "b3": "Enable logged-out opt-out",
            },
        ],
        "diagram_title": "Bluesky Composable Moderation & Label Hydration Pipeline",
        "diagram_subtitle": "How PDS repositories, independent Ozone labelers, and AppViews merge filtering signals",
        "diagram_steps": [
            {
                "title": "Firehose Event",
                "line1": "PDS emits post or profile",
                "line2": "record via subscribeRepos",
                "metric": "Public IPLD Stream",
            },
            {
                "title": "Ozone Evaluation",
                "line1": "Community moderators & bots",
                "line2": "emit signed label events",
                "metric": "did:plc Signed Tag",
            },
            {
                "title": "AppView Hydration",
                "line1": "Client sends atproto-accept-",
                "line2": "labelers header with DIDs",
                "metric": "Max 20 Labelers",
            },
            {
                "title": "Local Enforcement",
                "line1": "Client applies Hide, Warn,",
                "line2": "or Badge per user rules",
                "metric": "Decoupled Filtering",
            },
        ],
        "diagram_takeaway": "Labelers filter feeds without deleting PDS data, while standard blocks remain public.",
        "faq": [
            {
                "title": "Are Bluesky blocks and mute lists private like on Twitter/X?",
                "description": "Individual muted accounts and muted keywords are stored privately on Bluesky's AppView/PDS backend and are not broadcast in your public repository. However, individual account blocks (app.bsky.graph.block) and shareable Moderation Lists (app.bsky.graph.list) are public AT Protocol records visible to anyone querying the public firehose or third-party blocklist trackers."
            },
            {
                "title": "Can a third-party Ozone labeler delete my posts or ban my account?",
                "description": "No. Third-party labelers only attach metadata labels to posts or DIDs that clients subscribed to that labeler choose to honor. Only your Personal Data Server (PDS) host can take down content from its storage, and only the official Bluesky AppView moderation service can hide content from the default bsky.app interface."
            },
            {
                "title": "How many custom labelers can I subscribe to at once?",
                "description": "Bluesky enforces a protocol header limit of up to 20 subscribed labeler DIDs (including the default Bluesky Moderation Service) per client session via the atproto-accept-labelers HTTP header."
            },
            {
                "title": "Does subscribing to a labeler reveal my identity to the labeler operator?",
                "description": "No direct subscription list is pushed to the labeler operator when you consume labels through Bluesky's AppView proxy, because the AppView hydrates labels on your behalf. However, if you submit a moderation report directly to a third-party labeler, your DID and report payload are sent to that labeler's Ozone instance."
            },
        ],
        "html": """
<p>Most mainstream social platforms fuse content hosting, discovery algorithms, and trust-and-safety enforcement into one opaque corporate black box. When moderation fails, users face an all-or-nothing choice: tolerate spam and coordinated harassment, or leave the network entirely. Bluesky takes a radically different engineering path under the Authenticated Transfer (AT) Protocol by turning moderation into a <strong>composable, client-driven layer</strong> powered by independent <strong>Labelers</strong>, shareable <strong>Moderation Lists</strong>, and the open-source <strong>Ozone</strong> workbench.</p>

<p>Yet composable openness creates counterintuitive privacy traps. Because AT Protocol repositories are public by default, users migrating from X or Instagram routinely leak who they dislike, which communities they police, and which sensitive topics they follow by publishing public block records and shared lists. Understanding the exact distinction between <em>private mutes</em>, <em>public graph blocks</em>, and <em>signed label streams</em> is essential before locking down your Bluesky workspace.</p>

<figure class="my-6"><img src="/posts/bluesky-custom-moderation-labelers-ozone-mutelists-privacy-guide-diagram.svg" alt="Bluesky composable moderation pipeline showing firehose events, Ozone signed labels, AppView hydration, and local client enforcement" width="1200" height="460" /><figcaption>Bluesky separates content storage (PDS) from moderation metadata (Ozone Labelers) and local rendering rules inside your client.</figcaption></figure>

<h2>1. How Bluesky's Stackable Moderation Works Under the Hood</h2>
<p>As detailed in our <a href="/social/bluesky-at-protocol-federated-identity-pds-setup-guide">Bluesky AT Protocol architecture breakdown</a>, user posts and profile records live on a Personal Data Server (PDS) inside signed Merkle Search Trees. When you open the Bluesky app, your client queries an <strong>AppView</strong> (typically <code>api.bsky.app</code>), which indexes posts from the global Relay firehose and hydrates them with replies, likes, and moderation metadata.</p>

<p>Moderation signals enter this pipeline through the <code>com.atproto.label</code> Lexicon. Rather than deleting a post from its author's PDS, a Labeler attaches a small, cryptographically signed JSON assertion to either an account's Decentralized Identifier (<code>did:plc:...</code>) or a specific post URI (<code>at://did:plc:.../app.bsky.feed.post/...</code>). Each label contains:</p>
<ul>
  <li><strong><code>src</code>:</strong> The DID of the Labeler service issuing the judgment.</li>
  <li><strong><code>uri</code> &amp; <code>cid</code>:</strong> The exact account or content hash being labeled.</li>
  <li><strong><code>val</code>:</strong> The label slug (such as <code>porn</code>, <code>spam</code>, <code>impersonation</code>, or custom community tags like <code>ai-slop</code> or <code>crypto-scam</code>).</li>
  <li><strong><code>sig</code>:</strong> A cryptographic signature proving the label originated from the declared Labeler's signing key, preventing spoofing in transit.</li>
</ul>

<p>When your app fetches a timeline or thread, it sends an HTTP header named <code>atproto-accept-labelers</code> listing the DIDs of up to <strong>20 labeler services</strong> you trust. The AppView merges labels from those exact services onto the returned posts, and your app applies your chosen local action: <em>Hide</em> (remove from feed), <em>Warn</em> (blur behind a click-through interstitial), or <em>Show badge</em> (display an informational tag without hiding).</p>

<h2>2. The Public Repository Trap: Mutes vs. Blocks vs. Moderation Lists</h2>
<p>One of the biggest operational security surprises on Bluesky is that <strong>not all safety tools are private</strong>. Unlike <a href="/social/mastodon-fediverse-authorized-fetch-dm-plaintext-security-realities">Mastodon instances where block databases stay inside server Postgres tables</a>, Bluesky stores social graph actions differently depending on which feature you tap:</p>

<table>
  <thead>
    <tr>
      <th>Moderation Feature</th>
      <th>AT Protocol Storage</th>
      <th>Visible on Public Firehose?</th>
      <th>Effect on Target User</th>
      <th>Best Use Case</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Individual Mute</strong></td>
      <td>Private AppView / PDS actor pref</td>
      <td>No (Private)</td>
      <td>Target still sees and replies to your posts; hidden only from you</td>
      <td>Quietly ignoring annoying accounts without triggering retaliation</td>
    </tr>
    <tr>
      <td><strong>Muted Words &amp; Tags</strong></td>
      <td>Private <code>app.bsky.actor.defs#mutedWordsPref</code></td>
      <td>No (Private)</td>
      <td>Filters matching text/hashtags locally in your feeds</td>
      <td>Hiding spoilers, political keywords, or harassment phrases silently</td>
    </tr>
    <tr>
      <td><strong>Individual Block</strong></td>
      <td>Public <code>app.bsky.graph.block</code> record</td>
      <td><strong>Yes (100% Public)</strong></td>
      <td>Detaches thread quotes, hides replies, prevents interaction</td>
      <td>Hard interaction cutoff when public visibility of the block is acceptable</td>
    </tr>
    <tr>
      <td><strong>Moderation List (Mute/Block)</strong></td>
      <td>Public <code>app.bsky.graph.list</code> + <code>listitem</code></td>
      <td><strong>Yes (100% Public)</strong></td>
      <td>Anyone subscribing inherits the list's mute or block rules</td>
      <td>Community-shared anti-spam or bot-farm blocklists</td>
    </tr>
    <tr>
      <td><strong>Ozone Labeler Service</strong></td>
      <td>Dedicated Labeler PDS + WebSocket</td>
      <td><strong>Yes (Signed Labels)</strong></td>
      <td>Applies granular Hide/Warn/Badge tags per subscriber policy</td>
      <td>High-scale, appealable moderation teams and fact-checking groups</td>
    </tr>
  </tbody>
</table>

<p>Notice the privacy implication of public blocks: third-party analytics sites and OSINT scrapers continuously index <code>app.bsky.graph.block</code> commits from the firehose. Anyone can look up your handle on a third-party tracker and inspect a complete list of every account you have blocked—and every account that has blocked you. If blocking an abusive ex-partner, employer, or stalker publicly would escalate conflict, use <strong>Mute Account</strong> rather than <strong>Block Account</strong>, and pair it with thread-gate controls so they cannot hijack your replies.</p>

<h2>3. How Threadgates &amp; Quote Controls Protect Public Conversations</h2>
<p>Because mutes do not stop an unwanted user from replying under your posts for others to see, Bluesky provides cryptographic interaction rules stored alongside posts: <strong>Threadgates</strong> (<code>app.bsky.feed.threadgate</code>) and <strong>Postgates</strong> (<code>app.bsky.feed.postgate</code>).</p>
<ol>
  <li><strong>Restrict Who Can Reply:</strong> When composing a post, tap <em>Anybody can interact</em> above the keyboard and switch replies to <em>Mentioned users</em>, <em>Users you follow</em>, or a specific <em>User list</em>. Even after publishing, you can tap the three-dot menu on your post and select <em>Edit interaction settings</em> to lock down replies retroactively.</li>
  <li><strong>Disable Quote Posts (Postgate):</strong> In the same interaction menu, toggle <strong>Allow quote posts</strong> to <em>Off</em> to prevent hostile accounts from quote-dunking your post into their followers' feeds. If someone already quoted you, open your original post's menu, choose <em>Detach quote</em>, or use <em>Hide reply for everyone</em> to strip abusive sub-threads from public view.</li>
</ol>

<p>Crucially, Threadgates and Postgates are enforced by compliant AppViews and relays. If you run a self-hosted feed or rely solely on mute lists, remember that bad-faith actors on rogue scrapers can still read public posts unless you enable Bluesky's logged-out visibility opt-out—a step that adds a soft <code>!no-unauthenticated</code> label instructing compliant AppViews not to serve your profile to unauthenticated browsers.</p>

<h2>4. Auditing and Configuring Custom Labelers Safely</h2>
<p>Subscribing to community labelers lets you filter AI-generated art, crypto phishing accounts, coordinated <a href="/social/detecting-fake-social-media-accounts-bot-farms-analysis">bot farms</a>, or NSFW media without waiting for Bluesky HQ. However, subscribing blindly to an untrusted labeler carries a real risk: a malicious or compromised labeler could quietly label your rivals or legitimate news outlets as <code>spam</code> with a <em>Hide</em> default, silently censoring your timeline.</p>

<h3>Step-by-Step Labeler Hardening</h3>
<ol>
  <li>Open Bluesky and go to <strong>Settings &rarr; Moderation</strong>.</li>
  <li>Verify <strong>Adult content</strong> and the core <strong>Bluesky Moderation Service</strong> thresholds first; these enforce baseline CSAM, impersonation, and spam protections.</li>
  <li>Review every third-party labeler listed under <em>Advanced &rarr; Labelers</em> (or click a labeler's profile card on Bluesky).</li>
  <li>For every community labeler you subscribe to, set controversial or subjective tags to <strong>Warn</strong> or <strong>Show badge</strong> instead of <strong>Hide</strong> until you verify the operator's accuracy and appeal policy.</li>
  <li>Never exceed the 20-labeler protocol ceiling with redundant lists; Bluesky clients silently drop or reject additions past the limit in <code>atproto-accept-labelers</code>.</li>
</ol>

<h2>5. Inside Ozone: Deploying Independent Community Moderation</h2>
<p><strong>Ozone</strong> is Bluesky's open-source TypeScript moderation console and labeling daemon. Any community, newsroom, or university research team can self-host Ozone on a standard Linux VPS alongside a dedicated Labeler DID. Unlike legacy <a href="/social/threads-fediverse-activitypub-federation-privacy-guide">ActivityPub server moderation</a> where blocking an instance severs communication for every innocent user on that domain, Ozone enables surgical, per-post and per-account labeling:</p>

<ul>
  <li><strong>Dedicated Signing Key:</strong> When initializing an Ozone instance, administrators register a <code>#atproto_labeler</code> service endpoint and public signing key inside the account's <code>did:plc</code> document.</li>
  <li><strong>Automated &amp; Human Triage Queues:</strong> Ozone connects to the firehose or receives user reports via <code>com.atproto.moderation.createReport</code>. Automated classifiers (such as perceptual image hashing or regex phishing detectors) can apply provisional tags, while human moderators review appeals in a shared audit log.</li>
  <li><strong>Label Negation:</strong> If a user successfully appeals a false positive, Ozone issues a signed negation record (<code>neg: true</code>) referencing the exact label value, immediately restoring visibility across all subscribed clients.</li>
</ul>

<h3>Privacy Considerations When Reporting to Third-Party Labelers</h3>
<p>When you tap <em>Report Post</em> in the Bluesky client, the dialog asks <em>Who should receive this report?</em> By default, you can route it to <strong>Bluesky Moderation Service</strong> or to a <strong>subscribed third-party Labeler</strong>. Sending a report directly transmits your account DID, the target URI, and your free-text reason to that third party's Ozone server. Never include private phone numbers, home addresses, or sensitive context in a third-party labeler report unless you know and trust the legal entity operating that Ozone server.</p>

<h2>6. Verification Checklist for Bluesky Moderation Privacy</h2>
<ul>
  <li>Enable <strong>Settings &rarr; Moderation &rarr; Logged-out visibility &rarr; Discourage apps from showing my account to logged-out users</strong> if you want to reduce casual Google/scraper indexing of your profile.</li>
  <li>Audit your existing blocks and Moderation Lists; replace sensitive interpersonal blocks with <strong>Mute Account</strong> + <strong>Threadgate reply limits</strong> so your conflict graph isn't broadcast on public firehose trackers.</li>
  <li>Review <strong>Muted words &amp; tags</strong> and set time-bound expirations or <em>Exclude users you follow</em> where appropriate.</li>
  <li>Audit your subscribed <strong>Labelers</strong> and switch high-false-positive categories from <em>Hide</em> to <em>Show badge</em>.</li>
  <li>Set <strong>Chat settings (Direct Messages)</strong> to <em>People I follow</em> or <em>No one</em> under <em>Chat &rarr; Gear icon</em>, because Bluesky DMs are currently server-hosted rather than end-to-end encrypted.</li>
</ul>

<h2>Frequently Asked Questions</h2>
<h3>Are Bluesky blocks and mute lists private like on Twitter/X?</h3>
<p>Individual mutes and muted words are stored privately and never broadcast on the public firehose. Individual blocks (<code>app.bsky.graph.block</code>) and shareable Moderation Lists, however, are public AT Protocol records that anyone can inspect via API or third-party blocklist trackers.</p>

<h3>Can a third-party Ozone labeler delete my posts or ban my account?</h3>
<p>No. Third-party labelers only emit signed metadata labels evaluated by users who subscribe to that labeler. Only your Personal Data Server (PDS) administrator can remove data from your repository, and only Bluesky's official AppView controls default visibility on <code>bsky.app</code>.</p>

<h3>How many custom labelers can I subscribe to at once?</h3>
<p>The AT Protocol specification limits clients to 20 subscribed labeler DIDs per request via the <code>atproto-accept-labelers</code> header, including Bluesky's built-in moderation service.</p>

<h3>Does subscribing to a labeler reveal my identity to the labeler operator?</h3>
<p>Simply subscribing to and viewing labels through Bluesky's AppView does not publish your follower/subscriber identity to the labeler operator. However, submitting a moderation report directly to a third-party labeler sends your account DID and report details to their Ozone backend.</p>
""",
    },
    {
        "id": 523,
        "slug": "youtube-kids-supervised-accounts-watch-history-algorithm-guardrails",
        "title": "YouTube Supervised Accounts & Family Link Privacy: Locking Search, Shorts Feeds & Ad Personalization (2026)",
        "metaTitle": "YouTube Supervised Accounts & Family Link Privacy Guide (2026)",
        "metaDescription": "Complete privacy and algorithmic guardrail guide for YouTube Kids and Supervised Teen/Tween Accounts: disabling autoplay, locking Watch History, blocking personalized ads, and DNS controls.",
        "metaKeywords": "youtube supervised accounts family link, youtube kids privacy settings, disable youtube shorts autoplay kids, youtube personalized ads off family link, youtube content level explore more",
        "excerpt": "Handing a child a tablet with standard YouTube exposes them to engagement-maximizing Shorts loops and cross-device behavioral profiling—yet YouTube Kids isn't immune to weird autoplay rabbit holes either. Here is how Supervised Experiences, Family Link locks, Watch History pauses, and router DNS work together.",
        "description": "Step-by-step architectural guide to securing YouTube Kids and Google Family Link Supervised Accounts, covering content tiers, search locks, ad personalization bans, and network-level guardrails.",
        "publishedAt": "2026-12-03T04:50:00.000Z",
        "updatedAt": "2026-12-03T04:50:00.000Z",
        "category": CATEGORY,
        "tags": ["YouTube", "Family Link", "Parental Controls", "Privacy", "Google"],
        "author": ADITYA,
        "altImage": "Diagram comparing YouTube Kids Approved Content Only, Supervised Explore, and standard teen accounts with Family Link and DNS guardrails",
        "svg_badge": "FAMILY LINK PRIVACY",
        "svg_title_1": "YouTube Supervised Modes",
        "svg_title_2": "& Algorithm Guardrails",
        "svg_sub_1": "Locking search, Shorts rabbit holes, watch-history profiling, and ad",
        "svg_sub_2": "personalization across YouTube Kids and Google Family Link accounts.",
        "svg_cards": [
            {
                "title": "Content Tiers",
                "sub": "Whitelists vs Filters",
                "b1": "Approved Content Only safest",
                "b2": "Explore (9+) vs Most of YT",
                "b3": "Disable Search in YT Kids",
            },
            {
                "title": "Data & Ad Limits",
                "sub": "COPPA & Teen Rules",
                "b1": "Zero personalized ads under 13",
                "b2": "Pause Watch & Search History",
                "b3": "Strip ?si= share trackers",
            },
            {
                "title": "Hard Guardrails",
                "sub": "Device & DNS Locks",
                "b1": "Block Incognito & guest sign-in",
                "b2": "Enforce Strict Restricted DNS",
                "b3": "Separate smart TV profiles",
            },
        ],
        "diagram_title": "YouTube Supervised Account & Family Link Enforcement Architecture",
        "diagram_subtitle": "How Google account age tiers, Watch History controls, and DNS Restricted Mode prevent bypasses",
        "diagram_steps": [
            {
                "title": "Family Link Anchor",
                "line1": "Managed Google account pins",
                "line2": "device to supervised policy",
                "metric": "No Guest/Incognito",
            },
            {
                "title": "Tiered Catalog",
                "line1": "Select Approved Content Only",
                "line2": "or Supervised Explore (9+)",
                "metric": "Blocks Algorithmic Drift",
            },
            {
                "title": "History & Ad Lock",
                "line1": "Pause Watch History & purge",
                "line2": "existing behavioral profile",
                "metric": "Zero Personalization",
            },
            {
                "title": "Network Backstop",
                "line1": "Enforce YouTube Restricted",
                "line2": "Mode via NextDNS / AdGuard",
                "metric": "Blocks Unmanaged TVs",
            },
        ],
        "diagram_takeaway": "App-level locks fail on shared TVs unless paired with DNS Restricted Mode and paused history.",
        "faq": [
            {
                "title": "Does YouTube show personalized ads on YouTube Kids or Supervised Accounts?",
                "description": "Google prohibits personalized ad targeting on YouTube Kids and on accounts for children under the local digital consent age (typically 13 in the US/India, higher in some EU states). Contextual ads based only on the video being watched still appear unless you hold YouTube Premium."
            },
            {
                "title": "What is the difference between YouTube Kids 'Approved Content Only' and 'Explore'?",
                "description": "Approved Content Only restricts the child strictly to channels, collections, and videos you manually whitelist—Search is disabled completely and algorithmic recommendations outside your whitelist cannot surface. Explore is a Supervised Experience inside the main YouTube app for ages 9+ that uses automated classifiers and human review to filter out mature videos, but still allows algorithmic suggestions and Shorts."
            },
            {
                "title": "Can a child bypass Family Link YouTube settings by logging out on a browser or Smart TV?",
                "description": "Yes, if unmanaged guest browsers or living-room Smart TVs allow signed-out playback. To prevent logged-out bypasses, lock signed-out YouTube on browsers/TVs using DNS-level YouTube Strict Restricted Mode via NextDNS, ControlD, or AdGuard Home."
            },
            {
                "title": "Does pausing Watch History stop YouTube Shorts from appearing?",
                "description": "Pausing Watch History stops YouTube from building a personalized home-feed and recommendation model, which significantly shrinks engagement-loop rabbit holes. However, the Shorts shelf still appears in standard Supervised tiers unless you use Approved Content Only in YouTube Kids."
            },
        ],
        "html": """
<p>Parents trying to configure safe viewing on YouTube quickly hit a confusing split between two different products: the standalone <strong>YouTube Kids</strong> app and <strong>Supervised Experiences</strong> inside the main YouTube app managed through <strong>Google Family Link</strong>. Worse, even when you pick a kid-friendly preset, leaving Search, Autoplay, and Watch History enabled lets YouTube's recommendation neural network pull children toward hyper-stimulating Shorts loops, unboxing channels, and clickbait.</p>

<p>On top of content safety, every watch event feeds behavioral telemetry into Google's account graph unless you understand which data flags are disabled by default for under-13 accounts and which ones silently activate once a child crosses into teen supervision. Here is how to lock down YouTube Kids and Supervised Accounts at both the account layer and the network layer.</p>

<figure class="my-6"><img src="/posts/youtube-kids-supervised-accounts-watch-history-algorithm-guardrails-diagram.svg" alt="YouTube Supervised Account and Family Link enforcement diagram showing Family Link anchor, tiered catalog, watch history lock, and DNS Restricted Mode" width="1200" height="460" /><figcaption>Combining Family Link account locks, paused Watch History, and DNS Restricted Mode eliminates both algorithmic drift and logged-out Smart TV bypasses.</figcaption></figure>

<h2>1. YouTube Kids vs. Supervised Accounts: Choosing the Right Architecture</h2>
<p>Google divides minor viewing into distinct enforcement engines depending on whether the child uses the dedicated YouTube Kids container or a Family Link–supervised Google Account inside standard YouTube:</p>

<table>
  <thead>
    <tr>
      <th>Setting / Tier</th>
      <th>Target Age</th>
      <th>Search Behavior</th>
      <th>Shorts &amp; Comments</th>
      <th>Recommendation Engine</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>YT Kids: Preschool (Ages 4 &amp; under)</strong></td>
      <td>0–4</td>
      <td>Optional (Turn Off recommended)</td>
      <td>No comments; curated short clips only</td>
      <td>Strictly curated early-childhood subset</td>
    </tr>
    <tr>
      <td><strong>YT Kids: Approved Content Only</strong></td>
      <td>Any (Safest)</td>
      <td><strong>Disabled permanently</strong></td>
      <td>No comments; zero unapproved Shorts</td>
      <td><strong>Zero external recommendations</strong> (Whitelist only)</td>
    </tr>
    <tr>
      <td><strong>YT Kids: Older (Ages 9–12)</strong></td>
      <td>9–12</td>
      <td>Enabled by default (Lockable)</td>
      <td>No comments; wider vlogs &amp; gaming</td>
      <td>Automated + human-vetted kids index</td>
    </tr>
    <tr>
      <td><strong>Main YouTube: Explore</strong></td>
      <td>9+</td>
      <td>Full filtered search</td>
      <td>Comments disabled; Shorts enabled</td>
      <td>Main YouTube recommender with mature filter</td>
    </tr>
    <tr>
      <td><strong>Main YouTube: Explore More</strong></td>
      <td>13+ / Tweens</td>
      <td>Expanded filtered search</td>
      <td>Read-only comments; Shorts enabled</td>
      <td>Broad catalog excluding 18+ flagged videos</td>
    </tr>
    <tr>
      <td><strong>Main YouTube: Most of YouTube</strong></td>
      <td>Teens</td>
      <td>Nearly unrestricted</td>
      <td>Comments &amp; live chat vary by age</td>
      <td>Full engagement algorithm (Watch History active)</td>
    </tr>
  </tbody>
</table>

<p>From a privacy and attention-hygiene standpoint, <strong>Approved Content Only</strong> inside YouTube Kids is the only tier that completely neutralizes algorithmic rabbit holes. Every other tier relies on automated classifiers to keep borderline content out of the recommendation carousel—and classifiers routinely lag behind new trends.</p>

<h2>2. Locking Down YouTube Kids Against Search &amp; Autoplay Drift</h2>
<p>If you set up YouTube Kids for a younger child, never leave the default onboarding configuration untouched. Walk through these exact controls on the parent-unlocked screen:</p>
<ol>
  <li>Open <strong>YouTube Kids &rarr; Lock icon (bottom corner)</strong> and enter your custom parent passcode (avoid the default multiplication problem, which older kids solve in seconds).</li>
  <li>Tap <strong>Settings &rarr; [Child's Profile] &rarr; Content settings &rarr; Edit</strong>.</li>
  <li>Switch from <em>Younger/Older</em> to <strong>Approve content yourself</strong>. Manually whitelist high-quality science, coding, documentary, or educational channels (such as PBS Kids, SciShow Kids, or National Geographic Kids).</li>
  <li>Scroll down inside the profile settings and toggle <strong>Search</strong> to <strong>Off</strong> (automatically forced off in Approved Content Only) and toggle <strong>Autoplay</strong> to <strong>Off</strong> so the app stops chaining videos indefinitely.</li>
  <li>Tap <strong>Clear history</strong> and <strong>Pause watch history</strong> inside the same parent settings page so YouTube stops ranking suggested thumbnails inside the home row based on a single accidental tap.</li>
</ol>

<h2>3. Configuring Supervised Accounts &amp; Teen Supervision via Family Link</h2>
<p>Once a child outgrows YouTube Kids, Family Link lets parents manage a Supervised Experience inside the regular YouTube app—including the newer Teen Supervision linking mode where teens retain autonomy while parents see channel/upload notifications and shared insight dashboards.</p>

<h3>Step-by-Step Family Link YouTube Lockdown</h3>
<ol>
  <li>Open the <strong>Google Family Link</strong> app on the parent device and select the child's profile.</li>
  <li>Tap <strong>Controls &rarr; Content restrictions &rarr; YouTube</strong>.</li>
  <li>Select the lowest viable tier—<strong>Explore</strong> for tweens—and avoid <em>Most of YouTube</em> until the teen demonstrates digital literacy.</li>
  <li>Enable <strong>Block adding other accounts</strong> under <em>Family Link &rarr; Controls &rarr; Signed-in devices</em> and disable <strong>Guest mode</strong> on Android tablets and Chromebooks so the child cannot switch to an unsupervised personal Gmail account.</li>
  <li>On the child's YouTube app, open <strong>Settings &rarr; General</strong> and disable <strong>Playback in feeds</strong> (prevents silent autoplay previews while scrolling) and <strong>Remind me to take a break</strong> (set to 30–45 minutes) plus <strong>Remind me when it's bedtime</strong>.</li>
</ol>

<p>Note a critical limitation: Supervised Experiences restrict <em>Watch History</em> and <em>Search</em> differently than adult accounts. Under COPPA and global child-privacy rules, Google prohibits personalized advertising on supervised child accounts under the age of digital consent, disables Watch History by default on certain regional under-13 profiles, and blocks third-party tracking pixels inside YouTube Kids. Once a child turns 13 (or crosses local consent age) and graduates their account out of mandatory supervision, Google prompts them to manage their own settings—at which point personalized ads and full behavioral profiling turn back on unless explicitly paused.</p>

<h2>4. Watch History, My Activity &amp; Algorithmic Reset</h2>
<p>Even on a supervised teen account where personalization is active, leaving Watch History running indefinitely builds an entrenched profile that traps the viewer in narrow recommendation loops. As we cover in our <a href="/social/youtube-watch-history-algorithmic-recommendation-reset">YouTube algorithmic reset guide</a> and <a href="/social/google-my-activity-youtube-history-auto-delete-automation">Google My Activity auto-delete walkthrough</a>, pausing or aggressively pruning Watch History changes how the feed behaves:</p>

<ul>
  <li><strong>Turn Off YouTube History:</strong> Go to <code>myactivity.google.com/product/youtube</code> (logged into the child or teen account), tap <strong>Saving your YouTube History</strong>, and toggle it <strong>Off</strong>. With Watch History off, YouTube's Home tab clears its endless personalized recommendation wall and displays only search bar and subscribed channels!</li>
  <li><strong>Enable 3-Month Auto-Delete:</strong> If the teen prefers keeping Watch History on for sync across devices, set <strong>Auto-delete</strong> to <strong>3 months</strong> so transient interests don't permanently skew future recommendations.</li>
  <li><strong>Disable Personalized Ads (13+ Accounts):</strong> Visit <code>myadcenter.google.com</code> and toggle <strong>Personalized ads</strong> to <strong>Off</strong>. Combine this with the brand-account separation practices in our <a href="/social/youtube-ad-tracking-brand-accounts-sponsor-privacy-isolation">YouTube privacy isolation guide</a> if teens maintain creator channels.</li>
</ul>

<h2>5. Closing the Smart TV, Incognito &amp; Web Browser Bypass Loopholes</h2>
<p>App-level controls in Family Link only govern signed-in sessions on managed phones and tablets. The most common bypass happens in three places: a living-room Smart TV logged into a parent's YouTube profile, a browser Incognito window, or a third-party app opening an embedded WebView.</p>

<p>You can close every one of these loopholes simultaneously at the DNS layer. Services covered in our <a href="/apps/best-privacy-dns-parental-control-dashboard-apps-nextdns-controld-adguard-home">NextDNS, ControlD, and AdGuard Home guide</a> support <strong>YouTube Restricted Mode</strong> via DNS CNAME rewriting:</p>
<ul>
  <li><strong>Strict vs. Moderate Restricted Mode:</strong> Pointing <code>www.youtube.com</code>, <code>m.youtube.com</code>, and <code>youtubei.googleapis.com</code> to <code>restrict.youtube.com</code> (Strict) or <code>restrictmoderate.youtube.com</code> (Moderate) forces every browser, Smart TV, and game console on your home Wi-Fi into Restricted Mode—even when signed out or in Incognito!</li>
  <li><strong>Block YouTube Shorts / Comments via SafeSearch Controls:</strong> In NextDNS (<em>Parental Control &rarr; Settings</em>) or AdGuard Home (<em>Filters &rarr; DNS Rewrites</em>), enable <strong>YouTube Restricted Mode</strong> and pair it with SafeSearch enforcement on Google and Bing.</li>
  <li><strong>Lock Smart TV Profiles with a PIN:</strong> On Google TV, Apple TV, and Samsung/LG YouTube apps, turn on <strong>Parent Code / Profile Lock</strong> or create a dedicated <em>Kids</em> profile on the TV app so kids cannot open the parent's algorithm or search history on the big screen.</li>
</ul>

<h2>6. Third-Party App Embeds, Link Tracking &amp; Telemetry Hygiene</h2>
<p>Even when a child never opens the main YouTube app, embedded YouTube players inside messaging apps, Discord, Roblox forums, or school portals load <code>youtube-nocookie.com</code> or standard <code>youtube.com/embed</code> frames. Standard embeds still log playback events to Google's cookie jar if the browser holds an active Google session.</p>
<ul>
  <li><strong>Separate Browser Profiles on Desktop:</strong> On Windows, macOS, or Chromebooks, never leave a parent's Google account signed into the default browser profile on a shared family PC. Create a dedicated managed Chrome profile tied to the child's Family Link Google Account with <em>Allow guest mode</em> disabled via Chrome Enterprise/Family Link policy.</li>
  <li><strong>Strip <code>?si=</code> Tracking Parameters on Shared Links:</strong> Every time someone shares a YouTube video from mobile, YouTube appends a unique <code>?si=</code> source identifier that links the sharer's account graph to whoever clicks the link. Teach teens to strip everything from <code>?si=</code> onward before pasting URLs into group chats.</li>
  <li><strong>Review Connected Third-Party Apps:</strong> Inside <code>myaccount.google.com/permissions</code>, audit whether games, TV boxes, or smart speakers hold OAuth tokens granting access to YouTube watch history or playlists, and revoke stale entries quarterly.</li>
</ul>

<h2>7. Verification Checklist for Family YouTube Privacy</h2>
<ul>
  <li>Confirm younger kids use <strong>YouTube Kids &rarr; Approved Content Only</strong> with <strong>Search Off</strong> and <strong>Autoplay Off</strong>.</li>
  <li>Verify Family Link sets main YouTube to <strong>Explore</strong> (not <em>Most of YouTube</em>) and blocks secondary account logins or Guest Mode.</li>
  <li>Confirm <strong>YouTube Watch History</strong> is paused (or set to 3-month auto-delete) and <strong>My Ad Center</strong> personalization is turned off for 13+ teens.</li>
  <li>Enforce <strong>DNS-level YouTube Restricted Mode</strong> on your router or NextDNS profile so Smart TVs and browsers cannot bypass supervision while signed out.</li>
</ul>

<h2>Frequently Asked Questions</h2>
<h3>Does YouTube show personalized ads on YouTube Kids or Supervised Accounts?</h3>
<p>No personalized behavioral ads are served on YouTube Kids or on supervised accounts below the local digital consent age. Contextual ads tied solely to the current video may still appear without YouTube Premium.</p>

<h3>What is the difference between YouTube Kids 'Approved Content Only' and 'Explore'?</h3>
<p>Approved Content Only disables search and external algorithmic recommendations completely, allowing playback exclusively from channels and videos you manually whitelist. Explore runs inside the main YouTube app for ages 9+ and relies on automated and human filtering over a much broader catalog that includes Shorts.</p>

<h3>Can a child bypass Family Link YouTube settings by logging out on a browser or Smart TV?</h3>
<p>Yes—signed-out sessions on browsers, game consoles, and Smart TVs ignore Family Link account policies. Enforcing YouTube Restricted Mode at the router/DNS level via NextDNS, ControlD, or AdGuard Home closes that gap across every device on your network.</p>

<h3>Does pausing Watch History stop YouTube Shorts from appearing?</h3>
<p>Pausing Watch History stops YouTube from building a personalized algorithmic Home feed and shrinks recommendation rabbit holes, though Shorts remain accessible in main YouTube tiers unless you restrict the device to YouTube Kids in Approved Content Only mode.</p>
""",
    },
    {
        "id": 524,
        "slug": "whatsapp-chat-lock-secret-code-biometric-folder-forensics-guide",
        "title": "WhatsApp Chat Lock & Secret Code Hardening: Hiding Sensitive Threads vs Notification & Backup Leaks (2026)",
        "metaTitle": "WhatsApp Chat Lock & Secret Code Hardening Guide (2026)",
        "metaDescription": "Forensic breakdown of WhatsApp Chat Lock and Secret Code: how Locked Chats work, why linked devices, Google Drive backups, media gallery saves, and notification previews still leak secrets.",
        "metaKeywords": "whatsapp chat lock secret code, hide locked chats whatsapp, whatsapp chat lock bypasses, whatsapp notification preview leak, whatsapp secret code forensics",
        "excerpt": "WhatsApp's Chat Lock and Secret Code hide sensitive threads behind biometrics or a custom emoji passphrase—but they do not encrypt those threads with a separate key. Media saved to your gallery, unencrypted backups, linked desktop clients, and OS notification history can still expose them unless hardened.",
        "description": "Security and forensic audit of WhatsApp Chat Lock and Secret Code, analyzing OS notification leaks, linked device synchronization gaps, media gallery exports, and E2EE backup locks.",
        "publishedAt": "2026-12-03T05:20:00.000Z",
        "updatedAt": "2026-12-03T05:20:00.000Z",
        "category": CATEGORY,
        "tags": ["WhatsApp", "Chat Lock", "Privacy", "Forensics", "Mobile Security"],
        "author": DEEPAK,
        "altImage": "Diagram illustrating WhatsApp Chat Lock and Secret Code UI hiding versus underlying msgstore database, notification logs, and linked devices",
        "svg_badge": "WHATSAPP FORENSICS",
        "svg_title_1": "WhatsApp Chat Lock &",
        "svg_title_2": "Secret Code Leak Audit",
        "svg_sub_1": "Why hiding Locked Chats behind a Secret Code fails if linked laptops,",
        "svg_sub_2": "media auto-downloads, notification logs, or plain backups stay exposed.",
        "svg_cards": [
            {
                "title": "Chat Lock Scope",
                "sub": "UI-Layer Gating",
                "b1": "Moves thread to Locked folder",
                "b2": "Hides folder via Secret Code",
                "b3": "Masks lockscreen snippet text",
            },
            {
                "title": "Where Secrets Leak",
                "sub": "Bypass Vectors",
                "b1": "Same msgstore.db SQLite file",
                "b2": "WhatsApp Web / Desktop sync",
                "b3": "Camera Roll & plain backups",
            },
            {
                "title": "Full Hardening",
                "sub": "Defense in Depth",
                "b1": "Enable E2EE 64-digit backups",
                "b2": "Disable Media Visibility",
                "b3": "Use Android Private Space",
            },
        ],
        "diagram_title": "WhatsApp Chat Lock Architecture vs. Residual Forensic Leak Paths",
        "diagram_subtitle": "UI Secret Code hiding vs. persistent database, media, and multi-device sync surfaces",
        "diagram_steps": [
            {
                "title": "Secret Code Gate",
                "line1": "Hides Locked Chats drawer",
                "line2": "until passphrase typed",
                "metric": "UI Obfuscation Only",
            },
            {
                "title": "Local SQLite DB",
                "line1": "Messages remain inside",
                "line2": "shared msgstore.db container",
                "metric": "Same Device Key",
            },
            {
                "title": "Leak Channels",
                "line1": "Media Gallery, Linked PC,",
                "line2": "and plaintext cloud backup",
                "metric": "4 Bypass Surfaces",
            },
            {
                "title": "True Isolation",
                "line1": "64-digit E2EE backup +",
                "line2": "Private Space / Secure Folder",
                "metric": "Key-Separated Vault",
            },
        ],
        "diagram_takeaway": "Chat Lock blocks casual snooping only—also encrypt backups, media, and linked desktops.",
        "faq": [
            {
                "title": "Does WhatsApp Chat Lock encrypt locked messages with a separate key from normal chats?",
                "description": "No. Chat Lock is an application-level access control and UI-hiding layer. Locked threads are still stored inside the same WhatsApp application sandbox and msgstore database encrypted by your device's file-based encryption and WhatsApp's app keys—they do not receive an independent cryptographic key derived from your Secret Code."
            },
            {
                "title": "Do locked chats stay hidden on WhatsApp Web and WhatsApp Desktop?",
                "description": "Historically, Chat Lock applied only to your primary phone, meaning locked threads remained visible in plain sight on linked computers. While Meta has rolled out locked-chat support across companion devices, you must verify on every linked WhatsApp Web, Mac, or Windows client whether locked threads are synced or require separate locking."
            },
            {
                "title": "Can someone still tell I have Locked Chats if I turn on Hide Locked Chats?",
                "description": "Enabling Hide Locked Chats removes the Locked Chats folder from the top of your chat list so it only appears when you type your Secret Code into the search bar. However, incoming call alerts from locked contacts, media saved to your phone gallery, or an accidental tap on a system notification banner can still reveal activity if not disabled."
            },
            {
                "title": "What happens if I forget my WhatsApp Secret Code?",
                "description": "If you forget your Secret Code and lose biometric fallback, you cannot bypass the Secret Code without clearing your locked chats. Inside Settings > Privacy > Chat lock, tapping 'Unlock and clear locked chats' removes the Secret Code by permanently wiping the messages and media inside every locked thread."
            },
        ],
        "html": """
<p>WhatsApp's <strong>Chat Lock</strong> and <strong>Secret Code</strong> features were designed to solve a practical human problem: handing an unlocked phone to a colleague, friend, or family member without exposing confidential personal, medical, or journalistic conversations. Turning on <em>Hide Locked Chats</em> removes the Locked Chats folder from the top of your inbox completely, surfacing it only when you type a custom word or emoji string into WhatsApp's search bar.</p>

<p>From a security engineering perspective, however, users routinely overestimate what Chat Lock protects. Chat Lock is an <strong>application-level UI gate</strong>, not an independent encrypted vault. If you treat a Secret Code as tamper-proof forensic storage while leaving cloud backups unencrypted, media auto-saving to your camera roll, or WhatsApp Desktop open on a shared laptop, your hidden chats leak across four distinct surfaces.</p>

<figure class="my-6"><img src="/posts/whatsapp-chat-lock-secret-code-biometric-folder-forensics-guide-diagram.svg" alt="WhatsApp Chat Lock architecture diagram showing UI Secret Code gate, shared msgstore SQLite database, four leak surfaces, and Private Space isolation" width="1200" height="460" /><figcaption>Secret Code hides the UI entry point, but messages still share WhatsApp's local database, media paths, and backup pipelines unless explicitly isolated.</figcaption></figure>

<h2>1. How Chat Lock &amp; Secret Code Work Internationally &amp; Locally</h2>
<p>When you open a 1-on-1 or group chat, tap the contact/group header, and toggle <strong>Chat lock</strong>, WhatsApp moves that thread's UI pointer out of the main <code>Chats</code> list into a gated container authenticated via Face ID, Touch ID, Android BiometricPrompt, or device PIN. Adding a <strong>Secret Code</strong> (under <em>Locked Chats &rarr; Settings icon &rarr; Secret Code</em>) replaces the visible <em>Locked Chats</em> banner at the top of your inbox with an invisible search-bar trigger.</p>

<p>Under the hood, three critical properties govern how this works:</p>
<ul>
  <li><strong>Shared Storage Container:</strong> Locked chats remain inside WhatsApp's standard local SQLite database (<code>msgstore.db</code> on iOS/Android) alongside unlocked threads. Anyone with forensic extraction access to an unlocked OS session or an unencrypted backup parses locked and unlocked threads using the exact same database schema.</li>
  <li><strong>Notification Masking:</strong> By default, incoming notifications from locked chats collapse sender names and message bodies into a generic <em>"WhatsApp: 1 new message"</em> banner. However, incoming <strong>WhatsApp voice/video calls</strong> from a locked contact still ring and display on your lock screen unless you also silence calls or lock the contact.</li>
  <li><strong>Remote Reset Safety Valve:</strong> If you forget your Secret Code, <em>Settings &rarr; Privacy &rarr; Chat lock &rarr; Unlock and clear locked chats</em> deletes the locked threads rather than letting you reset the code and read them—protecting against brute-force guessing by someone who temporarily holds your unlocked phone.</li>
</ul>

<h2>2. The Five Residual Leak Vectors That Bypass Secret Code</h2>
<p>Even with a strong emoji-and-alphanumeric Secret Code, sensitive threads routinely expose themselves through peripheral OS and sync features:</p>

<table>
  <thead>
    <tr>
      <th>Leak Surface</th>
      <th>Why Secret Code Fails to Stop It</th>
      <th>Exact Remediation Setting</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Phone Gallery / Camera Roll</strong></td>
      <td>Photos &amp; videos auto-saved to DCIM/Photos bypass WhatsApp's app lock</td>
      <td>Chat Info &rarr; <strong>Media visibility &rarr; No</strong> (Android) / <em>Save to Photos &rarr; Never</em> (iOS)</td>
    </tr>
    <tr>
      <td><strong>Linked Devices (Web / Desktop)</strong></td>
      <td>Companion clients historically showed locked chats in the main inbox</td>
      <td>Review <em>Linked Devices</em>; log out untrusted browsers; enable Desktop App Lock</td>
    </tr>
    <tr>
      <td><strong>Unencrypted Cloud Backups</strong></td>
      <td>Google Drive / iCloud plain backups store locked chats readable to cloud keys</td>
      <td>Enable <strong>End-to-end encrypted backup</strong> with a 64-digit hex key or password</td>
    </tr>
    <tr>
      <td><strong>OS Notification History</strong></td>
      <td>Android Notification History or watch mirrors may log alert timestamps/metadata</td>
      <td>Disable Android <em>Notification history</em>; exclude WhatsApp from smartwatch sync</td>
    </tr>
    <tr>
      <td><strong>WhatsApp In-App Search &amp; Calls</strong></td>
      <td>Typing contact name in search won't show chat, but call logs still surface contact</td>
      <td>Use <a href="/social/whatsapp-disappearing-messages-forensic-storage-remnants">Disappearing Messages</a> + restrict calls via Privacy settings</td>
    </tr>
  </tbody>
</table>

<h2>3. Step-by-Step Hardening for Chat Lock &amp; Secret Code</h2>
<p>To convert WhatsApp Chat Lock from simple casual hiding into a coherent defense against snooping, apply these settings in order:</p>

<h3>Step 1: Enforce Secret Code Without Biometric Bypass</h3>
<ol>
  <li>Lock the target thread via <em>Contact Info &rarr; Chat lock</em>.</li>
  <li>Swipe down on the main Chats tab to reveal <strong>Locked chats</strong>, unlock it, and tap the <strong>Settings</strong> gear/three-dot menu in the upper right.</li>
  <li>Tap <strong>Secret code &rarr; Create secret code</strong>. Choose a non-obvious string (avoid birthdates or single common words; mixing a symbol or emoji breaks shoulder-surfing guesses).</li>
  <li>Toggle <strong>Hide locked chats</strong> to <strong>On</strong>. Confirm the banner disappears from the main inbox.</li>
  <li><em>Crucial caveat:</em> If a device coercer or spouse knows your phone passcode or can press your finger to the sensor while you sleep, biometric unlock still opens the folder once surfaced. Keep your phone's OS unlock passcode distinct and strong.</li>
</ol>

<h3>Step 2: Cut Off Gallery &amp; Media Exports</h3>
<p>Open each locked thread &rarr; tap the contact/group name &rarr; <strong>Media visibility</strong> (Android) &rarr; select <strong>No</strong>. On iPhone, go to <strong>Save to Photos &rarr; Never</strong>. Also go to global <strong>Settings &rarr; Storage and data &rarr; Media auto-download</strong> and disable automatic downloads on Mobile Data and Wi-Fi so sensitive attachments aren't pre-cached in background folders.</p>

<h3>Step 3: Encrypt Cloud Backups End-to-End</h3>
<p>Unlocked iCloud or Google Drive backups render Chat Lock pointless if someone accesses your cloud account or compels cloud disclosure. Follow our <a href="/social/whatsapp-passkeys-encrypted-cloud-backups-64-digit-key-guide">WhatsApp 64-digit E2EE backup guide</a> via <strong>Settings &rarr; Chats &rarr; Chat backup &rarr; End-to-end encrypted backup &rarr; Turn on</strong>. Store the 64-digit key inside an offline password manager rather than in Google Keep or Apple Notes.</p>

<h3>Step 4: Audit Linked Devices, Chat Exports &amp; App Lock</h3>
<p>Open <strong>Settings &rarr; Linked devices</strong> and terminate any desktop, tablet, or browser session you do not physically control at all times. Enable global <strong>Settings &rarr; Privacy &rarr; App lock</strong> (Face ID / Fingerprint) with <em>Immediately</em> timeout as a second perimeter, and review the core defenses in our <a href="/social/whatsapp-privacy-settings-you-must-turn-on-now">critical WhatsApp privacy checklist</a>.</p>

<p>Inside each sensitive locked thread, also enable <strong>Advanced Chat Privacy</strong> (available inside the chat info screen) to block participants from exporting the chat transcript, auto-downloading media to their own device galleries, or invoking <code>@Meta AI</code> inside the thread. Keep in mind that if you migrate to a new phone using WhatsApp's QR-based <em>Transfer Chats</em> tool rather than cloud backup, locked-chat flags and Secret Code settings may require re-verification on the destination phone—audit your Locked Chats drawer immediately after any phone migration.</p>

<h2>4. OS-Level Metadata Leaks: Notification History, Spotlight &amp; SQLite Caches</h2>
<p>Even if nobody touches your WhatsApp app directly, modern mobile operating systems index app content outside the app's UI lock:</p>
<ul>
  <li><strong>Android Notification History &amp; Listener Apps:</strong> Android 11+ ships a built-in <em>Notification history</em> buffer (<em>Settings &rarr; Notifications &rarr; Notification history</em>). While WhatsApp's Chat Lock collapses locked-chat banner text to <em>"1 new message"</em>, timestamps and generic alert counts still log there—and any third-party smartwatch companion app, launcher widget, or accessibility tool holding <code>NotificationListenerService</code> permission records every arrival timestamp.</li>
  <li><strong>iOS Siri &amp; Spotlight Indexing:</strong> On iPhone, iOS builds system search indexes and Siri suggestions from app interactions unless restricted. Go to <strong>Settings &rarr; Apps &rarr; WhatsApp &rarr; Search</strong> (or <em>Siri &amp; Search</em>) and toggle <strong>Learn from this App</strong>, <strong>Show Content in Search</strong>, and <strong>Suggest App</strong> to <strong>Off</strong> so contact frequencies and thread hints don't surface in Spotlight pull-downs.</li>
  <li><strong>SQLite Write-Ahead Logs (WAL) &amp; Thumbnail Remnants:</strong> Deleting a message inside a locked chat marks pages free inside SQLite until vacuumed, meaning unvacuumed WAL frames and encrypted thumbnail caches in WhatsApp's private sandbox can persist briefly on disk. Combining Chat Lock with short <a href="/social/whatsapp-disappearing-messages-forensic-storage-remnants">Disappearing Messages timers (24 hours)</a> and periodic storage cleanup shrinks what sits on flash storage at any moment.</li>
</ul>

<h2>5. When You Need True Key Separation: Android Private Space vs. Chat Lock</h2>
<p>If your threat model includes physical device seizure, invasive inspection by someone who knows your main phone PIN, or forensic scrutiny, WhatsApp Chat Lock is the wrong primitive. Because Chat Lock lives inside your primary user profile, any forensic dump of the unlocked profile captures the entire WhatsApp directory.</p>

<p>Instead, on Android 15+ devices, isolate sensitive messaging inside <a href="/tech/android-private-space-secondary-user-encryption-keys-isolation-explained">Android Private Space</a> (or Samsung Secure Folder). Private Space creates a separate Android user ID (UID) with <strong>distinct file-based encryption keys</strong> tied to a separate lock screen PIN/pattern. When Private Space is locked, its apps are completely stopped, notifications are suppressed at the kernel/OS boundary, and its <code>msgstore</code> directory stays encrypted at rest even while your main phone is unlocked and in someone else's hands.</p>

<h2>6. Verification Checklist</h2>
<ul>
  <li>Confirm <strong>Hide locked chats</strong> is enabled and your <strong>Secret code</strong> is required to reveal the folder in WhatsApp search.</li>
  <li>Verify <strong>Media visibility / Save to Photos</strong> is turned <strong>Off</strong> inside every locked thread.</li>
  <li>Confirm <strong>End-to-end encrypted backup</strong> is active with a 64-digit hex key (or turn backups Off entirely and rely on local-only ephemeral timers).</li>
  <li>Remove untrusted laptops/browsers from <strong>Linked devices</strong> and disable smartwatch notification mirroring for WhatsApp.</li>
</ul>

<h2>Frequently Asked Questions</h2>
<h3>Does WhatsApp Chat Lock encrypt locked messages with a separate key from normal chats?</h3>
<p>No. Chat Lock is a UI and authentication wrapper inside the standard WhatsApp app. Locked threads remain inside the same local database container as unlocked chats and rely on your device's normal storage encryption.</p>

<h3>Do locked chats stay hidden on WhatsApp Web and WhatsApp Desktop?</h3>
<p>Not automatically across older or unconfigured companion sessions. Always verify each linked desktop/web client individually and log out any device that is shared or lacks its own OS lock screen.</p>

<h3>Can someone still tell I have Locked Chats if I turn on Hide Locked Chats?</h3>
<p>The Locked Chats banner disappears from your inbox, but incoming voice/video calls from locked contacts, smartwatch alert mirrors, or auto-saved gallery images can still expose activity unless disabled.</p>

<h3>What happens if I forget my WhatsApp Secret Code?</h3>
<p>You cannot recover a forgotten Secret Code without wiping those threads. Inside <em>Settings &rarr; Privacy &rarr; Chat lock</em>, tapping <em>Unlock and clear locked chats</em> deletes all messages and media inside locked threads and resets the feature.</p>
""",
    },
    {
        "id": 525,
        "slug": "strava-segment-flybys-group-activity-privacy-radius-trimming-guide",
        "title": "Strava Flybys, Metro Data & Group Activity Matching: Stopping Home Radius Inference & Stalking (2026)",
        "metaTitle": "Strava Flybys, Group Matching & Radius Trimming Guide (2026)",
        "metaDescription": "Technical privacy audit for Strava: disabling Group Activity matching and Flybys, offsetting static Map Visibility radius circles so attackers cannot triangulate your front door, and stripping GPX timestamps.",
        "metaKeywords": "strava map visibility radius center, strava flybys privacy, strava group activity matching off, strava hide start end points, strava home address triangulation",
        "excerpt": "Hiding a 500-meter circle around your house on Strava is trivial to defeat if every single run enters and exits that circle along the exact same direction, or if Group Activity matching links you to a training partner whose map isn't hidden. Here is how attackers triangulate home addresses on Strava and how to lock down every vector.",
        "description": "Deep geolocation privacy guide for Strava: stopping Flybys, Group Activity leaks, Segment leaderboards, and static radius center triangulation using randomized offsets and GPX trimming.",
        "publishedAt": "2026-12-03T05:50:00.000Z",
        "updatedAt": "2026-12-03T05:50:00.000Z",
        "category": CATEGORY,
        "tags": ["Strava", "Geolocation", "OSINT", "Privacy", "Fitness Apps"],
        "author": ADITYA,
        "altImage": "Diagram showing Strava home radius triangulation attack via entry/exit vectors and Group Activity matching vs randomized offset defense",
        "svg_badge": "GEOLOCATION OPSEC",
        "svg_title_1": "Strava Flybys, Group Match",
        "svg_title_2": "& Home Radius Triangulation",
        "svg_sub_1": "Why a naive Map Visibility circle still leaks your front door—and how",
        "svg_sub_2": "to harden Flybys, Group Activities, Segments, and GPX exports.",
        "svg_cards": [
            {
                "title": "Circle Math Risks",
                "sub": "Static Circle Math",
                "b1": "Centered circle = dead giveaway",
                "b2": "Entry/exit vectors intersect",
                "b3": "Group partner leaks full route",
            },
            {
                "title": "Metadata Vectors",
                "sub": "Beyond the Map",
                "b1": "Flybys matches time + path",
                "b2": "Segments reveal start timing",
                "b3": "Metro heatmaps aggregate logs",
            },
            {
                "title": "Hardening Fixes",
                "sub": "True Route Masking",
                "b1": "Offset center + 1km+ radius",
                "b2": "Disable Group Activity & Flybys",
                "b3": "Hide entire map near home",
            },
        ],
        "diagram_title": "Strava Geolocation Leakage & Anti-Triangulation Pipeline",
        "diagram_subtitle": "How static privacy zones, Group Activity matching, and Flybys interact with route geometry",
        "diagram_steps": [
            {
                "title": "Raw GPS Track",
                "line1": "Watch logs 1Hz lat/lon &",
                "line2": "timestamp from front door",
                "metric": "Exact Home Origin",
            },
            {
                "title": "Naive Circle Leak",
                "line1": "Centered 200m mask intersects",
                "line2": "route edges toward center",
                "metric": "~15m Center Error",
            },
            {
                "title": "Social Graph Leak",
                "line1": "Group Activity or Flybys",
                "line2": "links partner's unmasked GPS",
                "metric": "Bypassed Privacy Zone",
            },
            {
                "title": "Offset & Isolation",
                "line1": "Randomize zone center +",
                "line2": "disable Group/Flybys/Metro",
                "metric": "Origin Unrecoverable",
            },
        ],
        "diagram_takeaway": "Offset your Strava Map Visibility center away from home and disable Group Activity matching.",
        "faq": [
            {
                "title": "Can someone find my home address if I turn on Strava Map Visibility hiding?",
                "description": "Yes, if you leave the hidden circle centered directly on your house with a small radius (200m–400m). By measuring where multiple visible route lines terminate along the circumference of the hidden circle, an observer can reconstruct the circle's exact geometric center. Always shift the center pin several blocks away or hide the entire map on home-based workouts."
            },
            {
                "title": "What is Strava Group Activity matching and how does it leak my location?",
                "description": "When Group Activities is enabled, Strava automatically pairs you with anyone else who ran or cycled at the same time and place. Even if your profile is set to Followers Only and your home is hidden, appearing in a training partner's public Group Activity reveals who you were with, when you ran, and potentially your shared start/end neighborhood."
            },
            {
                "title": "Is Strava Flybys still enabled by default?",
                "description": "Strava switched Flybys to opt-in (disabled by default) in 2020 after widespread stalking concerns, so new accounts have it set to 'No One'. However, older accounts or users who re-enabled it for race replays still expose second-by-second spatial intersections with strangers unless Flybys is verified off."
            },
            {
                "title": "Does hiding the start and end of a map remove my time from Strava Segments?",
                "description": "No! Even if the first and last 1 km of your route are hidden visually on your feed map, Strava still evaluates your raw GPS file against public Segment leaderboards inside that hidden zone if your activity is visible to Everyone—allowing someone to confirm you ran past a specific street corner at a specific time."
            },
        ],
        "html": """
<p>Fitness trackers have unintentionally become one of the richest open-source intelligence (OSINT) goldmines for stalkers, bike thieves, and physical burglars. Even after Strava tightened defaults around <a href="/social/strava-heatmap-privacy-zones-military-base-leak-defense">global heatmaps and military base leaks</a>, everyday runners and cyclists routinely expose their home address, daily schedule, and expensive bike storage locations through three overlooked features: <strong>centered Map Visibility circles</strong>, <strong>Group Activity matching</strong>, and <strong>Segment leaderboard cross-referencing</strong>.</p>

<p>Because Strava displays high-precision GPS polylines over street maps, hiding a neat 200-meter circle around your house offers far less protection than most athletes assume. Let's break down the geometry of home-radius inference and walk through the exact Strava settings required to defeat it.</p>

<figure class="my-6"><img src="/posts/strava-segment-flybys-group-activity-privacy-radius-trimming-guide-diagram.svg" alt="Strava anti-triangulation diagram comparing raw GPS tracks, centered circle geometry leaks, Group Activity bypasses, and offset defense" width="1200" height="460" /><figcaption>Centered privacy circles and unmasked training partners undo basic map hiding; randomized center offsets and graph isolation close the gap.</figcaption></figure>

<h2>1. The Geometry Trap: How Centered Map Visibility Circles Leak Your House</h2>
<p>Strava's <strong>Map Visibility</strong> setting lets you hide up to a 1-mile (1.6 km) radius around saved addresses, or hide the start and end of every activity automatically. On paper, that sounds airtight. In practice, academic privacy researchers have repeatedly demonstrated that a <em>centered</em> privacy circle is mathematically reversible:</p>

<ul>
  <li><strong>Circumference Intersection:</strong> Every time you leave your house along three or four different roads (north toward a park, south toward a river trail, east toward downtown), Strava crops the visible polyline right at the boundary of your hidden circle. Plotting those exit points on a map traces an exact circle whose geometric center lands within 15–30 meters of your front door!</li>
  <li><strong>Timing &amp; Speed Interpolation:</strong> If an activity displays elapsed time, moving time, and average pace—or starts/ends at a visible Segment—an analyst can calculate how many seconds elapsed inside the masked radius, narrowing which specific house along the street matches the travel distance.</li>
  <li><strong>Multiple Activities Over Weeks:</strong> Even Strava's randomized offset helper (which shifts the circle center automatically when you enter a specific street address) weakens if you share GPX files, upload screenshots from Garmin Connect/Apple Fitness, or leave <em>Hide Entire Map</em> off for repetitive neighborhood loops.</li>
</ul>

<h3>How to Configure Map Visibility Correctly</h3>
<ol>
  <li>Open the Strava app &rarr; <strong>You &rarr; Settings (gear icon) &rarr; Privacy Controls &rarr; Map Visibility</strong>.</li>
  <li>Under <strong>Hide your address</strong>, enter your home, office, and any regular gym or school address. Set the radius to at least <strong>1 km (or 1 mile)</strong>—never the 200m minimum.</li>
  <li><strong>Critical Step:</strong> If Strava lets you drag or re-enter the pin, <em>do not</em> leave it centered on your house. Place the hidden pin on a nearby intersection or park 400–600 meters away so your home sits asymmetrically inside the masked zone rather than at the bullseye!</li>
  <li>Enable <strong>Hide the start and end points of all activities</strong> as a universal fallback for vacations, hotels, and friends' houses.</li>
  <li>For short recovery jogs or bike commutes starting from home, tap <strong>Edit Activity &rarr; Map Visibility &rarr; Hide Entire Map</strong> so zero polyline geometry appears in the feed.</li>
</ol>

<h2>2. Group Activity Matching &amp; Flybys: The Side-Channel Leaks</h2>
<p>Even if your own profile is locked down and your maps are heavily trimmed, your training partners can leak your movements automatically:</p>

<table>
  <thead>
    <tr>
      <th>Strava Feature</th>
      <th>How It Leaks Location / Schedule</th>
      <th>Default State (2026)</th>
      <th>Recommended Lock Setting</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Group Activities</strong></td>
      <td>Pairs your account with nearby athletes; partner's public map exposes your shared route &amp; time</td>
      <td>Followers / Everyone</td>
      <td>Set to <strong>No One</strong></td>
    </tr>
    <tr>
      <td><strong>Flybys</strong></td>
      <td>Replays second-by-second spatial overlaps with strangers on a shared map timeline</td>
      <td>No One (Legacy accounts may be On)</td>
      <td>Verify set to <strong>No One</strong></td>
    </tr>
    <tr>
      <td><strong>Activity Visibility</strong></td>
      <td>Public feeds allow scraping of gear, bike models, and daily departure habits</td>
      <td>Everyone</td>
      <td>Set default to <strong>Followers</strong> or <strong>Only You</strong></td>
    </tr>
    <tr>
      <td><strong>Metro &amp; Heatmap Aggregation</strong></td>
      <td>Contributes anonymized trips to Strava Metro urban data and global heatmaps</td>
      <td>Opted In</td>
      <td>Toggle <strong>Off</strong> in Privacy Controls</td>
    </tr>
    <tr>
      <td><strong>Mentions &amp; Tagging</strong></td>
      <td>Allows others to link your profile inside their public group workout summaries</td>
      <td>Followers</td>
      <td>Set to <strong>Followers</strong> or <strong>No One</strong></td>
    </tr>
  </tbody>
</table>

<p>To lock these down on mobile or web, go to <strong>Settings &rarr; Privacy Controls</strong> and set:</p>
<ul>
  <li><strong>Profile Page:</strong> <em>Followers</em> (hides your recent stats, gear, and bio from logged-out scrapers).</li>
  <li><strong>Activities:</strong> <em>Followers</em> (or <em>Only You</em> if you only use Strava as a training log).</li>
  <li><strong>Group Activities:</strong> <strong>No One</strong>. This prevents your name and pace from appearing inside a friend's unmasked public workout card.</li>
  <li><strong>Flybys:</strong> <strong>No One</strong>.</li>
  <li><strong>Strava Metro and Heatmap:</strong> Toggle <strong>Off</strong> if you commute on low-traffic rural roads or private property where even aggregated heatmap lines reveal household movement patterns.</li>
</ul>

<h2>3. Segment Leaderboards &amp; Photo EXIF Hazards</h2>
<p>Two non-map features regularly betray athletes who think their location is hidden:</p>
<ol>
  <li><strong>Segment Leaderboards:</strong> Segments are user-created stretches of road or trail. If your activity visibility is set to <em>Everyone</em>, your effort appears on public Segment leaderboards—even if that road lies inside your Map Visibility privacy radius! Anyone monitoring a neighborhood Segment sees the exact date you ran or biked past that block. Setting default activity visibility to <strong>Followers</strong> removes you from public Segment leaderboards completely.</li>
  <li><strong>Workout Photos &amp; Bike Gear Lists:</strong> Uploading a photo taken in your driveway or garage creates two risks: visual landmarks (house numbers, street signs, distinct garages) and embedded camera metadata. While Strava strips most EXIF tags on upload, always scrub photos beforehand with tools from our <a href="/apps/best-metadata-exif-scrubber-apps-strip-photo-location-android-ios">EXIF metadata scrubber guide</a>, and never list high-value bicycle serial numbers or exact models in public <em>My Gear</em> profiles tied to your neighborhood.</li>
</ol>

<h2>4. GPX/TCX Export Hygiene, Club Feeds &amp; Third-Party Sync Traps</h2>
<p>If you download GPX files from Garmin, Coros, Wahoo, or Strava to share on blogs or club forums, remember that raw GPX/FIT exports contain <strong>the unmasked origin coordinates and exact UTC timestamps</strong>—Strava's Map Visibility circle is only a display filter on Strava's servers, not a permanent crop on your watch's original file! Before publishing a GPX route publicly, trim the first and last 500 meters using a local editor like GPXSee or strip timestamps completely.</p>

<h3>Watch Out for Club Leaderboards, Local Legends &amp; Watch Sync Overrides</h3>
<ul>
  <li><strong>Strava Clubs &amp; Challenges:</strong> Joining a neighborhood running club or employer fitness challenge can surface your recent workouts, weekly mileage, and city badges inside the club's member activity stream. Check <strong>Settings &rarr; Privacy Controls &rarr; Mentions</strong> and keep your profile limited to <em>Followers</em> so club members you haven't approved cannot browse your activity feed.</li>
  <li><strong>Local Legends Attribution:</strong> Even when you keep Segment efforts off top-10 leaderboards or use moderate privacy settings, earning a <em>Local Legend</em> crown for running the same loop repeatedly can place your avatar on a public segment card unless your activity visibility defaults to <em>Followers</em> or <em>Only You</em>.</li>
  <li><strong>Garmin Connect / Apple Health / Polar Sync Defaults:</strong> Many athletes harden Strava settings while leaving Garmin Connect or Polar Flow set to public! If Garmin Connect uploads the same morning run publicly, an attacker simply bypasses Strava and pulls the uncropped GPX geometry from Garmin's API. Audit privacy on your watch vendor's cloud portal too, or use Strava's <strong>Crop</strong> tool (on the web activity menu) to permanently slice the first and last few hundred meters out of stored GPS tracks.</li>
  <li><strong>Connected Third-Party Apps &amp; Strava Beacon Links:</strong> Check <strong>Settings &rarr; My Apps</strong> on the Strava web dashboard and revoke stale OAuth permissions granted to 3D flyover generators, nutrition trackers, or race-badge widgets—many third-party apps request <code>activity:read_all</code> scope, which lets them ingest private activities and republish unmasked maps under their own sharing defaults. Similarly, if you use <strong>Strava Beacon</strong> for live safety tracking during solo rides, send the temporary tracking link exclusively over encrypted messaging rather than public SMS previews, and keep your emergency contact list current.</li>
</ul>

<p>Likewise, avoid reusing your exact Strava handle on Reddit, Instagram, or work directories; as explained in our <a href="/social/doxxing-osint-defense-checklist-social-media-username-hygiene">anti-doxxing OSINT checklist</a> and <a href="/social/google-maps-timeline-on-device-storage-migration-privacy-audit">Google Maps Timeline privacy audit</a>, correlating a unique fitness handle with public city races makes linking an anonymous forum account to a real-world home neighborhood effortless.</p>

<h2>5. Verification Checklist for Strava Location Hardening</h2>
<ul>
  <li>Set <strong>Profile Page</strong> and default <strong>Activities</strong> visibility to <strong>Followers</strong> (or <strong>Only You</strong>).</li>
  <li>Set <strong>Group Activities</strong> and <strong>Flybys</strong> strictly to <strong>No One</strong>.</li>
  <li>Configure <strong>Map Visibility</strong> with a 1 km+ radius centered <em>asymmetrically</em> away from your exact house, plus <em>Hide start and end points of all activities</em>.</li>
  <li>Opt out of <strong>Strava Metro and Heatmap</strong> aggregation if you live in a low-density area.</li>
  <li>Never post driveway/garage photos or high-value bike specs tied to local club rides.</li>
</ul>

<h2>Frequently Asked Questions</h2>
<h3>Can someone find my home address if I turn on Strava Map Visibility hiding?</h3>
<p>Yes, if the hidden circle is small and centered directly on your house. Multiple entry and exit vectors along the circle's border allow an attacker to triangulate the exact center. Use a 1 km+ radius shifted asymmetrically off-center or hide the entire map on home workouts.</p>

<h3>What is Strava Group Activity matching and how does it leak my location?</h3>
<p>Group Activity matching automatically links your workout with nearby athletes running or riding at the same time. If your training partner has public activities or no privacy zone, their map reveals your shared route and timing.</p>

<h3>Is Strava Flybys still enabled by default?</h3>
<p>No—Flybys is now disabled (set to No One) by default for newer accounts, though older accounts that turned it on previously remain exposed unless verified in Privacy Controls.</p>

<h3>Does hiding the start and end of a map remove my time from Strava Segments?</h3>
<p>No. If your activity visibility is set to Everyone, Strava still scores public Segments inside the hidden radius and publishes your name and date on the Segment leaderboard. Switching default Activity visibility to Followers removes you from public leaderboards.</p>
""",
    },
    {
        "id": 526,
        "slug": "apple-messages-contact-key-verification-imessage-pq3-security-guide",
        "title": "iMessage PQ3 Post-Quantum Cryptography & Contact Key Verification: Setup, Alerts & SMS Fallback Risks (2026)",
        "metaTitle": "iMessage PQ3 & Contact Key Verification Security Guide (2026)",
        "metaDescription": "Technical breakdown of Apple iMessage PQ3 post-quantum encryption, Contact Key Verification (CKV) transparency logs, green-bubble SMS/RCS fallback risks, and iCloud backup exposure.",
        "metaKeywords": "imessage pq3 post quantum cryptography, apple contact key verification setup, imessage sms fallback risk, icloud messages backup encryption, apple key transparency",
        "excerpt": "Apple's PQ3 protocol protects iMessage against 'Harvest Now, Decrypt Later' quantum attacks with continuous post-quantum key ratcheting—while Contact Key Verification detects rogue key injection. Yet one overlooked green-bubble SMS fallback or unencrypted iCloud backup silently bypasses both.",
        "description": "Architectural analysis of Apple iMessage PQ3 cryptographic ratcheting, Contact Key Verification setup and alerts, SMS/RCS downgrade risks, and Advanced Data Protection requirements.",
        "publishedAt": "2026-12-03T06:20:00.000Z",
        "updatedAt": "2026-12-03T06:20:00.000Z",
        "category": CATEGORY,
        "tags": ["Apple", "iMessage", "PQ3", "Post-Quantum", "Cryptography"],
        "author": ADITYA,
        "altImage": "Diagram illustrating Apple iMessage PQ3 post-quantum ratcheting, Contact Key Verification gossip tree, and SMS fallback risk",
        "svg_badge": "IMESSAGE PQ3 CRYPTO",
        "svg_title_1": "iMessage PQ3 Post-Quantum",
        "svg_title_2": "& Contact Key Verification",
        "svg_sub_1": "How Apple's Level 3 ratcheting stops future quantum decryption, how CKV",
        "svg_sub_2": "catches rogue devices, and why SMS fallback & iCloud backups break both.",
        "svg_cards": [
            {
                "title": "PQ3 Ratcheting",
                "sub": "Level 3 Security",
                "b1": "ML-KEM (Kyber) + ECC hybrid",
                "b2": "Continuous post-quantum rekey",
                "b3": "Limits compromise to ~1 key",
            },
            {
                "title": "Key Verification",
                "sub": "Anti-MitM Audit",
                "b1": "Verifiable Key Transparency",
                "b2": "Public Verification Codes",
                "b3": "Alerts on unverified device",
            },
            {
                "title": "Weak Links",
                "sub": "Fallback & Cloud",
                "b1": "Green SMS = zero encryption",
                "b2": "Standard iCloud holds key",
                "b3": "Fix: Advanced Data Protection",
            },
        ],
        "diagram_title": "iMessage PQ3 Hybrid Ratchet & Contact Key Verification Flow",
        "diagram_subtitle": "How ML-KEM hybrid keys, Key Transparency logs, and ADP safeguard Apple Messages",
        "diagram_steps": [
            {
                "title": "PQ3 Hybrid Setup",
                "line1": "ECC + ML-KEM-1024 keys",
                "line2": "seed initial iMessage session",
                "metric": "Quantum-Safe Handshake",
            },
            {
                "title": "Continuous Rekey",
                "line1": "Periodic PQ key ratcheting",
                "line2": "heals compromised session key",
                "metric": "Post-Compromise Sec.",
            },
            {
                "title": "CKV Audit Log",
                "line1": "Devices verify identity keys",
                "line2": "against Key Transparency tree",
                "metric": "Detects Rogue Injection",
            },
            {
                "title": "Lock Weak Seams",
                "line1": "Disable Send as Text Message",
                "line2": "& enable Advanced Data Prot.",
                "metric": "Zero Plaintext Fallback",
            },
        ],
        "diagram_takeaway": "PQ3 and CKV secure active transport, but SMS fallback and plain iCloud backups expose text.",
        "faq": [
            {
                "title": "Does iMessage PQ3 protect me if the other person hasn't updated their iPhone?",
                "description": "No. PQ3 requires every device participating in a conversation (including all of a recipient's signed-in iPads or Macs) to run iOS 17.4+, iPadOS 17.4+, macOS 14.4+, or watchOS 10.4+ (or visionOS 1.1+). If any active device in the thread only supports older PQ0/elliptic-curve keys, the session negotiates down to the highest mutually supported protocol."
            },
            {
                "title": "What triggers a Contact Key Verification alert in Apple Messages?",
                "description": "CKV surfaces an alert directly inside the conversation thread if Apple's Key Transparency server returns an unrecognized or unverified public key for your contact—for example, if an attacker silently logged into their Apple ID on a rogue device, or if Apple's directory returned inconsistent key records. Benign causes include a contact resetting all devices or temporarily disabling CKV."
            },
            {
                "title": "Is SMS or RCS in Apple Messages protected by PQ3 or Contact Key Verification?",
                "description": "No. Plain green-bubble SMS is completely unencrypted and travels through carrier SS7/billing gateways. While Apple added RCS Universal Profile support in iOS 18, carrier RCS channels do not share Apple's PQ3 or CKV infrastructure until standardized cross-platform MLS encryption rolls out universally."
            },
            {
                "title": "Can Apple read my PQ3-encrypted iMessages from iCloud if I don't enable Advanced Data Protection?",
                "description": "Yes, if Messages in iCloud or standard iCloud Device Backup is enabled without Advanced Data Protection (ADP). Under standard iCloud security, Apple retains a copy of your Messages backup key in its HSMs to help recover lost accounts—meaning law enforcement warrants or account takeovers can decrypt stored message history. Turning on ADP puts the backup keys strictly on your trusted devices."
            },
        ],
        "html": """
<p>For years, encrypted messaging faced two distinct threats: state-level adversaries harvesting encrypted traffic today to crack with future quantum computers (<em>"Harvest Now, Decrypt Later"</em>), and silent device-key injection where a server slips an extra public key into a target's account so someone else receives copies of every message. Apple addressed both threats simultaneously with <strong>iMessage PQ3</strong> (introduced in iOS 17.4) and <strong>Contact Key Verification (CKV)</strong>.</p>

<p>Yet cryptographic strength inside an active iMessage session does not guarantee end-to-end confidentiality in daily use. A single silent downgrade to green-bubble SMS during poor cellular reception, an un-updated MacBook sitting in a recipient's Apple ID, or standard iCloud Message backups holding server-recoverable keys can undo PQ3 completely. Here is how Apple's post-quantum stack actually works and how to close its operational blind spots.</p>

<figure class="my-6"><img src="/posts/apple-messages-contact-key-verification-imessage-pq3-security-guide-diagram.svg" alt="Apple iMessage PQ3 and Contact Key Verification architecture showing ML-KEM hybrid handshake, continuous ratcheting, Key Transparency audit, and SMS/iCloud seam locking" width="1200" height="460" /><figcaption>PQ3 pairs classic elliptic-curve cryptography with continuous ML-KEM post-quantum ratcheting, while CKV verifies key consistency against Apple's Key Transparency log.</figcaption></figure>

<h2>1. Why Apple Calls PQ3 "Level 3" Post-Quantum Security</h2>
<p>In our <a href="/tech/quantum-resistant-cryptography-mobile-kyber-dilithium">post-quantum mobile cryptography explainer</a>, we examine how NIST standardized lattice-based algorithms like <strong>ML-KEM (Kyber)</strong> to resist Shor's algorithm. Most early post-quantum messenger upgrades stopped at <em>Level 1 or Level 2</em>: they added ML-KEM only during the initial session handshake. If an attacker later compromised the ephemeral state or symmetric chain key, they could decrypt all subsequent messages using classic cryptanalysis.</p>

<p>Apple's <strong>PQ3</strong> achieves what cryptographers classify as <strong>Level 3 protection</strong> by combining three mechanisms:</p>
<ul>
  <li><strong>Hybrid Initial Key Establishment:</strong> Every new session combines traditional Curve25519 Elliptic Curve Diffie-Hellman (ECDH) with <strong>ML-KEM-1024</strong>. Even if a mathematical flaw is discovered in ML-KEM tomorrow, Curve25519 still protects against classical attackers; even if a quantum computer breaks Curve25519 in 2035, ML-KEM-1024 blocks retroactive decryption.</li>
  <li><strong>Ongoing Post-Quantum Ratcheting:</strong> Rather than ratcheting only with symmetric hashes or classical elliptic curves, PQ3 periodically injects fresh post-quantum ML-KEM key exchanges directly into the ongoing conversation stream (every ~50 messages or every 7 days).</li>
  <li><strong>Self-Healing Post-Compromise Security:</strong> If a temporary key leak occurs mid-conversation, the next post-quantum ratchet step re-establishes fresh entropy that neither classical nor quantum adversaries can derive from the stolen state.</li>
</ul>

<p>Because PQ3 encrypts messages separately for each registered device belonging to the recipient, the protocol <strong>only activates when every device in the chat supports iOS 17.4+, iPadOS 17.4+, macOS 14.4+, or watchOS 10.4+</strong>. If your friend still has an old un-updated iPad signed into their Apple ID, iMessage falls back for that device. The exact same rule governs <strong>iMessage Group Chats</strong>: in a five-person group thread, if four members use iPhone 16 Pro on iOS 26 with PQ3 and CKV enabled while one member still receives messages on an un-updated macOS Monterey laptop—or switches SIMs to Android, forcing the group into green/RCS mode—the group loses universal PQ3 guarantees. Always confirm blue-bubble status and zero CKV warnings inside sensitive group headers before sharing credentials or sensitive files.</p>

<h2>2. How Contact Key Verification (CKV) Stops Silent Key Injection</h2>
<p>Even with quantum-proof transport encryption, how do you know Apple's Identity Directory Service (IDS) only handed you your friend's real public keys—and didn't sneak in an extra silent eavesdropping key? Traditionally, messengers like Signal solve this through manual <a href="/social/signal-safety-numbers-cryptographic-identity-defense-guide">Safety Number QR comparisons</a>.</p>

<p>Apple built <strong>Contact Key Verification</strong> on top of an auditable cryptographic data structure called <strong>Key Transparency (KT)</strong>:</p>
<ol>
  <li>Apple maintains a verifiable, append-only Merkle prefix tree logging every user's public identity keys.</li>
  <li>Your iPhone periodically queries this tree with zero-knowledge/verifiable proofs and checks third-party gossip consistency to verify that the public keys Apple's server gave you for a contact match what everyone else sees for that contact.</li>
  <li>If an unauthorized device appears on the contact's Apple ID without cryptographic continuity—or if an identity mismatch happens—Messages raises an explicit verification warning inside the thread.</li>
  <li>For high-risk contacts (journalists, executives, activists), both parties can perform a <strong>Manual Verification</strong> over Signal, FaceTime, or in person by comparing their <strong>Public Verification Codes</strong> directly, locking down trust even against server-wide equivocation.</li>
</ol>

<h3>Step-by-Step: Enabling Contact Key Verification</h3>
<ol>
  <li>Verify every device signed into your Apple ID is updated (iOS 17.2+ / macOS 14.2+ minimum; 17.4+ for PQ3) and uses two-factor authentication.</li>
  <li>Open <strong>Settings &rarr; [Your Name] &rarr; Contact Key Verification</strong>.</li>
  <li>Toggle <strong>Verification in iMessage</strong> to <strong>On</strong>. Your devices will synchronize across iCloud Keychain (restart if prompted).</li>
  <li>To view or share your code, tap <strong>Show Public Verification Code</strong> inside that menu, or open a specific contact's iMessage header &rarr; scroll to the bottom &rarr; tap <strong>Verify Contact</strong> to save their long-term code to your Contacts card.</li>
</ol>

<h2>3. Comparing iMessage PQ3 Against SMS, RCS &amp; Signal</h2>
<p>Understanding where iMessage stands relative to carrier protocols and dedicated zero-knowledge messengers prevents dangerous assumptions when chatting across mixed Android/iPhone groups:</p>

<table>
  <thead>
    <tr>
      <th>Feature / Risk</th>
      <th>iMessage (PQ3 + CKV + ADP)</th>
      <th>iMessage (Default iCloud)</th>
      <th>Carrier RCS (Cross-Platform)</th>
      <th>Legacy Green SMS</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Transport Encryption</strong></td>
      <td>PQ3 (Curve25519 + ML-KEM-1024)</td>
      <td>PQ3 (Curve25519 + ML-KEM-1024)</td>
      <td>TLS to carrier; MLS E2EE rolling out</td>
      <td><strong>None (Plaintext)</strong></td>
    </tr>
    <tr>
      <td><strong>Post-Quantum Security</strong></td>
      <td>Level 3 continuous ratcheting</td>
      <td>Level 3 continuous ratcheting</td>
      <td>None in standard carrier profiles</td>
      <td>None</td>
    </tr>
    <tr>
      <td><strong>Cloud Backup Exposure</strong></td>
      <td><strong>Zero-Knowledge</strong> (User-held keys)</td>
      <td>Apple holds backup key if Messages in iCloud on</td>
      <td>Depends on Google/Apple backup lock</td>
      <td>Carrier + Device backups</td>
    </tr>
    <tr>
      <td><strong>Rogue Key Detection</strong></td>
      <td>Automated KT + Public Codes</td>
      <td>Only if CKV manually enabled</td>
      <td>No unified Apple/Google KT yet</td>
      <td>Vulnerable to SS7 / SIM swap</td>
    </tr>
  </tbody>
</table>

<h2>4. Closing the Two Biggest Seams: SMS Fallback &amp; Standard iCloud Backups</h2>
<p>As detailed in our <a href="/tech/rcs-messaging-mls-encryption-architecture-vs-sms-imessage">RCS vs. iMessage protocol breakdown</a>, carrier fallbacks and cloud sync remain the weakest links in Apple's ecosystem:</p>

<h3>Fix 1: Disable Automatic SMS Fallback</h3>
<p>When cellular data drops momentarily in an elevator or rural highway, iOS may quietly re-send an iMessage as an unencrypted green SMS bubble—exposing confidential text in plaintext to cell towers and SS7 networks.</p>
<ul>
  <li>Go to <strong>Settings &rarr; Apps &rarr; Messages</strong> (or <em>Settings &rarr; Messages</em> on older iOS).</li>
  <li>Toggle <strong>Send as Text Message</strong> to <strong>Off</strong>. Now, if iMessage cannot reach Apple's push servers securely, delivery pauses rather than downgrading to plaintext SMS.</li>
  <li>Also verify <strong>MMS Messaging</strong> and <strong>RCS Messaging</strong> behavior: keep SMS/RCS strictly for contacts who do not use encrypted platforms, or move cross-platform chats to Signal.</li>
</ul>

<h3>Fix 2: Turn On Advanced Data Protection (ADP)</h3>
<p>When <em>Messages in iCloud</em> or <em>iCloud Backup</em> is active under Apple's standard configuration, Apple retains an escrow copy of your iMessage cloud encryption key in its own data centers. If an attacker compromises your Apple ID recovery flow—or if a valid subpoena targets your iCloud account—those historical messages can be decrypted on Apple's servers.</p>
<ol>
  <li>Open <strong>Settings &rarr; [Your Name] &rarr; iCloud &rarr; Advanced Data Protection</strong>.</li>
  <li>Set up an <strong>Account Recovery Contact</strong> or write down your <strong>28-character Recovery Key</strong> (keep it offline; Apple cannot recover your data if you lose access).</li>
  <li>Toggle <strong>Advanced Data Protection</strong> to <strong>On</strong>. This transfers the encryption keys for Messages in iCloud, iCloud Drive, and Device Backups exclusively to your trusted Apple devices.</li>
</ol>

<h2>5. High-Threat Hardening: Lockdown Mode, Metadata &amp; Device Hygiene</h2>
<p>Even with PQ3 transport encryption, Contact Key Verification, and Advanced Data Protection enabled, targeted mercenary spyware (such as Pegasus-class zero-click exploits delivered via malformed media parsers or link previews) targets the endpoint device itself rather than breaking ML-KEM cryptography. If an exploit gains code execution inside your Messages daemon, it reads plaintext right off your screen buffer.</p>
<ul>
  <li><strong>Enable Lockdown Mode for High-Risk Targets:</strong> Under <strong>Settings &rarr; Privacy &amp; Security &rarr; Lockdown Mode</strong>, Apple blocks most message attachment types other than basic images/video/audio, disables interactive link previews in Messages, and halts incoming FaceTime calls from unknown senders—eliminating the primary zero-click attachment parser surface.</li>
  <li><strong>Remember Transport Metadata:</strong> PQ3 encrypts message bodies and attachments, not the routing envelope. Apple's APNs and IDS servers still observe which Apple IDs exchange messages, at what timestamps, and from which IP addresses unless network traffic is routed through iCloud Private Relay (for Safari) or a trusted VPN tunnel.</li>
  <li><strong>Audit Signed-In Devices Regularly:</strong> Open <strong>Settings &rarr; [Your Name]</strong> and verify every single iPhone, iPad, Mac, and Apple Watch listed under your Apple ID. Removing an abandoned old iPad immediately prevents PQ3 protocol downgrades and eliminates forgotten endpoints holding historical synced messages.</li>
</ul>

<p>Finally, lock down proximity sharing features on the same device using our <a href="/social/apple-name-drop-airdrop-contacts-only-iphone-proximity-privacy">Apple NameDrop &amp; AirDrop privacy guide</a> so nearby strangers cannot trigger unwanted contact exchanges or AirDrop previews.</p>

<h2>6. Verification Checklist</h2>
<ul>
  <li>Confirm all devices on your Apple ID run iOS 17.4+ / macOS 14.4+ so <strong>PQ3</strong> does not downgrade to legacy keys.</li>
  <li>Verify <strong>Contact Key Verification</strong> is <strong>On</strong> and compare Public Verification Codes out-of-band with high-trust contacts.</li>
  <li>Toggle <strong>Send as Text Message</strong> to <strong>Off</strong> inside <em>Messages</em> settings to prevent silent SMS downgrades.</li>
  <li>Enable <strong>Advanced Data Protection</strong> so Messages in iCloud and device backups remain strictly end-to-end encrypted.</li>
</ul>

<h2>Frequently Asked Questions</h2>
<h3>Does iMessage PQ3 protect me if the other person hasn't updated their iPhone?</h3>
<p>No. Every device signed into both participants' Apple IDs must run iOS 17.4+, iPadOS 17.4+, macOS 14.4+, or watchOS 10.4+ for PQ3 to activate. Otherwise, the session negotiates down to legacy elliptic-curve encryption.</p>

<h3>What triggers a Contact Key Verification alert in Apple Messages?</h3>
<p>An alert appears if Apple's Key Transparency server supplies an unrecognized public key for your contact—indicating a newly added untrusted device, a key-directory inconsistency, or a contact disabling CKV/resetting their devices.</p>

<h3>Is SMS or RCS in Apple Messages protected by PQ3 or Contact Key Verification?</h3>
<p>No. SMS is completely unencrypted plaintext, and current cross-platform RCS does not participate in Apple's PQ3 ratcheting or Contact Key Verification transparency logs.</p>

<h3>Can Apple read my PQ3-encrypted iMessages from iCloud if I don't enable Advanced Data Protection?</h3>
<p>If Messages in iCloud or standard iCloud Backup is active without Advanced Data Protection, Apple stores recovery keys for your backed-up message archive. Enabling Advanced Data Protection moves those keys exclusively onto your own devices.</p>
""",
    },
]


if __name__ == "__main__":
    validate_svg_limits(POSTS)
    planned_routes = json.load(open("scripts/planned_routes_30.json", encoding="utf-8"))
    save_batch(POSTS, valid_new_routes=planned_routes)
