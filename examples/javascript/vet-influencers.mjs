// Vet influencers before a deal: audience country, audience credibility (fake followers) and engagement.
//
//   export APIFY_TOKEN=...
//   node vet-influencers.mjs natgeo nasa https://www.tiktok.com/@khaby.lame
//
// Runs the influencer-data/influencer-audience-report Actor on Apify: pay per report delivered
// ($0.29 each on Apify's free plan, less on paid plans). Creators that aren't found cost nothing.
import { ApifyClient } from 'apify-client';

const usernames = process.argv.slice(2);
if (!usernames.length || !process.env.APIFY_TOKEN) {
    console.error('Usage: APIFY_TOKEN=... node vet-influencers.mjs <handle or profile link> [...]');
    process.exit(1);
}

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('influencer-data/influencer-audience-report').call({
    usernames,
    platform: 'instagram', // used for bare handles; profile links set their own platform
    includePosts: false,
    includeSimilar: false,
    includeFullReport: false,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();

// The Actor's own fake-follower label: Low from 75% credible followers, Medium from 60%, High below.
const risk = (c) => (c == null ? 'unknown' : c >= 75 ? 'Low' : c >= 60 ? 'Medium' : 'High');
console.table(items.map((r) => (r.status !== 'ok'
    ? { username: r.username, status: r.status }
    : {
        username: r.username,
        platform: r.platform,
        followers: r.followers,
        'credibility %': r.audienceCredibilityPercent,
        'fake-follower risk': risk(r.audienceCredibilityPercent),
        'top country': `${r.topAudienceCountry} ${r.topAudienceCountryPercent}%`,
        'ER %': r.engagementRatePercent,
    })));
