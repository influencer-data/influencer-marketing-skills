"""Get creators' public business emails, for usernames you have or for a niche, and save them to a CSV.

    export APIFY_TOKEN=...
    python influencer_emails.py --platform instagram --usernames natgeo nasa
    python influencer_emails.py --platform tiktok --keywords skincare --followers-min 10000 --max-emails 25

Runs the influencer-data/<platform>-email-finder Actor on Apify: you pay only for creators where an
email is found ($0.025 each on Apify's free plan, less on paid plans).
"""
import argparse
import csv
import os
import sys

from apify_client import ApifyClient

COLUMNS = ["username", "fullName", "profileUrl", "followers", "email", "allEmails", "phones"]


def main() -> None:
    p = argparse.ArgumentParser(description="Find creators' public business emails.")
    p.add_argument("--platform", choices=["instagram", "tiktok", "youtube"], required=True)
    p.add_argument("--usernames", nargs="+", help="Handles or profile links you already have.")
    p.add_argument("--keywords", help="Or find creators in a niche who list an email.")
    p.add_argument("--followers-min", type=int)
    p.add_argument("--followers-max", type=int)
    p.add_argument("--max-emails", type=int, default=25, help="Stop after this many emails (you pay per email found).")
    p.add_argument("--out", default="emails.csv")
    args = p.parse_args()

    token = os.environ.get("APIFY_TOKEN")
    if not token:
        sys.exit("Set APIFY_TOKEN first: https://console.apify.com/settings/integrations")
    if not args.usernames and not args.keywords:
        sys.exit("Give --usernames or --keywords.")

    run_input = {"maxEmails": args.max_emails}
    if args.usernames:
        run_input.update(mode="usernames", usernames=args.usernames)
    else:
        run_input.update(mode="niche", keywords=args.keywords)
        if args.followers_min:
            run_input["followersMin"] = args.followers_min
        if args.followers_max:
            run_input["followersMax"] = args.followers_max

    client = ApifyClient(token)
    run = client.actor(f"influencer-data/{args.platform}-email-finder").call(run_input=run_input)
    if run is None or run.status != "SUCCEEDED":
        sys.exit(f"The run didn't succeed: {run.status_message if run else 'no run'}")

    rows = list(client.dataset(run.default_dataset_id).iterate_items())
    found = [r for r in rows if r.get("emailFound")]
    with open(args.out, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=COLUMNS, extrasaction="ignore")
        writer.writeheader()
        for r in found:
            writer.writerow({**r, "allEmails": ", ".join(r.get("allEmails") or []), "phones": ", ".join(r.get("phones") or [])})

    print(f"{len(found)} emails saved to {args.out}")
    if run.status_message:
        print(run.status_message)


if __name__ == "__main__":
    main()
