# GreaterHeight Technologies: Article Playbook

How we plan, write, illustrate, publish and quality-check every article, so that a new article is indistinguishable in standard from the 35 existing ones.

Status: updated 10 December 2026 after the audit of 9 December and the fixes made since (sections 12, 13 and 16 to 19); the five older-template Digital PR articles were rebuilt on the standard template the same day, and on the same day the paid-placement pages and articles were reworded to sell coverage rather than backlinks (see the paid links rule in section 4). Prose spelling is British/Nigerian English. House rule for new articles: no em dashes in copy (use commas, colons or parentheses). The prose em dashes in the seven older articles were removed on 10 December and the validator now reports none.

---

## 1. The standard in one paragraph

An article ships only when it is useful to a named reader, grounded in the Nigerian and African context, 3,500 to 5,000 words, built from the standard page anatomy (section 5), carries complete SEO, AEO and GEO markup (section 6), has its own editorial hero image and branded share card (section 7), is linked into the rest of the site (section 9), and passes `python3 tools/validate_articles.py` (section 10).

## 2. Where articles live

| | Insights | Digital PR & Communication |
|---|---|---|
| Audience | CTOs, engineering leads, technology buyers | Founders, executives, marketing and comms leads |
| Article URL | `/insights/blog/<slug>/` | `/what-we-do/digital-pr-communication/blog/<slug>/` |
| Listing page | `/insights/blog/` | `/what-we-do/digital-pr-communication/blog/` |
| Hero image | `/assets/images/insights/<short-name>-thumb.jpg` | `/assets/images/digital-pr-blog/dpr-article-<n>.jpg` (next number: 24) |
| Body images | `/assets/images/insights/` or the relevant service folder | `/assets/images/digital-pr-blog/dpr-article-<n>-body-<k>.jpg` |
| Current size (measured, approximate) | 15 articles, about 3,500 to 4,500 words | 23 articles, about 3,500 to 4,750 words |
| Reference template | `insights/blog/rag-pipelines-production/` | `what-we-do/digital-pr-communication/blog/geo-ai-search-recommendations/` |

Rule: always start a new article by copying the nearest reference template, never an older-template page (see section 12). Slugs are lowercase, hyphenated, 3 to 8 words, contain the main keyword, and never change after publishing.

Category names (shown in the hero and on cards) and listing filter keys:

- Insights, as used today: AI & Machine Learning (`ai`), Cloud & Infrastructure (`cloud`), Data Engineering (`data`), Mobile & Frontend and Software Architecture (`engineering`), Enterprise Technology (`digital-transformation`), Engineering Teams for Nigerian fintech (`african-tech`), Technology Leadership (`company`). The chip list also offers `all`.
- Digital PR: `google-ai`, `founder-executive`, `pr-media`, `crisis-risk`, `knowledge-panel`, `digital-reputation`, `review-ratings`, `personal-brand`, `insight-clarity`, `thought-leadership`, `social-media-pr`, `event-pr-tv`, `industry-news`, `press-releases`, `success-stories`. Digital PR cards can carry more than one key, separated by a space.

## 3. Step 0: the one-page brief (before any writing)

Nothing is written until each line below is answered in a short brief saved with the article's prompt entry.

1. **Working title and slug.**
2. **The reader and the moment:** who is searching, what just happened to them, what decision are they making.
3. **The question to answer in two or three sentences.** This becomes the opening of the short version box.
4. **Primary keyword** (goes in the title, the meta description's first sentence, the H1, the first paragraph and the slug) and 3 to 5 secondary phrases.
5. **The Nigerian or African angle:** what is different here (infrastructure, regulation, payments, media landscape, bandwidth, talent market). An article that would read the same for any country is not ready.
6. **Evidence plan:** which claims need a source, which are our own experience (say so), where a table or worked example will carry the argument.
7. **Service link:** which GreaterHeight service page this article supports, and the call to action that follows from it.
8. **Internal links:** at least 3 contextual links out (service pages, other articles), and which 2 to 3 older articles will link back.
9. **Category and filter keys.**
10. **Hero concept:** a real scene with a human subject doing specific work that reflects the article (section 7).
11. **Author and dates:** author is Segun Samuel unless stated; `datePublished` set at launch.

## 4. Content standard

- **Length:** 3,500 to 5,000 words. Do not pad. If the argument is complete earlier, add a worked example or a checklist, not filler.
- **Title:** states the benefit or question plainly. Page title format is `[Short Title] | GreaterHeight Technologies`, or `[Short Title] | GreaterHeight` when the long suffix would push it past 60 characters. The `<title>` may be a shortened form of the H1; the H1 keeps the full article title. One H1 only.
- **Structure:** 12 to 15 H2 sections, each with a keyword-aware `id`. Use H3 for steps and sub-points. Open each section with the answer, then explain.
- **Evidence over assertion:** every statistic is sourced in the Sources block or clearly labelled as our own experience or an estimate. Never invent figures, retention rates, client results or quotes. (A fabricated-statistics problem was found and removed from the testimonials page; do not repeat it.)
- **Paid links and SEO claims:** Google's spam policies expect paid links that could pass ranking credit to be marked `rel="nofollow"` or `rel="sponsored"`. Never promise ranking benefit, "dofollow" links or "domain authority" gains from a paid placement; sell reach, visibility and credibility. Domain Authority and Domain Rating are third-party metrics, not Google factors. Do not state timings for Google indexing other than Google's own "a few days to a few weeks". Service pages (bundles, blog network, media placement, retainer) follow the same rule: no "dofollow", "SEO backlinks" or domain-authority promises. Do not promise a review time, replacement placements, live links in every completion report, money-back or placement guarantees, guaranteed Google indexing or delivery times (such as 24 to 48 hours) unless the commitment is confirmed in writing; say that indexing is tracked and cannot be guaranteed. These were removed from the hub, bundles and Blog Network pages on 10 December 2026.
- **Useful artefacts in every article:** at least 2 comparison tables, at least 1 numbered step list or checklist, and where the topic allows it a worked example, a decision framework or a mistakes list.
- **Voice:** direct, practical, honest about trade-offs, written for a busy decision-maker. British spelling (organisation, optimise, programme, behaviour). No hype words, no filler openings, no em dashes.
- **Local specifics:** use real Nigerian context (naira costs, NDPR and regulator references where relevant, power and bandwidth realities, Lagos working conditions). Do not name real publications or companies in a way that implies endorsement or results we cannot support.
- **Read time:** words divided by 250, rounded, shown as "N min read".

## 5. Page anatomy (in order)

Copy these from the reference template. The class names are the ones already styled on the site.

1. Site chrome: preloader, header and mega-menu, search overlay, cookie banner (identical to the home page).
2. Breadcrumb: Home / [section] / Blog / article.
3. **Hero:** category link (`article-category-link`), H1, subtitle (`article-subtitle`), byline with date and read time, then the hero image (`article-hero-img`, 1200 x 630).
4. **Short version box:** `tldr-box` titled "The Short Version" with 4 to 5 bullets that carry the whole answer. The first sentence under the H1 should also answer the query directly (see decision 1 in section 13).
5. Two-column layout: **sidebar** with the collapsible table of contents (`toc-card`) and the service call to action (`sidebar-cta`); **article body** (`article-body`).
6. Body: H2 sections, tables, step lists (`step-item`), at least 3 inline images with descriptive alt text, callouts where they help.
7. **FAQ:** `faq-list` accordion with 4 to 5 questions, each answered in 2 to 4 sentences. The same questions and answers (plain text) appear in the FAQPage JSON-LD.
8. **Sources & Further Reading:** real, checkable sources.
9. **Methodology note:** one short paragraph stating how the article was researched and what is our own experience.
10. **Author byline** (`author-byline`): Segun Samuel, Founder & CEO, with the standard social links and the profile link, which goes to https://segunsamuel.com.
11. **Continue Reading** (`related-reads`): 3 related cards linking to relevant articles.
12. Closing call to action, footer (6-column wine footer, internal links only), WhatsApp float, back to top.

## 6. SEO, AEO and GEO checklist (all mandatory)

**SEO**
- `<title>`: `[Short Title] | GreaterHeight Technologies` or `| GreaterHeight`, 60 characters at most. `og:title` and `twitter:title` equal the `<title>`.
- Meta description: 150 to 160 characters, primary keyword in the first sentence, plain text only (never HTML).
- Canonical URL set to the article's own absolute URL.
- One H1, H2s for sections, keyword-aware `id`s.
- `og:title`, `og:description`, `og:url`, `og:type` = `article`, `og:site_name`, `og:locale` = `en_GB`.
- `twitter:card` = `summary_large_image`, plus `twitter:title`, `twitter:description`, `twitter:image`.
- `og:image` and `twitter:image` = the branded share card; `og:image:width` 1200, `og:image:height` 630, `og:image:alt` and `twitter:image:alt` set. `og:description` and `twitter:description` match the meta description.

**AEO and GEO (written for AI systems to quote)**
- Short version box at the top; question-style H2s where natural.
- FAQ section with 4 to 5 questions at the bottom.
- JSON-LD graph containing: Organization, BreadcrumbList, Article (headline, url, image = the clean hero photo, `datePublished`, `dateModified`, author as Person, publisher with logo `/assets/images/logo/greaterheight-logo.png`) and FAQPage.
- Visible author name and publish date on the page, matching the schema.
- Clear headings, bullets and facts rather than long undifferentiated paragraphs.

**Two defects to never repeat:** HTML (such as an `<a href>` link) inside a meta description or inside JSON-LD text. Both broke tags on live articles and had to be repaired. Links belong in the body only.

## 7. Imagery standard

Every article needs a hero image, a share card and at least 3 inline images (the three articles of 14 December 2026 were brought to this standard; older articles have not been changed). A missing image file hides its figure, so an article shows no inline images until the files exist.

**Prompt rules (every image prompt must follow these):**
- Looks like editorial or corporate documentary photography by a professional photographer. Not cinematic, not an AI-movie scene.
- A real environment and real context. Include a human subject doing specific real work when it suits the article.
- Meaningful and relevant: the image should reflect the article, create a hook, arrest attention and provoke curiosity.
- Name a focal length (35mm, 50mm or 85mm).
- Specify natural light sources (window light, overcast daylight, standard office overhead).
- Include at least one detail of imperfection or ordinary context (a coffee ring, a peeling sticky note, a creased page).
- Nigerian or African professional context; Lagos office settings or on-location where relevant.
- Brand colours appear naturally in props or clothing: forest green `#0D3D28`, teal `#005A3C`, crimson `#8C0D0C`, mint `#97EFC9`.
- Do not use: dramatic lighting, neon glow, screen glow, colour-graded ambience, product renders, abstract tech metaphors, night cityscapes, RGB lighting.
- No legible real publication names, brands or logos. If the GreaterHeight logo is ever needed, use `greaterheight-logo.png`, which must always be transparent.
- Compose with the subject in the middle two-thirds so the image survives the 1.91:1 share crop and the 2:1 hero crop.

**Prompt entry format in `Image-prompts.md` (one per image):**

```
## [path/filename.jpg]
Page Name: /path/to/page/
Prompt: [plain text, no blockquote markers]
Path: /assets/images/path/filename.jpg
Dimensions: 1200 × 630 px minimum, 1.91:1 landscape (hero image and og:image)
Placement: [where it appears]
```

Write the prompt entry before generating, and check there is not already an entry for the same path (duplicates were removed once already). Body images: 800 x 450, 16:9, same rules.

**The share card:** `tools/build_og_cards.py` builds `/assets/images/og/<slug>.jpg` from the hero, the article title and the crimson-to-teal rule. The default card `/assets/images/og/default-og.jpg` is used only when a hero is missing.

## 8. Authoring workflow (end to end)

1. Write the brief (section 3).
2. Add the hero and body image prompt entries to `Image-prompts.md`.
3. Copy the reference template into the new slug folder. Replace content, headings, ids, table of contents, FAQ, sources, methodology, dates and read time. Remove every trace of the template's own text.
4. Write the schema: Article image = hero URL, `datePublished` = launch date, FAQPage identical to the visible FAQ.
5. Generate the images from the prompts and save them at the exact `Path:` values.
6. Run, from the repo root:
   ```
   python3 tools/build_og_cards.py
   python3 tools/sync_og_images.py
   python3 tools/sync_faq_schema.py
   python3 tools/sync_footer.py
   python3 tools/sync_enhancements.py
   python3 tools/build_responsive_images.py --measure --only insights/blog/<slug>/index.html
   python3 tools/build_responsive_images.py --build
   python3 tools/build_dark_overrides.py
   python3 tools/build_search_index.py
   python3 tools/sync_discovery_files.py
   python3 tools/validate_articles.py
   python3 tools/page_inventory.py
   python3 tools/ui_smoke_test.py
   ```
7. Add the article to the listing page (section 11) and to `sitemap.xml`, `llms.txt` and `llms-full.txt` (section 12).
8. Add links from 2 to 3 older articles to the new one, and fill the new article's Continue Reading.
9. Run the human review (section 10), then commit and push.
10. After the deploy: refresh the social preview (LinkedIn Post Inspector, Facebook Sharing Debugger) and request indexing in Google Search Console.

## 9. Internal linking rules

- At least 3 contextual links in the body to service pages or other articles, with descriptive anchor text (not "click here").
- One link to the service page the article supports, near the start, and the call to action at the end.
- Link new articles from 2 to 3 relevant older articles, and add them to those articles' Continue Reading cards where it fits.
- Never place links inside meta tags or JSON-LD text, and keep headings as plain text.

## 10. Quality gate

**Automated (`tools/validate_articles.py`, exit code 1 blocks publishing):** title format, meta description present (length 150 to 160 is a warning), canonical, exactly one H1, all OG and Twitter tags, `og:type` = `article`, the share card or hero exists on disk, hero image present on the page, Article and FAQPage JSON-LD, a visible FAQ section. Warnings that do not block: meta description length and em dashes in page text. It does not check sources, table of contents, byline, related reads, spelling, dates or the listing card; those are on the human checklist.

**Human checklist before every push:**
- [ ] Every statistic is sourced or labelled as our own experience or an estimate.
- [ ] British spelling; no em dashes; no leftover template text or wrong slug.
- [ ] Meta description is 150 to 160 characters and reads as a sentence, not a keyword list.
- [ ] The first paragraph answers the query; the short version matches the body.
- [ ] Tables and step lists render on a 375 px wide screen.
- [ ] Every image has descriptive alt text; the hero looks right at the 2:1 crop.
- [ ] Internal links resolve; no external partner links in the footer.
- [ ] FAQ questions match the JSON-LD word for word.

## 11. Listing page rules

Each new article gets a card on its section's listing page, newest first, with: `data-cat` (one or more filter keys), `data-date` equal to `datePublished`, the hero image as the card thumbnail, category badge, date, topic tag, read time, H2 title, the same text as the meta description, the byline, and a "Read" link. Update the article count in the listing's stat strip if one is shown. Any new filter key needs a matching chip.

## 12. Site files to update on publish, and the known gaps

On every publish: add the article to `sitemap.xml` (with `lastmod`), `llms.txt` and `llms-full.txt`.

**Known gaps today (fix these so the older articles match this standard):**

1. **Sitemap and llms files (fixed 10 Dec 2026):** every real page is now in `sitemap.xml` and `llms-full.txt`; `llms.txt` is a curated shorter list and still omits about 57 pages by design. `tools/sync_discovery_files.py` keeps them in step.
2. **Five older-template articles (fixed 10 Dec 2026):** `does-pr-help-google-ranking`, `how-long-does-it-take-to-get-published`, `how-much-does-press-release-distribution-cost-in-nigeria`, `how-to-get-featured-in-nigerian-news-outlets` and `press-release-vs-sponsored-post-vs-oped` were rebuilt on the standard template: short version box, table of contents, "Segun Samuel, Founder & CEO" byline, Continue Reading, Sources & Further Reading, methodology note and one FAQ each. Unsupported claims were removed or labelled as our own experience, and the stray comma artefacts from the earlier dash replacement were fixed. Their read times were recalculated at 250 words a minute (15 to 16 minutes). The rebuild scripts are in `_notes/upgrade_pr/`, with the original pages kept there as `.orig` files. All 23 Digital PR listing cards now show the by-line "Segun Samuel" (the five rebuilt cards say "Segun Samuel, Founder & CEO" and carry the recalculated read times).
3. **Two crisis articles (fixed 10 Dec 2026):** `crisis-reputation-72-hour` and `crisis-reputation-first-24-hours` now have Sources blocks (NDPC and the Nigeria Data Protection Act breach clock, US CDC crisis communication guidance, Google and WhatsApp help pages) and a methodology note that says the timings and severity thresholds are our own framework. The invented statistics (72%, 3x, "48 hrs" and "72 hrs" tiles), the 6 to 18 month and 20 to 40 minute figures and the "consistently report" claim were removed or reworded.
4. **Insights listing thumbnails** still use the old 420 x 210 placeholder images in `/assets/images/blog/` instead of the new hero images.
5. **Summary box variants (fixed 10 Dec 2026):** every article now uses the short version box.
6. **Dates (fixed 10 Dec 2026):** the owner confirmed the first-of-the-month 2025 dates on the older Insights articles are real, so the listing cards were changed to match each article's `datePublished` and the lists are sorted newest first. The 11 Digital PR cards that differed by 1 to 7 days were also aligned to their article pages; the owner has not given real publication dates for them, so the page dates stand. On 12 Dec 2026 the sitemap `lastmod` was brought in line with `dateModified` for the seven rebuilt articles (`tools/sync_discovery_files.py` now does this on every run) and the two crisis articles gained a visible "Updated 10 December 2026" line. Rule from now on: `data-date` equals `datePublished`.
7. **Em dashes and one spelling slip: fixed on 10 December.** The 18 prose em dashes in 7 articles were replaced, and "license" as a noun in `fintech-nigeria-software-teams` is now "licence". The shared mega-menu call to action still contains one dash entity (`&#8212;`) on every page, which the validator does not count as article prose.
8. **Internal files (partly fixed 10 Dec 2026):** `ARTICLE-PLAYBOOK.md`, `Image-prompts.md`, `tools/`, `*.py` and `_notes/` are excluded from the website build in `_config.yml`, so they are not served at greaterheight.tech. The GitHub repository is public, so anyone can still read them on GitHub. Only a private repository (GitHub Pages on a private repo needs a paid plan) makes them truly private.

## 13. Decisions needed

1. **Summary box:** keep the short version box (bullets) as the house standard and require a direct-answer opening sentence, or add the 2 to 3 sentence "In short..." paragraph above it as well. The original brief asked for the paragraph; every article now uses the bullets.
2. **URLs:** `/articles/<slug>` was not adopted, to avoid breaking existing links. Revisit only with a redirect plan.
3. **Real publication dates:** resolved for the nine older Insights articles (owner: real). The 11 Digital PR articles whose card and page dates differed now use the page dates; they are consistent across page, schema, card and sitemap, but are not backed by records. Replace them if real publication dates are ever needed for press or citations.
4. **Cadence:** a sustainable rhythm (suggested: 2 articles a month per section, alternating service clusters) is a recommendation, not a commitment yet.

## 14. Topic strategy: write to support the services

Every article should feed a service page and answer a question a buyer actually asks. Build clusters, not one-offs: one broad guide, three or four narrower articles that link to it and to the service page.

| Cluster | Supports | Existing coverage | Gaps worth filling |
|---|---|---|---|
| AI and RAG in production | AI Consulting, Production Assurance, Generative AI | RAG pipelines, AI in African software teams | AI governance and risk for Nigerian firms, evaluating LLM vendors, cost control for AI workloads |
| Cloud and DevOps | Cloud Migration, DevOps Solutions | Why cloud migrations fail | Cloud cost management (FinOps) in naira terms, CI/CD for small teams, disaster recovery on poor power |
| Data engineering | Data Engineering, Analytics and BI | Data engineering for African enterprises | Data quality and governance, building a data warehouse step by step, NDPR-aware data design |
| Product engineering | Custom Software, MVP, SaaS | Microservices vs monolith, mobile-first, fintech teams | Build vs buy decisions, MVP scoping, QA and testing strategy, maintenance contracts |
| Enterprise and advisory | Legacy Modernisation, Digital Transformation | Legacy systems, 15 years of consulting | Digital transformation failure modes, IT strategy for mid-sized firms |
| PR and visibility | Digital PR, Reputation, Personal Branding | 23 articles across PR, GEO, crisis, knowledge panels | Case-led articles from real engagements (with permission), PR measurement, op-ed writing guide |

Choosing the next topic: pick the cluster with the thinnest coverage that maps to a service the business wants to sell, confirm the question has real search or buyer demand, then write the brief.

## 15. Ownership and upkeep

- Review each published article every 6 months: refresh facts, sources, prices and dates, update `dateModified` and the sitemap `lastmod`.
- Keep this playbook and the scripts in `tools/` (section 16) in step. If the page standard changes, change the reference templates, the validator and this document together.

## 16. Tools in `tools/` and when to run them

Run all from the repo root. Each script that changes files also has `--check` (changes nothing, exits 1 if something is out of step), except where noted.

| Script | What it does | Run it when |
|---|---|---|
| `validate_articles.py` | Publish gate for every article: title, meta, canonical, H1, OG and Twitter tags, schema, images, sources, em dashes | Before every push that touches an article |
| `validate_pages.py` | Publish gate for non-article pages: blocks on a missing title, description, canonical, OG image (file must exist) or FAQ where `_notes/keyword-map.csv` requires one; warns on description length, missing answer box and WebPage schema | Before every push that touches a non-article page |
| `sync_webpage_schema.py` | Adds a WebPage node to the JSON-LD of non-article pages that lack one | After adding a page |
| `page_inventory.py` | Classifies every HTML page; flags missing metadata, over-long alt text, stale search index, schema out of step | Before every push |
| `ui_smoke_test.py` | Loads every real page in headless Chromium; checks overflow and JavaScript errors | After layout or script changes (needs Playwright) |
| `build_og_cards.py`, `sync_og_images.py` | 1200x630 share cards for articles; points each article's social tags at the right file | After adding or re-heroing an article |
| `build_page_og_cards.py`, `sync_page_social_tags.py` | Same for non-article pages | After adding a page |
| `sync_faq_schema.py` | Writes FAQPage JSON-LD only from FAQ a visitor can see; removes it where no FAQ is visible (saving the Q and A to `_notes/`) | After any FAQ change |
| `publish_faqs.py` | One-off: published the reviewed FAQ sections on 23 pages from `_notes/faq-markup-removed.json` (decisions in `_notes/faq-review.json`) | Not needed again; use it as the pattern |
| `sync_breadcrumbs.py` | BreadcrumbList on every real page from the URL path | After adding a page |
| `sync_entity_schema.py` | One identical Organization entity in every JSON-LD block | After changing company details |
| `sync_footer.py` | One standard footer on every page (canonical = the Culture page footer) | After any footer change; `--check` in review |
| `build_search_index.py`, `sync_search.py` | The shared site search index and its wiring | After adding, renaming or removing a page |
| `sync_discovery_files.py` | Adds new pages to `sitemap.xml`, `llms.txt`, `llms-full.txt` (redirect stubs are skipped) | After adding a page |
| `build_article_illustrations.py` | Draws six flat illustrations (connection routes, pilot decision, cost drivers, milestone plan, device testing, release path) for the 14 December articles. Never writes the owner's own images | Only to redraw those six |
| `sync_enhancements.py` | Injects the shared dark-mode script, `assets/css/enhancements.css` and `assets/js/enhancements.js` (theme toggle, language switch, click-to-load maps and videos) into every real page. The article builder template does not include them, so run this after every article build | After building or rebuilding any page; `--check` in review |
| `build_dark_overrides.py` | Regenerates the dark-mode colour overrides inside `enhancements.css` by scanning every page's own CSS | After adding a page with new hard-coded colours |
| `build_responsive_images.py` | `--measure` renders pages at 390 and 1366 wide and records each image's displayed size (add `--only <page>` for new pages); `--build` writes WebP width variants to `assets/images/r/` and adds `srcset` and `sizes`; `--check` lists large images still without `srcset`. Never touches the original image | After adding images or pages |
| `build_french_pages.py` | Builds the French pages under `/fr/` from the English pages and `_notes/fr/strings.json`, adds hreflang to both, updates the sitemap, then runs `sync_faq_schema.py`. `--check` lists strings still untranslated (exit 1). Run it last, after every other sync tool | After editing any of the six French pages' English source |
| `build_pwa_icons.py` | Builds the app and home-screen icons (opaque cream background, safe margins; separate maskable set) from the emblem and never touches the emblem | If the logo emblem changes |
| `add_video.py` | Turns a Videos-page card into a click-to-load player (YouTube or MP4). Needs a real YouTube ID or file; add `--poster` and `--date` to also write VideoObject JSON-LD | When a real video is ready |
| `apply_meta.py` | Applies a {path: {title, description}} map | Bulk metadata edits |

**Page share cards (12 Dec 2026; logo badge removed 13 Dec 2026, cards carry no logo):** `build_page_og_cards.py` now also uses the first existing image a page references with `hero` in its file name, and the home page's `assets/images/home/hero-bg.jpg`. 64 of 133 page cards show a photo; the rest are plain brand fields. `Image-prompts.md` ends with a section of 47 prompts for pages that have no hero photo yet (save each at its `Path:` and re-run the card builder). Pages whose own hero prompts already exist (AI, Data, Marketing, About) need only their image generated. Legal pages keep the plain card.


## 17. Site facts register (single source of truth)

When any page repeats one of these, it must match. Change it here first, then on the site.

- **Experience:** "15+ years" (the company began in 2010; do not write other year counts).
- **Offices:** two, Lagos and Sheridan, Wyoming.
- **Clients:** "clients in multiple countries". Do not state a number of continents unless the owner confirms it.
- **Address:** 17B Debo Aina Street, Omole Phase 1, Ikeja, Lagos, Nigeria.
- **Email:** info@mail.greaterheight.tech.
- **WhatsApp:** +234 809 199 9991 (every `wa.me` link).
- **Phone:** two real Lagos lines, +234 913 999 9700 (primary: footer and schema) and +234 913 999 9300 (shown with the other on the contact page).
- **Positioning:** eyebrow "Technology. Strategy. Business."; H1 "We Engineer the Technology Behind Lasting Businesses".
- **Delivery phases (six):** Discovery, Architecture, Development, Quality Assurance, Deployment, Support & Growth. Master wording: How We Do It; Methodology uses the same names; Our Approach uses its own narrative names for the same six stages.
- **Commercial delivery models (six):** Public-Private Partnership, Offsite Delivery, Co-Development, Vendor Financing, Social Responsibility, Build-Operate Transfer. **Engagement structures (six):** Dedicated Team, Fixed-Scope Project, Staff Augmentation, Managed Services, Advisory Retainer, Discovery Sprint. Master page: `/who-we-are/processes/delivery-models/`.
- **Redirects:** GitHub Pages cannot send 301s, so moved pages are meta-refresh stubs (`<meta http-equiv="refresh">` plus canonical). Keep legal-page stubs; plan to remove other stubs 4 to 6 months after the move.

## 18. Evidence, disclosure and claim rules

1. No invented statistics, quotes, prices or sources. A figure is either sourced, or labelled as our own assumption, estimate or experience, with the assumptions shown.
2. If an article compares options GreaterHeight also sells (delivery models, hosting, hiring versus outsourcing, AI build or buy), it carries a one-line disclosure of that interest and tells the reader to test the advice against a second opinion.
3. Articles that touch law (data protection, contracts, employment, regulation) carry a "not legal advice" box; GreaterHeight is not a law firm, and the wording needs a lawyer's review before it is promoted.
4. Do not name individual authors, thinkers or public figures in article copy or replies unless the owner asks.
5. Do not publish unpublished commercial commitments (response times, notice periods, minimum terms, tier names, prices) as FAQ or body text. If it is not on the page or in a signed document, leave it out or say "agreed in the SLA".
6. FAQ markup mirrors visible text only. Answers that describe how GreaterHeight works ("we", "our") must be confirmed by the owner; general explainers need no confirmation.
7. Inline images that are not real photographs are captioned "Illustrative image"; each has a replacement brief in `Image-prompts.md`. Replace by saving a real photo at the same path.
8. Dates: `datePublished` equals the listing `data-date`; `dateModified` changes only when content changes.
9. No em dashes in new copy; no HTML in meta descriptions or JSON-LD text; British and Nigerian English.

## 19. Building a long article from a text source

For the 10 December 2026 rebuilds (the three Insights articles rebuilt from `/insights/<slug>/` into `/insights/blog/<slug>/`), the builder is `_notes/rebuild/build.py`:

1. Write `_notes/rebuild/<slug>.md` (body) and `<slug>.json` (title, h1, description, hero, tags, three related cards, methodology note).
2. Body syntax: `## id | Heading`, `- ` lists, `[text](url)`, `**bold**`, and blocks closed by `::end`: `::tldr`, `::table <caption>`, `::box ok|warn|note <Label>`, `::steps` (`Title :: text`), `::quote`, `::list`, `::faq` (`Q:`/`A:`), `::sources`; single-line `::img path | alt | caption` and `::meta-row`.
3. Run `python3 _notes/rebuild/build.py <slug>` to produce the page from the RAG reference template (table of contents, word count, read time, schema, breadcrumbs, related cards).
4. Replace the old URL with a redirect stub, update home and listing cards, then run the section 8 tool sequence.
Builder behaviour added 14 December 2026: an inline figure whose image file is missing hides itself, and a missing hero image falls back to `/assets/images/insights/insights-hero.jpg`. Add the real images, then run `tools/build_og_cards.py` and `tools/sync_og_images.py`.
Note: `_notes/` is excluded from the site build but visible in the public repository.

## 20. Legal and data-protection wording (12 Dec 2026)

- Nigeria's data-protection law is the Nigeria Data Protection Act 2023 (NDPA), regulated by the Nigeria Data Protection Commission (NDPC). The older NDPR stopped applying when the 2025 implementation directive (GAID) took effect on 19 September 2025. Do not cite the NDPR as current, and do not write "NDPR-compliant". Use "designed around" or "informed by" the NDPA.
- The Privacy Policy and the GDPR notice now carry a short "Nigerian Data Protection Law" section. A Nigerian data-protection lawyer should review both pages before the firm relies on them.
- Client geography: write "clients in Nigeria and internationally" unless a country is confirmed in writing. Offices: Lagos and Sheridan, Wyoming only.
- Named testimonials need the person's written permission, kept on file. Without it, describe the audience ("Fintech and technology startups") and do not use a quote, stars or a name.
- Prices on Digital PR pages are guide prices in naira, confirmed in the quote before work starts.

## 21. Published figures register (14 Dec 2026)

Figures in the three articles published on 14 December 2026. Re-check on the review date, change the article first, then this table.

| Article | Figure | Status | Review by |
|---|---|---|---|
| Custom software cost | Planning bands from about ₦1.8M to ₦65M+, the ₦10M worked example and feature-effort weeks | The author's planning figures, not a quote or a survey. Owner approval to publish under GreaterHeight: pending | June 2027 |
| Custom software cost | 15 to 25% yearly maintenance | Common planning allowance, not a GreaterHeight commitment | June 2027 |
| Mobile app cost | Planning bands and the three-year ownership example (₦18,871,000 total at ₦1,395 per US$) | Author's planning figures. Owner approval: pending. Exchange rate is the 10 Dec 2026 rate | June 2027 |
| Mobile app cost | Android 86.58% and iOS 13.31% in Nigeria (October 2026) | Sourced, StatCounter | Quarterly |
| Mobile app cost | Apple and Google 15% small-business fee rates; Google Play closed test of 12 testers for 14 days; Paystack local 1.5% + ₦100 | Sourced, store and provider pages | Quarterly |
| Software and mobile | NRS e-invoicing phases, VAT 7.5%, NDPA and GAID thresholds and penalties | Sourced. "Not legal or tax advice" boxes need a lawyer's review of wording | When the rules change, and June 2027 |
| Industrial IoT | NIST SP 800-82 Rev. 3, ISA/IEC 62443, OPC UA (IEC 62541), MQTT (ISO/IEC 20922) | Sourced standards | Yearly |
| Industrial IoT | Ikeja packaging-line scenario | Hypothetical, labelled as illustrative | Not needed |
| All three | Statements about how GreaterHeight delivers (code handover, store accounts in the client's name, design approval, real-device testing) | Removed or written as general advice. Add only after owner confirmation | On owner's reply |
