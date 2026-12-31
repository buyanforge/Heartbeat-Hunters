"""Makes the pages of heartbeathunters.com. Change the words in texts_en.py and texts_ru.py, then run:
    python _src/build.py
It writes index, support, privacy, terms and 404 in English, and the same pages in Russian in the folder ru.
GitHub Pages leaves folders that start with _ out of the website."""
import hashlib
import json
import os
from html import escape

import texts_en
import texts_ru

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SITE = "https://heartbeathunters.com/"
MAIL = "support@heartbeathunters.com"
# Always the newest published version: publish-update.ps1 in the game project puts a copy of it under this fixed name.
APK = "https://updates.heartbeathunters.com/android/HeartbeatHunters.apk"
# The browser loads only our own files, and the script may ask only the update address. "unsafe-inline" is for the small style attributes of the page.
SAFE = "default-src 'none'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self'; font-src 'self'; media-src 'self'; connect-src https://updates.heartbeathunters.com https://api.heartbeathunters.com; base-uri 'none'; form-action 'none'"
# Programs that collect pages to train AI. Ordinary search engines, and AI search that links to the page, stay welcome. The rule itself is in the terms.
NO_AI = """GPTBot ClaudeBot anthropic-ai CCBot Google-Extended Applebot-Extended Bytespider Meta-ExternalAgent cohere-ai cohere-training-data-crawler
MistralAI-Training AI2Bot Ai2Bot-Dolma Diffbot img2dataset laion-huggingface-processor LAIONDownloader ImagesiftBot Timpibot omgili omgilibot PanguBot""".split()
LETTERS = json.load(open(os.path.join(HERE, "letters.json"), encoding="utf-8"))


def fresh(file):
    """Adds a mark that changes with the file, so that browsers never mix a new page with an old style or script."""
    text = open(os.path.join(ROOT, file), "rb").read().replace(b"\r\n", b"\n")
    return f"{file}?v={hashlib.sha256(text).hexdigest()[:8]}"


def page(t, lang, name, title, about, body, script=False, root=None):
    up = root or ("" if lang == "en" else "../")
    home = "./" if not root else ("/" if lang == "en" else "/ru/")
    file = "" if name == "index" else name + ".html"
    en, ru = SITE + file, SITE + "ru/" + file
    other = ("ru/" if lang == "en" else "../") + file or "./"
    if root:
        other = "/ru/"
    index = name == "index"
    at = "" if index else home
    head = "" if name == "404" else f"""
<link rel="canonical" href="{en if lang == 'en' else ru}">
<link rel="alternate" hreflang="en" href="{en}">
<link rel="alternate" hreflang="ru" href="{ru}">
<link rel="alternate" hreflang="x-default" href="{en}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Heartbeat Hunters">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(about)}">
<meta property="og:url" content="{en if lang == 'en' else ru}">
<meta property="og:image" content="{SITE}images/share.jpg">
<meta name="twitter:card" content="summary_large_image">"""
    robots = '\n<meta name="robots" content="noindex">' if name == "404" else ""
    nav = "".join(f'<a href="{at}#{k}">{v}</a>' for k, v in t.NAV)
    foot = "".join(f'<a href="{up if lang == "en" else (root or "")}{f}.html">{v}</a>' for f, v in t.FOOT)
    html = f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{SAFE}">
<meta name="referrer" content="strict-origin">
<meta name="tdm-reservation" content="1">
<meta name="tdm-policy" content="{SITE}{'' if lang == 'en' else 'ru/'}terms.html">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(about)}">
<meta name="theme-color" content="#1f162b">{robots}{head}
<link rel="icon" href="{up}favicon.ico" sizes="48x48">
<link rel="apple-touch-icon" href="{up}apple-touch-icon.png">
<link rel="preload" href="{up}fonts/kurale.woff" as="font" type="font/woff" crossorigin>
<link rel="stylesheet" href="{up}{fresh("style.css")}">
</head>
<body class="{'home' if index else 'text'}">
<a class="skip" href="#main">{t.SKIP}</a>
<header>
<a class="brand" href="{home}"><img src="{up}images/icon.webp" width="44" height="44" alt=""><span>Heartbeat Hunters</span></a>
<nav aria-label="{t.NAV_LABEL}">{nav}</nav>
<a class="lang" href="{other}" lang="{'ru' if lang == 'en' else 'en'}" hreflang="{'ru' if lang == 'en' else 'en'}">{'Русский' if lang == 'en' else 'English'}</a>
</header>
<main id="main">
{body.replace('{up}', up).replace('{mail}', f'<a href="mailto:{MAIL}">{MAIL}</a>')}
</main>
<footer>
<nav aria-label="{t.FOOT_LABEL}">{foot}</nav>
<p>{t.MADE_BY}</p>
</footer>
{f'<script src="{up}{fresh("site.js")}" defer></script>' if script else ''}
</body>
</html>
"""
    folder = ROOT if lang == "en" else os.path.join(ROOT, "ru")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, name + ".html"), "w", encoding="utf-8", newline="\n") as f:
        f.write(html)


def front(t, lang):
    lands = "".join(
        f'<button type="button" data-land="{i}" aria-pressed="{"true" if i == 2 else "false"}" data-who="{escape(who)}" title="{escape(name)}" aria-label="{escape(name)}" style="--n:{i}"></button>'
        for i, (name, who) in enumerate(t.LANDS))
    steps = "".join(f'<li><img src="{{up}}images/garden-{i}.webp" width="764" height="560" alt="{escape(alt)}" loading="lazy"></li>' for i, alt in enumerate(t.GARDEN))
    cards = ""
    for x in LETTERS:
        d = x[lang]
        paras = "".join(f"<p>{escape(p)}</p>" for p in d["text"].split("\n\n"))
        cards += f'<li><img src="{{up}}images/letter-{x["hero"]}.webp" width="620" height="802" alt="{escape(d["alt"])}" loading="lazy"><div><h3>{escape(d["name"])}</h3>{paras}</div></li>'
    first = "".join(f'<li><img src="{{up}}images/first-{lang}-{i}.webp" width="460" height="690" alt="{escape(alt)}" loading="lazy"><h3>{h}</h3><p>{p}</p></li>' for i, (h, p, alt) in enumerate(t.FIRST, 1))
    clip = f"clip-{lang}.mp4"
    size = f"{os.path.getsize(os.path.join(ROOT, 'videos', clip)) / 1048576:.1f}"
    size = size.replace(".", ",") if lang == "ru" else size
    facts = "".join(f"<li>{x}</li>" for x in t.FACTS)
    ask = "".join(f"<div><h3>{q}</h3><p>{a}</p></div>" for q, a in t.ASK)
    steps_get = "".join(f"<li><h3>{h}</h3><p>{p}</p></li>" for h, p in t.GET_STEPS)
    body = f"""<section class="hero">
<div class="words">
<h1>Heartbeat Hunters</h1>
<p class="lead">{t.LEAD}</p>
<a class="button" href="#download">{t.GET_IT}</a>
<ul class="facts">{facts}</ul>
<p class="state">{t.STATE}</p>
</div>
<figure id="scene">
<img id="day" src="{{up}}images/land-2-day.webp" width="941" height="1180" alt="{escape(t.SCENE_ALT)}" fetchpriority="high">
<img id="dusk" width="941" height="1180" alt="" aria-hidden="true">
<figcaption><span aria-live="polite"><b id="land">{t.LANDS[2][0]}</b><span id="who">{t.LANDS[2][1]}</span></span>
<button type="button" id="light" data-day="{t.TO_DAY}" data-dusk="{t.TO_DUSK}" hidden>{t.TO_DUSK}</button></figcaption>
</figure>
<div class="lands" role="group" aria-label="{t.LANDS_LABEL}"><p>{t.LANDS_LABEL}</p><div>{lands}</div></div>
</section>

<section class="first" id="first">
<h2>{t.FIRST_H}</h2>
<div class="clip" id="clip"><a href="{{up}}videos/{fresh('videos/' + clip)[7:]}" data-label="{escape(t.CLIP_H)}" aria-label="{escape(t.CLIP_PLAY + ": " + t.CLIP_H)}"><img src="{{up}}images/clip-{lang}.webp" width="498" height="1080" alt="{escape(t.CLIP_ALT)}" loading="lazy"><span>{t.CLIP_PLAY}</span></a>
<div><h3>{t.CLIP_H}</h3><ul>{"".join(f"<li>{x}</li>" for x in t.CLIP)}</ul><p>{t.CLIP_NOTE.replace("{s}", size)}</p></div></div>
<div class="steps"><p class="turn" id="turn" hidden><span aria-live="polite">1 / {len(t.FIRST)}</span><button type="button" data-next="{t.NEXT}" data-again="{t.AGAIN}">{t.NEXT}</button></p>
<ol tabindex="0" aria-label="{t.FIRST_H}">{first}</ol></div>
</section>

<section class="life" id="home">
<div class="pond"><div><h2>{t.HOME_H}</h2>{''.join(f'<p>{p}</p>' for p in t.HOME_P)}</div></div>
<div class="mend"><div><h2>{t.MEND_H}</h2><p>{t.MEND_P}</p></div><ol>{steps}</ol></div>
</section>

<section class="letters" id="heroes">
<div class="intro"><h2>{t.HEROES_H}</h2><p>{t.HEROES_P}</p></div>
<ol class="row" tabindex="0" aria-label="{t.LETTERS_LABEL}">{cards}</ol>
</section>

<section class="fight" id="battles">
<div><h2>{t.FIGHT_H}</h2>{''.join(f'<p>{p}</p>' for p in t.FIGHT_P)}</div>
<div class="shots"><img src="{{up}}images/battle.webp" width="480" height="1000" alt="{escape(t.BATTLE_ALT)}" loading="lazy"><img src="{{up}}images/trail.webp" width="460" height="996" alt="{escape(t.TRAIL_ALT)}" loading="lazy"></div>
</section>

<section class="get" id="download">
<div><h2>{t.GET_H}</h2><p>{t.GET_P}</p>
<div id="apk" data-label="{t.GET_LABEL}" data-info="{t.GET_INFO}" data-none="{t.GET_NONE}">
<a class="button" id="apk-link" href="{APK}">{t.GET_IT}</a>
<p><span id="apk-state" role="status">{t.GET_DIRECT}</span></p>
<details id="news" hidden><summary>{t.NEWS}</summary><ul></ul></details>
</div>
<div class="qr"><img src="{{up}}images/qr-{lang}.svg" width="132" height="132" alt="{escape(t.QR_ALT)}" loading="lazy"><p>{t.QR}</p></div></div>
<ol>{steps_get}</ol>
<div class="notes">{"".join(f"<p>{p}</p>" for p in t.GET_NOTES)}</div>
</section>

<section class="ask" id="questions">
<h2>{t.ASK_H}</h2>
<div>{ask}</div>
</section>"""
    page(t, lang, "index", t.TITLE, t.ABOUT, body, script=True)


def prose(t, lang, name):
    p = t.PAGES[name]
    parts = "".join((f"<h2>{h}</h2>" if h else "") + "".join(x if x.startswith("<ul") or x.startswith("<ol") else f"<p>{x}</p>" for x in body) for h, body in p["body"])
    last = f'<p class="last">{p["last"]}</p>' if p.get("last") else ""
    page(t, lang, name, f'{p["title"]} | Heartbeat Hunters', p["about"], f'<article><h1>{p["title"]}</h1><p class="lead">{p["lead"]}</p>{parts}{last}</article>')


for t, lang in ((texts_en, "en"), (texts_ru, "ru")):
    front(t, lang)
    for name in t.PAGES:
        prose(t, lang, name)
page(texts_en, "en", "404", "Page not found | Heartbeat Hunters", "This page does not exist.",
     '<article><h1>This page is not here</h1><p class="lead">The address may be old or have a typing mistake.</p><p><a href="/">Go to the front page</a></p><p lang="ru">Такой страницы нет. <a href="/ru/">Перейти на главную</a></p></article>', root="/")
urls = "".join(f"<url><loc>{SITE}{folder}{name}</loc></url>\n" for folder in ("", "ru/") for name in ("", "support.html", "privacy.html", "terms.html"))
with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8", newline="\n") as f:
    f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8", newline="\n") as f:
    f.write("# No training of AI on this website: https://heartbeathunters.com/terms.html\n" + "".join(f"User-agent: {x}\n" for x in NO_AI) + f"Disallow: /\n\nUser-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n")
# Where people report a security hole. GitHub Pages publishes the folder because of _config.yml. The date must be renewed once a year.
os.makedirs(os.path.join(ROOT, ".well-known"), exist_ok=True)
with open(os.path.join(ROOT, ".well-known", "security.txt"), "w", encoding="utf-8", newline="\n") as f:
    f.write(f"Contact: mailto:{MAIL}\nExpires: 2027-12-20T00:00:00Z\nPreferred-Languages: en, ru\nCanonical: {SITE}.well-known/security.txt\n")
with open(os.path.join(ROOT, "_config.yml"), "w", encoding="utf-8", newline="\n") as f:
    f.write('include: [".well-known"]\n')
print("done")
