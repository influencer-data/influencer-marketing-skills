"""TikTok Shop best sellers for a keyword, then the affiliates selling the top products.

    export APIFY_TOKEN=...
    python tiktok_shop.py products "lip oil" --max 50 --min-sold 1000
    python tiktok_shop.py affiliates "protein powder" --scan 5 --min-followers 5000 --with-email
    python tiktok_shop.py affiliates --products https://www.tiktok.com/shop/pdp/1729411809249300533

Runs influencer-data/tiktok-shop-product-scraper ($0.0015 per product on Apify's free plan) or
influencer-data/tiktok-shop-affiliate-finder ($0.004 per creator). US TikTok Shop; no TikTok login needed.
"""
import argparse
import csv
import os
import sys

from apify_client import ApifyClient


def run_actor(client, actor, run_input):
    run = client.actor(actor).call(run_input=run_input)
    if run is None or run.status != "SUCCEEDED":
        sys.exit(f"The run didn't succeed: {run.status_message if run else 'no run'}")
    if run.status_message:
        print(run.status_message)
    return list(client.dataset(run.default_dataset_id).iterate_items())


def save(rows, columns, path):
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=columns, extrasaction="ignore")
        writer.writeheader()
        for row in rows:
            writer.writerow({k: "; ".join(map(str, v)) if isinstance(v, list) else v for k, v in row.items()})
    print(f"{len(rows)} rows saved to {path}")


def main() -> None:
    p = argparse.ArgumentParser(description="TikTok Shop: best-selling products or the affiliates selling them.")
    sub = p.add_subparsers(dest="cmd", required=True)
    pr = sub.add_parser("products", help="Best-selling products for a keyword.")
    pr.add_argument("keyword", help='What shoppers type, e.g. "lip oil".')
    pr.add_argument("--max", type=int, default=30, help="Products to return (1-100).")
    pr.add_argument("--min-sold", type=int, help="Only products with at least this many units sold.")
    pr.add_argument("--max-price", type=float, help="Only products at or below this price (USD).")
    pr.add_argument("--min-rating", type=float, help="Only products rated at least this (0-5).")
    af = sub.add_parser("affiliates", help="Creators selling a keyword's best sellers, or given products.")
    af.add_argument("keyword", nargs="?", help='Scan this keyword\'s best sellers, e.g. "protein powder".')
    af.add_argument("--products", nargs="+", help="Up to 10 product links or ids (used instead of the keyword).")
    af.add_argument("--scan", type=int, default=5, help="Keyword only: best sellers to scan (1-10).")
    af.add_argument("--min-followers", type=int)
    af.add_argument("--max-followers", type=int)
    af.add_argument("--with-email", action="store_true", help="Only creators with an email in their bio.")
    af.add_argument("--max", type=int, default=50, help="Creators to return (1-100).")
    args = p.parse_args()

    token = os.environ.get("APIFY_TOKEN")
    if not token:
        sys.exit("Set APIFY_TOKEN (Apify Console > Settings > API & Integrations).")
    client = ApifyClient(token)

    if args.cmd == "products":
        run_input = {"keywords": [args.keyword], "sortBy": "bestSellers", "maxProductsPerKeyword": args.max}
        if args.min_sold:
            run_input["minSoldCount"] = args.min_sold
        if args.max_price:
            run_input["maxPrice"] = args.max_price
        if args.min_rating:
            run_input["minRating"] = args.min_rating
        rows = run_actor(client, "influencer-data/tiktok-shop-product-scraper", run_input)
        for r in rows[:10]:
            print(f"{r['soldCount'] or 0:>9,} sold  ${r['price']}  {r['rating'] or '-'}★  {r['shopName']}: {(r['title'] or '')[:60]}")
        save(rows, ["position", "title", "price", "originalPrice", "discountPercent", "soldCount", "rating", "reviewCount", "shopName", "shopUrl", "productUrl"], "tiktok_shop_products.csv")
    else:
        if not args.keyword and not args.products:
            sys.exit("Give a keyword or --products.")
        run_input = {"productUrls": args.products} if args.products else {"keyword": args.keyword, "productsToScan": args.scan}
        run_input.update({"maxCreators": args.max, "onlyWithEmail": args.with_email})
        if args.min_followers:
            run_input["minFollowers"] = args.min_followers
        if args.max_followers:
            run_input["maxFollowers"] = args.max_followers
        rows = run_actor(client, "influencer-data/tiktok-shop-affiliate-finder", run_input)
        for r in rows[:10]:
            print(f"@{r['username']:<28} {r['followers'] or 0:>10,} followers  {r['shopVideos']} videos  {r['email'] or ''}")
        save(rows, ["username", "fullName", "followers", "shopVideos", "email", "emails", "profileUrl", "productUrls", "videoUrls"], "tiktok_shop_affiliates.csv")


if __name__ == "__main__":
    main()
