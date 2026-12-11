---
name: irish-brand-and-competitor-check
description: Check a business name, domain and Irish competitors before building or launching a site (Decodo search, DataForSEO Irish search volumes, Vercel domain availability, name-collision check). Use when Noel proposes a brand or domain name, asks what competitors charge, or wants keyword targets for Ireland.
---

# Irish brand, domain and competitor check

Do these in order and report evidence, not opinion. This is research, not legal advice: tell Noel to confirm trademarks with a solicitor.

1. **Name collision.** Decodo `search` with `geo: "Ireland"` for the exact name in quotes, and for the name without spaces. Look for: government or state bodies, regulated sectors, well-known software products with near-identical names. Learned example: "AI Ready Ireland" is the Government's AIReady.ie programme (launched April 2026), which is a serious problem when selling to TDs and councillors. "AppMaster" is an established no-code platform (appmaster.io), so "AppMasterLabs" is close.
2. **Domains.** Vercel `get_bulk_availability` (read-only). It does not return `.ie` results, so `.ie` needs a check at the IE Domain Registry or a registrar. Never buy or register a domain without Noel's explicit instruction.
3. **Search volumes.** DataForSEO `kw_data_google_ads_search_volume` with `location_name: "Ireland"`. Volumes for Irish niche terms are tiny: "google business profile" about 4,400, "web design ireland" about 480, "ai receptionist" about 70, "digital receptionist" about 10 (Dec 2026). Lead titles with the higher-volume phrase and keep the client's own phrase in the H1.
4. **Competitors.** Decodo `search` then `scrape_as_markdown` (use `tokenLimit` of 4000 to 6000). Some sites return 405 or 400; use the search snippet instead. Record prices only if they are on the page. Irish AI receptionists seen: ai-receptionist.ie (managed), Jodie (49 euro a month), Bot Bureau (about 50), CallMeIE (from 149). Websites from about 399 euro.
5. **Decide.** Recommend one option with the trade-off, and say what evidence is missing. Do not copy competitors' unsourced statistics.
