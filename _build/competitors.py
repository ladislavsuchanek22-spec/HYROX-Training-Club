"""HYROX for Competitors: upoutávka na hlavní stránce (CZ/EN/DE/PL) a blok na stránce Praha.

Podrobnosti jsou na samostatné stránce /hyrox-for-competitors/ (česky).
Nejbližší termíny se berou z _build/timetable.json, který se denně synchronizuje z rezervačního systému.
"""
import datetime as dt
import json
import os

URL = "/hyrox-for-competitors/"
IMG = "/hyrox-for-competitors/img/competitors-hero.webp"
CAL = {"prague3": ("Vinohradská", "https://vinohradska.formfactory.cz/calendar"),
       "prague5": ("Na Knížecí", "https://naknizeci.formfactory.cz/calendar")}

T = {
    "cs": dict(eyebrow="Nová lekce · Praha", h="HYROX <span>for Competitors.</span>",
               lead="Závodní lekce pro ty, kdo HYROX závodí nebo se na závod cíleně chystají. Malá skupina, skoro stroj na člověka a každý workout podle tvého závodního tempa. Síla, jedna stanice do hloubky a běh pod únavou.",
               stats=[("75′", "délka lekce"), ("16", "lidí maximálně"), ("2×", "týdně, lekce navazují"), ("299 Kč", "+ vstup do klubu")],
               where="Jednou týdně na Vinohradské, jednou Na Knížecí.", next="Nejbližší lekce",
               more="Vše o lekci →", book="Rezervovat", days=["Po", "Út", "St", "Čt", "Pá", "So", "Ne"],
               city_h="Pro závodníky: HYROX for Competitors",
               city_p="75 minut, max. 16 lidí, workout podle tvého závodního tempa. Dvakrát týdně, jednou na Vinohradské a jednou Na Knížecí. 299 Kč za lekci + vstup do klubu."),
    "en": dict(eyebrow="New class · Prague", h="HYROX <span>for Competitors.</span>",
               lead="A race class for people who race HYROX or are training for a race on purpose. Small group, almost one machine per person, and every workout set to your own race pace. Strength, one station in depth and running under fatigue.",
               stats=[("75′", "per class"), ("16", "people max"), ("2×", "a week, classes build on each other"), ("299 CZK", "+ club entry")],
               where="Once a week at Vinohradská, once at Na Knížecí. Class page in Czech.", next="Next classes",
               more="About the class →", book="Book", days=["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]),
    "de": dict(eyebrow="Neuer Kurs · Prag", h="HYROX <span>for Competitors.</span>",
               lead="Ein Wettkampfkurs für alle, die HYROX laufen oder sich gezielt auf ein Rennen vorbereiten. Kleine Gruppe, fast ein Gerät pro Person und jedes Workout nach deinem eigenen Renntempo. Kraft, eine Station im Detail und Laufen unter Ermüdung.",
               stats=[("75′", "pro Einheit"), ("16", "Personen max."), ("2×", "pro Woche, aufeinander aufbauend"), ("299 CZK", "+ Clubeintritt")],
               where="Einmal pro Woche in der Vinohradská, einmal Na Knížecí. Kursseite auf Tschechisch.", next="Nächste Termine",
               more="Mehr zum Kurs →", book="Buchen", days=["Mo.", "Di.", "Mi.", "Do.", "Fr.", "Sa.", "So."]),
    "pl": dict(eyebrow="Nowe zajęcia · Praga", h="HYROX <span>for Competitors.</span>",
               lead="Zajęcia startowe dla tych, którzy startują w HYROX albo celowo przygotowują się do zawodów. Mała grupa, prawie jedna maszyna na osobę i każdy workout według twojego tempa startowego. Siła, jedna stacja w szczegółach i bieg w zmęczeniu.",
               stats=[("75′", "trwają zajęcia"), ("16", "osób maks."), ("2×", "w tygodniu, zajęcia się łączą"), ("299 CZK", "+ wejście do klubu")],
               where="Raz w tygodniu na Vinohradskiej, raz Na Knížecí. Strona zajęć po czesku.", next="Najbliższe zajęcia",
               more="O zajęciach →", book="Zarezerwuj", days=["pon.", "wt.", "śr.", "czw.", "pt.", "sob.", "niedz."]),
}

CSS = """<style>
.comp .wrap{display:grid;grid-template-columns:1.1fr .9fr;gap:48px;align-items:center}
.comp h2{margin:10px 0 18px}
.comp h2 span{color:var(--yellow)}
.comp .lead{max-width:560px}
.comp-stats{display:grid;grid-template-columns:repeat(4,1fr);gap:1px;background:var(--line);border:1px solid var(--line);border-radius:var(--radius);overflow:hidden;margin:26px 0 18px}
.comp-stats div{background:var(--surface);padding:16px 14px;display:grid;gap:4px}
.comp-stats b{font:800 30px/1 var(--f-display)}
.comp-stats span{font:500 12px/1.3 var(--f-mono);letter-spacing:.06em;text-transform:uppercase;color:var(--muted)}
.comp-where{color:var(--muted);font-size:15px}
.comp-next{margin-top:18px;display:grid;gap:8px}
.comp-next h3{font:600 12px/1 var(--f-mono);letter-spacing:.12em;text-transform:uppercase;color:var(--muted)}
.comp-next a{display:flex;justify-content:space-between;gap:12px;border:1px solid var(--line);border-radius:var(--radius);padding:11px 14px;text-decoration:none;font-weight:600;font-variant-numeric:tabular-nums}
.comp-next a:hover{border-color:var(--yellow)}
.comp-next a span{color:var(--muted);font-weight:500}
.comp .hero-cta{display:flex;flex-wrap:wrap;gap:12px;margin-top:24px}
.comp-img{border-radius:var(--radius);overflow:hidden;border:1px solid var(--line);aspect-ratio:4/5}
.comp-img img{width:100%;height:100%;object-fit:cover}
.city-comp{margin-top:28px;border:1px solid var(--line);border-left:4px solid var(--yellow);border-radius:var(--radius);padding:18px 20px;display:flex;flex-wrap:wrap;gap:14px 28px;align-items:center;justify-content:space-between;background:var(--surface)}
.city-comp h3{font-size:24px;margin:0 0 6px}
.city-comp p{margin:0;color:var(--muted);max-width:640px}
@media (max-width:900px){.comp .wrap{grid-template-columns:1fr}.comp-img{aspect-ratio:16/10}.comp-stats{grid-template-columns:1fr 1fr}}
</style>"""


def _next(limit=4):
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "timetable.json")
    try:
        tt = json.load(open(p, encoding="utf-8"))
    except (OSError, ValueError):
        return []
    today = dt.date.today().isoformat()
    out = []
    for key, rows in tt.get("clubs", {}).items():
        if key not in CAL:
            continue
        for r in rows:
            if "competitor" in r["name"].lower() and r["date"] >= today:
                out.append((r["date"], r["start"], r["end"], key))
    return sorted(out)[:limit]


def section(lang):
    t = T[lang]
    stats = "".join(f"<div><b>{a}</b><span>{b}</span></div>" for a, b in t["stats"])
    nxt = ""
    rows = _next()
    if rows:
        links = ""
        for ds, s, e, key in rows:
            d = dt.date.fromisoformat(ds)
            club, cal = CAL[key]
            links += f'<a href="{cal}?day={d.strftime("%d.%m.%Y")}&amp;view=DayByHour" target="_blank" rel="noopener" data-ga="competitors_book">{t["days"][d.weekday()]} {d.day}. {d.month}. · {s}–{e}<span>{club}</span></a>'
        nxt = f'<div class="comp-next"><h3>{t["next"]}</h3>{links}</div>'
    first_cal = CAL["prague3"][1]
    return f"""
  <section class="comp" id="competitors">
    <div class="wrap">
      <div>
        <p class="eyebrow">{t["eyebrow"]}</p>
        <h2>{t["h"]}</h2>
        <p class="lead">{t["lead"]}</p>
        <div class="comp-stats">{stats}</div>
        <p class="comp-where">{t["where"]}</p>
        {nxt}
        <div class="hero-cta">
          <a class="btn btn-red" href="{URL}">{t["more"]}</a>
          <a class="btn btn-ghost" href="{first_cal}" target="_blank" rel="noopener" data-ga="competitors_book">{t["book"]}</a>
        </div>
      </div>
      <a class="comp-img" href="{URL}"><img loading="lazy" decoding="async" src="{IMG}" alt="HYROX for Competitors"></a>
    </div>
  </section>
"""


def city_block():
    t = T["cs"]
    return f"""<div class="city-comp"><div><h3>{t["city_h"]}</h3><p>{t["city_p"]}</p></div><a class="btn btn-red" href="{URL}">{t["more"]}</a></div>"""
