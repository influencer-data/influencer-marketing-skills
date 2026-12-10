# Influencer data over plain HTTP (curl, n8n, Make, Zapier, any language)

Every Influencer Data Actor is a REST endpoint on the Apify API. Send your [Apify API token](https://console.apify.com/settings/integrations) in the `Authorization` header, never in the URL.

```bash
export APIFY_TOKEN=...   # https://console.apify.com/settings/integrations
```

## One call, rows back (runs up to 5 minutes)

`run-sync-get-dataset-items` starts the Actor, waits for it to finish and returns the rows as JSON.

### Find influencers by niche and audience country

```bash
curl -s -X POST "https://api.apify.com/v2/acts/influencer-data~influencer-search/run-sync-get-dataset-items" \
  -H "Authorization: Bearer $APIFY_TOKEN" -H "Content-Type: application/json" \
  -d '{
    "platform": "instagram",
    "keywords": "vegan recipes",
    "followersMin": 10000,
    "followersMax": 150000,
    "audienceLocations": ["United Kingdom"],
    "audienceLocationMinShare": 30,
    "maxResults": 20
  }'
```

### Audience report and fake followers for a creator

```bash
curl -s -X POST "https://api.apify.com/v2/acts/influencer-data~influencer-audience-report/run-sync-get-dataset-items" \
  -H "Authorization: Bearer $APIFY_TOKEN" -H "Content-Type: application/json" \
  -d '{"usernames": ["natgeo", "https://www.tiktok.com/@khaby.lame"], "includeFullReport": false}'
```

### Creator emails

```bash
curl -s -X POST "https://api.apify.com/v2/acts/influencer-data~youtube-email-finder/run-sync-get-dataset-items" \
  -H "Authorization: Bearer $APIFY_TOKEN" -H "Content-Type: application/json" \
  -d '{"mode": "niche", "keywords": "home espresso", "followersMin": 5000, "maxEmails": 10}'
```

### Lookalike creators

```bash
curl -s -X POST "https://api.apify.com/v2/acts/influencer-data~similar-influencers-finder/run-sync-get-dataset-items" \
  -H "Authorization: Bearer $APIFY_TOKEN" -H "Content-Type: application/json" \
  -d '{"seedUsernames": ["whitneyysimmons"], "platform": "instagram", "maxResultsPerSeed": 20, "followersMax": 200000}'
```

### LinkedIn: B2B creators and profile analytics

```bash
curl -s -X POST "https://api.apify.com/v2/acts/influencer-data~linkedin-influencer-search/run-sync-get-dataset-items" \
  -H "Authorization: Bearer $APIFY_TOKEN" -H "Content-Type: application/json" \
  -d '{"headlineKeyword": "cybersecurity", "creatorLocations": ["United States"], "maxResults": 20, "liveCheckLimit": 10}'

curl -s -X POST "https://api.apify.com/v2/acts/influencer-data~linkedin-profile-analyzer/run-sync-get-dataset-items" \
  -H "Authorization: Bearer $APIFY_TOKEN" -H "Content-Type: application/json" \
  -d '{"profileUrls": ["https://www.linkedin.com/in/justinwelsh"]}'
```

## Bigger runs: start, then fetch

This flow reads the JSON answers with [jq](https://jqlang.org).

```bash
# 1. Start the run (returns at once)
RUN=$(curl -s -X POST "https://api.apify.com/v2/acts/influencer-data~influencer-search/runs" \
  -H "Authorization: Bearer $APIFY_TOKEN" -H "Content-Type: application/json" \
  -d '{"platform": "youtube", "keywords": "budget tech", "followersMin": 50000, "maxResults": 2000}')
RUN_ID=$(echo "$RUN" | jq -r .data.id)
DATASET_ID=$(echo "$RUN" | jq -r .data.defaultDatasetId)

# 2. Wait for it (waitForFinish holds the request up to 60 s; repeat until SUCCEEDED)
curl -s "https://api.apify.com/v2/actor-runs/$RUN_ID?waitForFinish=60" \
  -H "Authorization: Bearer $APIFY_TOKEN" | jq -r .data.status

# 3. Download the rows as CSV (or format=json, xlsx)
curl -s "https://api.apify.com/v2/datasets/$DATASET_ID/items?format=csv" \
  -H "Authorization: Bearer $APIFY_TOKEN" -o creators.csv
```

## Cap the cost of a run

Add `maxTotalChargeUsd` to the run URL, for example `.../run-sync-get-dataset-items?maxTotalChargeUsd=2`. The Actor stops when the next result wouldn't fit and you're never charged past it.

## n8n, Make and Zapier

Use an HTTP Request module with the `run-sync-get-dataset-items` URL above, method POST, the `Authorization: Bearer` header and the JSON body. Each returned row becomes one item. Apify also has native [n8n](https://docs.apify.com/platform/integrations/n8n), [Make](https://docs.apify.com/platform/integrations/make) and [Zapier](https://docs.apify.com/platform/integrations/zapier) integrations that take the Actor ID, such as `influencer-data/influencer-search`.
