# Build Paths, Tech Stack and Running Costs for an AI-Agent Social Media Scheduler SaaS (Postiz-like) Launched from India, late 2026

Research date: 2026-11-29. Exchange rate used throughout: **1 USD = ₹93** (as instructed). Undated or mid-2026 converter snapshots showed ₹94.66–96.47/USD ([BankBazaar, 21 May 2026](https://www.bankbazaar.com/currency-exchange/usd-to-inr.html); [Policybazaar, Jul 2026](https://www.policybazaar.com/currency/converter/usd-to-inr/); [Wise India, undated](https://wise.com/in/currency-converter/usd-to-inr-rate)). At ₹95, every INR figure below is about 2% higher. EUR prices (Hetzner) are converted at an **assumed** €1 ≈ $1.16 ≈ ₹108. I did not source that rate.

**Method caveat for the report writer.** In this session, direct page fetches were blocked by the network allowlist for openai.com, ai.google.dev and docs.postiz.com, and the GitHub repo gitroomhq/postiz-app was not attached. Only Anthropic's pricing page was fetched in full. Every other figure comes from search-result extracts of the cited pages. Official-domain citations (docs.x.com, developers.cloudflare.com, razorpay.com, support.stripe.com, etc.) are reliable. Aggregator citations (pricepertoken, bitdoze, zoutons, etc.) are flagged as such.

---

## Q1. Build paths A/B/C/D: pros, cons, time to launch, difficulty for a non-coder

### Takeaway
For a non-technical founder, the lowest-risk sequence is **D, then A, then C**. Run an agency on self-hosted, unmodified Postiz (A), which carries no AGPL source-publication duty. That earns money from day 1 and tests a niche. Then build a simpler, niche app from scratch (C) that you own outright. **B** (rebranding and reselling Postiz) is legally possible, but it forces you to publish all your modifications under AGPL-3.0. You would also be competing directly with Postiz's own $29–99/month cloud, and Postiz's trademark terms are unverified.

### Cited Findings
**Postiz basics**
- Postiz source code is released under AGPL-3.0. Its own comparison table describes self-hosting as free, with "full source code, fork and modify freely under AGPL" — [Postiz README (GitHub)](https://github.com/gitroomhq/postiz-app); [README raw](https://raw.githubusercontent.com/gitroomhq/postiz-app/HEAD/README.md)
- Postiz Cloud plans: Standard $29/month (5 channels), Team $39 (10 channels), Pro $49 (30 channels), Ultimate $99 (100 channels). Annual billing works out to about $23/$31/$39/$79 per month. The higher tiers bundle AI images and videos (e.g., Team: 100 AI images and 10 AI videos per month). Sources disagree on Standard's post limit: the official docs say 400 posts per month, some third-party sites say unlimited — [Postiz pricing](https://postiz.com/pricing); [Postiz cloud plans docs](https://docs.postiz.com/cloud/plans.md)
- Official Postiz docs: the supported floor is 2 GB RAM for a light all-in-one install, with 8 GB recommended for a small team of up to 20 users. The official Docker Compose was tested on a 2 GB / 2 vCPU Ubuntu VM. The canonical stack bundles Postiz, PostgreSQL (≥14), Redis (≥6) and Temporal — [Postiz system requirements](https://docs.postiz.com/installation/system-requirements); [Postiz self-host overview](https://docs.postiz.com/self-host/installation/overview)
- Mintlify-hosted Postiz guides list a higher minimum (4 GB RAM, 2 cores, 20 GB disk; 8 GB recommended for production) — [Mintlify Postiz self-hosting](https://www.mintlify.com/gitroomhq/postiz-app/self-hosting/overview); [Mintlify installation](https://www.mintlify.com/gitroomhq/postiz-app/installation)
- Self-hosted Postiz cannot use Postiz's pre-approved hosted apps. You must create your own developer app on each network and supply its keys as environment variables: `X_API_KEY`/`X_API_SECRET`, `LINKEDIN_CLIENT_ID`/`LINKEDIN_CLIENT_SECRET` (needs the "Share on LinkedIn" and "Sign In with LinkedIn" products), and `FACEBOOK_APP_ID`/`FACEBOOK_APP_SECRET` (shared by Facebook and Instagram). Instagram also needs a Facebook Business Page linked to the account. Only the networks you configure appear in the app — [Postiz providers overview](https://docs.postiz.com/self-host/providers/overview); [Postiz configuration reference](https://docs.postiz.com/self-host/configuration/reference); [Mintlify env vars](https://www.mintlify.com/gitroomhq/postiz-app/self-hosting/environment-variables)
- Railway has one-click Postiz deploy templates — [Railway: deploy Postiz](https://railway.com/deploy/deploy-postiz.md)

**AGPL-3.0 obligations (relevant to path B)**
- AGPL §13 is triggered when you modify the program and users interact with your modified version over a network. You must then prominently offer those users the Corresponding Source, free of charge, from a network server. Running an unmodified server generally does not trigger §13 — [GNU AGPL text (gnu.org)](https://gnu.org/l/agpl); [Kyle Mitchell, "Reading AGPL"](https://writing.kemitchell.com/2021/01/24/Reading-AGPL); [Safeguard: AGPL network clause](https://safeguard.sh/resources/blog/agpl-network-clause-saas-obligation)
- Whether separate components that talk over HTTP or a DB protocol form "one work" is less settled, and legal review is advised for edge cases — [Safeguard](https://safeguard.sh/resources/blog/agpl-network-clause-saas-obligation); [FOSSA interview with Heather Meeker](https://fossa.com/blog/oss-license-compliance-expert-heather-meeker-agpl/)
- Trademark analogy: OnlyOffice's AGPL grant adds a logo-retention clause while withholding trademark rights. A 2026 legal opinion argues this makes a compliant rebranded fork legally fraught. Code licence and trademark rights are separate questions — [ie-forum.nl opinion, 2026-04-14](https://ie-forum.nl/documents/2026-04-14-itenrecht-nl-opinion-agplv3-logo-trap-4f02b5e1-30e9-483f-9b85-0afc90791dce.pdf); [Nextcloud on Euro-Office licence compliance](https://nextcloud.com/de/blog/euro-office-license-compliance-and-what-open-source-means/)
- AGPL also covers software offered over a network, which "blocks most closed SaaS wrappers" — [ideaproof.io AGPL summary (third-party)](https://ideaproof.io/open-source/licence/agpl)

**Platform-access realities that apply to every path**
- Meta: Instagram publishing needs `instagram_business_content_publish` (Instagram Login) or `instagram_content_publish` (Facebook Login). An app that isn't automatically granted Advanced Access must pass App Review: a usage description, a screencast, and step-by-step reviewer login instructions — [Meta: App Review for Instagram API](https://developers.facebook.com/docs/instagram-platform/app-review); [Meta permissions reference](https://developers.facebook.com/docs/permissions); [Meta App Review submission guide](https://developers.facebook.com/docs/resp-plat-initiatives/individual-processes/app-review/submission-guide)
- Business Verification is required for Advanced Access, and also when app users have no role on the app. An app must be connected to a verified business before it can be published — [Meta Instagram Platform app review](https://developers.facebook.com/documentation/instagram-platform/app-review); [Meta App Review FAQs](https://developers.facebook.com/documentation/resp-plat-initiatives/appreview/FAQs)
- A developer reported Business Verification stuck "in review" for more than 10 days, which blocked App Review because the required API test call needs Advanced Access. Meta's own FAQ says verification takes "a few days", depending on documentation quality — [Meta community forum thread](https://communityforums.atmeta.com/questions-and-discussions-26/business-verification-in-review-10-days-blocking-app-review-submission-177498)
- X API is now pay-per-use with prepaid credits. Post: Create costs $0.015 per request, and **Post: Create with a URL costs $0.20 per request**. Pay-per-use accounts are capped at 3M post reads per month — [X API pricing (docs.x.com)](https://docs.x.com/x-api/getting-started/pricing); [X pricing (Spanish page)](https://docs.x.com/es/x-api/getting-started/pricing). Third-party reporting says legacy $200/month Basic subscribers were migrated after 1 June 2026 — [bundle.social](https://bundle.social/blog/x-api-pricing-2026-costs-limits); [Gigazine](https://gigazine.net/gsc_news/en/20260209-x-api-pay-per-use)

### Inferences
- **Path A: self-host Postiz unmodified for personal or agency use.** Cost is about ₹700–1,000/month for a 4–8 GB VPS (Q2). With Claude Code doing the work (Docker Compose, DNS, HTTPS, env vars), setup is realistically 1–3 days. Most of the friction is non-technical: creating developer apps on X, LinkedIn and Meta, and getting through Meta Business Verification and App Review, which can take weeks. There is no AGPL publication duty while unmodified. Difficulty for a non-coder: **low to moderate.**
- **Path B: fork, rebrand and resell as hosted.** You must publish your full modified source to every user of your hosted service (§13). Competitors could take your improvements. You must remove or replace "Postiz" branding. I found no Postiz trademark policy, so treat the name and logo as off-limits until the policy is checked. You also need to keep merging upstream changes in a large NestJS/Next.js/Temporal monorepo, and you face Postiz's own cloud at $23–99/month. The realistic differentiator is India-specific: INR/UPI billing, Hindi or regional-language AI captions, WhatsApp-first UX, and agency white-label. Time to launch is 2–6 weeks. Ongoing maintenance difficulty: **moderate to high.**
- **Path C: build a new, simpler niche app** (e.g., Next.js + Postgres + a job queue such as BullMQ/Redis or a Postgres-based queue, plus Claude/OpenAI/Gemini APIs). You own the code with no AGPL constraint. Supporting 2–3 networks (e.g., Instagram, Facebook Pages, LinkedIn) keeps scope manageable. The hardest parts are OAuth flows, platform app reviews, media upload quirks and reliable scheduling, not the AI. With Claude Code, an MVP for 2–3 platforms is plausibly 4–12 weeks for a non-coder. That is my estimate; I found no source for it. Difficulty: **moderate to high.**
- **Path D: service business (agency) first.** This brings revenue from the first client. It validates which niche and features local businesses pay for. Domestic clients can pay by UPI or Razorpay, and GST registration isn't needed below ₹20 lakh turnover (Q5). Tooling is just Path A plus LLM API keys, so the tech difficulty is **lowest**. This is the best fit for a non-technical founder before committing to C.
- **X is a cost trap for any hosted scheduler.** If the SaaS posts through its own X app, every link post costs $0.20. You would need to pass X costs through, cap X posts per plan, or have users bring their own X API keys.

### Gaps
- I could not read Postiz's LICENSE/NOTICE files or any trademark policy directly (the repo was not attached and docs.postiz.com fetches were blocked). Whether "Postiz" is a registered trademark is unverified.
- I found no source quantifying realistic build time for a non-coder using Claude Code. The timelines above are my estimates.
- I did not research YouTube (Google OAuth verification), TikTok (Content Posting API audit) or LinkedIn's Community Management API approval requirements. These affect paths B and C.

---

## Q2. Hosting: VPS and PaaS prices reachable from India, Postiz specs, managed DB/Redis, media storage, domain, email

### Takeaway
A single 4–8 GB VPS (Hetzner CX23 at about €5.49–5.99, or Hostinger India KVM 2 with 8 GB at ₹799 promo / ₹1,199 renewal plus 18% GST) runs Postiz or an MVP for about ₹650–1,400/month. Cloudflare R2 (10 GB free, $0.015/GB-month after, zero egress) handles media. Resend or Brevo free tiers cover email at the start. A .com domain costs about $10.44–11.17/year at cost price. Vercel suits a from-scratch Next.js front end but not Postiz's long-running workers.

### Cited Findings
**VPS**
- **Hetzner:** After the 15 June 2026 price adjustment, the CX23 (2 vCPU / 4 GB / 40 GB) is €5.49/month and the ARM CAX11 is €5.99/month. Other sources say add €0.50 for IPv4, i.e., CX23 €5.99 and CAX11 €6.49 — [Hetzner price adjustment (official)](https://docs.hetzner.com/general/infrastructure-and-availability/price-adjustment/); [Better Stack Hetzner review 2026](https://betterstack.com/community/guides/web-servers/hetzner-cloud-review/); [Northflank on Hetzner price increases](https://northflank.com/blog/hetzner-cloud-server-price-increases); [Bitdoze Hetzner pricing 2026](https://www.bitdoze.com/hetzner-cloud-cost-optimized-plans/)
- Hetzner raised prices by up to 37% from 1 April 2026, and again later in 2026 ("up to 200 percent" on some items, per heise) — [Tom's Hardware](https://www.tomshardware.com/tech-industry/hetzner-to-raise-prices-by-up-to-37-percent-from-april-1); [heise](https://heise.de/-11333037)
- **Availability warning:** Bitdoze reports that all eight Hetzner Cost-Optimized plans (CX23–CX53, CAX11–CAX41) showed a disabled "Create" button on 2 Sep, 8 Sep, 13 Oct and 20 Oct 2026. Whether they are orderable now is unconfirmed — [Bitdoze](https://www.bitdoze.com/hetzner-cloud-cost-optimized-plans/); [Hetzner cost-optimized page](https://www.hetzner.com/cloud/cost-optimized)
- **Hostinger India:** KVM 2 has 2 vCPU, 8 GB RAM and 100 GB NVMe. It is about ₹799/month on a promotional first term (billed upfront, no month-to-month at the promo price) and renews at about ₹1,199/month. Prices exclude 18% GST — [Hostinger India VPS pricing](https://www.hostinger.com/in/pricing/vps-hosting); [Zoutons, Aug 2026](https://zoutons.com/news/hostinger-vps-hosting-price-india-2026); [Findstack: best VPS India](https://findstack.com/resources/best-vps-hosting-india); [HostAdvice: Hostinger India pricing](https://hostadvice.com/hosting-company/hostinger-reviews/hostinger-india-pricing/)
- **DigitalOcean:** Has a Bangalore (BLR1) region with single global pricing. A third-party listing dated 3 Nov 2026 shows Bangalore Basic Droplets from $4/month (512 MB) and $6/month (1 GB), and 2 GB at $14–21 — [DigitalOcean BLR1 blog](https://www.digitalocean.com/blog/introducing-our-bangalore-region-blr1); [DigitalOcean Droplet pricing](https://www.digitalocean.com/pricing/droplets); [vpspricetracker (third-party)](https://vpspricetracker.com/blog/13/Alternatives_to_DigitalOcean_Droplets_in_India)
- **AWS Lightsail:** The Linux 4 GB bundle is $24/month (2 vCPU, 80 GB SSD, 3–4 TB transfer; the sources differ). Mumbai-region bundles include **lower data-transfer allowances** — [AWS Lightsail pricing](https://aws.amazon.com/lightsail/pricing); [Lightsail bundles doc](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-bundles.html)

**PaaS**
- **Railway:** Hobby $5/month and Pro $20/month, both usage minimums with metered usage above them — [Railway pricing plans](https://docs.railway.com/reference/pricing/plans); [Orb: how Railway prices](https://www.withorb.com/pricing-atlas/railway)
- **Render:** Starter web service $7/month (512 MB / 0.5 CPU). Basic-256mb Postgres $6/month. Workspace plans: Hobby $0, Pro $25, Scale $499 — [DEV: Vercel alternatives 2026](https://dev.to/devtoolpicks/best-vercel-alternatives-for-indie-hackers-in-2026-honest-picks-4hop); [devtoolpicks: Railway alternatives](https://devtoolpicks.com/blog/railway-alternatives-priced)
- **Vercel Pro:** $20/month per seat, $0.10/GB egress (from a May 2026 roundup; not confirmed on Vercel's own page) — [DEV: Vercel alternatives 2026](https://dev.to/devtoolpicks/best-vercel-alternatives-for-indie-hackers-in-2026-honest-picks-4hop)

**Managed Postgres / Redis free tiers** (third-party compilations)
- **Supabase free:** 500 MB DB, 1 GB file storage, 5 GB bandwidth, 50k MAU, 2 projects. Projects pause after 1 week of inactivity — [DEV: Supabase free tier limits 2026](https://dev.to/mahdi_benrhouma_fe1c6005/supabase-free-tier-limits-in-2026-what-you-actually-get-and-when-you-will-hit-them-4mhe); [automationatlas](https://automationatlas.io/answers/supabase-free-tier-limits-2026/)
- **Neon free:** 0.5 GB per project and 100 projects (restructured Jan 2026). One source conflicts and cites 5 GB — [Neon: Neon vs Supabase free plan](https://neon.com/guides/neon-vs-supabase-free-plan); [agentdeals Neon caution](https://agentdeals.dev/vendor/neon)
- **Upstash Redis free:** about 256 MB of data and 500K commands per month — [MarkTechPost, May 2026](https://www.marktechpost.com/2026/05/19/upstash-for-redis-vs-supabase-vs-neon-which-one-fits-vibe-coding-workflows-in-2026/); [agentdeals DB free-tier comparison](https://agentdeals.dev/database-free-tier-comparison-2026)

**Media storage**
- **Cloudflare R2:** 10 GB-month of Standard storage free, plus 1M Class A and 10M Class B operations per month. Standard storage is $0.015/GB-month beyond that. **No egress charges.** Infrequent Access has a $0.01/GB retrieval fee — [Cloudflare R2 pricing](https://developers.cloudflare.com/r2/pricing); [Cloudflare R2 product page](https://www.cloudflare.com/developer-platform/r2/)

**Domain**
- **Cloudflare Registrar:** Sells .com at cost with no markup. Quoted at $10.44 (the $10.26 Verisign wholesale price plus a $0.18 ICANN fee), or $11.17 per a 17 Nov 2026 tracker, with renewals at the same price — [Cloudflare: buy .com domains](https://www.cloudflare.com/application-services/products/registrar/buy-com-domains); [domainoffer.net, Nov 2026](https://domainoffer.net/tld/com/cloudflare); [DEV: registrars 2026](https://dev.to/devtoolpicks/best-domain-registrars-for-indie-hackers-in-2026-cloudflare-vs-porkbun-vs-namecheap-2ebm)

**Transactional email**
- **Resend free:** 100 emails/day, about 3,000/month. Paid plans start at $20/month for 50,000 emails — [Resend pricing docs](https://resend.com/docs/knowledge-base/what-is-resend-pricing); [Resend new free tier](https://resend.com/blog/new-free-tier.md); [Resend pricing](https://resend.com/pricing.md)
- **Brevo free:** 300 emails/day with unlimited contacts. Paid plans start at $9/month for 5,000 emails — [Brevo vs Resend (Brevo)](https://www.brevo.com/resend/); [DEV: Brevo pricing 2026](https://dev.to/techsifted/brevo-pricing-2026-every-plan-explained-with-the-hidden-costs-4oe3)

### Inferences
- **Recommended starting box:** Hetzner CX23 at about €5.49–5.99 (≈ ₹590–650) if new orders are possible. Otherwise Hostinger India KVM 2 at ₹799 + 18% GST ≈ ₹943/month on promo, renewing at about ₹1,415/month incl. GST. Hostinger bills in INR (UPI, GST invoice), which helps with input-tax credit once GST-registered. Its 8 GB matches Postiz's "recommended" spec.
- **Vercel suits path C's front end only.** Postiz (and any scheduler) needs always-on workers, Redis and Temporal or a queue. A VPS, Railway or Render fits that better than serverless.
- **Media costs stay trivial at small scale because R2 has zero egress.** 100 GB costs about $1.35/month (≈ ₹126). 1 TB costs about $14.85/month (≈ ₹1,381).
- **.in domain:** roughly ₹500–1,000/year (my estimate; not sourced). Indian registrars add 18% GST.

### Gaps
- No verified prices for larger Hetzner plans (CX33/CX43), DigitalOcean 4 GB Droplets, DigitalOcean Managed Postgres, a Mumbai-specific Lightsail price, or paid Neon/Supabase/Upstash tiers.
- No sourced .in domain price.
- Hetzner's location list (e.g., whether a Singapore region is available to Indian customers) and its ID-verification requirements for Indian sign-ups were not checked.

---

## Q3. LLM and generative-AI costs (Nov 2026) and cost per generated post

### Takeaway
Text is nearly free with the small models: Claude Haiku 5.5 is $0.10/$0.50 per million tokens, and GPT-5 nano is $0.05/$0.40. Even Claude Sonnet 5.5 ($2/$10) costs about ₹1–2 per post. **Images dominate cost:** FLUX.1 schnell is about $0.003 per image (≈ ₹0.28), mid-quality GPT Image about $0.03–0.05, and Gemini 3 Pro Image about $0.134. A budget text+image post costs about **₹0.3–0.5**, a mid-tier one about **₹4–5**, and a premium one about **₹14–15**.

### Cited Findings
**Anthropic Claude API** (official page, fetched in full)
| Model | Input $/MTok | Output $/MTok | Cache hit $/MTok | Batch (50% off) in/out |
|---|---|---|---|---|
| Claude Opus 5.5 | 4 | 20 | 0.20 | 2 / 10 |
| Claude Sonnet 5.5 | 2 | 10 | 0.10 | 1 / 5 |
| Claude Sonnet 5 | 2 | 10 | 0.20 | 1 / 5 |
| Claude Haiku 5.5 (prompts ≤100K tokens) | 0.10 | 0.50 | 0.01 | 0.05 / 0.25 |
| Claude Haiku 5.5 (prompts >100K tokens) | 0.50 | 2.50 | 0.05 | 0.25 / 1.25 |
| Claude Haiku 4.5 | 1 | 5 | 0.10 | 0.50 / 2.50 |
| Claude Fable 5.2 (top tier) | 8 | 40 | 0.20 | 4 / 20 |
— [Anthropic pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- More from the same page: the Batch API gives a 50% discount, and web search costs $10 per 1,000 searches. Claude 4.7-and-later models use a tokenizer that produces about 30% more tokens for the same text. New users get free credits to test. All payments are in USD by card — [Anthropic pricing](https://platform.claude.com/docs/en/about-claude/pricing)

**OpenAI**
- GPT-5 nano: $0.05 input / $0.005 cached / $0.40 output per MTok — [OpenAI GPT-5 nano model page](https://developers.openai.com/api/docs/models/gpt-5-nano)
- GPT-5 mini: $0.25 input / $2.00 output, marked **deprecated** on the official page. Newer GPT-5.4 mini is listed at $0.75 input and GPT-5.4 nano at $0.20 input (output prices not captured) — [OpenAI GPT-5 mini model page](https://developers.openai.com/api/docs/models/gpt-5-mini); [OpenAI pricing](https://developers.openai.com/api/docs/pricing)
- GPT Image models are billed per token, not per image. gpt-image-1.5 at 1024×1024 is about $0.009 (low), $0.034 (medium) and $0.133 (high); non-square sizes cost about 1.5×. gpt-image-1-mini starts at about $0.005/image — [PricePerToken (aggregator)](https://pricepertoken.com/gpt-image-pricing)
- gpt-image-2: $8 input / $2 cached / $30 output per 1M image tokens. A medium 1024² image is about $0.053 standard or $0.0265 via Batch — [aipricing.guru (aggregator)](https://www.aipricing.guru/models/gpt-image-2/)
- One aggregator says gpt-image-1 retired on 2026-10-23, with gpt-image-1.5 and gpt-image-1-mini retiring on 2026-12-01. This is single-source and unverified — [PricePerToken](https://pricepertoken.com/gpt-image-pricing)

**Google Gemini**
- Gemini 3.1 Flash-Lite: $0.25 input (text/image/video) / $1.50 output per MTok; audio input $0.50 — [Google blog: Gemini 3.1 Flash-Lite](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-1-flash-lite/); [Gemini API pricing](https://ai.google.dev/gemini-api/docs/pricing)
- Free tier: the Gemini API's free tier has lower rate limits, and Google AI Studio is free to use. Text Flash models have a free tier; the current Flash Image models do not — [Gemini API pricing](https://ai.google.dev/gemini-api/docs/pricing)
- Gemini 3.1 Flash Image (preview): image output is $60/MTok, about **$0.067 per 1K image**, with no free tier. Gemini 3 Pro Image (preview): $120/MTok, about **$0.134 per 1K/2K image** — [Gemini API pricing](https://ai.google.dev/gemini-api/docs/pricing)
- **Conflicting data:** Gemini 3 Flash is quoted at $0.50/$3 (Vertex) in one source and $0.25/$1.50 in another. The search extracts also showed other Flash version names with introductory pricing ($0.75/$3.75 through 31 Dec 2026) that I could not verify — [Vertex AI pricing](https://cloud.google.com/vertex-ai/generative-ai/pricing); [cloudprice.net](https://cloudprice.net/models/google-gemini-3-flash-batch?priceUnit=1m)

**Open image models**
- FLUX.1 [schnell]: $0.003 per megapixel on fal.ai (rounded up to the nearest MP), or $3 per 1,000 images on Replicate — [fal.ai FLUX](https://fal.ai/models/fal-ai/flux); [fal FLUX.1 schnell](https://fal.ai/models/fal-ai/flux-1/schnell/llms.txt); [Replicate pricing summary (modelslab)](https://modelslab.com/replicate-pricing.md). Older third-party figures: $0.003–0.005 per image — [DEV: Flux pricing 2026](https://dev.to/techsifted/flux-ai-pricing-2026-api-costs-hosted-platform-rates-and-free-options-1ol1)

**The founder's own coding tool**
- Claude Max costs $100/month (Max 5x, web price) or $200/month (Max 20x). Claude Code is included in Pro, Max and Team plans; there is no separate Claude Code subscription — [Anthropic support: Max plan](https://support.claude.com/en/articles/11049741); [Anthropic: Max plan](https://anthropic.com/news/max-plan). Pro is $20/month — [morphllm (third-party)](https://www.morphllm.com/claude-code-pro)

### Inferences
**Cost per post**, assuming about 2,000 input tokens (system prompt, brand voice, brief) and 500 visible output tokens:
| Model | Text cost per post | INR |
|---|---|---|
| Claude Haiku 5.5 | $0.00045 | ₹0.04 |
| GPT-5 nano | $0.0003 | ₹0.03 |
| Gemini 3.1 Flash-Lite | $0.00125 | ₹0.12 |
| Claude Sonnet 5.5 | $0.009; ≈ $0.019 if ~1,500 output tokens incl. thinking | ₹0.84–1.77 |
| Claude Opus 5.5 | $0.018; ≈ $0.038 incl. thinking | ₹1.7–3.5 |

- Per Anthropic's Claude API developer reference bundled with Claude Code, adaptive thinking is on by default on the 5.x models and cannot be disabled on Opus 5.5. Thinking tokens bill as output, hence the "incl. thinking" figures above. Prompt caching of the fixed system/brand prompt (cache hits at 0.05–0.1× input) cuts input cost further.

**Text + one image per post:**
| Tier | Mix | USD | INR |
|---|---|---|---|
| Budget | Haiku 5.5 + FLUX schnell | ≈ $0.0035 | ₹0.32 |
| Mid | Sonnet 5.5 + gpt-image-1.5 medium | ≈ $0.043–0.053 | ₹4.0–4.9 |
| Mid (Google) | Gemini Flash-Lite + Gemini 3.1 Flash Image | ≈ $0.068 | ₹6.3 |
| Premium | Opus 5.5 + Gemini 3 Pro Image | ≈ $0.15–0.17 | ₹14–16 |

**Per-user AI cost at 60 AI-written posts and 30 AI images per month:**
- Budget: ≈ $0.12 per user per month (₹11)
- Mid: ≈ $1.6–2.2 per user per month (₹145–200)

**Other implications:**
- Plan-level AI credit caps are a good idea, as Postiz does on its cloud plans. A budget or mid mix keeps AI below 10–15% of a $10–15 subscription.
- Batch APIs (50% off) fit scheduled, non-urgent bulk generation, such as drafting next week's calendar overnight.

### Gaps
- Official OpenAI and Google pricing pages could not be fetched, so the GPT Image, Gemini Flash and Gemini image figures come from search extracts and aggregators. Gemini model naming and versions were inconsistent in the results.
- GPT-5.4 mini/nano output prices were not captured.
- I did not check Claude Pro's price on claude.com directly or its annual pricing (sources conflict).

---

## Q4. MCP (Model Context Protocol): what it is and how a scheduler exposes an MCP server

### Takeaway
MCP is an open standard that lets AI apps such as Claude and ChatGPT call tools in other software. In plain terms it is a "USB port for AI". Postiz already ships a hosted MCP server, so users can tell Claude or ChatGPT to "schedule this post". A new app can build one by wrapping its own REST API in a few MCP tools with the official TypeScript SDK over the Streamable HTTP transport.

### Cited Findings
- MCP is "an open standard that connects AI applications to the systems where your data and tools live". The official TypeScript SDK runs on Node.js, Bun and Deno — [MCP TypeScript SDK docs](https://ts.sdk.modelcontextprotocol.io/)
- Transports: Streamable HTTP is recommended for remote servers; stdio is for local child-process servers; HTTP+SSE is kept only for backward compatibility. The v1 package is `@modelcontextprotocol/sdk` (zod peer dependency). v2 splits into `@modelcontextprotocol/server` and `@modelcontextprotocol/client` and implements the 2026-07-28 spec, though some pages still call v2 beta — [MCP TS SDK v2](https://ts.sdk.modelcontextprotocol.io/v2/); [MCP SDK v1 README (unpkg)](https://app.unpkg.com/@modelcontextprotocol/sdk@1.29.0/files/README.md)
- Postiz's MCP server lets Claude, ChatGPT, Cursor, Codex and any MCP client schedule and publish to 30+ platforms — [Postiz MCP page](https://postiz.com/mcp)
- Setup:
  - Postiz runs a hosted endpoint with OAuth sign-in (no API key needed).
  - In Claude Code, adding it is one command.
  - In ChatGPT, you add a custom connector with the server URL, or install the official plugin.
  - API-key auth also works, with keys from Settings > Developers > Public API, passed in the URL or as a Bearer token.
  - Self-hosters point the endpoint at their own backend URL.
  — [Postiz MCP docs](https://docs.postiz.com/mcp/introduction.md); [postiz llms-full](https://postiz.com/llms-full.txt)
- Main Postiz MCP tools are schedule/draft/publish, an image generator and a video generator. Tool counts differ across sources (8, 11 or 14), and comment replies are reportedly not exposed — [mcpservers.org listing](https://mcpservers.org/servers/postiz-mcp); [Composio Postiz MCP](https://composio.dev/toolkits/postiz_mcp)
- Postiz also has a documented public API, and OAuth tokens (prefixed `pos_`) work like API keys — [Postiz MCP docs](https://docs.postiz.com/mcp/introduction.md)

### Inferences
- **Basic build for a new app (path C):** expose 4–6 tools (`list_channels`, `create_draft`, `schedule_post`, `list_scheduled`, `generate_caption`, `upload_media`) that call the app's existing API, served over Streamable HTTP at e.g. `https://app.example.com/mcp`. With API-key auth this is roughly **2–5 days** of Claude Code work once the REST API exists.
- **OAuth version:** needed so users can add it as a one-click Claude or ChatGPT connector without pasting keys. This is plausibly another **1–2 weeks** including testing. These estimates are mine; I found no source for them.
- **Path A/B:** if you self-host Postiz, you get MCP for free by pointing it at your own backend.
- **Selling point:** "Schedule from Claude/ChatGPT" is now table stakes for AI-native schedulers, since Postiz already markets it.

### Gaps
- No authoritative source on build effort or on ChatGPT connector or Claude directory listing/review requirements in Nov 2026.

---

## Q5. Payments in India: Razorpay, Stripe India, Lemon Squeezy/Paddle/Dodo; GST thresholds and export of services

### Takeaway
- **Domestic customers:** Razorpay works for an individual or proprietor with PAN and bank details. International cards cost 3% + GST.
- **Global customers:** Stripe India is invite-only, doesn't support individuals for international payments, and needs an IEC. Lemon Squeezy reportedly closed new sign-ups in Nov 2026. A Merchant of Record such as **Dodo Payments** (about 4% + $0.40) or **Paddle** (5% + $0.50) is the practical route because it also handles foreign sales tax and VAT.
- **GST:** Service suppliers are exempt from registration up to ₹20 lakh turnover, but many practitioners advise exporters to register and file an LUT to zero-rate exports. Have a CA confirm.

### Cited Findings
**Razorpay**
- India pricing: international cards 3% + GST; international bank transfers 1% + GST. A 0% platform-fee offer for new merchants excludes international transactions — [Razorpay pricing (IN)](https://razorpay.com/pricing/?preferred-country=IN); [Razorpay: accept international payments](https://razorpay.com/accept-international-payments)
- A Razorpay page describes subscriptions as a 2% gateway fee + 0.99% subscription fee + GST. This could not be confirmed against the official rate card — [Razorpay blog: international subscriptions India](https://razorpay.com/blog/international-subscriptions-india/); [Razorpay Subscriptions](https://razorpay.com/subscriptions/)
- Eligible accounts can charge international cards in supported currencies through Subscriptions, with **settlement in INR**. UPI AutoPay does not support international currencies — [Razorpay blog: international subscriptions](https://razorpay.com/blog/international-subscriptions-india/)
- **KYC for an individual/unregistered business:** personal PAN (identity is auto-fetched via CKYC; otherwise PAN and mobile number), bank account and IFSC, and business details. A GST certificate is not mandatory below ₹20 lakh annual turnover, though the "no-GST route" doesn't waive any GST obligation you actually have — [Razorpay: business types KYC documents](https://razorpay.com/docs/payments/business-types-kyc-documents/); [Razorpay payments FAQs](https://razorpay.com/docs/payments/faqs?preferred-country=IN); [Razorpay blog: minimum documents](https://razorpay.com/blog/minimum-documents-payment-gateway-onboarding-india/)
- **Sole proprietorship:** requires two business proofs, e.g., Udyam/MSME certificate — [Razorpay KYC documents](https://razorpay.com/docs/payments/business-types-kyc-documents/)

**Stripe India**
- New Indian businesses must request an invite (since May 2024) and cannot sign up on the website. Existing accounts continue to be supported — [Stripe: moving to invite-only in India](https://support.stripe.com/questions/moving-to-invite-only-in-india); [Stripe: how to open an account in India](https://support.stripe.com/questions/how-can-i-open-a-stripe-account-in-india)
- From 1 Jan 2026, revised RBI Payment Aggregator guidelines require live video-KYC liveness checks for new Stripe India users — [Stripe: video KYC for India onboarding](https://support.stripe.com/questions/video-kyc-for-india-onboarding)
- International payments from India require a valid Import Export Code (IEC) and completing "Accepting International Transactions". Each account gets one purpose code, payouts are in INR, and **Stripe does not support Individuals** for international payments — [Stripe docs: India exports](https://docs.stripe.com/india-exports); [Stripe: accepting international payments from India](https://support.stripe.com/questions/accepting-international-payments-from-stripe-accounts-in-india)

**Merchants of Record (MoR)**
- **Dodo Payments:** India-based MoR that becomes the legal seller and calculates, collects and remits taxes. Marketing lists 4% + $0.40 per transaction. Other Dodo and third-party pages cite 4% + $0.15 (India domestic/UPI). Payouts to Indian merchants cost ₹5 each. Currency-conversion charges may apply on top, and an independent review notes user complaints of "high fees after you add up all the surcharges" — [Dodo pricing](https://dodopayments.com/pricing); [Dodo docs: fee structure](https://docs.dodopayments.com/miscellaneous/pricing-and-fee-structure); [Fungies: Dodo review 2026](https://fungies.io/dodo-payments-review-2026); [Dodo: merchant of record](https://dodopayments.com/meta/merchant-of-record)
- **Paddle:** fee about 5% + $0.50. India is not on Paddle's unsupported-country list, but payout currencies exclude INR. Payouts are monthly above a minimum threshold — [Winvesta: Paddle payouts to India](https://www.winvesta.in/blog/businesses/paddle-payouts-india-fees-timing-bank-options); [Dodo blog: Paddle vs Lemon Squeezy](https://dodopayments.com/blogs/paddle-vs-lemon-squeezy/)
- **Lemon Squeezy:** 5% + $0.50 base. Bank payouts to India route via Stripe (now invite-only in India). A third-party guide says it **closed new sign-ups on 16 Nov 2026 and will stop processing all payments on 31 Mar 2027**. That claim is single-source and needs confirming with Lemon Squeezy or Stripe — [Lemon Squeezy fees docs](https://docs.lemonsqueezy.com/help/getting-started/fees); [Lemon Squeezy: getting paid](https://docs.lemonsqueezy.com/help/getting-started/getting-paid); [Winvesta: Lemon Squeezy payouts to India](https://www.winvesta.in/blog/businesses/lemon-squeezy-payouts-india-paypal-bank-fees); [gauravtiwari.org: alternatives after shutdown](https://gauravtiwari.org/lemon-squeezy-alternatives/)
- Other options named for Indian SaaS: Dodo, Creem, Polar, Paddle, Freemius — [StartupTalky, 2026](https://startuptalky.com/lemonsqueezy-alternative-for-indian-saas-accepting-global-payments/)

**GST**
- Notification No. 10/2017–Integrated Tax (13 Oct 2017) exempts suppliers of **inter-State taxable services** with aggregate turnover up to **₹20 lakh** (₹10 lakh in special-category states) from registration — [TaxGuru summary](https://taxguru.in/?p=625827); [GSTZen copy of notification](https://gstzen.in/a/integrated-tax-notification-102017-seeks-to-exempt-persons-making-inter-state-supplies-of-taxable-services-from-registration-under-section-232.html); [TaxTMI forum](https://www.taxtmi.com/forum/issue?id=120746)
- **Conflict on exporters:** One view says small service exporters can operate unregistered until the ₹20 lakh threshold — [Razorpay blog: conditions for export of services](https://razorpay.com/blog/conditions-for-export-of-services-under-gst/). Other practitioners argue exports are inter-state supplies and registration is needed from the first export, citing a Dec 2017 government FAQ — [CAclubindia](https://www.caclubindia.com/forum/is-gst-registration-required-for-software-service-exports-596448.asp); [TaxTMI](https://www.taxtmi.com/forum/issue?id=117815)
- Exports are zero-rated if the five conditions of IGST Act §2(6) are met. To export without paying IGST, file a Letter of Undertaking (LUT, Form RFD-11) annually — [Tally: GST on SaaS exports](https://tallysolutions.com/gst/gst-software-saas-exports-international-clients/); [Patron Accounting: GST on SaaS exports LUT](https://www.patronaccounting.com/blog/gst-on-saas-exports-lut); [India Briefing: GST for SaaS](https://india-briefing.com/news/gst-compliance-for-saas-and-cloud-computing-in-india-explained-39021.html/)
- GST of 18% is added to hosting purchases, e.g., Hostinger's quoted prices — [Zoutons](https://zoutons.com/news/hostinger-vps-hosting-price-india-2026)

### Inferences
**Fee comparison on a $15/month subscription from a foreign customer:**
| Provider | Fee per sale | % of sale | Notes |
|---|---|---|---|
| Razorpay | ≈ $0.45 + 18% GST on fee ≈ $0.53, plus possibly a 0.99% subscription fee | ≈ 3.5–4.5% | Foreign VAT/sales-tax compliance stays with you |
| Dodo | 4% + $0.40 ≈ $1.00 | ≈ 6.7% | MoR handles global tax |
| Paddle | 5% + $0.50 ≈ $1.25 | ≈ 8.3% | MoR handles global tax |

- **Practical setup for a solo Indian founder:** Razorpay for Indian customers (INR, UPI, GST invoices). Dodo or Paddle for international customers. Avoid Lemon Squeezy (shutdown reports) and don't plan around Stripe (invite-only, no individuals, IEC).
- **GST trigger:** if the MoR's contracting entity is Indian (Dodo is India-based), the founder's supply to the MoR could be a domestic B2B supply rather than an export, which may change GST treatment. **Needs a CA's opinion.**
- **Domestic GST:** charging Indian customers once registered is commonly 18% on SaaS. Confirm with a CA.

### Gaps
- Razorpay's official subscription surcharge (0.99%?) was not confirmed. Whether individuals (vs. registered businesses) can onboard to Dodo or Paddle was not verified. The Lemon Squeezy shutdown claim was not verified with an official source.
- The exporter GST-registration question is genuinely contested. It needs CBIC/CGST §24 text or professional advice.

---

## Q6. Legal and business basics in India: entity choice, privacy policy and terms for platform reviews, DPDP Act 2023

### Takeaway
Start as a **sole proprietorship** (cheap, and Razorpay-compatible with Udyam plus PAN) to validate. Move to a **Private Limited** company once you need investors, ESOPs or limited liability. An LLP sits in between. Meta App Review requires Business Verification. The DPDP Rules were notified in Nov 2025, and the core data-fiduciary duties (notice/consent, security, data-principal rights) apply from **13 May 2027**, so build a consent flow, privacy policy and security practices now.

### Cited Findings
**Entity choice**
- **Sole proprietorship:** owner and business are the same legal person, with unlimited liability and low compliance. One filing platform lists it from ₹2,624+. It cannot issue equity, and FDI is not allowed — [eztax: compare business types](https://eztax.in/compare-business-types); [Razorpay Rize: LLP vs sole proprietorship](https://razorpay.com/rize/blogs/llp-vs-sole-proprietorship-in-india-key-differences-explained)
- **LLP:** separate legal entity with limited liability and annual Form 8 and Form 11 filings. Listed from ₹7,999+. Funding is mainly through banks/NBFCs. The weaker option for equity fundraising — [eztax](https://eztax.in/compare-business-types); [GUVI: sole prop vs LLP vs Pvt Ltd](https://www.guvi.in/blog/sole-proprietorship-vs-llp-vs-pvt-ltd/)
- **Private Limited:** recommended for tech/SaaS because of ESOPs, Startup India benefits and VC/PE fundraising. Board meetings are mandatory and compliance is the heaviest. Listed from ₹7,999+ — [eztax](https://eztax.in/compare-business-types); [Analytics Insight 2026 guide](https://www.analyticsinsight.net/business/which-business-structure-is-best-for-startups-in-india-2026-guide); [India Briefing: Pvt Ltd vs LLP vs OPC](https://www.india-briefing.com/news/choose-business-structure-india-private-ltd-llp-opc-39644.html)
- Stripe India does not support individuals for international payments, and Razorpay's sole-proprietor route needs two business proofs (e.g., Udyam) — [Stripe support](https://support.stripe.com/questions/accepting-international-payments-from-stripe-accounts-in-india); [Razorpay KYC docs](https://razorpay.com/docs/payments/business-types-kyc-documents/)

**Platform reviews**
- Meta App Review covers verification, app settings, allowed usage, data handling, data protection and reviewer instructions. Advanced Access needs Business Verification — [Meta App Review content](https://developers.facebook.com/documentation/resp-plat-initiatives/appreview/content); [Meta Instagram app review](https://developers.facebook.com/docs/instagram-platform/app-review)

**DPDP Act 2023 / DPDP Rules 2025**
- The rules were notified on 13 or 14 Nov 2025 (sources differ by a day).
- Rules 1, 2 and 17–21 took effect immediately. Rule 4 (Consent Manager registration) applies after 1 year.
- Rules 3, 5–16, 22 and 23 apply after **18 months, i.e., by 13 May 2027**. These cover data-fiduciary obligations, notice and consent, data-principal rights, reasonable security safeguards, children's data and cross-border transfers.
- The older SPDI Rules 2011 continue in the interim.
- The maximum penalty is up to **₹250 crore** for failing to maintain reasonable security safeguards.
— [PIB DPDP Rules document](https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/nov/doc20251117695301.pdf); [India Briefing](https://www.india-briefing.com/news/dpdp-rules-2025-india-data-protection-law-compliance-40769.html); [Bar & Bench roadmap](https://www.barandbench.com/law-firms/view-point/digital-personal-data-protection-rules-2025-a-practical-roadmap-for-data-fiduciaries-preparing-for-a-new-compliance-era); [AZB Partners](https://www.azbpartners.com/bank/update-indias-digital-personal-data-protection-framework-comes-into-effect/); [YourStory](https://yourstory.com/2025/11/digital-personal-data-protection-dpdp-rules-2025-rollout-over-18-months)

### Inferences
- **Entity path:** sole proprietorship plus Udyam registration (free) for paths D and A. Convert to a Private Limited when MRR justifies the compliance cost or a co-founder or investor joins.
- **Meta Business Verification:** a proprietorship with Udyam/GST documents and a business website/domain is usually what Meta asks for. Unverified, but consistent with the "quality of documentation" note in Meta's FAQ.
- **Documents to publish before any platform review:** a Privacy Policy, Terms of Service, a data-deletion instructions page or URL, and a contact page on your own domain. These are standard asks from Meta and Google OAuth reviews, but I did not verify Meta's exact wording this session.
- **DPDP design:** a scheduler stores OAuth tokens and customers' content, so it is a data fiduciary. Plan for clear notice and consent at sign-up, encryption of tokens at rest, a breach-response process, and account/data deletion on request, ahead of May 2027.

### Gaps
- I did not retrieve Meta's exact privacy-policy and data-deletion-callback requirements, Google's OAuth verification requirements for YouTube scopes, or TikTok's audit rules.
- Government incorporation fees (MCA SPICe+/FiLLiP) were not checked directly; the figures above are a filing platform's package prices.
- Whether a solo individual can pass Meta Business Verification without a registered entity was not verified.

---

## Q7. Every account, API key and service needed, with approximate monthly cost at 0 / 100 / 1,000 paying users

### Takeaway
At **0 users**, infrastructure costs about **₹1,500–2,500/month** (plus ₹1,860–9,300 for Claude Code). At **100 users** it is about **₹7,000–30,000/month**, and at **1,000 users** about **₹60,000–4 lakh/month**. The swing factors are the AI quality tier, how many X posts go through your own X app (link posts cost $0.20 each), and payment-processor fees (4–8% of revenue with an MoR).

### Cited Findings
(Unit prices are cited in Q2, Q3 and Q5; key ones are repeated here.)
- X API: $0.015 per post created, $0.20 per post with a URL — [docs.x.com pricing](https://docs.x.com/x-api/getting-started/pricing)
- Cloudflare R2: 10 GB free, then $0.015/GB-month, zero egress — [Cloudflare R2 pricing](https://developers.cloudflare.com/r2/pricing)
- Resend: free 100/day; $20/month for 50,000 emails — [Resend pricing](https://resend.com/docs/knowledge-base/what-is-resend-pricing)
- Claude Haiku 5.5: $0.10/$0.50 per MTok; Sonnet 5.5: $2/$10 — [Anthropic pricing](https://platform.claude.com/docs/en/about-claude/pricing)
- FLUX.1 schnell: $0.003/MP — [fal.ai](https://fal.ai/models/fal-ai/flux); gpt-image-1.5 medium: about $0.034 — [PricePerToken](https://pricepertoken.com/gpt-image-pricing)
- Hostinger KVM 2 (8 GB): ₹799 promo / ₹1,199 renewal plus 18% GST — [Zoutons](https://zoutons.com/news/hostinger-vps-hosting-price-india-2026); Hetzner CX23: €5.49–5.99 — [Better Stack](https://betterstack.com/community/guides/web-servers/hetzner-cloud-review/)
- Dodo: 4% + $0.40 — [Dodo pricing](https://dodopayments.com/pricing); Razorpay international cards: 3% + GST — [Razorpay pricing](https://razorpay.com/pricing/?preferred-country=IN)
- Claude Pro $20 / Max $100 per month — [morphllm](https://www.morphllm.com/claude-code-pro); [Anthropic support](https://support.claude.com/en/articles/11049741)

### Inferences

**Accounts, keys and services checklist** (cost shown where known):

*Build tooling*
- Claude Pro or Max for Claude Code: $20–100/month (₹1,860–9,300)
- GitHub account: free

*Infrastructure*
- VPS provider (Hetzner, Hostinger India, DigitalOcean BLR1 or Lightsail Mumbai)
- Domain registrar (Cloudflare Registrar for .com, or an Indian registrar for .in)
- Cloudflare account (DNS, R2 storage, R2 API keys)
- Transactional email (Resend or Brevo API key, plus SPF/DKIM DNS records)
- Optional managed DB/Redis (Neon/Supabase, Upstash) and uptime monitoring and backups

*AI*
- Anthropic Console API key
- OpenAI API key (optional; images)
- Google AI Studio / Gemini API key (free tier useful for prototyping)
- fal.ai or Replicate API key (cheap FLUX images)

*Social platforms* (a developer app on each; one per network for self-hosted Postiz)
- Meta for Developers app plus Meta Business Manager with Business Verification, App Review for Instagram/Facebook publishing permissions, and a Facebook Page linked to each Instagram Business account
- X Developer account with prepaid pay-per-use credits
- LinkedIn Developer app ("Share on LinkedIn" and "Sign In with LinkedIn")
- Optional: Google Cloud project for YouTube OAuth, TikTok for Developers, Pinterest, Threads, etc.

*Payments and compliance*
- Razorpay (PAN, bank, CKYC; Udyam if proprietorship)
- Dodo Payments or Paddle (international)
- GST registration plus annual LUT (when required or once exporting; see Q5)
- Udyam registration (free)
- PAN-linked current account (optional for a proprietorship)

*Legal pages on your domain*
- Privacy Policy, Terms, data-deletion page, refund policy (payment gateways usually ask for one)

**Cost model.** Assumptions per paying user per month: 60 AI captions, 30 AI images, 1 GB media, 20 emails, and 30 X posts sent via the platform's own X app. Excludes the founder's Claude subscription and payment fees.

| Line item | 0 users (build/test) | 100 paying users | 1,000 paying users |
|---|---|---|---|
| Servers | 1× 4–8 GB VPS: ₹650–950 | 1× 8–16 GB VPS + backups: ₹1,500–3,500 | 2–4 servers or a larger box + managed Postgres: ₹8,000–25,000 (estimate; large-plan prices not sourced) |
| Domain (.com, amortised) | ≈ ₹85 | ≈ ₹85 | ≈ ₹85 |
| Cloudflare R2 media | ₹0 (≤10 GB free) | 100 GB ≈ $1.35 ≈ ₹126 | 1 TB ≈ $14.85 ≈ ₹1,381 |
| Email | ₹0 (free tier) | ~2,000 emails: ₹0 | ~20,000 emails: Resend $20 ≈ ₹1,860 |
| AI, budget mix (Haiku 5.5 + FLUX) | ~$5 testing ≈ ₹465 | ≈ $12 ≈ ₹1,100 | ≈ $117 ≈ ₹10,900 |
| AI, mid mix (Sonnet 5.5 + gpt-image-1.5 medium) | ~$10 ≈ ₹930 | ≈ $156–216 ≈ ₹14,500–20,100 | ≈ $1,560–2,160 ≈ ₹1.45–2.0 lakh |
| X API (plain text posts) | ~$5 testing ≈ ₹465 | 3,000 × $0.015 = $45 ≈ ₹4,185 | 30,000 × $0.015 = $450 ≈ ₹41,850 |
| X API (if every post has a link) | — | 3,000 × $0.20 = $600 ≈ ₹55,800 | 30,000 × $0.20 = $6,000 ≈ ₹5.58 lakh |
| **Subtotal, budget AI + plain X posts** | **≈ ₹1,650–1,950** | **≈ ₹7,000–9,000** | **≈ ₹64,000–81,000** |
| **Subtotal, mid AI + plain X posts** | **≈ ₹2,100–2,400** | **≈ ₹20,400–28,000** | **≈ ₹2.0–2.7 lakh** |

**Payment fees, on top of the subtotals.** At an example price of $15/month:

| Users | Revenue | Dodo (≈ 6.7%) | Razorpay international (≈ 3.5%) |
|---|---|---|---|
| 100 | $1,500 ≈ ₹1.4 lakh | ≈ $100 ≈ ₹9,300 | ≈ $53 ≈ ₹4,900 |
| 1,000 | $15,000 ≈ ₹14 lakh | ≈ $1,000 ≈ ₹93,000 | ≈ $530 ≈ ₹49,000 |

**Gross margin:** with budget AI and X costs passed through or capped, infrastructure plus AI is about 5–7% of revenue at 100–1,000 users. Uncapped link posts to X through your own app could exceed revenue on low-priced plans. So make X opt-in with bring-your-own X keys, or cap and pass through X costs.

**Path D (agency) cost:** about the "0 users" column (₹1,650–2,400/month plus your Claude plan), while billing local clients ₹5,000–25,000/month each. The client fee range is an illustrative assumption, not sourced.

### Gaps
- Server costs at 1,000 users are estimates. I found no sourced price for larger VPS tiers or managed Postgres at that scale, and no load data for Postiz with many concurrent users and channels.
- Usage assumptions (60 posts, 30 images, 30 X posts per user per month) are illustrative and unsourced.
- The minimum X credit purchase, LinkedIn/Meta API costs (generally free, not verified this session) and the cost of Meta Business Verification documents were not researched.
