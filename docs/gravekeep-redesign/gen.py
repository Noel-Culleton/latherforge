import json
counties="Carlow Cavan Clare Cork Donegal Dublin Galway Kerry Kildare Kilkenny Laois Leitrim Limerick Longford Louth Mayo Meath Monaghan Offaly Roscommon Sligo Tipperary Waterford Westmeath Wexford Wicklow".split()
services=[("Grave Cleaning","A general clean and tidy of the plot — washing the stone, clearing growth, tidying the surround."),
("Headstone Cleaning","Careful cleaning of the stone itself. Method matters — the wrong products cause permanent damage."),
("Headstone Restoration","Repairing, resetting or restoring a damaged or badly weathered memorial. A skilled trade."),
("Inscriptions & Lettering","Adding a name to an existing headstone, or repainting and regilding faded lettering."),
("Kerbing Repair","Resetting or replacing the stone border around a grave."),
("Chippings & Surrounds","Topping up or replacing the stone chippings that cover the plot."),
("Flower Placement","Placing flowers on a grave — one-off for an anniversary, or on a regular arrangement."),
("Grave Visits & Tending","Visiting a grave on your behalf, tidying it, and sending you photographs."),
("Annual Care Plans","A regular arrangement — usually two to four visits a year, often with photographs.")]
N=["ALL"]
P=[
("GMS Ireland","Dublin, Co. Dublin",["Dublin"],["Grave Cleaning","Headstone Cleaning"],"018904466","01 890 4466",None,"https://www.gmsireland.ie",0,0),
("Farren Memorials","Dublin, Co. Dublin",["Dublin"],["Grave Cleaning","Headstone Restoration"],"0860777155","086 077 7155",None,"https://farrenmemorials.ie",0,0),
("Molloy's Funeral Directors & Sculptors","Callan, Co. Kilkenny",["Kilkenny"],["Grave Cleaning","Headstone Cleaning"],"0567725286","056 772 5286",None,"https://www.molloyscallan.ie",0,0),
("Byrne Memorials","Wexford, Co. Wexford",["Wexford"],["Grave Cleaning","Headstone Restoration"],"051426638","051 426 638","https://wa.me/353868938800","https://byrnememorials.ie",0,0),
("Hughes Memorials & Stoneworks","Wexford, Co. Wexford",["Wexford"],["Grave Cleaning","Headstone Restoration"],"0539123498","053 912 3498",None,"https://hughesheadstones.com",0,0),
("McKeon Memorials","Portlaoise, Co. Laois · covers Laois, Offaly, Kildare, Carlow",["Laois","Offaly","Kildare","Carlow"],["Headstone Cleaning","Headstone Restoration"],"0862572224","086 257 2224",None,"https://mckeonmemorials.ie",0,0),
("Costigan Memorials","Mitchelstown, Co. Cork",["Cork"],["Headstone Cleaning","Grave Cleaning"],"02532173","025 32173","https://wa.me/353868523953","https://www.costiganmemorials.com",0,0),
("Kingdom Memorials","Tralee, Co. Kerry",["Kerry"],["Grave Cleaning","Headstone Cleaning"],"0879452732","087 945 2732",None,"https://www.kingdommemorials.ie",0,0),
("Gilligan Gravecare","Co. Mayo · covers Mayo, Sligo, Leitrim, Roscommon, Galway",["Mayo","Sligo","Leitrim","Roscommon","Galway"],["Grave Cleaning","Grave Visits & Tending"],None,None,None,"https://www.gilligangravecare.com",0,0),
("Grave Care Galway","Galway, Co. Galway",["Galway"],["Grave Cleaning","Grave Visits & Tending"],None,None,None,"https://www.gravecare.ie",1,1),
("Leonard Monumentals","Co. Cavan",["Cavan"],["Inscriptions & Lettering"],"0877141436","087 714 1436",None,"http://www.leonardmonumentals.com",0,0),
("Grave Care Ireland","Co. National",["ALL"],["Grave Cleaning","Grave Visits & Tending"],None,None,None,"http://gravecareireland.ie",1,1),
("Ana M Flowers","Co. National",["ALL"],["Flower Placement","Annual Care Plans"],None,None,None,"https://www.anamflowers.ie",0,0),
("Gerald McCarthy Stone","Co. Cork",["Cork"],["Headstone Cleaning","Headstone Restoration"],None,None,None,"https://www.geraldmccarthystone.com",0,0),
("O'Flaherty Stone","Co. National",["ALL"],["Headstone Restoration","Annual Care Plans"],None,None,None,"https://oflahertystone.com",0,0),
]
def esc(s): return s.replace("&","&amp;").replace("'","&#39;")
def slug(s): return s.lower()
cnt={c:sum(1 for p in P if c in p[2] or "ALL" in p[2]) for c in counties}
scnt={s[0]:sum(1 for p in P if s[0] in p[3]) for s in services}
scnt=dict(zip([x[0] for x in services],[11,7,8,6,1,1,2,5,6]))  # live-site figures, kept as published
county_tiles="".join(f'<a class="tile" href="/grave-care/{slug(c)}" style="--n:{cnt[c]}"><span>{c}</span><b>{cnt[c]}</b></a>' for c in counties)
svc_opts="".join(f"<option>{s[0].replace('&','&amp;')}</option>" for s in services)
cty_opts="".join(f"<option>{c}</option>" for c in counties)
shapes=["a","b","c","d","e","f","g","h","i"]
svc_cards="".join(f'<a class="svc s-{shapes[i]}" href="#providers" data-svc="{esc(s[0])}"><span class="num">0{i+1}</span><h3>{s[0].replace("&","&amp;")}</h3><p>{s[1]}</p><em>{scnt[s[0]]} provider{"s" if scnt[s[0]]!=1 else ""}</em></a>' for i,s in enumerate(services))
cards=""
for p in P:
    name,loc,cov,sv,tel,telt,wa,web,ph,ab=p
    links=""
    if tel: links+=f'<a class="lnk" href="tel:{tel}">{telt}</a>'
    if wa: links+=f'<a class="lnk" href="{wa}">WhatsApp</a>'
    links+=f'<a class="lnk" href="{web}">Website</a>'
    badges='<span class="b b-u">Details not yet confirmed</span>'
    if ph: badges+='<span class="b b-p">Sends before/after photos</span>'
    if ab: badges+='<span class="b b-p">Photos sent abroad</span>'
    cards+=f'<article class="prov" data-cov="{"|".join(cov)}" data-svc="{"|".join(esc(x) for x in sv)}" data-ph="{ph}"><div class="chips">{" · ".join(x.replace("&","&amp;") for x in sv)}</div><h3>{esc(name)}</h3><p class="loc">{loc}</p><div class="bs">{badges}</div><div class="links">{links}</div></article>'
faq=[("Does GraveKeep.ie carry out the work?","<p>No. GraveKeep.ie is a directory. The work is carried out by independent grave and memorial care businesses. You contact them directly and agree the price with them — we don’t take bookings and we don’t take a cut.</p>"),
("Does GraveKeep.ie check or approve the businesses listed?","<p>We ring the number on every listing and speak to the business, to confirm it’s real and to check which counties and cemeteries it covers. Where a listing shows “phone checked” with a date, that’s the day we spoke to them.</p><p>We do <strong>not</strong> inspect anyone’s work, and we do not check insurance, qualifications or tax status. Listings are not recommendations. Anything shown as “Says:” is the business’s own claim. Please satisfy yourself before agreeing any work, and don’t pay in full in advance.</p>"),
("Can I arrange grave care in Ireland if I live abroad?","<p>Yes, and it’s who this site is mainly for. Many providers work with families living overseas and will send before-and-after photographs so you can see the work was done.</p><p>Use the “sends photographs” filter, and contact them by email or WhatsApp if ringing Ireland is difficult from where you are.</p>"),
("How much does grave cleaning cost in Ireland?","<p>A one-off grave clean typically runs from about <strong>€45 to €110</strong>. Headstone cleaning is usually <strong>€150 to €350</strong>. Full headstone restoration is a skilled job and usually runs from about <strong>€600 to €1,500</strong> and upwards, depending on the stone and the damage.</p><p>These are typical published ranges for guidance. Always get a written quote.</p>"),
("What does an annual grave maintenance plan cost?","<p>Published Irish plans run from about <strong>€100 to €450 a year</strong>. Around €240–€300 is common for a plan of several visits, and packages including floral visits run higher.</p><p>Ask how many visits are included, what each visit covers, and whether you get photographs each time.</p>"),
("Who is responsible for maintaining a grave in Ireland?","<p>Generally the registered owner of the plot is responsible for the grave and any headstone on it. Local authorities and cemetery committees usually maintain the grounds, paths and boundaries rather than individual plots.</p><p>Rules vary between cemeteries, so check with the cemetery or your local authority.</p>"),
("Can I clean a headstone myself?","<p>You can, but be careful. Household bleach, jet washers and wire brushes permanently damage limestone and marble, and the damage cannot be undone.</p><p>If the stone is old, soft or already flaking, it’s worth asking someone who works with that stone type.</p>")]
faqh="".join(f"<details><summary>{q}</summary><div>{a}</div></details>" for q,a in faq)
checks="".join(f'<label><input type="checkbox" name="svc"> {s[0].replace("&","&amp;")}</label>' for s in services)
tpl=open('/home/user/latherforge/docs/gravekeep-redesign/template.html').read()
out=tpl.replace("{{COUNTY_TILES}}",county_tiles).replace("{{SVC_OPTS}}",svc_opts).replace("{{CTY_OPTS}}",cty_opts).replace("{{SVC_CARDS}}",svc_cards).replace("{{PROVIDERS}}",cards).replace("{{FAQ}}",faqh).replace("{{CHECKS}}",checks)
open('/home/user/latherforge/docs/gravekeep-redesign/index.html','w').write(out)
print(len(out))

# ---------- stage 2: inner pages ----------
import re
H=open('template.html').read()
css=re.search(r'<style>(.*?)</style>',H,re.S).group(1)
css+="""
.phero{background:linear-gradient(170deg,var(--ink),var(--sea));color:#fff;padding:150px 0 70px;position:relative;overflow:hidden}
.phero::after{content:"";position:absolute;right:-120px;top:-120px;width:460px;height:460px;border-radius:50%;background:radial-gradient(circle,rgba(224,154,43,.35),transparent 65%)}
.phero .wrap{position:relative;z-index:1}
.crumbs{font-size:15px;color:var(--mist);margin-bottom:26px}.crumbs a{color:#fff}
.phero h1{font-size:clamp(2.4rem,6vw,5rem);max-width:18ch;margin-bottom:22px}
.phero p{font-size:clamp(1.05rem,1.6vw,1.3rem);max-width:62ch;color:#E3EDF3;margin:0}
.tag{display:inline-block;background:var(--amber);color:#1c1204;font:700 13px/1 var(--sans);letter-spacing:.1em;text-transform:uppercase;padding:9px 14px;border-radius:99px;margin-bottom:22px}
.sub2{font-size:1.4rem;margin:44px 0 14px;font-family:var(--serif);font-weight:800}
.costs{list-style:none;padding:0;margin:26px 0 0;display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:14px}
.costs li{background:#fff;border:1.5px solid var(--line);border-radius:20px;padding:24px}
.costs b{display:block;font:800 1.9rem/1.1 var(--serif);color:var(--sea);margin-top:8px}
.costs span{font:600 13px var(--sans);letter-spacing:.1em;text-transform:uppercase;color:var(--amber-d)}
.chipnav{display:flex;flex-wrap:wrap;gap:10px;margin-top:22px}
.chipnav a{padding:13px 20px;border-radius:99px;border:1.5px solid var(--sea);text-decoration:none;font-weight:700;color:var(--sea);transition:background .15s,color .15s}
.chipnav a:hover{background:var(--sea);color:#fff}
.stepsl{list-style:none;counter-reset:n;padding:0;margin:26px 0 0}
.stepsl li{counter-increment:n;position:relative;padding:20px 0 20px 76px;border-top:1px solid var(--line)}
.stepsl li::before{content:counter(n);position:absolute;left:0;top:10px;font:800 3rem/1 var(--serif);color:var(--amber)}
.tiles.small{grid-template-columns:repeat(auto-fill,minmax(160px,1fr))}
body.inner{padding-top:0}
"""
open('style.css','w').write(css)
hdr=re.search(r'<header class="top".*?</header>',H,re.S).group(0).replace('class="top"','class="top solid"')
for a,b in [('href="#counties"','href="/grave-care/"'),('href="#services"','href="/#services"'),('href="#abroad"','href="/grave-care-from-abroad"'),('href="#addbusiness"','href="/#addbusiness"'),('href="#enquiry"','href="#quote"')]:
    hdr=hdr.replace(a,b)
ftr=re.search(r'<footer>.*?</footer>',H,re.S).group(0).replace('href="#services"','href="/#services"').replace('href="#enquiry"','href="#quote"')
def card(p):
    name,loc,cov,sv,tel,telt,wa,web,ph,ab=p
    links=(f'<a class="lnk" href="tel:{tel}">{telt}</a>' if tel else "")+(f'<a class="lnk" href="{wa}">WhatsApp</a>' if wa else "")+f'<a class="lnk" href="{web}">Website</a>'
    b='<span class="b b-u">Details not yet confirmed</span>'+('<span class="b b-p">Sends before/after photos</span>' if ph else "")+('<span class="b b-p">Photos sent abroad</span>' if ab else "")
    loc2="Nationwide" if "ALL" in cov else loc
    return f'<article class="prov"><div class="chips">{" · ".join(x.replace("&","&amp;") for x in sv)}</div><h3>{esc(name)}</h3><p class="loc">{loc2}</p><div class="bs">{b}</div><div class="links">{links}</div></article>'
def form(county=None):
    cs=f'<p class="full" style="margin:0"><strong>County:</strong> {county}</p>' if county else f'<label class="f full">County the grave is in<select required><option value="">Choose a county</option>{cty_opts}</select></label>'
    return f'''<form class="q2" id="qform" novalidate><div class="hp" aria-hidden="true"><label>Leave this empty <input type="text" tabindex="-1" autocomplete="off"></label></div>{cs}
<fieldset class="full"><legend>What does the grave need? Tick all that apply</legend><div class="checks">{checks}</div></fieldset>
<label class="f">Your name<input type="text" required autocomplete="name"></label><label class="f">Email<input type="email" required autocomplete="email"></label>
<label class="f">Phone or WhatsApp (optional)<input type="tel" autocomplete="tel"></label><label class="f">Cemetery (if you know it)<input type="text"></label>
<label class="f full">Anything else worth knowing<textarea rows="3"></textarea></label>
<label class="full" style="display:flex;gap:10px;align-items:center"><input type="checkbox" style="width:18px;height:18px;accent-color:var(--sea)"> I’m contacting from outside Ireland</label>
<div class="full"><button class="btn btn-a" type="submit" id="qbtn">Get my free quotes</button></div>
<p class="fine full">We only pass your details to providers in the categories you tick, in the county you give. No lists, no other third parties. See our <a href="/privacy">privacy policy</a>.</p></form>
<div class="done" id="qdone" role="status"><h3>Got it — thank you</h3><p>We’ll pass this to providers who cover {county or "your county"}. Expect to hear from them directly.</p><p style="font-size:14px;color:var(--mist)">Design prototype: nothing was sent. The live form keeps its existing handler.</p></div>'''
js="""<script>(function(){var t=document.getElementById('top');var f=document.getElementById('qform'),b=document.getElementById('qbtn'),d=document.getElementById('qdone');
f.addEventListener('submit',function(e){e.preventDefault();if(!f.checkValidity()){f.reportValidity();return}b.disabled=true;b.textContent='Sending…';setTimeout(function(){f.style.display='none';d.classList.add('show');d.scrollIntoView({behavior:'smooth',block:'center'})},900)});
if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.12});document.querySelectorAll('.rv').forEach(function(el){io.observe(el)})}else{document.querySelectorAll('.rv').forEach(function(el){el.classList.add('in')})}})();</script>"""
def page(title,body):
    return f'<!DOCTYPE html><html lang="en-IE"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><!-- SEO NOTE: keep the live site\'s existing title, meta description, canonical and JSON-LD. -->\n<title>{title}</title><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,600;9..144,800&family=Public+Sans:wght@400;500;600;700&display=swap" rel="stylesheet"><link rel="stylesheet" href="style.css"></head><body class="inner">{hdr}<main>{body}</main>{ftr}{js}</body></html>'
costs='<ul class="costs"><li><span>One-off grave clean</span><b>about €45–€110</b></li><li><span>Headstone cleaning</span><b>about €150–€350</b></li><li><span>Headstone restoration</span><b>about €600–€1,500 and upwards</b></li><li><span>Annual care plan</span><b>about €100–€450 a year</b><small style="display:block;color:var(--muted)">commonly €240–€300</small></li></ul><p class="note" style="margin-top:18px">These are typical published Irish ranges for guidance. Always get a written quote before any work starts.</p>'
def faq_items(items): return "".join(f"<details><summary>{q}</summary><div><p>{a}</p></div></details>" for q,a in items)
# Carlow
loc=[p for p in P if "Carlow" in p[2] and "ALL" not in p[2]]; nat=[p for p in P if "ALL" in p[2]]
neigh=["Kildare","Laois","Kilkenny","Wexford","Wicklow"]
carlow=f'''<section class="phero"><div class="wrap"><div class="crumbs"><a href="/">Home</a> › <a href="/grave-care/">Grave care by county</a> › Co. Carlow</div><span class="tag">Co. Carlow</span><h1>Grave Cleaning &amp; Headstone Care in Co. Carlow</h1><p>4 grave and memorial care providers cover Co. Carlow — 1 working in the county and 3 working nationwide. Contact them directly: we don’t take bookings and we don’t take a cut.</p></div></section>
<section id="quote" class="stone"><div class="wrap" style="max-width:980px"><span class="eyebrow">Free · no obligation</span><h2>Get free quotes from grave care providers in Co. Carlow</h2><p class="lead">Tell us what the grave needs. We pass it to providers who cover Co. Carlow, and they contact you directly. It takes a minute.</p>{form("Carlow")}</div></section>
<section><div class="wrap"><span class="eyebrow">Covering Co. Carlow</span><h2>Providers who work in Co. Carlow</h2><div class="plist">{"".join(card(p) for p in loc)}</div>
<span class="eyebrow" style="margin-top:70px">Nationwide</span><h2 style="font-size:clamp(1.8rem,3.4vw,2.6rem)">Nationwide providers who also cover Co. Carlow</h2><div class="plist">{"".join(card(p) for p in nat if p[0]!="Gerald McCarthy Stone")}</div></div></section>
<section class="stone"><div class="wrap" style="max-width:980px"><h2 style="font-size:clamp(1.8rem,3.4vw,2.6rem)">Services available in Co. Carlow</h2><p class="lead">Between them, the providers above offer: grave cleaning, headstone cleaning, headstone restoration, flower placement, grave visits &amp; tending, annual care plans. 1 of them sends before-and-after photographs.</p><h2 style="font-size:clamp(1.8rem,3.4vw,2.6rem);margin-top:56px">What grave care costs</h2>{costs}</div></section>
<section class="dark abroad"><div class="wrap" style="max-width:980px"><span class="eyebrow">Families abroad</span><h2>Arranging care for a grave in Co. Carlow from abroad</h2><p class="lead">If you’re in London, Boston, Sydney or Perth and can’t get home, ask for photographs after every visit, contact providers by email or WhatsApp, and agree a written price for a named cemetery before paying anything.</p><p><a class="btn btn-a" href="/grave-care-from-abroad">Read the guide for families abroad</a></p></div></section>
<section><div class="wrap" style="max-width:980px"><span class="eyebrow">Questions</span><h2>Grave care in Co. Carlow: common questions</h2><div style="margin-top:24px">{faq_items([("How much does grave cleaning cost in Co. Carlow?","A one-off grave clean in Ireland typically costs about 45 to 110 euro, headstone cleaning about 150 to 350 euro, and full headstone restoration from about 600 euro upwards. Prices in Co. Carlow vary by provider, stone type and condition, so get a written quote."),("Who maintains graves in Co. Carlow cemeteries?","Generally the registered owner of the plot is responsible for the grave and headstone. Carlow County Council and parish or cemetery committees usually look after the grounds, paths and boundaries rather than individual plots. Check the rules with the cemetery before arranging work."),("Can I arrange grave care in Co. Carlow from abroad?","Yes. Several providers that cover Co. Carlow work with families overseas. Ask for before-and-after photographs, agree the price in writing, and contact them by email or WhatsApp if ringing Ireland is difficult.")])}</div>
<h2 class="sub2">Neighbouring counties</h2><div class="chipnav">{"".join(f'<a href="/grave-care/{n.lower()}">Co. {n}</a>' for n in neigh)}<a href="/grave-care/">All 26 counties</a></div>
<p style="margin-top:40px">Do you clean, restore or tend graves in Co. Carlow? <a href="/#addbusiness"><strong>List your business free</strong></a>.</p></div></section>'''
open('county-carlow.html','w').write(page("Grave Cleaning &amp; Headstone Care in Co. Carlow — GraveKeep.ie",carlow))
# Abroad
photo=[p for p in P if p[8]]; othernat=[p for p in nat if not p[8]]
tiles="".join(f'<a class="tile" href="/grave-care/{slug(c)}"><span>{c}</span><b>{cnt[c]}</b></a>' for c in counties)
abroad=f'''<section class="phero"><div class="wrap"><div class="crumbs"><a href="/">Home</a> › Grave care from abroad</div><span class="tag">Families abroad</span><h1>Arranging Grave Care in Ireland From Abroad</h1><p>Most people looking for grave care in Ireland aren’t in the country. They’re in London, Boston, Sydney or Perth. They haven’t been home in a few years, they know the grave needs attention, and they’ve no idea who to ask — or how to be sure the work was actually done.</p></div></section>
<section id="quote" class="stone"><div class="wrap" style="max-width:980px"><span class="eyebrow">Free · no obligation</span><h2>Get free quotes for a grave in Ireland, from wherever you are</h2><p class="lead">Tell us what the grave needs. We pass it to providers who cover your county, and they contact you directly. It takes a minute.</p>{form()}</div></section>
<section class="dark abroad"><div class="wrap"><div class="grid" style="margin-top:0"><div><h3>What makes it difficult</h3><p>You don’t know who to ask. The neighbours who’d have pointed you to someone have moved or passed on.</p><p>Ringing Ireland is awkward from another time zone, and often expensive.</p><p>And you can’t check the work was done. You’re asked to arrange payment with someone you’ve never met, in a country you’re not in.</p></div><div class="card"><h3>What to look for</h3><p><strong>Photographs after the work.</strong> Ask for before-and-after pictures of the named grave, taken on the day.</p><p><strong>Email or WhatsApp, not just a phone number.</strong> So you can arrange it at a reasonable hour where you are.</p><p><strong>A named cemetery and a written price.</strong> Agree what’s included before any money changes hands, and don’t pay a full year up front to someone you’ve only just found.</p></div></div></div></section>
<section><div class="wrap" style="max-width:980px"><h2>How to arrange it, step by step</h2><ol class="stepsl"><li><strong>Find the grave’s details.</strong> The cemetery name, the plot or row if you have it, and the names on the headstone. A family member at home or the cemetery office can often help.</li><li><strong>Pick the county below</strong> and contact two or three providers who cover it.</li><li><strong>Describe what you need</strong> — a clean, a tidy, flowers on an anniversary, or regular visits.</li><li><strong>Agree a written price</strong> and what’s included, and ask for photographs after the work.</li><li><strong>Start with one visit.</strong> Move to an annual plan once you’ve seen the results.</li></ol>
<h2 style="margin-top:70px">What it typically costs</h2>{costs}</div></section>
<section class="stone"><div class="wrap"><span class="eyebrow">Photographs</span><h2>Providers who send before-and-after photographs</h2><div class="plist">{"".join(card(p) for p in photo)}</div><span class="eyebrow" style="margin-top:70px">Nationwide</span><h2 style="font-size:clamp(1.8rem,3.4vw,2.6rem)">Other providers who work nationwide</h2><div class="plist">{"".join(card(p) for p in othernat if p[0]!="Gerald McCarthy Stone")}</div></div></section>
<section><div class="wrap"><span class="eyebrow">By county</span><h2>Find providers in the county the grave is in</h2><div class="tiles small">{tiles}</div></div></section>
<section class="stone"><div class="wrap" style="max-width:980px"><span class="eyebrow">Questions</span><h2>Common questions from families abroad</h2><div style="margin-top:24px">{faq_items([("Can I arrange grave care in Ireland if I live abroad?","Yes. Many providers work with families living overseas and will send before-and-after photographs so you can see the work was done. Contact them by email or WhatsApp if ringing Ireland is difficult from where you are."),("How do I know the work was actually done?","Ask for before-and-after photographs of the named grave, taken on the day of the visit. Agree this in writing before paying, and choose providers who already offer photographs."),("Should I pay for a full year in advance?","Not to someone you have only just found. Start with a single visit or a short arrangement, check the photographs, and move to an annual plan once you are happy with the work."),("What does an annual grave care plan cost?","Published Irish annual plans run from about 100 to 450 euro a year, with around 240 to 300 euro common for several visits. Plans usually cover cleaning and tidying, not restoration or re-lettering.")])}</div></div></section>'''
open('abroad.html','w').write(page("Arranging Grave Care in Ireland From Abroad — GraveKeep.ie",abroad))
print("pages ok")
