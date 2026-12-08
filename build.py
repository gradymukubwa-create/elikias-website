#!/usr/bin/env python3
"""Builds the Elikianet website into dist/ (English at /, French at /fr/).

    python3 build.py

Change the two addresses below when the domain is decided.
"""
import hashlib, html, json, os, shutil
import qrcode
from content import T, PROFESSIONALS, STUDENTS, INSTITUTIONS

# Website languages = the languages switched on in the app's picker (src/i18n/languages.js).
# (code, name in its own language, og:locale, text direction). English lives at /, the rest at /<code>/.
LANGS = [
    ("en", "English", "en_US", "ltr"), ("fr", "Français", "fr_FR", "ltr"),
    ("es", "Español (España)", "es_ES", "ltr"), ("es-419", "Español (Latinoamérica)", "es_LA", "ltr"),
    ("pt", "Português (Portugal e África)", "pt_PT", "ltr"), ("pt-BR", "Português (Brasil)", "pt_BR", "ltr"),
    ("ar", "العربية", "ar_AR", "rtl"), ("sw", "Kiswahili", "sw_KE", "ltr"), ("am", "አማርኛ", "am_ET", "ltr"),
    ("ln", "Lingála", "ln_CD", "ltr"), ("de", "Deutsch", "de_DE", "ltr"), ("it", "Italiano", "it_IT", "ltr"),
    ("nl", "Nederlands", "nl_NL", "ltr"), ("pl", "Polski", "pl_PL", "ltr"), ("ro", "Română", "ro_RO", "ltr"),
    ("tr", "Türkçe", "tr_TR", "ltr"), ("fa", "فارسی", "fa_IR", "rtl"), ("af", "Afrikaans", "af_ZA", "ltr"),
]
LANG_INFO = {c: {"name": n, "og": o, "dir": d} for c, n, o, d in LANGS}
# Languages actually published on the site. The others have translations started in i18n/
# but are switched off until they are reviewed: add a code here to publish it.
SITE_LANGS = ("en", "fr")
ALL_LANGS = LANGS
LANGS = [l for l in ALL_LANGS if l[0] in SITE_LANGS]
# Extra fonts for scripts Sora/Inter do not cover.
SCRIPT_FONT = {"ar": "Noto+Sans+Arabic:wght@400;500;600", "fa": "Vazirmatn:wght@400;500;600", "am": "Noto+Sans+Ethiopic:wght@400;500;600"}
SCRIPT_FAMILY = {"ar": '"Noto Sans Arabic"', "fa": '"Vazirmatn"', "am": '"Noto Sans Ethiopic"'}
DIR_LINKS = {"en": ["Pharmacy ↔ Patient", "Pharmacy ↔ Pharmacy", "Pharmacy ↔ Pharmaceutical depot", "Pharmacy ↔ Hospital", "Hospital ↔ Hospital"],
             "fr": ["Pharmacie ↔ Patient", "Pharmacie ↔ Pharmacie", "Pharmacie ↔ Dépôt pharmaceutique", "Pharmacie ↔ Hôpital", "Hôpital ↔ Hôpital"]}
LISTS = {"PROFESSIONALS": PROFESSIONALS, "STUDENTS": STUDENTS, "INSTITUTIONS": INSTITUTIONS}


def load_lang(code):
    """English and French come from content.py; every other language from i18n/<code>.json,
    which holds the same words in a flat form (see i18n/README.md)."""
    if code in T:
        return
    j = json.load(open(os.path.join(HERE, "i18n", code + ".json"), encoding="utf-8"))
    en = T["en"]
    t = {k: v for k, v in en.items()}           # start from English so nothing is ever missing
    for k, v in j.items():
        if k in ("PROFESSIONALS", "STUDENTS", "INSTITUTIONS"):
            LISTS[k][code] = v
        elif k == "dir_links":
            DIR_LINKS[code] = v
        elif k == "nav":
            t["nav"] = [(i, l) for (i, _), l in zip(en["nav"], v)]
        elif k == "contacts":
            t["contacts"] = [(w, m) for w, (_, m) in zip(v, en["contacts"])]
        elif k == "team":
            t["team"] = [(n, r, b) for (n, _, _), (r, b) in zip(en["team"], v)]
        elif k == "credentials":
            t["credentials"] = {"Grady Mukubwa": v}
        elif isinstance(v, list) and v and isinstance(v[0], list):
            t[k] = [tuple(x) for x in v]
        else:
            t[k] = v
    t["html_lang"] = code
    t["og_locale"] = LANG_INFO[code]["og"]
    T[code] = t
    for k in LISTS:
        assert code in LISTS[k], f"{code}: missing {k}"
    assert code in DIR_LINKS, f"{code}: missing dir_links"

SITE_UPDATED = "2026-12-02"   # date of the last content change; shown to Google in sitemap.xml, update it with each new version
SITE_URL = os.environ.get("SITE_URL", "https://elikias.com")      # where this website will live
APP_URL = os.environ.get("APP_URL", "https://elikianet.com")        # the Elikianet app itself
SOCIAL = {"LinkedIn": "", "Instagram": ""}                          # paste profile links here when ready
# Owner rule (Nov 29): nothing about social accounts shows until they exist.
# "Follow us" appears by itself once at least one link above is filled in, and only
# lists the filled-in ones. The Instagram feed block stays hidden until this is True.
SHOW_INSTAGRAM_FEED = False
PAGE_ELIKIANET = APP_URL + "/page/elikianet"                        # public Elikianet Page in the app
PAGE_NAMEIT = APP_URL + "/page/nameit"
TEAM_LINKS = {                                                      # profile icons under each team member
    "Grady Mukubwa": {"linkedin": "https://www.linkedin.com/in/grady-mukubwa-723194127/", "elikianet": None},  # Elikianet profile hidden for now (owner, 29 Nov): put APP_URL + "/u/grady" back to show the icon
    "Eunice Ngomba": {"linkedin": "https://www.linkedin.com/in/eunice-ngomba-07439a256/", "elikianet": APP_URL + "/u/eunicengomba"},
    "Sreyashi Elluri": {"linkedin": "https://www.linkedin.com/in/sreyashi-elluri-b3273531b/", "elikianet": APP_URL + "/u/sreyashielluri"},
}                              # public Name It! Page in the app

HERE = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(HERE, "dist")
e = html.escape


def qr_svg(data):
    qr = qrcode.QRCode(border=0, error_correction=qrcode.constants.ERROR_CORRECT_M)
    qr.add_data(data); qr.make(fit=True)
    m = qr.get_matrix(); n = len(m)
    d = "".join(f"M{x} {y}h1v1h-1z" for y, row in enumerate(m) for x, v in enumerate(row) if v)
    return (f'<svg class="qr-code" viewBox="-2 -2 {n+4} {n+4}" role="img" aria-label="QR code: {e(data)}" '
            f'shape-rendering="crispEdges"><rect x="-2" y="-2" width="{n+4}" height="{n+4}" fill="#fff"/>'
            f'<path d="{d}" fill="#0d0b0a"/></svg>')


STYLE = r"""
/* Layout: full-width dark bands, one reading column (max 72rem), screenshots set in quiet frames.
   Single deliberate dark look, like a night sky; copper taken from the Elikianet logo. */
:root{
  --ink:#0d0b0a; --band:#141110; --raise:#1c1816; --line:#2c2623;
  --text:#f1e9e3; --muted:#a99c93; --copper:#d9946e;--gold:#e9b95a; --copper-2:#f0b896;
  --display:"Sora",system-ui,-apple-system,"Segoe UI",sans-serif;
  --body:"Inter",system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;
  color-scheme:dark;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--ink);color:var(--text);font:400 1.0625rem/1.6 var(--body);-webkit-font-smoothing:antialiased}
img{max-width:100%;height:auto;display:block}
a{color:inherit}
:focus-visible{outline:2px solid var(--copper-2);outline-offset:3px;border-radius:4px}
.wrap{max-width:72rem;margin:0 auto;padding-left:max(20px,env(safe-area-inset-left,0px));padding-right:max(20px,env(safe-area-inset-right,0px))}
.skip{position:absolute;top:0;inset-inline-start:0;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}.skip:focus{width:auto;height:auto;clip-path:none;inset-inline-start:12px;top:12px;z-index:50;background:var(--text);color:var(--ink);padding:8px 12px}
h1,h2,h3{font-family:var(--display);font-weight:600;letter-spacing:-.02em;text-wrap:balance;margin:0}
h2{font-size:clamp(1.9rem,4.2vw,3rem);line-height:1.1}
h3{font-size:1.125rem;letter-spacing:-.005em}
p{margin:0}
.eyebrow{font:600 .75rem/1 var(--display);letter-spacing:.22em;text-transform:uppercase;color:var(--copper)}
.lead{font-size:1.1875rem;color:var(--muted);max-width:40rem}
.muted{color:var(--muted)}

/* header */
body::before{content:"";position:fixed;inset:0 0 auto;height:env(safe-area-inset-top,0px);z-index:30;background:var(--ink)}
.top{position:sticky;top:env(safe-area-inset-top,0px);z-index:20;background:color-mix(in srgb,var(--ink) 82%,transparent);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);border-bottom:1px solid color-mix(in srgb,var(--line) 70%,transparent)}
.top .wrap{display:flex;align-items:center;gap:24px;height:64px;max-width:82rem}
.brand{display:flex;align-items:center;gap:10px;text-decoration:none;font:600 1rem/1 var(--display);letter-spacing:.24em;text-transform:uppercase}
.brand img{width:34px;height:34px}
.menu{display:flex;gap:16px;margin-inline-start:auto;list-style:none;padding:0;margin-block:0}
.menu a{white-space:nowrap;text-decoration:none;font:500 .75rem/1 var(--display);letter-spacing:.09em;text-transform:uppercase;color:var(--muted)}
.menu a:hover{color:var(--text)}
.menu a{position:relative;transition:color .2s}
.menu a[aria-current="true"]{color:var(--gold)}
.menu a[aria-current="true"]::after{content:"";position:absolute;inset-inline:0;bottom:-8px;height:2px;border-radius:2px;background:var(--gold)}
.top-actions{display:flex;align-items:center;gap:14px}
.langs{position:relative}
.top .brand{flex-shrink:0}
.ln-short{display:none}
@media (max-width:1440px){.menu{gap:12px}.ln-long{display:none}.ln-short{display:inline}}
.langs summary{list-style:none;display:inline-flex;align-items:center;gap:8px;min-height:38px;padding:0 12px;border:1px solid var(--line);border-radius:999px;cursor:pointer;font:500 .8125rem/1 var(--display);color:var(--muted);white-space:nowrap}
.langs summary::-webkit-details-marker{display:none}
.langs summary:hover,.langs[open] summary{color:var(--text);border-color:var(--muted)}
.langs ul{position:absolute;top:calc(100% + 8px);inset-inline-end:0;z-index:40;list-style:none;margin:0;padding:8px;min-width:240px;max-height:min(70vh,520px);overflow:auto;background:var(--raise);border:1px solid var(--line);border-radius:14px;box-shadow:0 24px 48px -16px rgba(0,0,0,.8)}
.langs li a{display:block;padding:10px 12px;border-radius:8px;text-decoration:none;color:var(--text);font:500 .9375rem/1.2 var(--body)}
.langs li a:hover{background:var(--line)}
.langs li a[aria-current]{color:var(--copper-2)}
@media (max-width:420px){.langs summary span{display:none}}
[dir="rtl"] *{letter-spacing:0!important}
[lang="am"] .eyebrow,[lang="am"] .btn,[lang="am"] .menu a{letter-spacing:.02em}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:44px;padding:0 22px;border-radius:999px;text-decoration:none;font:600 .8125rem/1 var(--display);letter-spacing:.14em;text-transform:uppercase;border:1px solid var(--text);transition:background .2s,color .2s}
.btn-solid{background:var(--text);color:var(--ink)}
.btn-solid:hover{background:var(--copper-2);border-color:var(--copper-2)}
.btn-ghost{color:var(--text);background:transparent}
.btn-ghost:hover{background:var(--text);color:var(--ink)}
.top .btn{min-height:38px;padding:0 16px;font-size:.75rem;white-space:nowrap}
@media (max-width:1240px){.menu{display:none}.top-actions{margin-inline-start:auto}}
@media (max-width:520px){.top .btn{display:none}}

/* hero */
.hero{position:relative;overflow:hidden;padding-block:clamp(56px,10vw,120px) 0}
.hero::after{content:"";position:absolute;inset:auto -20% -30% -20%;height:70%;background:radial-gradient(50% 50% at 50% 50%,color-mix(in srgb,var(--copper) 26%,transparent),transparent 70%);pointer-events:none}
.hero-mark{width:84px;height:84px;margin-bottom:28px}
.hero h1{font-size:clamp(2.75rem,8.4vw,6.5rem);line-height:.98;letter-spacing:-.035em;max-width:12ch}
.hero .lead{margin-top:24px}
.cta{display:flex;flex-wrap:wrap;gap:12px;margin-top:36px}
.shot.hero-shot{position:relative;z-index:1;margin-top:clamp(48px,7vw,88px)}

/* screenshot frames */
.shot{margin:0}
.shot .frame{border-radius:14px;overflow:hidden;border:1px solid var(--line);background:#fff;box-shadow:0 40px 80px -30px rgba(0,0,0,.8),0 0 0 6px color-mix(in srgb,var(--raise) 80%,transparent)}
.shot figcaption{margin-top:14px;font-size:.8125rem;color:var(--muted)}
.phone .frame{border-radius:34px;border:8px solid #050404;max-width:300px}

/* sections */
section{padding-block:clamp(72px,11vw,140px)}
.band{background:var(--band);border-block:1px solid var(--line)}
.head{display:grid;gap:18px;max-width:46rem;margin-bottom:clamp(40px,6vw,64px)}

.mission h2{font-size:clamp(1.9rem,4.6vw,3.4rem);max-width:22ch}
.mission .body{display:grid;grid-template-columns:1fr 1fr;gap:clamp(24px,5vw,72px);margin-top:40px}
.mission .note{border-inline-start:2px solid var(--copper);padding-inline-start:20px;color:var(--text)}
@media (max-width:760px){.mission .body{grid-template-columns:1fr}}
.mission .name{display:grid;grid-template-columns:auto minmax(0,1fr);gap:clamp(20px,4vw,56px);align-items:center;margin-top:clamp(48px,7vw,80px);padding-top:clamp(32px,5vw,48px);border-top:1px solid var(--line)}
.mission .word{font:600 clamp(3rem,9vw,6.5rem)/1 var(--display);letter-spacing:-.04em;background:linear-gradient(180deg,var(--copper-2),var(--copper));-webkit-background-clip:text;background-clip:text;color:transparent}
.mission .name h3{margin-bottom:8px}
@media (max-width:640px){.mission .name{grid-template-columns:1fr}}
.tagline{padding-block:clamp(64px,10vw,120px);text-align:center}
.tagline p{font:600 clamp(1.6rem,4.4vw,3.2rem)/1.15 var(--display);letter-spacing:-.025em;text-wrap:balance;max-width:24ch;margin:0 auto}

.split{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr);gap:clamp(32px,6vw,88px);align-items:start}
.split.flip{grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr)}
@media (max-width:860px){.split,.split.flip{grid-template-columns:1fr}}
.items{display:grid;gap:28px;list-style:none;padding:0;margin:0}
.items li{display:grid;gap:6px;padding-top:22px;border-top:1px solid var(--line)}
.items p{color:var(--muted)}
.direction{margin-top:clamp(56px,8vw,96px);display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.4fr);gap:clamp(24px,5vw,72px);padding:clamp(28px,4vw,48px);border:1px solid var(--line);border-radius:20px;background:var(--raise)}
.direction h3{font-size:clamp(1.4rem,2.6vw,1.9rem)}
.links{display:flex;flex-wrap:wrap;gap:8px;margin-top:20px;padding:0;list-style:none}
.links li{font:500 .8125rem/1 var(--display);letter-spacing:.04em;padding:10px 14px;border-radius:999px;border:1px solid var(--line);color:var(--copper-2)}
@media (max-width:760px){.direction{grid-template-columns:1fr}}

.duo{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:24px;margin-top:clamp(40px,6vw,64px);align-items:start}
@media (max-width:760px){.duo{grid-template-columns:1fr}}
.cols2{display:grid;grid-template-columns:1fr 1fr;gap:28px 48px}
@media (max-width:640px){.cols2{grid-template-columns:1fr}}

.pages-head{display:grid;gap:8px;max-width:40rem;margin-top:clamp(48px,7vw,80px)}
.duo.pages{margin-top:28px;grid-template-columns:minmax(0,1fr) minmax(0,1fr)}
@media (max-width:760px){.duo.pages{grid-template-columns:1fr}}
a.frame{display:block;transition:transform .2s}
a.frame:hover{transform:translateY(-3px)}
.page-link{display:inline-flex;gap:6px;margin-top:10px;font:600 .875rem/1.3 var(--display);letter-spacing:.02em;color:var(--copper-2);text-decoration:none}
.page-link:hover{text-decoration:underline;text-underline-offset:4px}

/* Name It! */
.nameit{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr);gap:clamp(32px,5vw,64px);align-items:center}
@media (max-width:900px){.nameit{grid-template-columns:1fr}}
.nameit-text{display:grid;gap:22px;justify-items:start;min-width:0}
.nameit-brand{display:flex;align-items:center;gap:16px}
.nameit-brand img{width:64px;height:64px;border-radius:50%;flex:none}
.nameit-name{font-size:clamp(1.8rem,3.4vw,2.4rem);letter-spacing:-.03em}
.nameit-name .it{background:linear-gradient(180deg,#ffd23f,#f7941d);-webkit-background-clip:text;background-clip:text;color:transparent}
.nameit-tag{color:var(--copper-2);font:500 .9375rem/1.3 var(--display);margin-top:4px}
.ticks{list-style:none;padding:0;margin:0;display:grid;gap:10px}
.ticks li{position:relative;padding-inline-start:24px}
.ticks li::before{content:"";position:absolute;inset-inline-start:2px;top:.55em;width:9px;height:9px;border-radius:50%;background:linear-gradient(180deg,#ffd23f,#f7941d)}
.video-shot .frame{background:#05070d;position:relative}
.sound-btn{position:absolute;top:12px;inset-inline-end:12px;display:inline-flex;align-items:center;gap:8px;min-height:40px;padding:0 16px;border-radius:999px;border:0;background:var(--text);color:var(--ink);font:600 .8125rem/1 var(--display);letter-spacing:.04em;cursor:pointer;box-shadow:0 8px 24px -8px rgba(0,0,0,.8)}
.sound-btn:hover{background:var(--copper-2)}
.video-shot video{display:block;width:100%;height:auto;background:#05070d}
.shot figcaption .note{display:inline-block;margin-inline-start:6px;opacity:.75}
.learn-more{margin-top:clamp(48px,7vw,80px);max-width:40rem}

/* EcoPharm */
.eco-head{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:clamp(24px,5vw,72px);align-items:end;margin-bottom:clamp(40px,6vw,64px)}
@media (max-width:860px){.eco-head{grid-template-columns:1fr}}
.eco-sub{font:500 clamp(1.05rem,2vw,1.25rem)/1.3 var(--display);color:var(--copper-2)}
.status{display:inline-block;margin-inline-start:10px;padding:5px 10px;border-radius:999px;border:1px solid var(--line);color:var(--muted);letter-spacing:.14em;font-size:.6875rem;vertical-align:middle}
.eco-grid{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px}
@media (max-width:1000px){.eco-grid{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:560px){.eco-grid{grid-template-columns:1fr}}
.eco-grid li{display:grid;gap:8px;align-content:start;padding:24px;border:1px solid var(--line);border-radius:18px;background:var(--raise)}
.eco-grid p{color:var(--muted);font-size:.975rem}
.eco-note{margin-top:28px;color:var(--muted);font-size:.9375rem;max-width:46rem;border-inline-start:2px solid var(--copper);padding-inline-start:16px}
/* EliSA: navy glow taken from the EliSA T-shirt, copper from the logo */
.elisa-sec{position:relative;overflow:hidden;background:radial-gradient(55% 60% at 100% 0%,rgba(36,78,160,.30),transparent 70%),radial-gradient(45% 50% at 0% 100%,color-mix(in srgb,var(--copper) 14%,transparent),transparent 70%),var(--ink)}
.elisa{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:clamp(32px,5vw,64px);align-items:center}
@media (max-width:900px){.elisa{grid-template-columns:1fr}}
.elisa-text{display:grid;gap:22px;justify-items:start;min-width:0}
.elisa-brand{display:flex;align-items:center;gap:16px}
.elisa-brand img{width:72px;height:72px;border-radius:50%;flex:none;background:#fff;box-shadow:0 0 0 3px color-mix(in srgb,var(--copper) 45%,transparent)}
.elisa-name{font-size:clamp(2.4rem,5vw,3.4rem);line-height:1;letter-spacing:-.03em}
.elisa-name .sa{background:linear-gradient(180deg,var(--copper-2),var(--copper));-webkit-background-clip:text;background-clip:text;color:transparent}
.elisa-full{margin-top:6px;font:600 .72rem/1.3 var(--display);letter-spacing:.2em;text-transform:uppercase;color:#9fb6e6}
.elisa-slogan{font:600 clamp(1.4rem,2.8vw,1.9rem)/1.2 var(--display);letter-spacing:-.02em;text-wrap:balance}
.elisa-slogan .lead-word{color:var(--copper-2)}
.elisa-ticks li::before{background:linear-gradient(180deg,var(--copper-2),var(--copper))}
.elisa-where{display:flex;gap:8px;align-items:flex-start;color:var(--copper-2);font:500 .9375rem/1.4 var(--display)}
.elisa-where svg{flex:none;margin-top:1px}
.elisa-shot .frame{display:block;border-color:color-mix(in srgb,#244ea0 50%,var(--line))}
.pillars{list-style:none;padding:0;margin:clamp(48px,7vw,80px) 0 0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px}
@media (max-width:1000px){.pillars{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:560px){.pillars{grid-template-columns:1fr}}
.pillars li{display:grid;gap:10px;align-content:start;padding:24px;border:1px solid var(--line);border-radius:18px;background:color-mix(in srgb,var(--raise) 88%,#244ea0)}
.pillars p{color:var(--muted);font-size:.975rem}
.pillar-icon{display:grid;place-items:center;width:52px;height:52px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#2f5fb8,#15336e);color:#fff;box-shadow:0 0 0 3px color-mix(in srgb,#2f5fb8 30%,transparent);margin-bottom:4px}
.pillar-icon .warm{color:#f6b49a}
.who-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}
@media (max-width:900px){.who-grid{grid-template-columns:1fr}}
.who-card{border:1px solid var(--line);border-radius:18px;padding:28px;background:var(--raise)}
.who-card h3{margin-bottom:16px}
.who-card ul{list-style:none;padding:0;margin:0;display:grid;gap:8px;color:var(--muted);font-size:.975rem}
.who-everyone{display:grid;grid-template-columns:auto minmax(0,1fr);gap:8px 32px;align-items:baseline;padding:28px;border:1px solid var(--line);border-radius:18px;margin-bottom:20px}
@media (max-width:640px){.who-everyone{grid-template-columns:1fr}}

.where{width:100%;border-collapse:collapse;font-size:1.0625rem}
.where td{padding:18px 0;border-top:1px solid var(--line)}
.where tr:last-child td{border-bottom:1px solid var(--line)}
.where td:first-child{font-family:var(--display);font-weight:600;letter-spacing:-.01em}
.where td:last-child{color:var(--muted);text-align:end}

.team{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px}
@media (max-width:700px){.team{grid-template-columns:1fr}}
.person{display:grid;grid-template-columns:auto minmax(0,1fr);gap:20px;align-items:start;padding:28px;border:1px solid var(--line);border-radius:18px}
.avatar{width:96px;height:96px;object-fit:cover;border:2px solid var(--copper);border-radius:50%;display:grid;place-items:center;font:600 1.25rem/1 var(--display);color:var(--ink);background:linear-gradient(135deg,var(--copper-2),var(--copper))}
.person .role{color:var(--copper-2);font-size:.9375rem;margin:4px 0 10px}
.person .role+p{color:var(--muted);font-size:.975rem}
.person-side{display:grid;justify-items:center;gap:14px;width:150px}
.person-main{min-width:0}
.cred{box-sizing:border-box;max-width:100%;display:flex;flex-direction:column;align-items:center;gap:6px;margin:0;padding:10px 12px;width:100%;border-radius:14px;border:1px solid color-mix(in srgb,var(--copper) 55%,transparent);background:color-mix(in srgb,var(--copper) 8%,transparent);color:var(--copper-2);font:500 .75rem/1.3 var(--display);letter-spacing:.02em;text-align:center}
.cred svg{flex:none}
.cred-line{display:block;max-width:100%;overflow-wrap:anywhere;text-wrap:balance}
@media (max-width:520px){.person{grid-template-columns:1fr;gap:18px}.person-side{width:150px}}
.profiles{display:flex;gap:10px;margin-top:16px}
.prof{display:grid;place-items:center;width:40px;height:40px;border-radius:10px;transition:transform .15s,box-shadow .15s}
.prof:hover{transform:translateY(-2px);box-shadow:0 6px 16px -6px rgba(0,0,0,.8)}
.prof-li{background:#0a66c2;color:#fff}
.prof-el{overflow:hidden}.prof-el img{width:40px;height:40px;display:block}

.contact{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,.7fr);gap:clamp(32px,6vw,80px)}
@media (max-width:820px){.contact{grid-template-columns:1fr}}
.mail{list-style:none;padding:0;margin:0}
.mail li{display:flex;flex-wrap:wrap;align-items:center;gap:6px 16px;padding:20px 0;border-top:1px solid var(--line)}
.mail li:last-child{border-bottom:1px solid var(--line)}
.mail .who{flex:1 1 100%;font-size:.8125rem;color:var(--muted);letter-spacing:.02em}
.mail a{font:500 clamp(1.05rem,2.4vw,1.375rem)/1.3 var(--display);text-decoration:none;overflow-wrap:anywhere;min-width:0}
.mail a:hover{color:var(--copper-2)}
.copy{margin-inline-start:auto;background:none;border:1px solid var(--line);color:var(--muted);border-radius:999px;padding:6px 12px;font:500 .75rem/1 var(--display);letter-spacing:.08em;cursor:pointer}
.copy:hover{color:var(--text);border-color:var(--muted)}
.qr{border:1px solid var(--line);border-radius:18px;padding:28px;background:var(--raise);display:grid;gap:14px;justify-items:start;align-content:start}
.qr-code{width:180px;height:180px;border-radius:10px}
.qr-btn{margin-top:4px}
.qr .url{font:500 .875rem/1 var(--display);color:var(--copper-2);letter-spacing:.04em}
.social{display:flex;flex-wrap:wrap;gap:10px;margin-top:40px;align-items:center}
.social .label{font:600 .75rem/1 var(--display);letter-spacing:.22em;text-transform:uppercase;color:var(--muted);margin-right:8px}
.social .s{display:inline-flex;align-items:center;gap:10px;padding:10px 16px;border-radius:999px;border:1px solid var(--line);font:500 .875rem/1 var(--display);text-decoration:none}
.social .s small{color:var(--muted);font-size:.75rem}
.insta{margin-top:24px;border:1px dashed var(--line);border-radius:18px;padding:28px;display:grid;gap:8px}

footer{padding-block:48px;border-top:1px solid var(--line);color:var(--muted);font-size:.875rem}
footer .wrap{display:flex;flex-wrap:wrap;gap:16px 32px;align-items:center}
footer .brand{color:var(--text)}
footer nav{display:flex;gap:20px;margin-inline-start:auto}
footer a{text-decoration:none}footer a:hover{color:var(--text)}

@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}*{transition:none!important}}
"""

SCRIPT = r"""
/* Gold highlight on the menu item of the section being read. */
(function(){
  var links=[].slice.call(document.querySelectorAll('.menu a[href^="#"]'));
  var secs=links.map(function(a){return document.getElementById(a.getAttribute('href').slice(1));});
  if(!links.length) return;
  var ticking=false;
  function update(){
    ticking=false;
    var line=window.innerHeight*0.35, cur=-1;
    for(var i=0;i<secs.length;i++){ if(secs[i] && secs[i].getBoundingClientRect().top<=line) cur=i; }
    if(window.innerHeight+window.scrollY>=document.documentElement.scrollHeight-4) cur=secs.length-1;
    links.forEach(function(a,i){ if(i===cur) a.setAttribute('aria-current','true'); else a.removeAttribute('aria-current'); });
  }
  window.addEventListener('scroll',function(){ if(!ticking){ticking=true;requestAnimationFrame(update);} },{passive:true});
  window.addEventListener('resize',update);
  update();
})();
document.querySelectorAll('.copy').forEach(function(b){
  b.addEventListener('click',function(){
    var t=b.getAttribute('data-copy'),done=function(){var o=b.textContent;b.textContent=b.getAttribute('data-done');setTimeout(function(){b.textContent=o},1600)};
    try{navigator.clipboard.writeText(t).then(done,function(){sel(b)})}catch(x){sel(b)}
  });
});
(function(){
  var v=document.getElementById('nameit-video');if(!v||!('IntersectionObserver' in window))return;
  var c=navigator.connection||{};if(c.saveData){v.removeAttribute('autoplay');v.preload='none';return}
  var btn=document.getElementById('nameit-sound');
  if(btn){
    var lblOn=btn.getAttribute('data-sound'),lblOff=btn.getAttribute('data-silence');
    var svgOn='M3 9v6h4l5 5V4L7 9H3zm13.5 3A4.5 4.5 0 0 0 14 7.97v8.05A4.5 4.5 0 0 0 16.5 12zM14 3.23v2.06a7 7 0 0 1 0 13.42v2.06A9 9 0 0 0 14 3.23z';
    var svgOff='M3 9v6h4l5 5V4L7 9H3zm13.83 3L19 9.83 17.17 8l-2.17 2.17L12.83 8 11 9.83 13.17 12 11 14.17l1.83 1.83L15 13.83 17.17 16 19 14.17 16.83 12z';
    function sync(){var m=v.muted;btn.querySelector('path').setAttribute('d',m?svgOn:svgOff);btn.querySelector('span').textContent=m?lblOn:lblOff;btn.hidden=false}
    sync();
    btn.addEventListener('click',function(){v.muted=!v.muted;sync()});
    v.addEventListener('volumechange',sync);
  }
  new IntersectionObserver(function(es){es.forEach(function(e){
    if(e.isIntersecting){if(v.paused){var p=v.play();if(p&&p.catch)p.catch(function(){})}}
    else if(!v.paused){v.pause()}
  })},{threshold:.3}).observe(v);
})();
document.addEventListener('click',function(ev){document.querySelectorAll('details.langs[open]').forEach(function(d){if(!d.contains(ev.target))d.removeAttribute('open')})});
function sel(b){var a=b.parentNode.querySelector('a');var r=document.createRange();r.selectNodeContents(a);var s=getSelection();s.removeAllRanges();s.addRange(r)}
"""


def initials(name):
    return "".join(p[0] for p in name.split()[:2])


def jsonld(t, page_url):
    org = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "Organization", "@id": SITE_URL + "/#org", "name": "Elikianet", "url": SITE_URL + "/",
             "logo": SITE_URL + "/assets/logo-512.png", "email": "support@elikianet.com",
             "description": T["en"]["description"],
             "slogan": "Medicine within reach.",
             "founder": {"@type": "Person", "name": "Grady Mukubwa", "jobTitle": "Founder",
                         "email": "grady.mukubwa@elikianet.com",
                         "alumniOf": {"@type": "CollegeOrUniversity", "name": "University of Kinshasa"},
                         "hasCredential": {"@type": "EducationalOccupationalCredential", "credentialCategory": "license",
                                           "name": "Registered pharmacist, CNOP no. 2418/18",
                                           "recognizedBy": {"@type": "Organization", "name": "Conseil National de l'Ordre des Pharmaciens (DR Congo)"}},
                         "sameAs": [u for u in TEAM_LINKS["Grady Mukubwa"].values() if u]},
             "employee": [{"@type": "Person", "name": "Eunice Ngomba",
                           "jobTitle": "Local Implementation Manager", "workLocation": "Kinshasa, DR Congo",
                           "sameAs": [u for u in TEAM_LINKS["Eunice Ngomba"].values() if u]},
                          {"@type": "Person", "name": "Sreyashi Elluri",
                           "jobTitle": "EliSA Officer, UT Dallas, and Name It! Lead", "workLocation": "Dallas, Texas, United States",
                           "sameAs": [u for u in TEAM_LINKS["Sreyashi Elluri"].values() if u]}],
             "areaServed": ["DR Congo", "United States"],
             "knowsAbout": ["Medicine access", "Pharmacy", "Healthcare professional network", "Health education", "EliSA (Elikianet Student Ambassador)", "Student ambassador program"],
             "contactPoint": [{"@type": "ContactPoint", "contactType": "customer support",
                               "email": "support@elikianet.com", "availableLanguage": ["English", "French"]}],
             "sameAs": [u for u in SOCIAL.values() if u] + [APP_URL, PAGE_ELIKIANET]},
            {"@type": "WebSite", "@id": SITE_URL + "/#site", "url": SITE_URL + "/", "name": "Elikianet",
             "inLanguage": [c for c, *_ in LANGS], "publisher": {"@id": SITE_URL + "/#org"}},
            {"@type": "WebPage", "url": page_url, "name": t["title"], "description": t["description"],
             "inLanguage": t["html_lang"], "isPartOf": {"@id": SITE_URL + "/#site"}},
        ],
    }
    return '<script type="application/ld+json">' + json.dumps(org, ensure_ascii=False) + "</script>"


def page_path(code):
    return "/" if code == "en" else f"/{code}/"


def head(lang, a):
    t = T[lang]
    page_url = SITE_URL + page_path(lang)
    alternates = "\n".join(f'<link rel="alternate" hreflang="{c}" href="{SITE_URL}{page_path(c)}">' for c, *_ in LANGS)
    extra_font = (f'\n<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family={SCRIPT_FONT[lang]}&display=swap">'
                  f'<style>:root{{--display:{SCRIPT_FAMILY[lang]},"Sora",system-ui,sans-serif;--body:{SCRIPT_FAMILY[lang]},"Inter",system-ui,sans-serif}}</style>'
                  if lang in SCRIPT_FONT else "")
    return f"""<title>{e(t['title'])}</title>
<meta name="description" content="{e(t['description'])}">
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="canonical" href="{page_url}">
{alternates}
<link rel="alternate" hreflang="x-default" href="{SITE_URL}/">
<meta name="theme-color" content="#0d0b0a">
<link rel="icon" type="image/png" href="{a}favicon.png">
<link rel="apple-touch-icon" href="{a}apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Elikianet">
<meta property="og:locale" content="{t['og_locale']}">
<meta property="og:title" content="{e(t['title'])}">
<meta property="og:description" content="{e(t['description'])}">
<meta property="og:url" content="{page_url}">
<meta property="og:image" content="{SITE_URL}/assets/og-image.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(t['title'])}">
<meta name="twitter:description" content="{e(t['description'])}">
<meta name="twitter:image" content="{SITE_URL}/assets/og-image.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Sora:wght@500;600&display=swap">
{jsonld(t, page_url)}
<style>{STYLE}</style>{extra_font}"""


def shot(name, lang):
    """Screenshot in the page's language when one exists (src/assets/<name>-<code>.webp, same size as
    the English one), otherwise the English <name>.webp."""
    f = f"{name}-{lang}.webp"
    return f if os.path.exists(os.path.join(HERE, "src", "assets", f)) else name + ".webp"


# Heights of language copies whose size differs from the English screenshot.
SHOT_HEIGHT = {"shot-pharmacy-fr.webp": 1148, "shot-welcome-fr.webp": 780}


def video_file(lang):
    """Name It! demo in the page's language when one exists (src/assets/name-it-demo-<code>.mp4)."""
    f = f"name-it-demo-{lang}.mp4"
    return f if os.path.exists(os.path.join(HERE, "src", "assets", f)) else "name-it-demo.mp4"


def ver(name):
    """'?v=' + a short fingerprint of src/assets/<name>. Files under /assets/ are cached for a year
    (dist/_headers), so a replaced file with the same name would keep showing the old one; the
    fingerprint changes whenever the file does, which makes browsers and Cloudflare fetch the new one."""
    with open(os.path.join(HERE, "src", "assets", name), "rb") as fh:
        return "?v=" + hashlib.md5(fh.read()).hexdigest()[:8]


# Width and height of each Name It! video (a language copy, name-it-demo-<code>.mp4, needs its own entry).
VIDEO_SIZE = {"name-it-demo.mp4": (1280, 720)}


def elisa_image(lang):
    """EliSA T-shirt artwork in the page's language when one exists (elisa-shirts-<code>.webp)."""
    return "elisa-shirts" + ("-" + lang if os.path.exists(os.path.join(HERE, "src", "assets", f"elisa-shirts-{lang}.webp")) else "")


# The four EliSA pillars, drawn like the round icons on the T-shirt.
PILLAR_ICONS = [
    '<svg viewBox="0 0 24 24" width="26" height="26" aria-hidden="true"><g fill="currentColor"><circle cx="12" cy="7.5" r="3"/><circle cx="5.5" cy="9" r="2.3"/><circle cx="18.5" cy="9" r="2.3"/><path d="M6.5 19v-2.2c0-3 2.5-5.3 5.5-5.3s5.5 2.3 5.5 5.3V19z"/><path d="M1.5 18v-1.6c0-2.1 1.7-3.8 3.9-3.8.6 0 1.1.1 1.6.3-.9 1.1-1.5 2.5-1.5 4V18zM22.5 18v-1.6c0-2.1-1.7-3.8-3.9-3.8-.6 0-1.1.1-1.6.3.9 1.1 1.5 2.5 1.5 4V18z"/></g></svg>',
    '<svg viewBox="0 0 24 24" width="26" height="26" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round" d="M12 6.5C10 5 7 4.6 3 5v13c4-.4 7 0 9 1.5 2-1.5 5-1.9 9-1.5V5c-4-.4-7 0-9 1.5zM12 6.5v13"/></svg>',
    '<svg class="warm" viewBox="0 0 24 24" width="26" height="26" aria-hidden="true"><path fill="currentColor" d="M12 20.5s-8-4.9-8-10.6C4 7 6.1 5 8.6 5c1.5 0 2.7.7 3.4 1.8C12.7 5.7 13.9 5 15.4 5 17.9 5 20 7 20 9.9c0 5.7-8 10.6-8 10.6z"/></svg>',
    '<svg class="warm" viewBox="0 0 24 24" width="26" height="26" aria-hidden="true"><path fill="currentColor" d="m12 3 2.7 5.6 6.1.8-4.5 4.2 1.1 6.1L12 16.8l-5.4 2.9 1.1-6.1-4.5-4.2 6.1-.8z"/></svg>',
]


def welcome_shot(lang):
    return shot("shot-welcome", lang)


def body(lang, a, hrefs):
    t = T[lang]
    li = lambda xs: "".join(f"<li>{e(x)}</li>" for x in xs)
    items = lambda xs: "".join(f"<li><h3>{e(h)}</h3><p>{e(p)}</p></li>" for h, p in xs)
    links = DIR_LINKS[lang]
    globe = ('<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="1.6" d="M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18zm-9 9h18M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3z"/></svg>')
    picker = (f'<details class="langs"><summary aria-label="{e(t["aria_language"])}">{globe}<span class="ln-long">{e(LANG_INFO[lang]["name"])}</span><span class="ln-short" aria-hidden="true">{e(lang.split("-")[0].upper())}</span></summary><ul>'
              + "".join(f'<li><a href="{hrefs[c]}" hreflang="{c}" lang="{c}" dir="{LANG_INFO[c]["dir"]}"'
                        + (' aria-current="true"' if c == lang else "") + f'>{e(n)}</a></li>' for c, n, *_ in LANGS)
              + '</ul></details>')
    nav = "".join(f'<li><a href="#{i}">{e(l)}</a></li>' for i, l in t["nav"])
    where = "".join(f"<tr><td>{e(c)}</td><td>{e(s)}</td></tr>" for c, s in t["where_rows"])
    photos = {"Grady Mukubwa": "team-grady.webp", "Eunice Ngomba": "team-eunice.webp", "Sreyashi Elluri": "team-sreyashi-2.webp"}
    face = lambda n: (f'<img class="avatar" src="{a}{photos[n]}" alt="{e(n)}" width="120" height="120" loading="lazy">' if n in photos
                      else f'<div class="avatar" aria-hidden="true">{initials(n)}</div>')
    shield = ('<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><path fill="currentColor" d="M12 2 4 5v6c0 5 3.4 9.7 8 11 4.6-1.3 8-6 8-11V5l-8-3zm-1.2 14.2-3.5-3.5 1.4-1.4 2.1 2.1 4.9-4.9 1.4 1.4-6.3 6.3z"/></svg>')
    cred = lambda n: (f'<p class="cred">{shield}<span>' + "".join(f'<span class="cred-line">{e(x)}</span>' for x in t["credentials"][n].split(" · ")) + '</span></p>' if n in t.get("credentials", {}) else "")
    def profiles(n):
        p = TEAM_LINKS.get(n)
        if not p: return ""
        li_svg = ('<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path fill="currentColor" d="M20.45 20.45h-3.56v-5.57c0-1.33-.02-3.04-1.85-3.04-1.85 0-2.14 1.45-2.14 2.94v5.67H9.35V9h3.41v1.56h.05c.48-.9 1.64-1.85 3.37-1.85 3.6 0 4.27 2.37 4.27 5.46v6.28zM5.34 7.43a2.06 2.06 0 1 1 0-4.13 2.06 2.06 0 0 1 0 4.13zM7.12 20.45H3.56V9h3.56v11.45zM22.22 0H1.77C.79 0 0 .77 0 1.73v20.54C0 23.23.79 24 1.77 24h20.45c.98 0 1.78-.77 1.78-1.73V1.73C24 .77 23.2 0 22.22 0z"/></svg>')
        return ('<div class="profiles">'
                + (f'<a class="prof prof-li" href="{p["linkedin"]}" rel="noopener" target="_blank" aria-label="{e(n)} {e(t["on_linkedin"])}" title="LinkedIn">{li_svg}</a>' if p.get("linkedin") else "")
                + (f'<a class="prof prof-el" href="{p["elikianet"]}" rel="noopener" target="_blank" aria-label="{e(n)} {e(t["on_elikianet"])}" title="Elikianet"><img src="{a}icon-elikianet.webp" alt="" width="40" height="40"></a>' if p.get("elikianet") else "")
                + '</div>')
    team = "".join(f'<article class="person"><div class="person-side">{face(n)}{cred(n)}</div><div class="person-main"><h3>{e(n)}</h3><p class="role">{e(r)}</p><p>{e(b)}</p>{profiles(n)}</div></article>' for n, r, b in t["team"])
    mails = "".join(f'<li><span class="who">{e(w)}</span><a href="mailto:{m}">{m}</a><button type="button" class="copy" data-copy="{m}" data-done="{e(t["copied"])}">{e(t["copy"])}</button></li>' for w, m in t["contacts"])
    social_links = "".join(f'<a class="s" href="{e(u)}" rel="noopener">{n}</a>' for n, u in SOCIAL.items() if u)
    social = f'<div class="social"><span class="label">{e(t["social_title"])}</span>{social_links}</div>' if social_links else ""
    insta = (f'<div class="insta"><h3>{e(t["insta_title"])}</h3><p class="muted">{e(t["insta_body"])}</p></div>'
             if SHOW_INSTAGRAM_FEED else "")
    first, _, rest = t["elisa_slogan"].partition(", ")
    slogan = f'<span class="lead-word">{e(first)},</span> {e(rest)}' if rest else e(first)
    pillars = "".join(f'<li><span class="pillar-icon">{icon}</span><h3>{e(h)}</h3><p>{e(p)}</p></li>' for icon, (h, p) in zip(PILLAR_ICONS, t["elisa_pillars"]))
    return f"""<a class="skip" href="#main">{e(t['skip'])}</a>
<header class="top"><div class="wrap">
  <a class="brand" href="#top" aria-label="Elikianet"><img src="{a}logo-160.webp" alt="" width="34" height="34">Elikianet</a>
  <nav aria-label="{e(t['aria_main_nav'])}"><ul class="menu">{nav}</ul></nav>
  <div class="top-actions">{picker}
  <a class="btn btn-solid" href="{APP_URL}">{e(t['open_app'])}</a></div>
</div></header>

<main id="main">
<section class="hero" id="top"><div class="wrap">
  <img class="hero-mark" src="{a}logo-160.webp" alt="{e(t['logo_alt'])}" width="84" height="84">
  <p class="eyebrow">{e(t['hero_eyebrow'])}</p>
  <h1 style="margin-top:18px">{e(t['hero_title'])}</h1>
  <p class="lead">{e(t['hero_lead'])}</p>
  <div class="cta"><a class="btn btn-solid" href="{APP_URL}">{e(t['hero_cta'])}</a><a class="btn btn-ghost" href="#mission">{e(t['hero_cta2'])}</a></div>
  <figure class="shot hero-shot"><div class="frame"><img src="{a}{welcome_shot(lang)}" width="1535" height="{SHOT_HEIGHT.get(welcome_shot(lang), 814)}" alt="{e(t['hero_caption'])}" fetchpriority="high"></div><figcaption>{e(t['hero_caption'])}</figcaption></figure>
</div></section>

<section class="mission band" id="mission"><div class="wrap">
  <p class="eyebrow">{e(t['mission_eyebrow'])}</p>
  <h2 style="margin-top:18px">{e(t['mission_title'])}</h2>
  <div class="body"><p class="lead">{e(t['mission_body'])}</p><p class="note">{e(t['mission_note'])}</p></div>
  <div class="name"><p class="word" lang="ln">Elikia</p><div><h3>{e(t['name_title'])}</h3><p class="muted">{e(t['name_body'])}</p></div></div>
</div></section>

<section id="pharmacies"><div class="wrap">
  <div class="head"><p class="eyebrow">{e(t['ph_eyebrow'])}</p><h2>{e(t['ph_title'])}</h2></div>
  <div class="split">
    <ul class="items">{items(t['ph_items'])}</ul>
    <figure class="shot phone"><div class="frame"><img src="{a}{shot("shot-pharmacy", lang)}" width="600" height="{SHOT_HEIGHT.get(shot("shot-pharmacy", lang), 1298)}" alt="{e(t['ph_caption'])}" loading="lazy"></div><figcaption>{e(t['ph_caption'])}</figcaption></figure>
  </div>
  <div class="direction"><h3>{e(t['dir_title'])}</h3><div><p class="muted">{e(t['dir_body'])}</p><ul class="links">{li(links)}</ul></div></div>
</div></section>

<section class="band" id="network"><div class="wrap">
  <div class="head"><p class="eyebrow">{e(t['net_eyebrow'])}</p><h2>{e(t['net_title'])}</h2><p class="lead">{e(t['net_lead'])}</p></div>
  <ul class="items cols2">{items(t['net_items'])}</ul>
  <div class="pages-head"><h3>{e(t['pages_title'])}</h3><p class="muted">{e(t['pages_body'])}</p></div>
  <div class="duo pages">
    <figure class="shot"><a class="frame" href="{PAGE_ELIKIANET}" rel="noopener"><img src="{a}{shot("shot-page-elikianet", lang)}" width="952" height="706" alt="{e(t['net_cap1'])}" loading="lazy"></a><figcaption>{e(t['net_cap1'])}</figcaption><a class="page-link" href="{PAGE_ELIKIANET}" rel="noopener">{e(t['visit_elikianet'])} <span aria-hidden="true">→</span></a></figure>
    <figure class="shot"><a class="frame" href="{PAGE_NAMEIT}" rel="noopener"><img src="{a}{shot("shot-page-nameit", lang)}" width="1276" height="946" alt="{e(t['net_cap2'])}" loading="lazy"></a><figcaption>{e(t['net_cap2'])}</figcaption><a class="page-link" href="{PAGE_NAMEIT}" rel="noopener">{e(t['visit_nameit'])} <span aria-hidden="true">→</span></a></figure>
  </div>
</div></section>

<section id="nameit"><div class="wrap">
  <div class="head"><p class="eyebrow">{e(t['learn_eyebrow'])}</p><h2>{e(t['learn_title'])}</h2></div>
  <div class="nameit">
    <div class="nameit-text">
      <div class="nameit-brand"><img src="{a}name-it-logo-160.webp" alt="{e(t['nameit_logo_alt'])}" width="64" height="64"><div><h3 class="nameit-name" lang="en">Name <span class="it">It!</span></h3><p class="nameit-tag">{e(t['nameit_tag'])}</p></div></div>
      <p class="muted">{e(t['nameit_body'])}</p>
      <ul class="ticks">{li(t['nameit_points'])}</ul>
      <a class="btn btn-solid" href="{PAGE_NAMEIT}" rel="noopener">{e(t['visit_nameit'])}</a>
    </div>
    <figure class="shot video-shot"><div class="frame"><video id="nameit-video" autoplay muted loop playsinline preload="metadata" poster="{a}{shot("name-it-poster", lang)}{ver(shot("name-it-poster", lang))}" width="{VIDEO_SIZE[video_file(lang)][0]}" height="{VIDEO_SIZE[video_file(lang)][1]}" style="aspect-ratio:{VIDEO_SIZE[video_file(lang)][0]}/{VIDEO_SIZE[video_file(lang)][1]}" aria-label="{e(t['nameit_caption'])}"><source src="{a}{video_file(lang)}{ver(video_file(lang))}" type="video/mp4"></video><button type="button" class="sound-btn" id="nameit-sound" hidden data-sound="{e(t['tap_sound'])}" data-silence="{e(t['tap_silence'])}"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path fill="currentColor" d="M3 9v6h4l5 5V4L7 9H3zm13.5 3A4.5 4.5 0 0 0 14 7.97v8.05A4.5 4.5 0 0 0 16.5 12zM14 3.23v2.06a7 7 0 0 1 0 13.42v2.06A9 9 0 0 0 14 3.23z"/></svg><span>{e(t['tap_sound'])}</span></button></div><figcaption>{e(t['nameit_caption'])} <span class="note">{e(t['video_note'])}</span></figcaption></figure>
  </div>
  <ul class="items learn-more">{items(t['learn_items'])}</ul>
</div></section>

<section class="band" id="ecopharm"><div class="wrap">
  <div class="eco-head">
    <div class="head" style="margin:0"><p class="eyebrow">{e(t['eco_eyebrow'])} <span class="status">{e(t['eco_status'])}</span></p><h2>{e(t['eco_title'])}</h2><p class="eco-sub">{e(t['eco_sub'])}</p></div>
    <p class="lead">{e(t['eco_body'])}</p>
  </div>
  <ul class="eco-grid">{"".join(f'<li><h3>{e(h)}</h3><p>{e(p)}</p></li>' for h, p in t['eco_items'])}</ul>
  <p class="eco-note">{e(t['eco_note'])}</p>
</div></section>

<section class="elisa-sec" id="elisa"><div class="wrap">
  <div class="elisa">
    <div class="elisa-text">
      <p class="eyebrow">{e(t['elisa_eyebrow'])} <span class="status">{e(t['elisa_status'])}</span></p>
      <div class="elisa-brand"><img src="{a}elisa-logo-160.webp" alt="{e(t['elisa_logo_alt'])}" width="72" height="72" loading="lazy"><div><h2 class="elisa-name" lang="en">Eli<span class="sa">SA</span></h2><p class="elisa-full" lang="en">{e(t['elisa_full'])}</p></div></div>
      <p class="elisa-slogan">{slogan}</p>
      <p class="muted">{e(t['elisa_body'])}</p>
      <ul class="ticks elisa-ticks">{li(t['elisa_points'])}</ul>
      <p class="elisa-where"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path fill="currentColor" d="M12 2a7 7 0 0 0-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg><span>{e(t['elisa_where'])}</span></p>
    </div>
    <figure class="shot elisa-shot"><a class="frame" href="{a}{elisa_image(lang)}.webp" target="_blank" rel="noopener"><img src="{a}{elisa_image(lang)}-900.webp" srcset="{a}{elisa_image(lang)}-900.webp 900w, {a}{elisa_image(lang)}.webp 1448w" sizes="(max-width:900px) 100vw, 640px" width="1448" height="1086" alt="{e(t['elisa_image_alt'])}" loading="lazy"></a><figcaption>{e(t['elisa_caption'])}</figcaption></figure>
  </div>
  <ul class="pillars">{pillars}</ul>
  <p class="eco-note">{e(t['elisa_note'])}</p>
</div></section>

<section id="who"><div class="wrap">
  <div class="head"><p class="eyebrow">{e(t['who_eyebrow'])}</p><h2>{e(t['who_title'])}</h2></div>
  <div class="who-everyone"><h3>{e(t['who_everyone'])}</h3><p class="muted">{e(t['who_everyone_body'])}</p></div>
  <div class="who-grid">
    <div class="who-card"><h3>{e(t['who_pro'])}</h3><ul>{li(LISTS["PROFESSIONALS"][lang])}</ul></div>
    <div class="who-card"><h3>{e(t['who_stu'])}</h3><ul>{li(LISTS["STUDENTS"][lang])}</ul></div>
    <div class="who-card"><h3>{e(t['who_inst'])}</h3><ul>{li(LISTS["INSTITUTIONS"][lang])}</ul></div>
  </div>
</div></section>

<section class="band"><div class="wrap split flip">
  <div class="head" style="margin:0"><p class="eyebrow">{e(t['where_eyebrow'])}</p><h2>{e(t['where_title'])}</h2></div>
  <table class="where"><tbody>{where}</tbody></table>
</div></section>

<section class="tagline"><div class="wrap"><p>{e(t['tagline'])}</p></div></section>

<section class="band" id="team"><div class="wrap">
  <div class="head"><p class="eyebrow">{e(t['team_eyebrow'])}</p><h2>{e(t['team_title'])}</h2></div>
  <div class="team">{team}</div>
</div></section>

<section id="contact"><div class="wrap">
  <div class="head"><p class="eyebrow">{e(t['contact_eyebrow'])}</p><h2>{e(t['contact_title'])}</h2></div>
  <div class="contact">
    <ul class="mail">{mails}</ul>
    <div class="qr">{qr_svg(APP_URL)}<h3>{e(t['qr_title'])}</h3><p class="muted">{e(t['qr_body'])}</p><a class="btn btn-solid qr-btn" href="{APP_URL}">{e(t['open_app'])}</a></div>
  </div>
  {social}
  <!-- INSTAGRAM FEED: when the account exists, replace this block with the embed (see README). -->
  {insta}
</div></section>
</main>

<footer><div class="wrap">
  <a class="brand" href="#top"><img src="{a}logo-160.webp" alt="" width="28" height="28">Elikianet</a>
  <span>{e(t['footer_tag'])} © 2026 Elikianet. {e(t['rights'])}</span>
  <nav aria-label="{e(t['aria_legal'])}"><a href="{APP_URL}/privacy">{e(t['privacy'])}</a><a href="{APP_URL}/terms">{e(t['terms'])}</a></nav>
</div></footer>
<script>{SCRIPT}</script>"""


def full(lang, a, hrefs):
    return f'<!doctype html>\n<html lang="{T[lang]["html_lang"]}" dir="{LANG_INFO[lang]["dir"]}">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n{head(lang, a)}\n</head>\n<body>\n{body(lang, a, hrefs)}\n</body>\n</html>\n'


def main():
    shutil.rmtree(DIST, ignore_errors=True)
    shutil.copytree(os.path.join(HERE, "src", "assets"), os.path.join(DIST, "assets"))
    # World place list for the app's city picker (made by tools/build_places.py; skipped when absent).
    places = os.path.join(HERE, "places-dist", "v1")
    if os.path.isdir(places):
        shutil.copytree(places, os.path.join(DIST, "places", "v1"))
    for c, *_ in LANGS:
        load_lang(c)
    for c, *_ in LANGS:
        up = "" if c == "en" else "../"
        hrefs = {d: up + ("" if d == "en" else d + "/") or "./" for d, *_ in LANGS}
        hrefs = {d: (h if h else "./") for d, h in hrefs.items()}
        out = DIST if c == "en" else os.path.join(DIST, c)
        os.makedirs(out, exist_ok=True)
        open(os.path.join(out, "index.html"), "w", encoding="utf-8").write(full(c, up + "assets/", hrefs))
    open(os.path.join(DIST, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n")
    alts = "".join(f'<xhtml:link rel="alternate" hreflang="{c}" href="{SITE_URL}{page_path(c)}"/>' for c, *_ in LANGS)
    urls = "".join(f'<url><loc>{SITE_URL}{page_path(c)}</loc><lastmod>{SITE_UPDATED}</lastmod>{alts}</url>' for c, *_ in LANGS)
    open(os.path.join(DIST, "sitemap.xml"), "w").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
        f'xmlns:xhtml="http://www.w3.org/1999/xhtml">{urls}</urlset>\n')
    open(os.path.join(DIST, "_headers"), "w").write(
        "/assets/*\n  Cache-Control: public, max-age=31536000, immutable\n"
        "/places/*\n  Access-Control-Allow-Origin: *\n  Cache-Control: public, max-age=604800\n/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n")
    # Preview copies for the Claude link: one flat file per language, linking to each other as <code>.html.
    pv = os.environ.get("PREVIEW_DIR")
    if pv:
        os.makedirs(pv, exist_ok=True)
        hrefs = {c: ("index.html" if c == "en" else c + ".html") for c, *_ in LANGS}
        for c, *_ in LANGS:
            open(os.path.join(pv, hrefs[c]), "w", encoding="utf-8").write(full(c, "assets/", hrefs))
    print("built", DIST)


if __name__ == "__main__":
    main()
