---
name: influencer-vetting
description: Vet Instagram, TikTok and YouTube influencers before a deal - audience demographics (audience countries, cities, age, gender, languages, interests), fake followers and audience credibility, engagement rate against similar accounts, follower growth, and estimated price per post, reel, story or video. Use when the user asks to "check fake followers", "audit an influencer", "is this influencer's audience real", "what's their audience by country", "influencer audience demographics", "how much should I pay this creator", "influencer rate card" or "vet these creators before a campaign". Runs the influencer-data/influencer-audience-report, instagram-audience-demographics, tiktok-audience-demographics, fake-follower-checker and influencer-price-calculator Apify Actors (pay per creator analysed). Also answers "what share of their audience is in my target market". Does not find new creators (use influencer-search).
license: MIT
metadata:
  author: Influencer Data
  version: "1.1.0"
  keywords: "influencer vetting, fake follower checker, audience demographics, influencer audit, audience credibility, engagement rate, influencer pricing, influencer rate card, instagram, tiktok, youtube, apify"
---

# Influencer vetting: audience, fake followers and price

Turn "are these creators worth it?" into one verdict per creator: who the audience is and where it lives, how much of it is real, how engagement compares with similar accounts, and what a post should cost, with the cost of the check stated first.

Disclosure: this skill routes to five pay-per-result Actors on the Apify Store built by the author of this skill: `influencer-data/influencer-audience-report`, `influencer-data/instagram-audience-demographics`, `influencer-data/tiktok-audience-demographics`, `influencer-data/fake-follower-checker` and `influencer-data/influencer-price-calculator`. No affiliate or tracking parameters are used.

## Example prompts

Prompts this skill handles:

- "Check these 10 Instagram creators for fake followers before we sign them."
- "What share of @natgeo's audience is in the US, and how old is it?"
- "Vet this TikTok shortlist: real audience, top countries, engagement, and a fair price per video."
- "How much should we pay this YouTuber for an integration?"

Out of scope (the boundary):

- Finding creators in the first place: use `influencer-search` or `lookalike-influencers`.
- Contact emails: use `influencer-emails`.
- Checking a creator's last few posts or a single post's stats: this skill reads the creator's profile-level report, not live posts.

## Prerequisites

- An Apify account ([sign up](https://console.apify.com/sign-up)). The free plan works, with lower limits (below).
- Authentication: the Apify MCP server with OAuth (sign in once, no token to paste), or `apify login` (Apify CLI). For the HTTP API, put the user's Apify API token in place of `YOUR_APIFY_TOKEN`.

## Workflow

1. **Pick the cheapest Actor that answers the question** (routing table). For a full vetting pass, run the audience report: it already includes credibility, the follower-type split, engagement benchmark, growth and estimated prices.
2. **Collect the creators** as `@handle`, `handle` or a profile link. A post, reel or video link also works: the Actor reads it as the creator who posted it. Mixed platforms are fine when each item is a profile link; bare handles use the `platform` input.
3. **State the cost and confirm above about $5** (Cost).
4. **Run, then judge** each creator with the rules below.
5. **Deliver** one row per creator: verdict, top audience country and share, audience credibility, real followers %, engagement rate and its percentile, and the price range if asked. Rows with a `status` other than `ok` were not charged; say why (`not_found`, `private`, `too_small`, `collecting`, `unavailable`).

### Actor routing

| The user needs | Actor | Price (free plan → Gold) |
|---|---|---|
| Full picture: audience countries, cities, ages, gender, languages, interests, credibility, follower types, engagement benchmark, growth, prices, similar creators | `influencer-data/influencer-audience-report` | $0.29 → $0.22 per report |
| Instagram only: audience plus the share of followers in the user's target market (`targetCountries`, `targetAgeRanges`, `targetGender`; optional `audienceSource: likers`), flat country, city and age-by-gender columns, real followers, notable followers | `influencer-data/instagram-audience-demographics` | $0.25 → $0.20 per report |
| TikTok only: audience plus target-market share, flat country and age-by-gender columns, average views, shares, saves | `influencer-data/tiktok-audience-demographics` | $0.19 → $0.155 per report |
| Fake followers only (Instagram) | `influencer-data/fake-follower-checker` | $0.15 → $0.12 per audit |
| Price per post, reel, story or video only | `influencer-data/influencer-price-calculator` | $0.12 → $0.10 per estimate |

The fake follower checker is Instagram-only. For TikTok and YouTube audience quality, use the audience report.

### Judging the numbers

- **Audience credibility** (`audienceCredibilityPercent`): the share of followers that look like real, active people. `fakeFollowerRisk` turns it into a label: Low at 75% and above, Medium from 60%, High below 60%.
- **Follower types:** `realFollowersPercent`, `suspiciousFollowersPercent`, `massFollowersPercent` (accounts following thousands of others) and `influencerFollowersPercent`.
- **Engagement:** `engagementRatePercent` is per follower on Instagram and per view on TikTok and YouTube, so compare it within one platform. `engagementPercentile` and `credibilityPercentile` compare the creator with similar accounts, which is fairer than a fixed threshold.
- **Fit:** check `topAudienceCountry` and `topAudienceCountryPercent`, plus `audienceCountries`, `audienceAges` and `audienceFemalePercent`, against the market the user is buying. With the demographics Actors, pass the market as targets and rank by `targetAudienceSharePercent` (country share × age-and-gender share, an estimate) and `estimatedTargetFollowers`; `targetFit` is High at 25%+, Medium 10–25%, Low under 10%.
- **Growth:** `followerGrowthPercent` over `growthMonths`. A sudden jump with low credibility is a warning sign.
- **Price:** `priceEstimates` (min and max per format, in `currency`) with `pricingFactors`. Treat it as a fair range for negotiating, not a quote.

## Run it

### Option A: Apify CLI

    cat > input.json <<'EOF'
    {
      "usernames": ["natgeo", "https://www.tiktok.com/@khaby.lame"],
      "platform": "instagram"
    }
    EOF
    apify actors call influencer-data/influencer-audience-report --input-file input.json \
      --json 2>/dev/null
    apify datasets get-items DATASET_ID --format json 2>/dev/null

The first command prints the run object; `DATASET_ID` is its `defaultDatasetId`. The fake follower checker takes only `usernames`. The audience report also takes `includePosts`, `includeSimilar` and `includeFullReport` (all `true` by default); set them to `false` for smaller rows.

### Option B: Apify MCP server

Connect `https://mcp.apify.com?tools=influencer-data/influencer-audience-report,influencer-data/fake-follower-checker,influencer-data/influencer-price-calculator` (OAuth sign-in on first use). Tools are named `influencer-data--influencer-audience-report` and so on.

### Option C: HTTP API

    curl -s -X POST "https://api.apify.com/v2/acts/influencer-data~influencer-audience-report/run-sync-get-dataset-items" \
      -H "Authorization: Bearer YOUR_APIFY_TOKEN" -H "Content-Type: application/json" \
      -d '{"usernames": ["natgeo"], "platform": "instagram"}'

Never put the token in the URL or in a file.

## Output

Audience report rows include: `platform`, `username`, `fullName`, `profileUrl`, `followers`, `avgLikes`, `avgViews`, `engagementRatePercent`, `engagementPercentile`, `creatorCountry`, `creatorLanguage`, `audienceCredibilityPercent`, `credibilityPercentile`, `realFollowersPercent`, `suspiciousFollowersPercent`, `massFollowersPercent`, `influencerFollowersPercent`, `topAudienceCountry`, `topAudienceCountryPercent`, `audienceFemalePercent`, `audienceMalePercent`, `topAudienceAge`, `topAudienceLanguage`, `audienceCountries`, `audienceCities`, `audienceAges`, `audienceLanguages`, `audienceInterests`, `followerGrowthPercent`, `priceEstimates`, `similarCreators` and `status`. Fetch the Actor's README (`apify actors info influencer-data/influencer-audience-report --readme`) for the full list.

## Cost

Each Actor charges per creator delivered; creators that aren't found, are private or have no data yet cost nothing. Paying again for the same creator within 30 days in the same Actor is free (repeats are free for 30 days per Apify user). Prices are the Store's as of December 2026; the Actor's Pricing tab is the authority.

Apify free plan: the audience report covers up to 5 creators per run and 10 a day; the fake follower checker and the price calculator up to 10 per run and 20 a day. Any paid Apify plan removes these limits.

## Troubleshooting

- **`status: collecting`:** the creator is being analysed for the first time. Run that creator again in a few minutes (no charge until it's delivered).
- **`status: too_small`:** accounts with very few followers have no audience report.
- **`status: not_found` for a handle that exists:** check the platform. A bare handle uses `platform`; a profile link sets its own.
- **A TikTok or YouTube account in the fake follower checker:** it's Instagram-only and lists other platforms as `unsupported` (free). Use the audience report.

## Related skills

`influencer-search` · `influencer-emails` · `lookalike-influencers` · `linkedin-influencers`
