# Influencer Data

Find Instagram, TikTok, YouTube and LinkedIn influencers by niche and by who their audience is, check fake followers and audience demographics, get creators' business emails, and estimate what a post costs, by asking Claude.

The plugin adds six skills and connects the [Influencer Data](https://apify.com/influencer-data) Actors on Apify as tools. The data comes from an index of 450M+ public creator profiles, so there's no Instagram, TikTok or LinkedIn login and nothing to scrape.

## Get started

1. Install the plugin. In Claude Code: `/plugin install influencer-data --marketplace influencer-data/influencer-marketing-skills`
2. Sign in to Apify when Claude first uses a tool (OAuth, no token to paste). A free Apify account works.
3. Ask in plain words, for example:
   - "Find 30 Instagram fitness creators with 10k to 100k followers, mostly real followers and at least 30% of their audience in the US."
   - "Which of these TikTok creators has the most followers who are women aged 18 to 34 in the UK?"
   - "Check @username for fake followers and tell me where their audience lives."
   - "Get the business emails for these 20 creators."
   - "Find LinkedIn creators who post about B2B SaaS and are still active."
   - "What are the best-selling lip oils on TikTok Shop, and which affiliates sell them?"

## Skills

| Skill | What it does |
|---|---|
| `influencer-search` | Turns a brief into filters: niche, size, engagement, Reels or video views, creator location, and audience country, gender, age, language and real-follower share. |
| `influencer-vetting` | Audience report per creator: countries, cities, age and gender, fake-follower and credibility shares, engagement percentile, growth, estimated price, and the share of followers in your target market. |
| `influencer-emails` | Creators' published business emails, for usernames you have or by niche. |
| `lookalike-influencers` | Creators similar to ones that already work for you, by audience or by content. |
| `linkedin-influencers` | LinkedIn B2B creators and Top Voices, with a live activity check, plus engagement rate and posting rhythm of any profile. |
| `tiktok-shop` | US TikTok Shop best sellers, store catalogs and the videos selling a product, plus the affiliates selling any product, with bio emails. |

Each skill tells Claude what a run costs and how to read the numbers, and states the cost before larger runs.

## Pricing

You pay per result on your own Apify account, with no subscription: for example $0.005 per creator found, $0.15 to $0.29 per audience report, $0.025 per email found and $0.0015 per TikTok Shop product on Apify's free plan, less on paid plans. Searches that find nobody, creators that can't be found and rows without an email aren't charged. Prices are on each Actor's page in the Apify Store.

## Data and privacy

The Actors return public profile data (names, bios, published business emails) and aggregated, anonymous audience estimates; no individual follower's data. The plugin itself stores nothing.

- **Where data goes:** only to Apify. The tools run through Apify's MCP server (`mcp.apify.com`); when an agent uses the Apify CLI or HTTP API instead, the same Actors are called at `api.apify.com`. No other service is contacted.
- **Retention:** run inputs and results stay in your Apify account for your plan's retention period, under [Apify's privacy policy](https://docs.apify.com/legal/privacy-policy). The Actors keep a rolling log of search requests, with a one-way hash in place of your Apify account id, to run and improve the service.

Source, examples and issues: [github.com/influencer-data/influencer-marketing-skills](https://github.com/influencer-data/influencer-marketing-skills).
