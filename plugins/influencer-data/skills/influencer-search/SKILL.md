---
name: influencer-search
description: Find Instagram, TikTok and YouTube influencers by niche, follower count, engagement rate, creator location, language and audience demographics (audience country, gender, age, language), and return a ranked creator table with profile links, followers, engagement rate, average likes and views, and bio. Use when the user asks to "find influencers", "find micro-influencers in <niche>", "find TikTok creators with a US audience", "find YouTubers about <topic>", "build an influencer list", "influencer discovery", "influencer search API" or "creators whose audience is in <country>". Runs the influencer-data/influencer-search Apify Actor, or instagram-influencer-search / tiktok-influencer-search for one-platform briefs that need Reels plays, real-follower, brand, view, share or save filters (pay per creator returned). Does not return emails (use influencer-emails) or full audience reports (use influencer-vetting).
license: MIT
metadata:
  author: Influencer Data
  version: "1.1.0"
  keywords: "influencer search, instagram influencer search, tiktok influencer search, influencer discovery, find influencers, micro influencers, instagram influencers, tiktok creators, youtube channels, audience demographics, creator search api, influencer marketing, apify"
---

# Influencer search: Instagram, TikTok and YouTube

Turn a brief ("vegan food creators in the UK, 10k to 100k followers, audience mostly British") into a ranked table of creators with followers, engagement rate, average likes and views, bio and profile link, and say what it costs before running.

Disclosure: this skill routes to `influencer-data/influencer-search`, `influencer-data/instagram-influencer-search` and `influencer-data/tiktok-influencer-search`, pay-per-result Actors on the Apify Store built by the author of this skill. No affiliate or tracking parameters are used.

## Example prompts

Prompts this skill handles:

- "Find 50 Instagram fitness creators with 20k to 150k followers whose audience is at least 30% in the United States."
- "Find TikTok creators who post about skincare in Germany, with an engagement rate above 3%."
- "Which YouTube channels review budget tech and have 50k to 500k subscribers?"
- "Find dentists on Instagram who post about teeth whitening."

Out of scope (the boundary):

- "Get me their emails": run the `influencer-emails` skill with the usernames from this search.
- "Is this creator's audience real?" or "what's their audience by country?": use `influencer-vetting`.
- LinkedIn creators: use `linkedin-influencers`.

## Prerequisites

- An Apify account ([sign up](https://console.apify.com/sign-up)). The free plan works, with lower limits (below).
- Authentication: the Apify MCP server with OAuth (sign in once, no token to paste), or `apify login` (Apify CLI). For the HTTP API, put the user's Apify API token in place of `YOUR_APIFY_TOKEN`.

## Workflow

1. **Turn the brief into filters.** Pick one platform per run (`instagram`, `tiktok` or `youtube`). Map the user's words with the table below. Ask only when the platform or the follower range is missing and can't be inferred.
2. **Check the live input schema** if a field is unfamiliar: `apify actors info influencer-data/influencer-search --input --json`. Field names below are current as of December 2026.
3. **State the cost and confirm above about $5.** The price is per creator returned (see Cost).
4. **Run the Actor** and read the dataset.
5. **Deliver** a table: username, profile link, followers, engagement rate (%), average likes or views, and one line of bio. Mention the run's notes (`SUMMARY.notes`), for example "NYC read as New York City" or a filter that was widened.

### Which Actor

- **`influencer-search`**: any platform, including YouTube. One platform per run (`platform`).
- **`instagram-influencer-search`**: Instagram briefs that need what only Instagram has. No `platform` input. Extra inputs: `avgViewsMin` / `avgViewsMax` (average Reels plays), `realFollowersMinPercent` (share of real followers, 70–80 is a sensible floor), `sponsoredBrands` (did sponsored posts for these brands), `hasSponsoredPosts`, `mentions` (tagged these accounts), `similarTo` (content like one creator), `accountCategory` ("Fitness Trainer"), `creatorInterests` and `audienceInterests` (names from the form's list, e.g. "Beauty & Cosmetics"), `followerGrowthMinPercent` + `followerGrowthMonths` ("1", "2", "3" or "6"), `audienceSource` (`followers`, `followers_or_engagers`, `engagers`). `excludeBusinessAccounts` and `excludePrivate` are on by default. Rows add `accountType`, `audienceCredibilityPercent` (with the real-followers filter) and `followerGrowthPercent`.
- **`tiktok-influencer-search`**: TikTok briefs about reach. No `platform` input. Extra inputs: `avgViewsMin` / `avgViewsMax`, `avgSharesMin`, `avgSavesMin`, `followerGrowthMinPercent` + `followerGrowthMonths`, `mentions`, `audienceLikeCreator` (followers like one creator's), and `sortBy` values `avg_views` and `likes_growth`. Rows add `avgViews`, `viewsToFollowersPercent` and `followerGrowthPercent`. Locations match countries only.

The shared inputs below work the same in all three. Same price per creator.

### Mapping a brief to inputs

| The user says | Input | Notes |
|---|---|---|
| Topic, niche, "posts about…" | `keywords` | Words from captions (YouTube: titles, descriptions, transcripts). All words must match, so 1–3 words work best. Use the local language outside English-speaking markets: in France, "voyage" finds far more creators than "travel". |
| Who they are: dentist, mum, barista, UGC creator | `bio` | The most precise filter for who someone is. |
| Hashtags | `hashtags` | Instagram and TikTok only, any of up to 10. Casts a wide net: good for sizing a market, add `bio` for a shortlist. |
| Size | `followersMin`, `followersMax` | For micro and mid-size creators, set both: results ranked by followers start at the top of the range. |
| Engagement | `engagementRateMin` | Percent, e.g. `2` for 2%. Per follower on Instagram, per view on TikTok and YouTube: compare within one platform. |
| Audience in a country | `audienceLocations` + `audienceLocationMinShare` | The recommended way to reach a country's audience. Share in percent: 30 for one country; 20–30 on YouTube, where audiences are spread wider. |
| Based in a country or city | `creatorLocations` | Where the creator says they live ("Paris, France" works). On YouTube it is the country the channel owner set, so add `audienceLocations` when the audience matters. |
| Audience gender, age, language | `audienceGender` + `audienceGenderMinShare`, `audienceAge` (`18-24`, `25-34`, `35-44`, `45-64`) + `audienceAgeMinShare`, `audienceLanguage` + `audienceLanguageMinShare` | Shares in percent. |
| Creator language, gender | `creatorLanguage` (name or 2-letter code), `creatorGender` (`male`, `female`) | |
| Only creators with a public email | `hasEmail: true` | Rows don't contain the email itself; use `influencer-emails` for that. |
| No brand pages | `excludeBusinessAccounts: true` | Instagram only. |
| Active recently | `lastPostedWithinDays` | 30 to 365. |
| Order | `sortBy` | `best_match` (default: most relevant to `keywords` first, or followers without keywords), `followers`, `engagement_rate`, `avg_likes`, `avg_views`, `follower_growth`. Keep `best_match` for a niche and raise `followersMin` for bigger creators. |
| How many | `maxResults` | Up to 10,000. Default 20. |

Search the creator's niche, not the product: for a protein powder, search fitness creators.

## Run it

### Option A: Apify CLI

    cat > input.json <<'EOF'
    {
      "platform": "instagram",
      "keywords": "vegan recipes",
      "followersMin": 10000,
      "followersMax": 150000,
      "audienceLocations": ["United Kingdom"],
      "audienceLocationMinShare": 30,
      "maxResults": 50
    }
    EOF
    apify actors call influencer-data/influencer-search --input-file input.json \
      --json 2>/dev/null

The output is the run object. Read the rows with its `defaultDatasetId`:

    apify datasets get-items DATASET_ID --format json 2>/dev/null

### Option B: Apify MCP server

Connect `https://mcp.apify.com?tools=influencer-data/influencer-search` (OAuth sign-in on first use). The tool is named `influencer-data--influencer-search` and takes the same input.

### Option C: HTTP API

    curl -s -X POST "https://api.apify.com/v2/acts/influencer-data~influencer-search/run-sync-get-dataset-items" \
      -H "Authorization: Bearer YOUR_APIFY_TOKEN" -H "Content-Type: application/json" \
      -d @input.json

Never put the token in the URL or in a file. `run-sync` waits up to 300 seconds; for very large runs use `/runs` and poll.

## Output

One row per creator: `platform`, `username`, `fullName`, `profileUrl`, `picture`, `isVerified`, `accountType`, `followers`, `engagementRate` (a fraction, e.g. 0.034), `engagementRatePercent` (3.4), `avgLikes`, `avgViews`, `bio`, `hasPublicEmail` (true when `hasEmail` was set) and `audienceMatch` (how the creator matched the audience filters).

The run's key-value store has a `SUMMARY` record: `totalMatches` (all creators matching, not only those returned), `returned` and `notes`.

## Cost

Pay per creator returned: $0.005 each on Apify's free plan, $0.0045 Bronze, $0.004 Silver and $0.0035 Gold and above (Store pricing as of December 2026; the Actor's Pricing tab is the authority). 100 creators cost at most $0.50. A search that finds nobody isn't charged per creator (Apify bills only a start fee of a fraction of a cent). Set "max cost per run" in the run options to cap a run.

Apify free plan: up to 100 creators per run and 200 a day per user. Any paid Apify plan removes these limits.

## Troubleshooting

- **No creators:** the filters are too narrow. Drop one filter at a time, starting with audience shares, or widen the follower range. Outside English-speaking markets, try the keywords in the local language.
- **Big general pages instead of niche creators:** keep `sortBy: best_match` with `keywords`, and set `followersMax`.
- **Run fails with "Invalid input (Creator based in): No location matches…":** the message names the closest places; use one of them, or a country name.
- **Fewer rows than `maxResults`:** check `SUMMARY.totalMatches`. If it is lower, every match was returned. If the run says "Apify free plan", the free-plan limit applied.
- **Engagement rates look very different between platforms:** expected, see the mapping table.

## Related skills

`influencer-vetting` (audience report, fake followers, price) · `influencer-emails` · `lookalike-influencers` · `linkedin-influencers`
