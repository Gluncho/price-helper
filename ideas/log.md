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

### 2026-12-10 evening

No new ratings since this morning's taste update, so this run used the lesson that thinking and "aha" beat recall and plain tools (and that Claude under-rates fresh daily games). New places looked: strategy/game-theory games (Blotto, minority games, crypto elimination shows), this year's App Store and Google Play award lists, and paid puzzle games on Steam (deciphering, two-player co-op). Checked and dropped (don't re-propose): daily lateral-thinking / yes-no riddle games (Tiny Mysteries, Danetki apps, Situation Puzzle), daily "real court case, guess the verdict" (Verdict by Daily Joe already does exactly this), AR escape rooms in your own home (Escape Your House, Escape the World), daily chess-with-changing-rules puzzles (Totally Normal Chess Daily Mini), daily player-made Codenames puzzles (official Codenames Daily), daily invented-language decoding on its own (Neograms). Not proposed because the owner is already building it: anything ChGK-style.

#### 1. Last Mind Standing: a weekly survival season of mind games against everyone
- **Pitch:** Every day, one 30-second strategy move against the entire player base (split 100 troops over 5 forts, pick 2/3 of the average, pick the lowest number nobody else picks, join the smaller side…). The bottom third is knocked out of this week's season; Sunday's survivors play the final.
- **Type:** daily game (mobile-first web; weekly season + a daily standalone score for those knocked out)
- **Why it's interesting:** These are puzzles about *how other people think*: you win by reasoning one level deeper than the crowd, which is the "work it out" pleasure the owner likes, with a social twist. FiveThirtyEight's "Battle for Riddler Nation" (Colonel Blotto against all readers) ran for years and its entries became public datasets ([data](https://datahub.io/core/five-thirty-eight-datasets/datasets/riddler-castles)). Elimination formats pull crowds: *Crypto: The Game* (a Survivor-style online game with daily challenges) sold out its second season in 13 minutes and was bought by Uniswap ([Wikipedia](https://en.wikipedia.org/wiki/Crypto:_The_Game)). Async multiplayer is having a moment: *Worst Class Ever*, an async teacher-vs-students game, was Steam's #1 new release in November with 1M+ units ([GameDiscoverCo](https://newsletter.gamediscover.co/p/november-2026s-top-new-pc-and-console)). A 2026 paper found humans still beat LLMs in a Blotto tournament ([arXiv](https://arxiv.org/pdf/2605.22095)), a ready-made hook. The only daily version found is *FRONTS* (Blotto only, a simulated crowd, one commit, no traction: [GitHub](https://github.com/tstockham96/fronts)): one game alone isn't enough, the season is what's missing.
- **The angle:** (1) A week-long season with knock-outs gives Squid Game / Traitors tension and a reason to come back tomorrow. (2) A different game each day, so you learn a new way of thinking every day (Blotto, beauty contest, lowest unique number, minority vote, sealed-bid auction, public-goods game, final duel). (3) The top AI models play every day too, labelled, so the leaderboard answers "did you outthink Claude and GPT today?". (4) After midnight, a "how the world thought" chart shows the levels of reasoning ("you were level 2; 64% stopped at level 1"), the aha moment. **Practical problems up front:** no text, only numbers, so there's nothing to moderate; content is rules and parameters, not writing, so it never runs out; multi-accounts are the main cheat (they help in "lowest unique number"), so sign-in with Apple/Google is required for the season, while anonymous play still counts on the daily board; new players can join the daily game any day and the next season every Monday.
- **First 100 users:** r/gametheory, r/WebGames, r/dailygames, the dles lists ([allthedles](https://allthedles.com/new/)), Hacker News ("humans vs LLMs at Blotto" is an HN-friendly title); spoiler-free share card ("Survived day 4 of 7 · level 3 thinker · beat 4 AIs 🧠"); private seasons for friend groups and offices.
- **Money:** Free daily and public season. Supporter plan $2.99/month or $19/year via Paddle/Lemon Squeezy: private seasons for groups bigger than 8, full reasoning stats and history, extra weekend games. Later: sponsored seasons (a brand or a newsletter runs "its" week). Same honest caveat as every daily game: money comes at scale.
- **Build:** MVP = 7 game engines (each is a small scoring function), daily scheduler, midnight resolution job, season brackets, LLM players via API once a day, results charts, share card, sign-in. ~2–3 weeks. Cost ~$15–40/month (static hosting, small DB, a few LLM calls a day).
- **Biggest risk:** Some of these games only get interesting with hundreds of players (with 20 players, "lowest unique number" is noise), and knocked-out players may stop coming for the rest of the week. Friend seasons and a daily score that counts even when you're out are the fixes, but cold start is real.
- **Claude:** creativity 8/10 (classic game theory turned into a weekly elimination show with AIs in the field; nobody runs it), idea 7/10 (zero content cost, nothing to moderate, strong talk value; needs a crowd to shine).
- **You:** creativity 8/10, idea 9/10. Note: _
- **Status:** new

#### 2. Babel Key: learn a real language by cracking it like a code
- **Pitch:** A language app where every lesson is a decipherment puzzle: you get a few real sentences with their translations, work out the rule yourself ("so *-s* means plural and the verb goes last"), then prove it by translating new sentences. Start with scripts that look impossible: Korean, Japanese kana, Greek, Russian, Georgian.
- **Type:** mobile app (iOS first), with a free "crack of the day" puzzle on the web
- **Why it's interesting:** Deciphering a language is one of the most loved puzzle feelings in games: *Chants of Sennaar*, a whole game about decoding invented languages, has ~32,000 Steam reviews at a perfect score and an estimated ~$12M revenue ([games-stats](https://games-stats.com/steam/game/chants-of-sennaar/); GMTK on why it works: [Mark Brown](https://gmtk.substack.com/p/a-puzzle-game-where-you-decipher)). Linguistics Olympiad puzzles ("Rosetta stone problems") are the same thing with real languages and run as school competitions in many countries ([UKLO](https://www.uklo.org/)). The existing apps only use *invented* languages as a pastime (*Neograms* daily, *Alien Language: Logic Puzzle*: [dlehunt](https://dlehunt.com/game/neograms), [Google Play](https://play.google.com/store/apps/details?id=com.alienlanguage&hl=en)), while language apps for real languages are drills and flashcards. Language learning is one of the biggest-earning app categories, and people already pay monthly.
- **The angle:** The thing you crack is a real language, so the fun has a payoff: after a week you can read Hangul and build simple Korean sentences, and you remember the rules because you found them yourself (the "generation effect"). Every solved puzzle shows "You just discovered the Korean topic marker". Cracked words go into spaced repetition. **Content supply and accuracy up front:** sentence sets are generated by an LLM from a hand-written grammar plan for each course, then checked automatically (every new sentence must be explainable by the rules shown so far) and once by a paid native speaker per course (~$200–500, a one-off), not per day.
- **First 100 users:** The daily web puzzle as the hook ("Crack today's Korean in 3 minutes", shareable), r/languagelearning, r/Korean, r/LearnJapanese, puzzle subreddits, Chants of Sennaar fans (r/ChantsOfSennaar), short TikToks: "you can read this Korean sign in 60 seconds, watch".
- **Money:** App Store subscription ~$6.99/month or $39.99/year after the first free chapter (App Store pays out to Georgia); web via Paddle.
- **Build:** MVP = puzzle player (sentence pairs, tap-to-annotate glyphs, answer checking with accepted variants), grammar-plan format, generator + consistency checker, spaced repetition, one full course (Korean reading + basic sentences, ~40 lessons). ~4–6 weeks. Cost ~$30–80/month plus the one-off native review per course.
- **Biggest risk:** Decoding teaches reading and grammar well, but not listening or speaking, and progress is slower than drills; people may love the first 10 lessons and then go back to Duolingo for "real" learning. It has to be sold as "the fun way to crack the script and grammar", not as a complete course.
- **Claude:** creativity 8/10 (the decipherment thrill that sells puzzle games, applied to real languages instead of invented ones), idea 6/10 (huge paying category and a strong hook; long-term retention against Duolingo is unproven).
- **You:** creativity _/10, idea _/10. Note: maybe createive and good but i just dont wanna do this
- **Status:** new

#### 3. Other Half: a 5-minute daily puzzle for two people on two phones
- **Pitch:** Every day, you and your partner (or best friend, or sibling abroad) each open the same puzzle on your own phone, but each sees only half: one has the map, the other the landmarks; one has the coded message, the other the key. Talk it through, solve it together, keep your pair streak alive.
- **Type:** mobile app (iOS first; the web version works for the partner who doesn't install)
- **Why it's interesting:** "Each player sees different information and must talk" is a proven paid format: *The Past Within* (Rusty Lake, $5.99, two players on two devices) sold an estimated ~1M copies on Steam alone with 94% positive reviews ([SteamData](https://steamdata.ai/game/1515210)); *Big Walk*, a co-op communication puzzle game, passed 1M copies in August ([GameDev.net](https://gamedev.net/news/5018-big-walk-has-sold-over-1-million-copies-worldwide/)) and is a 2026 App Store Award finalist ([Apple](https://apple.com/newsroom/2026/11/meet-the-2026-app-store-award-finalists)). Couples and long-distance pairs actively look for things to play together ([couples game lists](https://www.blog.udonis.co/top-games/mobile-games-for-couples), [long-distance guides](https://longdistance.net/activities-and-travel/virtual-escape-room-date)), but those games are one-off 2-hour stories you finish once. Only a few small apps do two-phone puzzles at all (e.g. a bedtime game in *Ponoki*: [site](https://ponoki.app/blog/long-distance-relationship-games)).
- **The angle:** A daily ritual for two, not a one-off game: 5 minutes, a shared pair streak (like Snapchat streaks, but earned by thinking together), easier on Monday and a longer "case" on Sunday, and a weekly story that ties the days together. It's built for the moment couples and long-distance friends already have (the evening call). **Practical problems up front:** puzzles are generated from templates where the split of information is designed so neither half can be solved alone (split maps and mazes, cipher + key, two views of a room that differ, logic grids with clues divided between phones), and a solver checks that each puzzle has exactly one answer. No user-written content, nothing to moderate. Cheating (one person screenshotting both halves) only spoils your own fun.
- **First 100 users:** The invite is built in: every new player must bring their other half. r/LongDistance, couples TikTok/Reels ("we tried solving a puzzle where each of us sees half"), r/puzzles, Rusty Lake and Big Walk fan communities.
- **Money:** Free daily puzzle. Pair subscription ~$3.99/month or $29.99/year (one payment covers both people) via App Store (pays out to Georgia) or Paddle on the web: archive, Sunday cases, themed packs (anniversary, holiday). Pay-per-pack for those who won't subscribe.
- **Build:** MVP = pairing by code/link, realtime room (Supabase or similar), 4 puzzle templates with generators and a solver check, pair streak, share card. ~3–4 weeks. Cost ~$20–50/month.
- **Biggest risk:** Both people have to be free at the same time every day, which is harder than a solo daily game; if one partner drops off, the pair churns. A good fallback is needed (an async mode where one half is recorded and played later). And generated two-person puzzles must stay fun, not just solvable.
- **Claude:** creativity 7/10 (the two-device co-op format that sells on Steam, turned into a daily ritual for pairs), idea 7/10 (clear paying audience in couples, built-in invite loop, content generated by templates; scheduling two people is the weak point).
- **You:** creativity 7/10, idea 8/10. Note: idea is good, but main thing here is to have quality puzzles. i am not sure how to create thta. 
- **Status:** new
