<p align="center">
  <img src="assets/icon.png" alt="Influencer Data" width="96" height="96">
</p>

<h1 align="center">Influencer Marketing Skills and API for AI Agents</h1>

<p align="center">
  Find Instagram, TikTok, YouTube and LinkedIn influencers by niche and audience, get creator emails, check fake followers and audience demographics, estimate what a post costs, and research TikTok Shop best sellers and their affiliates, from Claude, Cursor, Codex, ChatGPT or your own code.
</p>

<p align="center">
  <a href="#install-for-ai-agents">Install for AI agents</a> &bull;
  <a href="#use-it-from-code">Use it from code</a> &bull;
  <a href="#skills">Skills</a> &bull;
  <a href="#pricing">Pricing</a> &bull;
  <a href="#faq">FAQ</a>
</p>

This repo packages the [Influencer Data](https://apify.com/influencer-data) Actors on the Apify Store as **Agent Skills** (the open [agentskills.io](https://agentskills.io) format), a **Claude Code plugin**, an **MCP server config**, and copy-paste **Python, JavaScript and HTTP examples**. The data comes from an index of 450M+ public creator profiles, so there's no Instagram, TikTok or LinkedIn login, no cookies and no blocked runs. You pay per result on your own Apify account.

Each skill is a complete workflow, not a thin wrapper: it tells the agent how to turn a brief into the right filters, what a run costs, how to judge the numbers that come back, and how to recover when a run returns nothing.

## What you can do

| Task | Skill | Actor | Price per result (Apify free plan → Gold) |
|---|---|---|---|
| Find influencers by niche, size, engagement and audience country, gender, age, language | [`influencer-search`](plugins/influencer-data/skills/influencer-search/SKILL.md) | [Influencer Search](https://apify.com/influencer-data/influencer-search) (all three platforms), [Instagram Influencer Search](https://apify.com/influencer-data/instagram-influencer-search) (Reels plays, real followers, brands worked with), [TikTok Influencer Search](https://apify.com/influencer-data/tiktok-influencer-search) (average views, shares, saves, growth) | $0.005 → $0.0035 per creator |
| Audience demographics, fake followers, credibility, growth, estimated price, share of your target market | [`influencer-vetting`](plugins/influencer-data/skills/influencer-vetting/SKILL.md) | [Audience Report](https://apify.com/influencer-data/influencer-audience-report), [Instagram Audience Demographics](https://apify.com/influencer-data/instagram-audience-demographics), [TikTok Audience Demographics](https://apify.com/influencer-data/tiktok-audience-demographics), [Fake Follower Checker](https://apify.com/influencer-data/fake-follower-checker), [Price Calculator](https://apify.com/influencer-data/influencer-price-calculator) | $0.29 → $0.22 per report (Instagram $0.25 → $0.20, TikTok $0.19 → $0.155); $0.15 → $0.12 per audit; $0.12 → $0.10 per estimate |
| Creators' public business emails, for handles you have or by niche | [`influencer-emails`](plugins/influencer-data/skills/influencer-emails/SKILL.md) | [Instagram](https://apify.com/influencer-data/instagram-email-finder), [TikTok](https://apify.com/influencer-data/tiktok-email-finder), [YouTube](https://apify.com/influencer-data/youtube-email-finder) Email Finder | $0.025 → $0.019 per email found |
| Lookalikes of creators you already like | [`lookalike-influencers`](plugins/influencer-data/skills/lookalike-influencers/SKILL.md) | [Similar Influencers Finder](https://apify.com/influencer-data/similar-influencers-finder) | $0.004 → $0.003 per creator |
| LinkedIn B2B creators and Top Voices; engagement rate and activity of any profile | [`linkedin-influencers`](plugins/influencer-data/skills/linkedin-influencers/SKILL.md) | [LinkedIn Influencer Search](https://apify.com/influencer-data/linkedin-influencer-search), [LinkedIn Profile Analyzer](https://apify.com/influencer-data/linkedin-profile-analyzer) | $0.0045 per creator; $0.010 per profile |
| TikTok Shop best sellers, store catalogs and the videos selling a product; the affiliates selling any product, with bio emails | [`tiktok-shop`](plugins/influencer-data/skills/tiktok-shop/SKILL.md) | [TikTok Shop Product Scraper](https://apify.com/influencer-data/tiktok-shop-product-scraper), [TikTok Shop Affiliate Finder](https://apify.com/influencer-data/tiktok-shop-affiliate-finder) | $0.0015 → $0.0010 per product; $0.004 → $0.0028 per affiliate |

## Install for AI agents

### Skills (Claude Code, Cursor, Codex, Gemini CLI, Windsurf and any agent that reads `SKILL.md`)

```bash
npx skills add influencer-data/influencer-marketing-skills
```

The skills call the Actors through the Apify CLI (`npm install -g apify-cli`, then `apify login`), the Apify MCP server, or the HTTP API, whichever your agent has.

### Claude Code plugin (skills and MCP server in one step)

```bash
/plugin marketplace add influencer-data/influencer-marketing-skills
/plugin install influencer-data@influencer-data
```

Then run `/mcp` and sign in to Apify once (OAuth, no token to paste).

### MCP server only (Claude Desktop, claude.ai, Cursor, VS Code, ChatGPT)

The [Apify MCP server](https://docs.apify.com/platform/integrations/mcp) can load exactly these Actors as tools. Add this URL as a remote MCP server or custom connector; you sign in to Apify on first use:

```text
https://mcp.apify.com?tools=influencer-data/influencer-search,influencer-data/influencer-audience-report,influencer-data/fake-follower-checker,influencer-data/influencer-price-calculator,influencer-data/instagram-email-finder,influencer-data/tiktok-email-finder,influencer-data/youtube-email-finder,influencer-data/similar-influencers-finder,influencer-data/linkedin-influencer-search,influencer-data/linkedin-profile-analyzer,influencer-data/instagram-influencer-search,influencer-data/tiktok-influencer-search,influencer-data/instagram-audience-demographics,influencer-data/tiktok-audience-demographics,influencer-data/tiktok-shop-product-scraper,influencer-data/tiktok-shop-affiliate-finder
```

<details>
<summary>Config files for Claude Code, Claude Desktop, Cursor, VS Code and Codex</summary>

**Claude Code**

```bash
claude mcp add --transport http influencer-data "https://mcp.apify.com?tools=influencer-data/influencer-search,influencer-data/influencer-audience-report,influencer-data/instagram-email-finder"
```

**Claude Desktop and claude.ai:** Settings → Connectors → Add custom connector, and paste the URL above.

**Cursor** (`~/.cursor/mcp.json`) and other clients that take a JSON config, using the same shape as [`.mcp.json`](plugins/influencer-data/.mcp.json) in this repo:

```json
{
  "mcpServers": {
    "influencer-data": {
      "url": "https://mcp.apify.com?tools=influencer-data/influencer-search,influencer-data/influencer-audience-report,influencer-data/instagram-email-finder"
    }
  }
}
```

**VS Code** (`.vscode/mcp.json`):

```json
{
  "servers": {
    "influencer-data": {
      "type": "http",
      "url": "https://mcp.apify.com?tools=influencer-data/influencer-search,influencer-data/influencer-audience-report,influencer-data/instagram-email-finder"
    }
  }
}
```

**Codex:** `codex mcp add influencer-data --url "https://mcp.apify.com?tools=influencer-data/influencer-search"`, then `codex mcp login influencer-data`.

To use an API token instead of OAuth, add the header `"Authorization": "Bearer <APIFY_TOKEN>"`. Each Actor appears as a tool named `influencer-data--<actor-name>`, for example `influencer-data--influencer-search`.

</details>

Then ask, for example:

> Find 30 Instagram creators who post vegan recipes, 10k to 150k followers, with at least 30% of their audience in the UK. Leave brand pages out, then check the top 5 for fake followers.

## Use it from code

Get an [Apify API token](https://console.apify.com/settings/integrations) and set `APIFY_TOKEN`.

**Python** ([examples/python](examples/python))

```python
import os
from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("influencer-data/influencer-search").call(run_input={
    "platform": "instagram",
    "keywords": "vegan recipes",
    "followersMin": 10000,
    "followersMax": 150000,
    "audienceLocations": ["United Kingdom"],
    "audienceLocationMinShare": 30,
    "excludeBusinessAccounts": True,
    "maxResults": 50,
})
for creator in client.dataset(run.default_dataset_id).iterate_items():
    print(creator["username"], creator["followers"], creator["engagementRatePercent"])
```

**JavaScript** ([examples/javascript](examples/javascript))

```js
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('influencer-data/influencer-audience-report').call({ usernames: ['natgeo'] });
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items[0].audienceCredibilityPercent, items[0].topAudienceCountry);
```

**curl, n8n, Make, Zapier** ([examples/http](examples/http))

```bash
curl -s -X POST "https://api.apify.com/v2/acts/influencer-data~influencer-search/run-sync-get-dataset-items" \
  -H "Authorization: Bearer $APIFY_TOKEN" -H "Content-Type: application/json" \
  -d '{"platform": "tiktok", "keywords": "skincare", "followersMin": 10000, "maxResults": 20}'
```

### What comes back

Influencer search, Instagram, "vegan recipes", 10k–150k followers, 30%+ UK audience, brand pages left out (a run on December 10, 2026; contact details trimmed):

```json
[
  { "username": "vgnsofia", "fullName": "sofia mistralle | veganism & plant based food", "profileUrl": "https://www.instagram.com/vgnsofia/", "followers": 138615, "engagementRatePercent": 3, "avgLikes": 4158, "bio": "🌱 veganism and simple plant based food 📍UK" },
  { "username": "ellenikatalanos", "fullName": "Elleni Katalanos", "profileUrl": "https://www.instagram.com/ellenikatalanos/", "followers": 77641, "engagementRatePercent": 0.83, "avgLikes": 648, "bio": "THE GREEN GREEK • cooking kindly for the planet - mostly plants" },
  { "username": "farmer.and.chef", "fullName": "The Farmer & Chef", "profileUrl": "https://www.instagram.com/farmer.and.chef/", "followers": 12871, "engagementRatePercent": 1.88, "avgLikes": 242, "bio": "Join us as we explore regenerative, local, and seasonal growing and eating 🌱" }
]
```

Audience report rows add `audienceCredibilityPercent`, `realFollowersPercent`, `topAudienceCountry`, `audienceCountries`, `audienceAges`, `audienceFemalePercent`, `engagementPercentile`, `followerGrowthPercent`, `priceEstimates` and more. Each skill lists the full field set.

## Skills

| Skill | Use it to… | You get |
|---|---|---|
| [`influencer-search`](plugins/influencer-data/skills/influencer-search/SKILL.md) | Find creators by keywords, bio, hashtags, size, engagement, creator location and audience demographics | A ranked creator table with followers, engagement rate, average likes and views |
| [`influencer-vetting`](plugins/influencer-data/skills/influencer-vetting/SKILL.md) | Check a shortlist before a deal | A verdict per creator: audience fit, credibility and fake-follower risk, engagement percentile, price range |
| [`influencer-emails`](plugins/influencer-data/skills/influencer-emails/SKILL.md) | Collect creators' published business emails | A contact table; you pay only when an email is found |
| [`lookalike-influencers`](plugins/influencer-data/skills/lookalike-influencers/SKILL.md) | Find creators like the ones that already work for you | Lookalikes per seed, by audience or by content |
| [`linkedin-influencers`](plugins/influencer-data/skills/linkedin-influencers/SKILL.md) | Find B2B creators and Top Voices; analyze LinkedIn profiles | Active creators with a live activity check; engagement rate, posting frequency and best posts per profile |
| [`tiktok-shop`](plugins/influencer-data/skills/tiktok-shop/SKILL.md) | Research TikTok Shop products and find the affiliates selling them | Best sellers with price, units sold and rating; affiliates with followers, bio emails and the videos they made |

## Pricing

You pay per result on your own Apify account; there's no subscription to this repo or the Actors. Creators that aren't found, rows without an email and searches that find nobody aren't charged. Prices drop on paid Apify plans (Bronze, Silver, Gold). Set "max cost per run" in the run options, or `maxTotalChargeUsd` on an API call, to cap a run.

On Apify's free plan each Actor has a per-run and a daily limit, for example 100 creators per run and 200 a day in Influencer Search, or 5 audience reports per run and 10 a day. Any paid Apify plan removes these limits. Current prices are on each Actor's Pricing tab.

## FAQ

**Is there an API to find influencers?**
Yes. Every Actor here is a REST endpoint on the Apify API, callable from any language, and a tool on the Apify MCP server. Influencer Search filters 450M+ public Instagram, TikTok and YouTube profiles by niche, followers, engagement rate and audience demographics, and returns rows in seconds.

**How do I find influencers whose audience is in a specific country?**
Use `audienceLocations` with `audienceLocationMinShare`, for example `["United Kingdom"]` and `30`. `creatorLocations` is where the creator says they live, which isn't the same as where their audience is.

**How much of a creator's audience is in my target market?**
Run [Instagram Audience Demographics](https://apify.com/influencer-data/instagram-audience-demographics) or [TikTok Audience Demographics](https://apify.com/influencer-data/tiktok-audience-demographics) with `targetCountries`, `targetAgeRanges` and `targetGender`. Each row gives `targetAudienceSharePercent`, `estimatedTargetFollowers` and a High, Medium or Low `targetFit`.

**How do I check an influencer's fake followers?**
Run the [`influencer-vetting`](plugins/influencer-data/skills/influencer-vetting/SKILL.md) skill or the [Fake Follower Checker](https://apify.com/influencer-data/fake-follower-checker). You get audience credibility, the share of real, suspicious and mass-following accounts, and a Low, Medium or High risk label.

**How do I get influencer emails?**
The email finders return the business email a creator published on their profile, for usernames you have or for a niche. You pay only when an email is found. They don't guess addresses.

**How do I find the affiliates selling a TikTok Shop product?**
Paste the product links into the [TikTok Shop Affiliate Finder](https://apify.com/influencer-data/tiktok-shop-affiliate-finder), or give it a keyword to scan that niche's best sellers. Each row is a creator who posted videos selling those products, with followers, the emails written in their bio and links to the videos. Find the best sellers first with the [TikTok Shop Product Scraper](https://apify.com/influencer-data/tiktok-shop-product-scraper).

**Do I need an Instagram, TikTok or LinkedIn account?**
No. Nothing here logs in to a social platform or uses cookies.

**How is engagement rate calculated?**
On Instagram it's average engagement per post divided by followers; on TikTok and YouTube it's divided by views, so compare it within one platform. On LinkedIn it's reactions, comments and reposts on the person's latest own posts divided by followers.

**Can I use it in n8n, Make or Zapier?**
Yes, with an HTTP request to the Apify API or Apify's native integrations. See [examples/http](examples/http).

## All Influencer Data Actors

[Influencer Search](https://apify.com/influencer-data/influencer-search) · [Influencer Audience Report](https://apify.com/influencer-data/influencer-audience-report) · [Fake Follower Checker](https://apify.com/influencer-data/fake-follower-checker) · [Influencer Price Calculator](https://apify.com/influencer-data/influencer-price-calculator) · [Instagram Email Finder](https://apify.com/influencer-data/instagram-email-finder) · [TikTok Email Finder](https://apify.com/influencer-data/tiktok-email-finder) · [YouTube Email Finder](https://apify.com/influencer-data/youtube-email-finder) · [Similar Influencers Finder](https://apify.com/influencer-data/similar-influencers-finder) · [LinkedIn Influencer Search](https://apify.com/influencer-data/linkedin-influencer-search) · [LinkedIn Profile Analyzer](https://apify.com/influencer-data/linkedin-profile-analyzer) · [Instagram Influencer Search](https://apify.com/influencer-data/instagram-influencer-search) · [TikTok Influencer Search](https://apify.com/influencer-data/tiktok-influencer-search) · [Instagram Audience Demographics](https://apify.com/influencer-data/instagram-audience-demographics) · [TikTok Audience Demographics](https://apify.com/influencer-data/tiktok-audience-demographics) · [TikTok Shop Product Scraper](https://apify.com/influencer-data/tiktok-shop-product-scraper) · [TikTok Shop Affiliate Finder](https://apify.com/influencer-data/tiktok-shop-affiliate-finder)

Questions or a missing filter? [Open an issue](https://github.com/influencer-data/influencer-marketing-skills/issues).

## Privacy

This repo collects nothing. The skills and the MCP server send your inputs to the Actors, which run on your own Apify account under Apify's [privacy policy](https://docs.apify.com/legal/privacy-policy) and [terms](https://docs.apify.com/legal/general-terms-and-conditions). The Actors return public profile data only.

## License

[MIT](LICENSE). The Actors are paid services on the Apify Store, billed by Apify per result.
