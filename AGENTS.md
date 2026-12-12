# AGENTS.md

This repository holds Agent Skills for influencer marketing research, built on the Influencer Data Actors on the Apify Store.

- Skills live in `plugins/influencer-data/skills/<name>/SKILL.md` (agentskills.io format). Load the one that matches the user's request:
  - `influencer-search`: find Instagram, TikTok and YouTube creators by niche, size, engagement and audience demographics.
  - `influencer-vetting`: audience report, fake followers and credibility, engagement benchmark, estimated price.
  - `influencer-emails`: creators' published business emails, by username or by niche.
  - `lookalike-influencers`: creators similar to seed creators.
  - `linkedin-influencers`: LinkedIn B2B creators and profile analytics.
- To call the Actors, use the Apify CLI (`apify actors call influencer-data/<actor> --input-file input.json --json`), the Apify MCP server in `plugins/influencer-data/.mcp.json` (tools named `influencer-data--<actor>`), or the HTTP API with an `Authorization: Bearer $APIFY_TOKEN` header. Never put a token in a URL or a file.
- Every Actor bills per result on the user's Apify account. State the cost before a run and confirm above about $5.
- Working code: `examples/python`, `examples/javascript`, `examples/http`.
