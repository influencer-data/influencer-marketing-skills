---
name: influencer-emails
description: Get the public business emails of Instagram, TikTok and YouTube creators, either for usernames you already have or by finding creators in a niche who list an email, with follower and audience-country filters. Returns one row per creator with the email, all emails found, phones, other profile links, followers and engagement rate; charges only when an email is found. Use when the user asks to "find influencer emails", "get the email of these creators", "instagram email finder", "tiktok email finder", "youtube channel email", "creator contact list", "influencer contact info" or "build an outreach list". Runs the influencer-data/instagram-email-finder, tiktok-email-finder and youtube-email-finder Apify Actors. Collects published contact details only; it does not write or send emails.
license: MIT
metadata:
  author: Influencer Data
  version: "1.0.0"
  keywords: "influencer emails, creator emails, instagram email finder, tiktok email finder, youtube email finder, influencer contact list, business email, creator outreach list, apify"
---

# Influencer emails: Instagram, TikTok and YouTube

Turn a list of handles, or a niche, into a contact table with each creator's published business email, paying only for the rows where an email was found.

Disclosure: this skill routes to three pay-per-result Actors on the Apify Store built by the author of this skill: `influencer-data/instagram-email-finder`, `influencer-data/tiktok-email-finder` and `influencer-data/youtube-email-finder`. No affiliate or tracking parameters are used.

## Example prompts

Prompts this skill handles:

- "Get the emails for these 30 Instagram usernames."
- "Find 50 TikTok creators who post about skincare and list an email, with 10k to 200k followers."
- "Find YouTube channels about home espresso with a business email and an audience in the UK."

Out of scope (the boundary):

- Writing or sending outreach emails, or guessing addresses: this skill returns only the contact details the creators published.
- Ranking creators by audience fit before collecting emails: run `influencer-search` first, then pass its usernames here.
- LinkedIn contacts: not covered.

## Prerequisites

- An Apify account ([sign up](https://console.apify.com/sign-up)). The free plan works, with lower limits (below).
- Authentication: the Apify MCP server with OAuth (sign in once, no token to paste), or `apify login` (Apify CLI). For the HTTP API, put the user's Apify API token in place of `YOUR_APIFY_TOKEN`.

## Workflow

1. **Pick the Actor by platform.** One Actor per platform: `instagram-email-finder`, `tiktok-email-finder`, `youtube-email-finder`. Split a mixed list by platform; a link from another platform gets a free row saying which Actor to use.
2. **Pick the mode.**
   - `"mode": "usernames"` with `usernames`: `@handle`, `handle`, a profile link, or a link to one of their posts.
   - `"mode": "niche"` with `keywords` (words from their posts; use the local language outside English-speaking markets), plus optional `followersMin`, `followersMax`, `creatorLocations`, `audienceLocations` and `audienceLocationMinShare` (percent, default 20; 30 for one country).
3. **Set `maxEmails`** (the run stops there) and state the cost: at most `maxEmails` × the per-email price.
4. **Run, then deliver** a table of username, profile link, followers, email. Rows with `emailFound: false` are free; say how many creators were checked and how many had an email.

## Run it

### Option A: Apify CLI

    cat > input.json <<'EOF'
    {
      "mode": "niche",
      "keywords": "skincare",
      "followersMin": 10000,
      "followersMax": 200000,
      "audienceLocations": ["United States"],
      "audienceLocationMinShare": 30,
      "maxEmails": 25
    }
    EOF
    apify actors call influencer-data/tiktok-email-finder --input-file input.json \
      --json 2>/dev/null
    apify datasets get-items DATASET_ID --format json 2>/dev/null

`DATASET_ID` is the `defaultDatasetId` of the run object the first command prints. For known handles:

    {"mode": "usernames", "usernames": ["khaby.lame", "https://www.tiktok.com/@zachking"], "maxEmails": 50}

### Option B: Apify MCP server

Connect `https://mcp.apify.com?tools=influencer-data/instagram-email-finder,influencer-data/tiktok-email-finder,influencer-data/youtube-email-finder` (OAuth sign-in on first use). Tools are named `influencer-data--instagram-email-finder` and so on.

### Option C: HTTP API

    curl -s -X POST "https://api.apify.com/v2/acts/influencer-data~instagram-email-finder/run-sync-get-dataset-items" \
      -H "Authorization: Bearer YOUR_APIFY_TOKEN" -H "Content-Type: application/json" \
      -d '{"mode": "usernames", "usernames": ["natgeo"], "maxEmails": 5}'

Never put the token in the URL or in a file.

## Output

One row per creator checked: `platform`, `username`, `profileUrl`, `fullName`, `followers`, `engagementRatePercent`, `emailFound`, `email` (the first one), `allEmails`, `phones`, `otherLinks` (type and URL) and `source`. A row without an email, or a creator listed twice, carries a `note` and is free.

## Cost

$0.025 per email found on Apify's free plan, $0.023 Bronze, $0.021 Silver, $0.019 Gold and above (Store pricing as of December 2026; the Pricing tab is the authority). Creators without an email cost nothing. The same email found twice in one run is charged once.

Apify free plan: up to 25 emails per run and 50 a day per user, per Actor. Any paid Apify plan removes these limits.

## Troubleshooting

- **Few emails in niche mode:** creators who list an email are a subset of every niche; widen the follower range or the keywords. TikTok creators list an email less often than Instagram and YouTube creators.
- **"This is a YouTube link…":** each Actor covers one platform. Send that link to the matching Actor.
- **Run fails with "Invalid input (Creator based in)…":** use one of the places the message suggests, or a country name.

## Related skills

`influencer-search` · `influencer-vetting` · `lookalike-influencers` · `linkedin-influencers`
