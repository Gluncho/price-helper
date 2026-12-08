# Daily business ideas

A scheduled agent researches and adds 4–5 new ideas here every day.
Each run reads this file and `log.md` first, so it never repeats an idea.

## Who the ideas are for

- Solo founder in Tbilisi, Georgia. Strong software engineer (CS + maths, backend, IAM), builds fast with Claude / AI coding agents.
- Budget: about $100–300 a month. No employees.
- Goal: $10,000 a month, then more. Little ongoing manual work.
- **No calls with customers.** Self-serve sign-up and payment; chat or email support is fine. So B2B that needs sales calls is out.
- Market: international, Georgia, or both.

## Hard filters (an idea must pass all of them)

1. **No dependence on scraping sites that block bots.** Georgian retailers (Zoommer, Alta, Elite, Ultra, PCShop) block servers via Cloudflare. Never get around a block. Data must come from open sources, official APIs, user input, or content we generate.
2. **Payments must work from Georgia.** Stripe accounts are not available for Georgian businesses; use Paddle / Lemon Squeezy (merchant of record), Shopify billing, or Apple's App Store. Google Play paid apps reportedly don't pay out to Georgia: check before suggesting Android-paid ideas.
3. **Only three kinds of product:** a **website / web app**, a **mobile app**, or a **daily game** (or a game with daily + unlimited modes).
   **Not wanted:** Shopify apps or any plugin/app sold inside another company's platform or store (Shopify, WordPress, Chrome Web Store as the main product, Slack apps, etc.), Microsoft / Entra / M365 products, security or compliance tools, legal-document generators.
4. Buildable by one person with AI in weeks, not months. Low infrastructure cost.
5. Evidence of demand: someone already pays for something similar, or there are real search / Reddit / review signals. Cite sources.

## Variety

Each day's ideas should differ in style from each other, for example one daily game, one consumer
mobile app, one useful website/tool, one playful or social idea, one "better version of something
popular". Don't send four variations of the same thing.

## Ratings

Every idea gets two scores from 1 to 10, from Claude and later from the owner:

- **Creativity:** how fresh and original the idea or its angle is.
- **Idea quality:** how good the idea itself is: does it solve a real problem or give real fun, would people
  actually use it and come back, can it make money. Existing competitors do NOT automatically lower this
  score: the owner is fine competing if the angle is good.

The owner fills in his scores in `log.md`. Each daily run reads every rated idea, compares the owner's
scores with Claude's, and updates `taste.md` with what it learned about his taste. Then it uses
`taste.md` to steer the day's research and choices.

## What the owner liked

- Krillion (krillion.io): a solo-built daily trivia game where rare answers score more, with friend comparison and an unlimited mode. Daily games and things people come back to every day appeal to him.
- Copying a proven product and doing it better, rather than inventing something speculative.
