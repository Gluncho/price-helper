# Idea log

Every idea ever suggested, newest at the bottom.

**How to rate (owner):** under any idea, replace the `_` in the "You:" line with your scores, and add a
note if you want. Example: `You: creativity 7, idea 4. Note: fun but nobody would pay`. Edit this file on
GitHub (pencil icon), even from your phone. The next morning's run learns from it.

The daily run only adds new ideas and updates `taste.md`; it never changes your ratings.

## Already explored before the daily runs started (do not repeat)

- AI review-reply tool, copied for Georgia: rejected (clonable in hours, Georgian SMBs buy via calls).
- Georgian 1% small-business tax helper for foreigners: small ceiling (a few $k/month).
- DMARC / email-authentication monitoring: rejected (security).
- Security-questionnaire / compliance tool for small SaaS: rejected (security).
- Microsoft 365 / Entra security checkup: rejected (Microsoft + security).
- Georgian US-car-import / VIN auction report: rejected (myauto and others already do it).
- Doctor booking, handyman marketplace, home valuation, restaurant booking, tutor marketplace, flight alerts, loan comparison, learn-Georgian app, employer reviews in Georgia: all already exist locally.
- AI exam prep in Georgia (FoxPrep, bank-backed) and Georgian speech/spellcheck tools (Enagram): taken.
- Shopify apps: rejected for slow ranking (22k+ apps, every easy niche floods within months).
- Portfolio of small SEO-driven AI web tools (resume, carousel, slides): viable but slow (SEO takes months).
- Viral consumer apps copied from hits (habit-quitting like QUITTR, looks rating like Umax, dating-reply like RizzGPT, photo scanner like Cal AI); TV-remote utility apps: discussed, not pursued.
- ChatGPT app directory as a distribution channel: rejected (no paid digital goods or upsells allowed).
- Hidden-jobs finder (like DirectRoles): rejected (Georgian job market is poor; owner not interested).
- Prediction-market analytics (like Polifly): risky, gambling-adjacent.
- Sold-price data for resellers (eBay/Vinted, like SoldComps): scraping risk.
- Legal-document generator for Georgia: rejected by owner.
- Fake-discount / price-history checker for Georgian electronics stores: built, then BLOCKED (stores refuse servers). Browser-extension variant possible but needs users first.
- Pharmacy price comparison, homework helper in Georgian, rent-fairness checker: low money.
- Daily games, already proposed: "Ballpark" (estimate numbers from Wikidata), "Spectrum" (guess the crowd's average), "Ladder" (rank items by a hidden metric), "Within" (guess the price of a real item).

## Daily runs

### 2026-12-08 evening

No ratings yet, so this batch leans on what we already know he likes (Krillion: daily, social, comparable with friends) plus one proven paid-content model and one mobile app.

#### 1. Yesterday: guess what the world read on Wikipedia yesterday
- **Pitch:** Every morning, type as many of yesterday's 50 most-read Wikipedia articles as you can in 3 minutes; deeper ranks score more, and every reveal tells you why it spiked.
- **Type:** daily game (web, with an unlimited "past days" mode)
- **Why it's interesting:** Krillion's "type answers, deep hits score more" loop is the hit format of the moment: about 6 million daily players per its creator ([Euronews, 5 Dec 2026](https://www.euronews.com/2026/12/05/krillion-whos-playing-the-online-trivia-game-thats-blowing-up-the-internet)), and themed copies keep launching weekly (Fortnite Krillion, GodPath, Unkrillion, Quizzara: [allthedles new games](https://allthedles.com/new/)). Wikipedia-based dailies already have fans ([Catfishing](https://catfishing.net/info), [Redactle](https://redactle.anybrowser.org/how_to/)), but none uses *yesterday's real attention* as the answer list. That makes it a news quiz that writes itself every day.
- **Angle:** The puzzle is generated, not written: the official Wikimedia Analytics API publishes the top 1,000 articles per day per language ([docs](https://doc.wikimedia.org/generated-data-platform/aqs/analytics-api/documentation/getting-started.html)). Zero content cost, always topical, and it works in any language edition (English first, then Russian, German, Spanish, Georgian…). After the round, a one-line "why it spiked" per article (AI summary of the article's recent edits/news) turns it into a 3-minute news digest.
- **First 100 users:** Post to r/WebGames, r/wikipedia, r/dailygames and the "dles" lists ([allthedles](https://allthedles.com/new/), [todaysdailies](https://todaysdailies.com/new-daily-games)); a shareable emoji result ("🟩 hit #3, #17, #44 · 2,140 m deep"); friend-group leaderboards like Krillion.
- **Money:** Ads on the results page, then a $2.99/month or $19/year supporter plan via Paddle/Lemon Squeezy: archive of past days, other languages, private friend leagues. Honest note: daily web games mostly earn little from ads; money comes only at scale or from the subscription.
- **Build:** MVP = nightly job pulling the top list, a filter (Main Page, Special: pages, bot-inflated and adult articles), alias matching ("Trump" → "Donald Trump"), timer, share card, streaks. ~1–2 weeks. Cost ~$10–30/month (static site + small DB + LLM summaries).
- **Biggest risk:** The raw top list is noisy (bot spikes, adult pages, obscure sports stats) and some days are dull; curation quality decides whether it feels fun or random, and Krillion fans may see it as another copy.
- **Claude:** creativity 7/10 (familiar mechanic, genuinely new daily data source), idea 7/10 (free, endless, topical content; monetization is the weak spot as for every daily game).
- **You:** creativity 3/10, idea 5/10. Note: _
- **Status:** new

#### 2. Niche certification prep: one exam, done better than anyone
- **Pitch:** A focused study site for one niche professional exam that has no good modern prep, sold as a one-time pass-or-refund package.
- **Type:** website
- **Why it's interesting:** Tree Nerd Academy, a solo founder in Sweden, sells ISA Certified Arborist exam prep (videos, AI tutor, flashcards, pass-or-money-back) at $60–$229 one-time. Founded Dec 2025: $298k all-time, **$38.8k in the last 30 days**, Stripe-verified ([TrustMRR](https://trustmrr.com/startup/tree-nerd-academy); it was TrustMRR's fastest grower of the month: [newsletter](https://trustmrr.com/newsletter/this-app-for-arborists-grew-500k-in-a-month)). Niche exams have desperate, paying users, small Udemy-level competition, and buyers who pay once without a sales call.
- **Angle:** Pick exams the big prep companies ignore (trade, outdoor, technical licences with a few thousand candidates a year) and build the best product for each: adaptive question bank, explanations tied to the official reference manual's chapters, a "readiness score", spaced repetition. Repeat for a second and third exam once the first works. Candidates to check for search volume and weak competition: ISA Tree Risk Assessment (TRAQ), Certified Pool Operator, home-inspector (NHIE), AWS Certified Welding Inspector, state pesticide-applicator core exams.
- **First 100 users:** The niche's subreddits, Facebook groups and forums; free 50-question practice test as an SEO page; short YouTube/TikTok "can you pass this question?" clips (Tree Nerd's founder runs his own X/podcast presence).
- **Money:** One-time $79–$199 via Lemon Squeezy/Paddle (both work from Georgia), optional "pass guarantee" tier.
- **Build:** Platform ~2 weeks; content for one exam ~2–4 weeks (AI-drafted questions checked against the official study guide). Cost ~$20–50/month.
- **Biggest risk:** Content accuracy and credibility: wrong answers kill a prep product, you are not a domain expert, and you must write original questions (never copy real exam items). Also SEO/community trust takes a few months.
- **Claude:** creativity 4/10 (a proven, unglamorous model), idea 7/10 (clear willingness to pay, verified recent revenue, one-time sales with no calls).
- **You:** creativity 3/10, idea 8/10. Note: _
- **Status:** new

#### 3. Grandma's Tongue: learn your family's language in your family's voice
- **Pitch:** A heritage-language app where a grandparent records short phrases and stories on their phone, and AI turns them into daily lessons, flashcards and listening drills for the grandkids abroad.
- **Type:** mobile app (iOS first)
- **Why it's interesting:** Heritage learners are a proven paying niche: Tahanan, a Tagalog app for Filipino-heritage learners, shows $516k total revenue on [TrustMRR](https://trustmrr.com/startup/tahanan-tagalogapp-com) and reached $18.8k in 30 days with fast growth ([TrustMRR newsletter](https://trustmrr.com/newsletter/this-app-for-arborists-grew-500k-in-a-month)). Many diaspora languages have no Duolingo course at all (Persian has several "add Persian to Duolingo" petitions: [change.org](https://www.change.org/p/add-persian-farsi-to-duolingo-d1538f88-bff7-4db4-8637-ed574f137b85), [Clozemaster](https://www.clozemaster.com/blog/persian-farsi-duolingo/)), and dialects are never covered.
- **Angle:** Every other app teaches the textbook version of one language. This one teaches *your family's* version (Gurian Georgian, Shirazi Persian, Ilocano, Sicilian…), in a voice you love, and works for any language a transcription model can handle. The grandparent side is a one-button "record today's phrase" screen; the learner side is a daily 5-minute lesson with streaks. The emotional hook ("hear Nana say it") is what makes people pay and share.
- **First 100 users:** Diaspora communities (Georgian, Armenian, Iranian, Filipino, Indian Facebook groups and subreddits); short TikToks of grandparents teaching a word; one free family, paid for extra learners/features. The grandparent invites the family: built-in loop.
- **Money:** App Store subscription (~$7.99/month or $49/year per family); App Store pays out to Georgia.
- **Build:** MVP = recording app for the elder, AI transcription + translation + lesson builder, spaced-repetition player. ~4–6 weeks. Cost ~$50–150/month (speech-to-text and LLM calls scale with use).
- **Biggest risk:** Transcription and translation for small languages and dialects can be poor, and lessons depend on the elder keeping at it; if families stop recording after two weeks, the app runs out of content.
- **Claude:** creativity 8/10 (no one teaches a family's own dialect in a relative's voice), idea 6/10 (strong emotion and proven niche, but content supply and retention are unproven).
- **You:** creativity 8/10, idea 6/10. Note: _
- **Status:** new

#### 4. Krillion Maker: a daily rare-answer game for any community
- **Pitch:** Any streamer, subreddit, Discord or fandom gets its own daily "rare answers score more" game on its own link in five minutes; their community plays, they get a leaderboard.
- **Type:** website (playful / social)
- **Why it's interesting:** Krillion is the biggest daily game of the moment (~6M daily players: [Euronews](https://www.euronews.com/2026/12/05/krillion-whos-playing-the-online-trivia-game-thats-blowing-up-the-internet)), and communities are already hand-building themed copies within weeks: Fortnite Krillion, Minecraft's [Mineillion](https://www.craftmc.net/games/mineillion), Bible trivia GodPath, celebrity-scandal Hell of Fame ([allthedles](https://allthedles.com/new/)). Demand for "our own version" is visible; nobody offers a builder (searching turns up only Discord quiz bots).
- **Angle:** Rarity comes from the crowd, not a fixed list: each prompt's valid answers are AI-drafted and approved by the creator, and scores come from how few players in *that* community gave the same answer (Pointless-style). Creators can let AI suggest a week of prompts from their topic; players see "only 2% of r/formula1 said that".
- **First 100 users:** DM moderators of mid-sized fandom subreddits and Discords and small streamers; every game page carries "make your own" (each creator brings their audience).
- **Money:** Free for small communities; $9–19/month for custom branding, scheduled weeks of prompts, embeds and stats, via Paddle/Lemon Squeezy.
- **Build:** MVP = prompt editor with AI answer suggestions, public play page, rarity scoring, share card, leaderboard. ~2–3 weeks. Cost ~$20–60/month.
- **Biggest risk:** Creators may play for a week and stop posting prompts, and Krillion itself could add custom games; also the "Krillion" name can't be used, so it needs its own brand.
- **Claude:** creativity 6/10 (turns a hit format into a tool for communities), idea 6/10 (clear signal people want themed versions, unclear how many creators will pay).
- **You:** creativity 5/10, idea 7/10. Note: _
- **Status:** new

### 2026-12-09 morning

Still no ratings, so no new taste lessons. Last run leaned on Krillion and TrustMRR; this one looked elsewhere: young apps climbing the US top-grossing chart, the new iPhone Duo foldable, and daily-game mechanics nobody has turned into a habit yet. Only three ideas passed this time.

#### 1. Earshot: guess where on Earth you are, by sound alone
- **Pitch:** Every day, five real field recordings (a Tbilisi bazaar, a Tokyo train platform, an Amazon dawn chorus); listen, drop a pin on the map, closer scores more.
- **Type:** daily game (web, with an unlimited mode)
- **Why it's interesting:** Pin-drop geo dailies are a proven habit (GeoGuessr-style dailies keep launching: [PlayPinDrop](https://playpindrop.app/about), [The Pudding's "Where"](https://pudding.cool/games/where), campus copies like [Guess Cornell](https://www.cornellsun.com/article/2026/12/cornellian-sibling-duo-create-new-daily-puzzle-game-guess-cornell), "played thousands of times" within weeks). Sound-only geo-guessing exists only as one-offs: a 2026 hackathon project with AI-generated audio ([EchoGuessr](https://devpost.com/software/echoguessr)), a research demo ([audio geolocation game](https://risingzhang-audiogeoloc.hf.space)), an old [National Geographic sound quiz](https://www.nationalgeographic.com/science/article/160323-global-sound-quiz). Nobody runs it as a polished daily with streaks and sharing.
- **Angle:** Real recordings, not AI. Clues unlock in layers (ambience first, then a snippet of local speech or a street vendor, then a bird) and each unlock costs points, so good ears win. After each round: a photo of the spot and one line on what you heard ("that's the Georgian *marshrutka* door"). Works great on a phone with headphones on a commute, unlike photo-based geo games.
- **First 100 users:** r/geoguessr, r/WebGames, r/fieldrecording, the dles lists ([allthedles](https://allthedles.com/new/), [todaysdailies](https://todaysdailies.com/new-daily-games)); shareable emoji result with total distance; short TikToks "where is this? 🎧".
- **Money:** Ads on results, then $2.99/month or $19/year (Paddle/Lemon Squeezy): archive, themed packs (cities, nature, train stations), private friend leagues. Same honest caveat as every daily game: money only comes at scale.
- **Build:** MVP = curated library of ~500 clips, daily picker, map + scoring, layered clue unlocks, share card, streaks. ~2 weeks plus curation. Audio source: CC0 / CC-BY geotagged recordings from Freesound and Wikimedia Commons, downloaded and self-hosted with attribution (Freesound's *API* is non-commercial only, [terms](https://freesound.org/docs/api/terms_of_use.html), so either license it or self-host the openly licensed files), plus player-submitted recordings later. Cost ~$10–30/month (static hosting + CDN for audio).
- **Biggest risk:** Sound is much harder than photos; if most rounds feel like random guessing it won't stick. Difficulty curation (clear, characteristic clips) decides it, and the library needs steady new clips.
- **Claude:** creativity 8/10 (a familiar habit loop on a sense no daily game uses), idea 6/10 (fun and shareable, but unproven difficulty and the usual weak daily-game monetization).
- **You:** creativity 9/10, idea 8/10. Note: _
- **Status:** new

#### 2. Tent Party: face-to-face party games for the iPhone Duo
- **Pitch:** Stand the foldable iPhone up like a tent between two or four friends; each side sees its own screen, so you can play hidden-information games (Battleship, Guess Who, Codenames-style clue giving, bluffing games) on one phone.
- **Type:** mobile app (iOS, iPhone Duo)
- **Why it's interesting:** The iPhone Duo is a brand-new canvas ($2,000 device, supply-limited with [shortages "with no end date"](https://macrumors.com/2026/11/02/iphone-duo-shortages-no-end), reports of up to [~6M sold](https://techstory.in/apple-may-have-just-sold-6-million-iphone-duos/), unconfirmed). Fold-native apps are getting press for free ([TechCrunch](https://techcrunch.com/2026/10/24/these-clever-apps-show-off-the-iphone-duos-potential/), [Axios](https://axios.com/2026/10/05/apple-iphone-duo-foldable-walkman-app)), and the first one-off hidden-info games are appearing ([Battlefleet Duo](https://www.ithinkdiff.com/battlefleet-duo-iphone-duo-naval-board-game/): free with 2 battles/day, one-time unlock; Twofold for tabletop pieces). Owners of a $2,000 phone want to show it off and pay for apps. Most games are still single ideas, not a party pack.
- **Angle:** One app, a growing pack of short party games designed only for tent mode (each player's half is private), plus a "pass the fold" mode. It's the thing a Duo owner opens at dinner to show friends what the fold does, which is also how it spreads.
- **First 100 users:** Apple's own Duo app collections and press roundups (they are hungry for examples), r/iphone and Duo-owner communities, short videos of two people playing across a folded phone. Pitch to App Store editorial early.
- **Money:** App Store: free with 2 games, $4.99–$9.99 one-time unlock or new-game packs; App Store pays out to Georgia.
- **Build:** MVP = 3 games (Battleship, Guess Who-style, word clue game), SwiftUI with Duo posture APIs. ~3–4 weeks. You'd need access to a Duo for testing (or the simulator at first). Cost ~$10/month.
- **Biggest risk:** Small, uncertain install base and a short novelty window: Apple or big studios could fill the niche, and the market caps out low if the Duo stays a niche luxury device. Testing without owning a $2,000 phone is hard.
- **Claude:** creativity 7/10 (games that only make sense on a new form factor), idea 5/10 (real early-mover chance and paying owners, but a small, risky market).
- **You:** creativity 3/10, idea 3/10. Note: _
- **Status:** new

#### 3. Honest settlement finder: class-action payouts without the billing traps
- **Pitch:** An app and website that tells US consumers which class-action settlements they qualify for (from brands they've bought), reminds them before deadlines and walks them to the official claim form, with fair, transparent pricing.
- **Type:** mobile app (iOS) + website
- **Why it's interesting:** "Class action settlement finders" are one of the fastest-growing young app concepts on the US top-grossing chart in Nov 2026 (Settlemate, ClaimHunt, Collect: [Fledly](https://fledly.app/blog/young-apps-us-top-grossing-november-2026/)). ClaimHunt launched Nov 2025 and has 100k+ downloads at $13.99/month or $39.99/year ([LegalHelp](https://legalhelp.us/claimhunt-class-action-app-costs-data-and-competitors/)). The leaders are weak: Settlemate reviews complain of surprise annual charges, refused refunds, dead or expired claim links and stale settlements ([reviews](https://justuseapp.com/en/app/6737785495/settlemate-class-actions/reviews)), and it also takes a cut of payouts.
- **Angle:** Be the trustworthy one: free list and deadline alerts, every settlement checked daily for "still open", clear "needs proof of purchase / no proof needed" labels, estimated payout, and a one-time or cheap yearly plan for personalised matching (you tick brands, services and devices you've had; it alerts when a new settlement fits). The website has one plain page per settlement, which ranks for the "<brand> settlement claim" searches that spike every week.
- **First 100 users:** SEO pages for new settlements (high-intent searches), r/personalfinance and r/beermoney style threads, TikToks "you may be owed money from X".
- **Money:** App Store subscription ~$19.99/year or $29.99 lifetime; web via Paddle/Lemon Squeezy. No payout cut.
- **Build:** MVP = settlement database curated from official claim-administrator sites and court notices (public pages; AI extracts eligibility, deadline, proof rules; a human-checked weekly batch), brand-picker onboarding, matching and push reminders, SEO site. ~3–4 weeks. Cost ~$20–60/month. Curation takes maybe 2–3 hours a week.
- **Biggest risk:** Crowded and US-only, with a free competitor backed by a fintech (Catch by Kikoff); winning depends on SEO and trust, and settlement data needs constant upkeep. Ads in this category are expensive.
- **Claude:** creativity 3/10 (a straight "better version" of a hot category), idea 7/10 (proven willingness to pay, visibly weak incumbents, no sales calls).
- **You:** creativity 2/10, idea 2/10. Note: _
- **Status:** new

### 2026-12-09 evening

Still no ratings, so no new taste lessons. This run looked somewhere new: the US Top Paid iPhone chart (indie "aesthetic" apps), this week's Show HN front pages, Reddit "I wish there was an app" requests, and the newest daily games. Most candidates already exist in good-enough form, so only one passed. Checked and dropped (don't re-propose): retro TV-style weather app (RetroWeather and others exist), cassette-style voice memo app, page-a-day calendar app, return/warranty trackers (a dozen small ones), one-prompt daily drawing games (Doodle Daily, Doodlocracy), "radio of bands playing in your city tonight" (WhatUpSF, Deli Radio died before; weak money), "where your savings last" map (wheretoretire.app launched on Show HN 7 Dec), check-in apps for people living alone (crowded since "Are You Dead?").

#### 1. Burner: a daily murder mystery inside the victim's phone
- **Pitch:** Every day, everyone gets the same stranger's unlocked phone: messages, photos, calendar, notes, bank alerts, location history. Find the lie, name who did it, in about 10 minutes.
- **Type:** daily game (mobile-first web, App Store app later; daily case + archive)
- **Why it's interesting:** "Search a fictional phone for clues" is a proven paid format on mobile: Untraced: Find the Suspect has 4.5K ratings (4.6★), an estimated ~100K downloads and ~$100K revenue from a weekly/yearly subscription plus hint packs ([tracker](https://theapplaunchpad.com/app-store-tracker/6817187484)), and it sits in the US Top Free chart this week ([dailylaunch](https://dailylaunch.org/source/app-store)); Duskwood, a chat-on-a-phone detective story, has run eight episodes ([App Store](https://apps.apple.com/app/id1479430106)). On the daily side, Clues by Sam, a no-guessing deduction daily, passed 50,000 daily players by word of mouth and sells pay-what-you-want puzzle packs ([Wikipedia](https://en.wikipedia.org/wiki/Clues_By_Sam)). Existing daily murder games (Daily Murder, Daily Detective) are grids and interrogations with little traction ([Daily Murder](https://www.producthunt.com/products/daily-murder), [Daily Detective](https://www.producthunt.com/products/daily-detective)); nobody does the phone-snooping format as a shared daily case.
- **The angle:** The phone *is* the puzzle, which is more fun to explore than a clue grid and perfect on a phone. One shared case a day means people talk about it ("did you catch the deleted photo?"). Scoring rewards efficiency: fewer apps opened and fewer hints = higher score, and you must point to the piece of evidence that proves it (no lucky guesses, like Clues by Sam). Mon easy → Sun hard. Cases are generated: an LLM writes the story and the phone contents from a fixed "crime template", a small solver checks that exactly one suspect is provable from the evidence, and you review each case in a few minutes before it goes live (batch a week at a time).
- **First 100 users:** r/WebGames, r/dailygames, r/whodunnit-style mystery subs and the dles lists ([allthedles](https://allthedles.com/new/)); spoiler-free share card ("Solved in 6 taps 🔍📱 · Case #12"); short TikToks scrolling a case's phone ("can you spot it?").
- **Money:** Free daily case. Paid via Paddle/Lemon Squeezy: archive + case packs (pay-what-you-want or ~$4.99/pack, as Clues by Sam does), or $2.99/month supporter. Later the App Store app with the same model (App Store pays out to Georgia). Ads on the results page only.
- **Build:** MVP = fake-phone UI (Messages, Photos with AI-made images or captions, Notes, Calendar, Maps timeline, Bank), case schema, generator + solver check, daily scheduler, scoring, share card, streaks. ~3 weeks. Cost ~$20–60/month (static hosting, small DB, LLM + image generation for a week of cases at a time).
- **Biggest risk:** Case quality. A generated mystery that is unfair, obvious or contradictory kills the daily habit, so the solver check and your review step decide everything, and that review is ongoing manual work (maybe 1 hour a week). Phone-detective apps also lean on long stories; a 10-minute daily version has to stay rich without becoming a chore.
- **Claude:** creativity 7/10 (a proven mobile format turned into a shared daily ritual with provable answers), idea 7/10 (format with paying users and a daily-habit loop like Clues by Sam; content generation is the hard, defensible part).
- **You:** creativity 7/10, idea 7/10. Note: _
- **Status:** new

### 2026-12-10 morning

Still no ratings, so no new taste lessons. This run looked somewhere new: the last six weeks of TrustMRR's verified fastest-growers (Nov–Dec 2026), the apps climbing the US App Store this week (Frenzy, #3 free), new developer platforms (Siri App Intents), and the anti-AI game trend. Only one idea passed. Checked and dropped (don't re-propose): grocery receipt "price book" apps (flooded in 2026: GrocSnap, Price Book, Grocyy, GoneUp…), AI-made printed photo books like Tangible ($9k/30d on TrustMRR, but PastBook, Popsa, Motif, Mixbook exist and physical goods can't go through Paddle/Lemon Squeezy), camera-roll "Wrapped" year recaps (dozens of apps plus Google Photos' own recap), Orthodox calendar/fasting apps (at least five launched in 2026), AI SVG/clip-art libraries for Cricut (Cricut launched its own AI designer), satellite snow maps for ski touring (ExoSnow, onX, Outmap), satellite "watch your off-plan building" alerts (free 10 m imagery is too coarse to show floors). Revisit in spring 2027: apps built on Siri's new App Intents "skills" (App Store submissions open then: [Digital Trends](https://www.digitaltrends.com/computing/apple-opens-siri-ai-to-all-developers-allowing-more-advanced-third-party-app-controls/)).

#### 1. Humanest: prove you're the human
- **Pitch:** Every day, one prompt ("Describe your fridge right now", "Worst advice you ever followed"). You get 90 seconds to answer. Then you judge other players: each answer is hidden among three AI-written decoys, and you try to spot the human. You score for spotting humans and for being spotted.
- **Type:** daily game (mobile-first web; daily round + archive)
- **Why it's interesting:** "Humans vs AI" games keep going viral. *Your AI Slop Bores Me* (players pretend to be a chatbot answering strangers) took off in March 2026: thousands of players, overloaded servers, coverage in [Kotaku](https://kotaku.com/ai-llm-slop-new-free-game-2000677087), [Daily Dot](https://dailydot.com/your-ai-slop-bores-me-game), [Gizmodo](https://gizmodo.com/your-ai-slop-bores-me-gives-you-a-chance-to-see-how-the-sausage-is-made-2000732431) and [Know Your Meme](https://amp.knowyourmeme.com/memes/sites/your-ai-slop-bores-me). AI21's *Human or Not* got over 1.5 million players and 10 million+ chats in its first month ([paper](https://ar5iv.labs.arxiv.org/html/2305.20010)), but it was a one-off with live matchmaking and no daily habit. The daily versions so far only compare AI with AI (*AI Vibe Check* ran Sep–Nov 2026, 348 players, now ended: [site](https://aitrainer.work/vibe-check)) or guess the model's next word (*Daily Logits*: [Trend Hunter](https://www.trendhunter.com/trends/daily-logits)). No one runs it as a daily game where real people write the answers.
- **The angle:** Writing "like a human" is the skill being tested, which goes against the AI-slop mood of the moment and is fun to talk about ("everyone found me because I mentioned my cat"). The game is asynchronous, so no live matchmaking and no cold empty lobbies: you judge answers written by players earlier in the last 24 hours. The decoys get harder over time: each prompt's AI answers are drafted by several models told to write casually and with typos, and the ones players most often mistake for human are kept. At the end you see your "tells" (what gave you away). Friend leagues: your group's answers against the AI.
- **First 100 users:** r/WebGames, r/dailygames, the dles lists ([allthedles](https://allthedles.com/new/), [todaysdailies](https://todaysdailies.com/new-daily-games)), Hacker News (the anti-slop theme does well there); a spoiler-free share card ("Found by 5/7 🧍 · Spotted 4/5 humans · Day 12"); TikToks of "which one is the human?".
- **Money:** Free daily round. A $2.99/month or $19/year supporter plan via Paddle/Lemon Squeezy: archive, private friend leagues, your personal "tells" report, extra rounds. Later and only with clear consent in the terms: the dataset of human-vs-AI judgments could be licensed to AI-detection and evaluation researchers. Same honest caveat as every daily game: money comes at scale or from the subscription.
- **Build:** MVP = daily prompt scheduler, 90-second answer box, moderation (LLM or moderation-API filter before anything is shown), decoy generation with 2–3 models, judging rounds of 5 lineups, scoring, streaks, share card. Seed the first days with answers from friends. ~2 weeks. Cost ~$20–50/month (static hosting, small DB, LLM calls for decoys and moderation).
- **Biggest risk:** It is user-generated text, so moderation decides whether it feels safe (one offensive answer in a lineup ruins it). Second: if the decoys are too easy or too hard, the game is dull, and tuning them is ongoing work. And it needs enough daily players for fresh human answers; with very few players the same people judge each other.
- **Claude:** creativity 8/10 (a proven viral theme turned into a daily habit where humans, not models, are the content), idea 6/10 (strong talk-value and shareability, but user-generated content needs moderation and money is the usual weak spot for daily games).
- **You:** creativity 9/10, idea 7/10. Note: not sure how youre gonna moderate answers. someone can just enter random words idk how to deal with that
- **Status:** new

### 2026-12-10 owner's own idea

#### Smart questions: a daily "What? Where? When?"-style game
- **Pitch:** one (or a few) daily question(s) in the style of the TV quiz "What? Where? When?" (რა? სად? როდის? /
  Что? Где? Когда?): questions you can't just look up or remember, but can work out by reasoning from clues
  in the question itself. Same question for everyone, timer, streaks, spoiler-free share, compare with friends,
  unlimited/archive mode.
- **What exists (checked 2026-12-10):** Russian-language question-bank apps (the licensed "Что? Где? Когда? online",
  reviews say it often doesn't launch and looks abandoned; "Знаток ЧГК" with ~250,000 questions from db.chgk.info).
  These are archives to grind, not a shared daily ritual. In English: daily trivia (The Daily Question, Rabbithole
  chain trivia), riddle apps (Noggin, Riddle of the Day). No clear daily, shareable, ChGK-style deduction game found.
- **Watch out:** the show's name is a trademark, and questions in existing databases are written by named authors,
  so we must not copy them; write our own. Writing good deducible questions is the hard part (and the moat).
  Strong local angle: big ChGK culture in Georgia and the post-Soviet world; launch in English + Georgian + Russian.
- Claude: creativity 7/10 (the format is famous, but as a global daily shareable game it seems to be missing), idea 8/10 (proven love for this question style; quality of questions is the whole game).
- You: creativity 10/10, idea _/10. Note: my own idea
- Status: liked
