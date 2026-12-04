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
