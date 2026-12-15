# SEO Governance – unclπ ai
Version 0.2 | 2026-12-15 | Pre-launch

## Binding rules
- Preserve the intentional noindex,nofollow until explicit launch approval. This is not access control; public PDFs and assets may be discoverable independently. Never use robots.txt blocking as a substitute for noindex.
- Preserve brand, design, accessibility, legal notices and factual claims. No invented qualifications, reviews, locations or client references.
- Each indexable page needs a distinct search intent, accurate title and description, absolute self-canonical, semantic headings and crawlable internal links.
- DE/EN/FR/NL: use stable language URLs and reciprocal hreflang only for published equivalent pages. Keep German-only publications labelled as such; no fabricated translations. Preserve existing root URL until migration is validated.
- Publish structured data only for verified visible entities; validate against Schema.org and relevant search engine requirements. Do not promise rich results or AI citations.
- No tracking or third-party scripts without privacy review. No keyword stuffing or mass-generated doorway pages.

## Release gate
After explicit approval, remove intentional indexing restrictions, verify HTTP status and robots directives, generate sitemap containing only canonical indexable URLs, publish robots.txt with sitemap reference, check links and redirects, validate language alternates and structured data, and submit to verified Search Console/Bing accounts. Check PDFs separately. Confirm mobile/desktop rendering and Lighthouse lab metrics; field Core Web Vitals require real-user data.
 
## Baseline findings
Root index.html: single H1, static HTML content, German language, anchor-based business areas, empty favicon, no canonical or social metadata before this change. robots.txt and sitemap.xml absent at repository root at initial audit. Metadata updated on review branch; no body changes. Existing publication thumbnails with empty alt may be decorative if adjacent text conveys equivalent information; verify in context. No live performance, search demand, ranking, PDF indexation or external link validation completed.
 
## Next implementation stages
Build unique service and publication landing pages only where content supports distinct intent. Validate European keyword demand per language and market before finalizing copy. Use real approved social image and favicon. Establish author/source/date information for publications, appropriate entity markup, and automated checks for broken links, duplicate metadata, indexing directives and locale consistency. Keep this standard versioned and update after material changes.

## Brand identity and search variants
Primary name: unclπ ai. Established ASCII alternative: unclP.ai. Treat both as one entity; use WebSite.name and alternateName, and natural visible references. Research unclp ai and unclp consulting as query variants, not separate brands. The ASCII alternative is not a verified domain; retain the actual canonical URL. Validate JSON-LD extraction and CSP compatibility before release. Avoid keyword stuffing.
