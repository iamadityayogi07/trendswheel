import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rich_post_helper import save_batch, strip_tags, count_words

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
with open(os.path.join(ROOT, "scripts", "planned_routes_60_howto_social.json"), encoding="utf-8") as fp:
    PLANNED_ROUTES = json.load(fp)

CATEGORY = {"name": "Social", "slug": "social"}
ADITYA = {"name": "Aditya Yogi", "slug": "aditya-yogi"}
DEEPAK = {"name": "Deepak Singh", "slug": "deepak-singh"}


def check_svg_limits(posts):
    """Validate all SVG text slot lengths against rich_post_helper bounds."""
    errs = []
    for p in posts:
        pid = p["id"]
        if len(p["svg_badge"]) > 22:
            errs.append(f"{pid} svg_badge ({len(p['svg_badge'])}): {p['svg_badge']}")
        if len(p["svg_title_1"]) > 38:
            errs.append(f"{pid} svg_title_1 ({len(p['svg_title_1'])}): {p['svg_title_1']}")
        if len(p["svg_title_2"]) > 38:
            errs.append(f"{pid} svg_title_2 ({len(p['svg_title_2'])}): {p['svg_title_2']}")
        if len(p["svg_sub_1"]) > 78:
            errs.append(f"{pid} svg_sub_1 ({len(p['svg_sub_1'])}): {p['svg_sub_1']}")
        if len(p["svg_sub_2"]) > 78:
            errs.append(f"{pid} svg_sub_2 ({len(p['svg_sub_2'])}): {p['svg_sub_2']}")
        assert len(p["svg_cards"]) == 3
        for idx, c in enumerate(p["svg_cards"]):
            if len(c["title"]) > 18:
                errs.append(f"{pid} card {idx} title '{c['title']}': {len(c['title'])}")
            if len(c["sub"]) > 24:
                errs.append(f"{pid} card {idx} sub '{c['sub']}': {len(c['sub'])}")
            for bk in ("b1", "b2", "b3"):
                if len(c[bk]) > 32:
                    errs.append(f"{pid} card {idx} {bk} '{c[bk]}': {len(c[bk])}")
        if len(p["diagram_title"]) > 65:
            errs.append(f"{pid} diagram_title ({len(p['diagram_title'])}): {p['diagram_title']}")
        if len(p["diagram_subtitle"]) > 95:
            errs.append(f"{pid} diagram_subtitle ({len(p['diagram_subtitle'])}): {p['diagram_subtitle']}")
        if len(p["diagram_takeaway"]) > 95:
            errs.append(f"{pid} diagram_takeaway ({len(p['diagram_takeaway'])}): {p['diagram_takeaway']}")
        assert len(p["diagram_steps"]) == 4
        for idx, s in enumerate(p["diagram_steps"]):
            if len(s["title"]) > 20:
                errs.append(f"{pid} step {idx} title '{s['title']}': {len(s['title'])}")
            if len(s["line1"]) > 29:
                errs.append(f"{pid} step {idx} line1 '{s['line1']}': {len(s['line1'])}")
            if len(s["line2"]) > 29:
                errs.append(f"{pid} step {idx} line2 '{s['line2']}': {len(s['line2'])}")
            if len(s["metric"]) > 25:
                errs.append(f"{pid} step {idx} metric '{s['metric']}': {len(s['metric'])}")
    if errs:
        print("SVG ERRORS:\n" + "\n".join(errs))
    return errs


def check_meta_and_word_counts(posts):
    """Validate metadata lengths, quotes, tags, word counts, and internal link counts."""
    errs = []
    for p in posts:
        pid = p["id"]
        if '"' in p["title"]:
            errs.append(f"{pid} title contains double quotes")
        if '"' in p["metaTitle"]:
            errs.append(f"{pid} metaTitle contains double quotes")
        if '"' in p["metaDescription"]:
            errs.append(f"{pid} metaDescription contains double quotes")
        if "<h1" in p["html"].lower():
            errs.append(f"{pid} html contains h1")
        if "<aside" in p["html"].lower():
            errs.append(f"{pid} html contains aside")
        if not (50 <= len(p["metaTitle"]) <= 68):
            errs.append(f"{pid} metaTitle len {len(p['metaTitle'])} out of 50-68")
        if not (145 <= len(p["metaDescription"]) <= 160):
            errs.append(f"{pid} metaDescription len {len(p['metaDescription'])} out of 145-160")
        desc_w = len(strip_tags(p["description"]).split())
        exc_w = len(strip_tags(p["excerpt"]).split())
        m_first_p = re.search(r"<p[^>]*>([\s\S]*?)</p>", p["html"])
        first_p_w = len(strip_tags(m_first_p.group(1)).split()) if m_first_p else 0
        total_w = count_words(p["html"])
        links = re.findall(r'href="(/[^"#?]+)', p["html"])
        print(
            f"Pre-check #{pid}: desc={desc_w}w, excerpt={exc_w}w, first_p={first_p_w}w, "
            f"total={total_w}w, links={len(links)}, metaTitle={len(p['metaTitle'])}c, metaDesc={len(p['metaDescription'])}c"
        )
        if not (90 <= desc_w <= 105):
            errs.append(f"{pid} description words {desc_w} out of 90-105")
        if not (90 <= exc_w <= 105):
            errs.append(f"{pid} excerpt words {exc_w} out of 90-105")
        if not (90 <= first_p_w <= 115):
            errs.append(f"{pid} first <p> words {first_p_w} out of 90-115")
        if total_w < 1660:
            errs.append(f"{pid} total html words {total_w} < 1660")
        if not (4 <= len(links) <= 6):
            errs.append(f"{pid} internal links {len(links)} out of 4-6")
    if errs:
        print("META/WORD ERRORS:\n" + "\n".join(errs))
    return errs


POSTS = [
    {
        "id": 767,
        "slug": "instagram-collab-posts-remix-download-permissions-copyright-control",
        "title": "Instagram Sharing & Reuse Controls: Lock Reels Downloads, Remixes, Cutout Stickers & Collab Invites",
        "metaTitle": "Instagram Sharing, Remix & Collab Privacy Lockdown Guide",
        "metaDescription": "Stop unauthorized Reels downloads, Remixes, Cutout Stickers, and spam Collab tags on Instagram using Sharing and reuse and Tags and mentions controls.",
        "metaKeywords": "instagram sharing and reuse settings, disable instagram reels download, turn off instagram remix, stop instagram cutout stickers, instagram collab invites manual approval, instagram tags and mentions control, instagram copyright watermark protection",
        "description": "Public Instagram creators and private families alike lose control over original clips when default Sharing and reuse toggles allow third-party Reels downloads, split-screen Remixes, AI Cutout Stickers, Add Yours template chains, and unvetted Story reshares. Inside Settings and activity, tightening Sharing and reuse alongside Tags and mentions stops meme aggregators from stripping watermarks, blocks strangers from turning family portraits into reusable stickers, and enforces manual approval on Collab post invitations and photo tags. This walkthrough maps every Instagram reuse toggle, explains per-post overrides versus global defaults, and outlines DMCA takedown steps when scrapers still re-upload content.",
        "excerpt": "Leaving Instagram Sharing and reuse permissions on default settings lets anyone download your Reels to external folders, stitch Remixes onto unrelated clips, turn family photos into Cutout Stickers, and echo Stories into public messages. Combining Settings and activity Sharing and reuse lockdowns with Tags and mentions manual review puts strict guardrails around original photography and video. Learn how to turn off Reels downloading globally, block third-party Feed and Story Remixing, disable Cutout Sticker extraction, require manual approval for Collab invites and photo tags, and file Meta Rights Manager or copyright reports when pages strip attribution.",
        "publishedAt": "2026-12-13T04:45:00.000Z",
        "updatedAt": "2026-12-13T04:45:00.000Z",
        "category": CATEGORY,
        "tags": ["Instagram", "Copyright", "Reels", "Privacy", "Creators"],
        "author": ADITYA,
        "altImage": "Four-stage Instagram content reuse lockdown covering Sharing and reuse toggles, Cutout Sticker and Story reshare blocks, Tags and mentions manual approval, and DMCA enforcement",
        "svg_badge": "INSTAGRAM REUSE",
        "svg_title_1": "Instagram Sharing & Reuse",
        "svg_title_2": "Reels, Remix & Collab Control",
        "svg_sub_1": "Lock Reels downloads, third-party Remixes, Cutout Stickers, and Story",
        "svg_sub_2": "reshares while forcing manual approval on Collab invites and photo tags.",
        "svg_cards": [
            {
                "title": "Reels & Remix Lock",
                "sub": "Stop Clip Harvesting",
                "b1": "Disable Reels file downloads",
                "b2": "Block Remix on Feed & Reels",
                "b3": "Audit Add Yours reuse rules",
            },
            {
                "title": "Stickers & Stories",
                "sub": "Prevent Photo Lifting",
                "b1": "Turn off Cutout Stickers",
                "b2": "Stop Story reshares to chat",
                "b3": "Block Story-to-Story reposts",
            },
            {
                "title": "Collab & Tag Gate",
                "sub": "Manual Vet Before Live",
                "b1": "Approve tags manually always",
                "b2": "Vet Collab invites pre-accept",
                "b3": "Report uncredited DMCA rips",
            },
        ],
        "diagram_title": "Instagram Sharing, Reuse & Attribution Control Architecture",
        "diagram_subtitle": "Stopping unauthorized Reels downloads, Cutout Stickers, Remixes, and spam Collab tags",
        "diagram_takeaway": "Toggle Sharing and reuse OFF globally, then approve Collab tags manually before publishing.",
        "diagram_steps": [
            {
                "title": "1. Sharing & Reuse",
                "line1": "Settings > Sharing and reuse",
                "line2": "Reels Downloads & Remix OFF",
                "metric": "Blocks Native MP4 Save",
            },
            {
                "title": "2. Stickers & Story",
                "line1": "Cutout Stickers OFF; Story",
                "line2": "reshares & external embed OFF",
                "metric": "Protects Face Portraits",
            },
            {
                "title": "3. Tags & Collabs",
                "line1": "Tags and mentions > Manual",
                "line2": "Collab invites require accept",
                "metric": "Zero Grid Hijacks",
            },
            {
                "title": "4. IP Enforcement",
                "line1": "Meta IP Form + Rights Manager",
                "line2": "Strikes credit-stripping rips",
                "metric": "Full Attribution Kept",
            },
        ],
        "faq": [
            {
                "title": "If I disable Reels downloads on Instagram, can people still download my video?",
                "description": "Turning off Downloading your Reels inside Sharing and reuse removes Instagram's native MP4 download button (which saves watermarked Reels locally on viewers' phones) and stops clean one-tap offline saves. However, anyone viewing a public Reel can still screen-record or query third-party web scrapers, so sensitive family clips should stay inside a Private Account or Close Friends list."
            },
            {
                "title": "What are Instagram Cutout Stickers and how do strangers make them from my photos?",
                "description": "Cutout Stickers use on-device and cloud segmentation AI so other users can isolate a person, pet, or object from any eligible public Feed post or Reel and save it into their own sticker tray for Stories and Reels. Turning off Reuse of posts and Reels as stickers inside Sharing and reuse blocks anyone from extracting cutouts of your imagery."
            },
            {
                "title": "Can someone force a Collab post onto my Instagram profile grid without my consent?",
                "description": "No—an Instagram Collab invitation always sits in a pending state inside your Direct Messages until you explicitly tap Review and Accept. The real risk is spam bots flooding your requests or an acquaintance slipping questionable captions or edits onto an already-accepted Collab post, which you can detach anytime via the three-dot menu and Stop sharing."
            },
            {
                "title": "How do I stop my Instagram Story from being reshared into public Reels or group threads?",
                "description": "Open Profile > Menu > Sharing and reuse, then toggle off Allow people to share your stories in messages and Allow sharing to story (when tagged or mentioned). Also set Allow people to share your posts to guides/threads and website embedding OFF so external sites cannot iframe your public grid posts."
            },
            {
                "title": "What should I do if a meme aggregator crops my watermark and reposts my Reel without credit?",
                "description": "Comment-shaming rarely works and often boosts the thief's engagement. Instead, copy the infringing Reel URL, gather your original timestamped upload link, and submit Meta's online Copyright Report Form (help.instagram.com/contact/552695131608132) or enroll in Meta Rights Manager if you publish high-volume original video."
            }
        ],
        "html": r"""<p class="lead">Default Instagram publishing settings quietly favor viral redistribution over creator ownership or family privacy. Even when you only want friends or followers to watch a clip, Instagram's <strong>Sharing and reuse</strong> menu often leaves native <strong>Reels Downloads</strong>, split-screen <strong>Remixes</strong>, AI <strong>Cutout Stickers</strong>, external website embeds, and Story reshares enabled out of the box. Meanwhile, permissive <strong>Tags and mentions</strong> rules let meme aggregators, dropshippers, and spam networks attach your handle to unwanted promotions or harvest portraits without attribution. Walking systematically through Sharing and reuse, Tags and mentions, per-post Remix overrides, and Collab vetting locks down how your media circulates across Meta's graph.</p>

<figure class="my-6"><img src="/posts/instagram-collab-posts-remix-download-permissions-copyright-control-diagram.svg" alt="Four-stage Instagram content reuse lockdown covering Sharing and reuse toggles, Cutout Sticker and Story reshare blocks, Tags and mentions manual approval, and DMCA enforcement" width="1200" height="460" /><figcaption>Mapping Instagram's content reuse controls across Sharing and reuse, Tags and mentions, Collab approvals, and DMCA takedowns.</figcaption></figure>

<h2>Understanding Instagram Sharing vs. Private Account Boundaries</h2>
<p>Many users assume switching on a Private Account automatically kills all forms of content reuse. While a Private Account restricts who can view your grid and blocks native <strong>Reels Downloads</strong> for non-followers, it does not automatically disable every interaction among approved followers—and for creators, photographers, or small businesses running public or Professional accounts, every reuse vector defaults to wide open.</p>
<p>Even more confusingly, Instagram splits reuse controls across two different menu trees inside <strong>Settings and activity</strong>: <strong>Sharing and reuse</strong> (which governs downloads, Remixes, Cutout Stickers, Story forwarding, and web embeds) and <strong>Tags and mentions</strong> (which governs photo tagging, Collab workflows, and handle mentions). If you also publish experimental clips or broadcast location pins, pair this walkthrough with our <a href="/social/instagram-trial-reels-close-friends-notes-audience-leak-audit">Instagram Trial Reels, Notes &amp; Friend Map audit</a> so non-follower distribution paths do not surprise you.</p>

<h2>Step 1: Lock Down Global Toggles in Sharing and Reuse</h2>
<p>Open your Instagram profile, tap the three-line menu in the top right to open <strong>Settings and activity</strong>, scroll to <strong>How others can interact with you</strong>, and tap <strong>Sharing and reuse</strong>. Review every toggle below—Instagram frequently splits Feed, Reels, and Stories into separate switches:</p>

<table>
  <thead>
    <tr>
      <th>Setting Inside Sharing &amp; Reuse</th>
      <th>What Default / ON Allows</th>
      <th>Recommended Lockdown State</th>
      <th>Real-World Effect</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Downloading your Reels</strong></td>
      <td>Viewers save an MP4 copy (with watermark) straight to phone storage</td>
      <td><strong>OFF</strong></td>
      <td>Removes the Share &gt; Download button on all future and existing public Reels.</td>
    </tr>
    <tr>
      <td><strong>Reels Remixing / Feed &amp; Photo Remixing</strong></td>
      <td>Anyone can record side-by-side or sequence clips using your video/photo</td>
      <td><strong>OFF</strong> (or followers-only per post)</td>
      <td>Prevents reaction pages from stitching out-of-context commentary onto your footage.</td>
    </tr>
    <tr>
      <td><strong>Allow people to create stickers (Cutout Stickers)</strong></td>
      <td>AI isolates faces, pets, or products from your posts into reusable stickers</td>
      <td><strong>OFF</strong></td>
      <td>Stops strangers from turning your family portraits or art into sticker packs.</td>
    </tr>
    <tr>
      <td><strong>Allow people to share your stories in messages</strong></td>
      <td>Viewers can forward your Stories inside DMs or group chats</td>
      <td><strong>OFF</strong></td>
      <td>Limits casual forwarding outside your direct viewer list (though screenshots remain possible).</td>
    </tr>
    <tr>
      <td><strong>Allow sharing to stories</strong></td>
      <td>Tagged users or viewers can repost your Feed posts/Reels to their Stories</td>
      <td><strong>OFF</strong> for personal; <strong>ON</strong> for creators</td>
      <td>Blocks private family photos from appearing on acquaintances' public Story slides.</td>
    </tr>
    <tr>
      <td><strong>Allow people to share posts on external websites (Embeds)</strong></td>
      <td>Blogs and scraper sites can iframe your public posts and captions</td>
      <td><strong>OFF</strong></td>
      <td>Strips iframe embed capability from public Instagram URLs.</td>
    </tr>
  </tbody>
</table>

<h3>Per-Post Overrides vs. Global Defaults</h3>
<p>Turning off global Reels downloading or Remixing does not always retroactively wipe permissions on every older upload if you previously customized an individual clip, and Instagram occasionally surfaces a per-upload toggle inside <strong>More options &gt; Advanced settings</strong> right before you hit Share. To audit high-value existing Reels:</p>
<ol>
  <li>Open the specific Reel &gt; tap the three-dot menu (<strong>...</strong>) &gt; tap <strong>Manage</strong> or <strong>Turn off remixing</strong>.</li>
  <li>Inside the same menu, look for <strong>Turn off downloading</strong> (if visible for your region/account type) and confirm it matches your global setting.</li>
  <li>For photo carousels containing original artwork or children, tap the three-dot menu &gt; confirm no <strong>Add Yours</strong> sticker template remains linked if you want to sever public template chains.</li>
</ol>

<h2>Step 2: Contain Add Yours Stickers, Original Audio &amp; Story Reshares</h2>
<p>Three underrated features bypass traditional feed privacy expectations when left unchecked: <strong>Add Yours</strong> prompts, <strong>Original Audio</strong> pages, and <strong>Cross-posting to Threads or Facebook</strong>.</p>
<ul>
  <li><strong>Add Yours Template Attribution:</strong> When you create an <em>Add Yours</em> Story template, your handle stays attached as the template creator across thousands of strangers' Stories unless you tap your Story, open the viewer sheet, and delete the original Story or unlink attribution. Never start an Add Yours chain using sensitive personal prompts (such as home neighborhoods, school names, or pet names often used in security questions).</li>
  <li><strong>Original Audio Extraction:</strong> Even if <strong>Reels Remixing</strong> is off, anyone can tap <strong>Use audio</strong> on a public Reel containing Original Audio to pair your voiceover or music with completely different visuals. If you do not want your spoken voice reused as a meme sound, keep sensitive clips on a Private Account or mute background dialogue before publishing.</li>
  <li><strong>Cross-App Session &amp; Thread Leaks:</strong> Meta Accounts Center can auto-mirror Instagram Reels and Stories onto Facebook Reels or Threads feeds where separate comment/reshare rules apply. Review your cross-posting switches using our <a href="/social/instagram-threads-cross-posting-tracking-session-sharing-audit">Instagram &amp; Threads Account Center coupling audit</a>.</li>
</ul>

<h2>Step 3: Harden Tags, Mentions &amp; Collab Invites</h2>
<p>Meme accounts and crypto or counterfeit-merchandise bots exploit loose tagging permissions to attach reputable creators or everyday profiles to spam posts—and occasionally send deceptive <strong>Collab invites</strong> hoping a distracted user taps Accept.</p>
<ol>
  <li>Go to <strong>Settings and activity &gt; Tags and mentions</strong>.</li>
  <li>Under <strong>Who can tag you</strong>, switch from <em>Allow tags from everyone</em> to <strong>Allow tags from people you follow</strong> or <strong>Don't allow tags</strong>.</li>
  <li>Even more important: tap <strong>Manually approve tags</strong> and toggle ON <strong>Manually approve tags</strong>. Whenever someone tags you anyway, the photo enters <strong>Pending tags</strong> instead of appearing silently on your profile's Tagged tab.</li>
  <li>Under <strong>Who can @mention you</strong>, set the option to <strong>Only people you follow</strong> (or <strong>No one</strong>) to stop automated spam bots from triggering push notifications with mass story mentions.</li>
</ol>

<h3>Safe Handling of Instagram Collab Posts</h3>
<p>An Instagram <strong>Collab</strong> post publishes a single Feed post or Reel onto up to four collaborator profile grids simultaneously, sharing one combined like counter and comment thread. Keep these operational rules in mind before accepting any Collab invite:</p>
<ul>
  <li><strong>Never accept blindly from DM previews:</strong> Open the full post draft, check the caption, audio track, and tagged sponsors, and confirm you actually know the primary author.</li>
  <li><strong>Remember who holds master deletion &amp; caption edit rights:</strong> The <em>originating</em> account retains sole control over editing the caption, changing the cover frame, toggling comments, and archiving or deleting the post. A collaborator can only remove themselves.</li>
  <li><strong>Detach instantly if a Collab turns sour:</strong> If the original author edits the caption into an undisclosed ad or controversial link weeks later, open the Collab post &gt; tap the three-dot menu (<strong>...</strong>) &gt; tap <strong>Stop sharing</strong>. Your profile grid drops the post immediately without affecting your account standing.</li>
</ul>

<div class="callout"><strong>Watch out for fake Collab &amp; Copyright DM phishing:</strong> Scammers routinely send DMs impersonating Instagram Copyright Support or fake brand managers asking you to click an external link to dispute a Collab violation. Never log in via DM links—check official alerts strictly inside <strong>Settings and activity &gt; Account Status</strong> and harden your login with our <a href="/social/instagram-two-factor-authentication-backup-codes-hacked-selfie-recovery">Instagram 2FA and hacked recovery guide</a>.</div>

<h2>Step 4: Enforcing Copyright When Aggregators Strip Credit</h2>
<p>Technical toggles stop casual reposting inside the Instagram app, yet determined meme pages still rip videos using browser dev tools or third-party downloaders, crop out your username, and re-upload them for ad revenue or follower growth. When that happens, Instagram gives creators two structured remedies:</p>

<h3>Option A: File a Standard Instagram Copyright (DMCA) Takedown</h3>
<p>If an account steals your original photo or video wholesale without transformative commentary:</p>
<ol>
  <li>Copy the exact infringing Instagram URL (tap the Share icon &gt; <strong>Copy link</strong>) and capture your original post URL showing the earlier publish timestamp.</li>
  <li>Visit Meta's official Intellectual Property Help Center at <code>help.instagram.com/contact/552695131608132</code>.</li>
  <li>Select <strong>I found content which I believe infringes my copyright</strong>, enter your legal name (note: DMCA notices share the claimant's name and email with the uploader, so creators often use a dedicated business alias/LLC email rather than a personal home email), and paste both URLs.</li>
  <li>Repeated valid copyright strikes trigger Instagram's repeat-infringer policy, permanently disabling the thief's aggregator account.</li>
</ol>

<h3>Option B: Use Meta Rights Manager for Ongoing Video Protection</h3>
<p>Original video creators, musicians, and publishers dealing with daily re-uploads can apply for <strong>Meta Rights Manager</strong> inside Meta Business Suite. Once approved, you upload reference audio/video files to Meta's fingerprinting database and define automated match rules—such as <strong>Monitor</strong> (collect metrics), <strong>Block</strong> (mute or remove stolen uploads across Facebook and Instagram automatically), or <strong>Claim ad earnings / require attribution</strong> on matching clips.</p>
<p>Finally, if you want to verify what third-party analytics tools or connected apps currently hold API tokens to your creator media, periodically review connected OAuth sessions using our <a href="/social/remove-third-party-apps-google-facebook-instagram-login">connected third-party app cleanup guide</a>, and export a periodic archive via our <a href="/social/how-to-download-your-data-from-instagram-facebook-google">Instagram and Facebook data download walkthrough</a> so you always retain original high-bitrate backups with intact timestamps.</p>

<h2>Per-Post Overrides vs. Account Defaults: Managing Past Collaborations &amp; Audio Reuse</h2>
<p>Changing global toggles inside <strong>Sharing and reuse</strong> prevents future posts from automatically opting into Downloads, Remixes, and Stickers, but Instagram leaves older Reels intact until you adjust them explicitly or revoke collaborator permissions individually. Creators who work with photographers, brands, or guest podcasters should build a quarterly publishing hygiene check across already-live content:</p>
<ul>
  <li><strong>Removing Yourself as a Collaborator Later:</strong> If a former business partner, event organizer, or promoter alters a joint post's caption into spam promotions months later, open the three-dot menu (<code>...</code>) on the Collab post and tap <strong>Stop sharing</strong>. Your profile immediately disconnects from their grid while leaving no orphaned tag pointing back to your brand.</li>
  <li><strong>Separating Original Audio Reuse From Visual Remixes:</strong> Remember that turning off <em>Allow Remix</em> hides the side-by-side split-screen video option, yet third-party creators can still tap <strong>Use Audio</strong> on public Reels unless your account is Private or you explicitly upload voiceover tracks flagged cleanly. If scammers rip sensitive family clips using reused audio trends, switch personal reels onto <a href="/social/instagram-close-friends-story-privacy-screenshot-myths">Close Friends audience tiers</a> before recording.</li>
  <li><strong>Handling Unauthorized Scraped Reposts Off-Platform:</strong> Once a video leaves Instagram via third-party download bots, privacy toggles cannot delete external copies. Watermark portfolio work subtly near the center visual zone rather than outer 9:16 crop margins, enable <strong>Hide like counts</strong> if spam engagement farms swarm specific reels, and file Meta Intellectual Property DMCA takedowns whenever commercial pages monetize your original clips without permission.</li>
</ul>""",
    },
    {
        "id": 768,
        "slug": "instagram-two-factor-authentication-backup-codes-hacked-selfie-recovery",
        "title": "Hacked Instagram Recovery & 2FA Lockdown: Video Selfie Verification, Backup Codes & FIDO2 Keys",
        "metaTitle": "Hacked Instagram Recovery: Video Selfie, TOTP & Backup Codes",
        "metaDescription": "Recover a hijacked Instagram account when hackers swap email and phone via instagram.com/hacked Video Selfie checks, then lock down with TOTP and backup codes.",
        "metaKeywords": "instagram hacked email and phone changed, instagram.com/hacked video selfie, instagram recovery link scam dm, instagram 8 digit backup codes, instagram authenticator app 2fa, remove hacker meta accounts center, instagram hardware security key",
        "description": "When an attacker hijacks your Instagram account, swaps the recovery email, unlinks your mobile number, and enables their own two-factor authenticator, standard password-reset links go straight to the thief. Recovering ownership requires using Meta's official instagram.com/hacked portal and completing Video Selfie biometric identity matching against historical profile photos—while avoiding the classic screenshot this recovery link DM scam. Once back inside, immediately purge rogue Meta Accounts Center links, terminate active device sessions, delete SMS-only 2FA, enroll an offline TOTP authenticator or FIDO2 hardware key, and store your five 8-digit backup codes securely offline.",
        "excerpt": "Recovering an Instagram account after hackers swap the email address, phone number, and two-factor authentication requires bypassing normal password-reset prompts that only alert the attacker. This step-by-step blueprint walks through Meta's official instagram.com/hacked workflow, triggering Video Selfie facial verification to reclaim ownership, recognizing fake friend DMs asking you to screenshot a recovery link, and executing a post-recovery purge. Learn how to unlink rogue Meta Accounts Center profiles, kill leftover login tokens, replace vulnerable SMS codes with an Authenticator app or hardware security key, and store 8-digit TOTP backup codes offline.",
        "publishedAt": "2026-12-13T04:35:00.000Z",
        "updatedAt": "2026-12-13T04:35:00.000Z",
        "category": CATEGORY,
        "tags": ["Instagram", "Account Recovery", "2FA", "Cybersecurity", "Passkeys"],
        "author": ADITYA,
        "altImage": "Four-step Instagram account hijack recovery and hardening pipeline covering instagram.com/hacked triage, Video Selfie biometric verification, Accounts Center session purge, and TOTP plus backup code storage",
        "svg_badge": "ACCOUNT RECOVERY",
        "svg_title_1": "Hacked Instagram Recovery",
        "svg_title_2": "Video Selfie & 2FA Lockdown",
        "svg_sub_1": "Reclaim hijacked Instagram accounts via instagram.com/hacked Video Selfie",
        "svg_sub_2": "when email and phone were swapped, then lock with TOTP & backup codes.",
        "svg_cards": [
            {
                "title": "Spot Hijack Traps",
                "sub": "Never Send Reset Links",
                "b1": "Block 'screenshot link' DMs",
                "b2": "Check security@mail.instagram",
                "b3": "Use instagram.com/hacked only",
            },
            {
                "title": "Video Selfie Flow",
                "sub": "Bypass Swapped Email",
                "b1": "Enter old handle or username",
                "b2": "Select No access to email/SIM",
                "b3": "Submit head-turn Video Selfie",
            },
            {
                "title": "Post-Recovery Lock",
                "sub": "Kill SMS & Rogue Links",
                "b1": "Unlink hacker Accounts Center",
                "b2": "Switch to TOTP or FIDO2 key",
                "b3": "Save 8-digit backup codes",
            },
        ],
        "diagram_title": "Hijacked Instagram Recovery & Post-Breach Hardening Pipeline",
        "diagram_subtitle": "Reclaiming ownership when attackers swap email, phone, and 2FA—and sealing every exit",
        "diagram_takeaway": "Use instagram.com/hacked Video Selfie for swapped logins, then purge Accounts Center & SMS 2FA.",
        "diagram_steps": [
            {
                "title": "1. Triage & Rollback",
                "line1": "Check original email for",
                "line2": "Revert this change link",
                "metric": "Fastest 1-Click Undo",
            },
            {
                "title": "2. Video Selfie",
                "line1": "instagram.com/hacked ->",
                "line2": "Try another way biometric",
                "metric": "Proves Face Ownership",
            },
            {
                "title": "3. Session Purge",
                "line1": "Revoke rogue Accounts Center",
                "line2": "Kill all Where you're logged",
                "metric": "Evicts Thief Tokens",
            },
            {
                "title": "4. TOTP + Backup",
                "line1": "Disable SMS; add TOTP key",
                "line2": "Save 8-digit codes offline",
                "metric": "SIM-Swap Immune",
            },
        ],
        "faq": [
            {
                "title": "How does the Instagram Video Selfie verification work if a hacker changed my email and phone?",
                "description": "Inside instagram.com/hacked or the login screen's Need more help? flow, tapping Try another way when you lack access to the attacker's email/SIM lets you submit a short head-turn Video Selfie alongside a fresh email address you control. Instagram's automated and human review systems compare facial geometry against photos already posted on your account and email a one-time recovery link if it matches."
            },
            {
                "title": "Why do hackers ask friends to screenshot or forward an Instagram recovery link via DM?",
                "description": "That is the classic account-takeover social engineering scam. When a hijacked friend messages 'Hey, I got locked out and put you as my trusted contact—screenshot the SMS link Instagram sends you,' the attacker is actually triggering a Forgot Password or 2FA SMS reset against YOUR account. Sending them the URL or screenshot hands them your live login token."
            },
            {
                "title": "What if my Instagram account has no photos of my face for Video Selfie matching?",
                "description": "If your account is a meme page, brand logo, or faceless portfolio, Video Selfie matching cannot verify your identity. In that case, first search your original signup inbox for an email from security@mail.instagram.com containing a 'Secure your account here' or 'Revert this change' link, or use Meta Verified support chat from a linked Facebook page if eligible."
            },
            {
                "title": "Why should I turn off SMS text-message 2FA after setting up an Authenticator app?",
                "description": "Leaving SMS active alongside an Authenticator app creates a weakest-link downgrade: an attacker who performs a SIM swap, hijacks SS7 telecom routing, or tricks a carrier store into porting your number can request an SMS fallback code and bypass your TOTP authenticator completely."
            },
            {
                "title": "Where do I find Instagram's 8-digit backup codes and how should I store them?",
                "description": "Open Meta Accounts Center > Password and security > Two-factor authentication > select your Instagram account > Additional methods > Recovery codes. Write the five 8-digit codes on paper inside a safe or store them in an encrypted local password manager like Bitwarden or KeePassXC—never leave them in plain Instagram screenshots inside a synced photo gallery."
            }
        ],
        "html": r"""<p class="lead">Few digital emergencies escalate as fast as an Instagram takeover. Within thirty seconds of catching a credential or session cookie, automated hijacking scripts swap your recovery email, strip your phone number, change your handle, and enroll their own authenticator app so standard password resets bounce straight to the thief. Worse, thousands of takeovers start not from brute-force guessing, but from a compromised friend DMing <em>please screenshot this recovery link to help me get back in</em>. This recovery and lockdown blueprint walks through Meta's official <code>instagram.com/hacked</code> Video Selfie biometric flow, post-breach Meta Accounts Center eviction, and migrating off fragile SMS 2FA onto TOTP and offline 8-digit backup codes.</p>

<figure class="my-6"><img src="/posts/instagram-two-factor-authentication-backup-codes-hacked-selfie-recovery-diagram.svg" alt="Four-step Instagram account hijack recovery and hardening pipeline covering instagram.com/hacked triage, Video Selfie biometric verification, Accounts Center session purge, and TOTP plus backup code storage" width="1200" height="460" /><figcaption>End-to-end recovery and post-breach lockdown flow for hijacked Instagram accounts when email and phone are swapped.</figcaption></figure>

<h2>Before You Start: How the Screenshot Recovery Link Scam Works</h2>
<p>If a friend suddenly DMs you saying they are locked out of Instagram, entering a contest, or trying to recover their account—and asks you to forward or screenshot an SMS link arriving on your phone—stop immediately. Their account is already hijacked. When you share your phone number or screenshot that SMS URL, the attacker triggers Instagram's password-reset endpoint against <em>your</em> account and uses the single-use URL inside your screenshot to log straight in.</p>
<p>If you never clicked a link yet, warn that friend offline by voice call before blocking or muting the hijacked thread. If you already lost access, work strictly through the verified recovery paths below and never pay third-party Instagram recovery accounts on Telegram, X, or WhatsApp—those are secondary advance-fee scams.</p>

<h2>Step 1: Check Your Original Inbox for Meta's Revert Link</h2>
<p>Before queuing for Video Selfie review, search the email inbox originally tied to your Instagram account (including Trash and Spam) for messages from <code>security@mail.instagram.com</code>. Whenever an email address or password changes, Meta dispatches a timestamped alert titled <em>Your Instagram email was changed</em>.</p>
<ol>
  <li>Verify the sender domain ends strictly in <code>@mail.instagram.com</code> (never <code>@gmail.com</code> or misspelled lookalikes) and also inspect Meta's built-in audit log inside your inbox if you can still open Settings elsewhere.</li>
  <li>Look inside the email body for a link reading <strong>Secure your account here</strong> or <strong>Revert this change</strong>.</li>
  <li>Tap it from a clean device. If the attacker has not expired the rollback window yet, Meta reverts the email swap immediately and forces a fresh password reset.</li>
</ol>

<h2>Step 2: Recover Swapped Credentials via instagram.com/hacked &amp; Video Selfie</h2>
<p>When the attacker already deleted your email rollback token or enrolled their own 2FA device, open your mobile browser or Instagram app and go directly to <code>instagram.com/hacked</code> (or tap <strong>Forgot password? &gt; Can't reset your password?</strong> on the official iOS/Android login screen).</p>
<ol>
  <li>Choose <strong>My account was hacked</strong> and enter your current username (if the thief renamed it, check DMs with friends to read the new handle), old email, or phone number.</li>
  <li>When Instagram shows obfuscated contact options belonging to the hacker, tap <strong>Try another way</strong> (or <strong>No longer have access to these?</strong>).</li>
  <li>Select <strong>My account was hacked</strong> again and tap <strong>Yes, take a selfie video to confirm my account</strong> (visible when your profile grid or archive contains recognizable photos of your face).</li>
  <li>Enter a brand-new, secure contact email address that only you control (ideally protected by a strong password and hardware key/TOTP). Confirm the 6-digit verification code Meta emails to that fresh address.</li>
  <li>Follow the on-screen oval prompt in bright, even lighting and slowly turn your head left, right, and up as instructed. Submit the video. Meta states that Video Selfie clips are used solely to confirm identity and deleted within 30 days.</li>
  <li>Wait for Meta's verification email (typically 15 minutes to 48 hours). Once approved, use the emailed recovery link and 8-digit emergency code provided to bypass the hacker's 2FA and set a new unique password.</li>
</ol>

<div class="callout"><strong>What if your account had zero photos of your face?</strong> Automated Video Selfie matching fails on faceless meme, art, or brand pages. In that scenario, re-check <code>security@mail.instagram.com</code> rollback links, test whether a still-linked Facebook account inside Meta Accounts Center can reset access via <code>accountscenter.instagram.com</code>, or escalate through Meta Verified live support chat if you hold a verified personal Facebook profile.</div>

<h2>Step 3: Evict Every Hacker Foothold Inside Meta Accounts Center</h2>
<p>Changing your password alone leaves attackers inside your account if they linked an external Facebook profile, Meta Horizon account, or active mobile refresh token. Within two minutes of regaining access, execute this full eviction checklist inside <strong>Settings and activity &gt; Accounts Center</strong>:</p>
<ol>
  <li><strong>Remove Rogue Linked Accounts:</strong> Open <strong>Accounts Center &gt; Accounts</strong>. If you see an unfamiliar Facebook, Threads, or Instagram handle attached by the thief, tap <strong>Remove</strong> immediately—otherwise the hacker can use cross-app Single Sign-On to log right back into your Instagram.</li>
  <li><strong>Kill Every Active Session:</strong> Go to <strong>Accounts Center &gt; Password and security &gt; Where you're logged in</strong>. Select your Instagram profile, scroll down, and tap <strong>Select devices to log out &gt; Select all &gt; Log out</strong> (leaving only your current phone).</li>
  <li><strong>Audit Contact Info &amp; Login Alerts:</strong> Under <strong>Accounts Center &gt; Personal details &gt; Contact info</strong>, delete any unknown Gmail, Proton, Rambler, or VoIP phone number added by the hijacker. Confirm your legitimate email and phone remain intact.</li>
  <li><strong>Revoke Connected Third-Party Apps:</strong> Go to <strong>Settings and activity &gt; Website permissions &gt; Apps and websites</strong> and remove any suspicious follower-tracker, scheduling, or analytics apps that may have leaked OAuth tokens. For a wider cross-platform sweep, follow our <a href="/social/remove-third-party-apps-google-facebook-instagram-login">connected third-party app cleanup guide</a>.</li>
  <li><strong>Inspect Your Own Primary Email Account:</strong> Hackers often break into Instagram by searching an already-compromised Gmail or Yahoo inbox. Check email forwarding rules and review our <a href="/how-to/recover-compromised-google-account-without-phone-number">compromised Google account recovery guide</a> if anything looks off.</li>
</ol>

<h2>Step 4: Compare Instagram 2FA Methods &amp; Ditch SMS Codes</h2>
<p>Not all two-factor methods offer equal protection. Attackers routinely defeat SMS 2FA through carrier SIM swaps, social-engineered eSIM ports, or malicious SMS forwarder apps on Android. Compare Instagram's supported second-factor options before locking your profile:</p>

<table>
  <thead>
    <tr>
      <th>2FA Method</th>
      <th>How It Protects Login</th>
      <th>Primary Weakness</th>
      <th>Verdict</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>SMS Text Message</strong></td>
      <td>Sends a 6-digit OTP to your mobile number</td>
      <td>Vulnerable to SIM swap scams, eSIM hijacking, and lock-screen previews</td>
      <td><strong>Disable</strong> once TOTP/keys are live</td>
    </tr>
    <tr>
      <td><strong>WhatsApp Verification</strong></td>
      <td>Routes 6-digit login code to your linked WhatsApp app</td>
      <td>Inherits risk if WhatsApp lacks 2FA PIN or Linked Devices are abused</td>
      <td>Backup only; lock WhatsApp separately</td>
    </tr>
    <tr>
      <td><strong>Authenticator App (TOTP)</strong></td>
      <td>Generates offline 30-second 6-digit RFC 6238 codes locally</td>
      <td>Requires safe seed backup when replacing or losing your phone</td>
      <td><strong>Recommended baseline</strong></td>
    </tr>
    <tr>
      <td><strong>Hardware Security Key / Passkey</strong></td>
      <td>FIDO2/WebAuthn cryptographic challenge bound strictly to Instagram's real domain</td>
      <td>Not supported inside every legacy app webview; keep TOTP + backup codes ready</td>
      <td><strong>Strongest phishing defense</strong></td>
    </tr>
  </tbody>
</table>

<h2>Step 5: Enable Authenticator TOTP, Hardware Keys &amp; 8-Digit Backup Codes</h2>
<p>Open <strong>Settings and activity &gt; Accounts Center &gt; Password and security &gt; Two-factor authentication</strong> and select your Instagram profile to harden your second factor properly:</p>
<ol>
  <li>Tap <strong>Authentication app</strong> (recommended). Copy the setup secret key or scan the QR code using a dedicated, open-source authenticator app rather than storing 2FA inside the same browser profile—see our <a href="/apps/best-free-two-factor-authenticator-apps-android">Android 2FA authenticator comparison</a> (Aegis, Ente Auth, or Bitwarden Authenticator) or learn how to migrate seeds cleanly via our <a href="/how-to/how-to-transfer-authenticator-2fa-codes-safely-to-new-android-iphone">2FA phone migration guide</a>.</li>
  <li>Enter the generated 6-digit code to activate TOTP.</li>
  <li>Return to the 2FA screen, tap <strong>Text message</strong>, and toggle SMS <strong>OFF</strong> so SIM swappers cannot downgrade your security.</li>
  <li>Tap <strong>Additional methods &gt; Login requests</strong> (leave ON only if you want trusted-device prompts, though strict TOTP + security keys reduce push-fatigue risk) and tap <strong>Security keys</strong> (where rolled out in your Accounts Center) to enroll two FIDO2 keys such as a primary YubiKey and a backup key.</li>
  <li>Finally, tap <strong>Additional methods &gt; Recovery codes</strong>. Instagram displays five single-use <strong>8-digit backup codes</strong>:</li>
</ol>

<pre><code>Example format (store offline in Bitwarden / KeePassXC or printed safe copy):
1234 5678
2345 6789
3456 7890
4567 8901
5678 9012</code></pre>

<p>Never store an unencrypted screenshot of those 8-digit codes inside a cloud-synced photo gallery where malware or synced tablets could read them. Treat them like master house keys: store them inside an encrypted password vault or write them on paper in a locked drawer, and tap <strong>Get new codes</strong> immediately if you ever spend one or suspect someone saw them. Combined with our broader <a href="/social/social-media-2fa-lockdown-hardware-security-keys-totp-guide">cross-platform social media 2FA lockdown checklist</a>, your Instagram account becomes virtually immune to credential stuffing, phishing links, and carrier SIM swaps.</p>

<h2>Why Hackers Ask for Screenshots of SMS Recovery Links</h2>
<p>Before concluding your lockdown, make sure every close friend and family member recognizes Instagram's most reliable takeover trick—the <strong>account recovery link screenshot scam</strong>. When an attacker wants to hijack your profile without touching your password, they open <code>instagram.com/accounts/password/reset</code>, enter your public username, and request an SMS login link onto <em>your</em> phone. Seconds later, a hijacked friend messages you via DM: <em>I am locked out of Instagram and entered you as my trusted recovery contact—take a screenshot of the SMS link Meta just texted you and send it here!</em></p>
<p>That text message contains a single-use cryptographic authentication token signed specifically for <strong>your</strong> Instagram username—not your friend's account. The instant you send a screenshot showing the URL query string, the attacker types those characters into their own browser, logs directly into your active session, strips your phone number, attaches their own Facebook profile inside <strong>Meta Accounts Center</strong>, and replaces your authenticator seed.</p>
<ul>
  <li><strong>Evicting Attacker Meta Accounts Center Links After Recovery:</strong> Even after passing Meta's Video Selfie check, always inspect <em>Settings &rarr; Accounts Center &rarr; Profiles &amp; Connected Experiences</em> immediately. Hijackers routinely link a burner Facebook account or Threads profile so they can push one-click re-logins from Facebook later unless removed manually.</li>
  <li><strong>Verify Active Logged-In Sessions Across Cities:</strong> Inside <em>Accounts Center &rarr; Password and security &rarr; Where you are logged in</em>, force a global log-out of all unknown browsers, Windows WebViews, and unfamiliar Android devices before regenerating fresh 8-digit backup codes.</li>
  <li><strong>Confirm Contact Email Independence:</strong> Ensure your Instagram recovery Gmail/Proton account is itself protected by hardware passkeys and has no suspicious forwarding rules or unknown OAuth filters created during the breach.</li>
</ul>""",
    },
    {
        "id": 769,
        "slug": "facebook-profile-lock-audience-selector-retroactive-post-limit-guide",
        "title": "Scrub Old Facebook Exposure in 5 Minutes: Limit Past Posts, Lock Profile & Hide Friends",
        "metaTitle": "Facebook Limit Past Posts, Profile Lock & Privacy Scrub Guide",
        "metaDescription": "Scrub years of public Facebook posts without deleting your account using Limit Past Posts, Lock Profile, Friends List hiding, Tag Review, and search opt-outs.",
        "metaKeywords": "facebook limit past posts, facebook lock profile feature, hide facebook friends list, facebook profile and tagging review, disable facebook search engine indexing, facebook phone number lookup off, facebook audience selector privacy",
        "description": "Years of college check-ins, public photo albums, and Friends of Friends shares often sit silently exposed on old Facebook profiles—easy targets for recruiters, impersonation scammers, and OSINT scrapers. You do not need to delete your account to fix it. Using Facebook's Limit Past Posts tool inside Audience and visibility converts every historical Public and Friends of Friends timeline post into Friends Only in one click. Paired with Lock Profile (plus Audience Selector workarounds where Profile Lock is unavailable), hiding your Friends List, forcing Tag Review, and disabling Google indexing or reverse phone lookup, you can lock down a decade of exposure in five minutes.",
        "excerpt": "Most long-time Facebook users have hundreds of forgotten Public or Friends of Friends posts from 2012–2020 still indexed and visible to strangers, recruiters, and clone scammers. Instead of deleting your entire account or editing posts individually, use Facebook's Limit Past Posts setting inside Audience and visibility to convert every historical public timeline entry to Friends Only instantly. This guide covers running Limit Past Posts safely, enabling Lock Profile (and manual workarounds in unsupported regions), setting your Friends List to Only Me, requiring manual Tag Review, and turning off search engine indexing and reverse phone or email lookups.",
        "publishedAt": "2026-12-13T04:25:00.000Z",
        "updatedAt": "2026-12-13T04:25:00.000Z",
        "category": CATEGORY,
        "tags": ["Facebook", "Privacy", "OSINT", "Social Media", "Meta"],
        "author": ADITYA,
        "altImage": "Four-stage Facebook historical privacy scrub showing Limit Past Posts sweep, Lock Profile and picture guard, Friends list and Tag Review locks, and search engine plus phone lookup opt-out",
        "svg_badge": "FACEBOOK SCRUB",
        "svg_title_1": "Facebook Exposure Scrub",
        "svg_title_2": "Limit Past Posts & Lock Profile",
        "svg_sub_1": "Convert years of Public and Friends of Friends posts to Friends Only",
        "svg_sub_2": "in one click, lock profile photos, hide Friends, and block reverse lookups.",
        "svg_cards": [
            {
                "title": "Limit Past Posts",
                "sub": "1-Click History Sweep",
                "b1": "Public -> Friends Only",
                "b2": "Friends of Friends -> Friends",
                "b3": "Note: Action is permanent",
            },
            {
                "title": "Lock Profile Guard",
                "sub": "Region & Manual Options",
                "b1": "Blocks non-friend photo zoom",
                "b2": "Applies to future & old posts",
                "b3": "Manual cover/PFP workaround",
            },
            {
                "title": "Stop OSINT Lookup",
                "sub": "Hide Graph & Search",
                "b1": "Friends List set to Only Me",
                "b2": "Enable Timeline & Tag Review",
                "b3": "Block Google & SIM lookups",
            },
        ],
        "diagram_title": "5-Minute Facebook Historical Exposure & OSINT Scrub Workflow",
        "diagram_subtitle": "Retroactively sealing old posts, profile photos, friend graphs, and search lookups",
        "diagram_takeaway": "Limit Past Posts shrinks history to Friends; hiding Friends List and SIM lookup stops cloning.",
        "diagram_steps": [
            {
                "title": "1. Limit Past Posts",
                "line1": "Audience > Posts >",
                "line2": "Limit Past Posts one-click",
                "metric": "All Old Posts -> Friends",
            },
            {
                "title": "2. Profile & Photos",
                "line1": "Lock Profile ON (or manual",
                "line2": "Only Me on old albums/PFPs)",
                "metric": "Blocks Stranger Zoom",
            },
            {
                "title": "3. Graph & Tag Gate",
                "line1": "Friends List -> Only Me;",
                "line2": "Tag & Profile Review ON",
                "metric": "Stops Clone Phishing",
            },
            {
                "title": "4. Lookup Opt-Out",
                "line1": "Disable Google indexing +",
                "line2": "phone/email reverse search",
                "metric": "Zero External Scraping",
            },
        ],
        "faq": [
            {
                "title": "Can I undo Facebook's Limit Past Posts if I change my mind later?",
                "description": "No—Limit Past Posts is a one-way batch conversion. Once it changes every historical Public and Friends of Friends timeline post to Friends Only, there is no bulk undo button; you would have to manually edit the audience selector on individual posts one by one if you ever wanted an old photo public again."
            },
            {
                "title": "Why does Limit Past Posts still leave some old profile pictures or tagged photos visible?",
                "description": "Limit Past Posts only updates posts you originally shared on your own timeline. Profile pictures (especially your current one), cover photos, and posts shared by your friends where you were merely tagged follow their own audience rules—meaning your friend's Public photo still stays visible unless you remove your tag or ask them to change its audience."
            },
            {
                "title": "Why is Facebook's Lock Profile button missing on my account?",
                "description": "Meta restricts the one-tap Lock Profile toggle to specific countries (such as India, Myanmar, Iraq, Saudi Arabia, Ukraine, and select regions) and disables it on Professional Mode profiles. If you are in the US, UK, or EU without Lock Profile, switch off Professional Mode and manually run Limit Past Posts, hide past Profile Picture/Cover albums to Only Me, and restrict How people find and contact you."
            },
            {
                "title": "Why should I set my Facebook Friends List to Only Me?",
                "description": "Profile-cloning scammers copy your public profile picture, create a fake duplicate account, and message every person listed in your visible Friends List asking for emergency UPI transfers or gift cards. Setting Who can see your friends list to Only Me blinds clone bots immediately."
            },
            {
                "title": "How do I check what strangers still see on my Facebook profile after locking everything down?",
                "description": "Open your Facebook profile page, tap the three-dot menu (...) next to Edit profile, and tap View As. This renders your exact public view as an unauthenticated stranger sees it, letting you catch any leftover public bio links, Featured photos, or public Intro details."
            }
        ],
        "html": r"""<p class="lead">If your Facebook account dates back five to fifteen years, chances are dozens of college check-ins, birthday tags, vacation albums, and <strong>Friends of Friends</strong> status updates are still quietly exposed to employers, background-check scrapers, and profile-cloning scammers. Deleting your whole account is not required to fix that footprint. Inside <strong>Settings &amp; privacy &gt; Audience and visibility</strong>, Facebook's <strong>Limit Past Posts</strong> tool retroactively shrinks years of Public and Friends of Friends timeline posts down to <strong>Friends Only</strong> in seconds. Paired with <strong>Lock Profile</strong>, hiding your <strong>Friends List</strong>, enforcing <strong>Tag Review</strong>, and blocking Google and phone-number reverse lookups, you can scrub a decade of exposure in five minutes.</p>

<figure class="my-6"><img src="/posts/facebook-profile-lock-audience-selector-retroactive-post-limit-guide-diagram.svg" alt="Four-stage Facebook historical privacy scrub showing Limit Past Posts sweep, Lock Profile and picture guard, Friends list and Tag Review locks, and search engine plus phone lookup opt-out" width="1200" height="460" /><figcaption>Five-minute Facebook privacy cleanup pipeline covering Limit Past Posts, Profile Lock, Friends List hiding, and search opt-outs.</figcaption></figure>

<h2>Step 1: Run Limit Past Posts to Shrink Historical Timeline Exposure</h2>
<p>Before adjusting future defaults, clean up the past. On mobile or desktop, open <strong>Menu &gt; Settings &amp; privacy &gt; Settings &gt; Audience and visibility &gt; Posts</strong>:</p>
<ol>
  <li>First, set <strong>Who can see your future posts?</strong> to <strong>Friends</strong> (or a Custom list excluding acquaintances and coworkers).</li>
  <li>Next, tap <strong>Limit who can see past posts</strong> (titled <strong>Limit Past Posts</strong> on desktop) &gt; tap <strong>Limit Past Posts</strong> again to confirm.</li>
  <li>Facebook sweeps every historical <strong>Public</strong> and <strong>Friends of Friends</strong> post you published on your own timeline and converts its audience selector to <strong>Friends</strong>.</li>
</ol>
<p><strong>Crucial warning:</strong> Limit Past Posts is a one-way batch operation—there is no single bulk undo button. Also note two subtle blind spots that remain public afterward: posts owned by <em>other people</em> where you were tagged (which inherit the uploader's audience), and your <strong>Current Profile Picture</strong> and <strong>Cover Photo</strong>. We fix both in the next steps.</p>

<h2>Step 2: Lock Profile (or Use the Regional Audience Selector Workaround)</h2>
<p>In supported regions such as India and several Asian and Middle Eastern markets, Facebook offers a single switch called <strong>Lock Profile</strong> that shields your timeline, blocks non-friends from zooming or screenshotting your full-size profile picture, and strips non-friend visibility from historical albums at once.</p>
<ol>
  <li>Open your Facebook Profile &gt; tap the three-dot menu (<strong>...</strong>) next to Edit profile.</li>
  <li>Tap <strong>Lock profile</strong> &gt; confirm <strong>Lock your profile</strong>.</li>
  <li><strong>Missing Lock Profile?</strong> Meta disables Lock Profile if you turned on <strong>Professional Mode</strong> (creator monetization/follower mode), and Meta does not offer the one-tap Lock Profile button in the US, UK, Canada, or EU.</li>
</ol>
<p>If your account sits outside a Lock Profile region, turn off Professional Mode first if active, then replicate nearly identical protection manually in two minutes:</p>
<ul>
  <li>Open <strong>Photos &gt; Albums &gt; Profile pictures</strong> and <strong>Cover photos</strong>. Open individual historical photos &gt; three-dot menu &gt; <strong>Edit privacy</strong> and switch old portraits to <strong>Friends</strong> or <strong>Only me</strong>.</li>
  <li>Open your current Profile Picture &gt; three-dot menu &gt; tap <strong>Turn on profile picture guard</strong> (where available) so strangers cannot download or share your avatar.</li>
  <li>Go to <strong>Settings &gt; Audience and visibility &gt; Followers and public content</strong> and restrict <strong>Who can follow me</strong> to <strong>Friends</strong> and <strong>Public post comments</strong> to <strong>Friends</strong>.</li>
</ul>

<h2>Step 3: Hide Your Friends List &amp; Force Tag and Profile Review</h2>
<p>Clone scammers rarely target your timeline text first—they target your <strong>Friends List</strong> so they can copy your photo, build a duplicate profile, and message your relatives or coworkers asking for urgent money. Stop them inside <strong>Settings &gt; Audience and visibility</strong>:</p>

<table>
  <thead>
    <tr>
      <th>Setting Path</th>
      <th>Recommended Value</th>
      <th>Why It Matters</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>How people find and contact you &gt; Who can see your friends list?</strong></td>
      <td><strong>Only me</strong></td>
      <td>Prevents clone bots and OSINT scrapers from harvesting your social graph (mutual friends still appear naturally).</td>
    </tr>
    <tr>
      <td><strong>How people find and contact you &gt; Who can send you friend requests?</strong></td>
      <td><strong>Friends of friends</strong></td>
      <td>Cuts random cold-add spam and fake recruiter/romance scam accounts.</td>
    </tr>
    <tr>
      <td><strong>Profile and tagging &gt; Who can post on your profile?</strong></td>
      <td><strong>Only me</strong> (or Friends)</td>
      <td>Stops spammy birthday promos or hijacked friend accounts from posting phishing links directly on your wall.</td>
    </tr>
    <tr>
      <td><strong>Profile and tagging &gt; Review tags people add to your posts?</strong></td>
      <td><strong>ON</strong></td>
      <td>Forces manual approval before any friend's tag adds that post to your Profile or links your name.</td>
    </tr>
    <tr>
      <td><strong>Profile and tagging &gt; Review posts you're tagged in before the post appears on your profile?</strong></td>
      <td><strong>ON</strong></td>
      <td>Keeps embarrassing or spammy group photos off your Timeline until you explicitly approve them.</td>
    </tr>
  </tbody>
</table>

<h2>Step 4: Block Google Search Indexing &amp; Phone-Number Reverse Lookups</h2>
<p>Even with a tight timeline, leaving phone-number lookup or search-engine indexing enabled lets any stranger holding your mobile number—or typing your full name into Google—verify your real-life identity and locate your Facebook URL.</p>
<ol>
  <li>Open <strong>Settings &gt; Audience and visibility &gt; How people find and contact you</strong>.</li>
  <li>Set <strong>Who can look you up using the email address you provided?</strong> to <strong>Only me</strong> (or <strong>Friends</strong>).</li>
  <li>Set <strong>Who can look you up using the phone number you provided?</strong> to <strong>Only me</strong>. This is critical: otherwise anyone with your phone number from a WhatsApp group, classifieds ad, or Truecaller leak can pull up your personal Facebook profile instantly.</li>
  <li>Toggle <strong>OFF</strong> <strong>Do you want search engines outside of Facebook to link to your profile?</strong> Note that Google, Bing, and DuckDuckGo cached previews can take several weeks to drop out after disabling this toggle; if a sensitive old profile still lingers on Google results, pair this with our <a href="/social/data-broker-opt-out-truecaller-justdial-search-removal-india-global">data-broker and search removal checklist</a>.</li>
</ol>

<div class="callout"><strong>Remember Facebook Groups &amp; Marketplace:</strong> Your personal profile lock does <em>not</em> hide posts or comments you drop inside Public Facebook Groups or public Marketplace listings—those remain readable to everyone in the group and often appear in search results. Read our <a href="/social/facebook-groups-anonymous-posting-admin-audit-log-identity-limits">Facebook Groups anonymous posting privacy guide</a> before commenting in large public communities.</div>

<h2>Step 5: Verify With View As &amp; Purge Background Telemetry</h2>
<p>Never assume settings saved properly without inspecting your profile from the outside. Go to your Facebook profile page, tap the three-dot menu (<strong>...</strong>) next to Edit profile, and tap <strong>View As</strong> (or open your profile URL inside a logged-out private browser window).</p>
<ul>
  <li>Check your <strong>Intro / Bio</strong> section: remove old workplace names, high schools, hometown, or relationship links you no longer want strangers seeing (edit each Intro item's individual audience icon to <strong>Friends</strong> or <strong>Only me</strong>).</li>
  <li>Scroll down your public timeline preview: if any single post still shows a globe icon, tap its three-dot menu and switch it to <strong>Friends</strong> or move it to <strong>Trash</strong>.</li>
  <li>For bulk cleanup of embarrassing old comments, likes, and check-ins from a specific year, open <strong>Settings &gt; Your activity &gt; Activity log &gt; Manage your activity</strong>, filter by date range, and archive or trash batches cleanly.</li>
</ul>
<p>Once your public profile looks clean in <strong>View As</strong>, go two steps deeper so Meta stops collecting off-site data and advertising telemetry behind the scenes: purge background geofencing via our <a href="/social/facebook-location-history-background-geofencing-purge-guide">Facebook location tracking purge guide</a>, lock down off-Facebook tracking and ad topics with our <a href="/social/meta-accounts-center-ad-preferences-inferred-interests-purge-guide">Meta Accounts Center Ad Preferences guide</a>, and harden your login credentials using our <a href="/social/social-media-2fa-lockdown-hardware-security-keys-totp-guide">hardware key and TOTP 2FA checklist</a>.</p>

<h2>What Limit Past Posts Misses: Photo Albums, Cover Images &amp; Timeline Tagging</h2>
<p>Many users tap <strong>Limit Past Posts</strong>, assume everything older is invisible to strangers, and skip verification—only to find wedding galleries, past Profile Pictures, and college album folders still ranking in Google Image Search months later. Understanding the exact exceptions inside Facebook's database prevents unpleasant surprises:</p>
<ul>
  <li><strong>Profile Pictures &amp; Cover Photos Stay Public by Default:</strong> Even with <em>Friends Only</em> applied globally, Cover Photos remain public on unlocked accounts, and historical Profile Pictures uploaded inside the dedicated <em>Profile Pictures</em> album retain their original public audience unless clicked and switched individually to <strong>Only me</strong> or <strong>Friends</strong> (or concealed globally via <strong>Lock Profile</strong> in supported countries).</li>
  <li><strong>Custom Photo Albums Override Timeline Visibility:</strong> Multi-photo albums uploaded years ago (for instance, <em>Europe Trip 2016</em>) store album-level visibility separately from standard text updates. Open <em>Photos &rarr; Albums</em>, click the three-dot menu on each album, select <em>Edit Album</em>, and lock the audience selector down explicitly.</li>
  <li><strong>How Timeline Review Differs From Tag Review:</strong> Turning on <strong>Tag Review</strong> forces your approval before another person's tag binds to your photo or friend network, whereas <strong>Timeline Review</strong> stops friends' tagged posts from displaying automatically on your main profile grid. Enable <em>both</em> toggles under <em>Profile and tagging</em> so embarrassing party photos shared by acquaintances cannot surface to recruiters.</li>
  <li><strong>Clearing Stale Google Search Cached Snippets:</strong> Even after switching off <em>Do you want search engines outside of Facebook to link to your profile?</em>, Google's index keeps old public profile blurbs cached for weeks until recrawled. Copy any remaining stale Facebook URLs appearing under a search of your name and submit an immediate cache drop via Google's <strong>Refresh Outdated Content</strong> removal tool, or follow our <a href="/social/data-broker-opt-out-truecaller-justdial-search-removal-india-global">search result removal and data-broker cleanup workflow</a> for persistent directories.</li>
</ul>
<pre><code># 5-Minute Verification Sequence After Scrubbing Facebook
1. Profile &gt; (...) &gt; View As (Public preview)
   -&gt; Confirm zero old text posts, work/college badges, or friend counts appear.
2. Photos &gt; Albums &gt; Audit Profile Pictures, Cover Photos, and older multi-photo folders.
3. Settings &gt; Blocking &amp; Inactive Sessions &gt; Purge unknown Chrome/Android log-ins.</code></pre>

<h3>Download a Full Offline Archive Before Bulk Pruning Marketplace or Group Posts</h3>
<p>Before deleting old college photo folders or scrubbing Marketplace buy-and-sell listings manually, request a structured JSON/HTML archive inside <strong>Accounts Center &rarr; Your information and permissions &rarr; Download your information</strong>. Selecting high-resolution media preserves original camera timestamps and comments locally on an encrypted SSD so family memories remain backed up off Meta's servers. Note also that <strong>Limit Past Posts</strong> does not change historical posts you authored inside <em>Public Facebook Groups</em> or comments left on news pages—open your <strong>Activity Log &rarr; Groups &amp; Comments</strong> filter to delete embarrassing public group comments or leave dormant groups cleanly. Finally, review active Marketplace seller profiles and disable <em>Show this listing on your Facebook profile</em> for sold household electronics and vehicles so strangers cannot inspect past home pickup neighborhoods, and lock past pinned featured photos down to <strong>Friends</strong> manually before logging out across old browsers.</p>""",
    },
    {
        "id": 770,
        "slug": "meta-accounts-center-ad-preferences-inferred-interests-purge-guide",
        "title": "Meta Accounts Center Ad Preferences Purge: Clear Off-Meta Pixel Telemetry, Broker Lists & Ad Topics",
        "metaTitle": "Meta Accounts Center Ad Preferences & Pixel Telemetry Purge",
        "metaDescription": "Lock down Meta Accounts Center Ad Preferences across Facebook, Instagram, and Threads: trim Ad Topics, block broker lists, and disconnect Activity off Meta.",
        "metaKeywords": "meta accounts center ad preferences, activity off meta technologies disconnect, clear previous activity meta, meta custom audience data brokers, meta ad topics see less, meta inferred profile categories off, eu ad free meta subscription vs india",
        "description": "Inside Meta Accounts Center, Ad Preferences quietly unifies tracking across Facebook, Instagram, and Threads—combining your in-app taps with hashed email/phone Custom Audience uploads from data brokers and off-site Meta Pixel or Conversions API telemetry from shopping websites. Simply tapping Hide Ad does nothing to stop that pipeline. This guide walks step-by-step through Meta Accounts Center Ad Preferences to prune Ad Topics, block advertisers using uploaded data-broker lists, purge and disconnect Activity off Meta technologies, disable inferred Profile Information targeting categories like employer and education, and clarify how EU ad-free options differ from India and global controls.",
        "excerpt": "Simply tapping Hide Ad on an Instagram Reel or Facebook post only tweaks one creative without stopping the underlying tracking engine inside Meta Accounts Center. Meta Ad Preferences stitches together Facebook, Instagram, and Threads behavior alongside hashed email/phone Custom Audiences uploaded by data brokers and off-site Meta Pixel or Conversions API telemetry from retailers and apps. Learn how to audit Ad Topics, clear and disconnect Activity off Meta technologies, opt out of inferred Profile Information categories like employer and relationship status, stop Ads shown off Meta, and compare EU less-personalized ad options against India and global defaults.",
        "publishedAt": "2026-12-13T04:15:00.000Z",
        "updatedAt": "2026-12-13T04:15:00.000Z",
        "category": CATEGORY,
        "tags": ["Meta", "Ad Privacy", "Facebook", "Instagram", "Tracking"],
        "author": ADITYA,
        "altImage": "Four-layer Meta Accounts Center privacy purge covering Ad Topics trimming, Customer List and data-broker opt-outs, Activity off Meta disconnect, and inferred Profile Information switches",
        "svg_badge": "META AD PURGE",
        "svg_title_1": "Meta Accounts Center",
        "svg_title_2": "Ad Preferences & Pixel Purge",
        "svg_sub_1": "Purge Activity off Meta Pixel telemetry, data-broker Customer Lists,",
        "svg_sub_2": "Ad Topics, and inferred profile categories across IG, FB & Threads.",
        "svg_cards": [
            {
                "title": "Off-Meta Telemetry",
                "sub": "Clear & Disconnect CAPI",
                "b1": "Clear previous activity log",
                "b2": "Disconnect future activity",
                "b3": "Severs Pixel & SDK linkage",
            },
            {
                "title": "Broker & Topic Cut",
                "sub": "Stop Inferred Profiling",
                "b1": "Hide broker Custom Audiences",
                "b2": "Set sensitive topics See less",
                "b3": "Turn off employer/edu ad use",
            },
            {
                "title": "Regional Controls",
                "sub": "EU vs India / Global",
                "b1": "EU: Less-personalized ads",
                "b2": "Global: Opt out partner data",
                "b3": "Kill Ads shown off Meta apps",
            },
        ],
        "diagram_title": "Meta Accounts Center Ad Tracking & Telemetry Severing Flow",
        "diagram_subtitle": "Cutting off first-party profile inference, Pixel/CAPI telemetry, and broker list matching",
        "diagram_takeaway": "Disconnect Activity off Meta, hide Profile Info, and disable Partner Ads to stop retargeting.",
        "diagram_steps": [
            {
                "title": "1. Off-Meta Purge",
                "line1": "Your info & permissions ->",
                "line2": "Clear + Disconnect future",
                "metric": "Cuts Pixel/CAPI Link",
            },
            {
                "title": "2. Broker Lists",
                "line1": "Ad settings -> Activity from",
                "line2": "ad partners -> No, don't use",
                "metric": "Stops Retargeting",
            },
            {
                "title": "3. Profile Fields",
                "line1": "Profile info categories OFF",
                "line2": "Social interactions: Only Me",
                "metric": "Blocks Job/Edu Ads",
            },
            {
                "title": "4. Ad Topics & Off",
                "line1": "Set Ad Topics to See less;",
                "line2": "Ads shown off Meta -> Not ok",
                "metric": "Minimal Ad Footprint",
            },
        ],
        "faq": [
            {
                "title": "Does disconnecting Activity off Meta technologies stop me from seeing ads on Instagram or Facebook?",
                "description": "No—you still see the same volume of ads across Reels, Stories, and Feeds unless you live in the EEA/EU and choose a paid ad-free plan. Disconnecting Activity off Meta technologies stops Meta from tying external shopping website Pixels, mobile SDK crashes, and Conversions API purchases directly to your personal ad profile."
            },
            {
                "title": "How do advertisers target me on Instagram or Facebook if I never visited their page?",
                "description": "Most unfamiliar retargeting comes from Meta Custom Audiences: a retailer, bank, or data broker hashes your email address or phone number with SHA-256 and uploads it to Meta Ads Manager, which matches that hash against your Meta account—or from a third-party website firing Meta Pixel or Conversions API (CAPI) events back to Meta."
            },
            {
                "title": "Why is there no option to turn off all personalized ads in India or the US compared to Europe?",
                "description": "Under EU Digital Markets Act and GDPR enforcement, Meta was required to offer EEA/EU/Swiss users either a paid ad-free subscription or a free 'less-personalized ads' mode powered strictly by contextual signals and minimal account data. Outside Europe (including India and the US), Meta still shows personalized ads by default, though you can sever off-Meta partner data, profile categories, and off-Meta ad placements."
            },
            {
                "title": "What happens to my logins if I clear Activity off Meta technologies?",
                "description": "Clearing previous activity and disconnecting future activity can log you out of third-party websites or mobile games where you previously used 'Continue with Facebook' to sign in, because Meta detaches external app tokens alongside telemetry. Always verify important gaming or shopping accounts use an email/password login first."
            },
            {
                "title": "Should I still use phone-level ad ID resets alongside Meta Accounts Center changes?",
                "description": "Yes. Meta's iOS and Android apps also read device advertising identifiers (GAID on Android, IDFA on iOS when ATT allows) and third-party SDK telemetry. Combine Meta Accounts Center opt-outs with OS-level ad tracking resets and DNS/tracker filtering for layered defense."
            }
        ],
        "html": r"""<p class="lead">Tapping <em>Hide ad</em> on a single sponsored Instagram Reel does almost nothing to slow down cross-app profiling. Inside <strong>Meta Accounts Center &gt; Ad preferences</strong>, Meta merges behavioral signals across Facebook, Instagram, and Threads with two hidden external pipelines: <strong>Custom Audiences</strong> uploaded by advertisers and data brokers using SHA-256 hashes of your email or phone number, and <strong>Activity off Meta technologies</strong> sent silently from shopping sites via Meta Pixel and server-side Conversions API (CAPI). Walking systematically through Ad Preferences lets you purge and disconnect off-Meta telemetry, turn off inferred profile targeting, prune Ad Topics, and understand EU versus India and global limits.</p>

<figure class="my-6"><img src="/posts/meta-accounts-center-ad-preferences-inferred-interests-purge-guide-diagram.svg" alt="Four-layer Meta Accounts Center privacy purge covering Ad Topics trimming, Customer List and data-broker opt-outs, Activity off Meta disconnect, and inferred Profile Information switches" width="1200" height="460" /><figcaption>Severing off-Meta Pixel telemetry, data-broker Custom Audiences, and profile-based ad targeting inside Meta Accounts Center.</figcaption></figure>

<h2>Why Meta Centralized Ad Tracking Inside Accounts Center</h2>
<p>Years ago, Facebook and Instagram kept semi-separate ad preference menus. Now, every profile linked inside <strong>Meta Accounts Center</strong> shares a unified ad identity graph. That means searching kitchen gear on a Threads thread, tapping a sneaker link inside Instagram, or checking an event on Facebook feeds the exact same inference engine—and why understanding <a href="/social/phone-microphone-listening-myths-vs-real-ad-tracking-algorithms">how social ad algorithms actually target you without microphone eavesdropping</a> makes these settings far easier to disarm.</p>
<p>Open the settings from any Meta app: <strong>Settings and activity &gt; Accounts Center &gt; Ad preferences</strong> (or open <code>accountscenter.meta.com/ad_preferences</code> directly on desktop).</p>

<h2>Step 1: Purge &amp; Disconnect Activity Off Meta Technologies</h2>
<p>Before touching ad topics, cut the external pipeline feeding your profile from thousands of non-Meta websites and Android/iOS apps. Note that Meta moved this switch out of Ad Preferences into the neighboring Accounts Center tab:</p>
<ol>
  <li>Inside <strong>Accounts Center</strong>, tap <strong>Your information and permissions</strong> &gt; <strong>Your activity off Meta technologies</strong>.</li>
  <li>Tap <strong>Recent activity</strong> to inspect the exact list of retailers, food delivery apps, fintech portals, and blogs actively transmitting Pixel or SDK events tied to your account.</li>
  <li>Tap <strong>Clear previous activity</strong> &gt; confirm to unlink that historical browsing log from your Meta account. (Heads-up: clearing can sign you out of websites where you used <em>Login with Facebook</em>.)</li>
  <li>Tap <strong>Manage future activity</strong> &gt; select <strong>Disconnect future activity</strong> &gt; confirm <strong>Disconnect</strong>.</li>
  <li>Also open <strong>Specific activity you've disconnected</strong> periodically if you ever re-enable Facebook Login for an app. For deeper technical context on how server-side Conversions API still tries to match purchases even when browser cookies fail, read our <a href="/social/facebook-shadow-profile-off-meta-tracking-purge-guide">Off-Facebook CAPI &amp; shadow profile teardown</a>.</li>
</ol>

<h2>Step 2: Lock Down All Four Sub-Menus in Ad Settings</h2>
<p>Return to <strong>Accounts Center &gt; Ad preferences &gt; Ad settings</strong>. Four separate levers control how third parties and internal Meta fields feed ad auctions:</p>

<table>
  <thead>
    <tr>
      <th>Ad Settings Sub-Menu</th>
      <th>What Meta Uses By Default</th>
      <th>Recommended Opt-Out Setting</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Activity information from ad partners</strong></td>
      <td>Matches Pixel/CAPI shopping behavior and partner SDK events to show retargeting ads</td>
      <td>Select your account &gt; choose <strong>No, don't make my ads more relevant by using this information</strong></td>
    </tr>
    <tr>
      <td><strong>Categories used to reach you &gt; Profile information</strong></td>
      <td>Uses your Relationship Status, Employer, Job Title, and Education for B2B/life-event ad targeting</td>
      <td>Toggle <strong>OFF</strong> all four fields (Employer, Job Title, Education, Relationship Status)</td>
    </tr>
    <tr>
      <td><strong>Audience-based advertising (Advertisers using your activity or info)</strong></td>
      <td>Allows brands &amp; data brokers to upload your hashed email/phone Custom Audience list</td>
      <td>Open <strong>Advertisers you've seen</strong> &amp; <strong>Who uploaded a list</strong> &gt; tap <strong>Hide ads</strong> / opt out of list-based matching where shown</td>
    </tr>
    <tr>
      <td><strong>Ads shown off of Meta</strong></td>
      <td>Allows Meta Audience Network to serve targeted ads inside third-party mobile apps &amp; games</td>
      <td>Set to <strong>Not allowed</strong> (stops Meta from using your IG/FB profile inside external ad-supported apps)</td>
    </tr>
  </tbody>
</table>

<p>While inside <strong>Ad settings</strong>, also tap <strong>Social interactions</strong> (under <em>Who can see your social interactions alongside ads?</em>) and change it from <em>Friends</em> to <strong>Only me</strong>. That stops Instagram and Facebook from slapping your name and profile photo onto sponsored posts saying <em>Aditya likes this brand</em> in your friends' feeds.</p>

<h2>Step 3: Prune Ad Topics &amp; Audit Custom Audience Advertisers</h2>
<p>Next, switch from <strong>Ad settings</strong> to the adjacent <strong>Ad topics</strong> and <strong>Advertisers</strong> tabs inside <strong>Ad preferences</strong>:</p>
<ul>
  <li><strong>Ad topics:</strong> Tap <strong>See all</strong>. Meta automatically assigns sensitive and commercial interest buckets based on posts you linger on—including Alcohol, Parenting, Pets, Politics/Social Issues, Gambling, and Weight Loss. For any unwanted or intrusive topic, tap it and select <strong>See less</strong>.</li>
  <li><strong>Recent ad activity / Advertisers you've seen:</strong> Open the <strong>Advertisers</strong> tab and check <strong>Advertisers whose ads you've clicked</strong> and <strong>Advertisers using a list of customers</strong>. Tap <strong>Hide</strong> on brands or lead aggregators you never intentionally subscribed to, and revoke your email/phone directly on their portals if they bought your contact info from a broker.</li>
</ul>

<h2>Step 4: EU Ad-Free &amp; Less-Personalized Ads vs. India &amp; Global Controls</h2>
<p>Privacy guides often tell readers to toggle off personalized ads completely—instructions that mysteriously vanish depending on which country your account is registered in. Understanding the regulatory split prevents wasted menu hunting:</p>
<ul>
  <li><strong>EEA, EU &amp; Switzerland:</strong> Under Digital Markets Act (DMA) and GDPR rulings, Meta provides two distinct paths inside <strong>Ad preferences &gt; Ad experience</strong>: either pay a monthly subscription for <strong>No ads</strong> across linked Facebook and Instagram accounts, or use the free tier with <strong>Less-personalized ads</strong> (which relies strictly on minimal session context rather than long-term behavioral history, though brief unskippable ad breaks may appear).</li>
  <li><strong>India, US, UK &amp; Rest of World:</strong> Meta does not currently offer a free <em>less-personalized contextual-only</em> toggle or an official ad-free paid tier for regular consumer accounts. You will continue seeing sponsored Reels and Feed ads, which makes disconnecting <strong>Activity off Meta</strong>, turning off <strong>Ad partners</strong>, disabling <strong>Profile information</strong> categories, and resetting device-level advertising IDs the highest-leverage defense available.</li>
</ul>

<div class="callout"><strong>Do not forget Threads &amp; Meta AI separation:</strong> Because Threads shares your Instagram login inside Meta Accounts Center, ad settings apply across Threads automatically—yet public Threads replies and Instagram captions can still feed generative training models depending on region. Review our <a href="/social/meta-ai-data-training-opt-out-whatsapp-instagram-facebook-india">Meta AI training opt-out &amp; isolation guide</a> and our <a href="/social/instagram-threads-cross-posting-tracking-session-sharing-audit">Instagram &amp; Threads coupling audit</a> to keep profiles isolated.</div>

<h2>Step 5: Pair Meta Opt-Outs With Device &amp; Browser Hardening</h2>
<p>Because Meta apps embed their own mobile telemetry SDKs and in-app browsers, pairing Accounts Center cleanup with OS-level restrictions closes the remaining attribution loopholes:</p>
<ol>
  <li><strong>On Android:</strong> Reset or delete your Google Advertising ID inside <strong>Settings &gt; Google &gt; Ads &gt; Delete advertising ID</strong>—follow our <a href="/how-to/how-to-disable-targeted-ad-tracking-android-google-settings-2026">Android targeted ad tracking disable guide</a> for exact Android 14/15/16 steps.</li>
  <li><strong>On iPhone:</strong> Go to <strong>Settings &gt; Privacy &amp; Security &gt; Tracking</strong> and confirm <strong>Allow Apps to Request to Track</strong> is toggled <strong>OFF</strong> (or individually OFF for Instagram, Facebook, and Threads) so Meta cannot read your IDFA.</li>
  <li><strong>On the Web:</strong> Never browse retail sites logged into Facebook in the same browser container. Isolate Meta inside a dedicated browser profile or Firefox Multi-Account Container, and review our <a href="/social/how-to-stop-instagram-tracking-across-other-apps-web">cross-site Instagram web tracking lockdown</a> to block embedded Pixel beacons on third-party blogs.</li>
</ol>

<h2>Why Advertiser Custom Audiences Re-Appear Without Contact Hygiene</h2>
<p>When scrolling through <strong>Ad Preferences &rarr; Advertisers whose ads you have clicked</strong> or <strong>Custom Audiences</strong> inside Meta Accounts Center, users are frequently startled to see local car dealerships, dental clinics, coaching institutes, or airline loyalty portals they never followed on Instagram. This targeting rarely stems from clicking ads; it happens through <strong>CRM hashed audience uploads</strong>.</p>
<p>Businesses and third-party data brokers export customer CSV lists containing phone numbers and email addresses, normalize whitespace, compute deterministic cryptographic SHA-256 hashes locally, and upload those hashes into Meta Ads Manager. Meta matches those hashes cleanly against your verified login phone and email inside Accounts Center without needing third-party browser cookies. Even if you click <em>Hide ads from this advertiser</em> today, the next vendor who purchases your loyalty phone number uploads a fresh matched list tomorrow.</p>
<ul>
  <li><strong>Separating Shopping/Loyalty Contact Details From Social Logins:</strong> Stop handing retail stores, airline kiosks, and event portals the exact Gmail or mobile number tied to Meta Accounts Center. Pair masked alias emails with isolated Firefox Multi-Account Containers or separate Chrome work/shopping profiles so retail sign-ups never merge cleanly with your Instagram graph.</li>
  <li><strong>Understand Clear vs. Disconnect Off-Meta Activity Caveats:</strong> Clicking <strong>Clear previous activity</strong> wipes existing linked Pixel history, yet e-commerce shops fire new conversions within hours unless you toggle <strong>Disconnect future activity</strong> globally. Note that enabling global disconnection can break single-sign-on <em>Continue with Facebook</em> buttons on external third-party gaming or shopping portals—making clean email-and-password migration off Facebook Login essential beforehand.</li>
  <li><strong>Blocking Pixels Before Data Leaves Your Home Network:</strong> Combining Meta Accounts Center resets with local DNS filtering (via AdGuard Home, Pi-hole, or encrypted NextDNS profiles) blocks third-party analytics domains (such as <code>connect.facebook.net</code> and <code>graph.facebook.com</code> ad beacons) across every smart TV, browser, and mobile app on your home Wi-Fi simultaneously.</li>
  <li><strong>Verify Mobile App Tracking Permissions After Every Major Update:</strong> Both iOS and Android OEM skins occasionally prompt again or add AI partner integrations after major platform releases. Keep a calendar reminder every quarter to confirm <em>Allow Apps to Request to Track</em> remains off on iOS, delete your Android Advertising ID periodically, and inspect Meta Accounts Center's <em>Connected Experiences</em> log so freshly launched cross-app sync toggles never silently reactivate behavioral sharing without your knowledge.</li>
</ul>
<pre><code># Quarterly Meta Privacy &amp; Off-Site Telemetry Verification
1. Accounts Center &gt; Ad preferences &gt; Manage info &gt; Activity off Meta technologies
   -&gt; Tap "Clear previous activity" + verify "Disconnect future activity" is ON.
2. Ad preferences &gt; Ad settings &gt; Categories used to reach you
   -&gt; Uncheck Employer, Job Title, Education, Relationship Status.
3. Verify Ad topics &amp; Social interactions visibility set to "Only me" / "No one".</code></pre>
<p>Note that while Meta's Ad Preferences reset prevents off-site Meta Pixel conversions from enriching your cross-app commercial profile, it does not erase public comments, marketplace messages, or friend-list visibility inside Facebook and Instagram themselves. Combine this quarterly Ad Preferences purge with stricter audience defaults—locking old timeline entries to Friends Only, limiting who sees your Reels and Stories, and reviewing active third-party app OAuth logins twice a year. Doing both stops third-party advertisers from retargeting you around the web while reducing the surface area exposed directly to public OSINT scrapers and unsolicited marketing bots that harvest public comment threads.</p>""",
    },
    {
        "id": 771,
        "slug": "creator-link-in-bio-trackers-linktree-utm-referral-privacy-audit",
        "title": "Link-in-Bio Tracking Exposed: How Linktree, Beacons & In-App Browsers Inject fbclid, ttclid & Pixels",
        "metaTitle": "Link-in-Bio Privacy Audit: Linktree, fbclid, ttclid & Pixels",
        "metaDescription": "See what fires when tapping a creator's Linktree, Beacons, or Stan Store bio URL inside Instagram or TikTok, and strip fbclid, ttclid, and pixels cleanly.",
        "metaKeywords": "linktree privacy tracking pixel, fbclid ttclid in app browser, creator link in bio trackers, instagram webview tracking injection, remove utm fbclid links firefox brave, beacons stan store analytics pixel, open in external browser privacy",
        "description": "Tapping a creator's Linktree, Beacons, or Stan Store bio URL inside Instagram, TikTok, or YouTube looks like visiting a harmless bookmark page—yet three hidden tracking layers fire before the destination website even loads. First, Meta and TikTok's in-app WebView appends click identifiers like fbclid or ttclid and injects JavaScript telemetry bridges. Second, the link-in-bio hub fires its own analytics alongside creator-embedded Meta Pixels and Google Analytics tags. Third, UTM parameters carry that attribution chain into the merchant checkout. This audit unpacks every tracking parameter and shows how readers strip URL surveillance using Brave, Firefox, and external browser handoffs.",
        "excerpt": "Tapping a creator's Linktree, Beacons, or Stan Store link inside Instagram, TikTok, or YouTube triggers a multi-stage tracking chain before you ever read the target page. Social apps launch an embedded in-app WebView that injects click identifiers such as fbclid or ttclid alongside JavaScript tracking bridges, while the link-in-bio hub fires Meta Pixel, TikTok Pixel, and GA4 retargeting scripts immediately on page load. Learn how UTM parameters, server-side CAPI hooks, and affiliate redirects profile your clickstream—and how readers defeat bio-link surveillance with Open in Default Browser, Firefox query stripping, Brave Clean Links, and DNS blockers.",
        "publishedAt": "2026-12-13T04:05:00.000Z",
        "updatedAt": "2026-12-13T04:05:00.000Z",
        "category": CATEGORY,
        "tags": ["Link-in-Bio", "Tracking", "UTM", "Instagram", "Privacy"],
        "author": DEEPAK,
        "altImage": "Four-hop creator link-in-bio surveillance flow from social app tap and WebView fbclid or ttclid injection through Linktree or Beacons retargeting pixels to merchant checkout attribution and browser stripping defenses",
        "svg_badge": "BIO LINK AUDIT",
        "svg_title_1": "Creator Link-in-Bio Trackers",
        "svg_title_2": "WebView, fbclid & Pixel Audit",
        "svg_sub_1": "What really fires when tapping Linktree, Beacons & Stan Store inside",
        "svg_sub_2": "Instagram or TikTok—and how readers strip fbclid, ttclid & UTM tags.",
        "svg_cards": [
            {
                "title": "App WebView Bridge",
                "sub": "Host App Injection",
                "b1": "Appends fbclid / ttclid IDs",
                "b2": "Injects Meta pcm.js bridge",
                "b3": "Bypasses external blockers",
            },
            {
                "title": "Bio Hub Trackers",
                "sub": "Linktree, Beacons & Stan",
                "b1": "Fires Meta & TikTok Pixels",
                "b2": "Logs device & geo metrics",
                "b3": "Chains UTM & affiliate hops",
            },
            {
                "title": "Reader Stripping",
                "sub": "Clean Browser Handoff",
                "b1": "Open in Default Browser",
                "b2": "Brave / Firefox strip params",
                "b3": "NextDNS / AdGuard blocks SDKs",
            },
        ],
        "diagram_title": "Anatomy of a Creator Link-in-Bio Tap Across Social WebViews",
        "diagram_subtitle": "How click IDs, in-app JavaScript bridges, and bio-hub Pixels chain across four redirects",
        "diagram_takeaway": "Escape the in-app WebView first, then let Brave or Firefox strip fbclid, ttclid, and UTMs.",
        "diagram_steps": [
            {
                "title": "1. App Bio Tap",
                "line1": "IG/TikTok opens internal",
                "line2": "WebView + adds fbclid/ttclid",
                "metric": "Click ID Bound to Profile",
            },
            {
                "title": "2. Bio Hub Load",
                "line1": "Linktree/Beacons fires GA4,",
                "line2": "Meta Pixel & TikTok Pixel",
                "metric": "Instant Retargeting Hit",
            },
            {
                "title": "3. Outbound Redirect",
                "line1": "302 hop adds utm_source +",
                "line2": "affiliate/Stan referral tag",
                "metric": "Cross-Site Attribution",
            },
            {
                "title": "4. Reader Defense",
                "line1": "Open in Firefox/Brave +",
                "line2": "strip query & block pixels",
                "metric": "Zero Attribution Leak",
            },
        ],
        "faq": [
            {
                "title": "Why do links inside Instagram or TikTok open in an in-app browser instead of Chrome or Safari?",
                "description": "Keeping you inside an embedded WebView (WKWebView on iOS, Android System WebView on Android) prevents your system ad blockers, Firefox containers, or Brave Shields from blocking tracking scripts—and lets Meta or TikTok inject their own JavaScript bridges to observe page loads, link taps, and checkout events."
            },
            {
                "title": "What is the difference between utm_source and fbclid or ttclid?",
                "description": "UTM tags (like utm_source=instagram) are generic campaign labels readable by any website analytics script to see which platform sent traffic. By contrast, fbclid (Meta), ttclid (TikTok), and gclid (Google) are unique per-click cryptographic identifiers that tie your exact social media session directly to off-site conversions."
            },
            {
                "title": "Do Linktree and Beacons actually let creators embed Meta Pixels on their bio page?",
                "description": "Yes. Pro tiers on Linktree, Beacons, Stan Store, and Koji let creators paste a Meta Pixel ID, TikTok Pixel ID, and Google Analytics 4 measurement ID directly into the bio page header. Just opening the link-in-bio page—even before clicking any button—fires ViewContent events to build retargeting ad audiences."
            },
            {
                "title": "Can I turn off the Instagram or TikTok in-app browser permanently?",
                "description": "Neither Instagram nor TikTok offers a reliable global setting to force external browsers on every tap. Instead, tap the three-dot menu in the top or bottom corner of the in-app WebView immediately and pick Open in Chrome, Open in Safari, or Open in external browser—or long-press/copy the bio URL manually."
            },
            {
                "title": "What is the easiest way for creators to run a link-in-bio page without tracking followers?",
                "description": "Creators who care about reader privacy can host a static HTML bio page on Cloudflare Pages, GitHub Pages, or a simple WordPress/Next.js /links route on their own domain with zero third-party pixels, zero affiliate redirect proxies, and clean destination URLs."
            }
        ],
        "html": r"""<p class="lead">Tapping a creator's <code>linktr.ee</code>, <code>beacons.ai</code>, or <code>stan.store</code> bio link inside Instagram, TikTok, or YouTube looks like opening a minimalist list of bookmarks. Under the hood, three distinct surveillance layers execute before you even skim the destination article or store page. First, the host social app launches an embedded in-app WebView that appends unique click tokens such as <code>fbclid</code> or <code>ttclid</code> and injects JavaScript telemetry listeners. Second, the link-in-bio hub fires its own analytics alongside creator-installed Meta Pixel, TikTok Pixel, and GA4 retargeting scripts. Third, outbound redirects stack UTM tags and affiliate cookies. Here is how that pipeline works—and how readers block it.</p>

<figure class="my-6"><img src="/posts/creator-link-in-bio-trackers-linktree-utm-referral-privacy-audit-diagram.svg" alt="Four-hop creator link-in-bio surveillance flow from social app tap and WebView fbclid or ttclid injection through Linktree or Beacons retargeting pixels to merchant checkout attribution and browser stripping defenses" width="1200" height="460" /><figcaption>Tracing what fires across in-app WebViews, bio-link hubs, and UTM redirects—and where privacy-hardened browsers break the chain.</figcaption></figure>

<h2>Stage 1: The In-App WebView Trap (Meta &amp; TikTok Injection)</h2>
<p>When you tap a bio link inside the Instagram or TikTok mobile app, the app intentionally intercepts the URL instead of handing it cleanly to Firefox, Brave, Chrome, or Safari. That keeps your session trapped inside an app-controlled <strong>WebView</strong> (iOS <code>WKWebView</code> or Android System WebView) with two immediate privacy consequences:</p>
<ul>
  <li><strong>Unique Click ID Appending:</strong> Before the page loads, Meta appends <code>?fbclid=IwAR...</code> (and sometimes <code>igshid=</code>) while TikTok appends <code>?ttclid=...</code>. Unlike generic campaign tags, these click IDs are unique per tap—allowing Meta or TikTok to link your logged-in app account directly to whatever happens on the destination website.</li>
  <li><strong>JavaScript Bridge Injection:</strong> Security researchers demonstrated that Meta's iOS in-app browser injects <code>pcm.js</code> (and related Meta Pixel measurement hooks) while TikTok's WebView injects event listeners capable of monitoring outbound clicks, button selections, and form inputs—bypassing any ad-blocking extensions installed in your default browser. Read our <a href="/social/tiktok-data-harvesting-fingerprinting-defense-guide">TikTok WebView fingerprinting teardown</a> and <a href="/social/tiktok-link-tracker-tracking-parameters-browser-sandbox-isolation">TikTok share-parameter tracking guide</a> for deeper packet-level details.</li>
</ul>

<h2>Stage 2: What Fires Inside Linktree, Beacons &amp; Stan Store</h2>
<p>Even if the creator never wrote a line of tracking code, commercial link-in-bio platforms monetize analytics by sitting as an HTTP intermediary between your social tap and the final URL. On paid creator tiers, three tracking systems commonly fire the instant the bio page renders:</p>

<table>
  <thead>
    <tr>
      <th>Tracking Layer</th>
      <th>Examples Found on Bio Hubs</th>
      <th>Data Captured Before You Even Click</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Platform First-Party Telemetry</strong></td>
      <td>Linktree Analytics, Beacons Insights, Stan Store funnel tracking</td>
      <td>IP-derived city/region, device OS, social referrer app, timestamp, and per-button click heatmaps.</td>
    </tr>
    <tr>
      <td><strong>Creator Retargeting Pixels</strong></td>
      <td>Meta Pixel (<code>connect.facebook.net</code>), TikTok Pixel, Snap Pixel</td>
      <td>Fires <code>PageView</code> / <code>ViewContent</code> so the creator can run paid retargeting ads chasing every profile visitor for 30–180 days.</td>
    </tr>
    <tr>
      <td><strong>Web &amp; Affiliate Attribution</strong></td>
      <td>GA4 (<code>gtag.js</code>), Amazon Associates, LTK, Impact redirects</td>
      <td>Sets persistent first- or third-party referral cookies and logs outbound merchant hops across multiple domains.</td>
    </tr>
  </tbody>
</table>

<p>Because the creator's Meta Pixel fires on the <em>bio hub itself</em> rather than just on an online checkout page, merely opening a creator's Linktree out of curiosity drops you straight into a <em>Bio Page Visitors</em> custom retargeting audience—which explains why you suddenly see their course or merchandise ads across Instagram Stories ten minutes later.</p>

<h2>Stage 3: Decoding the Outbound URL Query Soup</h2>
<p>Once you tap an actual button inside Linktree or Beacons, the hub often routes through an internal redirect endpoint (logging the outbound tap) before landing on a URL packed with query parameters. Here is what each piece of that bloated link actually exposes:</p>

<pre><code>https://shop.example.com/product?utm_source=linktree&amp;utm_medium=social&amp;utm_campaign=spring_drop&amp;fbclid=IwZXh0bgNhZW0CMTAAAR3x9K...&amp;ref=creator_handle</code></pre>

<ul>
  <li><strong><code>utm_source</code> / <code>utm_medium</code> / <code>utm_campaign</code> / <code>utm_content</code>:</strong> Standard marketing attribution tags confirming you came from a specific creator's bio link and campaign button.</li>
  <li><strong><code>fbclid</code> / <code>ttclid</code> / <code>gclid</code> / <code>si=</code>:</strong> Platform-specific click or share identifiers (YouTube uses <code>?si=</code> on share links; Meta uses <code>fbclid</code>; TikTok uses <code>ttclid</code>). See our <a href="/social/youtube-ad-tracking-brand-accounts-sponsor-privacy-isolation">YouTube ?si= tracking &amp; Brand Account guide</a> to understand how share tokens build social graphs even when you stay logged out.</li>
  <li><strong><code>ref=</code> / <code>aff_id=</code> / <code>tag=</code>:</strong> Affiliate commission tags tying your browser cart to the creator's payout ID—which can persist for 24 hours to 30 days depending on the merchant's cookie window.</li>
</ul>

<div class="callout"><strong>Note on YouTube Bio Links:</strong> When tapping a creator's link from a YouTube channel description or pinned comment on Android/iOS, YouTube uses Chrome Custom Tabs or Safari View Controller more often than a custom keylogging WebView, yet YouTube still wraps external clicks through a <code>youtube.com/redirect?event=video_description...</code> bounce URL to log outbound clickthroughs before the target page loads.</div>

<h2>Step 4: Reader Defenses—Breaking Bio-Link Attribution Cleanly</h2>
<p>You do not have to avoid creator recommendations or articles to stop this surveillance chain. Adopting a three-part reader habit neutralizes in-app WebViews, retargeting pixels, and click IDs in seconds:</p>
<ol>
  <li><strong>Escape the In-App Browser Immediately:</strong> Whenever Instagram or TikTok opens a bio link internally, do <em>not</em> browse or enter your email inside that window. Tap the three-dot menu (<strong>...</strong>) or Compass/Safari/Share icon in the corner and tap <strong>Open in external browser</strong> (or <strong>Open in Brave / Firefox / Chrome</strong>). Better yet, read the target domain off the bio card and type it cleanly into your real browser.</li>
  <li><strong>Enable Automatic URL Query Stripping in Your Browser:</strong>
    <ul>
      <li><strong>Brave Browser (Desktop, Android, iOS):</strong> Automatically strips <code>fbclid</code>, <code>ttclid</code>, <code>gclid</code>, <code>mc_cid</code>, and <code>si=</code> parameters out of the box—and right-clicking or long-pressing offers <strong>Copy Clean Link</strong> to scrub <code>utm_*</code> tags before sharing.</li>
      <li><strong>Firefox (Desktop &amp; Android):</strong> Set <strong>Enhanced Tracking Protection</strong> to <strong>Strict</strong> inside <strong>Settings &gt; Privacy &amp; Security</strong> (which strips known cross-site tracking parameters automatically), or install the open-source <strong>ClearURLs</strong> extension on desktop/Android Firefox.</li>
      <li><strong>Hardened Desktop Browsers:</strong> Review our <a href="/apps/best-hardened-desktop-browsers-librewolf-mullvad-helium-firefox-forks">hardened privacy browser comparison</a> and <a href="/apps/best-privacy-browsers-android-fingerprint-protection">Android anti-fingerprinting browser guide</a> to stop Pixel scripts from loading at the network layer.</li>
    </ul>
  </li>
  <li><strong>Block Retargeting Pixels at the DNS Level:</strong> Using encrypted DNS filtering such as <strong>NextDNS</strong>, <strong>Control D</strong>, or <strong>AdGuard DNS</strong> (or self-hosted AdGuard Home) blocks <code>connect.facebook.net</code>, <code>analytics.tiktok.com</code>, and <code>google-analytics.com</code> system-wide—even inside stubborn mobile WebViews that ignore browser extensions.</li>
  <li><strong>Use Email Aliases If Grabbing a Free Creator PDF:</strong> Many Stan Store or Beacons links gate a free guide behind an email box that immediately feeds Meta's server-side Conversions API (CAPI) via SHA-256 email matching. Generate a unique disposable alias via SimpleLogin, addy.io, or Proton Pass instead of handing over your primary Gmail.</li>
</ol>

<h2>Step 5: For Creators—Building a Zero-Tracking Bio Page</h2>
<p>If you publish content yourself and want readers to trust your recommendations without forcing them through retargeting Pixels, skip tracking-heavy bio SaaS tiers entirely:</p>
<ul>
  <li><strong>Self-Host a Static <code>/links</code> Page:</strong> A single static HTML or Markdown page on your own domain hosted on Cloudflare Pages, Netlify, or GitHub Pages loads in under 50 milliseconds, costs zero dollars per month, and drops zero third-party cookies.</li>
  <li><strong>Disclose Affiliate Links Transparently Without Pixel Bloat:</strong> If you earn affiliate commissions, link cleanly with clear disclosure text rather than embedding Meta/TikTok Pixels that stalk readers across the web for months.</li>
  <li><strong>Disable Unnecessary Linktree Analytics &amp; Cookie Banners:</strong> If you must stay on Linktree or Beacons, remove any pasted Meta Pixel, TikTok Pixel, and GA4 IDs inside <strong>Settings &gt; Analytics Integrations</strong> and keep outbound URLs clean of personal tracking tags.</li>
</ul>

<h2>Inspecting What a Link-in-Bio Page Loads Using Browser DevTools</h2>
<p>If you run a newsletter, YouTube channel, photography portfolio, or small software shop—or simply want to verify whether a creator hub tracks visitors aggressively—you can audit any <code>linktr.ee</code>, <code>beacons.ai</code>, or custom bio URL in thirty seconds on a desktop browser before recommending or visiting it routinely:</p>
<ul>
  <li><strong>Check Third-Party Pixels via Network Inspector:</strong> Open a private browser window, press <code>Ctrl + Shift + I</code> (or <code>Cmd + Option + I</code> on Mac), switch to the <strong>Network</strong> tab, enable <em>Disable cache</em>, and paste the bio URL. Look for outbound <code>POST</code> or <code>GET</code> beacons hitting <code>facebook.com/tr</code>, <code>analytics.tiktok.com</code>, <code>google-analytics.com/g/collect</code>, or <code>pixel.spotify.com</code> immediately upon page load.</li>
  <li><strong>Spot Cross-App Click IDs Immediately:</strong> Watch the address bar after opening any link shared from Instagram Reels or TikTok; long strings such as <code>?fbclid=IwAR...</code>, <code>?ttclid=...</code>, or <code>?si=...</code> tie your anonymous web session back to the exact logged-in social profile that clicked the bio link. Stripping query parameters cleanly using Brave Shields, Firefox Enhanced Tracking Protection (Strict), or clean browser container profiles breaks attribution linkage instantly.</li>
</ul>

<h2>Clean Alternatives for Creators &amp; Practical Habits for Readers</h2>
<p>Creators do not need third-party SaaS bio aggregators bloated with retargeting pixels just to list five social handles and a contact email:</p>
<ul>
  <li><strong>Host a Lightweight Static Bio Page on Your Own Domain:</strong> A 5 KB static HTML page hosted free on Cloudflare Pages or GitHub Pages loads faster over congested mobile networks, avoids <code>linktr.ee</code> interstitial tracking scripts, builds genuine SEO domain authority under your own name, and puts zero third-party ad cookies on visitors' phones.</li>
  <li><strong>Configure Clean Query-Free Canonical Links:</strong> When pasting podcast, YouTube, or Amazon book links onto your bio hub, strip tracking suffixes like <code>?si=</code>, <code>utm_source=</code>, and referral wrappers manually, aligning cleanly with our <a href="/social/youtube-ad-tracking-brand-accounts-sponsor-privacy-isolation">YouTube tracking URL sanitization guide</a> and standard TikTok URL parameter cleanup habits.</li>
  <li><strong>Avoid Blind Double-Hop Link Shorteners:</strong> Chaining custom <code>bit.ly</code> or agency redirect shorteners inside an Instagram or TikTok bio forces readers through an extra HTTP 302 hop—exposing IP headers, User-Agent strings, and referrers to an additional third-party analytics dashboard before reaching your destination site.</li>
  <li><strong>Reader Golden Rule — Always Tap Open in Browser:</strong> Whenever an Instagram Story, X thread, or TikTok bio loads inside the platform's embedded WebView, tap the three-dot menu and select <strong>Open in external browser</strong> (or Firefox Focus / Brave) before signing into stores, entering emails, or purchasing downloads—leaving host JavaScript bridges and shared cookie jars cleanly behind. Running a quick DNS blocker plus desktop browser container separation ensures outbound bio visits stay fast and private without breaking creator checkout flows or newsletter downloads. Remember also that link-in-bio analytics still count total raw clicks cleanly even when query tokens are stripped, so privacy-conscious readers never penalize honest creators—only third-party cross-site retargeting brokers lose hidden user stitching. Bookmark trusted creator homepages directly after visiting them once so future visits bypass social app referrals completely, block persistent affiliate cookies across shopping tabs, and keep your daily reading habits private. Turning off personalized ads inside social app settings alongside default external browser opening creates a reliable barrier against quiet cross-platform tracking.</li>
</ul>""",
    },
]


def main():
    svg_errs = check_svg_limits(POSTS)
    meta_errs = check_meta_and_word_counts(POSTS)
    if svg_errs or meta_errs:
        sys.exit(1)
    save_batch(POSTS, PLANNED_ROUTES)


if __name__ == "__main__":
    main()
