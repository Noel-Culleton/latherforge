# SEO notes

## Keyword map (one primary keyword per page)

Search volumes: Google Ads data for Ireland, pulled 11 Dec 2026 via DataForSEO. Volumes are small. Treat them as direction, not forecast.
No volume was returned for keywords marked "n/a".

| Page | Primary keyword | Ireland searches / month |
|---|---|---|
| Home | AI ready (headline phrase) | n/a |
| /website-design/ | website design (Ireland) | 390 ("website design ireland"), 480 ("web design ireland") |
| /google-visibility/ | Google Business Profile | 4,400 (all-Ireland, generic) |
| /seo-and-marketing/ | SEO management | n/a |
| /social-media-management/ | social media management | n/a |
| /digital-receptionist/ | AI receptionist | 70 ("ai receptionist"); only 10 for "digital receptionist" |
| /business-apps/ | business app development | n/a |
| /tds-and-councillors/ | constituency office | n/a |
| /towns/mullingar/ | website design (town) | 40 ("web design mullingar") |
| Guides | one long-tail phrase each | n/a |

Takeaways: lead the receptionist page with "AI receptionist" (7x the searches of "digital receptionist"), keep "digital receptionist" in the H1 and lead
because it is your phrase. "Google Business Profile" is the biggest term by far. Town pages are low volume: keep them few and make them genuinely local.

## What the build does on every page

Unique title (60 characters or fewer) and meta description (110 to 160), one H1, keyword in title and opening copy, canonical, Open Graph and Twitter tags,
`lang="en-IE"`, JSON-LD (ProfessionalService on all pages, Service on service pages, FAQPage where FAQs show, Article on guides,
BreadcrumbList), descriptive internal links (service to guide, to towns, to form), sitemap.xml, robots.txt, 404 page.
`python3 build.py` prints an SEO audit; it must say "0 with problems".

## Preview versus live

`CONFIG["site_url"]` is empty, so every page is `noindex` and robots.txt blocks crawlers. That is deliberate: it stops a preview being indexed.
When you have a real address, set it (for example `"https://example.ie"`, no trailing slash) and rebuild. Lighthouse SEO is 63 to 66 in preview
(is-crawlable fails by design) and 100 once `site_url` is set.

## Risks and decisions

1. **Brand name.** Renamed to AppMasterLabs (domain intended: appmasterlabs.com, shown as available on 11 Dec 2026, not registered). This avoids the Government's "AI Ready Ireland (AIReady.ie)" programme. Open risk: AppMaster.io is an established no-code platform with a very similar name, so check trademarks before you invest in the name. The headline "Is your business AI ready?" is kept as a generic phrase.
2. **Town pages.** They share a template. Google can treat near-identical location pages as thin. Add 100+ words of real local detail per town (`towns` in CONFIG)
   or drop the pages you cannot back up.
3. **Prices.** Competitors publish them (receptionists from about 49 to 149 euro a month, websites from about 399). Set `price` per service in CONFIG when decided.
4. **Proof.** Only your own projects are named, and three have no description yet (PodMove, HomeAdapt, AtticList). Add one line each.
5. **Reviews and testimonials.** None are shown. Add real ones with permission, then add `Review` schema.

## Competitors seen (Ireland, Dec 2026)

AI receptionist: ai-receptionist.ie (managed, Dublin, WhatsApp and chat), Jodie (49 euro a month), Bot Bureau (about 50), CallMeIE (from 149), BT Business.
Web and SEO: Digimark, websitedesignagency.ie (from 399), initiate.ie, Everblue Digital, VM Digital.
Social: socialmediamanager.ie, Unbound Media, Thrive, Whizz, Starling Digital.
None combine websites, SEO, social, AI receptionist and apps for traditional owners and constituency offices in one plain-English offer. That is your gap.
