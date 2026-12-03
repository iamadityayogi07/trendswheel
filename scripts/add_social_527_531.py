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
        "id": 527,
        "slug": "instagram-trial-reels-close-friends-notes-audience-leak-audit",
        "title": "Instagram Trial Reels, Notes & Map Sharing Audit: Preventing Accidental Story & Location Leaks to Acquaintances (2026)",
        "metaTitle": "Instagram Trial Reels, Notes & Friend Map Privacy Audit (2026)",
        "metaDescription": "Complete audience-leak audit for Instagram Trial Reels, Notes on Reels, Close Friends lists, and Instagram Friend Map sharing—stopping silent exposure to coworkers and strangers.",
        "metaKeywords": "instagram trial reels privacy, instagram friend map location off, instagram notes audience leak, instagram close friends shared posts, hide instagram story location",
        "excerpt": "Instagram's Trial Reels, Map location sharing, and Notes on Reels each maintain separate audience rules from your main Private Account toggle. A Trial Reel can surface to strangers—or get shared back to followers—while Friend Map broadcasts your last active city block unless audited.",
        "description": "Technical audience-boundary audit for Instagram Trial Reels, Notes, Close Friends, and Friend Map location sharing, with exact lock-down controls and edge-case protections.",
        "publishedAt": "2026-12-03T06:50:00.000Z",
        "updatedAt": "2026-12-03T06:50:00.000Z",
        "category": CATEGORY,
        "tags": ["Instagram", "Privacy", "Friend Map", "Reels", "Meta"],
        "author": DEEPAK,
        "altImage": "Diagram showing Instagram audience boundary divergence across Trial Reels, Close Friends, Notes, and Friend Map location sharing",
        "svg_badge": "INSTAGRAM AUDIT",
        "svg_title_1": "Instagram Trial Reels,",
        "svg_title_2": "Notes & Map Leak Audit",
        "svg_sub_1": "Why Trial Reels, Notes on Reels, Close Friends, and Friend Map bypass",
        "svg_sub_2": "naive expectations of a Private Account and leak posts or locations.",
        "svg_cards": [
            {
                "title": "Trial Reels Trap",
                "sub": "Non-Follower Reach",
                "b1": "Shown first to non-followers",
                "b2": "Followers still see via shares",
                "b3": "Auto-promote flips to all",
            },
            {
                "title": "Notes & Map Leaks",
                "sub": "Silent Broadcasts",
                "b1": "Friend Map pings last active",
                "b2": "Notes on Reels go to mutuals",
                "b3": "Add Yours templates expose all",
            },
            {
                "title": "Audience Lockdown",
                "sub": "Per-Feature Locks",
                "b1": "Set Friend Map to Nobody",
                "b2": "Disable Notes on posts/Reels",
                "b3": "Prune Close Friends monthly",
            },
        ],
        "diagram_title": "Instagram Feature-by-Feature Audience Divergence & Leak Paths",
        "diagram_subtitle": "How separate Instagram surfaces resolve visibility beyond your main Followers list",
        "diagram_steps": [
            {
                "title": "Trial Reels Push",
                "line1": "Distributed to non-followers",
                "line2": "first; auto-share option on",
                "metric": "Public Exposure Risk",
            },
            {
                "title": "Friend Map Ping",
                "line1": "Updates last active spot on",
                "line2": "app open if location allowed",
                "metric": "Real-Time Coords",
            },
            {
                "title": "Notes & Reposts",
                "line1": "Comments/Notes on Reels echo",
                "line2": "into mutuals' feeds & DMs",
                "metric": "Graph Amplification",
            },
            {
                "title": "Per-Surface Lock",
                "line1": "Map Nobody + Notes Off +",
                "line2": "Close Friends & OS GPS Deny",
                "metric": "Zero Accidental Leak",
            },
        ],
        "diagram_takeaway": "Private Account does not lock Friend Map, Trial Reels, or Notes—harden each surface.",
        "faq": [
            {
                "title": "Can my followers or coworkers ever see an Instagram Trial Reel?",
                "description": "Yes! Although Trial Reels initially suppress distribution to your followers so creators can test concepts on strangers, Instagram explicitly warns that followers can still see a Trial Reel if someone sends it to them in a DM, if it appears on a shared remix/audio page, or if you enable 'Share to everyone automatically' when engagement crosses Instagram's threshold. Furthermore, Trial Reels require a Professional (Creator or Business) account, which cannot be set to Private."
            },
            {
                "title": "How does Instagram Friend Map share my location without me posting a Story?",
                "description": "Unlike Snapchat's Snap Map (which only updates when configured) or classic Instagram location stickers, Instagram Friend Map updates your pinned map location whenever you open the app and have Instagram's OS Location permission enabled—unless your Friend Map sharing audience is explicitly set to Nobody/Off or Ghost Mode is active."
            },
            {
                "title": "Do Instagram Notes on public Reels appear to strangers or only my followers?",
                "description": "When you attach a Note to a feed post or public Reel, it is normally visible to your followers you follow back (mutuals) or your Close Friends list depending on the audience picker you chose—even if the original Reel author is a stranger. However, your mutuals or Close Friends see that you were watching and reacting to that Reel, which frequently causes embarrassment if someone forgets which audience toggle was last selected."
            },
            {
                "title": "Does switching to an Instagram Private Account hide my past comments and Trial Reels?",
                "description": "Switching from a Creator/Business account back to a Personal Private Account locks down your profile grid and Stories to approved followers going forward, but comments you previously left on public creator posts remain visible to everyone on those threads unless manually deleted."
            },
        ],
        "html": """
<p>Most users assume Instagram privacy is binary: toggle <strong>Private Account</strong> on, or drop sensitive Stories into <strong>Close Friends</strong>, and acquaintances, coworkers, and strangers stay locked out. Over the last two product cycles, however, Meta layered four high-visibility social discovery features onto the same inbox and Reels stack: <strong>Trial Reels</strong>, <strong>Instagram Friend Map</strong>, <strong>Notes on Posts/Reels</strong>, and <strong>Blend / Shared Activity feeds</strong>.</p>

<p>Each of those surfaces maintains an independent audience resolver—and two of them explicitly bypass traditional follower-only assumptions or require switching off a Private Account altogether. If you have ever wondered how an estranged coworker saw your late-night Reel comment, why a friend knew what cafe you just visited without you posting a Story, or why a test Trial Reel surfaced inside your local social circle, here is the architectural audit and lockdown playbook.</p>

<figure class="my-6"><img src="/posts/instagram-trial-reels-close-friends-notes-audience-leak-audit-diagram.svg" alt="Instagram audience divergence diagram covering Trial Reels, Friend Map pings, Notes on Reels, and per-surface privacy locks" width="1200" height="460" /><figcaption>Instagram's newer discovery and ambient location features operate outside your main feed privacy expectations unless individually locked down.</figcaption></figure>

<h2>1. Why Trial Reels Break Private Account Assumptions</h2>
<p><strong>Trial Reels</strong> let creators publish draft-like short videos that Instagram distributes first to <em>non-followers</em> for 24–72 hours before deciding whether to push them to the creator's main grid. Users routinely misunderstand three critical properties of Trial Reels:</p>
<ul>
  <li><strong>No Private Account Compatibility:</strong> Trial Reels are available strictly to <strong>Professional Accounts (Creator or Business)</strong>. Instagram enforces a hard platform rule that Professional Accounts must be <strong>Public</strong>. If you switched to a Creator account just to test Trial Reels or unlock analytics, your entire profile grid, Stories (outside Close Friends), and follower list immediately became publicly scrapable!</li>
  <li><strong>Follower Leakage Channels:</strong> Even during the "non-follower only" test phase, your followers can still encounter your Trial Reel if another viewer shares it via DM, if it surfaces under a trending audio/remix page, or if you leave <strong>Share to everyone automatically</strong> enabled (which promotes the Reel to your full follower feed automatically after 72 hours if it performs well).</li>
  <li><strong>Profile Grid Visibility vs. Drafts:</strong> A Trial Reel stays hidden from your main profile grid unless promoted, but its URL and media asset are live on Instagram's CDN for anyone who receives a direct share link.</li>
</ul>

<p><strong>Fix:</strong> If you do not actively monetize as a public creator, switch back under <strong>Settings and activity &rarr; Creator tools and controls &rarr; Switch account type &rarr; Switch to Personal account</strong>, and re-enable <strong>Account privacy &rarr; Private account</strong>. If you must keep a Professional account, never post personal or off-brand experiments as Trial Reels—treat every Trial Reel as fully public from second zero.</p>

<h2>2. Instagram Friend Map: Ambient Location Pinging vs. Snap Map</h2>
<p>Instagram's <strong>Friend Map</strong> (inside the DM inbox Notes tray) borrows directly from <a href="/social/snapchat-ghost-mode-location-map-privacy-telemetry">Snapchat's Snap Map architecture</a>: an interactive street map plotting your friends' location-tagged Stories alongside their <strong>last active real-time coordinates</strong>. Because the map updates whenever you open Instagram while OS GPS access is granted, casual users expose their home neighborhood, gym, or workplace effortlessly.</p>

<table>
  <thead>
    <tr>
      <th>Instagram Feature</th>
      <th>Default / Risky Audience</th>
      <th>What Acquaintances Can Infer</th>
      <th>Recommended Lock Setting</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Trial Reels</strong></td>
      <td>Non-followers (Public Professional Account)</td>
      <td>Your face, voice, home interior, &amp; public profile via DM reshares</td>
      <td>Use Personal Private Account; disable auto-share</td>
    </tr>
    <tr>
      <td><strong>Instagram Friend Map</strong></td>
      <td>Mutual followers or custom list</td>
      <td>Exact street/neighborhood whenever Instagram opens</td>
      <td>Set Map sharing to <strong>Nobody (Off)</strong> + revoke OS GPS</td>
    </tr>
    <tr>
      <td><strong>Notes (Inbox &amp; on Reels)</strong></td>
      <td>Followers you follow back (Mutuals)</td>
      <td>Which Reels you watch, late-night active times, political/dating topics</td>
      <td>Disable <em>Allow others to add Notes</em> &amp; audit sticky audience</td>
    </tr>
    <tr>
      <td><strong>Close Friends</strong></td>
      <td>Persists across Stories, Reels &amp; Notes</td>
      <td>Stale acquaintances from years ago still receive private updates</td>
      <td>Audit list quarterly; pair with <a href="/social/instagram-close-friends-story-privacy-screenshot-myths">screenshot hygiene</a></td>
    </tr>
    <tr>
      <td><strong>Activity in Friends Tab</strong></td>
      <td>Mutuals in Reels tab</td>
      <td>Surfaces every public Reel you liked or commented on to followers</td>
      <td>Restrict interactions; review liked Reels history</td>
    </tr>
  </tbody>
</table>

<h3>Step-by-Step: Disabling Instagram Friend Map &amp; OS Location Pings</h3>
<ol>
  <li>Open Instagram &rarr; swipe to <strong>Messages (DM)</strong> &rarr; tap the <strong>Map</strong> icon at the top of the Notes bar.</li>
  <li>Tap the <strong>Settings gear</strong> in the top-right corner of the map view.</li>
  <li>Under <em>Who can see your location</em>, select <strong>No one / Hidden</strong> (not just <em>Only these friends</em> unless you genuinely want live tracking with a partner).</li>
  <li>Also open <strong>Settings and activity &rarr; Story, live and location &rarr; Location</strong> (or OS Settings): set Android <em>Location</em> for Instagram to <strong>Don't allow</strong> (or iOS <strong>Settings &rarr; Apps &rarr; Instagram &rarr; Location &rarr; Never</strong>). Instagram does not need background or precise GPS to upload photos—and stripping OS GPS stops ambient map updates even if a future app update resets your in-app toggle!</li>
</ol>

<h2>3. Notes on Reels, Friends-Tab Likes &amp; Sticky Audience Traps</h2>
<p>Two subtle social-graph amplifiers quietly broadcast your browsing habits to acquaintances you never intended to notify:</p>

<ul>
  <li><strong>Notes on Posts &amp; Reels:</strong> Tapping the speech-bubble icon lets you attach a 60-character Note directly onto someone else's public Reel or feed post for 3 days. Instagram remembers the <em>last audience</em> you picked (<strong>Followers you follow back</strong> vs. <strong>Close Friends</strong>). If you posted an inbox Note to all mutuals yesterday and attach a snarky Note to a coworker's or niche hobby Reel today, every mutual follower—including workplace acquaintances—sees your sticky Note floating over that Reel!</li>
  <li><strong>Reels "Friends" Feed &amp; Liked Bubbles:</strong> Instagram's Reels interface surfaces floating profile bubbles showing mutual followers who recently <em>Liked</em> or <em>Commented</em> on a public Reel. That means liking controversial political clips, medical advice, or dating memes on public accounts advertises your engagement straight into your mutuals' Reels stream. Use <strong>Save</strong> (bookmark) into a private collection instead of tapping the heart icon whenever you do not want a public endorsement broadcast to mutuals.</li>
  <li><strong>Hide Story From &amp; Close Friends Drift:</strong> Check <strong>Settings and activity &rarr; Hide story and live</strong> and <strong>Close Friends</strong> every 90 days. People routinely add temporary coworkers, roommates, or Tinder matches to Close Friends, forget to prune them, and inadvertently share private Stories or Close-Friends-only feed posts with them months later.</li>
</ul>

<h2>4. Blend Feeds, Collaborative Collections &amp; Story Location Tags</h2>
<p>Beyond Notes and Friend Map, two collaborative sharing features routinely trip up privacy-conscious users:</p>
<ul>
  <li><strong>Reels Blend &amp; Shared Watch History:</strong> Accepting a <em>Blend</em> invite inside a 1-on-1 or group DM merges an algorithmic Reels feed tailored to every participant's private watch history—revealing which niches, creators, or topics you secretly spend time watching through the clips Blend attributes to your taste profile.</li>
  <li><strong>Collaborative Collections &amp; "Add Yours" Stickers:</strong> Joining a shared saved-posts Collection lets every collaborator see your saved additions in real time. Similarly, participating in an <em>Add Yours</em> Story prompt on a Public account (or while temporarily switched to Creator mode for Trial Reels) links your Story permanently into the public chain browser.</li>
  <li><strong>Venue &amp; Neighborhood Stickers:</strong> Adding a restaurant or neighborhood Location sticker to a Story—even for Followers—gives viewers exact timestamped proof of your physical whereabouts. If you post local photos, wait until after leaving the venue and keep OS Location permissions turned off so photos upload without location suggestions.</li>
</ul>

<h2>5. Off-Platform Tracking, Link Previews &amp; Account Center Coupling</h2>
<p>Audience leaks aren't limited to what human acquaintances see inside the app. As we document in our <a href="/social/instagram-teen-accounts-dms-link-prefetch-ip-leak-defense">Instagram DM link preview and IP leak guide</a> and <a href="/social/how-to-stop-instagram-tracking-across-other-apps-web">off-Instagram web tracking audit</a>, tapping external links inside Instagram's in-app browser injects Meta tracking pixels, and leaving <strong>Accounts Center</strong> cross-posting enabled automatically mirrors Instagram Stories or Reels onto linked Facebook or Threads profiles with completely different friend lists!</p>

<ol>
  <li>Open <strong>Settings and activity &rarr; Accounts Center &rarr; Sharing across profiles</strong> and turn <strong>Off</strong> automatic Story, Post, and Reel cross-posting to Facebook and Threads.</li>
  <li>Go to <strong>Settings and activity &rarr; Website permissions &rarr; Link history</strong> and disable link history logging; open suspicious external links in Firefox Focus or Brave instead of Meta's built-in WebView.</li>
  <li>Under <strong>Sharing and reuse</strong>, toggle <strong>Allow people to share your stories in messages</strong> and <strong>Reels downloading / remixing</strong> to <strong>Off</strong> so approved followers cannot forward your private clips outside your perimeter.</li>
</ol>

<h2>6. Verification Checklist for Instagram Audience Privacy</h2>
<ul>
  <li>Confirm your account is set to <strong>Personal &rarr; Private Account</strong> (unless actively operating a public creator brand).</li>
  <li>Verify <strong>Friend Map</strong> is set to <strong>No one</strong> and OS-level <strong>Location permission</strong> for Instagram is set to <strong>Never / Don't allow</strong>.</li>
  <li>Audit <strong>Close Friends</strong> and <strong>Hide story and live</strong> lists; disable automatic Facebook/Threads cross-posting inside Accounts Center.</li>
  <li>Use <strong>Bookmarks/Save</strong> rather than public Likes on sensitive Reels, and confirm the audience selector before publishing any Note.</li>
</ul>

<h2>Frequently Asked Questions</h2>
<h3>Can my followers or coworkers ever see an Instagram Trial Reel?</h3>
<p>Yes. Trial Reels require a public Professional account, and followers can still see them via DM reshares, remix/audio pages, or automatic promotion after 72 hours if performance thresholds are met.</p>

<h3>How does Instagram Friend Map share my location without me posting a Story?</h3>
<p>If Instagram holds OS Location access and Friend Map sharing is not set to Nobody, opening the app updates your approximate active coordinates on the inbox map automatically without posting a Story.</p>

<h3>Do Instagram Notes on public Reels appear to strangers or only my followers?</h3>
<p>They appear to your chosen Note audience—either mutual followers (followers you follow back) or Close Friends—whenever they scroll past that Reel, even if the Reel author is a stranger.</p>

<h3>Does switching to an Instagram Private Account hide my past comments and Trial Reels?</h3>
<p>Going Private locks your profile grid and future posts to approved followers, but historical comments on public accounts and reshares remain visible until manually deleted.</p>
""",
    },
    {
        "id": 528,
        "slug": "telegram-business-bots-chat-folders-shared-links-spoofing-defense",
        "title": "Telegram Business Chatbots, Toncoin Phishing Links & Spoofed Support Handles Defense Guide (2026)",
        "metaTitle": "Telegram Business Bots, Toncoin Phishing & Spoofed Handles Guide (2026)",
        "metaDescription": "Technical defense guide for Telegram Business chatbot hijacking, malicious shared Chat Folder invite links, Toncoin wallet drainers, and spoofed Verified/Support impersonators.",
        "metaKeywords": "telegram business chatbots security, telegram shared chat folder scam, telegram toncoin phishing link, telegram spoofed support handle, telegram fragment scam",
        "excerpt": "Telegram Business lets accounts attach third-party AI bots directly to private DMs—creating a silent inbox-reading backdoor—while shared Chat Folder links and spoofed Premium emojis trick users into signing Toncoin drainers or subscribing to scam channels. Here is how each attack works and how to stop it.",
        "description": "Security analysis of Telegram Business chatbot permissions, shared Chat Folder phishing, Toncoin Mini App wallet drainers, and username/emoji spoofing defenses.",
        "publishedAt": "2026-12-03T07:20:00.000Z",
        "updatedAt": "2026-12-03T07:20:00.000Z",
        "category": CATEGORY,
        "tags": ["Telegram", "Phishing", "TON", "Bot Security", "Cybersecurity"],
        "author": ADITYA,
        "altImage": "Diagram mapping Telegram Business chatbot inbox interception, shared Chat Folder phishing links, TON wallet drainer prompts, and defensive account locks",
        "svg_badge": "TELEGRAM THREAT LAB",
        "svg_title_1": "Telegram Business Bots,",
        "svg_title_2": "Folder & TON Scam Defense",
        "svg_sub_1": "Defending against Telegram Business bot inbox interception, malicious",
        "svg_sub_2": "Chat Folder links, Toncoin wallet drainers, and spoofed support badges.",
        "svg_cards": [
            {
                "title": "Business Bots",
                "sub": "DM Read/Reply Scope",
                "b1": "Reads incoming user DMs",
                "b2": "Sends replies as account owner",
                "b3": "Hijacked bot = silent spy",
            },
            {
                "title": "Folder & TON Traps",
                "sub": "One-Tap Poisoning",
                "b1": "t.me/addlist joins 50+ chats",
                "b2": "Fake Safeguard CAPTCHA bots",
                "b3": "TON Connect drainer payloads",
            },
            {
                "title": "Hardening Stack",
                "sub": "Zero-Trust Controls",
                "b1": "Audit Business -> Chatbots",
                "b2": "Disable auto folder/group adds",
                "b3": "Hardware/TOTP 2FA + Passcode",
            },
        ],
        "diagram_title": "Telegram Business Bot, Chat Folder & TON Phishing Kill Chain",
        "diagram_subtitle": "How attackers abuse Business bots, Chat Folders, and Mini Apps—and where to block them",
        "diagram_steps": [
            {
                "title": "Spoofed Lure",
                "line1": "Custom Premium emoji mimics",
                "line2": "official support or Safeguard",
                "metric": "Visual Impersonation",
            },
            {
                "title": "Folder / Bot Hook",
                "line1": "t.me/addlist or Business Bot",
                "line2": "gains silent inbox or feed",
                "metric": "Persistent Access",
            },
            {
                "title": "Mini App Drainer",
                "line1": "Fake TON airdrop or login",
                "line2": "prompts session/wallet sign",
                "metric": "Account / Fund Theft",
            },
            {
                "title": "Zero-Trust Lock",
                "line1": "Strip Business bots, block",
                "line2": "stranger adds & verify 2FA",
                "metric": "Attack Blocked",
            },
        ],
        "diagram_takeaway": "Audit Business bots, reject blind addlist folders, and never enter OTPs in Mini Apps.",
        "faq": [
            {
                "title": "Can a Telegram Business Chatbot read my private personal DMs without me noticing?",
                "description": "Yes, if you connected a third-party chatbot under Telegram Business > Chatbots and left its scope set to 'All Private Chats' instead of 'Only Selected Chats' or excluding Contacts. The bot receives webhook updates for incoming messages and can reply automatically using your own user identity."
            },
            {
                "title": "How does a Telegram Shared Chat Folder (t.me/addlist) scam work?",
                "description": "A shared folder link lets you add an entire bundle of channels and groups into a tabbed folder with one tap. Scammers distribute curated 'crypto alpha' or 'news' folder links containing 1–2 legitimate channels mixed with dozens of phishing bots and impersonation channels—or silently push new scam channels into the shared folder later, which automatically appear in your chat list."
            },
            {
                "title": "Why do scam Telegram accounts have a blue checkmark next to their name?",
                "description": "Telegram Premium users can place custom animated emoji status icons directly beside their display name—including icons designed to look like Telegram's official blue verification badge. A genuine Telegram verification badge sits immediately adjacent to the profile status and shows an 'Official verification' popup when tapped, whereas fake emoji icons simply link to a custom emoji pack."
            },
            {
                "title": "Does Telegram Two-Step Verification stop a Mini App phishing link from stealing my account?",
                "description": "A strong Telegram Cloud Password (Two-Step Verification) stops basic SMS interception, because logging in requires both the 5-digit Telegram login code and your cloud password. However, if a malicious 'Safeguard' or fake verification Mini App tricks you into typing BOTH your login code and your 2FA password into a spoofed WebView login page, the attacker captures a live session immediately."
            },
        ],
        "html": """
<p>Telegram's rapid expansion into commerce and Web3—adding <strong>Telegram Business</strong> chatbots, shareable <strong>Chat Folders</strong> (<code>t.me/addlist/...</code>), custom <strong>Premium emoji statuses</strong>, and embedded <strong>TON Mini Apps</strong>—gave power users serious automation tools. Unfortunately, organized phishing syndicates weaponized all four features simultaneously into multi-stage account takeover and Toncoin draining campaigns.</p>

<p>Unlike traditional email phishing where you inspect a suspicious domain name, Telegram scams unfold entirely inside native UI modals: a fake verification checkmark next to a support handle, an innocuous "Verify you're human" Mini App inside a shared Chat Folder, or an overly permissive Business Chatbot silently forwarding private messages to an external server. Here is how each vector operates and how to harden your Telegram account.</p>

<figure class="my-6"><img src="/posts/telegram-business-bots-chat-folders-shared-links-spoofing-defense-diagram.svg" alt="Telegram threat chain diagram covering Premium emoji spoofing, Shared Chat Folders and Business Bots, TON Mini App drainers, and zero-trust lockdown" width="1200" height="460" /><figcaption>Modern Telegram attacks chain visual spoofing, shared folders or Business bots, and WebView Mini Apps to bypass standard user vigilance.</figcaption></figure>

<h2>1. Telegram Business Chatbots: The Silent DM Interception Vector</h2>
<p>Telegram Business lets Premium subscribers attach third-party bots (CRM integrations, AI auto-responders, booking assistants) directly to their personal DM inbox under <strong>Settings &rarr; Telegram Business &rarr; Chatbots</strong>. While convenient for freelancers, connecting an untrusted SaaS bot or leaving default scopes wide open creates an immediate privacy catastrophe:</p>

<ul>
  <li><strong>Full Webhook Mirroring:</strong> An authorized Business Chatbot receives <code>business_message</code> webhook events containing sender user IDs, usernames, timestamps, and message text—and can send replies masquerading as your human account without triggering a separate bot-chat label.</li>
  <li><strong>No E2EE on Cloud or Business Chats:</strong> As covered in our <a href="/social/how-to-secure-telegram-account-against-hackers">Telegram account security guide</a>, standard Telegram chats are cloud-stored rather than end-to-end encrypted, and Secret Chats do not work with Business bots. Attaching a third-party bot effectively streams your incoming DMs to whatever VPS or API provider hosts that bot!</li>
  <li><strong>Compromised Bot Tokens:</strong> If an indie developer leaks their Bot API token (<code>123456:ABC-DEF...</code>), attackers immediately inherit read/write access to every Business user's inbox connected to that bot.</li>
</ul>

<h3>Locking Down Business Chatbots</h3>
<ol>
  <li>Open <strong>Settings &rarr; Telegram Business &rarr; Chatbots</strong>. If you do not actively rely on an audited first-party CRM integration, remove every connected bot immediately.</li>
  <li>If you must use an auto-responder, tap the bot entry and restrict <strong>Chats &rarr; Exclude</strong> to block <strong>All Contacts</strong> and <strong>Existing Chats</strong>—allowing automation only on <em>Non-Contacts</em> or specific business inquiry threads.</li>
  <li>Toggle <strong>Reply to messages / Manage messages</strong> permissions strictly to what is required, and disable <em>Read messages</em> or <em>Delete messages</em> if only welcome greetings are needed.</li>
</ol>

<h2>2. Shared Chat Folders (<code>t.me/addlist</code>) &amp; Persistent Feed Poisoning</h2>
<p>Shareable Chat Folders let creators bundle up to 100 channels and groups under a single invite URL. Attackers exploit two quirks of Telegram's folder architecture:</p>
<ul>
  <li><strong>Trojan Channel Injection:</strong> A viral post invites you to tap <em>"Add Crypto News Folder (18 channels)"</em>. Buried at slot #14 is a spoofed Toncoin airdrop channel, a fake Telegram Wallet support bot, or a malware channel distributing trojanized APKs/Windows ZIPs.</li>
  <li><strong>Dynamic Remote Updates:</strong> When you subscribe to someone else's shared folder link, the folder creator can add <em>new</em> channels to that link later. Telegram prompts you with a subtle "Update folder" banner—one careless tap silently joins newly rotated phishing groups!</li>
</ul>

<p><strong>Defense:</strong> Never accept a blind <code>t.me/addlist</code> bundle without unchecking every channel inside the preview sheet first, and delete unused shared folders immediately under <strong>Settings &rarr; Chat Folders</strong>. Always lock down group invites under <strong>Settings &rarr; Privacy and Security &rarr; Invites &rarr; My Contacts</strong> (or <em>Nobody</em> with exceptions) so scam channels cannot pull you in automatically.</p>

<h2>3. Spoofed Support Handles, Custom Emojis &amp; "Safeguard" Bots</h2>
<p>Because Telegram displays bold display names prominently while tucking usernames inside profile sheets—and lets any Premium user set a custom emoji status—impersonators routinely mimic <code>@Telegram</code>, <code>@Wallet</code>, <code>@Fragment</code>, or exchange support desks:</p>

<table>
  <thead>
    <tr>
      <th>Spoofing Technique</th>
      <th>How the UI Tricks Victims</th>
      <th>Forensic Verification Check</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Custom Blue Checkmark Emoji</strong></td>
      <td>Premium emoji icon mimics Telegram's official Verified badge beside display name</td>
      <td>Tap the checkmark: real badges show <em>"This account is verified by Telegram"</em>; fake ones link to an emoji pack</td>
    </tr>
    <tr>
      <td><strong>Homoglyph Usernames</strong></td>
      <td>Swaps Latin <code>l</code> for uppercase <code>I</code> or Cyrillic characters inside bio links</td>
      <td>Check the exact <code>@username</code> field—never trust bio text or display names</td>
    </tr>
    <tr>
      <td><strong>"Official" Phone Number Spoof</strong></td>
      <td>Name field reads <em>"Telegram Security +42777"</em> on a normal user account</td>
      <td>Real Telegram service notices never carry a clickable <em>Block / Add Contact</em> header or voice-call button</td>
    </tr>
    <tr>
      <td><strong>Fake Safeguard CAPTCHA Bot</strong></td>
      <td>Group entry demands tapping "Verify" which launches a credential-stealing Mini App</td>
      <td>Legitimate CAPTCHAs never request your phone number, SMS/Telegram OTP, or TON Connect signature</td>
    </tr>
  </tbody>
</table>

<h2>4. Toncoin (TON) Mini App Drainers &amp; Session Stealers</h2>
<p>As detailed in our <a href="/social/telegram-mini-apps-ton-wallet-web3-phishing-permissions-audit">Telegram Mini Apps &amp; TON Wallet audit</a> and <a href="/social/telegram-bot-token-scams-malicious-authorization-security">Telegram bot token scam guide</a>, WebView Mini Apps run full JavaScript inside Telegram without a traditional browser URL bar. Phishing kits abuse that missing address bar in two ways:</p>
<ol>
  <li><strong>Fake Telegram Login Modals:</strong> A Mini App claims you received a Telegram Premium gift or Fragment username bid, then renders a pixel-perfect Telegram Web login screen asking for your phone number, the 5-digit code sent to your Telegram app, and your 2FA password. Submitting those steals an active MTProto session token in real time!</li>
  <li><strong>Blind TON Connect Transactions:</strong> Clicking "Claim 50 TON" opens Tonkeeper or Telegram Wallet with an encoded smart-contract payload labeled as a tiny fee—actually authorizing an unrestricted jetton/NFT transfer out of your wallet.</li>
</ol>

<p>For high-value accounts, also audit your phone number visibility via our <a href="/social/telegram-username-fragment-ton-phone-number-privacy-guide">Telegram phone number privacy &amp; Fragment guide</a>, and follow these non-negotiable rules:</p>
<ul>
  <li><strong>Telegram Will Never Ask for Login Codes Inside a Bot or Mini App:</strong> A 5-digit login code is strictly for logging into an official Telegram client—never paste it into a WebView or send it to "Support".</li>
  <li><strong>Enforce Cloud Password (2FA) + Passcode Lock:</strong> Go to <strong>Settings &rarr; Privacy and Security &rarr; Two-Step Verification</strong> and set a strong unique password with an encrypted recovery email, plus a local <strong>Passcode Lock</strong>.</li>
  <li><strong>Audit Active Sessions Weekly:</strong> Check <strong>Settings &rarr; Devices</strong> and terminate any unrecognized desktop, web, or API sessions immediately. Remember Telegram imposes a 24-hour security delay before newly logged-in devices can terminate older trusted sessions.</li>
</ul>

<h2>5. Fragment Collectible Escrow Scams &amp; Desktop <code>tdata</code> Theft</h2>
<p>Two adjacent threats frequently accompany Business bot and Toncoin lures:</p>
<ul>
  <li><strong>Fake Fragment Username &amp; Collectible Gift Escrows:</strong> Attackers contact owners of desirable <code>@usernames</code> or Telegram Stars Collectible Gifts offering high TON prices through an external "Fragment Escrow Bot." The bot serves a cloned Fragment interface asking you to connect your TON wallet and sign a smart-contract approval—draining Toncoin and jettons rather than escrowing funds. Always navigate directly to <code>fragment.com</code> in a standalone hardened browser rather than clicking DM escrow bots.</li>
  <li><strong>Telegram Desktop <code>tdata</code> Infostealers:</strong> On Windows and macOS, Telegram Desktop caches your active MTProto authentication keys inside a local <code>tdata</code> folder. If you do not configure a local <strong>Passcode Lock</strong> under <em>Settings &rarr; Privacy and Security &rarr; Local Passcode</em>, any malware or infostealer running under your user account can copy <code>tdata</code> and immediately clone your live Telegram session without needing your SMS OTP or 2FA Cloud Password! Setting a local passcode encrypts the <code>tdata</code> session keys on disk whenever Telegram locks.</li>
  <li><strong>Peer-to-Peer Call IP Exposure &amp; Link Previews:</strong> Even when defending against spoofing, untrusted Telegram contacts can probe your real residential IP address during voice/video calls if Peer-to-Peer (P2P) ICE negotiation connects directly. Go to <strong>Settings &rarr; Privacy and Security &rarr; Calls</strong> and set <strong>Peer-to-Peer</strong> to <strong>Never</strong> (or <em>My Contacts</em>) so calls route exclusively through Telegram relay servers, and disable <strong>Link Previews</strong> inside sensitive Secret Chats so Telegram servers don't pre-fetch URLs you paste.</li>
  <li><strong>Forwarding Attribution &amp; Auto-Delete Timers:</strong> Under <em>Settings &rarr; Privacy and Security &rarr; Forwarded Messages</em>, set <strong>Who can add a link to my account when forwarding my messages</strong> to <strong>Nobody</strong> so scammers cannot forward your benign business replies into pump-and-dump channels as fake endorsements, and enable global <em>Auto-Delete Messages</em> for new chats where long-term archive retention is unnecessary.</li>
</ul>

<h2>6. Verification Checklist for Telegram Defense</h2>
<ul>
  <li>Check <strong>Settings &rarr; Telegram Business &rarr; Chatbots</strong> and remove unauthorized or overly broad DM bots.</li>
  <li>Review <strong>Chat Folders</strong> and purge untrusted <code>t.me/addlist</code> shared bundles; set <strong>Invites</strong> to <em>My Contacts</em>.</li>
  <li>Set <strong>Phone Number &rarr; Who can see my phone number</strong> to <strong>Nobody</strong> and <strong>Who can find me by my number</strong> to <strong>My Contacts</strong>.</li>
  <li>Enable <strong>Two-Step Verification</strong> and verify every <strong>Active Session</strong> under <em>Settings &rarr; Devices</em>.</li>
</ul>

<h2>Frequently Asked Questions</h2>
<h3>Can a Telegram Business Chatbot read my private personal DMs without me noticing?</h3>
<p>Yes. If connected under Telegram Business &rarr; Chatbots with broad chat scopes, the bot receives incoming DM payloads via webhook and can reply directly as your account without separate bot labels.</p>

<h3>How does a Telegram Shared Chat Folder (t.me/addlist) scam work?</h3>
<p>Shared folder links bundle dozens of channels into one tap, mixing legitimate feeds with impersonation channels or pushing newly added scam channels later via folder update prompts.</p>

<h3>Why do scam Telegram accounts have a blue checkmark next to their name?</h3>
<p>Scammers use Telegram Premium custom emoji statuses shaped like blue checkmarks. Tapping a fake checkmark links to an emoji pack, whereas genuine verification displays an official Telegram verification dialog.</p>

<h3>Does Telegram Two-Step Verification stop a Mini App phishing link from stealing my account?</h3>
<p>It stops passive SMS interception, but it cannot stop you from willingly typing both your 5-digit login code and 2FA password into a spoofed Mini App login WebView. Never enter Telegram login credentials inside any bot or Mini App.</p>
""",
    },
    {
        "id": 529,
        "slug": "linkedin-collaborative-articles-resume-ai-scraping-gdpr-removal-guide",
        "title": "Removing Your LinkedIn Profile From Google Search & Third-Party Recruiter Data Brokers (2026)",
        "metaTitle": "Remove LinkedIn Profile From Google & Data Brokers (2026)",
        "metaDescription": "Step-by-step guide to de-indexing your LinkedIn public profile from Google/Bing, disabling AI training and Collaborative Articles attribution, and purging Apollo/Lusha/RocketReach broker clones.",
        "metaKeywords": "remove linkedin from google search, linkedin public profile visibility off, opt out apollo lusha rocketreach, linkedin ai training opt out, linkedin data broker removal",
        "excerpt": "Switching LinkedIn's Public Profile toggle off stops future Google crawling—but cached SERP snippets and third-party recruiter data brokers like Apollo, Lusha, and RocketReach keep serving your scraped job history and email for years. Here is the complete de-indexing and broker purge workflow.",
        "description": "Operational guide to removing your LinkedIn profile from Google Search, opting out of LinkedIn generative AI training, and filing GDPR/CCPA erasure requests with recruiter data brokers.",
        "publishedAt": "2026-12-03T07:50:00.000Z",
        "updatedAt": "2026-12-03T07:50:00.000Z",
        "category": CATEGORY,
        "tags": ["LinkedIn", "OSINT", "Data Brokers", "Google Search", "GDPR"],
        "author": ADITYA,
        "altImage": "Diagram showing LinkedIn de-indexing pipeline from Public Profile toggle and AI training opt-out to Google Search Console and recruiter broker takedowns",
        "svg_badge": "LINKEDIN DE-INDEXING",
        "svg_title_1": "Remove LinkedIn From Google",
        "svg_title_2": "& Recruiter Data Brokers",
        "svg_sub_1": "Disabling LinkedIn Public Profile indexing, AI model training, and",
        "svg_sub_2": "purging cloned profiles from Google, Apollo, Lusha, and RocketReach.",
        "svg_cards": [
            {
                "title": "1. LinkedIn Source",
                "sub": "Stop Fresh Scraping",
                "b1": "Public Profile toggle -> Off",
                "b2": "Disable Generative AI training",
                "b3": "Cut off off-LinkedIn visibility",
            },
            {
                "title": "2. Google Cache",
                "sub": "Force De-Indexing",
                "b1": "404 / noindex takes weeks",
                "b2": "Use Google Outdated Content",
                "b3": "Purge Bing & DuckDuckGo too",
            },
            {
                "title": "3. Broker Clones",
                "sub": "Erase Scraped Copies",
                "b1": "Apollo, Lusha, RocketReach",
                "b2": "ZoomInfo & PeopleDataLabs",
                "b3": "File GDPR / CCPA opt-outs",
            },
        ],
        "diagram_title": "LinkedIn Search De-Indexing & Data Broker Purge Pipeline",
        "diagram_subtitle": "Why hiding Public Profile is only Step 1—and how to clear Google and broker copies",
        "diagram_steps": [
            {
                "title": "Lock LinkedIn",
                "line1": "Turn off Public Profile,",
                "line2": "AI data & Partner visibility",
                "metric": "Stops New Crawls",
            },
            {
                "title": "Purge Search",
                "line1": "Submit LinkedIn URL to",
                "line2": "Google Refresh Outdated tool",
                "metric": "Clears SERP Cache",
            },
            {
                "title": "Audit Clones",
                "line1": "Query your name + employer",
                "line2": "on B2B enrichment brokers",
                "metric": "Finds Cached Profiles",
            },
            {
                "title": "Broker Takedown",
                "line1": "Submit opt-out / GDPR Art.17",
                "line2": "erasure to each aggregator",
                "metric": "Full Footprint Purge",
            },
        ],
        "diagram_takeaway": "Hiding LinkedIn Public Profile does not erase Google caches or recruiter data brokers.",
        "faq": [
            {
                "title": "How long does it take for my LinkedIn profile to disappear from Google after I hide it?",
                "description": "Even after you turn off 'Your profile's public visibility' on LinkedIn, Google does not re-crawl every profile URL immediately. Left alone, cached titles and snippets can linger in Google Search for 2 to 8 weeks. Using Google's 'Refresh Outdated Content' removal tool manually accelerates de-indexing to roughly 24–72 hours once LinkedIn stops serving the public HTML page."
            },
            {
                "title": "Does turning off LinkedIn Public Profile remove my data from Apollo, Lusha, or ZoomInfo?",
                "description": "No. B2B enrichment brokers maintain independent mirrored databases built from historical LinkedIn scrapes, browser-extension contact harvesting by other users, and corporate email permutations. Hiding your LinkedIn profile stops future public scrapes, but you must file individual opt-out or GDPR/CCPA deletion requests directly with each broker."
            },
            {
                "title": "How do I opt out of LinkedIn using my profile and posts for Generative AI training?",
                "description": "Open LinkedIn Settings & Privacy > Data privacy > Data for Generative AI Improvement and toggle the setting to Off. Note that this stops future model training ingestion across covered regions, though it does not delete previously trained model weights—you can also submit LinkedIn's separate Data Processing Objection form if required."
            },
            {
                "title": "If I hide my profile from Google Search, can recruiters inside LinkedIn still find me?",
                "description": "Yes, unless you also restrict internal LinkedIn visibility! Disabling Public Profile visibility only blocks logged-out search engines and anonymous visitors. Signed-in LinkedIn Recruiter seats can still search your profile unless you tighten 'Profile discovery using email/phone', 'Representing your organizations', and 'Profile viewing options'—or hibernate your account entirely."
            },
        ],
        "html": """
<p>If you Google your full name today, there is a high probability your LinkedIn URL sits in the top three search results—paired with your current employer, city, university, and years of experience—right above mirror pages hosted by recruiter enrichment brokers like Apollo.io, RocketReach, Lusha, and ZoomInfo. Even worse, LinkedIn expanded automated <strong>Generative AI training</strong> pipelines and <strong>Collaborative Articles</strong> attribution using member profiles and resumes.</p>

<p>Simply flipping one toggle inside LinkedIn rarely cleans up Google right away, and it never touches the third-party broker copies already circulating across sales and HR tools. To genuinely pull your career history off public search engines and B2B data aggregators, you need a three-stage teardown: <strong>lock down LinkedIn's source settings</strong>, <strong>force search-engine cache invalidation</strong>, and <strong>purge mirrored broker records</strong>.</p>

<figure class="my-6"><img src="/posts/linkedin-collaborative-articles-resume-ai-scraping-gdpr-removal-guide-diagram.svg" alt="LinkedIn de-indexing and broker purge diagram showing source lock, Google Outdated Content removal, clone discovery, and GDPR/CCPA broker takedowns" width="1200" height="460" /><figcaption>Removing your LinkedIn profile from public visibility requires locking source crawls, forcing search cache removal, and scrubbing third-party broker clones.</figcaption></figure>

<h2>Stage 1: Locking LinkedIn's Source Crawl, AI Training &amp; Partner APIs</h2>
<p>Before submitting any search engine removal request, you must stop LinkedIn from serving a crawlable HTML profile page to unauthenticated bots—otherwise Google will simply re-index you on its next pass. As covered in our <a href="/social/linkedin-public-profile-scraping-defense-privacy-lockdown">LinkedIn scraping defense guide</a>, walk through these exact menus on desktop or mobile:</p>

<h3>1. Disable Public Profile Visibility (Google / Bing Indexing)</h3>
<ol>
  <li>Click your avatar &rarr; <strong>Settings &amp; Privacy &rarr; Visibility</strong>.</li>
  <li>Select <strong>Edit your public profile</strong> (opens the Public Profile Settings editor in a new tab).</li>
  <li>In the right-hand rail under <em>Edit Visibility</em>, toggle <strong>Your profile's public visibility</strong> to <strong>Off</strong>.</li>
  <li>Verification test: copy your public <code>linkedin.com/in/your-handle</code> URL and open it inside a fresh Tor or Incognito browser window. You should see an authentication wall or "Profile not found" rather than your name, headline, and experience.</li>
</ol>

<h3>2. Opt Out of Generative AI Training &amp; Off-LinkedIn Discovery</h3>
<ol>
  <li>Return to <strong>Settings &amp; Privacy &rarr; Data privacy</strong>.</li>
  <li>Open <strong>Data for Generative AI Improvement</strong> and toggle <strong>Use my data for training content-creation AI models</strong> to <strong>Off</strong>.</li>
  <li>Inside <strong>Visibility &rarr; Visibility of your profile &amp; network</strong>, disable:
    <ul>
      <li><strong>Profile discovery and visibility off LinkedIn:</strong> Set to <strong>No</strong> (stops third-party partner apps like Outlook, Microsoft Teams, or HR portals from pulling your LinkedIn card via email lookup).</li>
      <li><strong>Profile discovery using email address / phone number:</strong> Set both to <strong>Nobody</strong> or <strong>1st-degree connections</strong>.</li>
      <li><strong>Connections:</strong> Toggle <strong>Who can see your connections</strong> to <strong>Only you</strong> so scrapers and competitors cannot map your colleague graph.</li>
    </ul>
  </li>
  <li>Open <strong>Advertising data &rarr; Data collected on LinkedIn &amp; Third-party data</strong> and opt out of profile-attribute ad targeting and off-LinkedIn inference.</li>
</ol>

<p>If you are actively interviewing while keeping your account alive internally, combine these locks with our <a href="/social/linkedin-stealth-job-search-open-to-work-privacy-guide">stealth job search setup</a> and <a href="/social/linkedin-private-browsing-recruiter-stealth-data-harvesting">Private Mode viewing audit</a>; if you no longer need the platform at all, choose <strong>Account preferences &rarr; Hibernate account</strong> or <strong>Close account</strong> for total internal removal.</p>

<h2>Stage 2: Accelerating Removal From Google, Bing &amp; Search Caches</h2>
<p>Turning off LinkedIn's Public Profile returns a <code>noindex</code> or auth-redirect wall to crawlers, yet Google often keeps displaying your old cached title and employment snippet for weeks until its natural crawl budget refreshes that URL. Force immediate cache clearance instead:</p>

<ol>
  <li>Run an exact Google search: <code>site:linkedin.com/in "Your Full Name"</code> (and check variations of old custom URLs if you renamed your handle).</li>
  <li>Copy every matching LinkedIn URL directly from the Google result (right-click &rarr; <em>Copy link address</em>—ensure you copy the clean canonical <code>https://www.linkedin.com/in/...</code> or country subdomain like <code>in.linkedin.com/in/...</code>).</li>
  <li>Open Google's official <strong>Refresh Outdated Content</strong> tool (<code>search.google.com/search-console/remove-outdated-content</code>) while signed into any Google account.</li>
  <li>Click <strong>New Request</strong>, paste the LinkedIn URL, and submit. Because the logged-out page no longer contains your public name and job text, Google's automated check sees the content removed and typically drops the cached snippet within 24–72 hours!</li>
  <li>Repeat the exact process on <strong>Bing Content Removal</strong> (<code>bing.com/webmasters/tools/contentremoval</code>), which also feeds Yahoo and DuckDuckGo search snippets.</li>
</ol>

<h2>Stage 3: Scrubbing Third-Party Recruiter Data Brokers</h2>
<p>Here is where most privacy audits stop too early: even after LinkedIn vanishes from Google, searching your name still surfaces B2B sales-intelligence and recruiter databases that scraped LinkedIn years ago or harvested your contact card via Chrome extensions installed by colleagues.</p>

<table>
  <thead>
    <tr>
      <th>Data Broker / Enrichment Site</th>
      <th>How It Acquired Your LinkedIn Data</th>
      <th>Direct Removal / Opt-Out Path</th>
      <th>Verification Requirement</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Apollo.io</strong></td>
      <td>Crawled profiles + Gmail/Chrome extension contact sync</td>
      <td><code>apollo.io/privacy-policy/remove-profile</code> (Opt-Out Form)</td>
      <td>Email confirmation link</td>
    </tr>
    <tr>
      <td><strong>RocketReach</strong></td>
      <td>Public web/LinkedIn scraping + email pattern guessing</td>
      <td><code>rocketreach.co/claim-profile</code> or privacy@rocketreach.co</td>
      <td>Profile URL + email verification</td>
    </tr>
    <tr>
      <td><strong>Lusha</strong></td>
      <td>Browser extension crowdsourcing from recruiter contacts</td>
      <td><code>lusha.com/privacy-center</code> (Privacy Removal Form)</td>
      <td>Work/personal email check</td>
    </tr>
    <tr>
      <td><strong>ZoomInfo</strong></td>
      <td>Corporate directory scraping + Outlook/Gmail plugin sync</td>
      <td><code>privacyrequest.zoominfo.com</code> (Do Not Sell / Delete)</td>
      <td>Email verification code</td>
    </tr>
    <tr>
      <td><strong>People Data Labs / Clearbit</strong></td>
      <td>Bulk API licensing &amp; historical dataset aggregation</td>
      <td><code>peopledatalabs.com/opt-out-form</code></td>
      <td>LinkedIn URL + email proof</td>
    </tr>
  </tbody>
</table>

<h3>How Browser Extensions Build Shadow Profiles Behind Your Privacy Toggle</h3>
<p>Even if you locked your Public Profile years ago, B2B data brokers still acquire your work email, phone number, and title through <strong>crowdsourced recruiter Chrome extensions</strong>. Whenever a sales rep or recruiter who is connected to you (or views your signed-in LinkedIn profile) runs plugins from Apollo, Lusha, ContactOut, or Kaspr, those extensions read the DOM inside their authenticated browser tab and sync your profile attributes, company hierarchy, and contact hashes back to their central enrichment cloud.</p>

<p>That is why shrinking your 1st-degree network of unknown "LION" recruiters, hiding your Connections list (<em>Only you</em>), and checking <strong>Settings &rarr; Data privacy &rarr; How LinkedIn uses your data &rarr; Social, economic, and workplace research</strong> matter just as much as toggling off Google visibility. In addition, swap your primary LinkedIn login email to a dedicated alias (using SimpleLogin, addy.io, or Proton Pass) rather than the personal Gmail address printed on your PDF resume; doing so prevents B2B identity-resolution tables from automatically joining your active LinkedIn ID with leaked marketing databases or consumer shopping profiles. If you keep your account open solely for selective networking, verify under <strong>Settings &rarr; Visibility &rarr; Visibility of your LinkedIn activity &rarr; Manage active status</strong> that your green online dot is hidden from strangers and set <strong>Mentioned by others</strong> to <strong>Off</strong> so third-party newsletters cannot tag your profile into public feeds.</p>

<h3>Hibernate vs. Permanent Closure vs. GDPR Article 17 Erasure</h3>
<p>Before submitting broker opt-outs, check one often-forgotten LinkedIn feature: <strong>Collaborative Articles</strong> and public comments. Any answer you contributed to an AI-generated Collaborative Article, public group post, or influencer thread stays publicly indexed under your name unless deleted inside <strong>Activity &rarr; Comments / Posts</strong>. Delete old public replies before hibernating your account.</p>

<ul>
  <li><strong>Hibernate Account:</strong> Temporarily hides your profile, endorsements, and search visibility internally across LinkedIn without destroying your connection graph or message history—ideal during sensitive personal periods or breaks.</li>
  <li><strong>Close Account:</strong> Permanently schedules your account, endorsements, and profile nodes for deletion after a short grace window, though messages you sent to other members remain inside their inboxes labeled <em>LinkedIn Member</em>.</li>
  <li><strong>GDPR / DPDP / CCPA Formal Erasure:</strong> If you require verified deletion of backup logs, ad-inference segments, or AI training artifacts beyond standard UI closure, submit LinkedIn's Privacy Help / Data Rights request form citing your jurisdictional statutory erasure right.</li>
</ul>

<p>When emailing stubborn data brokers that ignore automated web forms (especially if you reside in the EU/UK under GDPR Article 17, California under CCPA/CPRA, or India under DPDP Act data-principal erasure rights), send a concise erasure notice citing your exact profile URL on their domain, asserting withdrawal of consent, and requesting written confirmation of deletion from both public lookup pages and downstream API caches. Keep a dated screenshot log of each broker confirmation email—some B2B aggregators periodically re-ingest fresh public company org charts during quarterly dataset refreshes, so scheduling a 90-day self-search audit catches re-listed records before recruiters scrape them again. Pair this with our broader <a href="/social/doxxing-osint-defense-checklist-social-media-username-hygiene">anti-doxxing OSINT checklist</a> to sweep consumer people-search sites at the same time.</p>

<h2>4. Verification Checklist for LinkedIn &amp; Broker Removal</h2>
<ul>
  <li>Confirm <strong>Your profile's public visibility</strong> is <strong>Off</strong> and verified in an Incognito browser window.</li>
  <li>Toggle <strong>Data for Generative AI Improvement</strong> and <strong>Profile discovery off LinkedIn</strong> to <strong>Off / No</strong>.</li>
  <li>Submit all regional LinkedIn subdomains (<code>www.</code>, <code>in.</code>, <code>uk.</code>) to Google's <strong>Refresh Outdated Content</strong> and Bing Content Removal tools.</li>
  <li>Audit and submit opt-out requests to Apollo, RocketReach, Lusha, ZoomInfo, and People Data Labs, then re-check Google 14 days later.</li>
</ul>

<h2>Frequently Asked Questions</h2>
<h3>How long does it take for my LinkedIn profile to disappear from Google after I hide it?</h3>
<p>Natural re-crawling can take 2 to 8 weeks. Submitting your LinkedIn URL to Google's Refresh Outdated Content tool once Public Profile visibility is Off usually clears the cached result in 24 to 72 hours.</p>

<h3>Does turning off LinkedIn Public Profile remove my data from Apollo, Lusha, or ZoomInfo?</h3>
<p>No. Those brokers operate independent scraped and crowdsourced databases. You must submit separate opt-out or GDPR/CCPA erasure requests directly to each broker.</p>

<h3>How do I opt out of LinkedIn using my profile and posts for Generative AI training?</h3>
<p>Go to <em>Settings &amp; Privacy &rarr; Data privacy &rarr; Data for Generative AI Improvement</em> and toggle the training switch to <strong>Off</strong>.</p>

<h3>If I hide my profile from Google Search, can recruiters inside LinkedIn still find me?</h3>
<p>Yes. Disabling Public Profile visibility only blocks logged-out search engines and anonymous visitors. Signed-in LinkedIn members and recruiters can still view your profile unless you tighten internal discovery settings or hibernate your account.</p>
""",
    },
    {
        "id": 530,
        "slug": "mastodon-fediverse-authorized-fetch-dm-plaintext-security-realities",
        "title": "Mastodon Direct Message Privacy Realities: Why Mention-Only Posts Are Not End-to-End Encrypted (2026)",
        "metaTitle": "Mastodon DM Privacy Realities: Why DMs Are Plaintext (2026)",
        "metaDescription": "Technical breakdown of Mastodon and ActivityPub Direct Messages: why mention-only posts aren't E2EE, how accidental @mentions leak DMs, server admin DB access, and Authorized Fetch.",
        "metaKeywords": "mastodon direct messages encrypted, mastodon mention only post leak, activitypub dm security, mastodon authorized fetch, mastodon admin read dms",
        "excerpt": "Mastodon labels its 'Mentioned people only' visibility setting as Direct Messages—leading users to assume Signal-style secrecy. Under ActivityPub, however, Mastodon DMs are unencrypted Postgres rows and JSON payloads readable by every participating server admin, and tagging one extra @handle leaks the entire thread.",
        "description": "Architectural security analysis of Mastodon and ActivityPub Direct Messages, Authorized Fetch signature enforcement, accidental @mention leaks, and safe operational rules.",
        "publishedAt": "2026-12-03T08:20:00.000Z",
        "updatedAt": "2026-12-03T08:20:00.000Z",
        "category": CATEGORY,
        "tags": ["Mastodon", "ActivityPub", "Fediverse", "Encryption", "Privacy"],
        "author": DEEPAK,
        "altImage": "Diagram illustrating Mastodon ActivityPub Direct Message JSON delivery across federated instances, server admin database plaintext access, and @mention leak risk",
        "svg_badge": "FEDIVERSE CRYPTO AUDIT",
        "svg_title_1": "Mastodon DM Realities:",
        "svg_title_2": "Plaintext & Fetch Limits",
        "svg_sub_1": "Why ActivityPub 'Mentioned people only' DMs are readable by server",
        "svg_sub_2": "admins, vulnerable to @mention leaks, and only transport-protected.",
        "svg_cards": [
            {
                "title": "Zero E2EE in DMs",
                "sub": "Plaintext Server DB",
                "b1": "Same Note schema as public",
                "b2": "Stored unencrypted in Postgres",
                "b3": "Both server admins can read",
            },
            {
                "title": "@Mention Leak Trap",
                "sub": "Addressing Semantics",
                "b1": "Adding @bob mid-thread leaks",
                "b2": "Remote servers relay copies",
                "b3": "No cryptographic forward sec.",
            },
            {
                "title": "Server Hardening",
                "sub": "Authorized Fetch",
                "b1": "Enable Authorized Fetch",
                "b2": "Audit instance privacy rules",
                "b3": "Move secrets to Signal E2EE",
            },
        ],
        "diagram_title": "Mastodon Mention-Only DM Delivery & Plaintext Exposure Path",
        "diagram_subtitle": "How ActivityPub Direct Messages cross sender and recipient servers without encryption",
        "diagram_steps": [
            {
                "title": "Compose Mention",
                "line1": "Client sets visibility=direct",
                "line2": "& lists @recipient in to:",
                "metric": "Plaintext JSON Note",
            },
            {
                "title": "Sender Postgres",
                "line1": "Origin Mastodon server saves",
                "line2": "message body & signs HTTP",
                "metric": "Admin #1 Can Read",
            },
            {
                "title": "Federated Delivery",
                "line1": "TLS HTTP POST delivers Note",
                "line2": "to recipient server inbox",
                "metric": "Admin #2 Can Read",
            },
            {
                "title": "Threat & Defense",
                "line1": "Any added @mention joins;",
                "line2": "use Signal for true secrets",
                "metric": "Authorized Fetch Only",
            },
        ],
        "diagram_takeaway": "Mastodon DMs are access-controlled database rows—never treat them as E2EE.",
        "faq": [
            {
                "title": "Are Mastodon Direct Messages end-to-end encrypted?",
                "description": "No. Mastodon and standard ActivityPub do not have end-to-end encryption (E2EE) for Direct Messages. 'Mentioned people only' posts are normal JSON-LD ActivityPub Note objects encrypted only in transit over HTTPS/TLS between servers, and stored in plaintext inside the PostgreSQL databases of both your instance and every recipient's instance."
            },
            {
                "title": "Can a Mastodon server administrator read my Direct Messages?",
                "description": "Yes. Both your home instance's system administrators and the administrators of the recipient's server (plus anyone with root database or backup access on either VPS) can technically read Direct Message text and inspect attachments stored on their servers. Mastodon only restricts ordinary web users from fetching the post via API permissions."
            },
            {
                "title": "How can someone accidentally leak a Mastodon DM with an @mention?",
                "description": "In Mastodon, DM access is governed strictly by who is @mentioned in that individual reply. If Alice and Bob are having a private DM thread and Bob replies while casually typing 'Yeah, like @charlie said yesterday' without realizing @charlie is a live handle mention, Mastodon immediately delivers that reply—and exposes the thread context—to Charlie's server!"
            },
            {
                "title": "What does Mastodon Authorized Fetch (Secure Mode) actually protect?",
                "description": "Authorized Fetch forces remote servers and scrapers to present a valid HTTP Signature tied to an active, unblocked Fediverse actor before fetching public profile or post JSON. It stops anonymous unauthenticated scraping of public profiles and enforces server/user blocks at the fetch layer, but it does NOT encrypt Direct Messages."
            },
        ],
        "html": """
<p>Migrating from X, Discord, or WhatsApp onto Mastodon creates a persistent and dangerous misconception: users tap the <strong>"Mentioned people only"</strong> globe/at-sign icon (labeled <em>Direct Message</em> in many third-party clients) and assume their conversation is sealed like a <a href="/social/signal-private-groups-sealed-sender-cryptography-guide">Signal encrypted chat</a>. In reality, Mastodon's underlying <strong>ActivityPub</strong> protocol has <strong>no end-to-end encryption whatsoever</strong>.</p>

<p>Because Mastodon Direct Messages are simply regular microblog posts with a restricted addressing field, misunderstanding how they are stored, federated, and delivered exposes users to two catastrophic mistakes: trusting hobbyist server admins with confidential disclosures, and accidentally CC'ing third parties into private threads via casual <code>@username</code> mentions.</p>

<figure class="my-6"><img src="/posts/mastodon-fediverse-authorized-fetch-dm-plaintext-security-realities-diagram.svg" alt="Mastodon ActivityPub Direct Message delivery diagram showing plaintext JSON Note, sender and recipient Postgres server admin visibility, and @mention leak vector" width="1200" height="460" /><figcaption>Mastodon Direct Messages rely solely on server access-control flags and HTTPS transport—both participating instances store plaintext copies in PostgreSQL.</figcaption></figure>

<h2>1. Under the Hood: A Mastodon DM Is Just an Addressed Post</h2>
<p>In the ActivityPub W3C specification (see also our <a href="/social/threads-fediverse-activitypub-federation-privacy-guide">Threads &amp; ActivityPub federation analysis</a> and <a href="/social/mastodon-activitypub-server-migration-key-rotation-guide">Mastodon migration architecture guide</a>), Mastodon does not have a dedicated encrypted messaging protocol like Signal's Double Ratchet or Matrix's Olm/Megolm. Every status you write—whether Public, Unlisted, Followers-Only, or Direct—is serialized into the exact same JSON-LD <code>Note</code> object:</p>

<pre><code>{
  "type": "Note",
  "published": "2026-12-03T08:15:00Z",
  "attributedTo": "https://mastodon.example/users/alice",
  "to": ["https://social.other/users/bob"],
  "cc": [],
  "content": "&lt;p&gt;&lt;span class='h-card'&gt;@bob&lt;/span&gt; Meet at 4pm.&lt;/p&gt;"
}</code></pre>

<p>When Alice sends this "Direct" post to Bob:</p>
<ol>
  <li><strong>Plaintext Persistence on Server #1:</strong> <code>mastodon.example</code> writes the message body in cleartext into its PostgreSQL <code>statuses</code> table (with <code>visibility = 3</code> for direct).</li>
  <li><strong>HTTP Signature + TLS Delivery:</strong> Server #1 signs the HTTP POST request using Alice's server-held RSA private key and pushes the JSON payload over standard HTTPS/TLS to <code>social.other/inbox</code>.</li>
  <li><strong>Plaintext Persistence on Server #2:</strong> <code>social.other</code> verifies the HTTP signature and writes its own cleartext copy into its own PostgreSQL database and Redis/Sidekiq caches!</li>
</ol>

<p>Notice what happens if you message users across five different servers in one group thread: <strong>all five independent server databases—and their automated S3 backups—receive permanent plaintext copies</strong> of every message and media attachment.</p>

<h2>2. The Accidental <code>@mention</code> Leak &amp; Third-Party Client Confusion</h2>
<p>Because Mastodon derives recipient permissions dynamically from the <code>@handles</code> parsed out of each individual post body (plus the explicit <code>to:</code> header), Mastodon DMs suffer from a notorious social-engineering and UX trap:</p>
<ul>
  <li><strong>Mentioning Someone Adds Them Instantly:</strong> If Alice and Bob are discussing a confidential HR issue via Mastodon DM and Bob replies, <em>"Wait until @carol hears about this"</em>—without escaping the <code>@</code>—Mastodon resolves <code>@carol@their.server</code>, adds Carol to the <code>to:</code> array, and delivers that reply straight into Carol's Private Mentions inbox! Even worse, if Carol clicks the reply in some clients, she sees who else was tagged on that message.</li>
  <li><strong>Quoted / Boosted Confusion &amp; Deleting Failures:</strong> While Mastodon prevents boosting Direct posts natively, modified ActivityPub servers or buggy third-party federated software do not always enforce strict Mastodon visibility semantics identically. Furthermore, sending a <code>Delete</code> activity asks remote servers politely to drop the row—a malicious or offline remote server can retain its local copy forever.</li>
  <li><strong>Media URL Predictability:</strong> Uploaded images in DMs often live on public CDN buckets (like Wasabi or Cloudflare R2) with unguessable random filenames rather than authenticated per-request tokens. Anyone who obtains the raw media attachment URL can fetch the image without logging into Mastodon!</li>
</ul>

<h2>3. Mastodon vs. Bluesky vs. Signal: Messaging Security Matrix</h2>
<p>Before deciding where to hold sensitive conversations across federated and encrypted networks (compare with our <a href="/social/bluesky-custom-moderation-labelers-ozone-mutelists-privacy-guide">Bluesky moderation &amp; DM privacy guide</a>), compare their real cryptographic boundaries:</p>

<table>
  <thead>
    <tr>
      <th>Platform</th>
      <th>DM Encryption Model</th>
      <th>Can Server Admin Read DMs?</th>
      <th>Risk of Accidental Audience Leak</th>
      <th>Safe For</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Mastodon (ActivityPub)</strong></td>
      <td>TLS in transit only; plaintext DB at rest</td>
      <td><strong>Yes</strong> (both sender &amp; recipient admins)</td>
      <td><strong>High</strong> (any live <code>@mention</code> adds recipient)</td>
      <td>Public-adjacent quick coordination only</td>
    </tr>
    <tr>
      <td><strong>Bluesky Chat (ATProto)</strong></td>
      <td>TLS + centralized chat server (E2EE planned, not active)</td>
      <td><strong>Yes</strong> (Bluesky chat service)</td>
      <td>Low (explicit DM room membership)</td>
      <td>Casual non-sensitive DMs</td>
    </tr>
    <tr>
      <td><strong>Matrix (Element)</strong></td>
      <td>Olm / Megolm E2EE (when enabled per room)</td>
      <td>No (if E2EE active &amp; keys verified)</td>
      <td>Low (explicit room invites)</td>
      <td>Self-hosted federated team messaging</td>
    </tr>
    <tr>
      <td><strong>Signal</strong></td>
      <td>Double Ratchet + PQXDH + Sealed Sender</td>
      <td><strong>No</strong> (Zero-knowledge relay)</td>
      <td>Very Low (Safety Number verification)</td>
      <td>Journalism, credentials, sensitive personal talk</td>
    </tr>
  </tbody>
</table>

<h2>4. What Authorized Fetch (Secure Mode) Actually Fixes—and What It Doesn't</h2>
<p>If you administer your own Mastodon instance—or choose a privacy-conscious community server—you will frequently see the term <strong>Authorized Fetch</strong> (formerly <em>Secure Mode</em>, toggled via <code>AUTHORIZED_FETCH=true</code> in <code>.env.production</code>).</p>

<p>Here is what Authorized Fetch actually accomplishes:</p>
<ol>
  <li><strong>Blocks Anonymous JSON Scraping:</strong> Normally, anyone can curl <code>https://mastodon.example/@alice.json</code> without an account to harvest posts, profile metadata, and follower counts. Authorized Fetch requires every incoming ActivityPub GET request to carry a valid cryptographic <strong>HTTP Signature</strong> from an actor on an allowed remote instance.</li>
  <li><strong>Enforces Instance &amp; Account Blocks:</strong> If your server suspends <code>spam-scraper.tld</code> or you block <code>@stalker@other.tld</code>, Authorized Fetch prevents that server or user from bypassing the block by fetching your public post URLs anonymously.</li>
  <li><strong>What It Does NOT Do:</strong> Authorized Fetch does <em>not</em> encrypt your DMs, does <em>not</em> stop your own instance admin from reading your database, and does <em>not</em> stop an approved remote server from re-sharing data it legitimately fetched.</li>
</ol>

<h2>5. Full-Text Search Indexing, Relays &amp; Single-User Instance Tradeoffs</h2>
<p>Beyond Direct Messages, two structural Fediverse behaviors determine who can discover and archive your Mastodon footprint:</p>
<ul>
  <li><strong>Full-Text Search &amp; <code>discoverable</code> Opt-Ins:</strong> Mastodon 4.2+ introduced opt-in full-text post search via Elasticsearch/OpenSearch. Under <em>Preferences &rarr; Profile &rarr; Privacy &amp; Reach</em>, verify <strong>Include public posts in search results</strong> is <strong>Off</strong> unless you intentionally want strangers indexing your public posts. Note that Direct and Followers-Only posts are excluded from Mastodon's search index—yet third-party ActivityPub relay scrapers regularly ignore soft metadata tags like <code>noindex</code> on public posts.</li>
  <li><strong>Self-Hosting a Single-User Instance (GoToSocial / Mastodon VPS):</strong> Running your own single-user server eliminates the risk of a curious community admin browsing your PostgreSQL <code>statuses</code> table—and gives you direct SSH control over <code>AUTHORIZED_FETCH=true</code>, backup encryption, and retention pruning. However, federation is inherently two-sided: the moment you DM someone on <code>mastodon.social</code> or <code>infosec.exchange</code>, that remote server still receives and stores a plaintext copy in its own database! Even if you enable automated post-deletion timers (<em>Preferences &rarr; Automated post deletion</em>) to prune statuses older than 14 days on your home server, remote servers retain their copies unless they honor every asynchronous <code>Delete</code> queue job reliably.</li>
  <li><strong>Quote &amp; Interaction Visibility Edge Cases:</strong> When replying inside a long mixed-visibility thread, third-party Mastodon clients sometimes default your reply to the parent post's visibility—or silently downgrade/upgrade visibility if you tap the globe icon carelessly. Always visually verify the <strong>at-sign (@) Direct icon</strong> vs. <strong>padlock Followers-only icon</strong> before hitting Publish.</li>
  <li><strong>Best-Effort Deletion vs. Immutable Federation Caches:</strong> Unlike centralized platforms where deleting a DM removes the only canonical database row, Mastodon emits a signed ActivityPub <code>Delete</code> tombstone to remote servers. If a recipient's server is offline during the retry window, runs modified fork code, or maintains unpruned PostgreSQL backups, your "deleted" Direct post remains stored on that remote host indefinitely.</li>
  <li><strong>Account Migration Key Hygiene:</strong> Moving from a leaky server to a private one via Mastodon's <code>Move</code> alias workflow transfers followers automatically, yet <em>historical Direct Messages do not migrate</em>—they stay behind in your old instance's database until you manually delete them or close the old account. Before triggering an account move, purge sensitive DMs on the origin host and audit your authorized OAuth third-party mobile apps under <em>Preferences &rarr; Account &rarr; Authorized apps</em> so stale tokens cannot read your <code>read:conversations</code> scope. Also note that Mastodon's native CSV/JSON data export archive includes your sent posts and bookmarks, so store downloaded backups inside an encrypted container rather than leaving them in an unencrypted Downloads folder.</li>
</ul>

<h2>6. Practical Hardening Rules for Mastodon Users</h2>
<ul>
  <li><strong>Never Send Passwords, Phone Numbers, or Legal Secrets in Mastodon DMs:</strong> Treat every "Mentioned people only" post as an unencrypted postcard routed through two volunteer-run mailrooms. Place a Signal username or SimpleX invite link in your bio (or send an initial DM strictly to exchange Signal details).</li>
  <li><strong>Audit Your Instance Operator's Privacy Policy &amp; Backup Hygiene:</strong> Check who runs your server, whether full-disk encryption and retention limits are documented, and whether <code>AUTHORIZED_FETCH=true</code> is enabled.</li>
  <li><strong>Harden Your Account Preferences:</strong> Under <strong>Preferences &rarr; Profile &rarr; Privacy &amp; Reach</strong>, enable <strong>Opt out of search engine indexing</strong>, disable <strong>Suggest account to others</strong>, and enable <strong>Require follow requests</strong> if you want tighter control over followers-only posts.</li>
  <li><strong>Use Two-Factor Authentication (TOTP / WebAuthn):</strong> Lock down <strong>Preferences &rarr; Account &rarr; Two-factor authentication</strong> with an authenticator app or hardware security key so an account hijack cannot read your historical Private Mentions inbox.</li>
</ul>

<h2>Frequently Asked Questions</h2>
<h3>Are Mastodon Direct Messages end-to-end encrypted?</h3>
<p>No. Mastodon DMs are standard ActivityPub Note objects protected only by HTTPS in transit and stored in plaintext inside the databases of both sender and recipient servers.</p>

<h3>Can a Mastodon server administrator read my Direct Messages?</h3>
<p>Yes. Administrators with database or backup access on either your home instance or the recipient's instance can read Direct Message text and access attached media.</p>

<h3>How can someone accidentally leak a Mastodon DM with an @mention?</h3>
<p>Because Mastodon grants DM visibility per post based on who is <code>@mentioned</code>, casually typing another user's handle inside a reply immediately delivers that reply to the third party's instance.</p>

<h3>What does Mastodon Authorized Fetch (Secure Mode) actually protect?</h3>
<p>Authorized Fetch forces incoming ActivityPub requests to carry valid HTTP Signatures from non-blocked servers, blocking anonymous scraping and enforcing blocklists—but it does not encrypt Direct Messages.</p>
""",
    },
    {
        "id": 531,
        "slug": "discord-age-assurance-face-scan-safety-alerts-privacy-audit-guide",
        "title": "Discord Safety Alerts, Teen DM Filters & Age Verification Data Handling: Complete Privacy Audit (2026)",
        "metaTitle": "Discord Age Verification, Face Scan & Safety Alerts Audit (2026)",
        "metaDescription": "Technical privacy audit of Discord's Teen Safety Defaults, Sensitive Media filters, Safety Alerts, and biometric facial age-estimation / ID verification vendors (k-ID, Persona).",
        "metaKeywords": "discord age verification face scan privacy, discord safety alerts teen dm filter, discord k-id age assurance, discord sensitive media filter audit, discord privacy settings 2026",
        "excerpt": "Discord's global Teen Safety Defaults and Safety Alerts aim to block unsolicited DMs and grooming links—while age-gated channels trigger facial age-estimation selfies or government ID checks via external vendors. Here is what stays on-device, what leaves to third parties, and how to audit every privacy switch.",
        "description": "Complete privacy audit of Discord Teen Safety Defaults, Safety Alerts, automated DM scanning, and biometric/ID age assurance data retention.",
        "publishedAt": "2026-12-03T08:50:00.000Z",
        "updatedAt": "2026-12-03T08:50:00.000Z",
        "category": CATEGORY,
        "tags": ["Discord", "Age Verification", "Biometrics", "Privacy", "Teen Safety"],
        "author": ADITYA,
        "altImage": "Diagram illustrating Discord Safety Alerts, Teen DM filters, and Age Assurance branching between on-device facial estimation and third-party ID checks",
        "svg_badge": "DISCORD PRIVACY AUDIT",
        "svg_title_1": "Discord Age Verification,",
        "svg_title_2": "Safety Alerts & DM Audit",
        "svg_sub_1": "Auditing Discord's Teen DM filters, automated Safety Alerts, and what",
        "svg_sub_2": "facial age estimation vs. ID upload vendors retain on your account.",
        "svg_cards": [
            {
                "title": "Safety Alerts",
                "sub": "Automated DM Scans",
                "b1": "Flags new-sender DM patterns",
                "b2": "Hashes / scans sensitive media",
                "b3": "No E2EE on Discord text DMs",
            },
            {
                "title": "Age Assurance",
                "sub": "Face vs ID Flows",
                "b1": "On-device / ephemeral selfie",
                "b2": "Fallback ID upload to vendor",
                "b3": "Stores age-group token only",
            },
            {
                "title": "Hardening Steps",
                "sub": "Account & Telemetry",
                "b1": "Disable server member DMs",
                "b2": "Turn off personalization logs",
                "b3": "Verify DAVE voice/video E2EE",
            },
        ],
        "diagram_title": "Discord Teen Safety Defaults & Age Assurance Data Handling Flow",
        "diagram_subtitle": "How Discord routes unsolicited DMs, sensitive media scanning, and biometric/ID age checks",
        "diagram_steps": [
            {
                "title": "Teen DM Gate",
                "line1": "Routes non-friend server DMs",
                "line2": "to Message Requests + Alerts",
                "metric": "Blocks Cold DMs",
            },
            {
                "title": "Media Classifier",
                "line1": "Blurs explicit images & scans",
                "line2": "hashes via server classifiers",
                "metric": "Plaintext Text DMs",
            },
            {
                "title": "Age Verification",
                "line1": "Video selfie age estimate or",
                "line2": "ID vendor check returns token",
                "metric": "Audit Vendor Retention",
            },
            {
                "title": "Privacy Hardening",
                "line1": "Disable telemetry, tighten",
                "line2": "DMs & verify DAVE voice E2EE",
                "metric": "Minimal Footprint",
            },
        ],
        "diagram_takeaway": "Discord text DMs are server-scanned, not E2EE—lock down DMs, telemetry, and ID uploads.",
        "faq": [
            {
                "title": "Does Discord store my face scan video or ID photo after age verification?",
                "description": "Discord uses third-party age-assurance partners (such as k-ID or Persona depending on region and flow). Video-selfie facial age estimation is designed to run locally on-device or discard video frames immediately after computing an age bracket, while manual ID-document appeals are retained temporarily by the verification vendor under its retention schedule before deletion—Discord receives only the verified age-status outcome token. Always check the vendor disclosure screen before uploading a government ID."
            },
            {
                "title": "Are Discord text DMs end-to-end encrypted if I turn off Sensitive Media filters?",
                "description": "No. While Discord rolled out the DAVE protocol for end-to-end encrypted Voice and Video calls, Discord text messages, images, and DMs remain server-hosted and unencrypted against Discord's servers regardless of whether you set Sensitive Media Filters to Show, Blur, or Block."
            },
            {
                "title": "What do Discord Safety Alerts show when a teen receives a suspicious DM?",
                "description": "Safety Alerts trigger a non-intrusive warning banner inside a DM when Discord's automated heuristics detect unusual patterns—such as an unfamiliar sender messaging a teen account without shared friends, rapid multi-server outreach, or suspicious links—prompting the recipient to ignore, block, or report without automatically forwarding message text to parents."
            },
            {
                "title": "Does turning on Discord Family Center let parents read a teen's private DMs?",
                "description": "No. Family Center shares high-level activity metadata—such as recently added friends, newly joined servers, and total counts of users messaged or called in the past 7 days—without exposing message text, attachments, or voice audio."
            },
        ],
        "html": """
<p>Over the past two years, Discord overhauled its minor-protection and content-gating stack—rolling out mandatory <strong>Teen Safety Defaults</strong>, proactive <strong>Safety Alerts</strong> on unfamiliar DMs, granular <strong>Sensitive Media Filters</strong>, and biometric/ID-based <strong>Age Assurance</strong> flows for age-restricted channels and regional compliance (including UK Online Safety Act and EU/Australian age checks).</p>

<p>While these guardrails meaningfully reduce unsolicited grooming DMs and phishing links, they also raise sharp privacy questions for both teens and adult users: does a facial age-estimation selfie leave your phone? What does Discord scan inside your DMs when Safety Alerts fire? And how much data flows to third-party verification partners? Let's audit the entire Discord safety and privacy architecture.</p>

<figure class="my-6"><img src="/posts/discord-age-assurance-face-scan-safety-alerts-privacy-audit-guide-diagram.svg" alt="Discord Safety Alerts and Age Assurance flow diagram showing Teen DM gating, media classification, face-scan vs ID vendor verification, and privacy hardening" width="1200" height="460" /><figcaption>Discord gates cold DMs and media on the server while routing age checks through facial-estimation or ID verification flows that return an age-status token.</figcaption></figure>

<h2>1. What Discord Safety Alerts &amp; Teen DM Filters Actually Inspect</h2>
<p>When Discord flags an account as under 18 (or when an adult retains protective defaults), two server-side defensive layers engage automatically inside Direct Messages:</p>
<ul>
  <li><strong>Message Requests Quarantine:</strong> DMs from strangers who share a public server—but are not on your Friends list—do not drop into your primary DM list. They sit quarantined inside <strong>Message Requests</strong> where images are blurred and clicking Accept is required before full chat interaction begins.</li>
  <li><strong>Safety Alerts Heuristics:</strong> Discord's trust-and-safety models analyze metadata signals on incoming DMs: account age disparity, sudden bursts of cold DMs across multiple servers, unverified external links, and known scam signatures. When triggered, Discord injects a warning banner inside the DM header letting the user mute, block, or view safety tips in one tap.</li>
  <li><strong>Sensitive Media &amp; Explicit Image Classifiers:</strong> Under <strong>User Settings &rarr; Content &amp; Social</strong>, Discord runs automated image and video classifiers plus perceptual hash matching (like PhotoDNA/CSAM hashes) across attachments. Teens are locked into <strong>Blur</strong> or <strong>Block</strong> for DMs from non-friends and cannot toggle explicit content back to <em>Show</em> without age assurance.</li>
</ul>

<p><strong>Critical Encryption Reality:</strong> Unlike Discord's newer <a href="/social/discord-voice-end-to-end-encryption-dave-protocol-server-opsec">DAVE end-to-end encryption for Voice and Video calls</a>, <strong>all Discord text DMs, file uploads, and server messages are stored in plaintext on Discord's servers</strong>. Turning off Sensitive Media Filters or Safety Alerts does not make your text DMs private from Discord or from law-enforcement subpoenas.</p>

<h2>2. Age Assurance: Facial Age Estimation vs. Government ID Checks</h2>
<p>When a user attempts to toggle restricted settings, enter an 18+ age-gated channel, or appeal an erroneous automated under-18 classification, Discord presents an <strong>Age Assurance</strong> prompt powered by third-party verification partners (such as <strong>k-ID</strong> or <strong>Persona</strong> depending on region and flow). Before clicking Start, inspect the difference between the two verification paths:</p>

<table>
  <thead>
    <tr>
      <th>Verification Method</th>
      <th>Data Captured</th>
      <th>Processing &amp; Retention</th>
      <th>Privacy Risk Profile</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Facial Age Estimation (Video Selfie)</strong></td>
      <td>Short camera capture estimating facial geometry age bracket</td>
      <td>Processed on-device or discarded immediately post-inference; vendor returns pass/fail token</td>
      <td><strong>Lower risk</strong> (no government ID number, address, or legal name linked)</td>
    </tr>
    <tr>
      <td><strong>Government ID Document Upload</strong></td>
      <td>High-res photo of passport/driver's license + selfie liveness check</td>
      <td>Uploaded to external verification vendor (e.g., Persona/k-ID); temporarily retained per vendor window before deletion</td>
      <td><strong>Higher risk</strong> (exposes legal name, DOB, &amp; ID document to third-party processor)</td>
    </tr>
    <tr>
      <td><strong>Automated Account Age Inference</strong></td>
      <td>Account tenure, server metadata, device/activity signals</td>
      <td>Internal Discord ML model estimates likely age tier passively</td>
      <td>No extra biometric upload, but prone to false-positive teen locks</td>
    </tr>
  </tbody>
</table>

<p>Compare this model with <a href="/social/linkedin-identity-verification-clear-persona-biometric-data-retention">LinkedIn's Persona/CLEAR biometric verification audit</a>: whenever possible, choose <strong>Facial Age Estimation</strong> over uploading a passport or driver's license if you only need to unlock 18+ Discord channel visibility. If a verification prompt asks for a government ID and you do not strictly need age-gated server access, weigh whether an anonymous chat account truly warrants handing a legal ID scan to an external processor—and never fall for fake "Discord Age Verification Bot" scams inside server DMs, which are credential and <a href="/social/discord-token-stealers-qr-login-scams-account-recovery">QR token stealers</a>!</p>

<h2>3. Family Center vs. Telemetry: What Parents &amp; Discord Actually Collect</h2>
<p>Discord's optional <strong>Family Center</strong> lets parents link their own Discord account to a teen's account by scanning an in-app QR code. Crucially, Family Center is designed around transparency rather than secret surveillance:</p>
<ul>
  <li>Both the parent and teen must accept the link, and the teen sees exactly what the parent dashboard displays.</li>
  <li>Parents see <strong>counts and identifiers</strong> of newly added friends, recently joined servers, and users messaged or called in the last 7 days—<em>not</em> message text, images, or voice audio.</li>
</ul>

<p>Meanwhile, Discord's own client telemetry pipeline logs far more granular interaction data by default unless locked down. As detailed in our <a href="/social/discord-family-center-teen-safety-telemetry-data-collection-audit">Discord telemetry &amp; ad-profiling audit</a>, walk through <strong>User Settings &rarr; Data &amp; Privacy</strong> on every account (teen or adult) and turn <strong>Off</strong>:</p>
<ol>
  <li><strong>Use data to improve Discord</strong> (stops behavioral event logging of client navigation, click patterns, and feature usage).</li>
  <li><strong>Use data to personalize my Discord experience</strong> (halts automated interest profiling across servers and Quests).</li>
  <li><strong>In-game rewards (aka Quests)</strong> and <strong>Use my activity status</strong> under <em>Activity Privacy</em> so Discord stops broadcasting which apps, Steam games, or Spotify tracks are running on your PC to huge public servers.</li>
</ol>

<h2>4. Hardening DM Spam, Server Permissions &amp; Voice Privacy</h2>
<p>Complete your privacy audit by tightening who can reach your inbox and verifying real encryption where Discord actually provides it:</p>
<ol>
  <li>Go to <strong>User Settings &rarr; Content &amp; Social</strong> (or per-server <em>Privacy Settings</em>): set <strong>Direct Messages</strong> from server members to <strong>Off</strong> globally, and re-enable it selectively only for small trusted servers.</li>
  <li>Under <strong>Friend Requests</strong>, disable <strong>Everyone</strong> and keep only <em>Friends of Friends</em> or <em>Server Members</em> (or disable all three so only people who know your exact handle can add you).</li>
  <li>Keep <strong>Message Requests</strong> turned <strong>On</strong> and <strong>Spam filters</strong> set to <strong>Filter all DMs</strong> (or <em>Filter DMs from non-friends</em>) so automated phishing campaigns land in quarantine instead of your main inbox.</li>
  <li>During Voice or Video calls, tap the <strong>Green Shield / Encryption Status</strong> indicator inside the call panel to verify the <strong>DAVE protocol</strong> is active and compare verification codes with trusted peers—ensuring audio and video frames stay end-to-end encrypted even though text channels remain server-readable.</li>
</ol>

<h2>5. OAuth2 Verification Bot Traps &amp; Authorized Apps Audit</h2>
<p>Whenever a platform tightens age gating and safety prompts, scammers pivot immediately to fake verification flows. The most widespread Discord compromise pattern combines <strong>fake server verification gates</strong> with malicious <strong>OAuth2 scopes</strong>:</p>
<ul>
  <li><strong><code>guilds.join</code> &amp; Spoofed Verification Bots:</strong> You join a gaming or crypto server and see a "Verify to unlock channels" button linking to an external page mimicking Bloxlink, Wick, or official Discord Age Assurance. The OAuth consent screen requests <code>identify</code>, <code>connections</code> (exposing linked Steam, GitHub, Reddit, and YouTube accounts), and <code>guilds.join</code>—allowing attackers to map your real-world handles and force-join your account into spam/NSFW servers automatically!</li>
  <li><strong>Fake QR Login "Age Check" Scams:</strong> Legitimate Discord Age Assurance <em>never</em> asks you to scan a Discord login QR code inside a third-party website or DM bot. Scanning an attacker's login QR code transfers your active authentication token instantly, bypassing passwords and 2FA.</li>
  <li><strong>Quarterly Authorized Apps Sweep:</strong> Open <strong>User Settings &rarr; Authorized Apps</strong> and tap <strong>Deauthorize</strong> on every bot dashboard, game linker, or giveaway tool you no longer actively use—especially any entry holding <code>guilds.join</code> or <code>email</code> scopes.</li>
  <li><strong>Per-Server Privacy Defaults &amp; Passkey 2FA:</strong> Remember that Discord lets you set per-server overrides by right-clicking any server icon &rarr; <strong>Privacy Settings</strong>; verify that large community servers have <strong>Direct Messages</strong>, <strong>Message Requests</strong>, and <strong>Activity Status</strong> turned <strong>Off</strong> individually. Also disable <em>Display current activity as a status message</em> globally if you join public servers where competitors or stalkers track when you are online. Check <strong>User Settings &rarr; Devices</strong> monthly to sign out abandoned browser sessions on shared PCs. Finally, upgrade account login protection under <strong>User Settings &rarr; My Account</strong> from SMS backup to a hardware security key / WebAuthn passkey plus offline TOTP backup codes so fake Nitro gift links or credential stuffing attacks cannot hijack your session cleanly.</li>
</ul>

<h2>6. Verification Checklist for Discord Safety &amp; Privacy</h2>
<ul>
  <li>Set global <strong>Server Member DMs</strong> to <strong>Off</strong> and keep <strong>Message Requests</strong> + <strong>DM Spam Filters</strong> active.</li>
  <li>Verify <strong>Sensitive Media Filters</strong> match your account requirements and reject any unofficial DM bot asking for age-verification IDs or QR logins.</li>
  <li>Disable <strong>Use data to improve Discord</strong>, <strong>Personalize my experience</strong>, and public <strong>Activity Status</strong> inside <em>Data &amp; Privacy</em>.</li>
  <li>Enable <strong>Authenticator App / Hardware Security Key 2FA</strong> and confirm <strong>DAVE E2EE</strong> during private Voice/Video calls.</li>
</ul>

<h2>Frequently Asked Questions</h2>
<h3>Does Discord store my face scan video or ID photo after age verification?</h3>
<p>Facial age estimation uses ephemeral or on-device processing and passes only an age-bracket outcome token back to Discord. Uploaded government ID photos for manual checks are handled by third-party verification vendors under temporary deletion windows—always review the vendor disclosure notice before submitting an ID.</p>

<h3>Are Discord text DMs end-to-end encrypted if I turn off Sensitive Media filters?</h3>
<p>No. Discord text DMs, images, and server chats remain unencrypted against Discord's servers regardless of Sensitive Media filter settings; only Voice and Video calls support DAVE end-to-end encryption.</p>

<h3>What do Discord Safety Alerts show when a teen receives a suspicious DM?</h3>
<p>Safety Alerts display an in-chat warning banner when automated heuristics detect suspicious outreach from unfamiliar accounts or risky links, giving the user fast Mute, Block, and Report controls without forwarding message contents to parents.</p>

<h3>Does turning on Discord Family Center let parents read a teen's private DMs?</h3>
<p>No. Family Center surfaces high-level summaries—newly added friends, joined servers, and active message/call partner counts—without revealing message bodies, media, or voice call audio.</p>
""",
    },
]


if __name__ == "__main__":
    validate_svg_limits(POSTS)
    planned_routes = json.load(open("scripts/planned_routes_30.json", encoding="utf-8"))
    save_batch(POSTS, valid_new_routes=planned_routes)
