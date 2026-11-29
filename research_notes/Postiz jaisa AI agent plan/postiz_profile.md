# Postiz (postiz.com): profile of the "agentic social media scheduler", as of late November 2026

> **Research-method note for the report writer:** In this session, postiz.com, docs.postiz.com, trustmrr.com and most third-party blogs could **not** be opened directly; the network blocked them. GitHub *could* be opened, so everything cited to github.com or raw.githubusercontent.com was read first-hand on 2026-11-29. That includes the repo page, README, pricing source code, `.env.example`, the provider folder and the postiz-agent repo. Figures cited to postiz.com, docs.postiz.com, TrustMRR, X posts and blogs come from search-engine result summaries and snippets of those pages, not from a full read. Treat those as "reported by that page per search index" and re-check the live TrustMRR page before publishing exact numbers. X post dates were decoded from the post IDs (Snowflake timestamps), so they are exact to the minute (UTC).

## 1. What does Postiz do? Features, networks, and how the AI-agent integration works

### Takeaway
Postiz is a social media scheduler: you write or generate posts, place them on a visual calendar, and it publishes them to about 30-36 social networks. It also has AI writing, image, video and clip generation, team features, analytics and automation. Its 2026 differentiator is that **AI agents can operate it**. Claude Code, ChatGPT, OpenClaw, Cursor and others connect through a hosted **MCP server** (OAuth sign-in, no API key), an **npm CLI plus "skill" file**, or a **public REST API, Node SDK and webhooks**. In every case the agent plans and schedules, and the human reviews on the calendar.

### Cited Findings
**Core product and features**
- GitHub description (read 2026-11-29): "The ultimate agentic social media scheduling tool". It is a monorepo whose features include scheduling, calendar views, cross-posting, repeated posts, post comments and delays, "sets", signatures, analytics, team collaboration (invite members to comment and schedule posts), "internal and global plugs", RSS auto-post, customer groups, and AI features: Copilot, AI images, AI videos, AI video clipping and "Smart Agent". It also has a public API and webhooks with MCP and CLI connectors, plus n8n, Make.com and Zapier integrations — [GitHub repo](https://github.com/gitroomhq/postiz-app)
- README: scheduling "with many AI-assisted tools", analytics, team collaboration including "exchanging or buying posts between members", and API-driven automation. Developer resources are a Public API, a Node.js SDK (`@postiz/node`), an n8n custom node and a Make.com integration — [README](https://raw.githubusercontent.com/gitroomhq/postiz-app/main/README.md)
- `.env.example` also shows integrations for a Chrome extension (`EXTENSION_ID`), Canva (`CANVA_APP_ORIGIN`), the Polotno design editor (`NEXT_PUBLIC_POLOTNO`), the link shorteners Dub, Short.io, Kutt and LinkDrip, Beehiiv and Listmonk newsletters, and HubSpot OAuth — [.env.example](https://raw.githubusercontent.com/gitroomhq/postiz-app/main/.env.example)
- The site headline (as quoted in the brief and the search index) says AI agents "plan, generate and schedule posts to 30+ networks, and you review everything in one visual calendar" — [postiz.com](https://postiz.com/)

**Networks supported (the count differs by source)**
- The provider folder in the source code (read 2026-11-29) has **36 provider files**: Bluesky, Dev.to, Discord, Dribbble, Facebook, Farcaster/Warpcast, Google My Business, Hashnode, Instagram (business), Instagram (standalone), Kick, Lemmy, LinkedIn (personal), LinkedIn Page, Listmonk, Mastodon, Mastodon (custom instance), Medium, MeWe, Moltbook, Nostr, Pinterest, Reddit, Skool, Slack, Telegram, Threads, TikTok, TikTok Business, Tumblr, Twitch, VK, Whop, WordPress, X and YouTube — [GitHub provider folder](https://github.com/gitroomhq/postiz-app/tree/main/libraries/nestjs-libraries/src/integrations/social)
- The official docs say 34 platforms, the public API docs say "32 total", and the marketing site says "30+". The README still lists only 14 (Instagram, YouTube, Dribbble, LinkedIn, Reddit, TikTok, Facebook, Pinterest, Threads, X, Slack, Discord, Mastodon, Bluesky), so that list is out of date — [docs platforms overview](https://docs.postiz.com/general/platforms/overview); [public API docs](https://docs.postiz.com/public-api); [README](https://raw.githubusercontent.com/gitroomhq/postiz-app/main/README.md)
- Platform limits per the docs: Google My Business posts are text plus at most one image, with no video. Telegram posts are capped at 4,096 characters — [docs platforms overview](https://docs.postiz.com/general/platforms/overview)

**AI agent integration: how it works technically**
- README and postiz-agent list these supported agents: ChatGPT, Claude, Claude Cowork, Claude Code, Codex, Cursor, OpenClaw, Hermes Agent, Grok Bot, Grok Build, Muse, Perplexity Computer, nanoclaw, Paperclip, "MCP Server" and "AI Agents CLI" — [postiz-agent repo](https://github.com/gitroomhq/postiz-agent); [README](https://raw.githubusercontent.com/gitroomhq/postiz-app/main/README.md)
- **Route 1, hosted MCP server.** Claude Code adds Postiz's hosted MCP server with one terminal command, and the user signs in through OAuth in the browser, so no API key is needed — [postiz.com/claude-code](https://postiz.com/claude-code); [postiz.com/mcp](https://postiz.com/mcp). The `.env.example` has `DCR_VERIFIED_DOMAINS` ("redirect-domain allowlist for MCP client registration", meaning OAuth dynamic client registration) and `MCP_SELF_HOSTED_RELAY` (marked "Postiz Cloud only") — [.env.example](https://raw.githubusercontent.com/gitroomhq/postiz-app/main/.env.example)
- **Route 2, CLI plus skill.** The official `gitroomhq/postiz-agent` installs with `npx skills add gitroomhq/postiz-agent` or `npm install -g postiz`. It also ships as plugins for Claude Code, Cursor, Gemini CLI, Qwen Code, DeepSeek Harness and Grok Build. Authentication is an OAuth2 device flow (`postiz auth:login`) or the `POSTIZ_API_KEY` variable. Commands include `integrations:list`, `posts:create` (drafts, media, comments, per-platform settings), `posts:list/delete/status`, `analytics:platform/post`, `upload` and `clipping:create` (turns YouTube videos into captioned short clips). It calls `https://api.postiz.com/public/v1/` by default, or `POSTIZ_API_URL` for self-hosted setups. The repo has 599 stars and is AGPL-3.0 licensed — [postiz-agent repo](https://github.com/gitroomhq/postiz-agent)
- OpenClaw is "an agent gateway, not an MCP server". It connects by reading Postiz's SKILL.md and running the Postiz CLI, authenticated by OAuth2 login or an API key — [postiz.com/openclaw](https://postiz.com/openclaw)
- **Route 3, public API and webhooks.** The public API has an hourly limit set by `API_LIMIT`, default 30 per hour on self-hosted installs — [.env.example](https://raw.githubusercontent.com/gitroomhq/postiz-app/main/.env.example). Webhook counts per plan are in the pricing code (see Section 4) — [pricing.ts](https://raw.githubusercontent.com/gitroomhq/postiz-app/main/libraries/nestjs-libraries/src/database/prisma/subscriptions/pricing.ts)
- **Developer OAuth platform** ("build your own posting app on top of Postiz with OAuth2, an SDK and a public API"). The code has a generic OAuth provider block (`POSTIZ_OAUTH_*`) and an `OPENAI_OAUTH_CLIENT_ID` (likely used for the ChatGPT app connection) — [.env.example](https://raw.githubusercontent.com/gitroomhq/postiz-app/main/.env.example)
- Third-party option: `solomonneas/postiz-mcp`, a self-hosted MCP server with 22 typed tools and writes disabled by default, which also ships as an OpenClaw plugin on ClawHub. It is **not** an official Postiz project — [GitHub solomonneas/postiz-mcp](https://github.com/solomonneas/postiz-mcp); [ClawHub](https://clawhub.ai/plugins/postiz-mcp)
- README compliance claims: the hosted service uses official, platform-approved OAuth flows, does not scrape, does not store users' API keys or access tokens, and never asks users to paste API keys into the hosted product — [README](https://raw.githubusercontent.com/gitroomhq/postiz-app/main/README.md)

### Inferences
- Postiz's "agent" feature is mostly **plumbing**: it exposes the scheduler's existing actions (list channels, create, schedule, upload, analytics) as MCP tools, CLI commands and API endpoints. The "intelligence" (planning and writing posts) comes from the user's own agent (Claude, ChatGPT, etc.). Postiz's hard-won value is the **approved OAuth apps on 30+ platforms** plus reliable publishing.
- Postiz runs separate landing pages per agent (/claude-code, /openclaw, /hermes, /mcp, /agent). This suggests SEO and distribution aimed at people searching "how do I make <agent X> post to social media".
- `revenuecat` and `IN_APP_PURCHASE_REJECT_SANDBOX` variables suggest a mobile app with in-app purchases. Not confirmed.

### Gaps
- I could not confirm a formal multi-step **approval workflow** (draft, then approver sign-off). The sources confirm team members, comments, drafts and "customer groups", but not an explicit approval flow.
- The exact UI of the visual calendar (day/week/month views, drag-and-drop) was not confirmed first-hand, because postiz.com and docs.postiz.com were blocked.
- The exact list of MCP tools exposed by the official hosted server was not retrieved.

## 2. Tech stack, GitHub repository, and license (AGPL-3.0) implications

### Takeaway
The repo is `gitroomhq/postiz-app` (**42.7k stars, 8.2k forks** as of 2026-11-29), licensed **AGPL-3.0**. It is a TypeScript pnpm monorepo: Next.js frontend, NestJS backend, Prisma ORM on PostgreSQL, Redis, and Temporal for background workflows. Third-party AI services cover text (OpenAI), images (FAL), video (Seedance via EvoLink), voice (ElevenLabs), transcription (Deepgram) and media jobs (RunPod). Under AGPL you may self-host and even sell a hosted or white-label version, but anyone you serve over the network must be offered your full modified source code under AGPL. The license grants no rights to the "Postiz" name or logo.

### Cited Findings
- Repo stats as read 2026-11-29: 42.7k stars, 8.2k forks, AGPL-3.0, empty Releases section. Stack is pnpm workspaces, Next.js (React), NestJS, Prisma (PostgreSQL by default), Temporal and Resend, with Redis in the topics — [GitHub repo](https://github.com/gitroomhq/postiz-app)
- `.env.example` shows these components:
  - Required: PostgreSQL (`DATABASE_URL`), Redis (`REDIS_URL`) and `JWT_SECRET`.
  - Storage: local disk or Cloudflare R2.
  - Email: Resend, Amazon SES or nodemailer.
  - Payments: Stripe (incl. Connect signing key) and RevenueCat.
  - Encryption: local or AWS KMS.
  - AI and media: OpenAI (text, also required for video clipping and "Image Text Slides"), FAL (`FAL_KEY`), EvoLink (`EVOLINK_API_KEY`, "Seedance AI video generation"), ElevenLabs, RunPod (ingest and clipper endpoints) and Deepgram (transcription).
  - Flags: `DISABLE_REGISTRATION`, `IS_GENERAL` ("required for now") and `DISABLE_SSRF_PROTECTION`.

  — [.env.example](https://raw.githubusercontent.com/gitroomhq/postiz-app/main/.env.example)
- Each social platform needs its own client ID/secret (X, LinkedIn, Reddit, Threads, Facebook, YouTube, TikTok, TikTok Business, Pinterest, Dribbble, Tumblr, Discord, Slack, Mastodon, Farcaster via Neynar, and others) — [.env.example](https://raw.githubusercontent.com/gitroomhq/postiz-app/main/.env.example)
- README: "We do not 'gate' features or limit the license". Cloud and self-hosted "provide the same core Postiz product and features" — [README](https://raw.githubusercontent.com/gitroomhq/postiz-app/main/README.md); [GitHub repo](https://github.com/gitroomhq/postiz-app)
- **AGPL-3.0 Section 13 (Remote Network Interaction):** if you modify the program, your version must "prominently offer all users interacting with it remotely through a computer network... an opportunity to receive the Corresponding Source of your version". Section 7(e) lets licensors decline to grant trademark rights, and the license otherwise conveys copyright permissions only, not trademark rights — [GNU AGPL-3.0 text](https://www.gnu.org/licenses/agpl-3.0.html)
- The repo has commercial sponsors (Hostinger VPS, Virlo, ChatbotX, RapidProxy) and an OpenCollective sponsorship link — [README](https://raw.githubusercontent.com/gitroomhq/postiz-app/main/README.md)

### Inferences
- **What AGPL means for the Indian user in plain terms:**
  - (a) Running Postiz privately for your own brand or agency is free, and you never have to publish anything.
  - (b) Running it as a paid service for customers (SaaS or white-label) is allowed. But if you change the code, you must publish all your changes under AGPL to those users, so competitors can copy your improvements.
  - (c) Keep the copyright and license notices.
  - (d) You should **not** call your product "Postiz" or use its logo. Rebrand. AGPL gives no trademark rights, and a trademark registration may exist, although I did not verify one.
  - (e) Copying Postiz's code into a closed-source commercial product is not allowed.
- AGPL itself is a strategic choice. It makes it hard for big companies to take the code closed-source, while the open repo acts as free marketing (42.7k stars). Revenue comes from people who prefer not to self-host.
- The many paid API dependencies (OpenAI, FAL, EvoLink, ElevenLabs, RunPod, Deepgram) mean AI features carry per-use costs. That is why cloud plans cap AI images, videos and clipping minutes.

### Gaps
- I found no source confirming a registered "Postiz" trademark, nor a separate commercial or enterprise license offered by Postiz.
- I could not retrieve the total contributor count (not shown on the fetched page).
- Earlier architecture: one self-host guide refers to a time "before Temporal landed", implying Temporal replaced an earlier queue system. The date of that switch is not confirmed — [Lineserve](https://www.lineserve.net/blog/install-and-configure-postiz)

## 3. Self-hosting: Docker install, server specs, API keys, and self-hosted vs cloud limits

### Takeaway
Postiz self-hosts with Docker Compose (also Coolify, Railway or any VPS). The official floor is reportedly 2 vCPU, 2 GB RAM and 20 GB disk. In practice 4-8 GB RAM is safer, because the Temporal stack (with Elasticsearch) is memory-heavy. The real burden is not the server: you must create and get approval for your **own developer app on every social platform**, and supply your own AI provider keys.

### Cited Findings
- README, self-hosted edition: free under AGPL-3.0, but you pay your own infrastructure. You run Postgres, Redis, storage and environment configuration, create your own developer apps with each platform and pass their approval processes, and handle updates, migrations and backups. Channels, posts and team members are unlimited. AI features require your own provider API keys — [README](https://raw.githubusercontent.com/gitroomhq/postiz-app/main/README.md); [GitHub repo](https://github.com/gitroomhq/postiz-app)
- README, cloud edition: subscription with a 7-day free trial. Postiz manages hosting, updates and security, social platform apps are **pre-approved**, and AI features have monthly quotas — [README](https://raw.githubusercontent.com/gitroomhq/postiz-app/main/README.md)
- Specs: community guides cite the official minimum as 2 vCPU, 2 GB RAM and 20 GB disk for light single-user use, and recommend about 4 vCPU, 8 GB RAM and 50 GB for a small team — [Opsily](https://opsily.com/hosting/postiz/postiz-self-hosted); [Pratik Pathak](https://pratikpathak.com/cheapest-and-safest-way-to-host-postiz/)
- Lineserve says the official page's 2 GB figure dates from "before Temporal landed". It measured the postiz container at about 927.5 MiB, plus Temporal and Elasticsearch containers. A community Compose variant without Elasticsearch saves about 700 MB RAM. Another guide says Temporal plus its PostgreSQL uses 500 MB-1 GB — [Lineserve](https://www.lineserve.net/blog/install-and-configure-postiz); [CoopCodeCommun/postiz](https://github.com/CoopCodeCommun/postiz); [addROM](https://addrom.com/goodbye-buffer-how-i-self-hosted-postiz-in-5-minutes-with-auto-script/)
- Self-hosters report undocumented environment-variable pitfalls, such as URL variables that must match the access URL — [DEV: self-hosting with Tailscale](https://dev.to/aryaniyaps/how-i-self-hosted-postiz-with-tailscale-and-the-env-vars-the-docs-dont-tell-you-about-4i8g); [.env.example](https://raw.githubusercontent.com/gitroomhq/postiz-app/main/.env.example)
- Features that need extra keys when self-hosting:
  - AI text/Copilot, video clipping and Image Text Slides: OpenAI.
  - Images and slides: FAL.
  - AI video: EvoLink/Seedance.
  - Voice: ElevenLabs.
  - Media processing and clipping: RunPod.
  - Transcription: Deepgram.
  - Email activation: Resend or SES.
  - Cloud storage (optional): Cloudflare R2.

  `MCP_SELF_HOSTED_RELAY` is marked "Postiz Cloud only" — [.env.example](https://raw.githubusercontent.com/gitroomhq/postiz-app/main/.env.example)
- The official quick-start lives at docs.postiz.com/quickstart. It was blocked in this session — [GitHub repo](https://github.com/gitroomhq/postiz-app)

### Inferences
- For a non-technical person, self-hosting is a trap. A ₹500-1,500/month VPS can run the server, but getting Meta (Instagram/Facebook), TikTok, LinkedIn and X developer apps approved, and paying for X API access, is slow and bureaucratic. The managed cloud's main selling point is exactly those **pre-approved apps**.

### Gaps
- I could not read the official docs.postiz.com install page to quote the exact current minimum specs or Compose file (domain blocked).
- I could not confirm which cloud-only features beyond the MCP relay exist, such as the hosted MCP OAuth server and mobile app.

## 4. Pricing plans (USD) and free trial

### Takeaway
Postiz Cloud has four paid tiers: **Standard $29, Team $39, Pro $49, Ultimate $99 per month**. Yearly billing is about 20% cheaper ($278, $374, $470, $950 per year). Every plan starts with a **7-day free trial**, and there is no permanent free hosted plan. Tiers mainly differ by number of channels (5, 10, 30, 100), team access, and AI quotas. Self-hosting is free.

### Cited Findings
- Pricing source code (`pricing.ts`, main branch, read 2026-11-29):

  | Plan | $/month | $/year (~$/mo) | Channels | Team members | AI images/mo | AI videos/mo | Clipping min | Webhooks | Auto-post |
  |---|---|---|---|---|---|---|---|---|---|
  | Standard | 29 | 278 (~23.17) | 5 | No | 20 | 3 | 60 | 2 | No |
  | Team | 39 | 374 (~31.17) | 10 | Yes | 100 | 10 | 120 | 10 | Yes |
  | Pro | 49 | 470 (~39.17) | 30 | Yes | 300 | 30 | 300 | 30 | Yes |
  | Ultimate | 99 | 950 (~79.17) | 100 | Yes | 500 | 60 | 600 | 10,000 | Yes |

  All paid tiers have AI, import from channels and the public API. The Standard tier has `image_generator: false` despite a count of 20. A "FREE" tier exists in code with zero channels, so it is not usable. `posts_per_month` is 1,000,000 on all paid tiers, effectively unlimited — [pricing.ts](https://raw.githubusercontent.com/gitroomhq/postiz-app/main/libraries/nestjs-libraries/src/database/prisma/subscriptions/pricing.ts)
- Third-party summaries give the same monthly prices but say Standard allows **400 posts/month** with single-user access, which conflicts with the code value above — [Blotato](https://www.blotato.com/blog/postiz-pricing); [Toolradar](https://toolradar.com/tools/postiz/pricing); [SocialRails](https://socialrails.com/blog/postiz-pricing); [postiz.com/pricing](https://postiz.com/pricing)
- A 2025 comparison listed Pro at 15 channels, so older third-party listings are stale — [Social Champ](https://www.socialchamp.com/blog/postiz-pricing/)
- 7-day free trial on Cloud — [README](https://raw.githubusercontent.com/gitroomhq/postiz-app/main/README.md). Per the Trends summary, every plan starts with a 7-day $0 trial, there is no permanent free hosted tier, and the MCP server is included on every plan — [Trends podcast transcript](https://podcast.trends.vc/episodes/this-free-scheduler-earns-326k-month-from-ai-agents/transcript)

### Inferences
- The average revenue per subscription on TrustMRR is about **$34/month** in every snapshot ($485,209 / 14,270 ≈ $34.00; $330,353 / 9,686 ≈ $34.11; $194,449 / 5,718 ≈ $34.01). That implies most paying users are on the $29-39 tiers or on annual plans.
- Rough INR equivalents at ₹88-93/USD: Standard ≈ ₹2,550-2,700/month, Ultimate ≈ ₹8,700-9,200/month.

### Gaps
- I could not read postiz.com/pricing first-hand to confirm the 400-posts limit on Standard versus the "unlimited" in code. The marketing page and code may differ, or marketing may apply a soft limit.
- Whether a credit card is required for the trial was not confirmed.

## 5. Founder Nevo David and the growth story

### Takeaway
Postiz is essentially a **solo-founder** company run by Nevo David (X: @wickedguro), an Israeli developer turned growth marketer. He previously drove GitHub growth at the open-source startup **Novu** (as Growth Manager, not founder). Postiz was spun out of his earlier project Gitroom around mid-2024, launched open-source, and won **Product Hunt #1 Product of the Day, Week and Month (20 Nov 2024)**. It then stayed small (low-to-mid five figures of MRR) through 2025. In 2026 it **repositioned as the publishing layer for AI agents** (OpenClaw skill, MCP server, CLI) and grew roughly 20x in under a year.

### Cited Findings
**Founder background**
- The Postiz author page calls Nevo David a full-stack developer, entrepreneur and growth marketer with 10+ years in tech. It credits him with growth that took **Novu**'s open-source notification-infrastructure repo past 20,000 GitHub stars in about two years — [Postiz blog author page](https://www.postiz.com/blog/author/nevodavid)
- His professional profile lists him as Growth Manager at Novu (Mar 2022 – Dec 2023), CEO & Founder at Linvo (2021-2022), Team Lead and Full Stack Engineer at CodeOasis (2015-2021), and Web Developer at Mreshet (2013-2015). His current role is CEO at Postiz, in the Tel Aviv District, Israel. This conflicts with the author page's framing of Novu as "his venture"; the profile shows an employee role — [Village.ai profile](https://village.ai/person/nevo-david-Mjc1MDM4NzQ2)
- Postiz grew out of **Gitroom**. He reportedly spent about six months on Gitroom before concluding the market was too small, then rebuilt its scheduler idea as Postiz — [Webtribunal](https://webtribunal.net/postiz-growth/); [DEV: "I built a social media scheduling tool and open-sourced it"](https://dev.to/nevodavid/i-built-a-social-media-scheduling-tool-and-open-sourced-it-5aho). The repo still lives under the `gitroomhq` GitHub org — [GitHub repo](https://github.com/gitroomhq/postiz-app)
- TrustMRR lists Postiz as **founded July 2024** with Nevo David as founder and a "b2b social media" company based in **Hong Kong SAR** — [TrustMRR Postiz page](https://trustmrr.com/startup/postiz) (via search snippet). Another outlet says it is "registered in Hong Kong" and that Nevo repeatedly describes it as a one-person company — [Untold Startups](https://untoldstartups.com/stories/postiz-nevo-david-open-source-social-scheduler) (via search snippet)
- Indie Hackers post by Nevo, "Growing an open-source product to **$1.3M ARR in two years**" (IH+ paywalled). The preview says it came "after many failed startups" and that growth was fully organic with no ads — [Indie Hackers](https://www.indiehackers.com/post/tech/growing-an-open-source-product-to-1-3m-arr-in-two-years-hbMiXIoZsueV9D3L58DP)

**Launch and milestones**
- Product Hunt daily leaderboard, **20 Nov 2024**: Postiz #1 with 898 upvotes (runner-up 696). The Postiz awards page lists Launch of the Day, Week and Month — [PH leaderboard 2024-11-20](https://www.producthunt.com/leaderboard/daily/2024/11/20); [PH awards](https://www.producthunt.com/products/postiz/awards); [Postiz news](https://postiz.com/news/postiz-is-on-product-hunt)
- A "Postiz 2" PH launch exists. One secondary timeline says it was in June 2025 with 698 upvotes (single source, unverified) — [PH Postiz 2](https://www.producthunt.com/p/postiz/postiz-2); [Webtribunal](https://webtribunal.net/postiz-growth/)
- One source attributes growth to **four separate Product Hunt launches**, plus Reddit posts, n8n templates and creator collaborations. He also launched an MCP server on PH and listed it "in every MCP library he could find" — [Webtribunal](https://webtribunal.net/postiz-growth/); [daily.dev: "Marketing playbook behind a $207K/month SaaS"](https://daily.dev/posts/the-marketing-playbook-behind-a-207k-month-saas-nevo-david-from-postiz-7w7e75jlr)
- Nevo's own X post, **8 Apr 2026**: "Postiz reached $80k MRR! ... going from $20k to $80k... Built an app in open-source 1.5 years ago > Did mostly Reddit marketing > Found new audien[ce]…" — [X @wickedguro](https://x.com/wickedguro/status/2041927209318039873)
- The OpenClaw push: "Nevo grew Postiz from 20K to 66K MRR in 35 days" by shipping an OpenClaw skill/CLI (early 2026). An X post by Nevo dated 16 Mar 2026 is associated with about $60K MRR (content behind a t.co link, not verified) — [Profitable Founder](https://www.profitablefounder.xyz/blog/how-nevo-grew-postiz-to-66k-mrr-with-openclaw); [ARR Founder: "Nevo David Hits $60K MRR"](https://arrfounder.com/news/nevo-david-hits-60k-mrr); [X @wickedguro, 2026-03-16](https://x.com/wickedguro/status/2033480545804353868)
- Repositioning as "agentic", with a CLI, MCP server and ClawHub skill: "$21K → $145K MRR in 4 months, solo, no ads" (case study, about Jul 2026) and "$17K to $143K in 4 months" — [Superframeworks case study](https://superframeworks.com/case-study/postiz); [Superframeworks newsletter](https://superframeworks.beehiiv.com/p/21k-145k-mrr-in-4-months-solo-no-ads); [Stork.ai](https://www.stork.ai/blog/17k-to-143k-mrr-the-agentic-pivot)
- Trends.vc: Postiz makes $326,687/month, up from $17,000 in January 2026, after building for AI assistants. A Trends report gives a different baseline ($45K/mo). It credits reliability as the moat ("agents do not tolerate flaky APIs"): Nevo reportedly paused features for two months to fix speed and reliability — [Trends podcast transcript](https://podcast.trends.vc/episodes/this-free-scheduler-earns-326k-month-from-ai-agents/transcript); [Trends.vc report](https://trends.vc/reverse-engineered-apps-price-hike-rebuilds-clone-the-clone-trojan-repos/)
- Growth also used **paid influencer quote-reposts** on X, per secondary summaries. This conflicts with the "no ads" framing in the IH and Superframeworks titles — [daily.dev](https://daily.dev/posts/the-marketing-playbook-behind-a-207k-month-saas-nevo-david-from-postiz-7w7e75jlr); [Profitable Founder](https://www.profitablefounder.xyz/blog/how-nevo-grew-postiz-to-66k-mrr-with-openclaw)
- Content marketing: a long series of DEV.to and Indie Hackers build-in-public posts, e.g. "I am making $700 monthly with my open source scheduling tool", "currently 1.6k MRR", "my open source company now makes $14.2k monthly as a single developer", and "You can get your financial freedom with open source in 2025" — [DEV $700](https://dev.to/nevodavid/i-am-making-700-monthly-with-my-open-source-scheduling-tool-you-can-do-it-too-33o7); [IH 1.6k MRR](https://www.indiehackers.com/post/i-built-a-social-media-scheduling-tool-and-open-sourced-it-currently-1-6k-mrr-172cb7b9d6); [DEV $14.2k](https://dev.to/nevodavid/i-did-it-my-open-source-company-now-makes-142k-monthly-as-a-single-developer-1179); [IH 2025](https://www.indiehackers.com/post/you-can-get-your-financial-freedom-with-open-source-in-2025-e8d3ec8cb7)
- **Railway security incident, 21 Oct 2026.** At 21:11 UTC Nevo posted: "We are currently shutting down Postiz for all customers. We are afraid @Railway has been compromised... We have received emails from Anthropic and Stripe that our keys have been compromised". At 07:01 UTC on 22 Oct he posted "Postiz is back up!" Reported downtime was about 15-17 hours. Railway's own incident report confirms a real attack in which an attacker obtained and decrypted a subset of customer variables, for at most about 1.85% (~100,000) of workspaces — [X shutdown post](https://x.com/wickedguro/status/2113015432974405658); [X back-up post](https://x.com/wickedguro/status/2113163829706133869); [Railway incident report](https://blog.railway.com/p/incident-report-october-security-incident); [RevRadar on X](https://x.com/AndriusMacikas/status/2114343648288485489)
  - One Substack claims Nevo later called it a "planned stunt". This is **contradicted** by Railway's own breach disclosure, and I found no primary confirmation — [Dan Raine Substack](https://danraine.substack.com/p/he-gives-his-software-away-free-it)
- Nevo, **24 Oct 2026**: "Postiz crossed $316,840 in MRR! Will hit $4m ARR next week!" He said he was heading to the Uneed residency in France with the goals of moving Postiz "completely out of Railway to AWS" and moving env variables into a vault — [X @wickedguro](https://x.com/wickedguro/status/2114100334557614146)

### Inferences
- The growth recipe has several layers:
  - Years of open-source credibility, including Novu growth experience.
  - A free AGPL repo as top-of-funnel: 42.7k stars, and self-hosters who become cloud customers.
  - Repeated Product Hunt launches.
  - Reddit, DEV and Indie Hackers build-in-public posts.
  - Above all, being **early and everywhere when AI agents (OpenClaw, Claude Code, MCP) needed a way to post to social media in early 2026**: skills in marketplaces, MCP directory listings, and a landing page per agent.
  - The 2024-2025 numbers show that open source plus Product Hunt alone produced only about $1.6K to ~$20K MRR. The agent wave produced the big jump.
- `postiz.com/?via=0` appears in search results. `?via=` is the typical referral parameter of affiliate tools like Rewardful, which suggests an affiliate program exists. This is not verified.

### Gaps
- No primary-source 2025 MRR series. Secondary sources conflict: one says a $3-6K plateau in 2025, another about $20K by mid-2025, another about $14K by Nov 2025. One timeline claims Jan 2025: $2K MRR, 584K Docker downloads and 15K stars. The attribution among [Webtribunal](https://webtribunal.net/postiz-growth/), [BestMillionStartups](https://www.bestmillionstartups.com/best/postiz-mrr-growth-story-what-founders-can-learn-2026) and [SoloBusinessHub](https://www.solobusinesshub.com/success-stories/postiz/) could not be pinned down because the pages were blocked.
- Affiliate program details, team size beyond "solo", and any funding are unconfirmed. Untold Startups says he "never applied to YC", but I found no source on outside investment either way.
- I could not verify whether Nevo co-founded Novu. Sources indicate a Growth Manager role.

## 6. Revenue verification: TrustMRR figures, trajectory, and the "1 crore+ per month" claim

### Takeaway
The reel's numbers match TrustMRR's Stripe-connected Postiz page as indexed in late November 2026: **MRR $485,209, last-30-days revenue ~$533K, all-time ~$2.16M, 14,270 active subscriptions, founded July 2024**. TrustMRR itself notes that revenue billed through **Whop is excluded**, so true revenue is likely higher. At ₹88-93/USD, $485,209 MRR ≈ **₹4.3-4.5 crore per month**, and last-30-days revenue ≈ ₹4.7-5.0 crore. So "1 crore+ per month" is **true and actually an understatement of about 4-5x**, but it describes **gross revenue, not profit**. Postiz crossed about ₹1 crore/month only around mid-2026; for most of its first ~18 months it earned under ₹20 lakh/month.

### Cited Findings
**Latest TrustMRR snapshot (late Nov 2026, per search index)**
- MRR $485,209, about $533.5K revenue in the last 30 days (title: "Postiz revenue: $533,569 in the last 30 days"), about $2.16M all-time, and 14,270 active subscriptions, with Stripe as the connected payment provider. The page was described as updated "1 days ago" relative to the index — [TrustMRR Postiz](https://trustmrr.com/startup/postiz)
- TrustMRR note: "a significant portion of recurring revenue is processed through Whop (separate billing platform) and is NOT reflected in the Stripe MRR or all-time totals... actual MRR is meaningfully higher" — [TrustMRR Postiz](https://trustmrr.com/startup/postiz) (via search snippet). Whop also appears as a posting integration in the codebase — [GitHub provider folder](https://github.com/gitroomhq/postiz-app/tree/main/libraries/nestjs-libraries/src/integrations/social)
- The reel's figures (all-time $2,162,667; MRR $485,209; last 30 days $533,394) are consistent with this snapshot. The small difference in 30-day revenue ($533,394 vs $533,569) reflects different capture moments — [TrustMRR Postiz](https://trustmrr.com/startup/postiz)

**Trajectory (dated)**

| Date | Figure | Type / source |
|---|---|---|
| Late 2024 (launch period) | ~$700/mo, then ~$1.6K MRR | Self-reported — [DEV](https://dev.to/nevodavid/i-am-making-700-monthly-with-my-open-source-scheduling-tool-you-can-do-it-too-33o7); [IH](https://www.indiehackers.com/post/i-built-a-social-media-scheduling-tool-and-open-sourced-it-currently-1-6k-mrr-172cb7b9d6) |
| 2025 (exact date unknown) | $14.2K/month | Self-reported — [DEV](https://dev.to/nevodavid/i-did-it-my-open-source-company-now-makes-142k-monthly-as-a-single-developer-1179) |
| Jan 2026 | ~$17K MRR | Trends.vc — [Trends](https://podcast.trends.vc/episodes/this-free-scheduler-earns-326k-month-from-ai-agents/transcript) |
| Early 2026 | $20K → $66K in 35 days (OpenClaw) | Secondary — [Profitable Founder](https://www.profitablefounder.xyz/blog/how-nevo-grew-postiz-to-66k-mrr-with-openclaw) |
| 8 Apr 2026 | $80K MRR | Self-reported (X) — [X](https://x.com/wickedguro/status/2041927209318039873) |
| ~Jun 2026 | >$100K MRR; "$1.3M ARR in two years" | Secondary / IH — [SoloBusinessHub](https://www.solobusinesshub.com/success-stories/postiz/); [IH](https://www.indiehackers.com/post/tech/growing-an-open-source-product-to-1-3m-arr-in-two-years-hbMiXIoZsueV9D3L58DP) |
| 2 Jul 2026 | $145K MRR | Secondary — [Superframeworks](https://superframeworks.com/case-study/postiz) |
| 1 Aug 2026 | ~$181K MRR | Secondary — [Webtribunal](https://webtribunal.net/postiz-growth/) |
| 31 Aug 2026 | **$194,449.33 MRR**, 5,718 subs (Stripe-verified) | TrustMRR snapshot via [Sofarbot](https://www.sofarbot.com/stories/postiz-nevo-david-191375-mrr-verified) |
| ~Sep-Oct 2026 | $207K/month | Secondary — [daily.dev](https://daily.dev/posts/the-marketing-playbook-behind-a-207k-month-saas-nevo-david-from-postiz-7w7e75jlr) |
| Oct 2026 | $326,687/month | Trends.vc — [Trends](https://podcast.trends.vc/episodes/this-free-scheduler-earns-326k-month-from-ai-agents/transcript) |
| 24 Oct 2026 | **$316,840 MRR** (self-reported) | [X](https://x.com/wickedguro/status/2114100334557614146); TrustMRR then showed $312,342 (synced 24 Oct) per [RevRadar](https://x.com/AndriusMacikas/status/2114343648288485489), within ~1.4% |
| 29 Oct 2026 | **$330,353 MRR**, 9,686 subs, ~$1.63M all-time | TrustMRR snapshot via [IndieMakerList](https://indiemakerlist.com/revenue/postiz/) |
| ~2 Nov 2026 | ~$352K/month, ~10,300 subs | Third-party tracker — [Trends](https://podcast.trends.vc/episodes/this-free-scheduler-earns-326k-month-from-ai-agents/transcript) (search summary) |
| 20 Nov 2026 | ~$446,739 MRR | Case study citing TrustMRR — [SoloBusinessHub](https://www.solobusinesshub.com/success-stories/postiz/) |
| 25 Nov 2026 | ~$467,103 MRR | Aggregator citing TrustMRR — [Neewp](https://neewp.com/en/product/growth-tm-postiz) |
| ~28 Nov 2026 | **$485,209 MRR**, 14,270 subs, $2.16M all-time | TrustMRR — [TrustMRR](https://trustmrr.com/startup/postiz) |

- Other headline figures: "$17K to $359K MRR in a year" ([Untold Startups](https://untoldstartups.com/stories/postiz-nevo-david-open-source-social-scheduler)), "$375K a month" ([Dan Raine](https://danraine.substack.com/p/he-gives-his-software-away-free-it)), and "Turned Free Open-Source Software Into $2.7M" ([Webtribunal](https://webtribunal.net/postiz-growth/)). The $2.7M figure exceeds TrustMRR's $2.16M all-time and may include Whop revenue or be an ARR figure. Unclear.

**INR conversion** (₹88-93 per USD; the live Nov 2026 rate was not verified in this session, and the reel used about 93):
- MRR $485,209 ≈ ₹4.27-4.51 crore/month
- Last-30-days revenue $533,394 ≈ ₹4.69-4.96 crore
- All-time $2,162,667 ≈ ₹19.0-20.1 crore
- ₹1 crore/month ≈ $107.5K-113.6K MRR, a level Postiz crossed around June-July 2026
- Earlier: $194K (Aug 2026) ≈ ₹1.7-1.8 crore; $17K (Jan 2026) ≈ ₹15-16 lakh; $1.6K (late 2024) ≈ ₹1.4-1.5 lakh

### Inferences
- **Verdict on the reel:** "Postiz makes 1 crore+ per month" is **accurate as a revenue statement**. Per TrustMRR's Stripe-connected data it is about ₹4.3-5 crore/month as of late Nov 2026, possibly more because Whop billing is excluded. The figures are as credible as indie-startup numbers get: an automated Stripe connection, corroborated by the founder's self-reports (e.g. $316,840 on X vs TrustMRR's $312,342 the same day).
- **Important caveats for the Indian viewer:**
  - (1) MRR is **gross revenue, not profit**. Costs include AI APIs (OpenAI, FAL, Seedance, ElevenLabs, RunPod, Deepgram), cloud hosting (moving to AWS), payment fees, influencer payments and taxes. No profit figure is public.
  - (2) TrustMRR is not an audit. It reflects what flows through the connected Stripe account, which can include refunds or churn effects not shown.
  - (3) The jump from about $330K (29 Oct) to about $485K (late Nov), roughly +47% in a month, is unusually fast and not explained by any source.
  - (4) The success is recent and tied to a specific trend. For roughly its first 18 months Postiz earned the equivalent of about ₹1.5-20 lakh/month, despite #1 on Product Hunt and tens of thousands of GitHub stars. Revenue exploded only after it became the default "posting tool for AI agents" in 2026.
  - (5) The founder had over 10 years of engineering experience, prior startups, and a track record of growing a 20K-star open-source project before Postiz.

### Gaps
- I could not open the live TrustMRR page to screenshot or confirm the exact current numbers, the "last updated" timestamp, or the size of Whop revenue (domain blocked). Figures come from search-index snippets.
- No public profit, margin or cost data. No audited financials.
- No primary-source monthly MRR series for 2025.
- The current INR/USD exchange rate was not verified. The range ₹88-93 is used for illustration.
