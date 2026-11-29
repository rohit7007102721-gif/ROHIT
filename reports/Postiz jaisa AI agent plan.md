# Pehle service bechiye, phir Postiz jaisa app banaiye

Seedha jawab: Postiz asli company hai, aur reel ka "1 CR+ per month" wala daava sach hai. Asli number to usse bhi bada hai. TrustMRR ek website hai jo startup ke Stripe account se seedha kamai padhti hai. Uske hisaab se late November 2026 mein Postiz ki **MRR $485,209 thi, yaani lagbhag ₹4.3–4.5 crore har mahine** ([TrustMRR](https://trustmrr.com/startup/postiz)). MRR ka matlab hai har mahine baar-baar aane wali subscription ki kamai. Lekin ye kamai hai, profit nahi. Aur ye bada uchhaal sirf 2026 mein aaya. Usse pehle lagbhag 18 mahine Postiz ₹1.5–20 lakh mahine par hi atka raha. Video jaisa "AI agent" do hisson se banta hai: ek dimaag (Claude ya ChatGPT), aur posting ki plumbing (scheduler aur har social platform ki approved API). Code main (Claude) likh sakta hoon. Asli deewar hai Meta, Google aur LinkedIn ke approvals, aur paying customers dhoondhna. Isliye meri salah hai ki Postiz ki global jagah ("AI agents ka posting tool") par seedhi takkar mat lijiye. Pehle 1–3 mahine Claude + Postiz se ek **Hindi-first social media service** chalaiye, sirf ek niche ke liye (jaise coaching institutes ya real estate agents). Saath-saath paperwork shuru kijiye (Udyam, domain, Meta Business Verification). Phir 3–6 mahine mein usi niche ke liye apna chhota app banaiye. Shuruaati kharcha lagbhag **₹3,000–14,000 mahina** hai. Build shuru karne ke liye mujhe aapse chaar tarah ki cheezein chahiye: faisle (niche, budget), documents (PAN, bank, Udyam), accounts (domain, Meta, Google, Claude) aur international payment wala card. Poori checklist aakhri section mein hai.

## Postiz ki ₹4.5 crore mahina kamai asli hai, par ye profit nahi

Postiz ek **social media scheduler** hai. Aap post likhte hain ya AI se banwate hain. Use ek calendar par rakhte hain. Post tay time par khud publish ho jaati hai. Iske source code mein **36 platforms ke connectors** hain, jaise Instagram, Facebook, YouTube, LinkedIn, X, Threads, Pinterest, Telegram, Discord, Bluesky aur TikTok. Website "30+" bolti hai ([GitHub provider folder](https://github.com/gitroomhq/postiz-app/tree/main/libraries/nestjs-libraries/src/integrations/social)). Isme AI se post likhna, AI images, AI videos, lambi video se chhote clips banana, team ke saath kaam, analytics aur "customer groups" (har client ko alag rakhna) bhi hain ([GitHub repo](https://github.com/gitroomhq/postiz-app)).

2026 mein Postiz ki asli khaasiyat bani: **AI agents ise chala sakte hain.** Claude Code, ChatGPT, Cursor aur OpenClaw jaise AI tools teen raaston se Postiz se judte hain. Pehla raasta hai ek hosted **MCP server**, jo OAuth login se chalta hai aur API key nahi maangta. Doosra hai ek **CLI aur "skill" file**. Teesra hai **public API** ([postiz-agent repo](https://github.com/gitroomhq/postiz-agent); [postiz.com/claude-code](https://postiz.com/claude-code)). MCP ek open standard hai jo AI apps ko doosre software ke tools chalane deta hai. Ise AI ke liye USB port samajhiye ([MCP TypeScript SDK docs](https://ts.sdk.modelcontextprotocol.io/)). OAuth woh "Login with Google/Facebook" wala system hai jisme password diye bina permission di jaati hai. Agent post plan aur schedule karta hai, aur insaan calendar par sab check karta hai ([postiz.com](https://postiz.com/)). Ek baat dhyaan dene wali hai: post likhne ki "samajh" Postiz ki nahi hoti, user ke apne Claude ya ChatGPT ki hoti hai. Postiz ka asli khazana hai **30+ platforms par approved apps aur bharosemand publishing**. Founder ne do mahine naye features rok kar sirf speed aur reliability theek ki, kyunki "agents flaky APIs bardasht nahi karte" ([Trends podcast](https://podcast.trends.vc/episodes/this-free-scheduler-earns-326k-month-from-ai-agents/transcript)).

Postiz **open source** hai, yaani iska code sabke liye khula hai. GitHub repo `gitroomhq/postiz-app` par **42.7k stars aur 8.2k forks** hain. License **AGPL-3.0** hai. Tech stack Next.js, NestJS, PostgreSQL, Redis aur Temporal hai ([GitHub repo](https://github.com/gitroomhq/postiz-app)). Cloud version ke chaar plan hain: **Standard $29, Team $39, Pro $49 aur Ultimate $99 mahina**. Ye 5, 10, 30 aur 100 channels dete hain. Har plan 7 din ke free trial se shuru hota hai, aur koi permanent free plan nahi hai ([pricing.ts](https://raw.githubusercontent.com/gitroomhq/postiz-app/main/libraries/nestjs-libraries/src/database/prisma/subscriptions/pricing.ts); [README](https://raw.githubusercontent.com/gitroomhq/postiz-app/main/README.md)). TrustMRR ke har snapshot mein ek subscription ki average kamai lagbhag **$34 mahina** aati hai. Matlab zyaadatar log $29–39 wale plan par hain.

Founder **Nevo David** Israel ke developer aur growth marketer hain, aur unke paas 10+ saal ka experience hai. Pehle unhone Novu naam ke open-source project ko GitHub par 20,000 stars tak pahunchaya tha. Wahan woh Growth Manager the, founder nahi ([Postiz author page](https://www.postiz.com/blog/author/nevodavid); [Village.ai profile](https://village.ai/person/nevo-david-Mjc1MDM4NzQ2)). Postiz July 2024 mein shuru hua ([TrustMRR](https://trustmrr.com/startup/postiz)). 20 November 2024 ko woh 898 upvotes ke saath Product Hunt par #1 bana ([PH leaderboard](https://www.producthunt.com/leaderboard/daily/2024/11/20)). Phir bhi 2025 tak kamai chhoti hi rahi. Bada mod early 2026 mein aaya. Nevo ne OpenClaw (ek AI agent tool) ke liye skill aur CLI banaya, aur 35 din mein MRR $20K se $66K ho gayi ([Profitable Founder](https://www.profitablefounder.xyz/blog/how-nevo-grew-postiz-to-66k-mrr-with-openclaw)). Kuch reports "no ads" kehti hain. Par doosri reports ke mutabik X par influencers ko paise dekar repost bhi karwaye gaye ([daily.dev](https://daily.dev/posts/the-marketing-playbook-behind-a-207k-month-saas-nevo-david-from-postiz-7w7e75jlr)).

| Tareekh | MRR (USD) | Rupees mein (₹93/$) | Source |
|---|---|---|---|
| Late 2024 | ~$1.6K | ~₹1.5 lakh | [Indie Hackers](https://www.indiehackers.com/post/i-built-a-social-media-scheduling-tool-and-open-sourced-it-currently-1-6k-mrr-172cb7b9d6) |
| Jan 2026 | ~$17K | ~₹16 lakh | [Trends](https://podcast.trends.vc/episodes/this-free-scheduler-earns-326k-month-from-ai-agents/transcript) |
| 8 Apr 2026 | $80K | ~₹74 lakh | [X @wickedguro](https://x.com/wickedguro/status/2041927209318039873) |
| 2 Jul 2026 | $145K | ~₹1.35 crore | [Superframeworks](https://superframeworks.com/case-study/postiz) |
| 31 Aug 2026 | $194,449 (5,718 subs) | ~₹1.8 crore | [Sofarbot](https://www.sofarbot.com/stories/postiz-nevo-david-191375-mrr-verified) |
| 24 Oct 2026 | $316,840 (founder ka daava) | ~₹2.95 crore | [X @wickedguro](https://x.com/wickedguro/status/2114100334557614146) |
| 29 Oct 2026 | $330,353 (9,686 subs) | ~₹3.07 crore | [IndieMakerList](https://indiemakerlist.com/revenue/postiz/) |
| ~28 Nov 2026 | **$485,209 (14,270 subs)** | **~₹4.5 crore** | [TrustMRR](https://trustmrr.com/startup/postiz) |

Reel ke number TrustMRR ke isi snapshot se milte hain: **MRR $485,209, pichhle 30 din ki kamai ~$533K, ab tak ki kul kamai ~$2.16M, aur 14,270 active subscriptions** ([TrustMRR](https://trustmrr.com/startup/postiz)). ₹88–93 per dollar par ye **₹4.3–4.5 crore mahina MRR** banta hai. Pichhle 30 din ki kamai ~₹4.7–5 crore hai, aur ab tak ki kul kamai ~₹19–20 crore. Yaani "1 CR+" sahi hai, balki reel ne asli number se 4–5 guna kam bataya. Number bharosemand bhi lagte hain. 24 October ko Nevo ne X par $316,840 bataya, aur usi din TrustMRR par $312,342 tha. Farq sirf 1.4% ka hai ([X @wickedguro](https://x.com/wickedguro/status/2114100334557614146); [RevRadar](https://x.com/AndriusMacikas/status/2114343648288485489)). TrustMRR khud kehta hai ki Whop (ek doosra billing platform) se aane wali kamai isme shaamil nahi hai. To asli number aur bhi bada hai.

Phir bhi chaar baatein yaad rakhiye. Pehli, **MRR kul kamai hai, profit nahi.** AI APIs, hosting, payment fees, influencers aur tax ka kharcha isi me se nikalta hai, aur profit ka koi public number nahi hai. Doosri, TrustMRR audit nahi hai. Woh sirf Stripe account mein aane wala paisa dikhata hai. Teesri, 29 October ($330K) se late November ($485K) tak ek mahine mein ~47% ka uchhaal aaya, jise kisi source ne samjhaya nahi. Chauthi, ₹1 crore mahina ka star Postiz ne June–July 2026 ke aas-paas hi paar kiya. Ek aur sabak bhi hai. 21 October 2026 ko Railway (Postiz ki hosting company) par hacking hui. Postiz ki keys leak ho gayin, aur use lagbhag 15–17 ghante band karna pada ([X shutdown post](https://x.com/wickedguro/status/2113015432974405658); [Railway incident report](https://blog.railway.com/p/incident-report-october-security-incident)). Ek note: research ke dauraan TrustMRR site seedhe nahi khul payi. Upar ke figures search results se liye gaye hain, isliye kahin quote karne se pehle live page dobara dekh lein.

## Video wala "AI agent" aadha Claude hai, aadha approved APIs

"Video jaisa AI agent" ke do matlab ho sakte hain, aur dono mein lagne wala time bilkul alag hai. Pehla matlab hai ek agent jo aapka ya aapke clients ka social media chalaye: post likhe, image banaye, schedule kare. Ye aap **kuch dino mein** use kar sakte hain. Postiz ka hosted MCP server Claude Code mein ek command se judta hai aur OAuth login se chal jaata hai ([postiz.com/claude-code](https://postiz.com/claude-code); [postiz.com/mcp](https://postiz.com/mcp)). Doosra matlab hai Postiz jaisa **product**, jo aap doosron ko subscription par bechein. Ye **mahino ka kaam** hai. Aur isme asli mehnat code mein nahi, platform approvals aur customers mein hai.

Ise banane ke chaar raaste hain. Neeche ki table research par based hai. Time aur difficulty ke figures researcher ke anumaan hain, kisi source ke nahi.

| Raasta | Matlab | Launch ka time | Non-coder ke liye mushkil | License (AGPL) ka jhanjhat |
|---|---|---|---|---|
| **A.** Postiz self-host, bina code badle | Apne server par Postiz chalao, apne ya agency clients ke liye | Setup 1–3 din; platform approvals mein hafte | Kam se madhyam | Nahi |
| **B.** Postiz fork + naya naam + bechna | Postiz ka code badal kar apne brand se SaaS | 2–6 hafte | Madhyam se zyada (lagataar maintenance) | Haan: saare badlav users ko dene honge; "Postiz" naam/logo nahi |
| **C.** Apna chhota niche app | Naya code, 2–3 platforms, ek niche | 4–12 hafte (anumaan) | Madhyam se zyada | Nahi, code poora aapka |
| **D.** Pehle agency/service | Clients ka social media aap sambhalein; tool A ya Postiz Cloud | Turant | Sabse kam | Nahi |

AGPL ko samajhna zaroori hai. AGPL ek open-source license hai. Iska code free hai, aap use chala sakte hain aur paid service bhi bana sakte hain. Lekin **agar aap code badal kar logon ko internet par service dete hain, to apna poora badla hua code un users ko dena padega.** Ye license ka Section 13 hai ([GNU AGPL-3.0 text](https://www.gnu.org/licenses/agpl-3.0.html)). Bina badle server chalane par ye shart aam taur par lagu nahi hoti ([Kyle Mitchell, "Reading AGPL"](https://writing.kemitchell.com/2021/01/24/Reading-AGPL)). License sirf code ki permission deta hai, naam ya logo ki nahi. Isliye apne product ko "Postiz" kehna ya uska logo lagana galat hoga ([GNU AGPL-3.0 text](https://www.gnu.org/licenses/agpl-3.0.html)). Postiz ka trademark registered hai ya nahi, ye research mein confirm nahi hua. Isliye naam aur logo ko bilkul off-limits maaniye.

Raasta B kaagaz par aasaan dikhta hai, par sabse kamzor hai. Aap Postiz ke apne $29–99 wale cloud se seedhe takrayenge. Aapke har sudhaar ko competitors copy kar sakenge. Aur ek bade Next.js/NestJS/Temporal codebase ko lagataar update karna padega. Isme asli farq sirf India wale features se aata, jaise INR/UPI billing, Hindi captions aur WhatsApp-first design. Ye sab raasta C mein bhi milte hain, aur wahan AGPL ka jhanjhat nahi hai.

Raasta C mein code poora aapka hota hai. Ek simple stack (Next.js + Postgres + job queue + Claude API) aur 2–3 platforms (jaise Instagram, Facebook Pages, YouTube) se kaam chhota rehta hai. Sabse mushkil hissa AI nahi hai. Mushkil hain **OAuth login flows, platform app reviews, media upload ki dikkatein aur post ka sahi time par jaana.** Postiz jaisa "Claude se schedule karo" feature banane ke liye app ki API ke upar 4–6 MCP tools lagane hote hain, jaise list_channels, create_draft aur schedule_post. Researcher ka anumaan hai ki API key wala version 2–5 din leta hai, aur one-click OAuth wala version 1–2 hafte aur. Ye feature ab "hona hi chahiye" wali cheez ban gaya hai, kyunki Postiz ise khul kar market karta hai ([Postiz MCP page](https://postiz.com/mcp)).

Self-host karne mein server sasta hai, par approvals mehenge padte hain. Official minimum 2 vCPU, 2 GB RAM aur 20 GB disk bataya jaata hai. Lekin Temporal aur Elasticsearch ki wajah se 4–8 GB RAM zyada surakshit hai ([Lineserve](https://www.lineserve.net/blog/install-and-configure-postiz); [Opsily](https://opsily.com/hosting/postiz/postiz-self-hosted)). Asli dikkat ye hai ki **self-hosted Postiz, Postiz ke pre-approved apps use nahi kar sakta.** Har network par aapko apna developer app banana aur approve karwana padta hai ([Postiz providers overview](https://docs.postiz.com/self-host/providers/overview)). Postiz Cloud mein ye apps pehle se approved hote hain ([README](https://raw.githubusercontent.com/gitroomhq/postiz-app/main/README.md)). Isliye non-technical shuruaat ke liye sabse tez raasta ye hai: **agency (D) ke liye Postiz Cloud ka trial ya Team plan, aur saath mein Claude.** Paperwork poora hone ke baad self-host ya apna app.

## Asli deewar: Meta approval mein 3–6 hafte, aur TikTok India mein band

Har platform par post karne ke liye aapko us platform par ek "developer app" banana padta hai. Phir platform check karta hai ki aap kaun hain. Ise **Business Verification** kehte hain. Wo ye bhi check karta hai ki aapka app permission ka sahi use karta hai ya nahi. Ise **App Review** kehte hain, aur isme aksar screen recording video maangi jaati hai. Postiz jaisa product banane mein yahi sabse lamba hissa hai.

**Meta (Instagram, Facebook, Threads) sabse zaroori hai, aur sabse zyada kaagaz yahin lagte hain.** Instagram API sirf Professional (Business ya Creator) accounts par chalti hai, personal accounts par nahi. Client ko app mein free mein account switch karna hoga ([Meta: Instagram Platform overview](https://developers.facebook.com/documentation/instagram-platform/overview)). Naye "Instagram Login" raaste mein Facebook Page zaroori nahi hai. Jab customers apne accounts jodte hain, tab publishing permission ke liye "Advanced Access" chahiye. Ye App Review se milta hai, aur **App Review se pehle Meta Business Verification zaroori hai** ([Meta Instagram Platform app review](https://developers.facebook.com/documentation/instagram-platform/app-review)). India mein GST certificate, Udyam/MSME certificate, Shop & Establishment licence ya business PAN jaise documents chalte hain. Proprietorship bhi chalti hai. Lekin **legal naam aur pata document, Meta account aur website par bilkul ek jaisa hona chahiye** ([emovur.com](https://emovur.com/blog/whatsapp-business-api/meta-business-verification-documents); [getclickmedia.com](https://getclickmedia.com/blog/meta-business-verification)). Verification mein 1–7 business days lagte hain. App Review mein 2–7 business days se lekar ~20 din tak ([bundle.social](https://bundle.social/blog/meta-app-review-20-days)). Ek developer to 10+ din verification mein hi atka raha ([Meta community forum](https://communityforums.atmeta.com/questions-and-discussions-26/business-verification-in-review-10-days-blocking-app-review-submission-177498)). Kul milakar 3–6 hafte maan kar chaliye. Instagram par ek account se 24 ghante mein 100 API posts ki limit hai, halaanki kuch purane pages 50 bolte hain ([Meta: Content Publishing](https://developers.facebook.com/docs/instagram-platform/content-publishing/)). Threads par ye limit 250 hai ([upload-post.com](https://www.upload-post.com/threads-api/)).

**YouTube 2026 mein kaafi aasaan ho gaya hai.** 1 June 2026 se video upload ka alag quota hai, jo default **100 uploads per day** hai. 2 November 2026 ko Google ne woh purana niyam bhi hata diya jisme bina audit wale apps ki videos private ho jaati thin ([Google: YouTube Data API Revision History](https://developers.google.com/youtube/data/revision_history); [Google: Videos: insert](https://developers.google.com/youtube/v3/docs/videos/insert)). `youtube.upload` permission ke liye Google OAuth verification lagta hai, jo aam taur par 3–5 business days leta hai ([Google: Sensitive scope verification](https://developers.google.com/identity/protocols/oauth2/production-readiness/sensitive-scope-verification)). Dhyaan rahe, 100 uploads/din **aapke saare customers ko milakar** hai. Business badhne par quota audit karwana hoga. Internet par is baare mein bahut si purani salah ab galat ho chuki hai.

**X (Twitter) turant mil jaata hai, par har post ka paisa lagta hai.** February 2026 se X prepaid pay-per-use par hai. Normal post **$0.015** ki padti hai aur link wali post **$0.20** ki ([X Docs: pricing](https://docs.x.com/x-api/getting-started/pricing)). Researcher ke hisaab se agar 1,000 customers roz 3 post karein, to mahine mein 90,000 posts honge. Sirf text par bill $1,350 aayega, aur har post mein link ho to $18,000. Isliye X ko optional rakhiye, ya customer apni X keys khud laaye. Indian micro-businesses ke liye X waise bhi kam zaroori hai.

**LinkedIn par personal profile aasaan hai, company page mushkil.** Personal profile par post karna "Share on LinkedIn" product se self-serve mil jaata hai ([flaghand.com](https://flaghand.com/docs/guides/linkedin-api-personal-profile)). Company page ke liye Community Management API chahiye. Ye **sirf registered legal organizations** ko milti hai. Us app par ye akela product hona chahiye, aur screen recording wala review hota hai ([LinkedIn: Community Management App Review](https://learn.microsoft.com/en-us/linkedin/marketing/community-management-app-review?view=li-lms-2026-10); [LinkedIn API Partner Support guide](https://learn.microsoft.com/en-us/linkedin/shared/linkedin-api-partner-support-guide)). Proprietorship isme chalegi ya nahi, ye confirm nahi hua.

**TikTok India mein 2020 se ban hai** ([Wikipedia: Censorship of TikTok](https://en.wikipedia.org/wiki/Censorship_of_TikTok)). Bina audit wale apps wahan sirf private post kar sakte hain, aur wo bhi 24 ghante mein max 5 users ke liye ([TikTok for Developers](https://developers.tiktok.com/docs/en/content-posting-api-get-started)). India-first product mein ise chhod dijiye. **Reddit** ne naye public API requests 31 October 2026 se band kar diye ([Reddit Help: Changelog](https://support.reddithelp.com/hc/en-us/articles/54353370049684-Changelog-October-8-2026)). Telegram, Discord, Bluesky aur Mastodon free hain, aur unme koi review nahi hota. Ye kuch dino mein jud jaate hain ([Telegram Bots FAQ](https://core.telegram.org/bots/faq); [Discord rate limits](https://docs.discord.com/developers/topics/rate-limits)).

**WhatsApp posting channel nahi hai.** India ke liye ye sabse zaroori baat hai. Official Cloud API se sirf pehle se approved template messages bheje ja sakte hain, aur wo bhi sirf un logon ko jinhone permission di ho. India mein marketing message lagbhag **₹0.86 + 18% GST** ka padta hai, aur utility message ₹0.115 ka ([whautomate.com](https://whautomate.com/whatsapp-business-api-pricing-india); [Meta pricing](https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing)). WhatsApp Channels ya Status par post karne ki koi official API nahi dikhti ([Meta developer community](https://developers.secure.facebook.com/community/threads/839137344932813)). Unofficial tools use karne par ban ka khatra hai. Saath hi 15 January 2026 se WhatsApp Business Platform par **general-purpose AI chatbots ban** hain. Business ke kaam wale bots allowed hain ([respond.io](https://respond.io/blog/whatsapp-general-purpose-chatbots-ban)). Isliye WhatsApp ke liye sahi tareeka hai "WhatsApp-ready" image, video aur message banana. Client use ek tap mein apne Status ya broadcast mein daal de.

| Platform | Customer ka account | Approval | Kharcha | Time / mushkil |
|---|---|---|---|---|
| Instagram | Sirf Business/Creator | Meta App Review + Business Verification | Free | 3–6 hafte; madhyam |
| Facebook Pages | Page ka admin | Wahi Meta process ([singhamandeep.com](https://singhamandeep.com/facebook-page-api-permissions-app-review/)) | Free | Wahi; madhyam |
| Threads | Threads profile | Meta App Review | Free | 2–6 hafte ([ampost.io](https://ampost.io/blog/threads-api)); madhyam |
| YouTube | Koi bhi channel | Google OAuth verification, 3–5 din | Free | Aasaan se madhyam |
| X | Koi bhi | Sirf developer account + card | $0.015/post; link ke saath $0.20 | Turant; kharche ka khatra |
| LinkedIn (personal) | Member | Self-serve | Free | Aasaan |
| LinkedIn (company page) | Page admin | Sirf legal organization; screencast review | Free | Mushkil |
| TikTok | — | Audit | Free | India mein ban |
| Pinterest | Koi bhi | Trial se Standard, video demo ([Pinterest](https://developers.pinterest.com/docs/reference/rate-limits/)) | Free | Madhyam |
| Google Business Profile | Verified profile | Access application ([Google](https://developers.google.com/my-business/content/prereqs)) | Free | ~14 din (third-party, [lilachbullock.com](https://www.lilachbullock.com/google-business-profile-api/)); madhyam |
| Reddit | — | Naye apps band | — | Band |
| Telegram, Discord, Bluesky, Mastodon | Channel/server/account | Koi nahi | Free | Bahut aasaan |
| WhatsApp | Client ka business account | Business Verification + template approval | ~₹0.86 per marketing msg + GST | Posting nahi, sirf messages |

## Shuruaati kharcha ₹3,000 mahina, aur AI likhai lagbhag muft

Is section mein ₹93 = $1 liya gaya hai. Mid-2026 ke converters ₹94.66–96.47 dikha rahe the, to asli rupee figure ~2% zyada ho sakte hain ([BankBazaar](https://www.bankbazaar.com/currency-exchange/usd-to-inr.html); [Policybazaar](https://www.policybazaar.com/currency/converter/usd-to-inr/)).

**Text likhwane wala AI ab lagbhag muft hai.** Claude Haiku 5.5 ka daam $0.10 input aur $0.50 output per million tokens hai. Sonnet 5.5 ka $2 aur $10 ([Anthropic pricing](https://platform.claude.com/docs/en/about-claude/pricing)). Token shabd ka chhota tukda hota hai, aur ek post mein lagbhag 2,500 tokens lagte hain. Is hisaab se Haiku se ek post likhne ka kharcha ~₹0.04 hai, aur Sonnet se ~₹0.84–1.77. **Asli kharcha images ka hai.** FLUX.1 schnell ~$0.003 per image hai ([fal.ai](https://fal.ai/models/fal-ai/flux)). gpt-image-1.5 medium ~$0.034 hai ([PricePerToken](https://pricepertoken.com/gpt-image-pricing)). Gemini 3 Pro Image ~$0.134 hai ([Gemini API pricing](https://ai.google.dev/gemini-api/docs/pricing)). Agar ek user mahine mein 60 posts aur 30 images banaye, to budget mix mein uska kharcha ~₹11 mahina aata hai, aur mid mix mein ~₹145–200.

| Level | Model mix | Ek post (text + 1 image) |
|---|---|---|
| Budget | Claude Haiku 5.5 + FLUX schnell | ~₹0.32 |
| Mid | Claude Sonnet 5.5 + gpt-image-1.5 medium | ~₹4.0–4.9 |
| Premium | Claude Opus 5.5 + Gemini 3 Pro Image | ~₹14–16 |

Server ke liye **Hostinger India KVM 2** (2 vCPU, 8 GB RAM) promo par ₹799 + GST ≈ ₹943 mahina padta hai, aur renewal par ₹1,199 + GST ≈ ₹1,415. Ye INR mein GST invoice ke saath bill karta hai ([Hostinger India VPS pricing](https://www.hostinger.com/in/pricing/vps-hosting); [Zoutons](https://zoutons.com/news/hostinger-vps-hosting-price-india-2026)). Hetzner CX23 (€5.49–5.99 ≈ ₹590–650) sasta hai. Par 2026 mein kai baar uske naye orders band dikhe ([Bitdoze](https://www.bitdoze.com/hetzner-cloud-cost-optimized-plans/)). Photos aur videos ke liye Cloudflare R2 mein 10 GB free hai. Uske baad $0.015 per GB lagta hai, aur download ka koi charge nahi ([Cloudflare R2 pricing](https://developers.cloudflare.com/r2/pricing)). .com domain $10.44–11.17 saal ka hai ([Cloudflare Registrar](https://www.cloudflare.com/application-services/products/registrar/buy-com-domains)). Resend roz 100 emails free deta hai ([Resend pricing](https://resend.com/docs/knowledge-base/what-is-resend-pricing)). Claude Pro $20 mahina aur Claude Max $100 mahina hai, aur Claude Code dono mein shaamil hai ([Anthropic support](https://support.claude.com/en/articles/11049741); [morphllm](https://www.morphllm.com/claude-code-pro)). Anthropic API ka bill USD mein card se bharna padta hai ([Anthropic pricing](https://platform.claude.com/docs/en/about-claude/pricing)).

Neeche researcher ka cost model hai. Isme maana gaya hai ki har paying user mahine mein 60 AI captions, 30 AI images, 1 GB media, 20 emails aur 30 X posts use karta hai. Isme Claude plan aur payment fees shaamil nahi hain.

| Kharcha | 0 users (build/test) | 100 paying users | 1,000 paying users |
|---|---|---|---|
| Server | ₹650–950 | ₹1,500–3,500 | ₹8,000–25,000 (anumaan) |
| Domain | ~₹85 | ~₹85 | ~₹85 |
| Media (R2) | ₹0 | ~₹126 | ~₹1,381 |
| Email | ₹0 | ₹0 | ~₹1,860 |
| AI (budget mix) | ~₹465 | ~₹1,100 | ~₹10,900 |
| AI (mid mix) | ~₹930 | ~₹14,500–20,100 | ~₹1.45–2.0 lakh |
| X API (sirf text posts) | ~₹465 | ~₹4,185 | ~₹41,850 |
| X API (har post mein link) | — | ~₹55,800 | ~₹5.58 lakh |
| **Kul (budget AI + text X)** | **~₹1,650–1,950** | **~₹7,000–9,000** | **~₹64,000–81,000** |
| **Kul (mid AI + text X)** | **~₹2,100–2,400** | **~₹20,400–28,000** | **~₹2.0–2.7 lakh** |

Budget AI rakhein aur X ka kharcha customers se lein ya limit lagayein, to server + AI kamai ka sirf ~5–7% rehta hai. Lekin X par link wali posts bina limit chhodi, to sasta plan ghaate mein chala jaayega. Researcher ki salah yahi hai ki X ko opt-in rakhiye.

Paisa lene ke liye India mein **Razorpay** sabse seedha hai. Individual ya proprietor PAN aur bank account se KYC kar sakta hai. Proprietorship ke liye do business proofs chahiye, jaise Udyam. ₹20 lakh turnover se neeche GST certificate zaroori nahi ([Razorpay KYC docs](https://razorpay.com/docs/payments/business-types-kyc-documents/)). UPI AutoPay mein ₹15,000 tak ka recurring payment bina PIN ke kat sakta hai, aur Razorpay Subscriptions ise support karta hai ([Razorpay blog](https://razorpay.com/blog/master-recurring-payments-upi-autopay-guide/)). Videshi customers ke liye dikkat hai. **Stripe India invite-only hai, individuals ko international payments nahi deta, aur IEC maangta hai** ([Stripe support](https://support.stripe.com/questions/moving-to-invite-only-in-india); [Stripe docs: India exports](https://docs.stripe.com/india-exports)). Wahan Merchant of Record (MoR) behtar hai. MoR ek company hoti hai jo kanooni taur par aapki taraf se bechti hai aur videshi tax khud sambhalti hai. Dodo Payments ~4% + $0.40 leta hai aur Paddle ~5% + $0.50 ([Dodo pricing](https://dodopayments.com/pricing); [Winvesta](https://www.winvesta.in/blog/businesses/paddle-payouts-india-fees-timing-bank-options)). Ek third-party guide ke mutabik Lemon Squeezy ne 16 November 2026 se naye sign-ups band kar diye. Ye baat ek hi source se hai, par ise avoid karna samajhdaari hai ([gauravtiwari.org](https://gauravtiwari.org/lemon-squeezy-alternatives/)).

**Kanooni dhaancha chhota rakhiye.** Shuru mein sole proprietorship aur free Udyam registration kaafi hai. Investor ya co-founder aaye tab Private Limited banaiye. Filing platforms par iske package ₹7,999+ se shuru hote hain ([eztax](https://eztax.in/compare-business-types)). Services par ₹20 lakh turnover tak GST registration zaroori nahi ([TaxGuru](https://taxguru.in/?p=625827)). Lekin videshi customers (export) ke maamle mein experts ki raay alag hai. Kuch kehte hain ki pehle export se hi registration chahiye ([Razorpay blog](https://razorpay.com/blog/conditions-for-export-of-services-under-gst/); [CAclubindia](https://www.caclubindia.com/forum/is-gst-registration-required-for-software-service-exports-596448.asp)). Isliye is par CA se poochiye. DPDP Rules India ka data protection kanoon hai. Iski mukhya zimmedariyan **13 May 2027** se lagu hongi, aur security mein chook par **₹250 crore** tak jurmana lag sakta hai ([PIB DPDP Rules](https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/nov/doc20251117695301.pdf); [India Briefing](https://www.india-briefing.com/news/dpdp-rules-2025-india-data-protection-law-compliance-40769.html)). Scheduler clients ke login tokens aur content rakhta hai. Isliye consent, encryption aur data delete karne ki suvidha shuru se banani hogi. Meta ki App Review bhi data handling aur privacy check karti hai ([Meta App Review content](https://developers.facebook.com/documentation/resp-plat-initiatives/appreview/content)). Isliye website par Privacy Policy, Terms, data-deletion page aur contact page pehle se taiyaar hone chahiye.

## India mein jeet Hindi, ek niche aur "done-for-you" service mein hai

Bazaar bahut bada hai. Udyam portal par December 2025 tak **7.28 crore se zyada MSMEs** registered the ([PIB](https://pib.gov.in/PressReleasePage.aspx?PRID=2204042)). June 2026 tak ye sankhya **8.7 crore** paar kar gayi ([PIB backgrounder](https://pib.gov.in/PressReleasePage.aspx?PRID=2278107)). India duniya ka sabse bada Instagram market hai, jahan October 2025 mein **48 crore se zyada users** the ([Statista](https://www.statista.com/statistics/578364/countries-with-most-instagram-users/)). WhatsApp ke 50 crore se zyada users hain ([Meta newsroom](https://about.fb.com/news/2025/09/bringing-new-tools-to-help-businesses-boost-engagement-customer-support-and-discoverability/)). Meta ke mutabik India mein uske platforms use karne wale 92% business MSMEs hain ([Meta newsroom](https://about.fb.com/news/2025/12/92-of-businesses-using-meta-platforms-in-india-are-msmes/)). Aur 98% internet users Indian bhashaon mein content dekhte hain. Shehron mein bhi 57% log regional bhasha pasand karte hain ([Business Standard](https://www.business-standard.com/india-news/india-s-internet-users-to-exceed-900-mn-in-2025-driven-by-indic-languages-125011600835_1.html)).

Lekin yahan log software ke liye kam paisa dete hain. Ek pricing guide ke mutabik Indian B2B grahak US ya Europe ke muqable 50–70% kam dete hain ([Upgrowth](https://upgrowth.in/saas-pricing-packaging-strategy-india-gtm/)). Kai chhote businesses ke liye software ka muqabla Excel ya free apps se hota hai ([EmbedWorkflow](https://embedworkflow.com/blog/selling-saas-in-india/)). Creators bhi kamzor grahak hain, kyunki sirf 8–10% influencers content se kamaate hain ([BCG via OneIndia](https://www.oneindia.com/business/barely-10-of-indian-influencers-able-to-monetise-content-bcg-report-4143055.html)). Isliye Indian micro-business ka asli competitor Hootsuite nahi hai. Asli competitor hain ₹499 wale festival-poster apps, Canva aur Meta ke free tools.

| Product | Daam | Kiske liye |
|---|---|---|
| Hootsuite | $99–399 per user/mahina ([Lilach Bullock](https://www.lilachbullock.com/hootsuite-pricing/)) | Badi companies |
| Postiz Cloud | $29–99/mahina ([pricing.ts](https://raw.githubusercontent.com/gitroomhq/postiz-app/main/libraries/nestjs-libraries/src/database/prisma/subscriptions/pricing.ts)) | Global creators, AI agents |
| Buffer Team (5 channels, saalana) | ~₹4,200/mahina, GST aur forex milakar ([productgrowth.in](https://productgrowth.in/tools/marketing/buffer/)) | Global SMB |
| Zoho Social Standard | ~₹600 (saalana billing) / ₹900 (mahina) ([eChai Ventures](https://echai.ventures/startingup/r/zoho-social-pricing--t5-su-tools-mkt-r018)) | Indian SMB |
| AiSensy Basic (WhatsApp) | ₹1,500/mahina + GST ([AiSensy](https://aisensy.com/pricing)) | Indian SMB |
| Interakt Instagram plan | ₹999/mahina ([CodingClave](https://codingclave.com/blog/interakt-pricing-india-2026)) | Indian SMB |
| Brands.live (festival posters) | ₹499/mahina ya ₹2,999/saal ([App Store India](https://apps.apple.com/in/app/brands.live/id1565767273)) | Micro-business |
| Canva Pro | ₹4,000/saal ([Canva India](https://www.canva.com/en_in/pricing/)) | Sab ke liye |

Research mein aisa koi bada product nahi mila jo ek saath ye sab de: **Hindi/regional AI content, Indian tyohaar calendar, INR + UPI + GST billing, WhatsApp aur auto-publishing.** Festival-poster apps ki maang saabit ho chuki hai. Brands.live 70 lakh+ users ka daava karta hai, aur Kaagaz Poster Maker 1 crore+ downloads ka ([App Store India](https://apps.apple.com/in/app/brands.live/id1565767273); [Kaagaz App Store](https://apps.apple.com/us/app/-/id6751322723)). Lekin research ko is baat ka koi saboot nahi mila ki ye apps posts ko auto-schedule karte hain ya Instagram/YouTube par khud publish karte hain. Hindi AI content tools (SocioMee, PixelYatra, POSTOLA) abhi shuruaati daur mein hain ([Product Hunt](https://www.producthunt.com/products/sociomee/makers); [YourStory](https://yourstory.com/companies/postola-ai)). Hindi AI takneeki taur par mushkil bhi hai, kyunki Hindi-English mix hota hai aur boliyon aur spelling mein farq hota hai ([Entrepreneur India](https://india.entrepreneur.com/en-in/news-and-trends/metas-latest-india-push-cracking-the-vernacular-code-for/496928)). Isliye pilot mein Hindi quality ko asli clients ke saath check karna zaroori hai.

Sabse mazboot mauka hai **ek niche ke liye Hindi-first "done-for-you" social media agent**. Coaching institutes achha option hain. Ek directory mein 1,92,867 coaching centres hain, aur sabse zyada UP (29,103) aur Bihar (19,307) mein hain ([PoiData](https://poidata.io/report/coaching-center/india)). Real estate bhi achha option hai. 2025 mein ~1,05,712 RERA-registered agents the ([The Realty Today](https://therealtytoday.com/news/trending/indias-rera-registered-real-estate-agents-grow-19-in-2025-cross-100000-mark-exp-realty-india-report/)). Aisa agent har mahine Hindi/Hinglish posts aur Reels scripts ka calendar banayega, jaise tyohaar ki badhaai, result aur toppers ke posts, property listings aur exam dates. Phir wo inhe official API se Instagram, Facebook aur YouTube Shorts par publish karega. WhatsApp ke liye ready image, video aur message dega, jise client ek tap mein Status ya broadcast mein bhej de. Doosra mauka hai Tier-2/3 shehron ke freelancers aur chhoti agencies ke liye ek white-label tool, Hindi UI aur INR/GST billing ke saath. Tyohaar calendar khud koi mazboot deewar (moat) nahi hai, kyunki use copy karna aasaan hai. Par naye grahak laane ke liye wo achha "hook" hai. Competitors ke daamon se researcher ne ye price bands nikale: micro-business ₹199–699, coaching/real estate/clinic ₹999–2,999, aur agencies ₹2,000–10,000 mahina. Ye survey nahi, anumaan hain. (Clinics aur doctors ke liye advertising ke niyam alag ho sakte hain. Research mein ye check nahi hua.)

Teen cheezon se bachiye. Pehli, X/LinkedIn creator tools, kyunki Indians inke liye kam paisa dete hain aur Typefully/Hypefury pehle se jame hue hain. Doosri, ek aur generic multi-platform scheduler, kyunki Postiz open source hai aur Buffer ka free plan hai. Teesri, unofficial WhatsApp APIs, kyunki inme ban ka khatra hai. Sabse bada khatra Meta khud hai. May 2026 mein Meta ne Indian small businesses ke liye WhatsApp par Business AI launch kiya ([Meta newsroom](https://about.fb.com/news/2026/05/introducing-business-ai-on-whatsapp-for-small-businesses-in-india/)), aur uske AI tools free shuru hote hain ([Small Business Trends](https://smallbiztrends.com/meta-ai-adds-small-business-tools-for-ads-analytics-and-reports/)). Generic "AI caption + scheduling" Meta kabhi bhi muft de sakta hai. Isliye aapki pakad in cheezon mein honi chahiye: niche ke templates, Hindi quality, insaani service, aur YouTube aur Meta dono par output. Ek SaaSBoomi podcast ke mutabik Indian chhote business apna kaam zyaadatar WhatsApp par chalaate hain ([eChai/SaaSBoomi](https://echai.ventures/startingup/r/saasboomi-podcast--bc-r080)). Isliye onboarding aur support bhi WhatsApp par rakhiye.

## Reality check: 2025 ke naye SaaS mein se sirf ek-chauthai ne $1K (₹93,000) mahina paar kiya

Ek dataset mein 3,787 kamaane wale indie SaaS products dekhe gaye. Unki **median kamai sirf $145 (~₹13,500) mahina** thi. 2025 mein launch hue products mein se **sirf 23.5% ne $1K MRR paar kiya**, jabki 2020–22 wale products mein ~50% ne kiya tha ([BigIdeasDB](https://bigideasdb.com/state-of-indie-saas-revenue-2026)). Matlab competition badh raha hai, kaam aasaan nahi ho raha. $1K MRR tak pahunchne mein average ~9 mahine lagte hain ([Indie Hackers](https://www.indiehackers.com/post/it-takes-5-months-to-reach-1k-in-mrr-491742f806)). Founders khud scheduler market ko "brutally competitive" kehte hain. Ek founder ke paas 2 mahine baad 0 MRR aur sirf 5 trial users the ([Indie Hackers](https://www.indiehackers.com/post/my-first-2-months-in-a-brutally-competitive-saas-market-0-mrr-5-trial-users-lessons-struggles-hKPonichvsfjRuHBNKM6)).

Indian examples mein bhi saalon lage. SocialPilot (Ahmedabad, 2014 mein shuru) zyaadatar videshi grahakon ko bechta tha. Use ~$10M ARR tak pahunchne mein ~10 saal lage, aur baad mein woh ~$50M ke deal mein bik gaya ([Entrepreneur India](https://india.entrepreneur.com/news-and-trends/saas-startup-socialpilot-acquired-by-swedens-groupone-in/494782)). RecurPost 2016 mein shuru hua aur 2019 mein $20K mahina par tha ([Starter Story](https://www.starterstory.com/stories/creating-dozens-of-products-until-i-finally-got-traction-with-a-20k-month-app)). Predis.ai ne FY25 mein ₹6.8 crore kamaaye, par profit sirf ₹7.5 lakh tha ([Inc42](https://inc42.com/company/predis-ai/financials/)).

Ab Indian daam ka hisaab dekhiye. Postiz ka ek grahak ~$34 (~₹3,160) mahina deta hai. Agar aap ₹499 mahina lete hain, to Postiz jitni kamai (₹4.5 crore) ke liye ~90,000 grahak chahiye. Ye Postiz ke 14,270 grahakon ka 6 guna hai. Simple hisaab se ₹1 lakh mahina ke liye ₹499 wale ~200 grahak chahiye. ₹10 lakh ke liye ~2,000 grahak chahiye, ya ₹999–2,499 ke daam par 400–1,000. Isi wajah se SocialPilot aur RecurPost jaise Indian tools USD mein videsh mein bechte the. Chhote shehron ke grahak ek-baar ka payment pasand karte hain. Ek founder ne $3K kamaaye, par uski MRR $0 rahi ([Indie Hackers](https://www.indiehackers.com/post/building-for-india-s-non-metro-founders-3k-revenue-0-mrr-saas-here-s-what-s-actually-working-c4db228934)).

Reel kehta hai "2027 mein aisi apps banao". Par Postiz ki asli kahani kuch aur hai. Do saal open source, Product Hunt #1 aur hazaron GitHub stars ke baad bhi January 2026 mein woh ~$17K MRR par tha. Uchhaal tab aaya jab AI agents ko social media par post karne ka raasta chahiye tha, aur Postiz har agent marketplace mein sabse pehle maujood tha ([Superframeworks](https://superframeworks.com/case-study/postiz)). Wo global jagah ab bhar chuki hai, aur founder ke paas pehle se 10+ saal ka experience tha. Researcher ka anumaan hai ki ek naye solo founder ko ₹93,000 mahina tak pahunchne mein 6–18 mahine lagte hain, aur wahan pahunchne ka chance 4 mein 1 se lekar 2 mein 1 tak hai. Isliye sabse realistic model hybrid hai: service se kamaiye, aur us paise se product banaiye.

Platform ke niyam raaton-raat badalte hain. YouTube ne November 2026 mein apna niyam palta. Reddit naye apps ke liye band ho raha hai. X ne link wali post ka daam badhaya ([opentweet.io](https://opentweet.io/x-api-pricing)). Clients ke login tokens rakhna bhi badi zimmedari hai, kyunki Railway hack ki wajah se Postiz 15 ghante se zyada band raha. Isliye security (2FA, encrypted tokens, backups) ko shuru se kaam ka hissa maaniye.

## 12 mahine ka plan: pehle service, saath mein paperwork, phir apna app

Is plan ke peeche teen baatein hain. Pehli, kamai pehle mahine se shuru ho. Doosri, approvals sabse lamba kaam hain, isliye wo pehle hafte se shuru hon. Teesri, apna app tab banaiye jab pata chal jaaye ki clients kis cheez ka paisa dete hain. Agency phase mein Postiz Cloud ka **Team plan ($39) 10 channels aur team access** deta hai, jo 3–5 clients ke Instagram + Facebook ke liye kaafi hai. **Standard ($29) mein 5 channels hain aur team members nahi** ([pricing.ts](https://raw.githubusercontent.com/gitroomhq/postiz-app/main/libraries/nestjs-libraries/src/database/prisma/subscriptions/pricing.ts)). Agency fee ka research mein koi pakka source nahi mila. ₹3,000–10,000 mahina per client ek anumaan hai, jise pilot mein test karna hai. Neeche ke lakshya target hain, guarantee nahi.

| Phase | Kab | Aap kya karenge | Main (Claude) kya karunga | Lakshya |
|---|---|---|---|---|
| **0. Neenv** | Hafta 1 | Niche, budget aur brand naam tay karna; PAN, bank, Udyam; card chalu karna; Claude plan lena; Postiz Cloud trial shuru karna | Brand naam ke ideas; domain aur simple website; Privacy Policy, Terms aur data-deletion page ke draft; Claude ko Postiz MCP se jodna | Saare accounts taiyaar |
| **1. Agency pilot** | Hafta 2–6 | Niche ke 10–20 logon se baat; 3–5 ko demo; 2–3 ko pilot | Har client ke liye Hindi/Hinglish mahine ka calendar, festival posts, Reels scripts; Postiz par schedule; WhatsApp-ready creatives; har hafte report | 2–3 paying clients |
| **2. Paperwork (saath-saath)** | Hafta 2–8 | Meta Business Verification ke documents upload; Google Cloud project banana; screen recording karna | App Review ke descriptions aur recording scripts likhna; OAuth consent screen; har jagah naam/pata match check | Meta aur YouTube approval |
| **3. Apna app (MVP)** | Mahina 3–5 | Clients se feedback; daam test karna | Raasta C: Instagram + Facebook + YouTube Shorts, Hindi AI calendar, festival engine, WhatsApp-ready export, Razorpay + UPI AutoPay, VPS par | Agency clients apne app par |
| **4. Product banana** | Mahina 5–8 | Tier-2 freelancers ko reseller banana; Hindi YouTube/Instagram tutorials | Self-serve signup, MCP server ("Claude se schedule karo"), analytics, AI credit limits | 20–50 paying grahak |
| **5. Scale ya pivot** | Mahina 8–12 | Numbers dekh kar faisla; CA se GST/LUT; zaroorat ho to Pvt Ltd | DPDP compliance (13 May 2027 se pehle), backups, security | Agla raasta tay |

MVP ka matlab hai Minimum Viable Product, yaani sabse chhota kaam karne wala version. Phase 1 ka asli faayda paisa nahi, seekh hai. Pilot mein jo Hindi templates, tyohaar calendar aur "kaunsi post se lead aayi" ka data banega, wahi Phase 3 ke app ki neev banega. Phase 2 mein ek baat sabse zaroori hai: Udyam certificate, Meta account aur website par naam aur pata bilkul ek jaisa ho. Meta verification mein sabse aam galti yahi hoti hai.

## Aapse kya chahiye: build shuru karne ki poori checklist

Main code, server setup, Postiz setup, website, legal pages ke draft, App Review ke text aur har client ka content calendar bana sakta hoon. Lekin kuch kaam sirf aap kar sakte hain. Aapke naam par accounts, aapki KYC, aapka card, aur clients se baat. Ek zaroori niyam: **API keys aur passwords kabhi chat, WhatsApp ya screenshot mein mat bhejiye.** Jab setup ka time aayega, main bataunga ki unhe kis surakshit jagah daalna hai, jaise server ki settings file ya ek secure form. Har account par 2FA (do-step login) chalu rakhiye. Clients se unka password mat lijiye. Unke accounts OAuth login se judenge, jaise Postiz khud karta hai ([README](https://raw.githubusercontent.com/gitroomhq/postiz-app/main/README.md)).

### Is hafte sabse pehle ye 8 cheezein chahiye

| # | Aapse kya chahiye | Kyun | Kharcha |
|---|---|---|---|
| 1 | **Niche ka faisla**: coaching institute, real estate agent, local dukaan ya koi aur, jisme aapki jaan-pehchaan ho | Content, demo aur pehle clients isi se tay honge | ₹0 |
| 2 | **Raaste ka faisla**: "pehle agency, phir app" (meri salah) ya "seedha app" | Isi se pehle mahine ka kaam aur kharcha tay hoga | ₹0 |
| 3 | **Budget ki haan**: lagbhag ₹3,000–14,000 mahina, kam se kam 6 mahine | Claude plan, Postiz ya server, AI API | Upar wali range |
| 4 | **Brand naam** ("Postiz" nahi) aur 2–3 backup naam | Domain, website aur Meta verification sab isi naam par honge | ₹0 |
| 5 | **PAN, bank account + IFSC, mobile number**, aur free **Udyam registration** | Razorpay KYC aur Meta Business Verification | ₹0 |
| 6 | **International payment wala debit ya credit card** | Claude, Anthropic API, Postiz Cloud aur domain ka bill USD mein card se jaata hai | Forex fee 1–3.5% ([productgrowth.in](https://productgrowth.in/tools/marketing/buffer/)) |
| 7 | **Naya business email (Google account)** | Saare developer accounts aur Google Cloud (YouTube) isi par banenge | Free |
| 8 | **Apne test accounts**: Instagram Professional, Facebook Page, YouTube channel | Demo, testing aur App Review ki screen recording ke liye | Free |

### Faisle jo sirf aap le sakte hain

| Faisla | Options | Research ke hisaab se meri salah |
|---|---|---|
| Niche | Coaching (UP/Bihar mein sabse zyada), real estate (Tier-2), local retail, clinics | Jahan aapke contacts hon. Coaching ya real estate behtar hain, kyunki wahan ek lead ki value zyada hai |
| Grahak kahan ke | Sirf India, ya India + videsh | Shuruaat India se (agency). App ka English/global version baad mein |
| Pehle kaunse platforms | Instagram, Facebook, YouTube Shorts, WhatsApp-ready, X, LinkedIn, TikTok | Instagram + Facebook + YouTube Shorts + WhatsApp-ready. TikTok aur Reddit nahi; X baad mein, wo bhi optional |
| Bhasha | Hindi, Hinglish, regional | Hindi + Hinglish; pilot mein quality test |
| Business ka roop | Sole proprietorship, LLP, Pvt Ltd | Abhi sole proprietorship + Udyam; baad mein Pvt Ltd |
| Daam | ₹199–699 (micro), ₹999–2,999 (niche), ₹2,000–10,000 (agency) | Pilot mein test karein |
| Postiz ka code | Bina badle chalana, ya apna code likhna | Agency ke liye Postiz bina badle; apne product ke liye apna code (AGPL ke jhanjhat se bachav) |
| Aapka time | Har hafte kitne ghante | Sales aur clients se baat aapko hi karni hogi; iske liye time pakka kijiye |

### Documents: naam aur pata har jagah bilkul ek jaisa

| Document | Kis kaam aayega | Kab |
|---|---|---|
| PAN (personal) | Razorpay KYC, Udyam | Abhi |
| Bank account + IFSC | Razorpay se paisa aana | Abhi |
| Udyam/MSME certificate (free, online) | Meta Business Verification; Razorpay ke liye business proof ([Razorpay KYC docs](https://razorpay.com/docs/payments/business-types-kyc-documents/)) | Hafta 1 |
| Address proof: utility bill ya bank statement, 6 mahine se purana nahi | Business Verification ([getclickmedia.com](https://getclickmedia.com/blog/meta-business-verification)) | Hafta 1–2 |
| Shop & Establishment licence (optional) | Meta ya Razorpay ke liye doosra business proof | Zaroorat padne par |
| GST registration | ₹20 lakh turnover ke upar zaroori; export aur Meta mein madad; CA se tay karein | CA se poochkar |
| Company ya LLP registration (baad mein) | LinkedIn company page API ("legal organization"), investors | Mahina 6 ke baad |

### Accounts jo aapke naam par banenge

| Account | Kisliye | Kharcha | Kab |
|---|---|---|---|
| Claude Pro ya Max | Isi se main code likhunga aur setup karunga | $20–100/mahina (₹1,860–9,300) | Abhi |
| GitHub | Code rakhne ke liye | Free | Abhi |
| Postiz Cloud (7 din trial, phir Standard ya Team) | Agency phase ka scheduler, pre-approved apps ke saath | $29–39/mahina (~₹2,700–3,600) | Hafta 1 |
| Domain registrar (Cloudflare) + Cloudflare account | Website, email aur media storage (R2) | ~$10.44–11.17/saal | Hafta 1 |
| Meta Business portfolio + Meta for Developers | Business Verification, App Review, Instagram/Facebook/Threads | Free | Hafta 2 |
| Google Cloud project | YouTube OAuth verification | Free | Hafta 2 |
| VPS (Hostinger India ya Hetzner) | Self-host ya apna app | ₹650–1,415/mahina | Mahina 2–3 |
| Resend ya Brevo | Signup aur notification emails | Shuru mein free | Mahina 3 |
| Anthropic Console (API) | Apne app mein AI se likhai | Jitna use, utna bill; testing ~₹465+ | Mahina 3 |
| fal.ai, OpenAI ya Google AI Studio (optional) | Images banana | Jitna use, utna bill | Mahina 3 |
| Razorpay | Indian clients se paisa, UPI AutoPay | International cards par 3% + GST ([Razorpay pricing](https://razorpay.com/pricing/?preferred-country=IN)) | Pehla client aate hi |
| LinkedIn Developer app + company page | LinkedIn posting | Free | Baad mein |
| Dodo Payments ya Paddle (optional) | Videshi grahak | 4–5% + fixed fee | Global version ke time |
| X Developer (optional) | X posting | Prepaid credits | Shayad kabhi nahi |

### API keys: kaunsi, kahan se, kab

| Key | Kahan milegi | Kis phase mein |
|---|---|---|
| Postiz API key (agar Claude ko API se jodna ho) | Postiz mein Settings > Developers > Public API ([Postiz MCP docs](https://docs.postiz.com/mcp/introduction.md)) | Phase 0–1 (waise OAuth se bina key ke bhi chalta hai) |
| Meta App ID + App Secret | Meta for Developers | Phase 2–3 |
| Google OAuth Client ID + Secret | Google Cloud Console | Phase 2–3 |
| Anthropic API key | Anthropic Console | Phase 3 |
| Cloudflare R2 keys | Cloudflare dashboard | Phase 3 |
| Resend ya Brevo API key | Unka dashboard | Phase 3 |
| Razorpay Key ID + Secret | Razorpay dashboard | Phase 3–4 |
| LinkedIn Client ID + Secret | LinkedIn Developer Portal | Baad mein |
| X API key + secret (optional) | X Developer Console | Optional |

Agar aap Postiz ko khud self-host karte hain, to ye keys server ki settings mein `FACEBOOK_APP_ID`, `LINKEDIN_CLIENT_ID` aur `X_API_KEY` jaise naamon se jaati hain ([Postiz configuration reference](https://docs.postiz.com/self-host/configuration/reference)). Ye kaam main karunga. Aapko sirf keys surakshit tareeke se deni hongi.

### Budget: pehle 6 mahine ka hisaab

| Kharcha | Mahina 1–2 (agency pilot) | Mahina 3–6 (apna app) |
|---|---|---|
| Claude Pro ya Max | ₹1,860–9,300 | ₹1,860–9,300 |
| Postiz Cloud Standard ya Team | ₹2,700–3,600 | Optional (clients ke liye chalu rakh sakte hain) |
| VPS | — | ₹650–1,415 |
| Domain (saal ka ~₹970–1,040) | ~₹85 | ~₹85 |
| AI API testing | ₹0–930 | ₹465–930 |
| Email, R2 storage | ₹0 | ₹0 |
| **Mahine ka kul (lagbhag)** | **₹4,600–14,000** | **₹3,000–12,000** |
| Ek baar ka kharcha | Udyam free; sole proprietorship filing package ₹2,624+ (optional) ([eztax](https://eztax.in/compare-business-types)) | CA ki fees (research mein check nahi hui) |

Ye jod researcher ke cited unit prices se banaya gaya hai. USD wale bills par bank forex fee aur GST ka asar alag se padega.

### Kaam jo sirf aap kar sakte hain, aur jo main karunga

| Kaam | Aap | Main (Claude) |
|---|---|---|
| KYC, identity verification, documents upload | Aap karenge | Har step bataunga |
| Card se payment | Aap karenge | — |
| Meta, Google, LinkedIn par account banana aur verify karna | Aap (aapke naam par) | Har screen ka guide dunga |
| App Review ke liye screen recording | Aap record karenge | Script aur description likhunga |
| Clients dhoondhna, milna aur bechna | Aap karenge | Pitch, demo posts aur price sheet banaunga |
| Client ke accounts jodna | Client OAuth se login karega | Poora process set karunga |
| Code, server, Postiz setup, website, legal pages ke draft | — | Main karunga (legal pages ek baar CA ya vakeel ko dikha lein) |
| Hindi content ka mahine ka calendar | Final approval aap denge | Draft main banaunga |
| GST aur legal salah | CA se lenge | Sawaalon ki list banaunga |

## Conclusion

Postiz ki kahani ka asli sabak "scheduler banao" nahi hai. Asli sabak hai "jab koi naya badlaav aaye, wahan sabse pehle pahuncho". Postiz ne do saal open source chalaya, par bada uchhaal tab aaya jab AI agents ko social media par post karne ka raasta chahiye tha. Agent khud ab aam cheez hai, kyunki dimaag Claude deta hai. Asli deewar teen cheezon ki hai: platform approvals, distribution aur reliability. 2027 mein global "agent infrastructure" wali jagah bhar chuki hai. India mein agla badlaav dikh raha hai: Hindi-belt ke karodon MSMEs Instagram aur YouTube Shorts par aa rahe hain, jabki zyaadatar tools ab bhi English aur USD mein hain. Woh jagah abhi khaali hai, aur Meta ke free tools ke aane se pehle wahan niche ka gyaan aur insaani service hi tikegi.

Doosra sabak paise ke hisaab ka hai. Indian daam par Postiz jitni kamai ke liye ~90,000 grahak chahiye. Isliye pehla rupaya software se nahi, service se aayega. Software tab banaiye jab pata ho ki client kis cheez ka paisa deta hai. Agency phase mein jo Hindi templates, tyohaar calendar aur "kis post se lead aayi" ka data banega, wahi baad mein aapke app ki asli pakad banega, aur use koi copy nahi kar payega. Agla kadam simple hai: checklist ki pehli 8 cheezein dijiye. Main usi din se Postiz + Claude wala pehla agent aur aapki website banana shuru kar dunga.
