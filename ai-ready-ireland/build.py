#!/usr/bin/env python3
"""AppMasterLabs: static site build.  Run:  python3 build.py   ->  dist/

Edit CONFIG to change content. Design lives in src/site.css and src/site.js.
Nothing here deploys anything. Preview with:  python3 -m http.server -d dist 8080
"""
import html, shutil, pathlib, re
from scene import scene

# ============================================================== CONFIG ====
CONFIG = {
    "site_name": "AppMasterLabs",
    # Intended domain (not registered by this build). Set site_url below when it is live.
    "domain": "appmasterlabs.com",
    "tagline": "Is your business AI ready?",
    "cta": "Book a free Business Check",
    # Leave empty for preview mode (form shows a "not sent" message).
    # Put your form handler URL here when you go live.
    "form_action": "",
    "year": 2026,
    # SEO: set this to the real live address (no trailing slash) when you go live.
    # While empty, every page is noindex and robots.txt blocks crawlers, so a preview can never be indexed.
    "site_url": "",
    "published": "2026-12-11",
    # Optional footer line. Empty now that the business is no longer called AI Ready Ireland.
    "disclaimer": "",

    # DRAFT copy: the original site's text was not available when this was
    # built. Replace any string here with the real wording. A service with
    # price=None shows no price block, so nothing is invented.
    "services": [
        dict(slug="website-design", title="Website Design for Small Businesses in Ireland", kw="website design", nav="Websites",
             h1="Website design for Irish businesses, built for phones first",
             lead="Clear pages for what you do, where you are and when you open. Built to load fast and be easy to use with one thumb.",
             meta="Website design for small businesses in Ireland: clear, fast, built for phones first. Book a free Business Check to see what to fix first.",
             items=["Pages for what you do, where to find you and how to get in touch",
                    "Designed for phones first, because that is where most people will see it",
                    "Opening hours, address and phone number that match your Google listing",
                    "A contact form and a tap-to-call button on every page",
                    "Written in plain English, with no jargon"],
             who="Shops, trades, clinics, cafes and local services that rely on people finding them and getting in touch.",
             faq=[("Do I need to know anything technical?", "No. You tell us what you do and we handle the rest. You will see everything before it goes live."),
                  ("Can I change the text myself later?", "That is agreed at the start. Tell us how often your information changes and we will set it up to suit."),
                  ("What happens at the free check?", "We look at how your business appears online today and tell you plainly what is worth fixing first.")],
             proof=["LatherForge", "AtticList", "TrackrRacing"], price=None),
        dict(slug="google-visibility", title="Google Business Profile Help for Irish Businesses", kw="Google Business Profile", nav="Google",
             h1="Google Business Profile set up right, so customers can find you",
             lead="Your Google Business Profile is often the first thing a customer sees when they search your town on their phone. We make sure it is correct, complete and current.",
             meta="Google Business Profile set-up and fixes for Irish businesses: correct hours, photos and reviews so local customers can find you.",
             items=["Set up or fix your Google Business Profile",
                    "Correct opening hours, photos, services and contact details",
                    "A simple way to ask happy customers for reviews",
                    "A check on how you appear for the searches your customers use",
                    "A short written summary of what we changed and what to do next"],
             who="Any business with a physical location or a service area, especially where customers search on their phone.",
             faq=[("Can you guarantee first place on Google?", "No one can, and you should be wary of anyone who says they can. We make your listing accurate and complete, which is what you control."),
                  ("Do I need a website first?", "Not always. A good Google listing helps even before a website. We will tell you which comes first for your business."),
                  ("How long does it take?", "Most listings can be corrected within days. Reviews and visibility build over weeks.")],
             proof=["GraveKeep", "TrackrRacing", "HomeAdapt"], price=None),
        dict(slug="seo-and-marketing", title="SEO Management and Marketing for Irish Businesses", kw="SEO management",
             nav="SEO and marketing",
             h1="SEO management and marketing, handled for you every month",
             lead="SEO management is not a one-off job. We look after your search visibility and your local marketing each month, and tell you in plain English what we did and what it brought in.",
             meta="Monthly SEO management and local marketing for Irish businesses: Google visibility, content, reviews and a plain-English report each month.",
             items=["Monthly SEO work on your website and your Google listing",
                    "Local pages and guides written for the searches your customers actually use",
                    "Review requests and replies handled for you",
                    "Simple tracking of the calls, forms and searches that matter",
                    "A short monthly report in plain English, with no jargon",
                    "Honest advice: if something is not working, we say so"],
             who="Businesses with a website or a Google listing that want steady enquiries without having to learn SEO themselves.",
             faq=[("Can you guarantee first place on Google?", "No. Nobody can, and you should be wary of anyone who says they can. We improve what you control and report honestly on what changed."),
                  ("How long until I see results?", "Fixes to your Google listing can show within weeks. Content and rankings usually take several months. We set out what to expect at the start."),
                  ("Is there a long contract?", "The terms are agreed with you at the start. Ask about them at the free Business Check.")],
             proof=["TrackrRacing", "GraveKeep", "LatherForge"], price=None),
        dict(slug="social-media-management", title="Social Media Management for Irish Businesses", kw="social media management",
             nav="Social media",
             h1="Social media management that keeps your business visible",
             lead="Social media management for businesses that know they should be posting but have no time. We plan, write and post, and you approve everything first.",
             meta="Social media management for Irish businesses: a month of posts planned and written in your voice, approved by you, with a plain monthly summary.",
             items=["A month of posts planned around your business and your season",
                    "Posts written in your voice, using your own photos",
                    "Posting on Facebook, Instagram and wherever your customers are",
                    "Comments and messages that need you flagged straight away",
                    "You approve every post before it goes out",
                    "A short monthly summary of what went out and what people did"],
             who="Shops, trades, cafes, clinics and local services that want a steady, honest presence without doing it themselves.",
             faq=[("Do I approve the posts?", "Yes. Nothing goes out until you have said yes."),
                  ("Which platforms will you use?", "The ones your customers use. We usually recommend one or two done well, not every platform."),
                  ("Will it sound like me?", "Posts are written in your voice from your own words and photos, and you can change anything before it is posted.")],
             proof=["LatherForge", "Aviation English Trainer", "TrackrRacing"], price=None),
        dict(slug="digital-receptionist", title="AI Receptionist for Irish Businesses (Digital Receptionist)", kw="AI receptionist", nav="AI receptionist",
             h1="An AI receptionist, so you never miss a call or message",
             lead="Our digital receptionist is an AI receptionist that answers when you are busy or closed. It takes a name, a number and the reason for the call, then sends you a clear summary.",
             meta="An AI receptionist for Irish businesses: a digital receptionist that answers calls and messages, takes details and passes urgent ones to you.",
             items=["Answers calls and messages when you cannot",
                    "Takes the caller's name, number and what they need",
                    "Sends you a short summary you can act on in a minute",
                    "Passes urgent matters to you straight away",
                    "Uses your wording, and you approve what it says"],
             who="Tradespeople on a job, clinics at lunch, shops after closing and anyone who loses work to a missed call.",
             faq=[("Does it replace me or my staff?", "No. It takes messages and answers simple questions such as hours and location. You deal with everything else."),
                  ("What if it gets something wrong?", "You approve what it can say and what it must pass to you. Anything unclear goes to you with the caller's details."),
                  ("Can I try it before committing?", "That is what the free Business Check is for. We show you how it would handle your real calls.")],
             proof=["PodMove", "Aviation English Trainer", "LatherForge"], price=None),
        dict(slug="business-apps", title="Business App Development for Irish Small Businesses", kw="business app development", nav="Apps",
             h1="Business app development for the jobs you do again and again",
             lead="Business app development for bookings, quotes, stock lists and customer records. We build one small tool around one real job, so your team uses it from the first day.",
             meta="Simple business apps for Irish small businesses: bookings, quotes, stock and customer records, built around one job and tested on real work.",
             items=["Built around one job, not a long feature list",
                    "Works on phones, tablets and computers",
                    "Your data stays yours, with clear rules on who can see what",
                    "Tested on your real work before your team relies on it",
                    "Looked after once it is live"],
             who="Businesses still using paper, spreadsheets or a pile of messages to run something that should be simple.",
             faq=[("How big can an app get?", "We start with the smallest version that does the job and add to it only when the first version is working."),
                  ("Who owns it?", "We agree this in writing at the start, so there are no surprises."),
                  ("Have you built apps before?", "Yes. Several are live and listed on this site under the projects built by Noel.")],
             proof=["PodMove", "HomeAdapt", "AtticList", "Aviation English Trainer"], price=None),
    ],

    "towns": [("Mullingar", "Westmeath"), ("Athlone", "Westmeath"), ("Tullamore", "Offaly"),
              ("Navan", "Meath"), ("Cavan", "Cavan"), ("Longford", "Longford")],

    "guides": [
        dict(slug="check-how-you-look-on-google", kw="how your business looks on Google", title="How to check how your business looks on Google in 10 minutes",
             lead="You do not need any tools. You need your phone and ten minutes.",
             body=[("Search for your business name", "Type your business name and town into Google on your phone. Check that the phone number, address and opening hours are right. If any are wrong, customers are already being sent the wrong way."),
                   ("Search for what you sell", "Now search the way a customer would, such as plumber Mullingar or hairdresser near me. Note whether you appear, and who appears above you."),
                   ("Look at your photos and reviews", "Open your listing. Are the photos recent? Are there reviews, and has anyone replied? A listing with no photos and no replies looks closed."),
                   ("Tap the call button", "Tap call on your own listing. Does the right phone ring? If nobody answers, ask what happens to that customer."),
                   ("Write down three fixes", "Pick the three things that would matter most to a customer and fix those first.")]),
        dict(slug="what-a-digital-receptionist-can-and-cannot-do", kw="digital receptionist", title="What a digital receptionist can and cannot do",
             lead="It is a tool for taking messages, not a replacement for you. Here is where the line sits.",
             body=[("What it can do", "Answer calls and messages when you cannot. Give your opening hours and address. Take a name, a number and the reason for the call. Send you a summary."),
                   ("What it should not do", "Give advice that needs your judgement, quote prices you have not approved or promise anything on your behalf. It passes those to you."),
                   ("Who stays in control", "You decide what it can say and what it must hand over. Anything outside those rules goes to you with the caller's details."),
                   ("When it is not the right fit", "If nearly every call needs a long conversation, a person answering is better. A digital receptionist helps most with the many short, repeat calls."),
                   ("How to test it safely", "Start with after-hours calls only. Read the summaries for a fortnight and adjust before extending it.")]),
        dict(slug="questions-to-ask-before-paying-for-a-website", kw="pay for a website", title="Five questions to ask before you pay for a website",
             lead="Ask these of anyone, including us. A good answer is short and clear.",
             body=[("Who owns it when it is finished?", "You should own your domain name and your content. Ask for this in writing."),
                   ("What will it cost each year after launch?", "Hosting, the domain and any updates. Ask for a list with the dates they renew."),
                   ("How will it look on my phone?", "Ask to see it on a phone, not only on a computer screen."),
                   ("How will customers contact me?", "A visible phone number, a tap-to-call button and a short form are usually enough."),
                   ("What happens if I want to leave?", "You should be able to take your site with you. If the answer is vague, think again.")]),
    ],

    # Proof = Noel's own projects. Descriptions marked None are shown as plain names.
    "projects": [
        ("PodMove", None), ("HomeAdapt", None), ("GraveKeep", "Grave care directory for Irish counties"),
        ("AtticList", None), ("LatherForge", "Soap-making recipes and tools"),
        ("TrackrRacing", "Daily horse racing tips and results"),
        ("Aviation English Trainer", "English practice for aviation"),
    ],

    "story": [
        dict(key="intro", h="Every shop on this street has a front door",
             p="Most customers now look at their phone before they look up the street. Scroll to see what that means for the shops on your main street."),
        dict(key="web", h="A website that tells them what you do",
             p="Your hours, your address and a button to call. Clear on a phone, quick to load, written in plain English.", link="website-design"),
        dict(key="google", h="Found on Google, and kept found",
             p="Your listing, your SEO and your local marketing, looked after every month so the right details are what get the call.", link="seo-and-marketing"),
        dict(key="reception", h="A digital receptionist for every call",
             p="It answers when you are busy or closed, takes the details and sends you a summary.", link="digital-receptionist"),
        dict(key="apps", h="Apps for the jobs you repeat",
             p="Bookings, quotes and stock, in one small tool your team can use from the first day.", link="business-apps"),
    ],

    "td": dict(
        title="Digital Receptionist for Constituency Offices", kw="constituency office",
        h1="A digital receptionist for your constituency office",
        lead="Calls and messages from constituents come in all day and after hours. A digital receptionist takes them, sorts them and gives your staff a clear list in the morning.",
        meta="A digital receptionist for TDs and councillors: answers constituent calls and messages after hours, logs them by topic and flags urgent cases.",
        items=["Answers calls and messages when the office is closed or busy",
               "Takes the constituent's name, number, area and what they need",
               "Sorts queries by topic, such as housing, health or roads, so staff see patterns",
               "Marks urgent cases for your staff straight away",
               "Never makes promises or states a position on your behalf"],
        points=[("Your office stays in charge", "You approve what it can say and what it must pass to a person. Anything outside those rules goes to your staff."),
                ("Data protection is part of the first conversation", "Constituent details are personal data. We agree what is kept, where, and for how long before anything is switched on."),
                ("Start small", "Begin with after-hours calls only. Review the summaries for a fortnight, then decide whether to extend it.")],
        faq=[("Is it suitable for councillors as well as TDs?", "Yes. The set-up is the same: one number or message line, your wording and your rules."),
             ("Does it speak for me?", "No. It takes details and gives factual information such as clinic times. It does not give opinions or make commitments."),
             ("Who sees the messages?", "Only the people you name. This is agreed with you before it starts.")]),
}

# ========================================================= END CONFIG =====
ROOT = pathlib.Path(__file__).parent
SRC, DIST = ROOT / "src", ROOT / "dist"
C = CONFIG
e = html.escape

def has(path): return (SRC / path).exists()

REG = []          # every page, for the SEO audit
def site_url(): return C["site_url"].rstrip("/")
def indexable(): return bool(site_url())
def abs_url(path): return f"{site_url()}/{path}" if indexable() else path
BRAND = C["site_name"]

def full_title(t):
    s = f"{t} | {BRAND}"
    return s if len(s) <= 60 else t

def jsonld(objs):
    import json
    return "".join('<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False).replace("</", "<\\/") + "</script>" for o in objs)

def org():
    o = {"@type": "ProfessionalService", "@id": abs_url("") + "#org", "name": BRAND,
         "description": "Websites, SEO and marketing, social media management, AI receptionists and business apps for Irish businesses and constituency offices.",
         "areaServed": {"@type": "Country", "name": "Ireland"}}
    if indexable(): o["url"] = site_url() + "/"
    return o

def crumbs(trail):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, **({"item": abs_url(p)} if indexable() else {})}
        for i, (n, p) in enumerate(trail)]}

def faq_ld(items):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}

def head(title, desc, root, path, extra="", schema=()):
    canon = (f'<link rel="canonical" href="{abs_url(path)}">' if indexable() else "")
    robots = "index,follow,max-image-preview:large" if indexable() else "noindex,nofollow"
    img = abs_url("img/og.jpg") if indexable() else f"{root}img/og.jpg"
    return f'''<!doctype html>
<html lang="en-IE"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">
<meta name="robots" content="{robots}">{canon}
<meta property="og:type" content="website"><meta property="og:locale" content="en_IE"><meta property="og:site_name" content="{e(BRAND)}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">{('<meta property="og:url" content="' + abs_url(path) + '">') if indexable() else ""}
<meta property="og:image" content="{img}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0A1A3A">
<link rel="icon" href="{root}favicon.svg" type="image/svg+xml">
<script>document.documentElement.className="js"</script>
<link rel="stylesheet" href="{root}site.css">{extra}{jsonld(schema)}</head>'''

def nav(root, current=""):
    cur = lambda k: " aria-current=page" if current == k else ""
    flat = "".join(f'<a href="{root}{s["slug"]}/"{cur(s["slug"])}>{e(s["nav"])}</a>' for s in C["services"])
    flat += f'<a href="{root}tds-and-councillors/"{cur("td")}>TDs and councillors</a>'
    is_svc = current in [s["slug"] for s in C["services"]] or current == "td"
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap top-in">
<a class="brand" href="{root}"><span class="lamp" aria-hidden="true"></span>{e(BRAND)}</a>
<button class="menu-btn" aria-expanded="false" aria-controls="site-nav">Menu</button>
<nav id="site-nav" aria-label="Main">
<div class="dd"><button class="dd-btn" aria-expanded="false" aria-controls="svc-panel"{' data-current="1"' if is_svc else ''}>Services</button><div class="dd-panel" id="svc-panel">{flat}</div></div>
<a href="{root}guides/"{cur("guides")}>Guides</a><a href="{root}about/"{cur("about")}>Our projects</a>
<a class="btn btn-gold btn-sm" href="{root}book/">{e(C["cta"])}</a></nav>
</div></header>'''

def footer(root):
    sv = "".join(f'<li><a href="{root}{s["slug"]}/">{e(s["nav"])}</a></li>' for s in C["services"])
    tw = "".join(f'<li><a href="{root}towns/{t.lower()}/">{t}</a></li>' for t, _ in C["towns"])
    return f'''<footer class="foot"><div class="wrap foot-in">
<div><p class="brand"><span class="lamp" aria-hidden="true"></span>{e(BRAND)}</p>
<p class="muted-on-dark">Websites, SEO and marketing, social media, AI receptionists and apps for Irish businesses and constituency offices.</p>
{("<p class=\"muted-on-dark small\">" + e(C["disclaimer"]) + "</p>") if C["disclaimer"] else ""}</div>
<div><h2>Services</h2><ul>{sv}<li><a href="{root}tds-and-councillors/">TDs and councillors</a></li></ul></div>
<div><h2>Towns</h2><ul>{tw}</ul></div>
<div><h2>More</h2><ul><li><a href="{root}guides/">Guides</a></li><li><a href="{root}about/">Projects built by Noel</a></li><li><a href="{root}book/">{e(C["cta"])}</a></li></ul></div>
</div><div class="wrap foot-base"><p>&copy; {C["year"]} {e(BRAND)}</p></div></footer>
<div class="sticky-cta" id="sticky-cta"><a class="btn btn-gold" href="{root}book/">{e(C["cta"])}</a></div>
<script src="{root}site.js" defer></script></body></html>'''

def page(title, desc, root, body, current="", extra="", bodyclass="", path="", kw="", trail=(), faqs=(), more=()):
    t = full_title(title)
    schema = [{"@context": "https://schema.org", **org()}]
    if trail: schema.append(crumbs([("Home", "")] + list(trail)))
    if faqs: schema.append(faq_ld(faqs))
    schema += list(more)
    html_ = (head(t, desc, root, path, extra, schema) + f'<body class="{bodyclass}">' + nav(root, current)
             + f'<main id="main">{body}</main>' + footer(root))
    REG.append(dict(path=path, title=t, desc=desc, kw=kw, html=html_))
    return html_

def bullets(items):
    return '<ul class="ticks">' + "".join(f"<li>{e(i)}</li>" for i in items) + "</ul>"

def faq(items):
    return '<div class="faq">' + "".join(
        f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in items) + "</div>"

def form(root, preset=""):
    opts = [("website", "A website"), ("google", "Found on Google"), ("seo", "SEO and marketing"), ("social", "Social media management"), ("receptionist", "A digital receptionist"),
            ("apps", "A business app"), ("office", "A constituency office service"), ("unsure", "I am not sure yet")]
    radios = "".join(
        f'<label class="choice"><input type="checkbox" name="need" value="{v}"{" checked" if v==preset else ""}><span>{l}</span></label>'
        for v, l in opts)
    return f'''<section class="band band-navy" id="book"><div class="wrap narrow">
<h2>{e(C["cta"])}</h2>
<p class="lead-on-dark">Three short steps. We look at how your business appears today and tell you plainly what is worth fixing first.</p>
<form class="stepform" data-action="{e(C["form_action"])}" novalidate>
<ol class="steps" aria-hidden="true"><li class="on"><i></i>What you need</li><li><i></i>Your business</li><li><i></i>How to reach you</li></ol>
<fieldset class="step on" data-step="1"><legend>What do you need?</legend>
<p class="hint">Tick as many as you like.</p><div class="choices">{radios}</div>
<p class="err" role="alert" hidden>Choose at least one, or pick "I am not sure yet".</p></fieldset>
<fieldset class="step" data-step="2"><legend>Tell us about your business</legend>
<label>Business name<input name="business" autocomplete="organization" required></label>
<label>Town<input name="town" autocomplete="address-level2" required></label>
<label>What do you do?<input name="what" required placeholder="For example: plumber, hair salon, solicitor"></label>
<p class="err" role="alert" hidden>Please fill in all three boxes.</p></fieldset>
<fieldset class="step" data-step="3"><legend>How can we reach you?</legend>
<label>Your name<input name="name" autocomplete="name" required></label>
<label>Phone<input name="phone" type="tel" autocomplete="tel" required></label>
<label>Email<input name="email" type="email" autocomplete="email" required></label>
<label>Best time to ring<select name="when"><option>Morning</option><option>Afternoon</option><option>Evening</option></select></label>
<p class="err" role="alert" hidden>Please add your name, phone number and a valid email.</p></fieldset>
<div class="step-actions"><button type="button" class="btn btn-quiet" data-back hidden>Back</button>
<button type="button" class="btn btn-gold" data-next>Next</button></div>
<p class="done" role="status" hidden></p>
</form></div></section>'''

def proof(names):
    d = dict(C["projects"])
    li = "".join(f'<li><strong>{e(n)}</strong>{(" <span>" + e(d[n]) + "</span>") if d.get(n) else ""}</li>' for n in names)
    return f'''<section class="band"><div class="wrap"><h2>Built and run by Noel</h2>
<p class="lead">These are live projects, not mock-ups. They show the kind of work you would get.</p><ul class="proof">{li}</ul></div></section>'''

# ----------------------------------------------------------------- pages
def hero_simple(h1, lead, root, crumb=None):
    return f'''<section class="hero-s"><div class="wrap">
<h1>{e(h1)}</h1><p class="lead-on-dark">{e(lead)}</p>
<p><a class="btn btn-gold" href="#book">{e(C["cta"])}</a></p></div></section>'''

def related(root, slug):
    g = {"website-design": 2, "google-visibility": 0, "seo-and-marketing": 0, "digital-receptionist": 1, "business-apps": 2, "social-media-management": 0}.get(slug, 0)
    guide = C["guides"][g]
    towns = "".join(f'<li><a href="{root}towns/{t.lower()}/">{e(C["services"][0]["nav"] if slug=="website-design" else "Services")} in {t}</a></li>' for t, _ in C["towns"][:3])
    return (f'<section class="band band-paper"><div class="wrap two"><div><h2>Read next</h2>'
            f'<p><a href="{root}guides/{guide["slug"]}/">{e(guide["title"])}</a></p></div>'
            f'<div><h2>Where we work</h2><ul class="plain">{towns}<li><a href="{root}towns/">All towns</a></li></ul></div></div></section>')

def three_steps():
    return '''<section class="band band-paper"><div class="wrap"><h2>How it works</h2>
<ol class="seq"><li><h3>We look</h3><p>A free Business Check. We see how your business appears today.</p></li>
<li><h3>We agree</h3><p>You get a short plan in plain English, with what to do first.</p></li>
<li><h3>We build</h3><p>You see everything before it goes live, and approve it.</p></li></ol></div></section>'''

def service_page(s):
    price = (f'<p class="price">{e(s["price"])}</p>' if s.get("price") else "")
    body = (hero_simple(s["h1"], s["lead"], "../") + f'''
<section class="band"><div class="wrap two"><div><h2>What you get</h2>{bullets(s["items"])}{price}</div>
<aside class="aside"><h2>Who it is for</h2><p>{e(s["who"])}</p></aside></div></section>'''
            + three_steps() + proof(s["proof"])
            + f'<section class="band"><div class="wrap narrow"><h2>Questions</h2>{faq(s["faq"])}</div></section>'
            + form("../", {"website-design": "website", "google-visibility": "google", "seo-and-marketing": "seo", "social-media-management": "social",
                           "digital-receptionist": "receptionist", "business-apps": "apps"}[s["slug"]]))
    body = body.replace('<section class="band band-navy" id="book">', related("../", s["slug"]) + '<section class="band band-navy" id="book">', 1)
    svc = {"@context": "https://schema.org", "@type": "Service", "name": s["title"], "serviceType": s["nav"],
           "description": s["meta"], "provider": {"@id": abs_url("") + "#org"}, "areaServed": {"@type": "Country", "name": "Ireland"}}
    return page(s["title"], s["meta"], "../", body, s["slug"], path=s["slug"] + "/", kw=s["kw"],
                trail=[(s["nav"], s["slug"] + "/")], faqs=s["faq"], more=[svc])

def td_page():
    t = C["td"]
    pts = "".join(f"<li><h3>{e(a)}</h3><p>{e(b)}</p></li>" for a, b in t["points"])
    body = (hero_simple(t["h1"], t["lead"], "../") + f'''
<section class="band"><div class="wrap"><h2>What it does for your office</h2>{bullets(t["items"])}</div></section>
<section class="band band-paper"><div class="wrap"><h2>How we keep it safe</h2><ul class="points">{pts}</ul></div></section>'''
            + three_steps() + proof(["PodMove", "HomeAdapt", "GraveKeep"])
            + f'<section class="band"><div class="wrap narrow"><h2>Questions</h2>{faq(t["faq"])}</div></section>'
            + form("../", "office"))
    svc = {"@context": "https://schema.org", "@type": "Service", "name": t["title"], "serviceType": "Digital receptionist for constituency offices",
           "description": t["meta"], "provider": {"@id": abs_url("") + "#org"}, "areaServed": {"@type": "Country", "name": "Ireland"}}
    return page(t["title"], t["meta"], "../", body, "td", path="tds-and-councillors/", kw=t["kw"],
                trail=[("TDs and councillors", "tds-and-councillors/")], faqs=t["faq"], more=[svc])

def town_page(town, county):
    body = (hero_simple(f"Website design and an AI receptionist for {town} businesses",
                        f"Main street businesses in {town}, {county}, win work when customers can find them, reach them and get an answer. We help with all three.", "../../") + f'''
<section class="band"><div class="wrap two"><div><h2>What we help {town} businesses with</h2>
{bullets([s["h1"] for s in C["services"]])}</div>
<aside class="aside"><h2>Start with the free check</h2><p>We look at how your business appears today in {town} and tell you what is worth fixing first.</p>
<p><a class="btn btn-gold" href="#book">{e(C["cta"])}</a></p></aside></div></section>'''
            + "".join("")
            + f'<section class="band band-paper"><div class="wrap"><h2>Our services</h2><ul class="cards">'
            + "".join(f'<li><a href="../../{s["slug"]}/"><h3>{e(s["nav"])}</h3><p>{e(s["lead"])}</p></a></li>' for s in C["services"])
            + '</ul></div></section>' + form("../../"))
    return page(f"Website Design and AI Receptionist in {town}",
                f"Website design, SEO, social media and an AI receptionist for businesses in {town}, {county}. Book a free Business Check.",
                "../../", body, "town", path=f"towns/{town.lower()}/", kw="website design",
                trail=[("Towns", "towns/"), (town, f"towns/{town.lower()}/")])

def towns_index():
    li = "".join(f'<li><a href="{t.lower()}/"><h3>{t}</h3><p>{c}</p></a></li>' for t, c in C["towns"])
    body = hero_simple("Where we work", "Businesses across the midlands and beyond. Pick your town, or book the free check from anywhere in Ireland.", "../") + \
        f'<section class="band"><div class="wrap"><ul class="cards cards-s">{li}</ul></div></section>' + form("../")
    return page("Towns We Work In Across Ireland", "Website design, SEO, social media and AI receptionists for businesses in Mullingar, Athlone, Tullamore, Navan, Cavan and Longford.", "../", body, "town", path="towns/", kw="towns", trail=[("Towns", "towns/")])

def guide_page(g):
    secs = "".join(f"<h2>{e(h)}</h2><p>{e(p)}</p>" for h, p in g["body"])
    body = hero_simple(g["title"], g["lead"], "../../") + f'<section class="band"><div class="wrap prose">{secs}</div></section>' + form("../../")
    art = {"@context": "https://schema.org", "@type": "Article", "headline": g["title"], "description": g["lead"],
           "datePublished": C["published"], "dateModified": C["published"], "inLanguage": "en-IE",
           "author": {"@id": abs_url("") + "#org"}, "publisher": {"@id": abs_url("") + "#org"}}
    return page(g["title"], g["lead"] + " Plain-English advice for Irish business owners.", "../../", body, "guides",
                path=f'guides/{g["slug"]}/', kw=g["kw"], trail=[("Guides", "guides/"), (g["title"], f'guides/{g["slug"]}/')], more=[art])

def guides_index():
    li = "".join(f'<li><a href="{g["slug"]}/"><h3>{e(g["title"])}</h3><p>{e(g["lead"])}</p></a></li>' for g in C["guides"])
    body = hero_simple("Plain-English guides", "Short, practical and free. No jargon.", "../") + \
        f'<section class="band"><div class="wrap"><ul class="cards">{li}</ul></div></section>' + form("../")
    return page("Plain-English Guides for Irish Business Owners", "Short, free, practical guides on Google, websites and AI receptionists for Irish small businesses and constituency offices. No jargon.", "../", body, "guides", path="guides/", kw="guides", trail=[("Guides", "guides/")])

def about_page():
    li = "".join(f'<li><strong>{e(n)}</strong>{(" <span>" + e(d) + "</span>") if d else ""}</li>' for n, d in C["projects"])
    body = hero_simple("Built and run by Noel", "Everything on this site is backed by projects that are live and in use. Here they are.", "../") + \
        f'<section class="band"><div class="wrap"><ul class="proof proof-l">{li}</ul></div></section>' + form("../")
    return page("Projects Built and Run by Noel", "Live projects built and run by Noel: PodMove, HomeAdapt, GraveKeep, AtticList, LatherForge, TrackrRacing and Aviation English Trainer.", "../", body, "about", path="about/", kw="projects", trail=[("Our projects", "about/")])

def book_page():
    body = ('<section class="hero-s"><div class="wrap"><h1>' + e(C["cta"]) + '</h1><p class="lead-on-dark">It takes about two minutes. There is no cost and no obligation.</p></div></section>'
            + form("../"))
    return page(C["cta"], "Book your free Business Check. See how your business appears online today and what to fix first. Takes two minutes.", "../", body, "book", path="book/", kw="free business check", trail=[("Book a free check", "book/")])

def home():
    root = ""
    st = C["story"]
    caps = ""
    for i, s in enumerate(st):
        link = (f'<p><a class="btn btn-quiet-dark" href="{s["link"]}/">See how it works</a></p>' if s.get("link") else "")
        caps += f'<article class="cap" data-i="{i}"><h2>{e(s["h"])}</h2><p>{e(s["p"])}</p>{link}</article>'
    vid = ""
    if has("video/main-street-16x9.mp4"):
        vid = ('data-video-wide="main-street-16x9.mp4" data-video-tall="main-street-9x16.mp4"'
               if has("video/main-street-9x16.mp4") else 'data-video-wide="main-street-16x9.mp4"')
    td = C["td"]
    cards = "".join(f'<li><a href="{s["slug"]}/"><h3>{e(s["nav"])}</h3><p>{e(s["lead"])}</p></a></li>' for s in C["services"])
    projs = "".join(f'<li><strong>{e(n)}</strong>{(" <span>" + e(d) + "</span>") if d else ""}</li>' for n, d in C["projects"])
    body = f'''
<section class="hero" {vid}>
<picture><source media="(max-width:700px)" srcset="img/hero-tall.webp"><img class="hero-img" src="img/hero-wide.webp" width="1600" height="900" alt="" fetchpriority="high"></picture>
<div class="hero-scrim"></div>
<div class="wrap hero-in"><h1>{e(C["tagline"])}</h1>
<p class="lead-on-dark">We build websites, manage SEO and marketing, and set up AI receptionists and apps for Irish shops, trades and constituency offices.</p>
<p class="hero-cta"><a class="btn btn-gold btn-lg" href="book/">{e(C["cta"])}</a><a class="btn btn-ghost btn-lg" href="#street">See the main street</a></p></div>
</section>

<section class="story" id="street" aria-label="The main street">
<div class="stage" data-step="0">
<div class="scene">{scene("home")}</div>
<div class="caps">{caps}</div>
</div>
<noscript><style>.story .scene .warm,.story .scene .sign-lit{{opacity:1}}</style></noscript>
</section>

<section class="band"><div class="wrap"><h2>What we do</h2><ul class="cards">{cards}</ul></div></section>

<section class="band band-navy td-band" id="offices"><div class="wrap two">
<div><h2>For TDs and councillors</h2><p class="big">{e(td["h1"])}</p>
<p class="lead-on-dark">{e(td["lead"])}</p>
<p><a class="btn btn-gold" href="tds-and-councillors/">See how it works for your office</a></p></div>
<ul class="ticks ticks-dark">{"".join(f"<li>{e(i)}</li>" for i in td["items"][:4])}</ul></div></section>

<section class="band"><div class="wrap"><h2>Built and run by Noel</h2>
<p class="lead">These are live projects, not mock-ups. They show the kind of work you would get.</p>
<ul class="proof">{projs}</ul></div></section>
''' + form("")
    return page("Is Your Business AI Ready? Websites, SEO, AI Receptionist",
                "Websites, SEO and marketing, social media management, AI receptionists and apps for Irish shops, trades and constituency offices. Book a free Business Check.",
                "", body, "home", path="", kw="AI ready", extra='<link rel="preload" as="image" href="img/hero-wide.webp" media="(min-width:701px)" fetchpriority="high"><link rel="preload" as="image" href="img/hero-tall.webp" media="(max-width:700px)" fetchpriority="high">',
                bodyclass="home")

# ----------------------------------------------------------------- build
def write(rel, content):
    p = DIST / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")

def main():
    if DIST.exists(): shutil.rmtree(DIST)
    DIST.mkdir()
    for f in ("site.css", "site.js", "favicon.svg"):
        if has(f): shutil.copy(SRC / f, DIST / f)
    for d in ("img", "video"):
        if (SRC / d).exists(): shutil.copytree(SRC / d, DIST / d)
    write("index.html", home())
    for s in C["services"]: write(f'{s["slug"]}/index.html', service_page(s))
    write("tds-and-councillors/index.html", td_page())
    write("towns/index.html", towns_index())
    for t, c in C["towns"]: write(f"towns/{t.lower()}/index.html", town_page(t, c))
    write("guides/index.html", guides_index())
    for g in C["guides"]: write(f'guides/{g["slug"]}/index.html', guide_page(g))
    write("about/index.html", about_page())
    write("book/index.html", book_page())
    # 404, robots, sitemap
    nf = page("Page not found", "That page does not exist. Use the menu to find what you need.", "/", '<section class="hero-s"><div class="wrap"><h1>That page was not found</h1><p class="lead-on-dark">Try the menu above, or go back to the <a href="/">home page</a>.</p></div></section>', path="404.html", kw="")
    write("404.html", nf.replace('content="index,follow,max-image-preview:large"', 'content="noindex"'))
    REG.pop()
    if indexable():
        write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {site_url()}/sitemap.xml\n")
        urls = "".join(f"<url><loc>{abs_url(r['path'])}</loc><lastmod>{C['published']}</lastmod></url>" for r in REG)
        write("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>')
    else:
        write("robots.txt", "User-agent: *\nDisallow: /\n")
        print("NOTE: site_url is empty, so every page is noindex and robots.txt blocks crawlers. Set CONFIG['site_url'] to go live.")
    n = len(list(DIST.rglob("index.html")))
    print(f"built {n} pages -> {DIST}")
    audit()

def audit():
    """SEO checks on the built pages. Prints only problems and a one-line summary."""
    bad = 0
    for r in REG:
        h, p = r["html"], r["path"] or "/"
        main_ = re.sub(r"<[^>]+>", " ", re.search(r"<main.*?</main>", h, re.S).group(0))
        h1s = re.findall(r"<h1[ >]", h)
        probs = []
        if len(r["title"]) > 60: probs.append(f"title {len(r['title'])} chars")
        if not 110 <= len(r["desc"]) <= 160: probs.append(f"description {len(r['desc'])} chars")
        if len(h1s) != 1: probs.append(f"{len(h1s)} h1")
        kw = r["kw"].lower()
        if kw and kw not in ("towns", "guides", "projects"):
            h1t = re.search(r"<h1[^>]*>(.*?)</h1>", h, re.S).group(1).lower()
            if kw not in r["title"].lower(): probs.append("keyword not in title")
            if kw not in h1t and kw not in r["desc"].lower(): probs.append("keyword not in h1 or description")
            if kw not in " ".join(main_.split()[:160]).lower(): probs.append("keyword not in first 160 words")
        if re.search(r"<img(?![^>]*\balt=)", h): probs.append("img without alt")
        for href in re.findall(r'href="([^"#:]+)"', h):
            if href.startswith(("http", "mailto", "tel")): continue
            base = (DIST / r["path"]) if r["path"] else DIST
            tgt = (base / href) if not href.startswith("/") else (DIST / href.lstrip("/"))
            tgt = tgt.resolve()
            if not (tgt.exists() and (tgt.is_file() or (tgt / "index.html").exists())):
                if not href.startswith("/") and "404" not in r["path"]: probs.append(f"broken link {href}")
        if probs: bad += 1; print(f"SEO  {p}: " + "; ".join(probs))
    print(f"SEO audit: {len(REG)} pages checked, {bad} with problems")

if __name__ == "__main__":
    main()
