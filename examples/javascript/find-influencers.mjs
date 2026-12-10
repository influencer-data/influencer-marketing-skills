// Find Instagram, TikTok or YouTube influencers by niche, size and audience country.
//
//   export APIFY_TOKEN=...   # https://console.apify.com/settings/integrations
//   npm install
//   node find-influencers.mjs tiktok "skincare" 10000 200000 "United States"
//
// Runs the influencer-data/influencer-search Actor on Apify: pay per creator returned
// ($0.005 each on Apify's free plan, less on paid plans).
import { ApifyClient } from 'apify-client';

const [platform = 'instagram', keywords = 'fitness', followersMin = '20000', followersMax = '300000', audienceCountry] = process.argv.slice(2);
if (!process.env.APIFY_TOKEN) {
    console.error('Set APIFY_TOKEN first: https://console.apify.com/settings/integrations');
    process.exit(1);
}

const input = {
    platform,
    keywords,
    followersMin: Number(followersMin),
    followersMax: Number(followersMax),
    maxResults: 25,
};
if (audienceCountry) {
    input.audienceLocations = [audienceCountry];
    input.audienceLocationMinShare = 30; // percent of the audience in that country
}

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });
const run = await client.actor('influencer-data/influencer-search').call(input);
if (run.status !== 'SUCCEEDED') {
    console.error(`The run didn't succeed: ${run.statusMessage}`);
    process.exit(1);
}
const { items } = await client.dataset(run.defaultDatasetId).listItems();

console.log(`${items.length} creators${run.statusMessage ? ` (${run.statusMessage})` : ''}`);
console.table(items.map((c) => ({
    username: c.username,
    followers: c.followers,
    'ER %': c.engagementRatePercent,
    'avg likes': c.avgLikes,
    profile: c.profileUrl,
})));
