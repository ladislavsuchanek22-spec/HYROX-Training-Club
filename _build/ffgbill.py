# Velký billboard pro Form Factory Hybrid Games (Praha VOL 2 a Brno VOL 1, leden 2027).
# Údaje převzaté z formfactorygames.cz. Po konci závodů (25. 1. 2027) se billboard sám skryje (JS) a při dalším
# sestavení po tomto datu se už negeneruje.
import datetime

END = datetime.date(2027, 1, 25)

EVENTS = {
    "praha": dict(vol="Praha VOL 2", date="2027-01-23T09:00:00+01:00", club="Form Factory Vinohradská",
                  info={"cs": "https://formfactorygames.cz/praha/", "x": "https://formfactorygames.cz/en/praha/"},
                  book="https://vinohradska.formfactory.cz/calendar?day=23.01.2027&type=110192",
                  price="549", spots="60"),
    "brno": dict(vol="Brno VOL 1", date="2027-01-24T09:00:00+01:00", club="Form Factory Campus",
                 info={"cs": "https://formfactorygames.cz/brno/", "x": "https://formfactorygames.cz/en/brno/"},
                 book="https://campusbrno.formfactory.cz/calendar?day=24.01.2027&type=110193",
                 price="349", spots="30"),
}

T = {
    "cs": dict(eyebrow="Závod pro členy i veřejnost", h="Form Factory<br>Hybrid Games",
               lead="Vyzkoušej si závodní den naostro. Žádná registrace na velký HYROX, žádné cestování. Přijdeš do svého klubu, dostaneš číslo a jdeš na to.",
               praha_name="Praha", praha_vol="VOL 2", praha_day="Sobota 23. 1. 2027", praha_time="9:00–16:00",
               praha_what="Tři workouty pro všechny, finále pro nejlepší čtyři.",
               brno_name="Brno", brno_vol="VOL 1", brno_day="Neděle 24. 1. 2027", brno_time="9:00–12:00",
               brno_what="Pět stanovišť po čtyřech minutách, vlny po dvou.",
               spots="míst", cur="Kč", book="Rezervovat místo", info="Info o závodě",
               left="Zbývá", days1="den", days2="dny", days5="dní", today="Dnes závodíme"),
    "en": dict(eyebrow="Race for members and the public", h="Form Factory<br>Hybrid Games",
               lead="Try race day for real. No big-event registration, no travel. Come to your club, get a number and go.",
               praha_name="Prague", praha_vol="VOL 2", praha_day="Saturday 23 Jan 2027", praha_time="9:00–16:00",
               praha_what="Three workouts for everyone, a final for the top four.",
               brno_name="Brno", brno_vol="VOL 1", brno_day="Sunday 24 Jan 2027", brno_time="9:00–12:00",
               brno_what="Five stations, four minutes each, waves of two.",
               spots="spots", cur="CZK", book="Book a spot", info="Race info",
               left="", days1="day to go", days2="days to go", days5="days to go", today="Race day"),
    "de": dict(eyebrow="Wettkampf für Mitglieder und Gäste", h="Form Factory<br>Hybrid Games",
               lead="Erlebe den Wettkampftag live. Keine Anmeldung für ein Großevent, keine Anreise. Komm in deinen Club, hol dir deine Startnummer und los.",
               praha_name="Prag", praha_vol="VOL 2", praha_day="Samstag, 23.1.2027", praha_time="9:00–16:00",
               praha_what="Drei Workouts für alle, Finale für die besten vier.",
               brno_name="Brno", brno_vol="VOL 1", brno_day="Sonntag, 24.1.2027", brno_time="9:00–12:00",
               brno_what="Fünf Stationen à vier Minuten, Wellen zu zweit.",
               spots="Plätze", cur="CZK", book="Platz buchen", info="Infos zum Wettkampf",
               left="Noch", days1="Tag", days2="Tage", days5="Tage", today="Heute ist Wettkampf"),
    "pl": dict(eyebrow="Zawody dla członków i gości", h="Form Factory<br>Hybrid Games",
               lead="Sprawdź dzień zawodów na serio. Bez zapisów na wielki event, bez podróży. Przychodzisz do swojego klubu, dostajesz numer i startujesz.",
               praha_name="Praga", praha_vol="VOL 2", praha_day="Sobota 23.01.2027", praha_time="9:00–16:00",
               praha_what="Trzy workouty dla wszystkich, finał dla najlepszej czwórki.",
               brno_name="Brno", brno_vol="VOL 1", brno_day="Niedziela 24.01.2027", brno_time="9:00–12:00",
               brno_what="Pięć stacji po cztery minuty, fale po dwie osoby.",
               spots="miejsc", cur="CZK", book="Zarezerwuj miejsce", info="Info o zawodach",
               left="Zostało", days1="dzień", days2="dni", days5="dni", today="Dziś zawody"),
}


def _card(key, lang, t):
    e = EVENTS[key]
    info = e["info"]["cs" if lang == "cs" else "x"]
    return f'''<article class="ffb-card">
          <div class="ffb-top"><span class="ffb-vol">{t[key+"_vol"]}</span><span class="ffb-cd" data-d="{e["date"]}"></span></div>
          <h3>{t[key+"_name"]}</h3>
          <p class="ffb-day">{t[key+"_day"]} · <span style="white-space:nowrap">{t[key+"_time"]}</span></p>
          <p class="ffb-club">{e["club"]}</p>
          <p class="ffb-what">{t[key+"_what"]}</p>
          <div class="ffb-facts"><span><b>{e["spots"]}</b> {t["spots"]}</span><span><b>{e["price"]}</b> {t["cur"]}</span></div>
          <div class="ffb-cta">
            <a class="btn btn-red" href="{e["book"]}" target="_blank" rel="noopener" data-ffg="{key}">{t["book"]} →</a>
            <a class="btn btn-ghost" href="{info}" target="_blank" rel="noopener" data-ffg="{key}">{t["info"]}</a>
          </div>
        </article>'''


def section(lang, only=None):
    """only=None -> obě karty (hlavní stránka), only='praha'/'brno' -> jedna karta (stránka města)."""
    if datetime.date.today() >= END:
        return ""
    t = T[lang]
    keys = ["praha", "brno"] if only is None else [only]
    cards = "".join(_card(k, lang, t) for k in keys)
    words = f'{t["left"]}|{t["days1"]}|{t["days2"]}|{t["days5"]}|{t["today"]}'
    return f'''
  <section class="ffb{' ffb-one' if only else ''}" id="games" data-end="2027-01-25" data-w="{words}">
    <div class="wrap">
      <div class="ffb-head">
        <p class="eyebrow">{t["eyebrow"]}</p>
        <h2>{t["h"]}</h2>
        <p class="lead">{t["lead"]}</p>
      </div>
      <div class="ffb-grid">
        {cards}
      </div>
    </div>
  </section>
'''


CSS = """<style>
.ffb{position:relative;padding:clamp(72px,9vw,120px) 0;background:#000 url(/img/ffg-gym.webp) center/cover no-repeat;border-top:4px solid var(--red-hi);border-bottom:1px solid var(--line);overflow:hidden}
.ffb::before{content:"";position:absolute;inset:0;background:linear-gradient(100deg,rgba(0,0,0,.94) 0%,rgba(0,0,0,.82) 45%,rgba(10,0,4,.7) 100%)}
.ffb .wrap{position:relative;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.35fr);gap:clamp(32px,5vw,72px);align-items:center}
.ffb-head h2{font-size:clamp(52px,7.4vw,112px);line-height:.88;margin:14px 0 22px}
.ffb-head .lead{max-width:460px}
.ffb-grid{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.ffb-one .ffb-grid{grid-template-columns:1fr;max-width:520px}
.ffb-card{background:rgba(0,0,0,.72);backdrop-filter:blur(6px);border:1px solid var(--line);border-top:4px solid var(--red-hi);padding:26px 24px 24px;display:flex;flex-direction:column;gap:10px;min-width:0}
.ffb-top{display:flex;justify-content:space-between;align-items:center;gap:10px}
.ffb-vol{font:800 14px/1 var(--f-display);letter-spacing:.14em;color:#000;background:var(--yellow);padding:6px 9px}
.ffb-cd{font:600 12px/1 var(--f-body);letter-spacing:.12em;text-transform:uppercase;color:var(--yellow)}
.ffb-card h3{font-size:clamp(48px,5vw,72px);line-height:.9;margin:6px 0 2px}
.ffb-day{font-weight:700;color:var(--fg);margin:0}
.ffb-club{color:var(--muted);margin:0}
.ffb-what{color:var(--fg);margin:6px 0 0;line-height:1.45}
.ffb-facts{display:flex;gap:22px;margin:8px 0 4px;padding-top:12px;border-top:1px dashed var(--line);color:var(--muted)}
.ffb-facts b{font:800 26px/1 var(--f-display);color:var(--fg);margin-right:4px}
.ffb-cta{display:flex;flex-wrap:wrap;gap:10px;margin-top:auto;padding-top:10px}
.ffb-cta .btn{padding:13px 18px;font-size:15px}
@media (max-width:1000px){.ffb .wrap{grid-template-columns:1fr}}
@media (max-width:640px){.ffb-grid{grid-template-columns:1fr}.ffb-cta .btn{flex:1 1 auto;justify-content:center}}
</style>"""

JS = """<script>
(function(){
  var s=document.getElementById('games');if(!s)return;
  var now=new Date();
  if(now>=new Date(s.getAttribute('data-end')+'T00:00:00+01:00')){s.remove();return}
  var w=s.getAttribute('data-w').split('|');
  s.querySelectorAll('.ffb-cd').forEach(function(el){
    var d=new Date(el.getAttribute('data-d')),days=Math.ceil((d.setHours(0,0,0,0)-new Date().setHours(0,0,0,0))/864e5);
    if(days<0)return;
    if(days===0){el.textContent=w[4];return}
    var word=days===1?w[1]:(days<5?w[2]:w[3]);
    el.textContent=(w[0]?w[0]+' ':'')+days+' '+word;
  });
  s.addEventListener('click',function(e){var a=e.target.closest('a[data-ffg]');if(a&&window.gtag)gtag('event','ffg_click',{race:a.getAttribute('data-ffg'),link_url:a.href})});
})();
</script>"""
