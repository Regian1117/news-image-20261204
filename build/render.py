"""Friday 4 December 2026 front page: builds HTML, renders it with Playwright Chromium, writes entry.png.

Run: python build/render.py   (needs playwright + pillow)
"""
import html, io, pathlib
from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
DAY = "FRIDAY 4 DECEMBER 2026"

T = {"OFFICIAL": "#2E7D32", "CONFIRMED": "#1F5FA8", "REPORTED": "#8A5A00", "CLAIM": "#B3261E"}

# Simple flat icons (inline SVG, 64x64 viewBox)
ICON = {
 "kyiv": '<rect x="0" y="0" width="64" height="64" fill="#1b2a44"/><rect x="0" y="34" width="64" height="30" fill="#2f3d57"/><path d="M6 46h10V30h8v16h6V22h10v24h6V34h12v12h6v18H0z" fill="#0d1526"/><circle cx="44" cy="14" r="6" fill="#f2b632"/><path d="M14 10l6 8M50 6l-4 8" stroke="#e8e2d0" stroke-width="2"/><rect x="26" y="2" width="12" height="10" fill="#1F5FA8"/><rect x="26" y="7" width="12" height="5" fill="#F2C200"/>',
 "chart": '<rect width="64" height="64" fill="#fff3f0"/><path d="M6 14l12 8 10-4 10 14 10 6 10 16" fill="none" stroke="#C62828" stroke-width="5" stroke-linejoin="round"/><path d="M52 52l8 6-10 2z" fill="#C62828"/><path d="M4 60h56" stroke="#333" stroke-width="2"/>',
 "rupee": '<rect width="64" height="64" fill="#fff6e8"/><circle cx="32" cy="32" r="24" fill="#BF5000"/><text x="32" y="44" font-size="34" font-weight="900" text-anchor="middle" fill="#fff" font-family="Arial">&#8377;</text><path d="M48 10l6-8 6 8z" fill="#2E7D32"/><rect x="52" y="10" width="4" height="12" fill="#2E7D32"/>',
 "summit": '<rect width="64" height="64" fill="#eaf3e3"/><ellipse cx="32" cy="40" rx="26" ry="12" fill="#7a5230"/><circle cx="12" cy="24" r="6" fill="#4A7A1E"/><circle cx="32" cy="18" r="6" fill="#1F5FA8"/><circle cx="52" cy="24" r="6" fill="#F2B632"/><rect x="28" y="30" width="8" height="12" fill="#fff"/>',
 "flag_ve": '<rect width="64" height="64" fill="#fff"/><rect y="8" width="64" height="16" fill="#F2C200"/><rect y="24" width="64" height="16" fill="#1F5FA8"/><rect y="40" width="64" height="16" fill="#C62828"/><path d="M8 62l14-20 6 6 10-14 18 28z" fill="#333" opacity=".85"/>',
 "papua": '<rect width="64" height="64" fill="#e6f2f2"/><path d="M4 40c10-14 22-18 34-14s18 0 22-6v28H4z" fill="#2E7D32"/><path d="M16 56l6-18 6 18zM34 56l6-18 6 18z" fill="#B3261E"/><circle cx="50" cy="12" r="6" fill="#f08a24"/>',
 "atom": '<rect width="64" height="64" fill="#f0eef6"/><g fill="none" stroke="#6A1B9A" stroke-width="3"><ellipse cx="32" cy="32" rx="26" ry="9"/><ellipse cx="32" cy="32" rx="26" ry="9" transform="rotate(60 32 32)"/><ellipse cx="32" cy="32" rx="26" ry="9" transform="rotate(-60 32 32)"/></g><circle cx="32" cy="32" r="5" fill="#B3261E"/>',
 "hospital": '<rect width="64" height="64" fill="#f6efe6"/><rect x="10" y="18" width="44" height="40" fill="#fff" stroke="#8B5A2B" stroke-width="2"/><rect x="27" y="24" width="10" height="26" fill="#C62828"/><rect x="19" y="32" width="26" height="10" fill="#C62828"/><rect x="40" y="4" width="18" height="10" rx="2" fill="#333"/><rect x="42" y="6" width="4" height="6" fill="#f2b632"/>',
 "boat": '<rect width="64" height="64" fill="#dbe9f5"/><rect y="40" width="64" height="24" fill="#2c6fa6"/><path d="M8 38h48l-8 10H16z" fill="#8B5A2B"/><path d="M4 50c8-4 12 4 20 0s12 4 20 0 12 4 20 0" stroke="#fff" stroke-width="2" fill="none"/>',
 "lock": '<rect width="64" height="64" fill="#e9eef4"/><rect x="14" y="28" width="36" height="28" rx="3" fill="#0D47A1"/><path d="M22 28v-8a10 10 0 0 1 20 0v8" fill="none" stroke="#0D47A1" stroke-width="5"/><circle cx="32" cy="40" r="4" fill="#fff"/><rect x="30" y="42" width="4" height="8" fill="#fff"/>',
 "strike": '<rect width="64" height="64" fill="#f3e9e9"/><rect x="6" y="34" width="52" height="14" rx="2" fill="#2E7D32"/><rect x="6" y="34" width="17" height="14" fill="#2E7D32"/><rect x="23" y="34" width="18" height="14" fill="#fff"/><rect x="41" y="34" width="17" height="14" fill="#C62828"/><path d="M12 34V14M52 34V14" stroke="#333" stroke-width="3"/><rect x="10" y="10" width="44" height="14" fill="#B3261E"/><text x="32" y="21" font-size="7.5" font-weight="900" text-anchor="middle" fill="#fff" font-family="Arial">SCIOPERO</text><path d="M4 58h56" stroke="#333" stroke-width="3"/>',
 "ship": '<rect width="64" height="64" fill="#e0eef0"/><rect y="42" width="64" height="22" fill="#00695C"/><path d="M6 40h44l-6 10H12z" fill="#333"/><rect x="34" y="28" width="10" height="12" fill="#555"/><path d="M38 28c0-10 10-12 6-22" stroke="#555" stroke-width="5" fill="none" opacity=".6"/><path d="M14 40c2-8 8-10 12-6 2-6 8-6 8 0" fill="#f08a24"/>',
}

LEADS = [
 dict(icon="kyiv", region="UKRAINE", tier="OFFICIAL", tag="DAY OF MOURNING",
      head="Kyiv mourns 13 killed in mall strike",
      body="Toll from a Shahed strike on Kyiv’s Oasis mall rises to 13, with 31 hurt; flags at half-mast. Overnight, Russia fired 2 Iskander-M missiles and 138 drones; Odesa flats hit. Germany pledges more IRIS-T air defence.",
      src="Mayor Klitschko · Kyiv Post · Reuters"),
 dict(icon="chart", region="GLOBAL MARKETS", tier="REPORTED", tag="AI SELL-OFF",
      head="OpenAI misses revenue goal; AI shares slide worldwide",
      body="WSJ: OpenAI trails its Q4 target, near $50 billion annualised revenue at end-November, flat for two months. The report hits AI-linked stocks from Tokyo to New York.",
      src="WSJ · Bloomberg"),
 dict(icon="rupee", region="INDIA", tier="OFFICIAL", tag="REPO 6.00%",
      head="India’s central bank surprises with a half-point hike",
      body="RBI lifts the repo rate 50 bp to 6.00%; markets expected 25 bp. Rupee and shares recover after the decision.",
      src="Reserve Bank of India · Reuters"),
]

MID = [
 dict(icon="summit", region="S. AMERICA", tier="OFFICIAL", head="Milei takes Mercosur chair at Montevideo summit",
      sub="Lula attends; bloc split on joint trade talks"),
 dict(icon="flag_ve", region="VENEZUELA", tier="CONFIRMED", head="Opposition leader González returns from exile",
      sub="Crowds and Machado greet him in Caracas"),
 dict(icon="papua", region="INDONESIA", tier="REPORTED", head="Papua unrest death toll rises to 62",
      sub="Clashes followed independence anniversary"),
 dict(icon="atom", region="RUSSIA", tier="OFFICIAL", head="5 killed in blast at Sarov nuclear centre",
      sub="Non-nuclear site; officials say no radiation risk"),
 dict(icon="hospital", region="GAZA", tier="REPORTED", head="Gaza hospitals: 5–6 days of care left",
      sub="US Army may send ~500 troops to Rafah area"),
 dict(icon="boat", region="W. AFRICA", tier="CONFIRMED", head="100+ missing as migrant boat sinks off Mauritania",
      sub="300+ aboard from Senegal, bound for Canaries"),
 dict(icon="strike", region="ITALY", tier="CONFIRMED", head="Nationwide strike halts trains, flights, schools",
      sub="CUB, SGB, SI-COBAS walk out; La Scala unions too"),
 dict(icon="ship", region="HORMUZ", tier="CLAIM", head="Iran’s Guards: another tanker hit by sea mine",
      sub="CENTCOM says blockade rerouted 163 ships"),
]

BRIEFS = [
 ("UKRAINE", "Russia claims 918 Ukrainian drones downed over 20+ regions", "CLAIM"),
 ("CHINA", "StepFun and Infinigence pause Hong Kong IPO plans", "REPORTED"),
 ("FRANCE", "Paris police detain Swedish academic Andreas Malm", "CONFIRMED"),
 ("USA", "Army sets Saturday firing-squad execution of Nidal Hasan", "REPORTED"),
 ("USA / CHINA", "Nvidia’s Huang: chips are being smuggled into China", "REPORTED"),
 ("FRANCE", "Météo-France: 2026 hottest year on record, 15 °C", "OFFICIAL"),
 ("JAPAN", "Yen near 160 per dollar; intervention talk grows", "REPORTED"),
 ("LEBANON", "Hezbollah backers call ‘day of rage’ after clashes", "REPORTED"),
 ("USA", "ICE plans real-time social-media monitoring, report says", "REPORTED"),
 ("SAUDI / SYRIA", "4 Syrian officers killed at Saudi base; ‘training error’", "REPORTED"),
 ("SWITZERLAND", "Roche probes possible cyberattack", "REPORTED"),
 ("INDONESIA", "US chip-licence rules stall $3.1bn Zankore AI-cloud loan", "REPORTED"),
 ("USA", "100+ House Democrats urge repeal of Medicaid work rules", "REPORTED"),
 ("USA", "Gallup: nearly half of Americans cut necessities for care", "REPORTED"),
]

NUMS = [
 ("13", "killed at Kyiv’s Oasis mall"),
 ("138", "drones + 2 missiles overnight"),
 ("6.00%", "India repo rate, up 50 bp"),
 ("~$50bn", "OpenAI annualised revenue"),
 ("62", "dead in Papua unrest"),
 ("100+", "missing off Mauritania"),
]

EXCLUDED = [
 ("Tue 1 Dec", "Warren Buffett dies at 96"),
 ("Wed 2 Dec", "UAE quits Sudan Quad group"),
 ("Thu 3 Dec", "Kim Keon Hee’s 5-year term upheld"),
 ("Thu 3 Dec", "Huang grilled by US Senate"),
]


def e(s):
    return html.escape(s, quote=False)


def svg(k, w, h):
    return f'<svg viewBox="0 0 64 64" width="{w}" height="{h}" preserveAspectRatio="xMidYMid slice">{ICON[k]}</svg>'


def pill(tier):
    return f'<span class="pill" style="background:{T[tier]}">{tier}</span>'


CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{width:1024px;height:1024px;background:#FAF8F3;font-family:"Segoe UI",Arial,sans-serif;color:#1a1a1a;padding:14px 18px;overflow:hidden;position:relative}
.mast{display:flex;justify-content:space-between;align-items:flex-end;border-bottom:4px solid #111;padding-bottom:6px}
.mast h1{font-family:Georgia,serif;font-size:44px;letter-spacing:-.5px;line-height:1}
.mast .d{text-align:right;font-weight:800;font-size:16px}.mast .d span{display:block;font-weight:600;font-size:13px;color:#555}
.strap{font-size:14px;font-weight:600;padding:5px 0;border-bottom:1px solid #999;color:#333}
.leads{display:grid;grid-template-columns:1fr 1fr 1fr;gap:14px;margin-top:9px}
.lead{border-top:3px solid #111;padding-top:6px}.lpic{float:left;margin:0 8px 4px 0;border-radius:4px;overflow:hidden;height:120px}
.kick{font-size:12px;font-weight:800;color:#444;margin-bottom:3px}.kick b{background:#111;color:#fff;padding:0 5px;border-radius:3px}
.tag{display:inline-block;background:#F2C200;color:#111;font-weight:900;font-size:11.5px;padding:1px 5px;margin-left:4px;border-radius:2px}
h2{font-family:Georgia,serif;font-size:22px;line-height:1.12;margin-bottom:4px}
.lead p{font-size:14px;line-height:1.36;clear:both}.src{font-size:11.5px;color:#666;margin-top:3px;font-style:italic}
.pill{color:#fff;font-size:10.5px;font-weight:800;padding:1px 4px;border-radius:2px;letter-spacing:.3px}
.sec{font-size:13px;font-weight:900;letter-spacing:1.5px;border-top:2px solid #111;border-bottom:1px solid #999;padding:3px 0;margin-top:10px}
.mids{display:grid;grid-template-columns:1fr 1fr 1fr 1fr;gap:12px 12px;margin-top:9px}
.mid{display:flex;gap:7px;align-items:flex-start}.mid svg{flex:none;border-radius:3px}
.kick2{font-size:11px;font-weight:800;color:#444}.kick2 b{background:#111;color:#fff;padding:0 4px;border-radius:3px}
h3{font-size:15.5px;line-height:1.16;font-weight:800;margin:2px 0}.sub{font-size:12.8px;color:#444;line-height:1.25}
.nums{display:grid;grid-template-columns:repeat(6,1fr);gap:8px;margin-top:12px;background:#111;color:#fff;padding:7px 10px;border-radius:4px}
.nums b{display:block;font-family:Georgia,serif;font-size:24px;color:#F2C200;line-height:1.05}.nums span{font-size:12px;line-height:1.2;display:block}
.briefs{display:grid;grid-template-columns:1fr 1fr;gap:6px 18px;margin-top:8px}
.br{font-size:14.2px;line-height:1.3;white-space:nowrap;overflow:hidden}.br b{display:inline-block;width:22px;color:#fff;background:#555;text-align:center;border-radius:3px;margin-right:5px;font-size:11.5px}
.rg{font-weight:800;font-size:11.5px;color:#8B5A2B;margin-right:5px}.br i{font-style:normal;font-weight:900;font-size:11px}
.foot{position:absolute;left:18px;right:18px;bottom:12px}
.ex{font-size:12.2px;color:#333;background:#efe9dc;padding:5px 8px;border-left:4px solid #B3261E}
.leg{font-size:11.5px;color:#444;margin-top:5px;display:flex;justify-content:space-between}
"""


def page():
    n_total = len(LEADS) + len(MID) + len(BRIEFS)
    regions = {x["region"] for x in LEADS + MID} | {b[0] for b in BRIEFS}
    leads = "".join(
        f'<div class="lead"><div class="lpic">{svg(L["icon"], 120, 120)}</div><div class="ltx">'
        f'<div class="kick"><b>{i + 1}</b> {e(L["region"])} {pill(L["tier"])}<span class="tag">{e(L["tag"])}</span></div>'
        f'<h2>{e(L["head"])}</h2><p>{e(L["body"])}</p><div class="src">{e(L["src"])}</div></div></div>'
        for i, L in enumerate(LEADS))
    mids = "".join(
        f'<div class="mid">{svg(m["icon"], 66, 66)}<div><div class="kick2"><b>{i + 4}</b> {e(m["region"])} {pill(m["tier"])}</div>'
        f'<h3>{e(m["head"])}</h3><div class="sub">{e(m["sub"])}</div></div></div>'
        for i, m in enumerate(MID))
    briefs = "".join(
        f'<div class="br"><b>{i + 12}</b><span class="rg">{e(r)}</span>{e(t)} <i style="color:{T[tier]}">{tier[0]}</i></div>'
        for i, (r, t, tier) in enumerate(BRIEFS))
    nums = "".join(f"<div><b>{e(a)}</b><span>{e(b)}</span></div>" for a, b in NUMS)
    excl = " · ".join(f"<b>{e(d)}</b> {e(t)}" for d, t in EXCLUDED)
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="mast"><h1>The World in One Day</h1><div class="d">{DAY}<span>{n_total} stories · {len(regions)} places · news of Fri 4 Dec only</span></div></div>'
            f'<div class="strap">Kyiv mourns 13 · an OpenAI revenue miss rattles AI stocks · India’s surprise rate hike · Italy strikes · Milei takes the Mercosur chair</div>'
            f'<div class="leads">{leads}</div>'
            f'<div class="sec">ALSO ON FRIDAY 4 DECEMBER</div><div class="mids">{mids}</div>'
            f'<div class="nums">{nums}</div>'
            f'<div class="sec">IN BRIEF</div><div class="briefs">{briefs}</div>'
            f'<div class="foot"><div class="ex"><b style="color:#B3261E">DATE CHECK · NOT FRIDAY’S NEWS, LEFT OUT:</b> {excl}</div>'
            f'<div class="leg"><span>{pill("OFFICIAL")} authority’s own word &nbsp;{pill("CONFIRMED")} 2+ outlets &nbsp;{pill("REPORTED")} one outlet &nbsp;{pill("CLAIM")} one side, unverified · letter after each brief = tier</span><span>Drawn icons, not photos</span></div></div>'
            f'</body></html>')


def main():
    src = page()
    (ROOT / "build" / "page.html").write_text(src, encoding="utf-8")
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1024, "height": 1024}, device_scale_factor=2)
        pg.set_content(src)
        pg.wait_for_timeout(200)
        bad = pg.evaluate("()=>[...document.querySelectorAll('.br,.lead,.mid,h2,h3')].filter(n=>n.scrollWidth>n.clientWidth+1).map(n=>n.textContent.slice(0,40))")
        gap = pg.evaluate("()=>[document.querySelector('.briefs').getBoundingClientRect().bottom, document.querySelector('.foot').getBoundingClientRect().top]")
        png = pg.screenshot(clip={"x": 0, "y": 0, "width": 1024, "height": 1024})
        b.close()
    print("overflow:", bad, "briefs_bottom/foot_top:", gap)
    im = Image.open(io.BytesIO(png)).convert("RGB").resize((1024, 1024), Image.LANCZOS)
    out = io.BytesIO()
    im.save(out, "PNG", optimize=True)
    data = out.getvalue()
    assert len(data) <= 1_000_000, len(data)
    (ROOT / "entry.png").write_bytes(data)
    print("entry.png", len(data), "bytes")


if __name__ == "__main__":
    main()
