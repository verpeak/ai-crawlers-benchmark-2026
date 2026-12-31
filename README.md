Public, read-only HTTP audit datasets published by **[Verpeak](https://verpeak.com?utm_source=github&utm_medium=readme&utm_campaign=github-benchmark-2026)** under **CC BY 4.0**. Free to quote, analyze, or cite with attribution.

## Datasets Included

| File | Sample | Scanned (UTC) | Full Write-Up |
| --- | --- | --- | --- |
| `ai-crawlers-100-brands-2026-12.csv` / `.json` | 100 brands (45 D2C/Shopify, 45 B2B SaaS, 10 agencies) | `2026-12-19T20:40:53Z` | [100-Brand Study](https://verpeak.com/research/state-of-ai-crawlers-100-brands-2026?utm_source=github&utm_medium=readme&utm_campaign=github-benchmark-2026) |
| `geo-vendors-readiness-2026-12.csv` / `.json` | 15 AI visibility & SEO vendors | `2026-12-24T19:19:22Z` | [15-Vendor Self-Audit](https://verpeak.com/research/geo-vendors-self-audit-2026?utm_source=github&utm_medium=readme&utm_campaign=github-benchmark-2026) |
| `india-d2c-agencies-2026-12.csv` | 12 Indian D2C brands + 13 Indian Shopify/SEO/GEO agencies | `2026-12-24T23:05Z-23:30Z` | [Indian D2C & Agency Study](https://verpeak.com/research/indian-d2c-agencies-ai-readiness-2026?utm_source=github&utm_medium=readme&utm_campaign=github-benchmark-2026) |

## Headline Findings

### 100-Brand Audit
- **77/100** serve a non-HTML `/llms.txt` (41/45 SaaS, 31/45 D2C, 5/10 agencies)
- **21/100** publish `/pricing.md` (21/45 B2B SaaS, **0/45 D2C/Shopify stores**, 0/10 agencies)
- **12/100** expose `Product`, `Offer`, `SoftwareApplication`, or `OnlineStore` JSON-LD on the homepage
- **5/100** returned WAF `403` or `429` blocks to passive GET probes (`bombas.com`, `drinkag1.com`, `whoop.com`, `wakefit.co`, `screamingfrog.co.uk`)
- **21/95** reachable `robots.txt` files explicitly allow at least one named AI bot (22/95 either allow or block named AI bots, excluding a conflicting wildcard `Disallow: /`)

### 15 GEO & SEO Vendor Self-Audit
- **10/15** serve a non-HTML `/llms.txt`
- **3/15** serve `/pricing.md` (`verpeak.com`, `rankscale.ai`, `withgauge.com`)
- **5/15** expose `Offer` / `Product` / `SoftwareApplication` JSON-LD on homepage HTML
- **3/15** explicitly name AI bots in `robots.txt` at snapshot time (Verpeak subsequently added 11 explicit AI crawler allowances on `2026-12-25`)

## Statistical Note (Wilson 95% Confidence Intervals)

Small-sample proportions (`n = 15` to `n = 100`) carry meaningful sampling uncertainty. For journalists, researchers, and benchmark citations, here are exact Wilson 95% confidence intervals (`z = 1.96`) for the headline counts above:

| Metric | Count | Point Estimate | Wilson 95% CI |
| --- | --- | --- | --- |
| 100-Brand `/llms.txt` present | `77/100` | `77.0%` | `67.8%` to `84.2%` |
| 100-Brand `/pricing.md` present | `21/100` | `21.0%` | `14.2%` to `30.0%` |
| 100-Brand Offer/Product JSON-LD | `12/100` | `12.0%` | `7.0%` to `19.8%` |
| 100-Brand WAF `403`/`429` block | `5/100` | `5.0%` | `2.2%` to `11.2%` |
| 15-Vendor `/llms.txt` present | `10/15` | `66.7%` | `41.7%` to `84.8%` |
| 15-Vendor Offer/Product JSON-LD | `5/15` | `33.3%` | `15.2%` to `58.3%` |
| 15-Vendor `/pricing.md` present | `3/15` | `20.0%` | `7.0%` to `45.2%` |

Machine-readable `schema.org/Dataset` metadata is included in [`dataset-schema.json`](./dataset-schema.json) alongside [`CITATION.cff`](./CITATION.cff) for Zenodo, Google Dataset Search, Hugging Face, and Kaggle indexing.

## Reproduce & Check Any Domain (Zero Dependencies)

`audit.py` uses only the Python 3 standard library (zero email, zero telemetry, read-only `GET` requests, MIT licensed):

```bash
# Recompute headline counts straight from the three CSV files
python3 audit.py --summarize

# Check any domain live for robots.txt AI bots, non-HTML /llms.txt, /pricing.md, and Offer/Product JSON-LD
python3 audit.py example.com
```

On macOS framework Python 3.10 builds without system certs, run with Homebrew `python3.13` or install `certifi` rather than disabling TLS verification.

## Free Interactive Tools & Full Write-Ups

- **Open Research Hub:** [verpeak.com/research](https://verpeak.com/research?utm_source=github&utm_medium=readme&utm_campaign=github-benchmark-2026)
- **India AI Visibility Guide:** [verpeak.com/blog/best-ai-visibility-tool-in-india](https://verpeak.com/blog/best-ai-visibility-tool-in-india?utm_source=github&utm_medium=readme&utm_campaign=github-benchmark-2026)
- **Test Your Own Domain (42 AI Bots, Free Web Checker):** [verpeak.com/tools/ai-bots-checker](https://verpeak.com/tools/ai-bots-checker?utm_source=github&utm_medium=readme&utm_campaign=github-benchmark-2026)
- **Generate `/llms.txt`:** [verpeak.com/tools/llms-txt-generator](https://verpeak.com/tools/llms-txt-generator?utm_source=github&utm_medium=readme&utm_campaign=github-benchmark-2026)
- **Validate `/pricing.md`:** [verpeak.com/tools/pricing-md-validator](https://verpeak.com/tools/pricing-md-validator?utm_source=github&utm_medium=readme&utm_campaign=github-benchmark-2026)
- **Check JSON-LD Schema:** [verpeak.com/tools/json-ld-checker](https://verpeak.com/tools/json-ld-checker?utm_source=github&utm_medium=readme&utm_campaign=github-benchmark-2026)
- **OpenAPI 3.1 & Remote MCP Docs:** [verpeak.com/docs](https://verpeak.com/docs?utm_source=github&utm_medium=readme&utm_campaign=github-benchmark-2026)
- **MIT Starter Templates (JSON-LD, `robots.txt`, `/llms.txt`, `/pricing.md`):** [verpeak/ai-search-json-ld-templates](https://github.com/verpeak/ai-search-json-ld-templates)
- **MCP Directory Listings:** [Glama](https://glama.ai/mcp/connectors/com.verpeak/verpeak) | [MCPServers.org](https://mcpservers.org/servers/verpeak-com) | [Awesome MCP Servers](https://github.com/Sagargupta16/awesome-mcp-servers) | [TensorBlock](https://tensorblock.co/mcp/servers/verpeak-com-mcp-ae52cf10) | [Awesome Claude Code Mastery](https://github.com/shahshrey/awesome-claude-code-mastery) | [Awesome AI Startups](https://github.com/nowork-studio/awesome-ai-startups) | [Awesome WebMCP Sites](https://lf3551.github.io/awesome-webmcp-sites/) | [Not Human Search (90/100)](https://nothumansearch.ai/site/verpeak.com) | [Skills Directory (100/100)](https://www.skillsdirectory.com/skills/verpeak-ai-search-readiness) | [Noetio](https://noetio.com/ai-marketing-tools/ai-visibility/verpeak)

## New Guides & Verified Third-Party Profiles (Dec 26, 2026)

- **Technical Guides on Verpeak:**
  - [OAI-SearchBot vs GPTBot vs ChatGPT-User](https://verpeak.com/blog/oai-searchbot-vs-gptbot-vs-chatgpt-user?utm_source=github&utm_medium=readme&utm_campaign=github-benchmark-2026) (also on [Medium](https://medium.com/@kumawataadarsh1/oai-searchbot-vs-gptbot-vs-chatgpt-user-what-to-allow-in-robots-txt-52c3fa35ca88))
  - [Shopify agents.md.liquid vs llms.txt.liquid](https://verpeak.com/blog/shopify-agents-md-vs-llms-txt-liquid?utm_source=github&utm_medium=readme&utm_campaign=github-benchmark-2026) (also on [DEV.to](https://dev.to/aadarsh_kumawat/shopify-agentsmdliquid-vs-llmstxtliquid-why-standard-theme-tags-render-blank-gp9))
  - [Core Web Vitals MCP Workflow](https://verpeak.com/blog/core-web-vitals-mcp-guide?utm_source=github&utm_medium=readme&utm_campaign=github-benchmark-2026)
  - [GSC API `scope: "generativeAi"` + Regex Workaround (Hashnode)](https://verpeak-notes.hashnode.dev/gsc-api-scope-generative-ai-overviews-ai-mode-regex-2026)
  - [JSON-LD Offer & Product Schema Study (Hashnode)](https://verpeak-notes.hashnode.dev/json-ld-offer-product-schema-100-brands-15-geo-vendors-2026)
- **Additional Verified Listings & Readiness Scores:** [Ora.ai (73/100, Grade B, #7,882)](https://ora.ai/score/verpeak.com) | [SaaSHub (Verified)](https://www.saashub.com/verpeak) | [LaunchBuff](https://launchbuff.com/products/verpeak-4nzljl) | [Stepthrough / Ynteractive](https://learn.ynteractive.com/content/ai-tools/marketing-social#tool-verpeak) | [Launch Index](https://launchindex.ai/product/286196)

## License

Data licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). `audit.py` is MIT licensed.

Suggested citation:
> Verpeak Research (2026). "State of AI Crawlers, /llms.txt, and /pricing.md Across 100 Brands & 15 GEO Vendors." https://verpeak.com/research
