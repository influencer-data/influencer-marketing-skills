---
name: lookalike-influencers
description: Find influencers similar to creators you already like on Instagram, TikTok or YouTube - lookalikes whose audience resembles the seed's audience, or who post about the same things - with follower, engagement-rate and location filters. Use when the user asks to "find influencers like @<creator>", "similar creators", "lookalike influencers", "creators similar to the ones a brand sponsors", "more creators like these" or "competitor influencers". Runs the influencer-data/similar-influencers-finder Apify Actor (pay per creator returned). For a niche or keyword search with no seed creator, use influencer-search.
license: MIT
metadata:
  author: Influencer Data
  version: "1.0.0"
  keywords: "lookalike influencers, similar influencers, similar creators, influencer lookalikes, instagram, tiktok, youtube, influencer discovery, apify"
---

# Lookalike influencers: creators similar to a seed

Turn "more creators like these" into a table of lookalikes per seed, matched by audience or by content, with followers and engagement rate, and the cost stated first.

Disclosure: this skill routes to `influencer-data/similar-influencers-finder`, a pay-per-result Actor on the Apify Store built by the author of this skill. No affiliate or tracking parameters are used.

## Example prompts

Prompts this skill handles:

- "Find 30 Instagram fitness creators similar to @whitneyysimmons, under 200k followers."
- "Who on TikTok has an audience like @khaby.lame's?"
- "Give me YouTube channels that make videos like @mkbhd, in the United States."

Out of scope (the boundary):

- No seed creator, only a topic: use `influencer-search`.
- Vetting the lookalikes' audiences: pass the results to `influencer-vetting`.

## Prerequisites

- An Apify account ([sign up](https://console.apify.com/sign-up)). The free plan works, with lower limits (below).
- Authentication: the Apify MCP server with OAuth (sign in once, no token to paste), or `apify login` (Apify CLI). For the HTTP API, put the user's Apify API token in place of `YOUR_APIFY_TOKEN`.

## Workflow

1. **Choose seeds:** 1 to 10 handles or profile links on one platform. A well-known creator in the niche works well, and so do the creators a brand already sponsors. Seed with creators, not brand pages: a brand seed returns accounts like the brand.
2. **Choose the match:** `similarBy: "audience"` (followers that look like the seed's, all platforms) or `"content"` (posts about the same things; Instagram and YouTube). TikTok always matches by audience.
3. **Size the run:** `maxResultsPerSeed` (up to 1,000). Total rows ≤ seeds × per seed. Add `followersMin`, `followersMax` (rounded to 1,000s below 5,000, then 5,000s), `engagementRateMin` (percent) and `creatorLocations` as needed. State the cost.
4. **Run and deliver** a table grouped by `seed`: username, profile link, followers, engagement rate. The seed itself and duplicates across seeds are left out.

## Run it

### Option A: Apify CLI

    cat > input.json <<'EOF'
    {
      "seedUsernames": ["whitneyysimmons"],
      "platform": "instagram",
      "similarBy": "audience",
      "maxResultsPerSeed": 30,
      "followersMax": 200000
    }
    EOF
    apify actors call influencer-data/similar-influencers-finder --input-file input.json \
      --json 2>/dev/null
    apify datasets get-items DATASET_ID --format json 2>/dev/null

### Option B: Apify MCP server

Connect `https://mcp.apify.com?tools=influencer-data/similar-influencers-finder` (OAuth sign-in on first use). The tool is named `influencer-data--similar-influencers-finder`.

### Option C: HTTP API

    curl -s -X POST "https://api.apify.com/v2/acts/influencer-data~similar-influencers-finder/run-sync-get-dataset-items" \
      -H "Authorization: Bearer YOUR_APIFY_TOKEN" -H "Content-Type: application/json" -d @input.json

Never put the token in the URL or in a file.

## Output

One row per lookalike: `seed`, `similarBy`, `platform`, `username`, `fullName`, `profileUrl`, `picture`, `isVerified`, `followers`, `engagementRatePercent`, `avgLikes`, `avgViews` and `bio`. The run's `SUMMARY` record lists the seeds used and any notes (for example a seed that couldn't be read).

## Cost

$0.004 per creator returned on Apify's free plan, $0.0037 Bronze, $0.0033 Silver, $0.003 Gold and above (Store pricing as of December 2026; the Pricing tab is the authority). 3 seeds × 30 lookalikes cost at most $0.36. No lookalikes, no per-creator charge.

Apify free plan: up to 100 lookalikes per run and 200 a day per user. Any paid Apify plan removes these limits.

## Troubleshooting

- **No lookalikes for a seed:** small or very new accounts have too little audience data. Use a bigger seed, or switch `similarBy`.
- **Lookalikes too big:** set `followersMax`; lookalikes of a large seed start large.
- **A seed on the wrong platform:** a bare handle uses `platform`; paste a profile link to be explicit.

## Related skills

`influencer-search` · `influencer-vetting` · `influencer-emails` · `linkedin-influencers`
