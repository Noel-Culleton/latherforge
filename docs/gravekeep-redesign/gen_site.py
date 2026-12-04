import os, shutil, re
from gen import *   # reuses data, card(), form(), page() etc.
NB={"Carlow":["Kildare","Laois","Kilkenny","Wexford","Wicklow"],"Cavan":["Leitrim","Longford","Meath","Monaghan","Westmeath"],
"Clare":["Galway","Limerick","Tipperary"],"Cork":["Kerry","Limerick","Tipperary","Waterford"],"Donegal":["Leitrim"],
"Dublin":["Kildare","Meath","Wicklow"],"Galway":["Clare","Mayo","Offaly","Roscommon","Tipperary"],"Kerry":["Cork","Limerick"],
"Kildare":["Carlow","Dublin","Laois","Meath","Offaly","Wicklow"],"Kilkenny":["Carlow","Laois","Tipperary","Waterford","Wexford"],
"Laois":["Carlow","Kildare","Kilkenny","Offaly","Tipperary"],"Leitrim":["Cavan","Donegal","Longford","Roscommon","Sligo"],
"Limerick":["Clare","Cork","Kerry","Tipperary"],"Longford":["Cavan","Leitrim","Roscommon","Westmeath"],"Louth":["Meath","Monaghan"],
"Mayo":["Galway","Roscommon","Sligo"],"Meath":["Cavan","Dublin","Kildare","Louth","Offaly","Westmeath"],"Monaghan":["Cavan","Louth"],
"Offaly":["Galway","Kildare","Laois","Meath","Roscommon","Tipperary","Westmeath"],"Roscommon":["Galway","Leitrim","Longford","Mayo","Offaly","Sligo","Westmeath"],
"Sligo":["Leitrim","Mayo","Roscommon"],"Tipperary":["Clare","Cork","Galway","Kilkenny","Laois","Limerick","Offaly","Waterford"],
"Waterford":["Cork","Kilkenny","Tipperary","Wexford"],"Westmeath":["Cavan","Longford","Meath","Offaly","Roscommon"],
"Wexford":["Carlow","Kilkenny","Waterford","Wicklow"],"Wicklow":["Carlow","Dublin","Kildare","Wexford"]}
COUNCIL={"Dublin":"Dublin City, Fingal, South Dublin and Dún Laoghaire-Rathdown councils","Limerick":"Limerick City and County Council","Waterford":"Waterford City and County Council","Cork":"Cork County Council and Cork City Council","Galway":"Galway County Council and Galway City Council"}
svc_order=[s[0] for s in services]
out="dist"; shutil.rmtree(out,ignore_errors=True)
def w(path,html):
    os.makedirs(os.path.dirname(os.path.join(out,path)) or out,exist_ok=True)
    open(os.path.join(out,path),'w').write(html.replace('href="style.css"','href="/style.css"'))
def plural(n,a,b): return a if n==1 else b
for c in counties:
    loc=[p for p in P if c in p[2] and "ALL" not in p[2]]; nat=[p for p in P if "ALL" in p[2]]; allp=loc+nat
    n=len(allp); sv=[s for s in svc_order if any(s in p[3] for p in allp)]
    ph=sum(1 for p in allp if p[8])
    who=f"{len(loc)} working in the county and {len(nat)} working nationwide" if loc else f"all working nationwide"
    intro=f"{n} grave and memorial care provider{plural(n,'','s')} cover{plural(n,'s','')} Co. {c} — {who}. Contact them directly: we don’t take bookings and we don’t take a cut."
    council=COUNCIL.get(c,f"{c} County Council")
    locsec=(f'<div class="plist">{"".join(card(p) for p in loc)}</div>' if loc else
      f'<div class="plist"><div class="slot show"><span class="eyebrow">Founding slot</span><h3>No provider based in Co. {c} listed yet</h3><p>If you work in Co. {c} cemeteries, this slot is free.</p><a class="btn btn-a" href="/#addbusiness">List your business — free</a></div></div>')
    locblock=f'<span class="eyebrow">Covering Co. {c}</span><h2>Providers who work in Co. {c}</h2>{locsec}'
    natblock=f'<span class="eyebrow" style="margin-top:70px">Nationwide</span><h2 style="font-size:clamp(1.8rem,3.4vw,2.6rem)">Nationwide providers who also cover Co. {c}</h2><div class="plist">{"".join(card(p) for p in nat)}</div>'
    body=f'''<section class="phero"><div class="wrap"><div class="crumbs"><a href="/">Home</a> › <a href="/grave-care/">Grave care by county</a> › Co. {c}</div><span class="tag">Co. {c}</span><h1>Grave Cleaning &amp; Headstone Care in Co. {c}</h1><p>{intro}</p></div></section>
<section id="quote" class="stone"><div class="wrap" style="max-width:980px"><span class="eyebrow">Free · no obligation</span><h2>Get free quotes from grave care providers in Co. {c}</h2><p class="lead">Tell us what the grave needs. We pass it to providers who cover Co. {c}, and they contact you directly. It takes a minute.</p>{form(c).replace("cover "+c+".","cover Co. "+c+".")}</div></section>
<section><div class="wrap">{locblock}{natblock}</div></section>
<section class="stone"><div class="wrap" style="max-width:980px"><h2 style="font-size:clamp(1.8rem,3.4vw,2.6rem)">Services available in Co. {c}</h2><p class="lead">Between them, the providers above offer: {", ".join(s.lower().replace("&","&amp;") for s in sv)}. {ph} of them send{plural(ph,'s','')} before-and-after photographs.</p><h2 style="font-size:clamp(1.8rem,3.4vw,2.6rem);margin-top:56px">What grave care costs</h2>{costs}</div></section>
<section class="dark abroad"><div class="wrap" style="max-width:980px"><span class="eyebrow">Families abroad</span><h2>Arranging care for a grave in Co. {c} from abroad</h2><p class="lead">If you’re in London, Boston, Sydney or Perth and can’t get home, ask for photographs after every visit, contact providers by email or WhatsApp, and agree a written price for a named cemetery before paying anything.</p><p><a class="btn btn-a" href="/grave-care-from-abroad">Read the guide for families abroad</a></p></div></section>
<section><div class="wrap" style="max-width:980px"><span class="eyebrow">Questions</span><h2>Grave care in Co. {c}: common questions</h2><div style="margin-top:24px">{faq_items([(f"How much does grave cleaning cost in Co. {c}?",f"A one-off grave clean in Ireland typically costs about 45 to 110 euro, headstone cleaning about 150 to 350 euro, and full headstone restoration from about 600 euro upwards. Prices in Co. {c} vary by provider, stone type and condition, so get a written quote."),(f"Who maintains graves in Co. {c} cemeteries?",f"Generally the registered owner of the plot is responsible for the grave and headstone. {council} and parish or cemetery committees usually look after the grounds, paths and boundaries rather than individual plots. Check the rules with the cemetery before arranging work."),(f"Can I arrange grave care in Co. {c} from abroad?",f"Yes. Several providers that cover Co. {c} work with families overseas. Ask for before-and-after photographs, agree the price in writing, and contact them by email or WhatsApp if ringing Ireland is difficult.")])}</div>
<h2 class="sub2">Neighbouring counties</h2><div class="chipnav">{"".join(f'<a href="/grave-care/{x.lower()}">Co. {x}</a>' for x in NB[c])}<a href="/grave-care/">All 26 counties</a></div>
<p style="margin-top:40px">Do you clean, restore or tend graves in Co. {c}? <a href="/#addbusiness"><strong>List your business free</strong></a>.</p></div></section>'''
    w(f"grave-care/{c.lower()}/index.html",page(f"Grave Cleaning &amp; Headstone Care in Co. {c} — GraveKeep.ie",body))
w("grave-care-from-abroad/index.html",open("abroad.html").read())
w("index.html",open("index.html").read())
shutil.copy("style.css",out+"/style.css")
print(len([f for r,_,fs in os.walk(out) for f in fs]),"files")

# ---- counties hub: /grave-care/ ----
tiles2="".join(f'<a class="tile" href="/grave-care/{slug(c)}"><span>{c}</span><b>{cnt[c]}</b></a>' for c in counties)
hub=f'''<section class="phero"><div class="wrap"><div class="crumbs"><a href="/">Home</a> › Grave care by county</div><span class="tag">All 26 counties</span><h1>Grave and memorial care in Ireland, by county</h1><p>Choose the county the grave is in. Each page lists the providers who actually cover that county, including nationwide providers.</p></div></section>
<section><div class="wrap"><div class="tiles">{tiles2}</div><p class="lead" style="margin-top:44px">Living abroad? <a href="/grave-care-from-abroad"><strong>Read how to arrange grave care from outside Ireland</strong></a>.</p></div></section>
<section id="quote" class="stone"><div class="wrap" style="max-width:980px"><span class="eyebrow">Free · no obligation</span><h2>Get free quotes from grave care providers in your county</h2><p class="lead">Tell us what the grave needs. We pass it to providers who cover your county, and they contact you directly. It takes a minute.</p>{form()}</div></section>'''
w("grave-care/index.html",page("Grave and memorial care in Ireland, by county — GraveKeep.ie",hub))
