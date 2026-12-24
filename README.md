# AI Crawlers, `/llms.txt` & `/pricing.md` Benchmark (December 2026)

Public, read-only HTTP audit datasets published by **[Verpeak](https://verpeak.com)** under **CC BY 4.0**. Free to quote, analyze, or cite with attribution.

## Datasets Included

| File | Sample | Scanned (UTC) |
| --- | --- | --- |
| `ai-crawlers-100-brands-2026-12.csv` / `.json` | 100 brands (45 D2C/Shopify, 45 B2B SaaS, 10 agencies) | `2026-12-19T20:40:53Z` |
| `geo-vendors-readiness-2026-12.csv` / `.json` | 15 AI visibility & SEO vendors | `2026-12-24T19:19:22Z` |
| `india-d2c-agencies-2026-12.csv` | 12 Indian D2C brands + 13 Indian Shopify/SEO/GEO agencies | `2026-12-24T23:05Z–23:30Z` |

## Headline Findings

### 100-Brand Audit
- **77/100** serve a non-HTML `/llms.txt` (91% of SaaS, 69% of D2C, 50% of agencies)
- **21/100** publish `/pricing.md` — **0/45 D2C/Shopify stores** do
- **12/100** expose `Product`, `Offer`, `SoftwareApplication`, or `OnlineStore` JSON-LD on the homepage
- **5/100** returned WAF `403` or `429` blocks to passive GET probes (`bombas.com`, `drinkag1.com`, `whoop.com`, `wakefit.co`, `screamingfrog.co.uk`)
- **22/95** reachable `robots.txt` files explicitly name individual AI bots

### 15 GEO & SEO Vendor Self-Audit
- **10/15** serve a non-HTML `/llms.txt`
- **3/15** serve `/pricing.md` (`verpeak.com`, `rankscale.ai`, `withgauge.com`)
- **5/15** expose `Offer` / `Product` / `SoftwareApplication` JSON-LD on homepage HTML
- **3/15** explicitly name AI bots in `robots.txt`

## Free Interactive Tools & Full Write-Ups

- **Open Research Hub:** [verpeak.com/research](https://verpeak.com/research)
- **India AI Visibility Guide:** [verpeak.com/blog/best-ai-visibility-tool-in-india](https://verpeak.com/blog/best-ai-visibility-tool-in-india)
- **Test Your Own Domain (42 AI Bots, No Signup):** [verpeak.com/tools/ai-bots-checker](https://verpeak.com/tools/ai-bots-checker)
- **Validate `/pricing.md`:** [verpeak.com/tools/pricing-md-validator](https://verpeak.com/tools/pricing-md-validator)
- **Check JSON-LD Schema:** [verpeak.com/tools/json-ld-checker](https://verpeak.com/tools/json-ld-checker)
- **OpenAPI 3.1 & Remote MCP Docs:** [verpeak.com/docs](https://verpeak.com/docs)

## License

Data licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/).

Suggested citation:
> Verpeak Research (2026). "State of AI Crawlers, /llms.txt, and /pricing.md Across 100 Brands & 15 GEO Vendors." https://verpeak.com/research
