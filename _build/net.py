"""Weby STR2G: jeden zdroj pro blok odkazů v patičce.

Stejný seznam je ve všech čtyřech webech (hyrox-prague.eu, str2g.com,
hyroxtrainingclub.cz, formfactorygames.cz). Od 10/2026 v něm je i riahrusovska.cz a strongertogether.cz (rozcestník Lády a Rii). Když tu něco změníš,
změň to i v ostatních repozitářích.
"""

LANGS = ["cs", "en", "pl", "de"]

HEADING = {"cs": "Weby STR2G", "en": "STR2G websites", "pl": "Strony STR2G", "de": "STR2G-Websites"}

# klíč: (název, doména, URL podle jazyka, popis podle jazyka)
SITES = {
    "hp": ("HYROX Prague", "hyrox-prague.eu",
           {"cs": "https://hyrox-prague.eu/", "en": "https://hyrox-prague.eu/",
            "pl": "https://hyrox-prague.eu/pl/", "de": "https://hyrox-prague.eu/de/"},
           {"cs": "HYROX trénink v Praze pro sportovce ze zahraničí", "en": "HYROX training and race prep",
            "pl": "Trening HYROX i przygotowanie do zawodów", "de": "HYROX-Training und Wettkampfvorbereitung"}),
    "s2": ("STR2G Online", "str2g.com",
           {"cs": "https://str2g.com/cs/", "en": "https://str2g.com/",
            "pl": "https://str2g.com/pl/", "de": "https://str2g.com/de/"},
           {"cs": "Online HYROX programy", "en": "Online HYROX programs",
            "pl": "Programy HYROX online", "de": "Online-HYROX-Programme"}),
    "htc": ("HYROX Training Club", "hyroxtrainingclub.cz",
            {"cs": "https://hyroxtrainingclub.cz/", "en": "https://hyroxtrainingclub.cz/en/",
             "pl": "https://hyroxtrainingclub.cz/pl/", "de": "https://hyroxtrainingclub.cz/de/"},
            {"cs": "HYROX tréninky v Praze, Brně a Ostravě", "en": "HYROX classes in Prague, Brno and Ostrava",
             "pl": "Treningi HYROX w Pradze, Brnie i Ostrawie", "de": "HYROX-Training in Prag, Brno und Ostrava"}),
    "ffg": ("Form Factory Hybrid Games", "formfactorygames.cz",
            {"cs": "https://formfactorygames.cz/", "en": "https://formfactorygames.cz/en/",
             "pl": "https://formfactorygames.cz/en/", "de": "https://formfactorygames.cz/en/"},
            {"cs": "Závod · Praha 23. 1. · Brno 24. 1. 2027", "en": "Race · Prague 23 Jan · Brno 24 Jan 2027",
             "pl": "Zawody · Praga 23.1. · Brno 24.1.2027", "de": "Wettkampf · Prag 23.1. · Brno 24.1.2027"}),
    "ls": ("Ladislav Suchánek", "ladislavsuchanek.cz",
           {"cs": "https://www.ladislavsuchanek.cz/", "en": "https://www.ladislavsuchanek.cz/en/",
            "pl": "https://www.ladislavsuchanek.cz/pl/", "de": "https://www.ladislavsuchanek.cz/de/"},
           {"cs": "Osobní trénink, výživa a masáže", "en": "Personal training, nutrition &amp; massage",
            "pl": "Trening personalny, dieta i masaże", "de": "Personal Training, Ernährung &amp; Massage"}),
    "ria": ("Ria Suchánek Hrušovská", "riahrusovska.cz",
            {"cs": "https://riahrusovska.cz/", "en": "https://riahrusovska.cz/en/",
             "pl": "https://riahrusovska.cz/en/", "de": "https://riahrusovska.cz/en/"},
            {"cs": "Mentální koučink pro sportovce", "en": "Mental coaching for athletes",
             "pl": "Coaching mentalny dla sportowców", "de": "Mentalcoaching für Sportler"}),
    "st": ("Stronger Together", "strongertogether.cz",
           {"cs": "https://strongertogether.cz/", "en": "https://strongertogether.cz/en/",
            "pl": "https://strongertogether.cz/en/", "de": "https://strongertogether.cz/en/"},
           {"cs": "Láďa a Ria – všechny naše projekty", "en": "Láďa &amp; Ria – all our projects",
            "pl": "Láďa i Ria – wszystkie nasze projekty", "de": "Láďa &amp; Ria – alle unsere Projekte"}),
    "x10": ("STR2G TEN", "xenomczech.cz",
            {"cs": "https://xenomczech.cz/", "en": "https://xenomczech.cz/en/",
             "pl": "https://xenomczech.cz/en/", "de": "https://xenomczech.cz/en/"},
            {"cs": "Příprava na XENOM · 10 disciplín", "en": "XENOM prep · 10 events",
             "pl": "Przygotowanie do XENOM · 10 konkurencji", "de": "XENOM-Vorbereitung · 10 Disziplinen"}),
}
ORDER = ["hp", "s2", "htc", "ffg", "ls", "ria", "st", "x10"]


def url(key, lang):
    return SITES[key][2][lang]


def block(current, lang):
    items = []
    for k in ORDER:
        if k == current:
            continue
        name, dom, urls, desc = SITES[k]
        items.append(f'<li><a href="{urls[lang]}" target="_blank" rel="noopener"><b>{name}</b>'
                     f'<span>{desc[lang]}</span><i>{dom}</i></a></li>')
    return (f'<nav class="net" aria-label="{HEADING[lang]}"><p class="net-h">{HEADING[lang]}</p>'
            f'<ul>{"".join(items)}</ul></nav>')
