# Images still to create

Generated 14 Dec 2026 by scanning every page for image files that do not exist yet. Each row points to the full prompt in `Image-prompts.md` (line number in the last column). Save each file at the exact path shown and the page picks it up with no code change.

## Page hero images (new, replacing fallbacks) (2)

| Save as | Size | Page | Prompt line |
|---|---|---|---|
| `/assets/images/insights/insights-hero.jpg` | 1920 × 1080 px minimum, 16:9 landscape | insights/ | 4514 |
| `/assets/images/who-we-are/processes/processes-hero.jpg` | 1920 × 1080 px minimum, 16:9 landscape | who-we-are/processes/ | 4525 |

## Missing story and hero images on live pages (10)

| Save as | Size | Page | Prompt line |
|---|---|---|---|
| `/assets/images/culture/career-opportunities/story.jpg` | 1200 × 800 px minimum, 3:2 landscape | culture/career-opportunities/ | 3570 |
| `/assets/images/culture/career-overview/story.jpg` | 1200 × 800 px minimum, 3:2 landscape | culture/career-overview/ | 3552 |
| `/assets/images/culture/csr/story.jpg` | 1200 × 800 px minimum, 3:2 landscape | culture/csr/ | 3588 |
| `/assets/images/hero/career-opportunities.jpg` | 1200 × 900 px minimum, 4:3 landscape | who-we-are/current-openings/ | 4536 |
| `/assets/images/partners/affiliate/story.jpg` | 1200 × 800 px minimum, 3:2 landscape | partners/affiliate/ | 3516 |
| `/assets/images/partners/referral/story.jpg` | 1200 × 800 px minimum, 3:2 landscape | partners/referral/ | 3534 |
| `/assets/images/partners/strategic/story.jpg` | 1200 × 800 px minimum, 3:2 landscape | partners/strategic/ | 3498 |
| `/assets/images/pr/blog-network.jpg` | 1920 × 1080 px minimum, 16:9 landscape | what-we-do/digital-pr-communication/blog-network/ | 4545 |
| `/assets/images/pr/quarterly-retainer.jpg` | 1920 × 1080 px minimum, 16:9 landscape | what-we-do/digital-pr-communication/quarterly-retainer/ | 4554 |
| `/assets/images/pr/thought-leadership.jpg` | 1920 × 1080 px minimum, 16:9 landscape | what-we-do/digital-pr-communication/thought-leadership/ | 4563 |

## SearchArtisans prototype screenshots (capture, not generate) (16)

| Save as | Size | Page | Prompt line |
|---|---|---|---|
| `/assets/images/products/searchartisans/screens/agent-console.png` | 720 × 1560 px minimum, 9:19.5 portrait phone capture | products/searchartisans/ | 4440 |
| `/assets/images/products/searchartisans/screens/artisan-profile.png` | 1440 × 900 px minimum, 16:10 desktop browser capture | products/searchartisans/ | 4377 |
| `/assets/images/products/searchartisans/screens/artisan-workspace.png` | 1440 × 900 px minimum, 16:10 desktop browser capture | products/searchartisans/ | 4404 |
| `/assets/images/products/searchartisans/screens/credentials.png` | 1440 × 900 px minimum, 16:10 desktop browser capture | products/searchartisans/ | 4476 |
| `/assets/images/products/searchartisans/screens/dispute-case.png` | 1440 × 900 px minimum, 16:10 desktop browser capture | products/searchartisans/ | 4422 |
| `/assets/images/products/searchartisans/screens/enterprise-maintenance.png` | 1440 × 900 px minimum, 16:10 desktop browser capture | products/searchartisans/ | 4458 |
| `/assets/images/products/searchartisans/screens/identity-resolution.png` | 1440 × 900 px minimum, 16:10 desktop browser capture | products/searchartisans/ | 4494 |
| `/assets/images/products/searchartisans/screens/insights.png` | 1440 × 900 px minimum, 16:10 desktop browser capture | products/searchartisans/ | 4485 |
| `/assets/images/products/searchartisans/screens/job-evidence.png` | 720 × 1560 px minimum, 9:19.5 portrait phone capture | products/searchartisans/ | 4395 |
| `/assets/images/products/searchartisans/screens/mandate.png` | 720 × 1560 px minimum, 9:19.5 portrait phone capture | products/searchartisans/ | 4503 |
| `/assets/images/products/searchartisans/screens/payments-ledger.png` | 1440 × 900 px minimum, 16:10 desktop browser capture | products/searchartisans/ | 4413 |
| `/assets/images/products/searchartisans/screens/programme-console.png` | 1440 × 900 px minimum, 16:10 desktop browser capture | products/searchartisans/ | 4467 |
| `/assets/images/products/searchartisans/screens/quote-compare.png` | 1440 × 900 px minimum, 16:10 desktop browser capture | products/searchartisans/ | 4386 |
| `/assets/images/products/searchartisans/screens/safeguarding.png` | 1440 × 900 px minimum, 16:10 desktop browser capture | products/searchartisans/ | 4449 |
| `/assets/images/products/searchartisans/screens/search-results.png` | 1440 × 900 px minimum, 16:10 desktop browser capture | products/searchartisans/ | 4368 |
| `/assets/images/products/searchartisans/screens/ussd.png` | 720 × 1560 px minimum, 9:19.5 portrait phone capture | products/searchartisans/ | 4431 |

## Added 14 December 2026: images for the three new articles

After you add the hero images, run `python3 tools/build_og_cards.py` then `python3 tools/sync_og_images.py` so each article gets its own social card. Until then the pages fall back to the Insights hero and the default share card. Each article has a hero and three inline images (12 in all). Prompts are at the end of `Image-prompts.md`.

| Path | Size | Used on |
| --- | --- | --- |
| `/assets/images/insights/iot-manufacturing-thumb.jpg` | 1200 × 630 px minimum | Industrial IoT article hero and card |
| `/assets/images/insights/iot-packaging-line.jpg` | 1600 × 900 px minimum | Industrial IoT inline figure |
| `/assets/images/insights/software-cost-thumb.jpg` | 1200 × 630 px minimum | Custom software cost article hero and card |
| `/assets/images/insights/software-scope-to-price.jpg` | 1600 × 900 px minimum | Custom software cost inline figure |
| `/assets/images/insights/mobile-app-cost-thumb.jpg` | 1200 × 630 px minimum | Mobile app cost article hero and card |
| `/assets/images/insights/mobile-quote-breakdown.jpg` | 1600 × 900 px minimum | Mobile app cost inline figure 1 |
| `/assets/images/insights/iot-retrofit-sensor.jpg` | 1600 × 900 px minimum | Industrial IoT inline figure 2 |
| `/assets/images/insights/iot-pilot-review.jpg` | 1600 × 900 px minimum | Industrial IoT inline figure 3 |
| `/assets/images/insights/software-requirements-workshop.jpg` | 1600 × 900 px minimum | Custom software cost inline figure 2 |
| `/assets/images/insights/software-milestone-plan.jpg` | 1600 × 900 px minimum | Custom software cost inline figure 3 |
| `/assets/images/insights/mobile-device-testing.jpg` | 1600 × 900 px minimum | Mobile app cost inline figure 2 |
| `/assets/images/insights/mobile-release-path.jpg` | 1600 × 900 px minimum | Mobile app cost inline figure 3 |

## Notes

- The 16 SearchArtisans screens are captures of the real prototype with sample data, not AI images. Until they exist, the page shows illustrative renderings.
- Hero images use a gradient overlay, so a darker, calmer left side of the frame works best.
- Photos of real, named people are not used on the site. Keep all generated people generic and free of logos or legible text.
