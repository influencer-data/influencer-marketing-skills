"""Find active LinkedIn creators by headline and country, or analyze LinkedIn profiles you already have.

    export APIFY_TOKEN=...
    python linkedin_creators.py search --headline cybersecurity --country "United States" --max 30
    python linkedin_creators.py analyze https://www.linkedin.com/in/justinwelsh linkedin.com/in/annhandley

Runs influencer-data/linkedin-influencer-search ($0.0045 per creator on Apify's free plan, plus $0.003
per creator kept after a live activity check) or influencer-data/linkedin-profile-analyzer ($0.010 per
profile). No LinkedIn login needed.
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
        writer.writerows(rows)
    print(f"{len(rows)} rows saved to {path}")


def main() -> None:
    p = argparse.ArgumentParser(description="LinkedIn creators: search or analyze.")
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search", help="Find LinkedIn creators.")
    s.add_argument("--headline", help='A short phrase from their headline, e.g. "keynote speaker".')
    s.add_argument("--country", action="append", help="Repeatable, e.g. --country Germany --country Austria.")
    s.add_argument("--followers-min", type=int, default=5000)
    s.add_argument("--followers-max", type=int)
    s.add_argument("--top-voices", action="store_true", help="Only LinkedIn Top Voices.")
    s.add_argument("--max", type=int, default=30)
    s.add_argument("--live-checks", type=int, default=10, help="Check this many creators' latest posts now (0 to skip).")
    s.add_argument("--out", default="linkedin-creators.csv")
    a = sub.add_parser("analyze", help="Engagement rate, activity and posts for profile links.")
    a.add_argument("profiles", nargs="+")
    a.add_argument("--out", default="linkedin-profiles.csv")
    args = p.parse_args()

    token = os.environ.get("APIFY_TOKEN")
    if not token:
        sys.exit("Set APIFY_TOKEN first: https://console.apify.com/settings/integrations")
    client = ApifyClient(token)

    if args.cmd == "search":
        run_input = {"maxResults": args.max, "followersMin": args.followers_min,
                     "checkActivityLive": args.live_checks > 0, "liveCheckLimit": max(args.live_checks, 1)}
        if args.headline:
            run_input["headlineKeyword"] = args.headline
        if args.country:
            run_input["creatorLocations"] = args.country
        if args.followers_max:
            run_input["followersMax"] = args.followers_max
        if args.top_voices:
            run_input["topVoicesOnly"] = True
        rows = run_actor(client, "influencer-data/linkedin-influencer-search", run_input)
        save(rows, ["name", "profileUrl", "headline", "location", "followers", "engagementRate", "isTopVoice", "activity", "lastPostDate"], args.out)
    else:
        rows = run_actor(client, "influencer-data/linkedin-profile-analyzer", {"profileUrls": args.profiles, "includePosts": False})
        save(rows, ["status", "name", "profileUrl", "headline", "followers", "engagementRate", "avgReactions", "avgComments",
                    "lastPostDate", "postsLast90Days", "postsPerWeek", "activity", "note"], args.out)

    for r in rows[:10]:
        print(f"  {r.get('name') or r.get('status')}: {r.get('followers')} followers, ER {r.get('engagementRate')}%, last post {r.get('lastPostDate')}")


if __name__ == "__main__":
    main()
