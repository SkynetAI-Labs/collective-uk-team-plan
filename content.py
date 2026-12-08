# Talentful case study: Principal GTM Recruiter. Used by app.py (Streamlit) and build_preview.py.
INK, CORAL, LILAC, MINT, PALE = "#000000", "#C9A646", "#8C6D1F", "#E6C766", "#141414"
COLS = ["ink", "coral", "lilac", "mint"]
HEX = {"ink": INK, "coral": CORAL, "lilac": LILAC, "mint": MINT}

CSS = f"""
.cs {{ font-family:'Helvetica Neue', Arial, sans-serif; color:#1F1E2E; max-width:1150px; margin:0 auto; }}
.cs p, .cs li {{ line-height:1.6; color:#1F1E2E; }}
.cs .banner {{ background:{INK}; border-radius:14px 14px 0 0; padding:1.9rem 2.2rem 1.6rem; position:relative; overflow:hidden; }}
.cs .stripe {{ height:6px; background:linear-gradient(90deg,#8C6D1F,#E6C766,#8C6D1F); border-radius:0 0 14px 14px; margin-bottom:1.2rem; }}
.cs .tag {{ display:inline-block; background:#7C3AED; color:#FFFFFF; font-weight:800; font-size:0.95rem; letter-spacing:0.06em; text-transform:uppercase; padding:0.35rem 0.8rem; border-radius:6px; }}
.cs .btitle {{ color:#FFFFFF; font-size:2.1rem; font-weight:800; margin:0.8rem 0 0.4rem; line-height:1.2; max-width:680px; }}
.cs .btitle .co {{ color:#C4B5FD; }}
.cs .bsub {{ color:#D6CCF2; font-size:1.05rem; max-width:660px; }}
.cs .by {{ color:#FFFFFF; margin-top:1rem; font-size:0.95rem; }}
.cs .by a {{ color:#C4B5FD; text-decoration:none; font-weight:700; }}
.cs .orbs {{ position:absolute; right:30px; top:26px; width:280px; height:150px; }}
.cs .orb {{ position:absolute; border-radius:50%; }}
.cs .kpis {{ display:grid; grid-template-columns:repeat(4,1fr); gap:0.9rem; margin:0 0 1.2rem; }}
.cs .kpi {{ background:{PALE}; border-top:6px solid {CORAL}; border-radius:8px; padding:0.9rem 1rem; }}
.cs .kpi .v {{ font-size:1.7rem; font-weight:800; color:{INK}; }}
.cs .kpi .l {{ font-size:0.85rem; color:#5A5870; }}
.cs .nav {{ display:flex; flex-wrap:wrap; gap:0.45rem; margin:0 0 1.4rem; }}
.cs .nav a {{ text-decoration:none; font-weight:700; font-size:0.86rem; padding:0.5rem 0.85rem; border-radius:8px; color:#FFFFFF; }}
.cs .c-ink {{ background:{INK}; color:#FFFFFF; }} .cs .c-coral {{ background:{CORAL}; color:#FFFFFF; }}
.cs .c-lilac {{ background:{LILAC}; color:#FFFFFF; }} .cs .c-mint {{ background:{MINT}; color:#FFFFFF; }}
.cs .nav a.c-ink, .cs .nav a.c-coral, .cs .nav a.c-lilac, .cs .nav a.c-mint {{ color:#FFFFFF; }}
.cs .block {{ border:1px solid #E4DCFA; border-radius:12px; overflow:hidden; margin:0 0 1.6rem; background:#FFFFFF; scroll-margin-top:70px; }}
.cs .bh {{ padding:0.7rem 1.1rem; font-weight:800; font-size:1.05rem; color:#FFFFFF; }}
.cs .bh small {{ display:block; font-weight:700; font-size:0.72rem; letter-spacing:0.12em; opacity:0.85; }}
.cs .bb {{ padding:1rem 1.2rem 1.1rem; }}
.cs .cards {{ display:grid; grid-template-columns:repeat(3,1fr); gap:0.8rem; margin:0.4rem 0 0.9rem; }}
.cs .cards.two {{ grid-template-columns:repeat(2,1fr); }}
.cs .cards.four {{ grid-template-columns:repeat(4,1fr); }}
.cs .card {{ background:#FFFFFF; border:1px solid #ECEAF5; border-top:5px solid {LILAC}; border-radius:8px; padding:0.8rem 0.9rem; }}
.cs .card.t-coral {{ border-top-color:{CORAL}; }} .cs .card.t-mint {{ border-top-color:{MINT}; }} .cs .card.t-ink {{ border-top-color:{INK}; }}
.cs .card h4 {{ margin:0 0 0.35rem; font-size:0.98rem; color:{INK}; }}
.cs .card div, .cs .card li {{ font-size:0.9rem; color:#3D3B52; }}
.cs .card ul {{ margin:0; padding-left:1.1rem; }}
.cs table.t {{ width:100%; border-collapse:collapse; margin:0.3rem 0 0.9rem; font-size:0.92rem; }}
.cs table.t th {{ background:{INK}; color:#FFFFFF; text-align:left; padding:0.55rem 0.7rem; }}
.cs table.t td {{ border-bottom:1px solid #EEE; padding:0.55rem 0.7rem; vertical-align:top; color:#1F1E2E; }}
.cs table.t tr:nth-child(even) td {{ background:{PALE}; }}
.cs .note {{ background:#F1EBFF; border-left:5px solid {CORAL}; padding:0.75rem 1rem; border-radius:6px; margin:0.5rem 0 0; color:#3B1A72; }}
.cs .code {{ background:#F7F6FC; border:1px solid #E4DCFA; border-radius:6px; padding:0.6rem 0.8rem; font-family:Menlo,Consolas,monospace; font-size:0.82rem; color:#2A2548; white-space:pre-wrap; margin:0.3rem 0 0.8rem; }}
.cs .lbl {{ font-weight:800; font-size:0.85rem; color:{LILAC}; margin-top:0.4rem; }}
.cs .bars {{ margin:0.4rem 0 0.9rem; }}
.cs .brow {{ display:grid; grid-template-columns:170px 1fr 70px; gap:0.6rem; align-items:center; margin:0.3rem 0; font-size:0.9rem; }}
.cs .btrack {{ background:#ECE6FB; border-radius:6px; height:20px; overflow:hidden; }}
.cs .bfill {{ height:20px; border-radius:6px; background:linear-gradient(90deg,{LILAC},{CORAL}); }}
.cs .flow {{ display:flex; flex-wrap:wrap; gap:0.4rem; align-items:center; margin:0.4rem 0 0.9rem; }}
.cs .step {{ background:{PALE}; border:1px solid #D9CCF8; border-radius:8px; padding:0.45rem 0.7rem; font-weight:700; font-size:0.86rem; color:{INK}; }}
.cs .arr {{ color:{CORAL}; font-weight:800; }}
.cs .pb {{ background:{INK}; border-radius:10px; padding:1rem 1.2rem; color:#FFFFFF; margin:0.3rem 0 0.9rem; }}
.cs .pb b, .cs .pb li, .cs .pb p {{ color:#FFFFFF; }}
.cs .pb a {{ color:#C4B5FD; font-weight:800; text-decoration:none; }}
.cs .footer {{ background:{INK}; color:#D6CCF2; text-align:center; font-size:0.85rem; padding:0.8rem; border-radius:10px; margin-top:0.6rem; }}
.cs .footer a {{ color:#C4B5FD; text-decoration:none; }}
@media (max-width:800px) {{ .cs .kpis, .cs .cards, .cs .cards.four {{ grid-template-columns:repeat(2,1fr); }} .cs .orbs {{ display:none; }} .cs .btitle {{ font-size:1.6rem; }} .cs .brow {{ grid-template-columns:110px 1fr 55px; }} }}
"""


DARK = """
.cs { color:#E5E4E2; }
.cs p, .cs li, .cs div { color:#E5E4E2; }
.cs b, .cs strong { color:#FFFFFF; }
.cs .banner { background:radial-gradient(ellipse at top right,#1A1A1A 0%,#000000 60%); border:1px solid #3B3320; border-bottom:none; }
.cs .tag { background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%) !important; color:#1A1200 !important; }
.cs .btitle { color:#FFFFFF; }
.cs .btitle .co { background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .bsub { color:#C9C9CC; } .cs .by, .cs .by b { color:#F4F4F6; } .cs .by a { color:#E8C872; }
.cs .stripe { background:linear-gradient(90deg,#AA771C,#FCF6BA,#B38728,#E5E4E2,#C0C0C4,#FBF5B7,#AA771C) !important; height:6px; }
.cs .kpi { background:#0E0E0E; border:1px solid #2A2A2A; border-top:4px solid #BF953F; }
.cs .kpi:nth-child(even) { border-top-color:#C0C0C4; }
.cs .kpi .v { background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .kpi:nth-child(even) .v { background:linear-gradient(135deg,#70737A 0%,#A7A9AE 20%,#FFFFFF 45%,#8D9096 70%,#F2F3F5 90%,#70737A 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .kpi .l { color:#B4B5B9; }
.cs .nav a { color:#111111 !important; font-weight:800; border:none; }
.cs .nav a.c-ink, .cs .nav a.c-lilac { background:linear-gradient(135deg,#70737A 0%,#A7A9AE 20%,#FFFFFF 45%,#8D9096 70%,#F2F3F5 90%,#70737A 100%); }
.cs .nav a.c-coral, .cs .nav a.c-mint { background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%); }
.cs .block { background:#0A0A0A; border:1px solid #2B2618; }
.cs .bh, .cs .bh small { color:#111111; }
.cs .bh.c-coral, .cs .bh.c-mint { background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%); }
.cs .bh.c-ink, .cs .bh.c-lilac { background:linear-gradient(135deg,#70737A 0%,#A7A9AE 20%,#FFFFFF 45%,#8D9096 70%,#F2F3F5 90%,#70737A 100%); border-bottom:none; }
.cs .card { background:#121212; border:1px solid #2A2A2A; border-top:3px solid #BF953F; }
.cs .card:nth-child(even) { border-top-color:#C0C0C4; }
.cs .card h4 { color:#E8C872; } .cs .card:nth-child(even) h4 { color:#E5E4E2; }
.cs .card div, .cs .card li { color:#D4D4D6; }
.cs table.t thead tr { background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%); }
.cs table.t th { background:transparent; color:#1A1200; }
.cs table.t td { color:#E5E4E2; border-bottom:1px solid #26231A; background:#0A0A0A; }
.cs table.t tr:nth-child(even) td { background:#141414; }
.cs .note { background:#141109; border-left:4px solid #BF953F; color:#F3E3B0; }
.cs .code { background:#111111; border:1px solid #3A3A3E; color:#E5E4E2; }
.cs .lbl { color:#C0C0C4; }
.cs .step { background:#141414; border:1px solid #BF953F; color:#F4F4F6; } .cs .arr { color:#E8C872; }
.cs .pb { background:#0E0E0E; border:1px solid #C0C0C4; } .cs .pb a { color:#E8C872; }
.cs .footer { background:#000000; border:1px solid #3B3320; color:#B4B5B9; } .cs .footer a { color:#E8C872; }
.cs .orb { opacity:0.95; }
.cs .btitle .pl { background:linear-gradient(135deg,#70737A 0%,#A7A9AE 20%,#FFFFFF 45%,#8D9096 70%,#F2F3F5 90%,#70737A 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .card h4 { background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .card:nth-child(even) h4 { background:linear-gradient(135deg,#70737A 0%,#A7A9AE 20%,#FFFFFF 45%,#8D9096 70%,#F2F3F5 90%,#70737A 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .lbl { background:linear-gradient(135deg,#70737A 0%,#A7A9AE 20%,#FFFFFF 45%,#8D9096 70%,#F2F3F5 90%,#70737A 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .stripe { background:linear-gradient(90deg,#AA771C,#FCF6BA,#B38728,#70737A,#FFFFFF,#8D9096,#FBF5B7,#AA771C) !important; }
.cs .kpi:nth-child(even) { border-top-color:#A7A9AE; }
.cs .card:nth-child(even) { border-top-color:#A7A9AE; }
.cs .ctag { background:linear-gradient(135deg,#70737A 0%,#A7A9AE 20%,#FFFFFF 45%,#8D9096 70%,#F2F3F5 90%,#70737A 100%) !important; color:#111 !important; margin-top:8px; font-size:0.85rem; }
.cs .letter { background:#0D0D0D; border:1px solid #2B2618; border-left:4px solid #BF953F; border-radius:6px; padding:1.1rem 1.3rem; font-family:Georgia,"Times New Roman",serif; font-size:0.95rem; line-height:1.6; color:#E5E4E2; white-space:pre-wrap; margin:0.3rem 0 0.9rem; }
.cs .chartgrid { display:grid; gap:14px; margin:0.6rem 0 1rem; }
.cs .chartgrid.c2 { grid-template-columns:1fr 1fr; } .cs .chartgrid.c1 { grid-template-columns:1fr; }
.cs .chartgrid.c1 svg { max-width:620px; display:block; }
.cs .chart { background:#0E0E0E; border:1px solid #2B2618; border-radius:10px; padding:14px 16px 10px; }
.cs .chart .ct { font-weight:800; font-size:0.98rem; margin-bottom:8px; background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .chart .cs-src { font-size:0.72rem; color:#8D9096; margin-top:6px; }
.cs .stats { display:grid; grid-template-columns:repeat(4,1fr); gap:12px; margin:0.6rem 0 1rem; }
.cs .stat { background:#0E0E0E; border:1px solid #2A2A2A; border-top:3px solid #BF953F; border-radius:10px; padding:14px; }
.cs .stat:nth-child(even) { border-top-color:#A7A9AE; }
.cs .stat .sv { font-size:2rem; font-weight:900; background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .stat:nth-child(even) .sv { background:linear-gradient(135deg,#70737A 0%,#A7A9AE 20%,#FFFFFF 45%,#8D9096 70%,#F2F3F5 90%,#70737A 100%); -webkit-background-clip:text; background-clip:text; color:transparent; }
.cs .stat .sl { color:#E5E4E2; font-size:0.86rem; margin-top:2px; } .cs .stat .ss { color:#8D9096; font-size:0.7rem; margin-top:6px; }
@media (max-width:800px) { .cs .chartgrid.c2 { grid-template-columns:1fr; } .cs .stats { grid-template-columns:repeat(2,1fr); } }
.cs .btrack { background:#161616 !important; } .cs .bfill { background:linear-gradient(90deg,#8A6418,#BF953F,#FCF6BA) !important; } .cs .brow { color:#E5E4E2; }
.cs .orb.og { background:linear-gradient(135deg,#AA771C 0%,#BF953F 20%,#FCF6BA 45%,#B38728 70%,#FBF5B7 90%,#AA771C 100%) !important; } .cs .orb.op { background:linear-gradient(135deg,#70737A 0%,#A7A9AE 20%,#FFFFFF 45%,#8D9096 70%,#F2F3F5 90%,#70737A 100%) !important; }
.cs .orb.rg { border-color:#BF953F !important; } .cs .orb.rp { border-color:#C8CACE !important; }
.cs .orbs { width:320px !important; height:230px !important; top:14px !important; right:28px !important; }
.cs .ag-flow { animation:agflow 1.2s linear infinite; }
@keyframes agflow { to { stroke-dashoffset:-18; } }
.cs .ag-orbit { transform-origin:160px 100px; animation:agspin 24s linear infinite; }
@keyframes agspin { to { transform:rotate(360deg); } }
.cs .ag-pulse { transform-origin:160px 100px; animation:agpulse 3s ease-in-out infinite; }
@keyframes agpulse { 0%,100% { opacity:.55; transform:scale(.92); } 50% { opacity:1; transform:scale(1.08); } }
.cs .ag-cap { text-align:center; font-size:.68rem; letter-spacing:.14em; text-transform:uppercase; font-weight:700; color:#C8CACE; margin-top:2px; }
"""
CSS = CSS + DARK.replace("{","{").replace("}","}")

def orb(x, y, d, cls, ring=False):
    s = "border:5px solid;background:transparent;" if ring else ""
    return f'<div class="orb {cls}" style="left:{x}px;top:{y}px;width:{d}px;height:{d}px;{s}"></div>'

ORBS = ("<div class=\"orbs\">"
 '<svg viewBox="0 0 320 210" width="320" height="210" xmlns="http://www.w3.org/2000/svg">'
 '<defs>'
 '<linearGradient id="gG" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#AA771C"/><stop offset=".25" stop-color="#BF953F"/><stop offset=".5" stop-color="#FCF6BA"/><stop offset=".75" stop-color="#B38728"/><stop offset="1" stop-color="#FBF5B7"/></linearGradient>'
 '<linearGradient id="gP" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#70737A"/><stop offset=".3" stop-color="#A7A9AE"/><stop offset=".5" stop-color="#FFFFFF"/><stop offset=".75" stop-color="#8D9096"/><stop offset="1" stop-color="#F2F3F5"/></linearGradient>'
 '<radialGradient id="gGlow"><stop offset="0" stop-color="#FCF6BA" stop-opacity=".45"/><stop offset="1" stop-color="#BF953F" stop-opacity="0"/></radialGradient>'
 '</defs>'
 '<circle cx="160" cy="100" r="62" fill="url(#gGlow)" class="ag-pulse"/>'
 '<circle cx="160" cy="100" r="48" fill="none" stroke="url(#gP)" stroke-width="1" stroke-dasharray="2 6" class="ag-orbit"/>'
 + "".join(f'<line x1="160" y1="100" x2="{x}" y2="{y}" stroke="url(#gG)" stroke-width="1.6" stroke-dasharray="4 5" class="ag-flow"/>' for x,y in [(48,34),(272,34),(298,140),(160,188),(22,140)])
 + "".join(f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="#A7A9AE" stroke-opacity=".35" stroke-width="1"/>' for a,b,c,d in [(48,34),(272,34)] and [(48,34,272,34),(272,34,298,140),(298,140,160,188),(160,188,22,140),(22,140,48,34)])
 + "".join(f'<g><circle cx="{x}" cy="{y}" r="21" fill="url(#gP)" stroke="#000" stroke-width="1.5"/><text x="{x}" y="{y+3}" text-anchor="middle" font-size="7.6" font-weight="800" fill="#111" font-family="Inter,Arial,sans-serif" letter-spacing=".4">{t}</text></g>' for x,y,t in [(48,34,"MAP"),(272,34,"SOURCE"),(298,140,"SCREEN"),(160,188,"ENGAGE"),(22,140,"BRIEF")])
 + '<polygon points="160,68 188,84 188,116 160,132 132,116 132,84" fill="url(#gG)" stroke="#000" stroke-width="2"/>'
 '<text x="160" y="98" text-anchor="middle" font-size="9" font-weight="900" fill="#1A1200" font-family="Inter,Arial,sans-serif" letter-spacing=".6">HUMAN</text>'
 '<text x="160" y="110" text-anchor="middle" font-size="7" font-weight="700" fill="#1A1200" font-family="Inter,Arial,sans-serif">DECIDES</text>'
 '</svg>'
 '<div class="ag-cap">Human-led &middot; agent-powered</div>'
 "</div>")

def table(head, rows):
    h = "".join(f"<th>{c}</th>" for c in head)
    r = "".join("<tr>" + "".join(f"<td>{v}</td>" for v in row) + "</tr>" for row in rows)
    return f'<table class="t"><thead><tr>{h}</tr></thead><tbody>{r}</tbody></table>'

def cards(items, cls=""):
    tc = ["t-lilac", "t-coral", "t-mint", "t-ink"]
    return f'<div class="cards {cls}">' + "".join(
        f'<div class="card {tc[i % 4]}"><h4>{t}</h4><div>{b}</div></div>' for i, (t, b) in enumerate(items)) + "</div>"

def ul(items): return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"
def note(t): return f'<div class="note">{t}</div>'
def p(t): return f"<p>{t}</p>"
def letter(label, t): return f'<div class="lbl">{label}</div><div class="letter">{t}</div>'
def code(label, t): return f'<div class="lbl">{label}</div><div class="code">{t}</div>'
def flow(steps): return '<div class="flow">' + '<span class="arr">→</span>'.join(f'<span class="step">{s}</span>' for s in steps) + "</div>"
def bars(rows): return '<div class="bars">' + "".join(
    f'<div class="brow"><div>{l}</div><div class="btrack"><div class="bfill" style="width:{w}%"></div></div><div><b>{v}</b></div></div>' for l, w, v in rows) + "</div>"

# ---------- charts (pure SVG, gold and platinum) ----------
_GDEF = ('<defs><linearGradient id="cg{n}" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#8A6418"/><stop offset=".45" stop-color="#BF953F"/><stop offset=".8" stop-color="#FCF6BA"/><stop offset="1" stop-color="#D9B45A"/></linearGradient>'
         '<linearGradient id="cp{n}" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#5E6168"/><stop offset=".5" stop-color="#A7A9AE"/><stop offset=".85" stop-color="#FFFFFF"/><stop offset="1" stop-color="#C8CACE"/></linearGradient>'
         '<linearGradient id="hg{n}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8A6418"/><stop offset=".6" stop-color="#BF953F"/><stop offset="1" stop-color="#FCF6BA"/></linearGradient>'
         '<linearGradient id="hp{n}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#5E6168"/><stop offset=".6" stop-color="#A7A9AE"/><stop offset="1" stop-color="#F4F4F6"/></linearGradient></defs>')
_cid = [0]
def _n():
    _cid[0] += 1; return _cid[0]
_FONT = 'font-family="Inter,Arial,sans-serif"'

def chart(title, svg, source):
    return (f'<div class="chart"><div class="ct">{title}</div>{svg}'
            f'<div class="cs-src">Source: {source}</div></div>')

def charts(*items, cols=2):
    return f'<div class="chartgrid c{cols}">' + "".join(items) + "</div>"

def vbar(data, unit="", fmt="{:.2f}", dashed_last=False, w=520, h=260):
    n = _n(); pad_l, pad_b, pad_t = 20, 40, 30
    mx = max(v for _, v in data) * 1.15
    bw = (w - pad_l * 2) / len(data)
    out = [f'<svg viewBox="0 0 {w} {h}" width="100%" xmlns="http://www.w3.org/2000/svg">', _GDEF.format(n=n)]
    for g in range(1, 4):
        y = pad_t + (h - pad_t - pad_b) * g / 4
        out.append(f'<line x1="{pad_l}" y1="{y:.0f}" x2="{w-pad_l}" y2="{y:.0f}" stroke="#2A2A2A" stroke-width="1"/>')
    for i, (lab, v) in enumerate(data):
        bh = (h - pad_t - pad_b) * v / mx; x = pad_l + i * bw + bw * 0.18; y = h - pad_b - bh
        last = dashed_last and i == len(data) - 1
        fill = f'url(#cp{n})' if last else f'url(#cg{n})'
        dash = ' stroke="#F4F4F6" stroke-dasharray="5 4" stroke-width="1.5" fill-opacity=".55"' if last else ''
        out.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{bw*0.64:.0f}" height="{bh:.0f}" rx="4" fill="{fill}"{dash}/>')
        out.append(f'<text x="{x+bw*0.32:.0f}" y="{y-8:.0f}" text-anchor="middle" font-size="15" font-weight="800" fill="#F4F4F6" {_FONT}>{unit}{fmt.format(v)}</text>')
        out.append(f'<text x="{x+bw*0.32:.0f}" y="{h-pad_b+20:.0f}" text-anchor="middle" font-size="12.5" fill="#B4B5B9" {_FONT}>{lab}</text>')
    out.append(f'<line x1="{pad_l}" y1="{h-pad_b}" x2="{w-pad_l}" y2="{h-pad_b}" stroke="#55565B"/>')
    return "".join(out) + "</svg>"

def hbar(data, suffix="", w=520, row=40, label_w=190):
    n = _n(); h = row * len(data) + 10; mx = max(v for _, v, *_ in data) * 1.08
    out = [f'<svg viewBox="0 0 {w} {h}" width="100%" xmlns="http://www.w3.org/2000/svg">', _GDEF.format(n=n)]
    for i, d in enumerate(data):
        lab, v = d[0], d[1]; plat = len(d) > 2 and d[2]
        y = 6 + i * row; bw = (w - label_w - 60) * v / mx
        out.append(f'<text x="0" y="{y+row*0.55:.0f}" font-size="12.5" fill="#E5E4E2" {_FONT}>{lab}</text>')
        out.append(f'<rect x="{label_w}" y="{y+6}" width="{w-label_w-60}" height="{row-16}" rx="4" fill="#161616"/>')
        out.append(f'<rect x="{label_w}" y="{y+6}" width="{bw:.0f}" height="{row-16}" rx="4" fill="url(#{"hp" if plat else "hg"}{n})"/>')
        out.append(f'<text x="{label_w+bw+8:.0f}" y="{y+row*0.6:.0f}" font-size="14" font-weight="800" fill="#F4F4F6" {_FONT}>{v:g}{suffix}</text>')
    return "".join(out) + "</svg>"

def growth_line(start_year, start_val, end_year, end_val, unit="$", suffix="bn", w=520, h=260):
    n = _n(); yrs = list(range(start_year, end_year + 1)); k = len(yrs) - 1
    r = (end_val / start_val) ** (1 / k)
    vals = [start_val * r ** i for i in range(k + 1)]
    pad_l, pad_r, pad_t, pad_b = 30, 30, 34, 36; mx = end_val * 1.12
    X = lambda i: pad_l + (w - pad_l - pad_r) * i / k
    Y = lambda v: h - pad_b - (h - pad_t - pad_b) * v / mx
    pts = " ".join(f"{X(i):.0f},{Y(v):.0f}" for i, v in enumerate(vals))
    area = f"{X(0):.0f},{h-pad_b} " + pts + f" {X(k):.0f},{h-pad_b}"
    out = [f'<svg viewBox="0 0 {w} {h}" width="100%" xmlns="http://www.w3.org/2000/svg">', _GDEF.format(n=n),
           f'<polygon points="{area}" fill="url(#cg{n})" fill-opacity=".22"/>',
           f'<polyline points="{pts}" fill="none" stroke="url(#hg{n})" stroke-width="3.5"/>']
    for i, v in enumerate(vals):
        out.append(f'<circle cx="{X(i):.0f}" cy="{Y(v):.0f}" r="4" fill="#FCF6BA"/>')
        out.append(f'<text x="{X(i):.0f}" y="{h-pad_b+20}" text-anchor="middle" font-size="12" fill="#B4B5B9" {_FONT}>{yrs[i]}</text>')
    for i in (0, k):
        out.append(f'<text x="{X(i):.0f}" y="{Y(vals[i])-12:.0f}" text-anchor="{'start' if i == 0 else 'end'}" font-size="15" font-weight="800" fill="#F4F4F6" {_FONT}>{unit}{vals[i]:.1f}{suffix}</text>')
    out.append(f'<line x1="{pad_l}" y1="{h-pad_b}" x2="{w-pad_r}" y2="{h-pad_b}" stroke="#55565B"/>')
    return "".join(out) + "</svg>"

def donut(parts, centre, sub, w=520, h=260):
    n = _n(); import math
    cx, cy, r, sw = 130, 130, 88, 34; tot = sum(v for _, v in parts); a = -math.pi / 2
    cols = [f"url(#cg{n})", f"url(#cp{n})", "#8A6418", "#70737A"]
    out = [f'<svg viewBox="0 0 {w} {h}" width="100%" xmlns="http://www.w3.org/2000/svg">', _GDEF.format(n=n)]
    for i, (lab, v) in enumerate(parts):
        b = a + 2 * math.pi * v / tot
        x1, y1, x2, y2 = cx + r * math.cos(a), cy + r * math.sin(a), cx + r * math.cos(b), cy + r * math.sin(b)
        big = 1 if b - a > math.pi else 0
        out.append(f'<path d="M{x1:.1f},{y1:.1f} A{r},{r} 0 {big} 1 {x2:.1f},{y2:.1f}" fill="none" stroke="{cols[i%4]}" stroke-width="{sw}"/>')
        ly = 80 + i * 56
        out.append(f'<rect x="270" y="{ly}" width="16" height="16" rx="3" fill="{cols[i%4]}"/>')
        out.append(f'<text x="296" y="{ly+13}" font-size="13" fill="#E5E4E2" {_FONT}>{lab}</text>')
        out.append(f'<text x="296" y="{ly+34}" font-size="17" font-weight="800" fill="#F4F4F6" {_FONT}>{v:g}%</text>')
        a = b
    out.append(f'<text x="{cx}" y="{cy+2}" text-anchor="middle" font-size="22" font-weight="900" fill="#F4F4F6" {_FONT}>{centre}</text>')
    out.append(f'<text x="{cx}" y="{cy+22}" text-anchor="middle" font-size="11" fill="#B4B5B9" {_FONT}>{sub}</text>')
    return "".join(out) + "</svg>"


def stats(items):
    return '<div class="stats">' + "".join(
        f'<div class="stat"><div class="sv">{v}</div><div class="sl">{l}</div><div class="ss">{s}</div></div>' for v, l, s in items) + "</div>"

BANNER = (
    '<div class="banner">' + ORBS +
    '<span class="tag">Prepared for Collective · Tech Recruiter / RPO (Freelance) · London</span><br>'
    '<span class="tag ctag">GTM · Tech &amp; Product · UK first, then Europe · Delivered on Sherlock</span>'
    '<div class="btitle"><span class="pl">Building Collective\'s UK team</span>, powered by <span class="co">Sherlock</span></div>'
    '<div class="bsub">A detailed delivery plan for the founding team: who to hire first, where they sit, how I would find, assess and close them in a 4 to 8 week mission, and how I would run every search on Collective\'s own product so the hiring itself becomes proof of what Sherlock can do</div>'
    '<div class="by"><b>Adam Baig</b> · Tech Recruiter / RPO · London · '
    '<a href="https://www.linkedin.com/in/adambaiguk">LinkedIn</a> · <a href="https://github.com/SkynetAI-Labs">GitHub</a></div>'
    '</div><div class="stripe"></div>')

KPIS = '<div class="kpis">' + "".join(
    f'<div class="kpi"><div class="v">{v}</div><div class="l">{l}</div></div>' for v, l in [
        ("120+", "GTM hires, SDRs to CROs"), ("75%", "Fill rate across my searches"),
        ("90–95%", "Offers accepted"), ("Agency-side", "I know the buyer Collective sells to")]) + "</div>"

S = []

S.append(("Executive summary", p("Collective is taking Sherlock from France into the UK and the rest of Europe, and the first UK hires will set the pace for everything that follows. This plan shows how I would deliver them as a senior, hands-on partner who owns every search and pays for himself many times over: a clear hiring order agreed with the founders, sharp scorecards for each role, a talent map of where UK recruitment-tech sellers and AI engineers actually sit, and a delivery engine run on Sherlock itself. In short: I will find, assess and close top profiles for Collective across go-to-market and tech/product, in the UK first and then across Europe.")
 + cards([
    ("What Collective needs", "UK Account Executives and SDRs who can sell an AI sourcing agent to recruitment agencies, staffing firms and in-house teams, plus tech and product talent to keep the product ahead."),
    ("Why it is hard", "The best UK sellers in this space already work for recruitment-tech vendors, job boards and well-funded AI sourcing rivals, and founders have little time to spare."),
    ("How I would deliver", "Founder-agreed priorities, Sherlock-led sourcing backed by my own network, a first calibrated shortlist in week 2, structured screening and a weekly update that shows exactly where every search stands. Every pipeline, map and playbook stays with Collective."),
 ])
 + stats([
    ("Week 1", "Intake done", "Hiring order, scorecards and target maps agreed with the founders"),
    ("Week 2", "First shortlists", "Calibrated candidates for the UK Account Executive role"),
    ("Weekly", "Founder update", "One page: pipeline, risks, decisions needed"),
    ("Weeks 4–8", "Offers and starts", "First UK GTM hires closed, with a pipeline for the next ones"),
 ])))

S.append(("The mission and how this plan responds", table(["What the role asks for", "How this plan delivers it", "Section"], [
    ["Find top profiles for Collective in go-to-market and tech/product", "A prioritised hiring plan with scorecards for every role", "06, 08"],
    ["Run sourcing and screening", "A Sherlock-led sourcing engine and structured assessments", "10, 12"],
    ["Contribute to recruitment operations", "Process, tracking, interview kits, templates and reporting", "13, 14"],
    ["Work closely with the founding team", "Weekly founder update, protected founder time, fast decisions", "14"],
    ["Build the team in the UK and other countries", "UK first, then a phased plan for Benelux, Spain and Switzerland", "18"],
    ["Support client RPO missions, including DevOps and DevSecOps", "Have recruited these profiles and can screen them credibly", "07"],
    ["Bring an AI-native way of recruiting", "Every search run on Sherlock, with product feedback shared back", "10, 19"],
 ])))

S.append(("Who Collective is", p("Collective was founded in Paris in 2021 by Jean de Rauglaudre, Vianney de Drouas and Paul Vidal, starting life in the eFounders (now Hexa) startup studio as a platform for teams of freelancers. In December 2021 it announced a €7 million seed round led by Blossom Capital, one of the largest seed rounds in Europe at the time. It has since pivoted into a technology product: Sherlock, an AI sourcing agent for recruiters.")
 + cards([
    ("The product today", "Sherlock searches 800M+ profiles across 30+ public and proprietary sources, screens 1,000+ profiles a minute and delivers a ranked shortlist from a plain-English brief."),
    ("Who uses it", "More than 15,000 recruiters, across IT services firms, recruitment agencies, talent platforms, staffing firms and HR teams. Named customers include TEKsystems, Extia and Grant Alexander."),
    ("The ambition", "In Collective's own words, to become the go-to alternative to LinkedIn Recruiter for recruitment professionals."),
    ("Backed by insiders", "A €2 million round on a €25 million pre-money valuation from 40+ founders, executives and operators in recruiting and consulting, to fund international expansion. The French business is profitable."),
 ], "two")
 + note("The expansion plan named by the CEO covers the UK, Belgium, the Netherlands, Luxembourg, Switzerland and Spain. The current UK Account Executive advert adds France, the UK, Benelux and Spain as the European markets in focus.")))

S.append(("The product I would be recruiting for", p("Every candidate I speak to needs to understand the product in a few sentences. This is how I would explain it.")
 + table(["Module", "What it does", "Why it matters in a pitch"], [
    ["Sherlock (AI search)", "Brief in plain English or from an ideal profile; ranked shortlist in minutes", "No Boolean, 10x less research time, according to Collective"],
    ["MegaSearch", "High-volume search for broad roles", "Covers volume hiring as well as precision"],
    ["MyTalents and ATS rediscovery", "Searches the customer's own ATS database with AI; 50+ ATS connectors", "Unlocks value in data recruiters already own"],
    ["AI Job Board", "Jobs pushed to 25+ channels plus Collective's own board; every applicant scored", "Inbound and outbound in one place"],
    ["Outreach", "Email, chat and WhatsApp to many candidates in one click, with tracking", "Speed from shortlist to conversation"],
 ])))

S.append(("The market Collective is selling into", charts(
    chart("UK employment placement agencies (ONS)", vbar([("2010", 4915), ("2021", 16430), ("2026", 16745)], fmt="{:,.0f}"), "ONS UK Business Counts, March 2026, via Whito"),
    chart("Recent funding in AI sourcing (US$m)", hbar([("Juicebox Series B, Mar 2026", 80), ("Juicebox Series A, Sep 2025", 30, True)], suffix="m", label_w=230), "Hunt Scanlon, TechCrunch"))
 + cards([
    ("A large, fragmented buyer base", "There are around 16,700 placement agencies in the UK, about 4,700 of them in London, and most employ fewer than ten people. That suits a product priced and sold for lean teams."),
    ("Well-funded rivals", "Juicebox raised $80 million at an $850 million valuation in March 2026, and LinkedIn's Hiring Assistant agent is now generally available. UK sellers need to win against both."),
    ("What this means for hiring", "Collective's UK sellers must know how agencies buy, talk credibly about AI and beat strong incumbents. That shapes every scorecard in this plan."),
 ])))

S.append(("The hiring plan", p("Built from the roles Collective has posted for itself in 2026. Order and numbers are agreed with the founders in week one.")
 + table(["Priority", "Role", "Where", "Status", "Why now"], [
    ["1", "Account Executive, UK market", "London", "Open (posted recently)", "Revenue owner for the UK launch"],
    ["2", "Sales Development Representative", "London", "Posted April 2026", "Pipeline for the AEs from day one"],
    ["3", "Additional Account Executives (SaaS AI)", "London", "Earlier signal: x3 AEs posted April 2026", "Scale once the first AE proves the playbook"],
    ["4", "Customer Success or Account Manager, UK", "London", "Likely next", "Retention and expansion as UK accounts grow"],
    ["5", "AI Engineer, Agentic Search", "Paris", "Earlier signal", "Keeps Sherlock ahead of rivals"],
    ["6", "Full-stack Software Engineer", "Paris", "Earlier signal", "Product velocity"],
    ["7", "Product Manager, AI Recruiting", "Brussels", "Earlier signal", "Product for new markets"],
    ["Support", "GTM Recruiter (freelance) and Sourcing Associate", "Paris", "Posted alongside this role", "Recruiting capacity for France; shared playbooks with the UK"],
 ])
 + note("Closed postings are treated as hiring signals, not open roles. I would focus my own time on UK and English-language searches, and support French- or Dutch-speaking searches alongside the Paris team.")))

S.append(("Client missions: DevOps, DevSecOps, SRE, Cloud and AI", p("Alongside its own team, Collective posts freelance and permanent missions for its clients across France, and a large share are infrastructure and security roles. I have recruited DevOps, cloud, SRE and platform, DevSecOps and security engineers, and placed freelancers and contractors on day rates, so I am ready to support these searches too.")
 + table(["Example mission posted by Collective", "Client context", "Key skills", "Rate"], [
    ["Cloud / DevSecOps Engineer, AI", "Industrialising generative and agentic AI at scale", "CI/CD and GitOps, infrastructure as code, IAM and secrets, monitoring", "€600–650 a day"],
    ["Expert DevSecOps / Platform Engineer, GCP and agentic AI", "Large energy group", "Software factory, secure deployment and supervision of AI services", "Not stated"],
    ["DevOps / DevSecOps Engineer", "Large social protection group, SAFe teams", "Delivery engineering, security controls in the pipeline", "€500 a day"],
    ["DevOps / SRE, Rennes", "Cloud platform team, move to cloud", "Azure (AKS), Terraform, Ansible, GitLab CI, Kubernetes; 7+ years", "Not stated"],
    ["Senior DevOps / SRE, AIOps and blockchain", "International financial market infrastructure", "Highly available, regulated platforms; AI/ML operations", "€630 a day"],
 ])
 + table(["What I check in a DevSecOps screen", "Why"], [
    ["Pipelines: GitLab CI or GitHub Actions with SAST, dependency and container scanning", "Security built into delivery, not bolted on"],
    ["Infrastructure as code: Terraform, Ansible, policy checks", "Repeatable, auditable environments"],
    ["Kubernetes hardening, IAM and secrets management", "The most common gaps in real platforms"],
    ["Observability and incident response", "Reliability under pressure"],
    ["Cloud depth: AWS, Azure or GCP", "Matches the client's platform"],
 ])
 + note("On top of recruiting these roles, I have built 16 hands-on DevSecOps, cloud security and AI labs myself (GitLab and GitHub CI/CD with SAST, Terraform on AWS, Kubernetes hardening), so I can screen these profiles credibly. Many of these missions are French-speaking; I would focus on English-language and UK searches and support the rest alongside the Paris team.")))

S.append(("What great looks like: role scorecards", table(["Role", "Must-haves", "Signals that predict success"], [
    ["Account Executive, UK", "B2B SaaS closing experience; sold into recruitment, HR-tech or staffing", "Quota history, short sales cycles, credible with agency owners, loves demoing product"],
    ["SDR", "Outbound prospecting; resilience; curiosity about AI", "Meetings booked to pipeline, creativity in outreach, coachability"],
    ["Customer Success / Account Manager", "Onboarding and growing SaaS accounts", "Retention and expansion numbers, product enthusiasm, calm with busy recruiters"],
    ["AI Engineer, Agentic Search", "LLMs, retrieval and agents in production; TypeScript or Python", "Shipped search or ranking systems; measures quality; open-source signals"],
    ["Full-stack Engineer", "Next.js, React, Node, TypeScript, PostgreSQL", "Ships fast and cleanly; owns features end to end"],
    ["Product Manager, AI Recruiting", "Shipped AI or B2B SaaS products; talks to users weekly", "Understands recruiters' workflows; strong judgement on what not to build"],
    ["DevOps / DevSecOps / SRE (client missions)", "CI/CD with security scanning, infrastructure as code, Kubernetes, one major cloud", "Has secured real pipelines and platforms; calm in incidents; clear on trade-offs"],
 ])
 + note("Each scorecard is agreed with the founder who owns the hire before sourcing starts, so shortlists are judged against the same standard.")))

S.append(("UK talent map", table(["Tier", "Where the talent sits", "Titles to approach", "How"], [
    ["1. Recruitment and HR tech", "ATS and recruitment CRM vendors, HR-tech scale-ups selling to talent teams", "Account Executives, SDRs, Customer Success", "Lead with a product category they already understand and a bigger upside"],
    ["2. Job boards and talent platforms", "UK job boards and LinkedIn Talent Solutions", "Agency-facing sales and account managers", "They know every agency buyer by name"],
    ["3. AI sourcing and recruiting tools", "AI sourcing, interview and CRM tools active in the UK", "AEs and SDRs selling AI to recruiters", "Already pitch AI to the same buyers; test appetite for an earlier-stage company"],
    ["4. Former agency recruiters in sales", "Recruiters who moved into rec-tech or SaaS sales", "AEs, SDRs, Customer Success", "Speak the buyer's language from day one; my own network is strongest here"],
    ["5. AI and search engineers", "AI start-ups, LLM and search companies, and big-tech AI teams in London and Paris", "AI and ML engineers, search and ranking engineers", "Lead with agentic search across 800M+ profiles and real ownership of the problem"],
    ["6. Full-stack and platform engineers", "London and Paris SaaS scale-ups with modern Python and TypeScript stacks", "Full-stack, backend and platform engineers", "A small team where one engineer ships features used by 15,000+ recruiters"],
    ["7. Product talent", "B2B SaaS, HR-tech and AI tool companies", "Product Managers, AI Product Managers", "Direct access to recruiters as users and a fast build, test and ship loop"],
 ])
 + note("Off-limits check: no approach to people at Collective's own customers, such as TEKsystems, Robert Half, Robert Walters, Extia and Grant Alexander, without the founders' explicit approval.")))

S.append(("Delivery engine: running every search on Sherlock", p("I would run Collective's own hiring on Collective's own product. It is the fastest way to source, and it turns every search into live proof and product feedback.")
 + flow(["Founder brief", "Sherlock AI search", "Lookalikes", "MyTalents rediscovery", "AI Job Board", "Outreach", "Screen", "Shortlist"])
 + table(["Step", "What I do", "Output"], [
    ["Brief", "Turn the founder's scorecard into a plain-English Sherlock brief and an ideal-profile example", "Search live on day one"],
    ["AI search and lookalikes", "Run Sherlock on the brief and on two or three ideal profiles, then refine", "Ranked long list"],
    ["Rediscovery", "Search Collective's own applicants and talent pools with MyTalents", "Warm candidates found first"],
    ["Inbound", "Publish each role on the AI Job Board and 25+ channels; let Sherlock score every application", "No good applicant missed"],
    ["Outreach", "Personal first messages by email, LinkedIn or WhatsApp, with follow-ups tracked", "Conversations booked"],
    ["Network and referrals", "Add my own agency and rec-tech network, plus team referrals", "Candidates no tool will find"],
 ])
 + note("Illustrative only: targets are planning numbers until I have run the searches. Every shortlist is checked by me before a founder sees it.")))

S.append(("Week-by-week mission plan", table(["Week", "Focus", "Deliverables"], [
    ["1", "Intake and set-up", "Hiring order agreed; scorecards signed off; Sherlock searches and job posts live; interview kits drafted"],
    ["2", "Sourcing at full speed", "First AE shortlist (3–5 people); SDR search live; weekly update started"],
    ["3", "Interviews running", "Founder interviews for AE finalists; SDR shortlist; referral push with the team"],
    ["4", "First offers", "AE offer and close; SDR finalists; Customer Success search opened if agreed"],
    ["5–6", "Second wave", "SDR offer; next AE or CS shortlists; tech searches supported where needed"],
    ["7–8", "Hand-over or extend", "Offers closed; talent pools built for each role; playbook and process documents handed over"],
 ])))

S.append(("Screening and assessment", table(["Stage", "Owner", "What it tests"], [
    ["Recruiter screen (30 min)", "Me", "Motivation, track record against the scorecard, pay, notice and right to work"],
    ["Skills exercise", "Me with the hiring founder", "AE: a 20-minute discovery and Sherlock demo to a mock agency owner. SDR: write and defend a three-step outreach sequence. Engineer: a practical technical task"],
    ["Founder interview", "Founder", "Values, ambition and fit with a small, fast team"],
    ["References", "Me", "Two references, including a former manager"],
 ])
 + note("Founder time protected: founders only meet two or three calibrated finalists per role, with my written notes on strengths and risks.")))

S.append(("Recruitment operations", table(["Area", "What I would set up"], [
    ["Process", "One simple, documented process per role family, with stage owners and timings"],
    ["Tracking", "Every candidate tracked on the Collective platform and the ATS, updated the same day"],
    ["Interview kits", "Scorecard, questions and exercise brief for every interviewer"],
    ["Candidate comms", "Templates for outreach, scheduling, feedback and rejections, in a friendly Collective voice"],
    ["Reporting", "A simple funnel by role and source, reviewed weekly"],
    ["Hand-over", "A short playbook so the next recruiter, or Sherlock, can keep going"],
 ])))

S.append(("Weekly founder update", p("One page every Friday, so the founders can see the whole picture in two minutes.")
 + table(["Role", "Stage", "Pipeline", "Next step", "Decision needed"], [
    ["AE, UK", "Final interviews", "2 finalists", "Founder interviews on Tuesday", "Approve OTE range"],
    ["SDR", "Shortlist", "4 shortlisted", "Exercises booked", "None"],
    ["CS / AM", "Not started", "Talent map ready", "Open next week?", "Go or wait"],
 ])
 + note("Example layout with illustrative numbers.")))

S.append(("Funnel targets and metrics", p("Planning targets for one UK Account Executive search, tracked weekly.")
 + bars([("Profiles reviewed", 100, "200"), ("Approached", 40, "80"), ("Replied", 12, "25"),
         ("Screened", 7, "14"), ("Shortlisted", 2.5, "5"), ("Founder interviews", 1.5, "3"), ("Hired", 1, "1")])
 + table(["Metric", "Target"], [
    ["Time to first shortlist", "10 working days"],
    ["Reply rate to first approach", "25% or better"],
    ["Interview feedback turnaround", "Within 24 hours"],
    ["Offer acceptance", "90%+"],
 ])))

S.append(("Offer and close", cards([
    ("Sell the story", "A product used by 15,000+ recruiters, a clear European plan and a seat close to the founders."),
    ("Make the package clear", "Base, commission or OTE, and stock options explained simply, so candidates can compare like for like."),
    ("No surprises", "Motivation, other processes and counter-offer risk tested from the first call."),
    ("Track record", "90–95% of the offers I have managed have been accepted."),
 ], "two")))

S.append(("Candidate approach and sample outreach", letter("Sample first approach · Account Executive, London",
   "Hi Sam,<br><br>I saw your recent post about selling to recruitment agencies through a tough market, and it struck a chord.<br><br>I am helping a fast-growing AI recruiting-tech company build its first UK sales team. The role is the founding Account Executive for the UK, selling a product recruiters already use in large numbers, with real influence over how the team grows.<br><br>Would you be open to a 15-minute call this week?<br><br>Best,<br>Adam")
 + note("The first approach does not name the company and uses only public information about the candidate. Details follow once they show interest.")))

S.append(("Beyond the UK", table(["Phase", "Markets", "Approach"], [
    ["Now", "UK", "Build the first sales team and process in London"],
    ["Next", "Benelux and Switzerland", "Reuse the UK scorecards; local-language sellers sourced with Sherlock and local networks"],
    ["Then", "Spain", "Same playbook, adjusted for local pay and notice periods"],
 ])
 + note("I would run English-language and UK searches myself, and support local-language searches with the founders and local partners.")))

S.append(("A power user from day one", cards([
    ("Product feedback loop", "Every search I run becomes feedback for the product team: what UK recruiters expect, where results need tuning, and what makes them convert."),
    ("I built my own sourcing assistant", "PeachBox. is a personal tool I built to understand how AI sourcing works under the hood. It is why I would get the most out of Sherlock quickly. It is not a commercial product."),
    ("AI with human judgement", "AI finds and ranks; I check every shortlist and every message before anyone sees it."),
    ("Proof for sales", "Hiring results on Sherlock could become a UK case study the sales team can use."),
 ], "two")))

S.append(("What the mission returns", p("A fixed-length mission is the most cost-effective way to build the first UK team. The comparison below uses typical UK agency terms and is illustrative, but the shape of the return is clear.")
 + table(["", "Agency route", "This mission"], [
    ["Cost for 4–5 UK hires (AE, SDR, Customer Success, further AEs)", "20–25% of first-year salary per hire: roughly £60,000–£100,000 in fees", "A fixed day rate for a 6–8 week mission, agreed up front"],
    ["Who owns the search", "Several agencies, each working their own database", "One senior owner across every role, with one consistent bar"],
    ["Speed", "Shortlists when an agency has candidates", "First calibrated shortlist in week 2, then weekly"],
    ["Market knowledge", "Kept by each agency", "Talent maps, scorecards and pipelines handed to Collective"],
    ["Proof for the product", "None", "Every hire sourced on Sherlock: a UK case study and product feedback"],
 ])
 + cards([
    ("Hires that stick", "90–95% of the offers I have managed have been accepted, so founders do not lose weeks to late declines or restarts."),
    ("Seats filled sooner", "Every month a UK Account Executive seat stays empty is a month of pipeline Collective does not build. Starting shortlists in week 2 brings revenue forward."),
    ("Assets that stay", "At the end of the mission Collective keeps the full UK talent map, warm pipelines, scorecards, interview kits and outreach templates, ready for the next hires."),
 ])
 + note("Illustrative figures based on typical UK agency fees of 20–25% of first-year salary; actual savings depend on salaries and the number of hires.")))

S.append(("How I work", cards([
    ("One owner", "I run every search myself from intake to signed offer. No hand-offs, no juniors, one point of contact for the founders."),
    ("Founder time protected", "Founders see only calibrated finalists. I handle sourcing, screening, references and logistics, and prepare each interviewer."),
    ("Full transparency", "A one-page update every Friday and a live pipeline in Collective's own tools, so everyone can see where every search stands."),
    ("A high bar", "Every shortlist is checked against the agreed scorecard before it is shared, with the evidence behind each recommendation."),
    ("Close with care", "Expectations on pay, notice and counter-offers are tested from the first call, so offers land and candidates start."),
    ("Clean handover", "Pipelines, talent maps, scorecards and templates are documented and left in Collective's systems at the end of the mission."),
 ], "two")))

S.append(("Summary of fit", cards([
    ("I know the buyer", "Years on the agency side means I understand how UK recruitment firms work, buy and use sourcing tools."),
    ("GTM hiring depth", "120+ GTM hires from SDRs and AEs to Heads of Sales, VPs and CROs, plus Customer Success and product marketing."),
    ("Technical credibility", "Recruited software, AI, data, DevOps, cloud and security engineers, product managers and CTOs, backed by 16 hands-on labs and Google AI and cloud certificates."),
    ("RPO delivery", "Worked embedded in client teams under their brand and ATS, owning whole hiring campaigns on day-rate and retained terms."),
    ("Freelance and contract", "Placed freelancers and contractors alongside permanent hires, agreeing day rates, start dates and extensions."),
    ("Outbound by default", "I have always found my own candidates through headhunting, mapping and referrals."),
    ("Delivery and close", "75% fill rate and 90–95% of offers accepted across 10–15 live roles at once."),
    ("Ready now", "London-based and available immediately: intake in week 1, first calibrated shortlist in week 2, working directly with the founders."),
], "two")))

def nav():
    return '<div class="nav">' + "".join(
        f'<a href="#s{i+1}" class="c-{COLS[i % 4]}">{i+1:02d} {t}</a>' for i, (t, _) in enumerate(S)) + "</div>"

def block(i):
    t, body = S[i]
    return (f'<div class="block" id="s{i+1}"><div class="bh c-{COLS[i % 4]}">'
            f'<small>SECTION {i+1:02d}</small>{t}</div><div class="bb">{body}</div></div>')

FOOTER = ('<div class="footer">Prepared by Adam Baig for Collective (Tech Recruiter / RPO, Freelance) · London, UK · Built on public information only</div>')

def full_html():
    return BANNER + KPIS + nav() + "".join(block(i) for i in range(len(S))) + FOOTER
