"""Builds the PaperLens landing (EN at /, ES at /es/) and the privacy page.

Run:  python build.py
Edit STORE_URL once the Chrome Web Store listing exists: the buttons then
change from "Coming soon" to "Add to Chrome".
"""
import json
from pathlib import Path

ROOT = Path(__file__).parent
BASE = "https://koratsolutions-code.github.io/paperlens-site/"
STORE_URL = ""  # Chrome Web Store listing, when published
KOFI = "https://ko-fi.com/J2Q22BZ8T8"
EMAIL = "koratsolutions@gmail.com"
SOCIAL = [
    ("koratsolutions.dev", "https://koratsolutions.dev",
     '<circle cx="12" cy="12" r="9"/><path d="M3 12h18"/><path d="M12 3a14 14 0 0 1 0 18a14 14 0 0 1 0-18"/>', "stroke"),
    ("Instagram", "https://www.instagram.com/koratsolutions",
     '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="0.6" fill="currentColor"/>', "stroke"),
    ("X", "https://x.com/koratsolutions",
     '<path d="M18.9 2h3.4l-7.4 8.5L23.6 22h-6.8l-5.3-7-6.1 7H2l7.9-9L1.5 2h7l4.8 6.4L18.9 2zm-1.2 18h1.9L7.4 3.9H5.4L17.7 20z"/>', "fill"),
    ("TikTok", "https://www.tiktok.com/@koratsolutions",
     '<path d="M14 3v11.5a3.5 3.5 0 1 1-3.5-3.5"/><path d="M14 3c.4 2.6 2.4 4.6 5 5"/>', "stroke"),
    ("YouTube", "https://www.youtube.com/@koratsolutions",
     '<rect x="2" y="5" width="20" height="14" rx="4" fill="none" stroke="currentColor" stroke-width="2"/><path d="M10 9l5 3-5 3z" fill="currentColor"/>', "mixed"),
]

T = {
    "en": {
        "path": "", "root": "", "locale": "en_US", "other": "es/", "other_label": "Español",
        "title": "PaperLens – Get what matters out of every paper | Free Chrome extension",
        "desc": "Free Chrome extension for reading academic papers: saves the paper with its details filled in, structured notes, a reading checklist and BibTeX/APA export. No account, no tracking.",
        "nav": ["How it works", "Features", "Privacy", "FAQ"],
        "h1": "Get what matters out of every paper, <mark>fast.</mark>",
        "lead": "PaperLens saves the paper you are reading with its title, authors, year, journal, DOI and abstract already filled in. Then you take structured notes, tick a reading checklist and export a clean citation.",
        "cta_soon": "Coming soon to the Chrome Web Store", "cta_store": "Add to Chrome — it's free",
        "cta_follow": "Follow the launch on Instagram",
        "badges": ["Free", "No account", "Works with Zotero", "English & Spanish"],
        "how_h": "How it works",
        "how": [("Open a paper", "The article page or the PDF, in Chrome."),
                ("Save it in one click", "Click PaperLens or press Alt+Shift+P. The details fill themselves in."),
                ("Note, tick, export", "Structured notes, a reading checklist, then Markdown, BibTeX or APA.")],
        "feat_h": "Everything you need to read a paper properly",
        "feats": [
            ("01_paper", "Details filled in for you", "PaperLens reads the page's academic tags (citation_*, Dublin Core, schema.org) and the first pages of the PDF, including PDFs embedded in repositories and viewers. You can also analyze a PDF from your computer."),
            ("03_notes", "Notes with a structure", "Objective, hypothesis, methods, key results, limitations, useful quotes, personal notes and your citation decision. Every paper ends up with the same clear card."),
            ("02_checklist", "A checklist that keeps you honest", "Seven reading checkpoints with a progress bar, plus status, a 5-star rating, tags and collections for each chapter or project."),
            ("04_library", "Your library, searchable", "Search titles, authors, tags and notes. Filter by collection, sort by date, year, rating or status, and update several papers at once."),
            ("05_stats", "See how your reading goes", "Papers by status and collection, checklist progress and papers saved per week."),
        ],
        "cite_h": "Your reading notebook, next to your reference manager",
        "cite_p": "PaperLens does not try to replace Zotero or Mendeley. It is where you think about a paper. When you are done, export BibTeX ready for Zotero, Mendeley or LaTeX (authors joined with “and”, special characters escaped, arXiv as eprint), copy an APA 7 citation, or download your notes as Markdown for Obsidian or Notion.",
        "priv_h": "Your papers stay in your browser",
        "priv": ["No account and no sign-up.", "No server: notes are saved with chrome.storage.local.", "No analytics and no tracking.",
                 "It only reads the tab where you open it, when you open it.", "A PDF from another site? Chrome asks you first."],
        "priv_link": "Read the privacy policy",
        "faq_h": "Questions",
        "faq": [
            ("Is PaperLens free?", "Yes. Every feature is included. If it helps you, you can support Korat Solutions on Ko-fi."),
            ("Does it work with PDFs?", "Yes. Open the PDF in Chrome and save it: PaperLens reads its first pages to find the title, authors, year, DOI and sections. It also works with PDFs embedded in repository pages and with PDFs on your computer."),
            ("Does it replace Zotero?", "No, it works next to it. Keep Zotero for your references and use PaperLens for reading notes; BibTeX export moves citations between them."),
            ("Where are my notes saved?", "Only in your browser. You can export the whole library to a JSON file as a backup and import it again on another computer."),
            ("Which browsers does it support?", "Google Chrome, and other Chromium browsers that install Chrome Web Store extensions."),
        ],
        "final_h": "Read your next paper with PaperLens",
        "final_p": "Free, private and in English and Spanish.",
        "follow": "Follow Korat Solutions", "donate": "Support on Ko-fi", "privacy": "Privacy",
        "made": "Made by Korat Solutions",
        "alt": {"01_paper": "PaperLens popup with the details detected from a paper", "02_checklist": "Reading checklist with progress",
                "03_notes": "Structured notes of a paper", "04_library": "PaperLens library with saved papers",
                "05_stats": "Reading stats by status and collection"},
    },
    "es": {
        "path": "es/", "root": "../", "locale": "es_ES", "other": "../", "other_label": "English",
        "title": "PaperLens – Saca lo importante de cada paper | Extensión gratis para Chrome",
        "desc": "Extensión gratis de Chrome para leer papers académicos: guarda el paper con sus datos completos, notas estructuradas, checklist de lectura y exportación a BibTeX y APA. Sin cuenta y sin rastreo.",
        "nav": ["Cómo funciona", "Funciones", "Privacidad", "Preguntas"],
        "h1": "Saca lo importante de cada paper, <mark>rápido.</mark>",
        "lead": "PaperLens guarda el paper que estás leyendo con su título, autores, año, revista, DOI y resumen ya completos. Luego tomas notas estructuradas, marcas un checklist de lectura y exportas una cita limpia.",
        "cta_soon": "Muy pronto en Chrome Web Store", "cta_store": "Agregar a Chrome, es gratis",
        "cta_follow": "Sigue el lanzamiento en Instagram",
        "badges": ["Gratis", "Sin cuenta", "Funciona con Zotero", "Español e inglés"],
        "how_h": "Cómo funciona",
        "how": [("Abre un paper", "La página del artículo o el PDF, en Chrome."),
                ("Guárdalo en un clic", "Haz clic en PaperLens o pulsa Alt+Shift+P. Los datos se completan solos."),
                ("Anota, marca, exporta", "Notas estructuradas, un checklist de lectura y luego Markdown, BibTeX o APA.")],
        "feat_h": "Todo lo que necesitas para leer bien un paper",
        "feats": [
            ("01_paper", "Los datos se completan solos", "PaperLens lee las etiquetas académicas de la página (citation_*, Dublin Core, schema.org) y las primeras páginas del PDF, incluidos los PDF incrustados en repositorios y visores. También puedes analizar un PDF de tu equipo."),
            ("03_notes", "Notas con estructura", "Objetivo, hipótesis, métodos, resultados clave, limitaciones, citas útiles, notas personales y tu decisión de cita. Cada paper termina con la misma ficha clara."),
            ("02_checklist", "Un checklist para leer a fondo", "Siete puntos de lectura con barra de progreso, más estado, valoración de 5 estrellas, etiquetas y colecciones para cada capítulo o proyecto."),
            ("04_library", "Tu biblioteca, con buscador", "Busca en títulos, autores, etiquetas y notas. Filtra por colección, ordena por fecha, año, valoración o estado, y actualiza varios papers a la vez."),
            ("05_stats", "Mira cómo avanza tu lectura", "Papers por estado y por colección, avance del checklist y papers guardados por semana."),
        ],
        "cite_h": "Tu cuaderno de lectura, junto a tu gestor de referencias",
        "cite_p": "PaperLens no busca reemplazar a Zotero ni a Mendeley. Es donde piensas sobre un paper. Al terminar, exporta BibTeX listo para Zotero, Mendeley o LaTeX (autores unidos con «and», caracteres especiales escapados y arXiv como eprint), copia una cita APA 7 o descarga tus notas en Markdown para Obsidian o Notion.",
        "priv_h": "Tus papers se quedan en tu navegador",
        "priv": ["Sin cuenta ni registro.", "Sin servidor: las notas se guardan con chrome.storage.local.", "Sin analítica y sin rastreo.",
                 "Solo lee la pestaña donde lo abres, cuando lo abres.", "¿Un PDF de otro sitio? Chrome te pide permiso antes."],
        "priv_link": "Leer la política de privacidad",
        "faq_h": "Preguntas",
        "faq": [
            ("¿PaperLens es gratis?", "Sí. Todas las funciones están incluidas. Si te sirve, puedes apoyar a Korat Solutions en Ko-fi."),
            ("¿Funciona con PDF?", "Sí. Abre el PDF en Chrome y guárdalo: PaperLens lee sus primeras páginas para encontrar el título, los autores, el año, el DOI y las secciones. También funciona con PDF incrustados en páginas de repositorios y con PDF de tu equipo."),
            ("¿Reemplaza a Zotero?", "No, funciona junto a él. Usa Zotero para tus referencias y PaperLens para tus notas de lectura; la exportación a BibTeX mueve las citas entre ambos."),
            ("¿Dónde se guardan mis notas?", "Solo en tu navegador. Puedes exportar toda la biblioteca a un archivo JSON como copia de seguridad e importarla en otro equipo."),
            ("¿En qué navegadores funciona?", "Google Chrome y otros navegadores Chromium que instalan extensiones de Chrome Web Store."),
        ],
        "final_h": "Lee tu próximo paper con PaperLens",
        "final_p": "Gratis, privado y en español e inglés.",
        "follow": "Sigue a Korat Solutions", "donate": "Apoya en Ko-fi", "privacy": "Privacidad",
        "made": "Hecho por Korat Solutions",
        "alt": {"01_paper": "Popup de PaperLens con los datos detectados de un paper", "02_checklist": "Checklist de lectura con progreso",
                "03_notes": "Notas estructuradas de un paper", "04_library": "Biblioteca de PaperLens con papers guardados",
                "05_stats": "Métricas de lectura por estado y colección"},
    },
}

CSS = """
:root{--paper:#f5f8fc;--white:#fff;--ink:#0f1b2d;--mute:#41536b;--line:#d9e2ee;--sky:#1e9bf0;--sky2:#0b7fd1;--vio:#6d4bf0;--navy:#0f1b2d}
*,*::before,*::after{box-sizing:border-box;min-width:0}
html{scroll-behavior:smooth;scroll-padding-top:72px}
body{margin:0;background:var(--paper);color:var(--ink);font:17px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;-webkit-font-smoothing:antialiased;overflow-x:clip}
a{color:var(--sky2)}
img{max-width:100%;height:auto;display:block}
.wrap{max-width:1140px;margin:0 auto;padding:0 24px}
header.top{position:sticky;top:0;z-index:5;background:rgba(245,248,252,.9);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
.top .wrap{display:flex;align-items:center;gap:22px;height:64px}
.brand{display:flex;align-items:center;gap:10px;color:var(--ink);text-decoration:none;font-weight:800;font-size:19px}
.brand img{width:32px;height:32px}
nav.links{display:flex;gap:20px;margin-left:auto;font-size:15px}
nav.links a{color:var(--mute);text-decoration:none}nav.links a:hover{color:var(--ink)}
.lang{font-size:14px;border:1px solid var(--line);border-radius:999px;padding:5px 13px;color:var(--ink);text-decoration:none;background:var(--white)}
.hero{padding:64px 0 40px}
.hero .wrap{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);gap:56px;align-items:center}
h1{font-size:clamp(36px,5.2vw,58px);line-height:1.04;letter-spacing:-.02em;margin:0 0 20px;text-wrap:balance}
h1 mark{background:linear-gradient(transparent 58%,#bfe3fd 58%);color:inherit;padding:0 .08em}
.lead{font-size:19px;color:var(--mute);margin:0 0 28px;max-width:34em}
.ctas{display:flex;flex-wrap:wrap;gap:12px;align-items:center}
.btn{display:inline-flex;align-items:center;gap:9px;border-radius:12px;padding:14px 20px;font-weight:700;font-size:16px;text-decoration:none;min-height:48px}
.btn-main{background:var(--navy);color:#fff;box-shadow:0 6px 0 var(--sky)}
.btn-main:hover{transform:translateY(-1px)}
.btn-main.soon{cursor:default}
.btn-ghost{background:var(--white);color:var(--ink);border:1.5px solid var(--line)}
.btn svg{width:18px;height:18px}
.badges{display:flex;flex-wrap:wrap;gap:8px;margin-top:26px;padding:0;list-style:none}
.badges li{font-size:14px;font-weight:600;background:var(--white);border:1px solid var(--line);border-radius:999px;padding:5px 12px}
.shot{position:relative;justify-self:center;width:min(100%,420px)}
.shot img{border-radius:18px;border:8px solid var(--navy);box-shadow:0 30px 60px -20px rgba(15,27,45,.45)}
.shot .dark{position:absolute;width:52%;right:-14%;bottom:-8%;border-width:5px}
section{padding:72px 0}
h2{font-size:clamp(28px,3.6vw,40px);line-height:1.1;letter-spacing:-.015em;margin:0 0 30px;text-wrap:balance}
.steps{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px;list-style:none;padding:0;margin:0;counter-reset:s}
.steps li{background:var(--white);border:1px solid var(--line);border-radius:16px;padding:24px;counter-increment:s}
.steps li::before{content:counter(s);display:grid;place-items:center;width:40px;height:40px;border-radius:50%;background:var(--sky);color:#fff;font-weight:800;margin-bottom:14px}
.steps h3{margin:0 0 6px;font-size:19px}.steps p{margin:0;color:var(--mute)}
.feat{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:48px;align-items:center;padding:34px 0;border-top:1px solid var(--line)}
.feat:nth-child(even) .fig{order:-1}
.feat h3{font-size:26px;line-height:1.15;margin:0 0 10px}.feat p{margin:0;color:var(--mute);max-width:32em}
.fig{display:flex;justify-content:center;background:linear-gradient(160deg,#e3f1fd,#eee9ff);border-radius:22px;padding:30px}
.fig img{width:min(100%,360px);border-radius:14px;border:6px solid var(--navy)}
.band{background:var(--navy);color:#e7eef8}
.band h2{color:#fff}.band p{color:#b8c6da;max-width:46em;font-size:18px}
.cite{display:flex;flex-wrap:wrap;gap:10px;margin-top:22px;padding:0;list-style:none}
.cite li{font-family:ui-monospace,Consolas,monospace;font-size:14px;background:#17283f;border:1px solid #2a4060;border-radius:8px;padding:6px 12px;color:#cfe3f7}
.priv .wrap{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:40px;align-items:start}
.checks{list-style:none;padding:0;margin:0}
.checks li{display:flex;gap:12px;padding:12px 0;border-bottom:1px solid var(--line)}
.checks li::before{content:"";flex:none;width:22px;height:22px;border-radius:50%;background:var(--sky) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='white' stroke-width='3.4' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M6 12l4 4 8-8'/%3E%3C/svg%3E") center/14px no-repeat;margin-top:3px}
details{background:var(--white);border:1px solid var(--line);border-radius:14px;padding:4px 20px;margin-bottom:12px}
summary{cursor:pointer;font-weight:700;padding:14px 0;list-style:none}
summary::-webkit-details-marker{display:none}
summary::after{content:"+";float:right;color:var(--sky2);font-size:22px;line-height:1}
details[open] summary::after{content:"–"}
details p{margin:0 0 16px;color:var(--mute)}
.final{text-align:center;background:linear-gradient(160deg,#e3f1fd,#eee9ff)}
.final .ctas{justify-content:center}.final p{color:var(--mute);margin:-14px 0 26px}
footer{background:var(--navy);color:#b8c6da;padding:40px 0;font-size:15px}
footer .wrap{display:flex;flex-wrap:wrap;gap:20px;align-items:center;justify-content:space-between}
footer a{color:#e7eef8}
.social{display:flex;gap:10px;flex-wrap:wrap}
.social a{display:grid;place-items:center;width:44px;height:44px;border-radius:12px;background:#17283f;border:1px solid #2a4060;color:#e7eef8}
.social a:hover,.social a:focus-visible{background:var(--sky);border-color:var(--sky)}
.social svg{width:20px;height:20px}
.kofi{background:#ff5e5b;color:#fff;border-radius:10px;padding:10px 16px;font-weight:700;text-decoration:none}
.small{font-size:14px}
:focus-visible{outline:3px solid var(--vio);outline-offset:2px}
@media(max-width:860px){.hero .wrap,.feat,.priv .wrap{grid-template-columns:minmax(0,1fr)}.feat:nth-child(even) .fig{order:0}.steps{grid-template-columns:minmax(0,1fr)}nav.links{display:none}.lang{margin-left:auto}.shot .dark{display:none}.hero{padding-top:36px}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
"""


def icon(kind, paths):
    if kind == "fill":
        return f'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">{paths}</svg>'
    if kind == "mixed":
        return f'<svg viewBox="0 0 24 24" aria-hidden="true">{paths}</svg>'
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{paths}</svg>'


def esc(s):
    return s.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;").replace(">", "&gt;")


CHROME = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="3.5"/><path d="M12 8.5h8.2M8.97 13.75 4.9 6.6M15.03 13.75l-4.1 7.1"/></svg>'
HEART = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"/></svg>'


def cta(t, lang, place):
    utm = f"?utm_source=paperlens-site&utm_medium=landing&utm_campaign={lang}-{place}"
    if STORE_URL:
        main = f'<a class="btn btn-main" href="{STORE_URL}{utm}" rel="noopener">{CHROME}{t["cta_store"]}</a>'
    else:
        main = f'<span class="btn btn-main soon" role="note">{CHROME}{t["cta_soon"]}</span>'
    follow = f'<a class="btn btn-ghost" href="https://www.instagram.com/koratsolutions" target="_blank" rel="noopener">{t["cta_follow"]}</a>'
    return f'<div class="ctas">{main}{"" if STORE_URL else follow}</div>'


def page(lang):
    t = T[lang]
    url = BASE + t["path"]
    r = t["root"]
    ids = ["how", "features", "privacy", "faq"]
    nav = "".join(f'<a href="#{i}">{n}</a>' for i, n in zip(ids, t["nav"]))
    app = {
        "@context": "https://schema.org", "@type": "SoftwareApplication", "name": "PaperLens",
        "applicationCategory": "EducationalApplication", "operatingSystem": "Google Chrome",
        "description": t["desc"], "url": url, "inLanguage": ["en", "es"],
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "publisher": {"@type": "Organization", "name": "Korat Solutions", "url": "https://koratsolutions.dev",
                      "sameAs": [s[1] for s in SOCIAL[1:]]},
    }
    if STORE_URL:
        app["downloadUrl"] = STORE_URL
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]]}
    shots = r + f"assets/{lang}/"
    feats = "".join(
        f'<article class="feat"><div><h3>{h}</h3><p>{p}</p></div>'
        f'<div class="fig"><img src="{shots}{img}.webp" width="840" height="1140" loading="lazy" alt="{esc(t["alt"][img])}"></div></article>'
        for img, h, p in t["feats"])
    steps = "".join(f"<li><h3>{h}</h3><p>{p}</p></li>" for h, p in t["how"])
    faqs = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in t["faq"])
    social = "".join(f'<a href="{u}" target="_blank" rel="noopener" aria-label="{n}" title="{n}">{icon(k, p)}</a>' for n, u, p, k in SOCIAL)
    title = t["title"]
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{esc(t['desc'])}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en" href="{BASE}">
<link rel="alternate" hreflang="es" href="{BASE}es/">
<link rel="alternate" hreflang="x-default" href="{BASE}">
<link rel="icon" href="{r}assets/icon32.png" type="image/png">
<link rel="apple-touch-icon" href="{r}assets/icon128.png">
<meta name="theme-color" content="#0f1b2d">
<meta property="og:type" content="website">
<meta property="og:site_name" content="PaperLens">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(t['desc'])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}assets/og-image.png">
<meta property="og:locale" content="{t['locale']}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:site" content="@koratsolutions">
<script type="application/ld+json">{json.dumps(app, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(faq, ensure_ascii=False)}</script>
<style>{CSS}</style>
</head>
<body>
<header class="top"><div class="wrap">
<a class="brand" href="{url}"><img src="{r}assets/icon128.png" width="32" height="32" alt="">PaperLens</a>
<nav class="links" aria-label="Main">{nav}</nav>
<a class="lang" href="{t['other']}" hreflang="{'es' if lang == 'en' else 'en'}">{t['other_label']}</a>
</div></header>
<main>
<div class="hero"><div class="wrap">
<div>
<h1>{t['h1']}</h1>
<p class="lead">{t['lead']}</p>
{cta(t, lang, 'hero')}
<ul class="badges">{"".join(f"<li>{b}</li>" for b in t['badges'])}</ul>
</div>
<div class="shot"><img src="{shots}01_paper.webp" width="840" height="1140" alt="{esc(t['alt']['01_paper'])}" fetchpriority="high"><img class="dark" src="{shots}01_paper_dark.webp" width="840" height="1140" alt="" loading="lazy"></div>
</div></div>
<section id="how"><div class="wrap"><h2>{t['how_h']}</h2><ol class="steps">{steps}</ol></div></section>
<section id="features"><div class="wrap"><h2>{t['feat_h']}</h2>{feats}</div></section>
<section class="band"><div class="wrap"><h2>{t['cite_h']}</h2><p>{t['cite_p']}</p>
<ul class="cite"><li>@article{{…}}</li><li>APA 7</li><li>Markdown</li><li>JSON</li></ul></div></section>
<section id="privacy" class="priv"><div class="wrap"><div><h2>{t['priv_h']}</h2><p><a href="{r}privacy/{'#es' if lang == 'es' else ''}">{t['priv_link']}</a></p></div>
<ul class="checks">{"".join(f"<li>{x}</li>" for x in t['priv'])}</ul></div></section>
<section id="faq"><div class="wrap" style="max-width:820px"><h2>{t['faq_h']}</h2>{faqs}</div></section>
<section class="final"><div class="wrap"><h2>{t['final_h']}</h2><p>{t['final_p']}</p>{cta(t, lang, 'final')}</div></section>
</main>
<footer><div class="wrap">
<div><strong style="color:#fff">{t['made']}</strong><br><span class="small"><a href="https://koratsolutions.dev">koratsolutions.dev</a> · {EMAIL} · <a href="{r}privacy/{'#es' if lang == 'es' else ''}">{t['privacy']}</a></span></div>
<div class="social" aria-label="{t['follow']}">{social}</div>
<a class="kofi" href="{KOFI}" target="_blank" rel="noopener">{t['donate']}</a>
</div></footer>
</body>
</html>
"""


PRIVACY = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>PaperLens – Privacy Policy / Política de privacidad</title>
<meta name="description" content="PaperLens privacy policy: no account, no server, no analytics. Your papers and notes stay in your browser.">
<link rel="canonical" href="__BASE__privacy/">
<link rel="icon" href="../assets/icon32.png" type="image/png">
<style>
body{margin:0;background:#f5f8fc;color:#0f1b2d;font:17px/1.7 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
.wrap{max-width:760px;margin:0 auto;padding:48px 22px 80px}
a{color:#0b7fd1}.brand{display:flex;align-items:center;gap:10px;font-weight:800;font-size:20px;color:#0f1b2d;text-decoration:none;margin-bottom:34px}
.brand img{width:36px;height:36px}h1{font-size:34px;line-height:1.1;margin:0 0 6px}h2{font-size:21px;margin:34px 0 8px}
.date{color:#41536b;margin:0 0 20px}.switch{display:inline-block;margin-bottom:24px;font-size:15px}
table{border-collapse:collapse;width:100%;font-size:15px;margin:8px 0}td,th{border-bottom:1px solid #d9e2ee;padding:9px 8px 9px 0;text-align:left;vertical-align:top}
hr{border:0;border-top:2px solid #0f1b2d;margin:56px 0}
</style>
</head>
<body><div class="wrap">
<a class="brand" href="../"><img src="../assets/icon128.png" width="36" height="36" alt="">PaperLens</a>
<a class="switch" href="#es">Leer en español ↓</a>
<h1>Privacy Policy</h1>
<p class="date">Last updated: December 10, 2026 · Version 1.1.0</p>
<p>PaperLens is a Chrome extension by Korat Solutions for reading academic papers and keeping structured notes about them. This policy explains what it does with data. In short: <strong>PaperLens does not collect, transmit, share or sell any personal data.</strong></p>
<h2>Data stored on your device</h2>
<p>Everything you save in PaperLens stays in your own browser, in <code>chrome.storage.local</code>: the papers you save (title, URL, authors, year, journal, DOI, abstract and section headings), your notes, checklist, status, rating, tags and collections, and your settings (language and theme). Korat Solutions has no server and never receives this data. Uninstalling the extension deletes it; you can export a JSON backup first.</p>
<h2>What PaperLens reads and when</h2>
<table><tr><th>Permission</th><th>Why</th></tr>
<tr><td>activeTab, scripting</td><td>When you click the PaperLens icon, it reads the title, URL and academic metadata of that tab only, to save the paper. It does not read other tabs or browse in the background, and it does not change the page.</td></tr>
<tr><td>Optional access to a site</td><td>If a paper shows a PDF hosted on another site, Chrome asks your permission for that site. With it, PaperLens downloads that PDF directly from the site, without sending your cookies, and reads it on your device. You can decline.</td></tr>
<tr><td>storage</td><td>Keeps your library in this browser.</td></tr>
<tr><td>contextMenus, notifications</td><td>"Save to PaperLens" on a link and its confirmation notice.</td></tr></table>
<h2>What PaperLens does not do</h2>
<p>No account or sign-up. No analytics, tracking, advertising or cookies. No data sold or shared with third parties. No remote code: everything, including the bundled PDF reader (pdf.js), ships inside the extension.</p>
<h2>Links in the extension</h2>
<p>The menu links to koratsolutions.dev, to Korat Solutions on Instagram, X, TikTok and YouTube, and to Ko-fi for donations. They open only when you click them, and those sites have their own privacy policies.</p>
<h2>Children</h2>
<p>PaperLens is not directed at children under 13 and collects no data from anyone.</p>
<h2>Changes and contact</h2>
<p>If this policy changes, the date above will change too. Questions: <a href="mailto:__EMAIL__">__EMAIL__</a> (also shown as text: __EMAIL__) · <a href="https://koratsolutions.dev">koratsolutions.dev</a></p>
<hr>
<section id="es" lang="es">
<h1>Política de privacidad</h1>
<p class="date">Última actualización: 10 de diciembre de 2026 · Versión 1.1.0</p>
<p>PaperLens es una extensión de Chrome de Korat Solutions para leer papers académicos y guardar notas estructuradas sobre ellos. Esta política explica qué hace con los datos. En resumen: <strong>PaperLens no recopila, transmite, comparte ni vende datos personales.</strong></p>
<h2>Datos guardados en tu equipo</h2>
<p>Todo lo que guardas en PaperLens se queda en tu propio navegador, en <code>chrome.storage.local</code>: los papers que guardas (título, URL, autores, año, revista, DOI, resumen y títulos de sección), tus notas, checklist, estado, valoración, etiquetas y colecciones, y tus ajustes (idioma y tema). Korat Solutions no tiene servidor y nunca recibe estos datos. Al desinstalar la extensión se borran; antes puedes exportar una copia en JSON.</p>
<h2>Qué lee PaperLens y cuándo</h2>
<table><tr><th>Permiso</th><th>Para qué</th></tr>
<tr><td>activeTab, scripting</td><td>Cuando haces clic en el icono de PaperLens, lee el título, la URL y los metadatos académicos solo de esa pestaña, para guardar el paper. No lee otras pestañas ni navega en segundo plano, y no modifica la página.</td></tr>
<tr><td>Acceso opcional a un sitio</td><td>Si un paper muestra un PDF alojado en otro sitio, Chrome te pide permiso para ese sitio. Con él, PaperLens descarga ese PDF directo desde el sitio, sin enviar tus cookies, y lo lee en tu equipo. Puedes negarlo.</td></tr>
<tr><td>storage</td><td>Guarda tu biblioteca en este navegador.</td></tr>
<tr><td>contextMenus, notifications</td><td>«Save to PaperLens» sobre un enlace y su aviso de confirmación.</td></tr></table>
<h2>Lo que PaperLens no hace</h2>
<p>Sin cuenta ni registro. Sin analítica, rastreo, publicidad ni cookies. No vende ni comparte datos con terceros. Sin código remoto: todo, incluido el lector de PDF (pdf.js), va dentro de la extensión.</p>
<h2>Enlaces en la extensión</h2>
<p>El menú enlaza a koratsolutions.dev, a Korat Solutions en Instagram, X, TikTok y YouTube, y a Ko-fi para donaciones. Solo se abren si haces clic, y esos sitios tienen sus propias políticas de privacidad.</p>
<h2>Menores</h2>
<p>PaperLens no está dirigida a menores de 13 años y no recopila datos de nadie.</p>
<h2>Cambios y contacto</h2>
<p>Si esta política cambia, también cambiará la fecha de arriba. Consultas: <a href="mailto:__EMAIL__">__EMAIL__</a> · <a href="https://koratsolutions.dev">koratsolutions.dev</a></p>
</section>
</div></body></html>
"""


def main():
    (ROOT / "index.html").write_text(page("en"), encoding="utf-8")
    (ROOT / "es").mkdir(exist_ok=True)
    (ROOT / "es" / "index.html").write_text(page("es"), encoding="utf-8")
    (ROOT / "privacy").mkdir(exist_ok=True)
    (ROOT / "privacy" / "index.html").write_text(
        PRIVACY.replace("__BASE__", BASE).replace("__EMAIL__", EMAIL).replace(" (also shown as text: " + EMAIL + ")", ""), encoding="utf-8")
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{BASE}{p}</loc><lastmod>2026-12-10</lastmod></url>\n" for p in ("", "es/", "privacy/"))
        + "</urlset>\n", encoding="utf-8")
    print("built")


if __name__ == "__main__":
    main()
