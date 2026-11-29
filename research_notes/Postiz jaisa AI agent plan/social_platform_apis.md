# Social Platform Publishing APIs for a Third-Party Scheduler (state as of late Nov 2026)

Research note: researched 2026-11-29. Direct page fetches to developers.facebook.com and developers.google.com were blocked by the session's network allowlist, so official-doc figures below come from search-engine extracts of those official pages (URLs cited are the official pages), not from a full read. Where only third-party blogs support a figure, that is said explicitly. Anything older than 2025 is flagged "(possibly outdated)".

## Meta: Facebook Pages and Instagram publishing (permissions, App Review, Business Verification, limits, personal accounts)

### Takeaway
Instagram publishing works only for Professional (Business/Creator) accounts, never personal accounts; the newer "Instagram API with Instagram Login" no longer needs a linked Facebook Page. For a SaaS where customers connect their own accounts, you need Advanced Access to the publishing permissions (via Meta App Review), and Advanced Access requires completed Meta Business Verification first, which an Indian sole proprietor can do with GST/Udyam/Shop & Establishment documents. Publishing cap is 100 API posts per IG account per rolling 24h per the current guide (some reference pages still say 50).

### Cited Findings
- Instagram API users "must have an Instagram professional account" (Business or Creator); personal accounts are not supported — [Meta: Instagram Platform overview](https://developers.facebook.com/documentation/instagram-platform/overview)
- The Insights docs state the API cannot be used to get data for media owned by personal Instagram accounts — [Meta: Instagram Platform insights](https://developers.facebook.com/documentation/instagram-platform/insights)
- Instagram Login configuration: Facebook Page listed as "Not required"; Facebook Login configuration: Page "Required" — [Meta: Instagram Platform overview](https://developers.facebook.com/documentation/instagram-platform/overview); [Business Login for Instagram](https://developers.facebook.com/documentation/instagram-platform/instagram-api-with-instagram-login/business-login)
- With Instagram Login, publishing needs `instagram_business_content_publish` ("create organic feed photo and video posts on behalf of a business user") — [Meta: Permissions reference](https://developers.facebook.com/docs/permissions); [Instagram API with Instagram Login](https://developers.facebook.com/docs/instagram-platform/instagram-api-with-instagram-login/)
- (Facebook Login path uses `instagram_content_publish` plus Page permissions — the permission name is standard Meta naming but I could not read the official page in full; treat as needing confirmation in [Meta Permissions reference](https://developers.facebook.com/docs/permissions).)
- Publishing cap: Content Publishing guide says 100 API-published posts per IG account in a 24-hour moving window; carousels count as one post; enforced on `POST /<IG_ID>/media_publish` — [Meta: Content Publishing](https://developers.facebook.com/docs/instagram-platform/content-publishing/)
- Conflict: the `media_publish` reference and `content_publishing_limit` reference still state 50 posts / quota_total 50, quota_duration 86400s — [IG User Media Publish](https://developers.facebook.com/documentation/instagram-platform/instagram-graph-api/reference/ig-user/media_publish.md); [IG User Content Publishing Limit](https://developers.facebook.com/documentation/instagram-platform/instagram-graph-api/reference/ig-user/content_publishing_limit). Query `GET /<IG_USER_ID>/content_publishing_limit` and read `config.quota_total` at runtime rather than hard-coding — same sources.
- Facebook Pages: publishing to a customer's Page requires `pages_manage_posts` with Advanced Access, which requires App Review and Business Verification (third-party consultants, not Meta docs) — [singhamandeep.com: Facebook Page API Permissions App Review 2026](https://singhamandeep.com/facebook-page-api-permissions-app-review/); [bundle.social: Facebook API permissions](https://bundle.social/blog/facebook-api-permissions)
- Business Verification has been a prerequisite for Advanced Access since 1 Feb 2023 (third-party; requirement date is pre-2025 but cited as still applying in 2026 guides) — [postgate.studio: Meta Advanced Access explained](https://postgate.studio/blog/meta-advanced-access); [singhamandeep.com: What is Meta Advanced Access](https://singhamandeep.com/what-is-meta-advanced-access/)
- Business Verification runs separately from App Review (in Business Manager) and is a common "hidden blocker" — teams pass App Review and then wait again — [bundle.social](https://bundle.social/blog/facebook-api-permissions); [postgate.studio](https://postgate.studio/blog/meta-advanced-access)
- App Review timelines conflict: 2–7 business days (consultant guide) vs. "now 20 days" in 2026 — [singhamandeep.com](https://singhamandeep.com/facebook-page-api-permissions-app-review/); [bundle.social: Meta App Review now takes 20 days](https://bundle.social/blog/meta-app-review-20-days); [tryadeli.com: How long does Meta App Review take](https://www.tryadeli.com/blog/meta-app-review-time). A vendor selling Postiz approval setup cites 10–20 days (anecdotal) — [singhamandeep.com: Postiz app approval](https://singhamandeep.com/postiz-app-approval/)
- Single unverified claim: Meta retired "Tech Provider Access Verification" as a separate step on 9 Oct 2026; Business Verification and App Review still apply — reported via search summary of [singhamandeep.com / postgate.studio Meta Advanced Access posts](https://postgate.studio/blog/meta-advanced-access) (could not corroborate with Meta docs)
- India Business Verification documents reported as accepted: GST registration certificate, Udyam/MSME certificate, Shop & Establishment licence, Certificate of Incorporation, business PAN; proprietorships OK (e.g., GST in individual's name); Udyam registration is free online; legal name/address must match exactly across document, Meta portfolio and website (all third-party guides, not Meta) — [emovur.com: Meta Business Verification documents India](https://emovur.com/blog/whatsapp-business-api/meta-business-verification-documents); [getclickmedia.com: Meta Business Verification in India 2026](https://getclickmedia.com/blog/meta-business-verification); [richautomate.in: Meta Business Verification India 2026](https://richautomate.in/blog/meta-business-verification-whatsapp-api-india-2026)
- Verification approval reportedly takes 1–7 business days; document-age rules vary by guide (≤12 months; utility bills/bank statements <6 months) — [getclickmedia.com](https://getclickmedia.com/blog/meta-business-verification); [zaptilo.ai](https://zaptilo.ai/verify-business-on-meta-for-whatsapp)
- Postiz's own README: self-hosting means creating your own developer apps and passing each platform's approval; Meta, YouTube and TikTok approvals "can take weeks" — [GitHub: gitroomhq/postiz-app](https://github.com/gitroomhq/postiz-app)

### Inferences
- For an India-based solo founder, the critical path for Meta is: get a GST or Udyam registration → own-domain website with matching legal name → Meta Business Verification → App Review screencasts per permission (Pages + IG + Threads). Budget 3–6 weeks elapsed, with risk of rejections and resubmissions.
- Use "Instagram API with Instagram Login" for IG-only customers (no Page needed), and Facebook Login for customers who also want Facebook Page posting; Meta's "unified login" guidance suggests supporting both.
- Customers with personal IG accounts must switch to Creator/Business (free in-app); build this into onboarding.
- Design the scheduler to read the live `content_publishing_limit` quota per account because the 50 vs 100 discrepancy shows the number can change.

### Gaps
- Could not read Meta's official App Review / Business Verification pages directly (host blocked), so the exact current list of permissions for Facebook Page publishing (`pages_manage_posts`, `pages_read_engagement`, `pages_show_list`) is from third-party sources.
- No official Facebook Page posting rate limit (posts/day per Page) found; Meta uses app/Page-level "Business Use Case" rate limits that I could not verify.
- Whether Meta still requires a separate "Tech Provider" step in late 2026 is unconfirmed (single blog).

## Meta: Threads API

### Takeaway
Threads publishing is free, uses `threads_content_publish`, and needs Meta App Review for any account outside your own developer team; the cap is 250 published posts per profile per rolling 24h (plus 1,000 replies).

### Cited Findings
- 250 API-published posts per profile per rolling 24h; a 20-item carousel counts as one post; unpublished containers expire after 24h (third-party, citing Meta docs) — [upload-post.com: Threads API guide 2026](https://www.upload-post.com/threads-api/); [social-api.ai: Threads API publishing guide](https://social-api.ai/blog/threads-api-publishing-posts-developer-guide); [withsynapse.app: Threads API posting limit per day 2026](https://withsynapse.app/blog/threads-api-posting-limit-per-day)
- Other per-profile limits: 1,000 replies, 100 deletions, 500 location searches per 24h; call budget 4,800 × profile impressions per 24h (impressions floored at 10) — [socialcrawl.dev: Threads API 2026](https://www.socialcrawl.dev/blog/threads-api); [blotato.com: Threads API pricing](https://www.blotato.com/blog/threads-api-pricing)
- Every `threads_*` permission requires App Review before it works on accounts outside your developer org; estimates 2–6 weeks for core scopes plus 1–2 weeks for business verification — [ampost.io: Threads API 2026 guide](https://ampost.io/blog/threads-api); [futuretweets.com: Threads API scheduling tutorial 2026](https://futuretweets.com/threads-api-scheduling-tutorial-2026/)
- Query `threads_publishing_limit` before queuing more posts after a quota error — [social-api.ai](https://social-api.ai/blog/threads-api-publishing-posts-developer-guide)

### Inferences
- Threads can be bundled into the same Meta App Review submission cycle as Facebook/Instagram, so marginal effort is low once Meta Business Verification is done.

### Gaps
- Could not read Meta's official Threads docs directly; all limits above are from third-party guides citing Meta.

## YouTube Data API v3 (upload quota, audits, OAuth verification, CASA, unverified-app limits)

### Takeaway
YouTube became much easier in 2025–2026: uploads moved into their own quota bucket (default 100 `videos.insert` calls/day, separate from the 10,000-unit pool) on 1 June 2026, and on 2 Nov 2026 Google reversed the 2020 rule that forced uploads from unaudited projects to private. A compliance audit is now needed only for more quota. `youtube.upload` is a "sensitive" (not "restricted") OAuth scope, so Google OAuth verification (~3–5 business days) is needed but normally no paid CASA security assessment.

### Cited Findings
- 1 June 2026: API began moving to granular quota; `videos.insert` and `search.list` are charged to their own quota buckets, everything else to the existing bucket; intended to simplify quota increases — [Google: YouTube Data API Revision History](https://developers.google.com/youtube/data/revision_history)
- `videos.insert` reference: 100 calls per day default, cost 1 unit in the "Video Uploads" quota bucket; Quota Calculator gives 100/day default for `videos.insert` and `search.list` — [Google: Videos: insert](https://developers.google.com/youtube/v3/docs/videos/insert); [Google: Quota Calculator](https://developers.google.com/youtube/data/determine_quota_cost)
- Default quota for other methods: 10,000 units/day per project — [Google: Quota and Compliance Audits](https://developers.google.com/youtube/data/guides/quota_and_compliance_audits); [Google: YouTube Data API Overview](https://developers.google.com/youtube/data/getting-started)
- Historical: `videos.insert` cost ~1,600 units (≈6 uploads/day on a new project); one 2026 guide says Google cut it to ~100 units on 4 Dec 2025 before the June 2026 bucket change (single secondary source) — [bulkpublish.com: YouTube Data API upload guide 2026](https://www.bulkpublish.com/blog/youtube-data-api-upload-guide/); [dev.to: YouTube API quota in 2026](https://dev.to/pikacho/youtube-api-quota-in-2026-what-10000-units-buy-and-how-to-get-more-data-3j4e). Many tutorials still citing 1,600 units are outdated.
- 2 Nov 2026 revision: videos uploaded via `videos.insert` from unverified API projects are no longer restricted to private viewing mode, reversing the policy announced 28 July 2020 — [Google: Revision History](https://developers.google.com/youtube/data/revision_history)
- You do not need an audit to upload public or unlisted videos within the default quota; more quota requires an audit showing compliance with YouTube API Services Terms (via the Audit and Quota Extension Form); Google also runs periodic compliance audits — [Google: Quota and Compliance Audits](https://developers.google.com/youtube/data/guides/quota_and_compliance_audits); [YouTube API Services form](https://support.google.com/youtube/contact/yt_api_form?hl=en)
- Conflict: several 2026 third-party guides still say unaudited uploads are locked private — these predate/ignore the Nov 2026 change — [outstand.so: YouTube API pricing 2026](https://www.outstand.so/blog/youtube-api-pricing-quota); [clipember.com](https://clipember.com/guides/youtube-upload-comes-out-private)
- May 2026 ToS changes add policies on derived metrics/data storage for audited developers — [Google: YouTube API Services ToS revision history](https://developers.google.com/youtube/terms/revision-history)
- Sensitive-scope OAuth verification "typically takes 3–5 business days" — [Google: Sensitive scope verification](https://developers.google.com/identity/protocols/oauth2/production-readiness/sensitive-scope-verification)
- `youtube.upload` treated as sensitive, not restricted, so it avoids the costly CASA assessment (blog) — [getphyllo.com: YouTube OAuth scopes](https://www.getphyllo.com/post/youtube-oauth-scopes); scope list at [Google: OAuth 2.0 Scopes](https://developers.google.com/identity/protocols/oauth2/scopes)
- CASA (by an authorized lab, annual revalidation) applies to restricted scopes such as Gmail/Drive accessed server-side — [deepstrike.io: Google CASA 2026](https://deepstrike.io/blog/google-casa-security-assessment-2025)
- Counter-signal: a developer forum post reports being told CASA was required for an app requesting `youtube.readonly` + `youtube.upload` (cause unclear) — [Google Developer forums](https://discuss.google.dev/t/casa-assessment-required-but-instruction-email-not-received/266520)
- Reviewers reportedly reject over-broad scope combos (requesting `youtube`, `youtube.readonly`, `youtube.upload` together with `youtube.force-ssl`) — [singhamandeep.com: Google OAuth verification guide 2026](https://singhamandeep.com/google-oauth-verification-guide/)
- Unverified apps capped at 100 new users total once the "unverified app" screen is shown (secondary source) — [ssojet.com: Google OAuth consent screen verification](https://ssojet.com/blog/google-oauth-consent-screen-issues-verification-requirements)
- Cost: the Data API itself has no per-call fee (quota-based) — [outlierkit.com: YouTube API pricing 2026](https://outlierkit.com/resources/youtube-api-pricing/)

### Inferences
- MVP path: request only `youtube.upload` (plus minimal read scope if needed), complete OAuth brand + sensitive-scope verification (demo video, privacy policy on verified domain), and you can publish public videos for up to ~100 uploads/day across ALL your customers combined without an audit. A scheduler with many customers will hit 100/day quickly and must then pass the quota audit.
- The Nov 2026 reversal is very recent (4 weeks before this research); expect lots of stale advice online.

### Gaps
- Exact typical turnaround for the YouTube quota-extension audit in 2026 not found.
- Google's official unverified-app 100-user cap page was not directly confirmed.

## X (Twitter) API: pricing tiers and posting limits (2026)

### Takeaway
X moved to prepaid pay-per-use in February 2026; there is no general free tier. Creating a post costs $0.015, but a post containing a URL costs $0.20 — a big cost driver for a scheduler. Rate limit for posting is 100 posts/15 min per user and 10,000/24h per app, separate from billing.

### Cited Findings
- Official pricing: Post: Create $0.015/request; Post: Create (with URL) $0.200/request; Post: Create (summoned reply) $0.010/request — [X Docs: pay-per-usage pricing and credits](https://docs.x.com/x-api/getting-started/pricing); [X API changelog](https://docs.x.com/changelog)
- URL-post rate reportedly rose from $0.01 in April 2026 (third-party) — [opentweet.io: X API pricing 2026](https://opentweet.io/x-api-pricing); [socialync.io](https://www.socialync.io/blog/x-api-pricing-and-posting-2026)
- Delete post $0.010; read $0.005/post; own-data reads $0.001 on qualifying endpoints (third-party, citing X pricing page) — [upload-post.com: X API pricing 2026](https://www.upload-post.com/x-api-pricing/); [postproxy.dev: X API pricing 2026](https://postproxy.dev/blog/x-api-pricing-2026/)
- Pay-per-use launched February 2026; credits bought upfront in Developer Console; spend cap per billing cycle blocks requests once reached — [X Docs: pricing](https://docs.x.com/x-api/getting-started/pricing); [outstand.so: X API pricing](https://www.outstand.so/blog/x-api-pricing)
- New-account credits: one-time $20 on saving first eligible card + one-time match of first auto-recharge up to $50; credits expire 3 months after grant — [X Docs: pricing](https://docs.x.com/x-api/getting-started/pricing)
- Monthly cap of 3 million Post reads on pay-per-use; conflict: Enterprise page says 2 million — [X Docs: pricing](https://docs.x.com/x-api/getting-started/pricing); [X Docs: Enterprise pricing](https://docs.x.com/enterprise-api/getting-started/pricing)
- Rate limits: `POST /2/tweets` 10,000 per 24h per app and 100 per 15 min per user; rate limits are separate from billing — [X Docs: Rate limits](https://docs.x.com/x-api/fundamentals/rate-limits)
- Failed requests are not billed; only successful responses — [X Docs: pricing](https://docs.x.com/x-api/getting-started/pricing)
- Open question on whether media uploads are billed as Post: Create — [X Devcommunity thread](https://devcommunity.x.com/t/undocumented-postcreate-usage-for-media-uploads-please-clarify-pay-per-use-billing/274646)

### Inferences
- Example cost math (my calculation): 1,000 customers × 3 posts/day × 30 days = 90,000 posts/month → $1,350/month if plain text, $18,000/month if every post has a link. Pass X costs through to customers (credits/add-on pricing) or limit link posts.
- No approval/review gate beyond a developer account and payment card, so X is "instant but paid."

### Gaps
- Whether legacy Basic ($200/mo) / Pro ($5,000/mo) subscriptions still exist for new sign-ups in late 2026 was not confirmed by official sources found.
- Whether X requires any app review for multi-user OAuth 2.0 posting apps in 2026: no source found.

## LinkedIn: personal profiles vs company pages (Share on LinkedIn, Community Management API)

### Takeaway
Personal-profile posting is self-serve (add "Share on LinkedIn" product → `w_member_social`). Company-page posting needs the Community Management API, which LinkedIn restricts to registered legal organizations for commercial use, must be the only product on its app, and goes through Development tier → Standard tier with a screencast review. This is widely reported as the step people most often abandon.

### Cited Findings
- Posting to a personal profile uses the self-serve `w_member_social` permission obtained by adding Share on LinkedIn in the Developer Portal; new work should use Posts API (`POST /rest/posts`) rather than ugcPosts — [flaghand.com: LinkedIn API w_member_social](https://flaghand.com/docs/guides/linkedin-api-personal-profile); [zernio.com: LinkedIn posting API guide 2026](https://zernio.com/blog/linkedin-posting-api)
- Share on LinkedIn: 150 requests/member/day and 100,000/app/day, reset midnight UTC (third-party); LinkedIn does not publish standard limits — check Developer Portal Analytics tab — [outstand.so: LinkedIn API pricing 2026](https://www.outstand.so/blog/linkedin-api-pricing); [getphyllo.com: LinkedIn API 2026](https://www.getphyllo.com/post/how-much-does-the-linkedin-api-cost-iv)
- Community Management APIs "currently available only to registered legal organizations" and only for commercial use cases; must verify business email and an organization matching a company page — [LinkedIn (Microsoft Learn): Community Management App Review](https://learn.microsoft.com/en-us/linkedin/marketing/community-management-app-review?view=li-lms-2026-10)
- Community Management API must be the only product on the developer app (requests greyed out if app has Ads API or Share products) — [LinkedIn API Partner Support guide](https://learn.microsoft.com/en-us/linkedin/shared/linkedin-api-partner-support-guide)
- Development tier: limited call volume (500 requests/app and 100/member daily, reset midnight UTC); must finish integration/testing within 12 months — [LinkedIn: Community Management overview](https://learn.microsoft.com/en-us/linkedin/marketing/community-management/community-management-overview?view=li-lms-2026-10); [LinkedIn: Increasing Access](https://learn.microsoft.com/en-us/linkedin/marketing/increasing-access?view=li-lms-2025-11)
- Standard tier: separate access request form + screen recording demonstrating each use case (and test credentials) — [LinkedIn: Increasing Access](https://learn.microsoft.com/en-us/linkedin/marketing/increasing-access?view=li-lms-2025-11); [Community Management App Review](https://learn.microsoft.com/en-us/linkedin/marketing/community-management-app-review?view=li-lms-2026-10)
- Conflict on availability: migration guide says "available only to select developers"; June 2026 Increasing Access page says open to all approved developers — [Migration Guide](https://learn.microsoft.com/en-us/linkedin/marketing/community-management/community-management-api-migration-guide?view=li-lms-2026-09); [Increasing Access (2026-06)](https://learn.microsoft.com/en-us/linkedin/marketing/increasing-access?view=li-lms-2026-06)
- `w_organization_social` requires the member to hold ADMINISTRATOR, CONTENT_ADMIN or DIRECT_SPONSORED_CONTENT_POSTER role on the page (third-party) — [tryadeli.com: LinkedIn Community Management API](https://www.tryadeli.com/blog/linkedin-community-management-api); [upload-post.com: LinkedIn API guide 2026](https://www.upload-post.com/linkedin-api/)
- A rejected Standard tier request reportedly means creating a new app and a new Development tier request (third-party) — [tryadeli.com](https://www.tryadeli.com/blog/linkedin-community-management-api)
- LinkedIn approval called the step people most often abandon (Postiz community quote, via third-party) — search summary of [jocheojeda.com: What is Postiz (June 2026)](https://www.jocheojeda.com/2026/06/16/what-is-postiz-self-hosting-social-scheduling/)
- LinkedIn API itself has no per-call fee for these products (third-party) — [outstand.so: LinkedIn API pricing](https://www.outstand.so/blog/linkedin-api-pricing)

### Inferences
- An Indian individual without a registered entity can ship LinkedIn personal-profile posting immediately, but should register a company (Pvt Ltd/LLP or at least a proprietorship with GST; "legal organization" acceptance of proprietorships is unconfirmed) and a matching LinkedIn company page before applying for Community Management.
- Use two LinkedIn apps: one with Share on LinkedIn (+ Sign In with OpenID) for personal posting, a separate one dedicated to Community Management.

### Gaps
- Whether a sole proprietorship qualifies as a "registered legal organization" for LinkedIn: not found.
- Typical Standard tier approval time in 2026: no reliable source found.

## TikTok Content Posting API (audit, private-only posting for unaudited apps)

### Takeaway
Unaudited TikTok apps can only post SELF_ONLY (private) content, only to private accounts, for at most 5 users per 24h; you must pass TikTok's audit to publish publicly. Per-creator cap is typically ~15 posts/day shared across all apps.

### Cited Findings
- Unverified/unaudited clients: all content uploaded restricted to private viewing; audit against ToS lifts it; unaudited clients can allow up to 5 users to post in a 24h window — [TikTok for Developers: Get Started – Direct Post](https://developers.tiktok.com/docs/en/content-posting-api-get-started); [TikTok: Content Sharing Guidelines](https://developers.tiktok.com/docs/en/content-sharing-guidelines)
- Posting account must be private at time of posting, else error `unaudited_client_can_only_post_to_private_accounts`; 6th creator gets `reached_active_user_cap` (third-party) — [qpost.dev](https://qpost.dev/guides/tiktok-unaudited-client-private/); [postzen.dev: TikTok Content Posting API errors](https://www.postzen.dev/blog/tiktok-content-posting-api-errors)
- Per-creator daily cap "typically around 15 posts per day per creator account", shared across all API clients using Direct Post; exceeding returns `spam_risk_too_many_posts`; apps must stop and prompt retry when `creator_info` says creator cannot post — [TikTok: Content Sharing Guidelines](https://developers.tiktok.com/docs/en/content-sharing-guidelines); [TikTok: Direct Post reference](https://developers.tiktok.com/docs/en/content-posting-api-reference-direct-post); [TikTok: Query Creator Info](https://developers.tiktok.com/docs/en/content-posting-api-reference-query-creator-info)
- Rate limit: 20 requests/minute per user access_token (for the relevant endpoints) — [TikTok: Rate Limits](https://developers.tiktok.com/docs/en/tiktok-api-v2-rate-limit)
- Draft/Upload (inbox) flow has a separate "5 pending shares per 24h" limit — [TikTok: Upload](https://developers.tiktok.com/docs/en/content-posting-api-reference-upload-video)
- Apps must enforce `max_video_post_duration_sec` from creator_info — [TikTok: Query Creator Info](https://developers.tiktok.com/docs/en/content-posting-api-reference-query-creator-info)
- Owners must manually flip account/post privacy after unaudited posting; API cannot (third-party) — [outstand.so: TikTok API audit](https://www.outstand.so/blog/tiktok-content-posting-api); [blog.lots.social: TikTok Content Posting API access and audit 2026](https://blog.lots.social/tiktok-content-posting-api)
- TikTok Content Sharing Guidelines impose UX requirements (creator info display, privacy selection, etc.) checked during audit — [TikTok: Content Sharing Guidelines](https://developers.tiktok.com/docs/en/content-sharing-guidelines)

### Inferences
- The audit requires a working, guideline-compliant UI and demo; plan it as a post-launch milestone. Until passed, TikTok support is effectively a demo/private-draft feature.

### Gaps
- Official audit turnaround time and success-rate data: not found (third-party estimates only; one says app review 5–10 business days — [echotik.live](https://www.echotik.live/blog/tiktok-developer-api-2026/)).
- Content Sharing Guidelines page was ~117 days old at search time; "15/day" is described as "typically".

## Other platforms (brief): Pinterest, Reddit, Telegram, Discord, Bluesky, Mastodon, Google Business Profile

### Takeaway
Telegram, Discord, Bluesky and Mastodon are free with no app review — ideal MVP targets. Pinterest needs a Trial→Standard upgrade with a video demo. Google Business Profile needs an access application (quota is 0 until approved). Reddit is effectively closed to new third-party apps: new public Data API requests closed 31 Oct 2026 and remaining public access ends March 2027 (migrating to Devvit).

### Cited Findings
**Pinterest**
- Apps start on Trial; Trial Pins/boards visible only to creator (sandbox); Standard upgrade requires video recording of the app performing the API action and guideline compliance — [Pinterest Developers: Rate limits / access tiers](https://developers.pinterest.com/docs/reference/rate-limits/); [upload-post.com: Pinterest API guide 2026](https://www.upload-post.com/pinterest-api/)
- Trial: 1,000 requests/day total; Standard: 100 requests/second per user per app — [Pinterest Developers: Rate limits](https://developers.pinterest.com/docs/reference/rate-limits/)
- Pin creation (org_write): 300/day per app on Trial; 100/minute per user per app on Standard (vendor quoting official page; not directly confirmed) — [outstand.so: Pinterest API](https://www.outstand.so/blog/pinterest-api); [postzen.dev: Pinterest API 2026](https://www.postzen.dev/blog/pinterest-api)
- API free at both tiers; no published Standard review turnaround — [blotato.com: Pinterest API pricing 2026](https://www.blotato.com/blog/pinterest-api-pricing)

**Reddit**
- Commercial use requires prior permission; a contract is required to use Reddit data in a product — [Reddit Help: Developer Platform & Accessing Reddit Data](https://support.reddithelp.com/hc/en-us/articles/14945211791892-Developer-Platform-Accessing-Reddit-Data)
- Responsible Builder Policy (Nov 2025): explicit approval needed before any API access, commercial use needs written approval — [Reddit Help: Responsible Builder Policy](https://support.reddithelp.com/hc/en-us/articles/42728983564564-Responsible-Builder-Policy); [Reddit Data API Wiki](https://support.reddithelp.com/hc/en-us/articles/16160319875092-Reddit-Data-API-Wiki)
- 31 Oct 2026 cutoff for new public API access requests; removal begins 12 Jan 2027 — [Reddit Help: Changelog Oct 8, 2026](https://support.reddithelp.com/hc/en-us/articles/54353370049684-Changelog-October-8-2026)
- Public Data API apps/bots moving to Devvit; access changes from Jan 2027, remaining public access ends March 2027 — [Reddit Help: Changelog Nov 10, 2026](https://support.reddithelp.com/hc/en-us/articles/55472297340308-Changelog-November-10-2026)
- Commercial price commonly quoted as $0.24 per 1,000 calls — this traces to 2023 (possibly outdated) third-party reporting — [prowlo.com: Reddit API pricing 2026](https://prowlo.com/blog/reddit-api-pricing); [redditapis.com](https://www.redditapis.com/answers/reddit-api-commercial-tier-cost)

**Telegram Bot API**
- Limits: ~30 messages/second broadcast; max 20 messages/minute in a single group; exceeding gives 429; spread large sends over 8–12h — [Telegram Bots FAQ](https://core.telegram.org/bots/faq)
- Paid broadcasts up to 1,000 msg/s at 0.1 Stars per message above the free 30/s; eligibility conflict: FAQ says ≥100,000 Stars balance and ≥100,000 MAU, Bot API page says 10,000 Stars — [Telegram Bots FAQ](https://core.telegram.org/bots/faq); [Telegram Bot API](https://core.telegram.org/bots/api)

**Discord**
- Free; bots limited to 50 requests/second globally plus per-route limits; read rate-limit headers rather than hard-coding — [Discord Docs: Rate limits](https://docs.discord.com/developers/topics/rate-limits)
- Webhook limit unofficial and conflicting: "30 requests/minute per channel" (forum) vs "5 requests per 2 seconds per webhook" (Hookdeck) — [Roblox DevForum (possibly outdated)](https://devforum.roblox.com/t/discord-webhook-limits/1436356); [Hookdeck: Discord webhooks guide](https://hookdeck.com/webhooks/platforms/guide-to-discord-webhooks-features-and-best-practices.md)
- Announcement-channel "publish" (crosspost) reported as rate-limited (user reports, likely pre-2025, possibly outdated) — [Discord support community thread](https://support.discord.com/hc/nl/community/posts/360049087332-New-Announcements-Feature-and-Bot-Usage)

**Bluesky (AT Protocol)**
- Free; write budget per account: 5,000 points/hour and 35,000/day; createRecord = 3 points (~1,666 records/hour); createSession 30 per 5 min and 300/day; 3,000 requests per 5 min per IP (third-party summaries of Bluesky's rate-limit page) — [getskyscraper.com: Bluesky rate limits](https://getskyscraper.com/blog/bluesky-rate-limits-api-guide); [adaptlypost.com: Bluesky API rate limit](https://adaptlypost.com/blog/bluesky-api-rate-limit); [blotato.com: Bluesky API pricing 2026](https://www.blotato.com/blog/bluesky-api-pricing)
- OAuth supported (alongside app passwords) — [bundle.social: Bluesky AT Protocol API](https://bundle.social/blog/bluesky-at-protocol-api)

**Mastodon**
- Free; per-account limit 300 calls per 5 minutes across endpoints; media upload 30 per 30 minutes; delete/unreblog 30 per 30 minutes; limits exposed in X-RateLimit headers; instance admins can change them. Doc page ~4 years old (possibly outdated) — [Mastodon docs: Rate limits](https://docs.joinmastodon.org/api/rate-limits/)
- Native scheduled statuses supported — [Mastodon docs: ScheduledStatus](https://docs.joinmastodon.org/entities/ScheduledStatus/)

**Google Business Profile (GBP)**
- Access via GBP API contact form ("Application for Basic API Access") with Cloud project number; don't request quota increase while quota is 0 — [Google: GBP API prerequisites](https://developers.google.com/my-business/content/prereqs); [upload-post.com: GBP API guide 2026](https://www.upload-post.com/google-business-profile-api/)
- Approval reportedly needs a profile verified 60+ days with a website (third-party) — [serpsurfers.com](https://serpsurfers.com/blog/google-business-profile-api/); [breakreach.com](https://www.breakreach.com/developers/google-business-profile-api)
- Review within ~14 days (one guide) vs several days to few weeks (another) — [lilachbullock.com](https://www.lilachbullock.com/google-business-profile-api/); [slashpost.ai](https://slashpost.ai/blogs/google-business-profile/google-business-profile-api-documentation-2026)
- After approval, quota reportedly rises from 0 to 300 requests/minute; API free — [serpsurfers.com](https://serpsurfers.com/blog/google-business-profile-api/); [outstand.so: Google My Business API 2026](https://www.outstand.so/blog/google-my-business-api)
- Posting via legacy v4 `accounts.locations.localPosts.create`; conflict — one article says localPosts integrations stopped working — [breakreach.com](https://www.breakreach.com/developers/google-business-profile-api); [slashpost.ai](https://slashpost.ai/blogs/google-business-profile/google-business-profile-api-documentation-2026)

### Inferences
- Drop Reddit from the roadmap (or treat it as "manual/notification only") — a new app in Dec 2026 cannot get public Data API access.
- Telegram/Discord/Bluesky/Mastodon can all be built and shipped in days with zero external approvals.
- Telegram: in practice the customer creates/adds a bot (via @BotFather) as an admin of their channel so it can post; this is standard Bot API behaviour but was not separately verified in this research.

### Gaps
- Official Discord webhook-specific limits not documented.
- GBP localPosts status in late 2026 unresolved.
- Whether Reddit Devvit apps can serve a third-party scheduling use case: not researched.

## WhatsApp Business Platform (Cloud API): use in a scheduler, India pricing (INR), verification

### Takeaway
WhatsApp is not a "posting" channel: a scheduler can only send pre-approved template messages (marketing/utility) to opted-in contacts, billed per delivered message. India marketing ≈ ₹0.86/message (+18% GST) and utility/authentication ≈ ₹0.115 (third-party figures; Meta's official INR rate card confirms a 1 Jan 2026 India marketing increase). From 1 Oct 2026 Meta also charges service messages and utility messages inside the 24h window. Since 15 Jan 2026 general-purpose AI chatbots are banned on the Business Platform (business-specific bots allowed) — relevant to an "AI agent" product.

### Cited Findings
- Meta pricing page lists India marketing rate "Higher" effective 1 Jan 2026 and India authentication-international change effective 1 Apr 2026; INR rate cards available as CSV/PDF — [Meta: Pricing on the WhatsApp Business Platform](https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing); [Meta: Authentication-international rates](https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing/authentication-international-rates/)
- India marketing ₹0.8631 per delivered message (up ~10% from ₹0.7846 on 1 Jan 2026) — third-party — [whautomate.com: WhatsApp API pricing India 2026](https://whautomate.com/whatsapp-business-api-pricing-india); [quickwa.com](https://quickwa.com/blog/whatsapp-business-api-pricing-india)
- India utility and authentication ₹0.115; authentication-international ₹2.4971 (third-party says this applies to businesses registered outside India messaging Indian numbers; a search summary of Meta's page phrased it differently — check Meta's page) — [dev.to: WhatsApp API pricing India 2026](https://dev.to/abhishek_rajpurohit/whatsapp-business-api-pricing-in-india-2026-per-message-rates-gst-and-real-cost-math-1e3a); [Meta: Authentication-international rates](https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing/authentication-international-rates/)
- 18% GST on top → ~₹1.02 per marketing message; Indian BSP markups bring marketing to ~₹1.09 pre-GST — [eastkode.in](https://eastkode.in/insights/whatsapp-business-api-pricing-india); [dev.to](https://dev.to/abhishek_rajpurohit/whatsapp-business-api-pricing-in-india-2026-per-message-rates-gst-and-real-cost-math-1e3a)
- From 1 Oct 2026, utility messages sent within an open 24h customer service window and service messages are charged per message (free since 1 July 2025) — [Meta: Upcoming pricing updates for service and utility messages](https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing/non-template-messages)
- Conflicting third-party claim: 1,000 free service messages/month per number from 1 Oct 2026 vs. "no free monthly allowance" — [dev.to (xreach51)](https://dev.to/xreach51/whatsapp-business-api-pricing-in-india-2026-every-layer-of-the-bill-12i7); contradicted by [respond.io](https://respond.io/blog/whatsapp-general-purpose-chatbots-ban)
- Max-price (bid cap) beta for marketing templates; Meta recommends 1.2× rate-card multiplier for India — [Meta: Set a max price for marketing messages (BETA)](https://developers.facebook.com/documentation/business-messaging/whatsapp/marketing-messages/pricing/)
- 15 Jan 2026 WhatsApp Business Solution Terms ban general-purpose AI chatbots (ChatGPT, Copilot left WhatsApp); support/sales/notification bots still allowed — [respond.io: WhatsApp 2026 AI policy](https://respond.io/blog/whatsapp-general-purpose-chatbots-ban); [Gulf News](https://gulfnews.com/technology/no-more-chatgpt-and-perplexity-on-whatsapp-meta-bans-major-ai-chatbots-from-2026-1.500316016)
- India Business Verification documents (GST/Udyam/Shop & Establishment/CoI/PAN) as in Meta section — [richautomate.in](https://richautomate.in/blog/meta-business-verification-whatsapp-api-india-2026); [getclickmedia.com: WhatsApp Business account verification India 2026](https://getclickmedia.com/blog/whatsapp-business-account-verification)

### Inferences
- In a scheduler, WhatsApp fits as "scheduled broadcast of approved marketing templates to customer's opted-in contact list", with cost passed through (customer brings own WABA or you act as Tech Provider/BSP). It is a messaging-billing business, not a free posting integration.
- 10,000 marketing messages/month in India ≈ ₹8,631 + GST ≈ ₹10,185 (my calculation from cited rates).
- An AI agent that is only a general-purpose assistant on WhatsApp would breach the 2026 terms; a business-scoped assistant is fine.

### Gaps
- Meta's official INR per-message amounts were not directly readable (rate cards are CSV/PDF behind blocked host); India figures are third-party.
- India-specific marketing-message frequency caps / per-user limits: no sources found.
- Whether WhatsApp Channels have any publishing API: not found.

## India-specific issues

### Takeaway
TikTok is banned in India (since 2020), so Indian end-users can't use a TikTok integration; an India-based SaaS could only offer it to overseas customers and even developer/business API access from India is unclear. Meta Business Verification is achievable for Indian proprietors via GST/Udyam. WhatsApp pricing in India has its own (rising) rate card and 18% GST applies.

### Cited Findings
- India has a nationwide TikTok ban — [Wikipedia: Censorship of TikTok](https://en.wikipedia.org/wiki/Censorship_of_TikTok); ban since 2020, no TikTok data in India — [datashake.com: TikTok data coverage 2026](https://www.datashake.com/blog/tiktok-data-coverage-in-2026-what-social-intelligence-teams-need-to-know)
- A developer's PR note says TikTok's business API refuses Indian IP addresses and limits connections to overseas business accounts (unverified, single source) — [GitHub PR: travelxp/peakhour-b2c #867](https://github.com/travelxp/peakhour-b2c/pull/867)
- India Meta verification documents and name-matching pitfalls — [emovur.com](https://emovur.com/blog/whatsapp-business-api/meta-business-verification-documents); [getclickmedia.com](https://getclickmedia.com/blog/meta-business-verification)
- WhatsApp India rates and 18% GST — [Meta pricing page](https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing); [dev.to](https://dev.to/abhishek_rajpurohit/whatsapp-business-api-pricing-in-india-2026-per-message-rates-gst-and-real-cost-math-1e3a)

### Inferences
- Exclude TikTok from an India-first MVP; add only if targeting overseas customers, and test whether TikTok developer registration/audit is possible with an Indian entity (may need servers/IPs outside India).
- X pay-per-use is billed in USD credits; an Indian card/forex and GST-on-imported-services implications apply (not researched).
- Getting a GST registration or free Udyam certificate early unblocks Meta (FB/IG/Threads/WhatsApp) verification and helps for LinkedIn's legal-entity requirement.

### Gaps
- No official TikTok statement on whether India-based developers can register apps or pass audit.
- Tax treatment (GST reverse charge) of paying X/Meta from India not researched.

## Easiest vs hardest platforms for an MVP (with summary table)

### Takeaway
Easiest (days, free, no review): Telegram, Discord, Bluesky, Mastodon, LinkedIn personal profiles; X is instant but paid per post; YouTube is now relatively easy (OAuth sensitive-scope verification, public uploads without audit, ~100 uploads/day default). Medium (weeks, paperwork): Meta (FB Pages/IG/Threads), Pinterest, Google Business Profile. Hardest: LinkedIn company pages, TikTok (audit + India ban), Reddit (closed to new apps), WhatsApp (cost + policy, not true "posting").

### Cited Findings
- Postiz self-hosting reviewer: X, LinkedIn, Instagram, Facebook connected first try; TikTok and YouTube needed extra steps (blog; reviewer likely used dev-mode/own accounts) — search summary of [jocheojeda.com (June 2026)](https://www.jocheojeda.com/2026/06/16/what-is-postiz-self-hosting-social-scheduling/); [noobclaw.com: Postiz self-hosted real cost 2026](https://noobclaw.com/blog/postiz-self-hosted-real-cost-2026/)
- Postiz README: Meta, YouTube, TikTok approvals can take weeks — [GitHub: gitroomhq/postiz-app](https://github.com/gitroomhq/postiz-app)
- (All per-platform figures in the table are cited in the sections above; links repeated in table.)

### Inferences

Platform summary table (all figures cited; "3P" = third-party source):

| Platform | Account types for customers | Key permission / product | Review / verification needed | Cost | Publishing limits | Typical timeline / difficulty |
|---|---|---|---|---|---|---|
| Facebook Pages | Pages the user admins | `pages_manage_posts` (Advanced Access) | Meta App Review + Business Verification ([3P](https://singhamandeep.com/facebook-page-api-permissions-app-review/)) | Free | Not found (BUC rate limits) | 2–7 business days to ~20 days review + verification 1–7 days ([3P](https://bundle.social/blog/meta-app-review-20-days)); Medium |
| Instagram | Business/Creator only; no personal ([Meta](https://developers.facebook.com/documentation/instagram-platform/overview)) | `instagram_business_content_publish` (IG Login) ([Meta](https://developers.facebook.com/docs/permissions)) | Same Meta App Review + BV | Free | 100 posts/24h per guide; 50 in reference pages ([Meta](https://developers.facebook.com/docs/instagram-platform/content-publishing/)) | Medium |
| Threads | Threads profiles | `threads_content_publish` | Meta App Review ([3P](https://ampost.io/blog/threads-api)) | Free | 250 posts + 1,000 replies / 24h ([3P](https://www.upload-post.com/threads-api/)) | 2–6 weeks (3P); Medium |
| YouTube | Any channel | `youtube.upload` (sensitive scope) | OAuth verification 3–5 business days ([Google](https://developers.google.com/identity/protocols/oauth2/production-readiness/sensitive-scope-verification)); audit only for more quota ([Google](https://developers.google.com/youtube/data/guides/quota_and_compliance_audits)) | Free | 100 `videos.insert`/day per project (own bucket) + 10,000 units other ([Google](https://developers.google.com/youtube/v3/docs/videos/insert)) | Easy–Medium since Nov 2026 |
| X | Any | OAuth 2.0 user context | None beyond dev account + card | $0.015/post; $0.20/post with URL ([X](https://docs.x.com/x-api/getting-started/pricing)) | 100/15min per user; 10,000/24h per app ([X](https://docs.x.com/x-api/fundamentals/rate-limits)) | Instant; cost risk |
| LinkedIn (personal) | Members | Share on LinkedIn → `w_member_social` | Self-serve ([3P](https://flaghand.com/docs/guides/linkedin-api-personal-profile)) | Free | ~150 req/member/day, 100k/app/day ([3P](https://www.outstand.so/blog/linkedin-api-pricing)) | Easy |
| LinkedIn (company pages) | Page admins | Community Management API → `w_organization_social` | Legal org only; Dev tier → Standard tier screencast ([LinkedIn](https://learn.microsoft.com/en-us/linkedin/marketing/community-management-app-review?view=li-lms-2026-10)) | Free | Dev tier 500/app, 100/member per day ([LinkedIn](https://learn.microsoft.com/en-us/linkedin/marketing/community-management/community-management-overview?view=li-lms-2026-10)) | Hard |
| TikTok | Any (not in India) | Content Posting API (Direct Post) | Audit required for public posts ([TikTok](https://developers.tiktok.com/docs/en/content-posting-api-get-started)) | Free | Unaudited: private only, 5 users/24h; ~15 posts/day/creator ([TikTok](https://developers.tiktok.com/docs/en/content-sharing-guidelines)) | Hard; banned in India |
| Pinterest | Any | Pins write (v5) | Trial → Standard with video ([Pinterest](https://developers.pinterest.com/docs/reference/rate-limits/)) | Free | Trial 1,000 req/day; Standard 100 req/s per user ([Pinterest](https://developers.pinterest.com/docs/reference/rate-limits/)) | Medium |
| Reddit | — | Data API | New public requests closed 31 Oct 2026 ([Reddit](https://support.reddithelp.com/hc/en-us/articles/54353370049684-Changelog-October-8-2026)) | Contract for commercial | — | Effectively closed |
| Telegram | Channels/groups where bot is admin | Bot API | None | Free | ~30 msg/s; 20 msg/min per group ([Telegram](https://core.telegram.org/bots/faq)) | Very easy |
| Discord | Servers | Webhooks / bot | None | Free | Bot 50 req/s global ([Discord](https://docs.discord.com/developers/topics/rate-limits)) | Very easy |
| Bluesky | Any | AT Protocol (OAuth/app password) | None | Free | 5,000 pts/h, 35,000/day; post = 3 pts ([3P](https://getskyscraper.com/blog/bluesky-rate-limits-api-guide)) | Very easy |
| Mastodon | Any instance | OAuth per instance | None | Free | 300 calls/5 min; media 30/30 min ([Mastodon, possibly outdated](https://docs.joinmastodon.org/api/rate-limits/)) | Very easy |
| Google Business Profile | Verified profiles | GBP API (localPosts v4) | Access application form ([Google](https://developers.google.com/my-business/content/prereqs)) | Free | 0 until approved; then ~300 QPM ([3P](https://serpsurfers.com/blog/google-business-profile-api/)) | Medium (~14 days, 3P) |
| WhatsApp | WABA (customer's) | Cloud API templates | Business Verification; template approval | India marketing ~₹0.8631/msg, utility ~₹0.115 + 18% GST ([3P](https://whautomate.com/whatsapp-business-api-pricing-india)) | Messaging tiers (not researched) | Medium–Hard; not true posting |

- Suggested MVP order (inference): Week 1–2: Telegram, Discord, Bluesky, Mastodon, LinkedIn personal, X (pass-through costs). In parallel start paperwork: GST/Udyam → Meta Business Verification → Meta App Review (FB + IG + Threads), Google OAuth verification for YouTube, Pinterest Standard. Later: LinkedIn Community Management (after company registration), GBP, TikTok audit (only for non-India customers). Skip Reddit.
- Biggest pitfalls (inference from cited findings): name mismatch in Meta BV documents; requesting excess scopes (YouTube/Meta reviewers reject); assuming IG personal accounts work; hard-coding IG 50/100 caps; X link-post pricing; LinkedIn exclusive-app rule and rejection forcing a new app; TikTok unaudited private-only trap; stale online advice about YouTube private-only uploads (reversed Nov 2026).

### Gaps
- No 2025–2026 quantitative data on approval success/rejection rates per platform.
- Official Meta and Google docs could not be read in full due to network restrictions (developers.facebook.com and developers.google.com must be allowed in the session's network settings to verify directly).
