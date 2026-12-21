"""Build README images for print-recorder: HTML sources here, PNGs one level up.
Usage: python3 build.py   (needs Node with Playwright + Chromium)"""
import pathlib, html
HERE = pathlib.Path(__file__).parent
OUT = HERE.parent
THEMES = {
 "light": dict(page="#FAF8F7", card="#FFFFFF", ink="#2C2C2B", muted="#6B6560", border="#E7E2DF", accent="#3B4F8F", soft="#F1F3FA", sunken="#F3F0EE", shadow="0 1px 2px rgba(44,44,43,.05), 0 3px 10px rgba(44,44,43,.05)", icon="berry-icon-light.svg", pillbg="#F3F0EE", pillfg="#4E4945", okbg="#E9F3ED", ok="#2E7D4F", warnbg="#F8EFDD", warn="#9A6B14"),
 "dark":  dict(page="#201F1E", card="#2C2C2B", ink="#F3F0EE", muted="#AFA8A3", border="#3A3634", accent="#93A7DE", soft="#272D42", sunken="#262524", shadow="none", icon="berry-icon-dark.svg", pillbg="#3A3634", pillfg="#E7E2DF", okbg="#24412F", ok="#A8DDBB", warnbg="#4A3B1E", warn="#F0CB7E"),
}
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,700&family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,700&display=block" rel="stylesheet">'
def base(t, w, h, body):
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8">{FONTS}<style>
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:{w}px;height:{h}px;background:{t['page']};color:{t['ink']};font-family:'DM Sans',sans-serif;font-variant-numeric:tabular-nums lining-nums}}
.wrap{{position:relative;width:{w}px;height:{h}px;padding:48px;display:flex;flex-direction:column}}
h1,h2,.display{{font-family:'Bricolage Grotesque',sans-serif;font-weight:700;letter-spacing:-.02em}}
.card{{background:{t['card']};border:1px solid {t['border']};border-radius:16px;box-shadow:{t['shadow']}}}
.label{{font-size:16px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:{t['muted']}}}
.muted{{color:{t['muted']}}}
.hl{{background:{t['soft']};border-radius:4px;padding:1px 2px;margin:0 -2px;box-decoration-break:clone}}
.pill{{display:inline-block;border-radius:999px;padding:2px 12px;font-size:15px;font-weight:500;background:{t['soft']};color:{t['accent']};border:1px solid {t['accent']}33;white-space:nowrap}}
.mark{{position:absolute;color:{t['accent']};overflow:visible;pointer-events:none}}
.mark path{{fill:none;stroke:currentColor;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round}}
.foot{{margin-top:auto;display:flex;justify-content:space-between;align-items:center;font-size:17px;color:{t['muted']}}}
.foot .me{{display:flex;align-items:center;gap:8px;font-family:'Bricolage Grotesque',sans-serif;font-weight:700;font-size:17px;color:{t['ink']};letter-spacing:-.01em}}
.foot img{{width:20px;height:20px}}
</style></head><body><div class="wrap">{body}
<div class="foot"><span>Sample data. Fictional shop.</span><span class="me"><img src="{t['icon']}" alt="">Michael Berry</span></div>
</div></body></html>"""
def circ(n, x, y, t):
    # hand-drawn circled number: open loop that overlaps itself
    return f'''<div style="position:absolute;left:{x}px;top:{y}px;width:38px;height:38px;display:flex;align-items:center;justify-content:center;font-family:'Bricolage Grotesque';font-weight:700;font-size:19px;color:{t['accent']}">{n}
<svg class="mark" style="left:-3px;top:-3px" width="44" height="44" viewBox="0 0 44 44"><path d="M 25 4.5 C 13 3.2, 4.2 10.5, 4.8 22.5 C 5.4 33.5, 14 40, 23.5 39.4 C 33.5 38.8, 40 31.5, 39.5 21 C 39 11, 31.5 4.8, 20.5 6.2"/></svg></div>'''
EMAIL = ["Hi! Could we get 60 table tents for the patio and another 40 for the bar? Same as last time. Need them Monday if possible.", "Thanks so much,", "Dana", "Saltwater Grill"]

def hero(t):
    em = f'<p>{html.escape(EMAIL[0])}</p><p style="margin-top:8px">{"<br>".join(html.escape(l) for l in EMAIL[1:])}</p>'
    cols = ["ID","Job","Client","Quantity","Cost per","Promised"]
    vals = ["713","Table Tents","Saltwater Grill","100","$0.35","2026-10-26 4:00 PM"]
    th = "".join(f'<th>{c}</th>' for c in cols)
    UL = '<svg class="mark" style="left:-6px;bottom:-9px;width:calc(100% + 12px);height:10px" viewBox="0 0 100 10" preserveAspectRatio="none"><path vector-effect="non-scaling-stroke" d="M2 6 C 30 3.5, 62 7.5, 98 4.5"/></svg>'
    td = "".join(f'<td>{"<span style=position:relative;display:inline-block>"+v+UL+"</span>" if c=="Quantity" else v}</td>' for c,v in zip(cols,vals))
    body = f'''<style>
.grid{{display:flex;gap:40px;flex:1}}
.left{{width:38%;flex:none;display:flex;flex-direction:column;justify-content:center}}
.left h1{{font-size:44px;line-height:1.06}}
.left p{{font-size:20px;line-height:1.5;margin-top:20px}}
.right{{flex:1;min-width:0;display:flex;flex-direction:column;justify-content:center;gap:0;position:relative}}
.c{{padding:20px 24px}}
.c .body{{font-size:18px;line-height:1.45;margin-top:10px}}
table{{border-collapse:collapse;margin-top:12px;width:100%;font-size:19px}}
th{{text-align:left;font-weight:500;color:{t['muted']};font-size:16px;padding:0 12px 6px 0;white-space:nowrap}}
td{{padding:6px 12px 0 0;white-space:nowrap;font-weight:500}}
#q{{position:relative}}
</style>
<div class="grid"><div class="left"><h1>One order in.<br>One checked row out.</h1>
<p class="muted">Records print orders in a Google Sheet job tracker. Asks only when a value is missing.</p></div>
<div class="right">
<div class="card c"><div class="label">Pasted email</div><div class="body">{em}</div></div>
<div style="position:relative;height:64px"><svg class="mark" style="left:calc(50% - 30px);top:4px" width="60" height="56" viewBox="0 0 60 56"><path d="M 26 4 C 33 15, 34 28, 30 44"/><path d="M 19 35 C 23 39, 27 43, 30 47 C 33 42, 36 38, 41 34"/></svg></div>
<div class="card c"><div class="label">Job Log, row 713</div><table><tr>{th}</tr><tr>{td}</tr></table></div>
</div></div>'''
    return base(t,1280,640,body)

def flow(t):
    q = '''Before I log Table Tents for Saltwater Grill (100, due Monday 2026-10-26 4:00 PM), I need the size and paper:'''
    e = html.escape(EMAIL[0])
    for k in ["60","another 40","Same as last time","Monday"]:
        e = e.replace(k, f'<span class="hl">{k}</span>',1)
    email = f'<p>{e}</p><p style="margin-top:8px">Thanks so much,<br>Dana<br>Saltwater Grill</p>'
    ques = f'''<p>{q}</p><ol style="margin-top:10px;padding-left:22px"><li>4x6 Smooth cover, as on #712: Table Tents, $0.35 from Print Prices <span class="pill">Recommended</span></li><li style="margin-top:6px">Something else</li></ol>'''
    rep = '<p>Logged #713: Table Tents for Saltwater Grill, 100 × 4x6 Smooth cover, due Monday 2026-10-26 4:00 PM.</p><p style="margin-top:8px">Cost per $0.35 from Print Prices (Table Tents row).</p><p style="margin-top:8px">Combined 60 patio + 40 bar = 100.</p>'
    cols = [("Request",email,"Two line items, one deadline"),("One question",ques,"Size and paper were missing, so it asks"),("Reply",rep,"Price from the shop's own catalog")]
    inner = ""
    for i,(h,b,cap) in enumerate(cols):
        inner += f'''<div class="col"><div class="hd"><div class="num">{circ(i+1,0,0,t)}</div><h2>{h}</h2></div>
<div class="card c">{b}</div><div class="cap muted">{cap}</div></div>'''
    body = f'''<style>
.row{{display:flex;gap:28px}}
.col{{flex:1;display:flex;flex-direction:column}}
.hd{{display:flex;align-items:center;gap:14px;height:44px;margin-bottom:14px}}
.num{{position:relative;width:38px;height:38px}}
.hd h2{{font-size:26px}}
.c{{padding:20px 22px;font-size:17.5px;line-height:1.5;flex:1}}
.cap{{font-size:18px;margin-top:12px}}
</style><div class="row">{inner}</div>'''
    return base(t,1280,480,body)

ROWS = [l.split(",") for l in (HERE.parents[2]/"skills/print-recorder/templates/sheet/sample/job-log.csv").read_text().strip().splitlines()]
def joblog(t):
    hdr, rows = ROWS[0][:9], [r[:9] for r in ROWS[1:] if int(r[0])>=709]
    rows.append(["713","Table Tents","Saltwater Grill","4x6","100","$0.35","Not started","Smooth cover","2026-10-26 4:00 PM"])
    def status(s):
        c = {"Done":(t['okbg'],t['ok']),"In progress":(t['warnbg'],t['warn'])}.get(s,(t['pillbg'],t['pillfg']))
        return f'<span class="st" style="background:{c[0]};color:{c[1]}">{s}</span>'
    th = "".join(f"<th>{h}</th>" for h in hdr)

    trs = ""
    for r in rows:
        new = r[0]=="713"
        tds = ""
        for j,v in enumerate(r):
            v2 = status(v) if j==6 else html.escape(v)
            n = {4:1,5:2,8:3}.get(j) if new else None
            if n: v2 = f'<span class="ic">{circ(n,0,0,t)}</span>' + v2
            cls = ' class="num"' if j in (0,4,5) else ""
            idattr = ""
            tds += f"<td{cls}{idattr}>{v2}</td>"
        trs += f'<tr{" class=new" if new else ""}>{tds}</tr>'
    body = f'''<style>
.tabs{{display:flex;gap:4px;font-size:15px;margin-bottom:-1px;position:relative;z-index:1}}
.tab{{padding:8px 16px;border:1px solid {t['border']};border-bottom:none;border-radius:8px 8px 0 0;color:{t['muted']};background:{t['sunken']}}}
.tab.on{{background:{t['card']};color:{t['ink']};font-weight:700}}
.sheet{{border-radius:0 12px 12px 12px;overflow:visible;position:relative}}
table{{border-collapse:collapse;width:100%;font-size:18px}}
th{{text-align:left;font-weight:700;font-size:16px;color:{t['muted']};background:{t['sunken']};padding:10px 10px;border-bottom:1px solid {t['border']};white-space:nowrap}}
th:first-child{{border-radius:0 0 0 0}}
td{{padding:11px 10px;border-bottom:1px solid {t['border']};white-space:nowrap}}
td.num .cn{{margin-right:2px}}
td.num{{text-align:right}}
tr.new td{{background:{t['soft']};font-weight:500;border-bottom:none}}
.st{{border-radius:999px;padding:2px 10px;font-size:16px;font-weight:500}}
.ic{{position:relative;display:inline-block;width:38px;height:38px;vertical-align:middle;margin:-10px 6px -10px 0}}
.ic.r{{margin:-10px 0 -10px 8px}}
.caps{{display:flex;gap:36px;margin-top:22px;font-size:17px}}
.caps div{{display:flex;align-items:center;gap:10px}}
.cn{{position:relative;width:38px;height:38px;flex:none}}
</style>
<div class="tabs"><div class="tab on">Job Log</div><div class="tab">Print Prices</div><div class="tab">Client List</div></div>
<div class="card sheet"><table><tr>{th}</tr>{trs}</table></div>
<div class="caps"><div><div class="cn">{circ(1,0,0,t)}</div>Quantity: 60 + 40 combined</div><div><div class="cn">{circ(2,0,0,t)}</div>Cost per: from Print Prices, Table Tents row</div><div><div class="cn">{circ(3,0,0,t)}</div>Promised: date only, so 4:00 PM, never midnight</div></div>
'''
    return base(t,1280,600,body)

def build():
    """Write the HTML sources, then screenshot them with shoot.js (Node Playwright)."""
    import json, subprocess
    jobs = []
    for name, fn, (w,h) in [("print-recorder-hero",hero,(1280,640)),("print-recorder-flow",flow,(1280,480)),("print-recorder-job-log",joblog,(1280,600))]:
        for tn,t in THEMES.items():
            src = fn(t)
            f = HERE/f"{name}-{tn}.html"; f.write_text(src)
            jobs.append({"html": f.as_uri(), "png": str(OUT/f"{name}-{tn}.png"), "w": w, "h": h})
    subprocess.run(["node", str(HERE/"shoot.js"), json.dumps(jobs)], check=True)
if __name__=="__main__": build()
