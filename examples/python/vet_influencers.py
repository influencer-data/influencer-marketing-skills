"""Vet a shortlist of influencers: audience country, audience credibility (fake followers), engagement and price.

    export APIFY_TOKEN=...
    python vet_influencers.py natgeo nasa https://www.tiktok.com/@khaby.lame
    python vet_influencers.py --platform youtube mkbhd --target-country "United States"

Runs the influencer-data/influencer-audience-report Actor on Apify: pay per report delivered
($0.29 each on Apify's free plan, less on paid plans; creators that aren't found cost nothing,
and a creator you already paid for in the last 30 days is free).
"""
import argparse
import csv
import os
import sys

from apify_client import ApifyClient

ACTOR = "influencer-data/influencer-audience-report"


def risk(credibility):
    """The Actor's own fake-follower label: Low from 75% credible followers, Medium from 60%, High below."""
    if credibility is None:
        return "unknown"
    return "Low" if credibility >= 75 else "Medium" if credibility >= 60 else "High"


def share_in(row, country):
    for c in row.get("audienceCountries") or []:
        if c.get("country", "").lower() == country.lower():
            return c.get("percent")
    return 0.0


def main() -> None:
    p = argparse.ArgumentParser(description="Audience, credibility, engagement and price for a list of creators.")
    p.add_argument("creators", nargs="+", help="Handles or profile links (a link sets its own platform).")
    p.add_argument("--platform", choices=["instagram", "tiktok", "youtube"], default="instagram", help="Platform for bare handles.")
    p.add_argument("--target-country", help="The market you're buying; adds the audience share in that country.")
    p.add_argument("--out", default="vetting.csv")
    args = p.parse_args()

    token = os.environ.get("APIFY_TOKEN")
    if not token:
        sys.exit("Set APIFY_TOKEN first: https://console.apify.com/settings/integrations")

    client = ApifyClient(token)
    run = client.actor(ACTOR).call(run_input={
        "usernames": args.creators,
        "platform": args.platform,
        "includePosts": False,
        "includeSimilar": False,
        "includeFullReport": False,
    })
    if run is None or run.status != "SUCCEEDED":
        sys.exit(f"The run didn't succeed: {run.status_message if run else 'no run'}")

    rows = []
    for r in client.dataset(run.default_dataset_id).iterate_items():
        if r.get("status") != "ok":
            print(f"  {r.get('username')}: {r.get('status')} ({r.get('note')}) - not charged")
            continue
        out = {
            "username": r["username"],
            "platform": r["platform"],
            "followers": r.get("followers"),
            "engagementRatePercent": r.get("engagementRatePercent"),
            "engagementPercentile": r.get("engagementPercentile"),
            "audienceCredibilityPercent": r.get("audienceCredibilityPercent"),
            "fakeFollowerRisk": risk(r.get("audienceCredibilityPercent")),
            "topAudienceCountry": r.get("topAudienceCountry"),
            "topAudienceCountryPercent": r.get("topAudienceCountryPercent"),
            "audienceFemalePercent": r.get("audienceFemalePercent"),
            "topAudienceAge": r.get("topAudienceAge"),
            "priceEstimates": "; ".join(f"{e['format']} {e['min']}-{e['max']}" for e in r.get("priceEstimates") or []),
        }
        if args.target_country:
            out[f"audienceIn{args.target_country.replace(' ', '')}Percent"] = share_in(r, args.target_country)
        rows.append(out)

    if not rows:
        sys.exit("No reports delivered.")
    with open(args.out, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    print(f"{len(rows)} creators vetted, saved to {args.out}")
    for r in rows:
        print(f"  @{r['username']:<22} credibility {r['audienceCredibilityPercent']}% (fake-follower risk {r['fakeFollowerRisk']}), "
              f"top country {r['topAudienceCountry']} {r['topAudienceCountryPercent']}%, ER {r['engagementRatePercent']}%")


if __name__ == "__main__":
    main()
