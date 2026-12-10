"""Find Instagram, TikTok or YouTube influencers by niche, size and audience country, and save them to a CSV.

    export APIFY_TOKEN=...            # https://console.apify.com/settings/integrations
    pip install -r requirements.txt
    python find_influencers.py --platform instagram --keywords "vegan recipes" \
        --followers-min 10000 --followers-max 150000 --audience-country "United Kingdom" --no-brands --max 50

Runs the influencer-data/influencer-search Actor on Apify: pay per creator returned
($0.005 each on Apify's free plan, less on paid plans).
"""
import argparse
import csv
import os
import sys

from apify_client import ApifyClient

ACTOR = "influencer-data/influencer-search"
COLUMNS = ["username", "fullName", "profileUrl", "followers", "engagementRatePercent", "avgLikes", "avgViews", "isVerified", "bio"]


def main() -> None:
    p = argparse.ArgumentParser(description="Find influencers by niche, size and audience country.")
    p.add_argument("--platform", choices=["instagram", "tiktok", "youtube"], default="instagram")
    p.add_argument("--keywords", help='Words from their posts, e.g. "vegan recipes". Use the local language outside English-speaking markets.')
    p.add_argument("--bio", help='Who they are, from their bio, e.g. "dentist" or "UGC".')
    p.add_argument("--followers-min", type=int)
    p.add_argument("--followers-max", type=int)
    p.add_argument("--audience-country", action="append", help="Audience in this country (repeatable).")
    p.add_argument("--audience-share", type=int, default=30, help="Minimum share of the audience in those countries, in percent (default 30).")
    p.add_argument("--no-brands", action="store_true", help="Instagram: leave brand and business pages out.")
    p.add_argument("--max", type=int, default=50, help="How many creators to return (you pay per creator).")
    p.add_argument("--out", default="influencers.csv")
    args = p.parse_args()

    token = os.environ.get("APIFY_TOKEN")
    if not token:
        sys.exit("Set APIFY_TOKEN first: https://console.apify.com/settings/integrations")

    run_input = {"platform": args.platform, "maxResults": args.max}
    if args.keywords:
        run_input["keywords"] = args.keywords
    if args.bio:
        run_input["bio"] = args.bio
    if args.followers_min:
        run_input["followersMin"] = args.followers_min
    if args.followers_max:
        run_input["followersMax"] = args.followers_max
    if args.no_brands:
        run_input["excludeBusinessAccounts"] = True
    if args.audience_country:
        run_input["audienceLocations"] = args.audience_country
        run_input["audienceLocationMinShare"] = args.audience_share

    client = ApifyClient(token)
    run = client.actor(ACTOR).call(run_input=run_input)
    if run is None or run.status != "SUCCEEDED":
        sys.exit(f"The run didn't succeed: {run.status_message if run else 'no run'}")

    creators = list(client.dataset(run.default_dataset_id).iterate_items())
    with open(args.out, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=COLUMNS, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(creators)

    print(f"{len(creators)} creators saved to {args.out}")
    if run.status_message:
        print(run.status_message)
    for c in creators[:10]:
        print(f"  @{c['username']:<28} {c.get('followers') or 0:>10,} followers  ER {c.get('engagementRatePercent')}%")


if __name__ == "__main__":
    main()
