---
name: tiktok-shop
description: TikTok Shop product research and affiliate discovery for the US TikTok Shop - best-selling products for a keyword with price, discount, units sold, rating and reviews; a store's whole catalog; the TikTok videos selling each product; and the affiliate creators selling any product, with followers, bio emails and their video links. Use when the user asks for "best-selling TikTok Shop products", "TikTok Shop product research", "winning products", "export a TikTok Shop store", "competitor's TikTok Shop catalog", "who is selling this TikTok Shop product", "find TikTok Shop affiliates", "my competitor's affiliates" or "TikTok Shop creator emails". Runs the influencer-data/tiktok-shop-product-scraper and tiktok-shop-affiliate-finder Apify Actors (pay per result, no TikTok login). US only; no GMV per creator.
license: MIT
metadata:
  author: Influencer Data
  version: "1.0.0"
  keywords: "tiktok shop, tiktok shop scraper, tiktok shop best sellers, tiktok shop product research, tiktok shop affiliates, tiktok shop affiliate finder, tiktok shop creators, affiliate outreach, apify"
---

# TikTok Shop: best sellers, store catalogs and the affiliates selling them

Turn "what sells in lip oil on TikTok Shop, and who sells it" into a ranked product list and an outreach-ready list of affiliates, with the cost stated first.

Disclosure: this skill routes to two pay-per-result Actors on the Apify Store built by the author of this skill: `influencer-data/tiktok-shop-product-scraper` and `influencer-data/tiktok-shop-affiliate-finder`. No affiliate or tracking parameters are used. Neither needs a TikTok account or cookies.

## Example prompts

Prompts this skill handles:

- "What are the 50 best-selling lip oils on TikTok Shop right now, and at what price?"
- "Find TikTok Shop kitchen gadgets under $30 with 5,000+ sold and 4.5+ stars."
- "Export every product from this TikTok Shop store: https://www.tiktok.com/shop/store/…"
- "Who is selling this product on TikTok Shop? https://www.tiktok.com/shop/pdp/…"
- "Find affiliates with 10k-100k followers selling the top protein powders, with emails."

Out of scope (the boundary):

- Countries other than the US, product descriptions, variants, stock levels and review texts.
- Sales or GMV per creator: those figures are only in TikTok's own affiliate tools. Rows show how many videos a creator made for the products instead.
- Creators by niche or audience whether or not they sell on TikTok Shop: use `influencer-search`.

## Prerequisites

- An Apify account ([sign up](https://console.apify.com/sign-up)). The free plan works, with lower limits (below).
- Authentication: the Apify MCP server with OAuth (sign in once, no token to paste), or `apify login` (Apify CLI). For the HTTP API, put the user's Apify API token in place of `YOUR_APIFY_TOKEN`.

## Workflow

1. **Products or affiliates?** "What sells", prices, a store's catalog → `tiktok-shop-product-scraper`. "Who sells it", affiliate lists, outreach → `tiktok-shop-affiliate-finder`. A common chain: best sellers for a keyword, then the affiliates of the top 3-10 product links.
2. **Product scraper inputs** (at least one of the first two):
   - `keywords`: what shoppers type ("lip oil"), up to 20; `maxProductsPerKeyword` 1-100 (default 30).
   - `storeUrls`: store links (`…/shop/store/…`) or the store id alone (`shopId` in the results); up to about 60 products each.
   - `sortBy`: `bestSellers` (default), `relevance`, `priceLow`, `priceHigh`, `rating`, `reviews`.
   - Filters: `minSoldCount`, `minPrice`, `maxPrice` (USD), `minRating` (0-5; unrated products are left out).
   - `includeVideos: true` adds the videos selling the first `maxProductsWithVideos` products (default 10), up to `maxVideosPerProduct` (default 10, max 30) each, with each creator's handle and followers.
3. **Affiliate finder inputs** (one of the first two):
   - `keyword`: scans its `productsToScan` best sellers (default 5, max 10).
   - `productUrls`: up to 10 product links (`…/shop/pdp/…`) or ids; used instead of the keyword.
   - `minFollowers`, `maxFollowers`, `sortBy` (`videos` = most videos for these products, or `followers`), `maxCreators` (up to 100), `onlyWithEmail`, `includeStoreAccounts` (the brands' own accounts are skipped unless this is on).
4. **Judge the products:** videos, and so affiliates, are common on products with 10,000+ units sold and rare under about 1,500. Point affiliate searches at proven sellers.
5. **State the cost, run, deliver:** products as title, price, discount, units sold, rating, store and link; affiliates as username, followers, videos for these products, email and profile link.

## Run it

### Option A: Apify CLI

    cat > input.json <<'EOF'
    {
      "keywords": ["lip oil"],
      "sortBy": "bestSellers",
      "maxProductsPerKeyword": 50,
      "minSoldCount": 1000
    }
    EOF
    apify actors call influencer-data/tiktok-shop-product-scraper --input-file input.json \
      --json 2>/dev/null
    apify datasets get-items DATASET_ID --format json 2>/dev/null

Affiliate finder input:

    {"keyword": "protein powder", "productsToScan": 5, "minFollowers": 5000, "onlyWithEmail": true, "maxCreators": 50}

### Option B: Apify MCP server

Connect `https://mcp.apify.com?tools=influencer-data/tiktok-shop-product-scraper,influencer-data/tiktok-shop-affiliate-finder` (OAuth sign-in on first use). Tools: `influencer-data--tiktok-shop-product-scraper`, `influencer-data--tiktok-shop-affiliate-finder`.

### Option C: HTTP API

    curl -s -X POST "https://api.apify.com/v2/acts/influencer-data~tiktok-shop-affiliate-finder/run-sync-get-dataset-items" \
      -H "Authorization: Bearer YOUR_APIFY_TOKEN" -H "Content-Type: application/json" \
      -d '{"productUrls": ["https://www.tiktok.com/shop/pdp/1729411809249300533"], "maxCreators": 50}'

Never put the token in the URL or in a file.

## Output

**Product rows:** `position`, `title`, `price`, `originalPrice`, `discountPercent`, `currency`, `soldCount` (units sold), `rating`, `reviewCount`, `shopName`, `shopId`, `shopUrl`, `shopLogo` (store runs), `productId`, `productUrl`, `image`, `source`, and with videos on `videoCount` and `videos` (each: `videoUrl`, `caption`, `creatorUsername`, `creatorFullName`, `creatorFollowers`, `creatorProfileUrl`, `thumbnail`, `downloadUrl`).

**Affiliate rows:** `username`, `fullName`, `profileUrl`, `picture`, `creatorId`, `followers`, `following`, `posts`, `isVerified`, `shopVideos` (videos made for these products), `videoUrls` (up to 10), `products` (titles), `productUrls`, `bio`, `emails` (written in the bio), `email` (the first), `isStoreAccount`.

Video download links and thumbnails expire within hours to days: download soon after the run.

## Cost

- Products: $0.0015 per product on Apify's free plan ($0.0010 on Gold); videos $0.002 ($0.0015) each, only when turned on.
- Affiliates: $0.004 per creator on the free plan ($0.0028 on Gold).
- Free: keywords with no match, stores and products that don't exist, products without videos, creators your filters leave out and skipped brand accounts.

Prices are the Store's as of December 2026; the Pricing tab is the authority. Apify free plan: up to 100 products and 50 videos per run (500 and 150 a day); up to 50 affiliates per run (150 a day). Any paid Apify plan removes these limits.

## Troubleshooting

- **"Nothing scraped" / "Nothing searched":** give a keyword or a store link (products), or a keyword or product links (affiliates).
- **A store link was skipped:** short `vm.tiktok.com` links only open in a browser; open it and copy the full `…/shop/store/…` link. Product links go in the affiliate finder, not in store links.
- **Few products:** filters drop everything that doesn't pass them; loosen units sold, price or rating, or use a broader keyword.
- **No affiliates:** the products have no videos yet. Use best sellers with 10,000+ units sold.
- **`complete: false` in the run summary:** the time limit cut the creator lookup short; scan fewer products or ask for fewer creators.

## Related skills

`influencer-search` · `influencer-emails` · `influencer-vetting`
