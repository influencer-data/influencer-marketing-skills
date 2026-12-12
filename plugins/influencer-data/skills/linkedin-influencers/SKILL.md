---
name: linkedin-influencers
description: Find LinkedIn influencers and B2B creators by headline, topic, hashtag, country, followers, engagement and Top Voice badge, check that they posted recently, and analyze any LinkedIn profile - engagement rate from the person's own latest posts, last post date, posting frequency, latest and best posts, and full job history. Use when the user asks to "find LinkedIn influencers", "B2B creators", "LinkedIn Top Voices in <field>", "thought leaders on LinkedIn", "LinkedIn engagement rate", "is this person active on LinkedIn", "analyze these LinkedIn profiles" or "vet a LinkedIn creator for a sponsored post". Runs the influencer-data/linkedin-influencer-search and linkedin-profile-analyzer Apify Actors (pay per result, no LinkedIn login). Does not return emails or phone numbers.
license: MIT
metadata:
  author: Influencer Data
  version: "1.0.0"
  keywords: "linkedin influencers, b2b influencers, linkedin creators, linkedin top voices, linkedin engagement rate, linkedin profile analyzer, thought leaders, b2b influencer marketing, apify"
---

# LinkedIn influencers: find B2B creators and analyze profiles

Turn "B2B creators who post about cybersecurity in the US" into a list of active LinkedIn creators, and any list of LinkedIn profile links into engagement rate, posting activity and career data, with the cost stated first.

Disclosure: this skill routes to two pay-per-result Actors on the Apify Store built by the author of this skill: `influencer-data/linkedin-influencer-search` and `influencer-data/linkedin-profile-analyzer`. No affiliate or tracking parameters are used. Neither needs a LinkedIn account or cookies.

## Example prompts

Prompts this skill handles:

- "Find 30 LinkedIn creators in the US who post about cybersecurity, 10k to 100k followers, active this quarter."
- "List LinkedIn Top Voices in marketing."
- "What's the engagement rate and last post date of these 12 LinkedIn profiles?"
- "Before we sponsor this founder's post, how often do they post and how well do their posts do?"

Out of scope (the boundary):

- Emails, phone numbers or private profile data: not returned.
- Company pages: only people's profiles (`linkedin.com/in/…`).
- Instagram, TikTok or YouTube creators: use `influencer-search`.

## Prerequisites

- An Apify account ([sign up](https://console.apify.com/sign-up)). The free plan works, with lower limits (below).
- Authentication: the Apify MCP server with OAuth (sign in once, no token to paste), or `apify login` (Apify CLI). For the HTTP API, put the user's Apify API token in place of `YOUR_APIFY_TOKEN`.

## Workflow

1. **Search or analyze?** No names yet → `linkedin-influencer-search`. Profile links in hand → `linkedin-profile-analyzer`. A common chain: search, then analyze the best 10–20.
2. **Search inputs** (at least one of the first six):
   - `headlineKeyword`: one short phrase from the headline, in order ("keynote speaker"). Short words such as AI or HR match as whole words. Local language for non-English markets ("marketing digital").
   - `topics`: profile topics as one word without the # ("cybersecurity", "artificialintelligence"); any one matches.
   - `hashtags`: hashtags used in posts; any one matches.
   - `creatorLocations`: a country in English, or "City, Region, Country". Regions such as Europe or DACH are read as their countries.
   - `mentionsCompany`: creators who mentioned a company in posts ("hubspot").
   - `topVoicesOnly: true`: LinkedIn Top Voice badge only.
   - Plus `followersMin`, `followersMax` (set a maximum to bring mid-size creators to the top), `engagementRateMin` (percent of followers; 1 is a good bar, 2 is high), `sortBy` (`followers`, `averageLikes`, `averageComments`, `mostPosts`) and `maxResults` (up to 5,000).
3. **Live check** (on by default): `checkActivityLive` reads the top `liveCheckLimit` creators' latest posts now and keeps only those who posted within `activeWithinDays` (default 90); the others are replaced by the next ones. Checked rows get today's followers and engagement rate.
4. **Analyzer inputs:** `profileUrls` (one per item; share links with `?utm_…` are fine), `maxProfiles`, `includePosts` (latest and best posts; on by default).
5. **State the cost, run, deliver:** name, profile link, headline, followers, engagement rate, last post date, and `activity` (`active`, `inactive` or `unverified`).

## Run it

### Option A: Apify CLI

    cat > input.json <<'EOF'
    {
      "headlineKeyword": "cybersecurity",
      "creatorLocations": ["United States"],
      "followersMin": 10000,
      "followersMax": 100000,
      "maxResults": 30,
      "checkActivityLive": true,
      "liveCheckLimit": 10
    }
    EOF
    apify actors call influencer-data/linkedin-influencer-search --input-file input.json \
      --json 2>/dev/null
    apify datasets get-items DATASET_ID --format json 2>/dev/null

Analyzer input:

    {"profileUrls": ["https://www.linkedin.com/in/justinwelsh", "linkedin.com/in/annhandley"], "includePosts": true}

### Option B: Apify MCP server

Connect `https://mcp.apify.com?tools=influencer-data/linkedin-influencer-search,influencer-data/linkedin-profile-analyzer` (OAuth sign-in on first use). Tools: `influencer-data--linkedin-influencer-search`, `influencer-data--linkedin-profile-analyzer`.

### Option C: HTTP API

    curl -s -X POST "https://api.apify.com/v2/acts/influencer-data~linkedin-profile-analyzer/run-sync-get-dataset-items" \
      -H "Authorization: Bearer YOUR_APIFY_TOKEN" -H "Content-Type: application/json" \
      -d '{"profileUrls": ["https://www.linkedin.com/in/justinwelsh"]}'

Never put the token in the URL or in a file.

## Output

**Search rows:** `name`, `profileUrl`, `headline`, `location`, `followers`, `connections`, `engagementRate` (percent), `isTopVoice`, `topics`, `about`, `statsSource` (`live` for checked rows, `index` otherwise), and for checked rows `activity`, `lastPostDate`, `postsLast30Days`, `postsLast90Days`, `postsPerWeek`, `avgReactions`, `avgComments`, `checkedAt`.

**Analyzer rows:** `status`, `name`, `profileUrl`, `headline`, `followers`, `connections`, `engagementRate`, `avgReactions`, `avgComments`, `avgReposts`, `medianEngagement`, `postsAnalyzed`, `lastPostDate`, `postsLast30Days`, `postsLast90Days`, `postsPerWeek`, `activity`, `isTopVoice`, `location`, `industry`, `about`, `experience`, `education`, `skills`, `certifications`, `languages`, `latestPosts`, `topPosts`, `addressChanged`, `readAt`.

The engagement rate is reactions + comments + reposts on the person's latest 10 own posts, averaged and divided by followers. Reposts of other people's posts are left out.

## Cost

- Search: $0.0045 per creator on Apify's free plan ($0.0032 on Gold), plus $0.003 ($0.0022) per creator kept after a live check.
- Analyzer: $0.010 per profile on the free plan ($0.007 on Gold).
- Free: creators the live check leaves out, profiles not found or removed, invalid links, and profiles with no followers and no posts.

Prices are the Store's as of December 2026; the Pricing tab is the authority. Apify free plan: search up to 50 creators and 10 live checks per run (100 and 20 a day); analyzer up to 10 profiles per run and 20 a day. Any paid Apify plan removes these limits.

## Troubleshooting

- **"Nothing searched: add at least one of…":** give a headline keyword, topic, hashtag, place, company or Top Voices.
- **Few results:** the headline phrase must appear in order; try one word, a topic, or the local language. The run's note says when the index had no more matches.
- **`activity: unverified`:** recent posts couldn't be read this time; it doesn't mean the person stopped posting. Run that profile again later.
- **`status: address_changed_or_removed` or `not_found`:** the profile moved or was removed (free). A moved profile is followed when its new address can be found; `addressChanged` says so.

## Related skills

`influencer-search` · `influencer-vetting` · `influencer-emails` · `lookalike-influencers`
