"""Builds the PaperLens landing (EN at /, ES at /es/) and the privacy page.

Run:  python build.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).parent
BASE = "https://koratsolutions-code.github.io/paperlens-site/"
CHROME_URL = "https://chromewebstore.google.com/detail/paperlens/kgndafhpfidifkpbbgblnjfjpjpmmkok"
EDGE_URL = "https://microsoftedge.microsoft.com/addons/detail/paperlens-%E2%80%93-notas-y-citas/eobbngghjkippkpnifpeaijmpgiaeima"
VERSION = "1.5.0"
KOFI = "https://ko-fi.com/J2Q22BZ8T8"
PAYPAL = "https://paypal.me/koratsolutions"
ICON_CUP = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 2v2"/><path d="M14 2v2"/><path d="M16 8a1 1 0 0 1 1 1v8a4 4 0 0 1-4 4H7a4 4 0 0 1-4-4V9a1 1 0 0 1 1-1h14a4 4 0 1 1 0 8h-1"/><path d="M6 2v2"/></svg>'
ICON_PAYPAL = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7.016 19.198h-4.2a.562.562 0 0 1-.555-.65L5.093.584A.692.692 0 0 1 5.776 0h7.222c3.417 0 5.904 2.488 5.846 5.5-.006.25-.027.5-.066.747A6.794 6.794 0 0 1 12.071 12H8.743a.69.69 0 0 0-.682.583l-.325 2.056-.013.083-.692 4.39-.015.087zM19.79 6.142c-.01.087-.01.175-.023.261a7.76 7.76 0 0 1-7.695 6.598H9.007l-.283 1.795-.013.083-.692 4.39-.134.843-.014.088H6.86l-.497 3.15a.562.562 0 0 0 .555.65h3.94c.34 0 .63-.249.683-.585l.952-6.031a.692.692 0 0 1 .683-.584h2.336a6.793 6.793 0 0 0 6.713-5.754c.31-1.953-.49-3.75-1.978-4.904z"/></svg>'
EMAIL = "koratsolutions@gmail.com"
SOCIAL = [
    ("Korat Solutions", "https://koratsolutions.dev", "korat-k.png", "img"),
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
        "title": "PaperLens – Get what matters out of every paper | Free extension for Chrome and Edge",
        "desc": "Read academic papers in Chrome and Edge for free. Save paper details, take notes with a reading template for each study type, keep them open in the side panel, and export a literature matrix to Excel, notes to Obsidian or citations to Zotero. No account, no tracking.",
        "nav": ["How it works", "Features", "Privacy", "FAQ"],
        "h1": "Get what matters out of every paper, <mark>fast.</mark>",
        "lead": "PaperLens saves the paper you are reading with its title, authors, year, journal, DOI and abstract already filled in. It reads the paper's sections, suggests your notes and pulls out the key figures. Pick the reading template for the kind of study, tick its checklist, copy a 30-second card and export a clean citation.",
        "cta_chrome": "Add to Chrome", "cta_edge": "Add to Edge",
        "badges": ["Free", "No account", "Works with Zotero", "English & Spanish"],
        "how_h": "How it works",
        "how": [("Open a paper", "The article page or the PDF, in Chrome or Edge."),
                ("Save it in one click", "Click PaperLens or press Alt+Shift+L. The details fill themselves in."),
                ("Note, tick, export", "Notes and a checklist for the study type, in the popup or the side panel, then Excel, Obsidian, BibTeX, RIS, APA or Vancouver.")],
        "feat_h": "Everything you need to read a paper properly",
        "feats": [
            ("06_quick", "Suggested notes from the paper itself", "PaperLens reads the Methods, Results and Discussion and proposes a short passage for your objective, hypothesis, methods, results and limitations. Add or discard each one with a click. It also lists the key figures (n, p values, 95% CIs, odds ratios, effect sizes) and the captions of every figure and table. In Chrome on a supported computer, it can also draft your empty notes with the browser’s built-in AI, on your device."),
            ("08_templates", "A reading template for each kind of study", "Generic, clinical trial, systematic review or meta-analysis, qualitative study, machine learning and humanities. Each one has its own notes and a critical appraisal checklist drawn from CONSORT, PRISMA, CASP and similar guides. A reading quality bar shows how far you have read the paper."),
            ("09_panel", "Notes next to the paper, in the side panel", "Open PaperLens in the browser's side panel and keep writing while you read. It follows the tab you are on, saves as you type, and anything you send with right-click shows up there at once."),
            ("10_custom", "Make the templates your own", "Duplicate a template and adapt it to your field, or start one from scratch: add, rename and reorder notes and checklist items. Share it with your research group as a JSON file."),
            ("07_brief", "A 30-second card for every paper", "The APA citation, objective, method, main result, limitation and key figures in one view. Copy it to Word, Google Docs, Notion or your group chat. Select any text and press Alt+Shift+K, Alt+Shift+M or Alt+Shift+Q, or right-click it, to send it straight to a note."),
            ("11_export", "A literature matrix for your thesis, in one click", "Export your library to Excel or CSV with one row per paper and one column per note, ready for the table of a thesis or a systematic review. Or take it to Obsidian as one Markdown note per paper with YAML properties, or to Zotero, Mendeley and EndNote as BibTeX or RIS. You can also copy the whole reference list in APA or Vancouver, ready to paste. Coming from Zotero or PubMed? Import your .bib, .ris or .nbib file and start taking notes."),
            ("01_paper", "Details filled in for you", "PaperLens reads the page's academic tags (citation_*, Dublin Core, schema.org) and the text of the PDF, including PDFs embedded in repositories and viewers. You can also analyze a PDF from your computer. Something missing? Press “Complete from DOI” to fill it in from Crossref."),
            ("04_library", "Your library, with what you left half-read", "Each paper shows its reading quality. Filter the papers you started and did not finish, search by title, author, year, DOI, tag or note, sort by quality, date or rating, and update several papers at once. Deleted one by mistake? Undo it."),
            ("05_stats", "See how your reading goes", "Average reading quality, papers per level (skimmed, partial, thorough), papers by status and collection, and papers saved per week."),
        ],
        "cite_h": "Your reading notebook, next to your reference manager",
        "cite_p": "PaperLens does not try to replace Zotero or Mendeley. It is where you think about a paper. When you are done, export BibTeX ready for Zotero, Mendeley or LaTeX (authors joined with “and”, special characters escaped, arXiv as eprint), export RIS for EndNote, copy APA 7 or Vancouver citations with volume, issue and pages, or send your notes to Obsidian. Already have a Zotero library? Import it as BibTeX or RIS.",
        "priv_h": "Your papers stay in your browser",
        "priv": ["No account and no sign-up.", "No server: notes are saved with chrome.storage.local.", "No analytics and no tracking.",
                 "It reads a page only when you save a paper, open one you saved from a link, or send text to a note.", "A PDF from another site? Your browser asks you first.",
                 "Complete from DOI sends only the DOI to Crossref, only when you press it.",
                 "Local AI drafts run on your device. The paper’s text is not sent anywhere."],
        "priv_link": "Read the privacy policy",
        "faq_h": "Questions",
        "faq": [
            ("Is PaperLens free?", "Yes. Every feature is included. If it helps you, you can support Korat Solutions on <a href='https://ko-fi.com/J2Q22BZ8T8' target='_blank' rel='noopener noreferrer'>Ko-fi</a> or <a href='https://paypal.me/koratsolutions' target='_blank' rel='noopener noreferrer'>PayPal</a>."),
            ("Does it work with PDFs?", "Yes. Open the PDF in Chrome or Edge and save it: PaperLens reads its text to find the title, authors, year, DOI and sections. It also works with PDFs embedded in repository pages, with journals you open through your university, and with PDFs on your computer. A scanned PDF has no text, so run it through OCR first."),
            ("Does it replace Zotero?", "No, it works next to it. Keep Zotero for your references and use PaperLens for reading notes. Import your Zotero library as BibTeX or RIS, and export BibTeX or RIS back when you cite."),
            ("Can I get my reference list in APA or Vancouver?", "Yes. In the Library, choose Export and then APA list or Vancouver list: PaperLens copies all the references, ready to paste at the end of your document. Each paper also has its own APA, Vancouver and in-text citation buttons."),
            ("Can I build a literature matrix?", "Yes. In the Library, choose Export and then Excel or CSV: one row per paper, one column per note, for the papers shown, all of them or the ones you selected."),
            ("Does PaperLens use AI?", "Only if you want it to, and only on your device. In Chrome on a supported computer, Quick extract offers to draft your empty notes with the browser’s built-in model. Nothing is sent to a cloud service, drafts are clearly marked, and you choose what to keep. Where the browser has no built-in model, the option does not appear."),
            ("Where are my notes saved?", "Only in your browser. You can export the whole library, with your templates, to a JSON file as a backup and import it again on another computer. PaperLens reminds you when it has been a while since the last copy."),
            ("Can I use my own reading template?", "Yes. Duplicate a built-in template or create a new one, and export it as JSON so your research group can import the same template."),
            ("Which browsers does it support?", "Install PaperLens from the Chrome Web Store for Google Chrome or from Microsoft Edge Add-ons for Edge."),
        ],
        "final_h": "Read your next paper with PaperLens",
        "final_p": "Free, private and in English and Spanish.",
        "follow": "Follow Korat Solutions", "enjoy": "Enjoying PaperLens?", "donate": "Buy us a coffee on Ko-fi", "paypal": "Support via PayPal", "privacy": "Privacy",
        "made": "Made by Korat Solutions",
        "alt": {"06_quick": "Quick extract with suggested notes from a paper", "07_brief": "30-second card with citation, objective, method, result and limitation",
                "01_paper": "PaperLens popup with the details detected from a paper", "08_templates": "Machine learning reading template with its checklist and reading quality",
                "09_panel": "A paper with PaperLens open in the side panel", "10_custom": "Editing a custom reading template",
                "04_library": "PaperLens library showing half-read papers with their reading quality",
                "05_stats": "Reading stats with reading quality, status and collection",
                "11_export": "Export library: literature matrix in Excel or CSV, Obsidian, BibTeX and RIS"},
    },
    "es": {
        "path": "es/", "root": "../", "locale": "es_ES", "other": "../", "other_label": "English",
        "title": "PaperLens – Saca lo importante de cada paper | Extensión gratis para Chrome y Edge",
        "desc": "Lee papers académicos gratis en Chrome y Edge. Guarda sus datos, toma notas con una plantilla de lectura para cada tipo de estudio, tenlas abiertas en el panel lateral, y exporta una matriz de literatura a Excel, tus notas a Obsidian o tus citas a Zotero. Sin cuenta y sin rastreo.",
        "nav": ["Cómo funciona", "Funciones", "Privacidad", "Preguntas"],
        "h1": "Saca lo importante de cada paper, <mark>rápido.</mark>",
        "lead": "PaperLens guarda el paper que estás leyendo con su título, autores, año, revista, DOI y resumen ya completos. Lee las secciones del paper, te sugiere las notas y saca las cifras clave. Eliges la plantilla de lectura según el tipo de estudio, marcas su checklist, copias una ficha de 30 segundos y exportas una cita limpia.",
        "cta_chrome": "Agregar a Chrome", "cta_edge": "Agregar a Edge",
        "badges": ["Gratis", "Sin cuenta", "Funciona con Zotero", "Español e inglés"],
        "how_h": "Cómo funciona",
        "how": [("Abre un paper", "La página del artículo o el PDF, en Chrome o Edge."),
                ("Guárdalo en un clic", "Haz clic en PaperLens o pulsa Alt+Shift+L. Los datos se completan solos."),
                ("Anota, marca, exporta", "Notas y checklist del tipo de estudio, en el popup o en el panel lateral, y luego Excel, Obsidian, BibTeX, RIS, APA o Vancouver.")],
        "feat_h": "Todo lo que necesitas para leer bien un paper",
        "feats": [
            ("06_quick", "Notas sugeridas desde el propio paper", "PaperLens lee los Métodos, Resultados y Discusión y propone un fragmento corto para tu objetivo, hipótesis, métodos, resultados y limitaciones. Añade o descarta cada uno con un clic. También lista las cifras clave (n, valores p, IC 95 %, odds ratios, tamaños de efecto) y los títulos de cada figura y tabla."),
            ("08_templates", "Una plantilla de lectura para cada tipo de estudio", "Genérica, ensayo clínico, revisión sistemática o metaanálisis, estudio cualitativo, machine learning y humanidades. Cada una tiene sus notas y un checklist de lectura crítica basado en CONSORT, PRISMA, CASP y guías parecidas. Una barra de calidad de lectura muestra cuánto has leído el paper."),
            ("09_panel", "Tus notas junto al paper, en el panel lateral", "Abre PaperLens en el panel lateral del navegador y sigue escribiendo mientras lees. Sigue la pestaña en la que estás, guarda mientras escribes, y lo que envías con el clic derecho aparece ahí al instante."),
            ("10_custom", "Haz tuyas las plantillas", "Duplica una plantilla y adáptala a tu área, o crea una desde cero: añade, renombra y ordena notas y puntos del checklist. Compártela con tu grupo de investigación en un archivo JSON."),
            ("07_brief", "Una ficha de 30 segundos por paper", "La cita APA, el objetivo, el método, el resultado principal, la limitación y las cifras clave en una sola vista. Cópiala a Word, Google Docs, Notion o al chat de tu grupo. Selecciona cualquier texto y pulsa Alt+Shift+K, Alt+Shift+M o Alt+Shift+Q, o haz clic derecho, para enviarlo directo a una nota."),
            ("11_export", "Una matriz de literatura para tu tesis, en un clic", "Exporta tu biblioteca a Excel o CSV con una fila por paper y una columna por nota, lista para la tabla de una tesis o de una revisión sistemática. O llévala a Obsidian con una nota Markdown por paper y propiedades YAML, o a Zotero, Mendeley y EndNote en BibTeX o RIS. También puedes copiar toda la lista de referencias en APA o Vancouver, lista para pegar. ¿Vienes de Zotero o de PubMed? Importa tu archivo .bib, .ris o .nbib y empieza a tomar notas."),
            ("01_paper", "Los datos se completan solos", "PaperLens lee las etiquetas académicas de la página (citation_*, Dublin Core, schema.org) y el texto del PDF, incluidos los PDF incrustados en repositorios y visores. También puedes analizar un PDF de tu equipo. ¿Falta algo? Pulsa «Completar desde DOI» para rellenarlo con Crossref."),
            ("04_library", "Tu biblioteca, con lo que dejaste a medias", "Cada paper muestra su calidad de lectura. Filtra los papers que empezaste y no terminaste, busca por título, autor, año, DOI, etiqueta o nota, ordena por calidad, fecha o valoración, y actualiza varios papers a la vez. ¿Eliminaste uno por error? Deshazlo."),
            ("05_stats", "Mira cómo avanza tu lectura", "Calidad de lectura media, papers por nivel (hojeado, parcial, a fondo), papers por estado y por colección, y papers guardados por semana."),
        ],
        "cite_h": "Tu cuaderno de lectura, junto a tu gestor de referencias",
        "cite_p": "PaperLens no busca reemplazar a Zotero ni a Mendeley. Es donde piensas sobre un paper. Al terminar, exporta BibTeX listo para Zotero, Mendeley o LaTeX (autores unidos con «and», caracteres especiales escapados y arXiv como eprint), exporta RIS para EndNote, copia citas APA 7 o Vancouver con volumen, número y páginas, o lleva tus notas a Obsidian. ¿Ya tienes una biblioteca en Zotero? Impórtala en BibTeX o RIS.",
        "priv_h": "Tus papers se quedan en tu navegador",
        "priv": ["Sin cuenta ni registro.", "Sin servidor: las notas se guardan con chrome.storage.local.", "Sin analítica y sin rastreo.",
                 "Solo lee una página cuando guardas un paper, abres uno que guardaste desde un enlace o envías texto a una nota.", "¿Un PDF de otro sitio? El navegador te pide permiso antes.",
                 "«Completar desde DOI» envía solo el DOI a Crossref, y solo cuando lo pulsas.",
                 "Los borradores con IA local se hacen en tu equipo. El texto del paper no se envía a ninguna parte."],
        "priv_link": "Leer la política de privacidad",
        "faq_h": "Preguntas",
        "faq": [
            ("¿PaperLens es gratis?", "Sí. Todas las funciones están incluidas. Si te sirve, puedes apoyar a Korat Solutions en <a href='https://ko-fi.com/J2Q22BZ8T8' target='_blank' rel='noopener noreferrer'>Ko-fi</a> o <a href='https://paypal.me/koratsolutions' target='_blank' rel='noopener noreferrer'>PayPal</a>."),
            ("¿Funciona con PDF?", "Sí. Abre el PDF en Chrome o Edge y guárdalo: PaperLens lee su texto para encontrar el título, los autores, el año, el DOI y las secciones. También funciona con PDF incrustados en páginas de repositorios, con revistas que abres desde tu universidad y con PDF de tu equipo. Un PDF escaneado no tiene texto: pásalo antes por un OCR."),
            ("¿Reemplaza a Zotero?", "No, funciona junto a él. Usa Zotero para tus referencias y PaperLens para tus notas de lectura. Importa tu biblioteca de Zotero en BibTeX o RIS, y exporta BibTeX o RIS de vuelta cuando cites."),
            ("¿Puedo sacar mi lista de referencias en APA o Vancouver?", "Sí. En la Biblioteca, elige Exportar y luego Lista APA o Lista Vancouver: PaperLens copia todas las referencias, listas para pegar al final de tu documento. Cada paper tiene también sus botones de cita APA, Vancouver y en el texto."),
            ("¿Puedo armar una matriz de literatura?", "Sí. En la Biblioteca, elige Exportar y luego Excel o CSV: una fila por paper y una columna por nota, de los papers que se muestran, de todos o de los que seleccionaste."),
            ("¿PaperLens usa IA?", "Solo si quieres, y solo en tu equipo. En Chrome, en un equipo compatible, la extracción rápida ofrece redactar tus notas vacías con el modelo integrado del navegador. No se envía nada a un servicio en la nube, los borradores van marcados y tú eliges qué conservar. Si el navegador no trae ese modelo, la opción no aparece."),
            ("¿Dónde se guardan mis notas?", "Solo en tu navegador. Puedes exportar toda la biblioteca, con tus plantillas, a un archivo JSON como copia de seguridad e importarla en otro equipo. PaperLens te lo recuerda cuando pasa un tiempo desde la última copia."),
            ("¿Puedo usar mi propia plantilla de lectura?", "Sí. Duplica una plantilla incluida o crea una nueva, y expórtala en JSON para que tu grupo de investigación importe la misma plantilla."),
            ("¿En qué navegadores funciona?", "Instala PaperLens desde Chrome Web Store para Google Chrome o desde Microsoft Edge Add-ons para Edge."),
        ],
        "final_h": "Lee tu próximo paper con PaperLens",
        "final_p": "Gratis, privado y en español e inglés.",
        "follow": "Sigue a Korat Solutions", "enjoy": "¿Te gustó PaperLens?", "donate": "Invítanos un café en Ko-fi", "paypal": "Apoyar con PayPal", "privacy": "Privacidad",
        "made": "Hecho por Korat Solutions",
        "alt": {"06_quick": "Extracción rápida con notas sugeridas de un paper", "07_brief": "Ficha de 30 segundos con cita, objetivo, método, resultado y limitación",
                "01_paper": "Popup de PaperLens con los datos detectados de un paper", "08_templates": "Plantilla de lectura de machine learning con su checklist y la calidad de lectura",
                "09_panel": "Un paper con PaperLens abierto en el panel lateral", "10_custom": "Edición de una plantilla de lectura propia",
                "04_library": "Biblioteca de PaperLens con los papers a medias y su calidad de lectura",
                "05_stats": "Métricas con calidad de lectura, estado y colección",
                "11_export": "Exportar biblioteca: matriz de literatura en Excel o CSV, Obsidian, BibTeX y RIS"},
    },
}

BIBTEX = ('<span class="k">@misc</span>{<span class="id">vaswani2017attention</span>,\n'
          '  <span class="f">title</span>         = {{Attention Is All You Need}},\n'
          '  <span class="f">author</span>        = {Vaswani, Ashish and Shazeer, Noam and others},\n'
          '  <span class="f">year</span>          = {2017},\n'
          '  <span class="f">eprint</span>        = {1706.03762},\n'
          '  <span class="f">archiveprefix</span> = {arXiv},\n'
          '  <span class="f">url</span>           = {https://arxiv.org/abs/1706.03762}\n}')
APA = 'Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones, L., Gomez, A. N., Kaiser, Ł., &amp; Polosukhin, I. (2017). <i>Attention is all you need</i>. arXiv. https://arxiv.org/abs/1706.03762'

EXTRA = {
    "en": {
        "mast": [f"Vol. {VERSION}", "A reading notebook for research papers", "Free extension for Chrome and Edge"],
        "meta": "Open access · No account · No tracking",
        "aff": "Chrome &amp; Edge · English &amp; Spanish",
        "abstract": "Abstract", "keywords": "Keywords",
        "fig1": "PaperLens saves the paper you have open, lists its key figures and keeps a 30-second card one click away.",
        "fig": "Figure", "sec": ["Method", "Results", "Citation", "Data availability", "Appendix A", "Conclusion"],
        "algo": "Reading a paper with PaperLens",
        "algo_lines": [("<b>open</b> the paper or its PDF in Chrome or Edge", ""),
                       ("<b>press</b> Alt+Shift+L", "title, authors, year, DOI filled in"),
                       ("<b>accept</b> the suggested notes and key figures", "read from Methods, Results, Discussion"),
                       ("<b>for each</b> section <b>do</b>", ""),
                       ("&nbsp;&nbsp;&nbsp;&nbsp;send a selection to a note with Alt+Shift+K, M or Q", "or right-click"),
                       ("<b>pick</b> the template for the study type; <b>tick</b> its checklist", "in the popup or the side panel"),
                       ("<b>return</b> a 30-second card, a literature matrix, BibTeX, RIS or Obsidian notes", "ready for Excel, Zotero, LaTeX or Obsidian")],
        "algo_kw": "Algorithm",
        "data_stmt": "Statement",
        "refs": "References",
        "refs_items": ["Korat Solutions. <i>Website</i>.", "Korat Solutions (@koratsolutions). <i>Instagram</i>.",
                       "Korat Solutions (@koratsolutions). <i>X</i>.", "Korat Solutions (@koratsolutions). <i>TikTok</i>.",
                       "Korat Solutions (@koratsolutions). <i>YouTube</i>."],
        "copy": "© 2026 Korat Solutions. Made for students and researchers.",
    },
    "es": {
        "mast": [f"Vol. {VERSION}", "Un cuaderno de lectura para papers", "Extensión gratis para Chrome y Edge"],
        "meta": "Acceso abierto · Sin cuenta · Sin rastreo",
        "aff": "Chrome y Edge · Español e inglés",
        "abstract": "Resumen", "keywords": "Palabras clave",
        "fig1": "PaperLens guarda el paper que tienes abierto, lista sus cifras clave y deja una ficha de 30 segundos a un clic.",
        "fig": "Figura", "sec": ["Método", "Resultados", "Citación", "Disponibilidad de datos", "Apéndice A", "Conclusión"],
        "algo": "Leer un paper con PaperLens",
        "algo_lines": [("<b>abrir</b> el paper o su PDF en Chrome o Edge", ""),
                       ("<b>pulsar</b> Alt+Shift+L", "título, autores, año y DOI completos"),
                       ("<b>aceptar</b> las notas sugeridas y las cifras clave", "leídas de Métodos, Resultados, Discusión"),
                       ("<b>para cada</b> sección <b>hacer</b>", ""),
                       ("&nbsp;&nbsp;&nbsp;&nbsp;enviar una selección a una nota con Alt+Shift+K, M o Q", "o clic derecho"),
                       ("<b>elegir</b> la plantilla del tipo de estudio; <b>marcar</b> su checklist", "en el popup o el panel lateral"),
                       ("<b>devolver</b> una ficha de 30 s, una matriz de literatura, BibTeX, RIS o notas de Obsidian", "listo para Excel, Zotero, LaTeX u Obsidian")],
        "algo_kw": "Algoritmo",
        "data_stmt": "Declaración",
        "refs": "Referencias",
        "refs_items": ["Korat Solutions. <i>Sitio web</i>.", "Korat Solutions (@koratsolutions). <i>Instagram</i>.",
                       "Korat Solutions (@koratsolutions). <i>X</i>.", "Korat Solutions (@koratsolutions). <i>TikTok</i>.",
                       "Korat Solutions (@koratsolutions). <i>YouTube</i>."],
        "copy": "© 2026 Korat Solutions. Hecho para estudiantes e investigadores.",
    },
}
for _l in T:
    T[_l].update(EXTRA[_l])

CSS = """
:root{--paper:#fbf8f1;--sheet:#fffdf8;--ink:#1a2333;--mute:#4a5568;--line:#e4dccb;--navy:#0f1b2d;--sky:#1e9bf0;--sky2:#0966aa;--skyhl:#cfe8fc;--vio:#6d4bf0;--margin:#e8a3a3;
--serif:"Iowan Old Style","Charter","Bitstream Charter","Sitka Text",Cambria,Georgia,serif;--mono:ui-monospace,"Cascadia Mono",Consolas,"Courier New",monospace;--sans:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
*,*::before,*::after{box-sizing:border-box;min-width:0}
html{scroll-behavior:smooth;scroll-padding-top:80px}
body{margin:0;color:var(--ink);font:18px/1.65 var(--serif);-webkit-font-smoothing:antialiased;overflow-x:clip;
background-color:var(--paper);background-image:radial-gradient(rgba(120,100,60,.07) 1px,transparent 1.2px);background-size:5px 5px}
a{color:var(--sky2);text-decoration-thickness:1px;text-underline-offset:3px}
img{max-width:100%;height:auto;display:block}
.wrap{max-width:1120px;margin:0 auto;padding:0 24px}
.sc{font-family:var(--sans);font-size:12.5px;letter-spacing:.14em;text-transform:uppercase;font-weight:700}
/* masthead */
.mast{background:var(--navy);color:#c9d6e8}
.mast .wrap{display:flex;gap:18px;justify-content:space-between;align-items:center;height:34px;font-family:var(--sans);font-size:12px;letter-spacing:.08em;text-transform:uppercase}
.mast span:nth-child(2){font-family:var(--serif);font-style:italic;text-transform:none;letter-spacing:0;font-size:14px;color:#fff}
header.top{position:sticky;top:0;z-index:5;background:rgba(251,248,241,.94);backdrop-filter:blur(8px);border-bottom:3px double var(--navy)}
.top .wrap{display:flex;align-items:center;gap:22px;height:62px}
.brand{display:flex;align-items:center;gap:10px;color:var(--navy);text-decoration:none;font:700 24px/1 var(--serif);letter-spacing:-.01em}
.brand img{width:32px;height:32px}
nav.links{display:flex;gap:22px;margin-left:auto}
nav.links a{color:var(--mute);text-decoration:none;font-family:var(--sans);font-size:12.5px;letter-spacing:.12em;text-transform:uppercase;font-weight:700}
nav.links a:hover{color:var(--navy)}
.lang{font-family:var(--sans);font-size:13px;font-weight:600;border:1.5px solid var(--navy);border-radius:3px;padding:4px 12px;color:var(--navy);text-decoration:none;background:var(--sheet)}
/* hero = title page */
.hero{padding:56px 0 64px}
.hero .wrap{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr);gap:56px;align-items:start}
.sheet{position:relative;background:var(--sheet);border:1px solid var(--line);box-shadow:0 1px 0 #fff inset,0 18px 40px -24px rgba(40,30,10,.35),6px 6px 0 -1px var(--sheet),6px 6px 0 0 var(--line),12px 12px 0 -1px var(--sheet),12px 12px 0 0 var(--line);padding:44px 48px 40px}
.sheet::before{content:"";position:absolute;top:0;bottom:0;left:30px;border-left:1.5px solid var(--margin)}
.runhead{display:flex;white-space:nowrap;font-size:11.5px;justify-content:space-between;gap:12px;color:var(--mute);border-bottom:1px solid var(--line);padding-bottom:10px;margin-bottom:26px}
h1{font:700 clamp(36px,4.6vw,56px)/1.06 var(--serif);letter-spacing:-.02em;margin:0 0 18px;color:var(--navy);text-wrap:balance}
h1 mark,.hl{background:linear-gradient(transparent 55%,var(--skyhl) 55%);color:inherit;padding:0 .06em}
.byline{margin:0 0 24px;font-size:17px}.byline b{font-weight:700}.byline sup{color:var(--vio)}
.byline small{display:block;font-size:14px;color:var(--mute);font-style:italic}
.abstract{border-top:1px solid var(--navy);border-bottom:1px solid var(--navy);padding:14px 0 16px;margin:0 0 22px;text-align:justify;hyphens:auto}
.abstract b{font-family:var(--sans);font-size:12.5px;letter-spacing:.14em;text-transform:uppercase;margin-right:6px}
.kw{font-size:15.5px;color:var(--mute);margin:0 0 26px}.kw b{font-style:normal;color:var(--ink);font-weight:700}.kw i{color:var(--ink)}
.ctas{display:flex;flex-wrap:wrap;gap:12px;align-items:center}
.btn{display:inline-flex;align-items:center;gap:9px;border-radius:4px;padding:13px 20px;font:700 15.5px/1.2 var(--sans);text-decoration:none;min-height:48px}
.btn-main{background:var(--navy);color:#fff;box-shadow:4px 4px 0 var(--sky)}
.btn-main:hover{background:var(--ink)}
.btn-ghost{background:var(--sheet);color:var(--navy);border:1.5px solid var(--navy)}
.btn-ghost:hover{background:var(--skyhl)}
.btn svg{width:18px;height:18px}
@media(max-width:520px){.ctas .btn{width:100%;justify-content:center}}
/* figures */
figure{margin:0}
.plate{position:relative;background-color:#f4f8fc;background-image:linear-gradient(rgba(30,155,240,.13) 1px,transparent 1px),linear-gradient(90deg,rgba(30,155,240,.13) 1px,transparent 1px);background-size:22px 22px;border:1px solid #cfdceb;padding:30px;display:flex;justify-content:center}
.plate img{width:min(100%,340px);border:1px solid var(--navy);box-shadow:5px 5px 0 rgba(15,27,45,.18);background:#fff}
.ribbon{position:absolute;top:-8px;right:34px;width:26px;height:58px;background:var(--vio);clip-path:polygon(0 0,100% 0,100% 100%,50% 80%,0 100%);box-shadow:inset 0 6px 0 rgba(0,0,0,.18)}
figcaption{font-size:15.5px;line-height:1.5;color:var(--mute);margin-top:12px}
figcaption b{color:var(--ink);font-family:var(--sans);font-size:13px;letter-spacing:.06em;text-transform:uppercase;margin-right:4px}
.hero figure{position:sticky;top:110px}
/* sections */
section{padding:76px 0;border-top:1px solid var(--line)}
.kick{display:block;color:var(--vio);margin-bottom:8px}
h2{font:700 clamp(28px,3.4vw,40px)/1.12 var(--serif);letter-spacing:-.015em;margin:0 0 30px;color:var(--navy);text-wrap:balance}
h2 .n{color:var(--sky2);margin-right:.35em;font-variant-numeric:oldstyle-nums}
/* algorithm */
.algo{background:var(--sheet);border-top:2px solid var(--navy);border-bottom:2px solid var(--navy);max-width:880px;font-size:17px}
.algo .cap{border-bottom:1px solid var(--navy);padding:10px 16px}.algo .cap b{font-family:var(--sans);font-size:13px;letter-spacing:.06em;text-transform:uppercase;margin-right:8px}
.algo ol{margin:0;padding:12px 16px 14px 56px;font-family:var(--mono);font-size:15px;line-height:2}
.algo li::marker{color:var(--mute);font-size:13px}
.algo .c{color:#27783f;font-family:var(--serif);font-style:italic;font-size:15.5px;margin-left:10px}
.algo .c::before{content:"▷ "}
.steps{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:28px;list-style:none;padding:0;margin:36px 0 0;max-width:980px}
.steps li{border-left:3px solid var(--sky);padding:2px 0 2px 16px}
.steps h3{margin:0 0 4px;font:700 19px/1.3 var(--serif)}.steps p{margin:0;color:var(--mute);font-size:16.5px}
/* results */
.results{background-image:repeating-linear-gradient(transparent 0 33px,rgba(30,155,240,.10) 33px 34px)}
.feat{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:52px;align-items:center;padding:34px 0}
.feat+.feat{border-top:1px dashed var(--line)}
.feat:nth-child(even) figure{order:-1}
.feat h3{font:700 27px/1.15 var(--serif);margin:0 0 10px;color:var(--navy)}
.feat h3 .n{color:var(--sky2);font-size:.8em;margin-right:.4em}
.feat p{margin:0;color:var(--mute);max-width:32em}
/* citation */
.cite{background:var(--navy);color:#dbe5f2;border-top:0}
.cite h2{color:#fff}.cite h2 .n{color:#7cc4f7}.cite .kick{color:#b6a6ff}
.cite p.lead{color:#b8c6da;max-width:46em;font-size:18.5px}
.cites{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr);gap:24px;margin-top:30px}
.card{background:#fffdf8;color:var(--ink);border-radius:3px;padding:0;overflow:hidden;box-shadow:6px 6px 0 var(--sky)}
.card .tab{font-family:var(--sans);font-size:12px;letter-spacing:.12em;text-transform:uppercase;font-weight:700;background:#efe9db;border-bottom:1px solid var(--line);padding:8px 14px;color:var(--mute)}
.card pre{margin:0;padding:16px;font:14px/1.6 var(--mono);overflow-x:auto;white-space:pre}
.card pre .k{color:var(--vio);font-weight:700}.card pre .id{color:#b3541e}.card pre .f{color:var(--sky2)}
.card .apa{margin:0;padding:16px 16px 18px 40px;text-indent:-24px;font-size:16.5px;line-height:1.6}
/* data availability */
.priv .wrap{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:44px;align-items:start}
.stmt{background:var(--sheet);border:1px solid var(--line);border-left:4px solid var(--vio);padding:22px 26px}
.stmt .sc{color:var(--vio)}
.checks{list-style:none;padding:0;margin:8px 0 0}
.checks li{display:flex;gap:12px;padding:10px 0;border-bottom:1px dotted var(--line)}
.checks li:last-child{border-bottom:0}
.checks li::before{content:"✓";flex:none;font:700 15px/24px var(--sans);width:24px;height:24px;text-align:center;border:1.5px solid var(--sky);color:var(--sky2);border-radius:50%;margin-top:2px}
/* appendix */
details{border-bottom:1px solid var(--line)}
details:first-of-type{border-top:2px solid var(--navy)}
summary{cursor:pointer;font-weight:700;padding:16px 36px 16px 0;list-style:none;position:relative;font-size:18.5px}
summary .q{font-family:var(--sans);font-size:13px;color:var(--vio);margin-right:12px;letter-spacing:.06em}
summary::-webkit-details-marker{display:none}
summary::after{content:"+";position:absolute;right:4px;top:12px;color:var(--sky2);font:400 24px var(--sans)}
details[open] summary::after{content:"–"}
details p{margin:0 0 18px 38px;color:var(--mute)}
/* conclusion */
.final{text-align:center;background-color:var(--sheet)}
.final h2{margin-bottom:10px}.final .ctas{justify-content:center}.final p{color:var(--mute);margin:0 0 26px;font-style:italic}
/* references footer */
footer{background:#f1ebdd;border-top:3px double var(--navy);padding:44px 0 34px;font-size:15.5px}
footer .grid{display:grid;grid-template-columns:minmax(0,1.4fr) minmax(0,.6fr);gap:40px;align-items:start}
footer h2{font-size:22px;margin:0 0 12px}
footer ol{margin:0;padding:0;list-style:none;counter-reset:r}
footer ol li{counter-increment:r;padding-left:38px;text-indent:-38px;margin-bottom:6px;color:var(--mute)}
footer ol li::before{content:"[" counter(r) "]";display:inline-block;width:38px;text-indent:0;color:var(--ink);font-family:var(--mono);font-size:14px}
footer a{word-break:break-word}
.social{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:16px}
.social a{display:grid;place-items:center;width:44px;height:44px;border-radius:4px;background:var(--sheet);border:1.5px solid var(--navy);color:var(--navy)}
.social a:hover,.social a:focus-visible{background:var(--navy);color:#fff}
.social svg{width:20px;height:20px}.social img{width:24px;height:24px}.social a:has(img):hover,.social a:has(img):focus-visible{background:var(--skyhl);color:var(--navy)}
.kofi{display:inline-flex;align-items:center;gap:8px;background:#ff5e5b;color:var(--navy);border-radius:4px;padding:11px 16px;font:700 15px var(--sans);text-decoration:none}
.support{display:flex;flex-wrap:wrap;gap:8px}.kofi svg{width:18px;height:18px;flex-shrink:0}.kofi.paypal{background:#0070ba;color:#fff}
.copy{margin-top:30px;padding-top:16px;border-top:1px solid #d9cfb9;font-size:14px;color:var(--mute);display:flex;flex-wrap:wrap;gap:8px 22px;justify-content:space-between}
:focus-visible{outline:3px solid var(--vio);outline-offset:2px}
@media(max-width:900px){.hero .wrap,.feat,.priv .wrap,.cites,footer .grid{grid-template-columns:minmax(0,1fr)}.feat:nth-child(even) figure{order:0}.steps{grid-template-columns:minmax(0,1fr)}
nav.links{display:none}.lang{margin-left:auto}.hero{padding-top:28px}.sheet{padding:30px 22px 28px 34px}.sheet::before{left:18px}.hero figure{position:static}
.mast span:nth-child(1),.mast span:nth-child(3){display:none}.mast .wrap{justify-content:center}.runhead span:last-child{display:none}.algo .c{display:block;margin-left:0}}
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
EDGE = '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M21 13.5c0 4.5-3.6 7.5-8.2 7.5C7.4 21 3 16.9 3 11.6 3 6.6 7 3 12 3c5.3 0 9 3.4 9 7.6 0 2.6-2.2 4.2-4.9 4.2-2.4 0-4-1.2-4-3 0-1 .5-1.7 1.2-2.2" stroke="currentColor" stroke-width="2" stroke-linecap="round"/><path d="M13.3 9.6c-3.6-.6-6.8 1.9-6.8 5.2 0 2.9 2.6 5.3 6.2 5.6" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>'


def cta(t, lang, place):
    utm = f"?utm_source=paperlens-site&utm_medium=landing&utm_campaign={lang}-{place}"
    chrome = f'<a class="btn btn-main" href="{esc(CHROME_URL + utm)}" rel="noopener">{CHROME}{t["cta_chrome"]}</a>'
    edge = f'<a class="btn btn-ghost" href="{esc(EDGE_URL + utm)}" rel="noopener">{EDGE}{t["cta_edge"]}</a>'
    return f'<div class="ctas">{chrome}{edge}</div>'


def page(lang):
    t = T[lang]
    url = BASE + t["path"]
    r = t["root"]
    sec = t["sec"]
    ids = ["how", "features", "privacy", "faq"]
    nav = "".join(f'<a href="#{i}">{n}</a>' for i, n in zip(ids, t["nav"]))
    app = {
        "@context": "https://schema.org", "@type": "SoftwareApplication", "name": "PaperLens",
        "applicationCategory": "EducationalApplication", "operatingSystem": ["Google Chrome", "Microsoft Edge"],
        "softwareVersion": VERSION, "downloadUrl": [CHROME_URL, EDGE_URL],
        "description": t["desc"], "url": url, "inLanguage": ["en", "es"],
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
        "publisher": {"@type": "Organization", "name": "Korat Solutions", "url": "https://koratsolutions.dev",
                      "sameAs": [s[1] for s in SOCIAL[1:]]},
    }
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]]}
    shots = r + f"assets/{lang}/"
    feats = "".join(
        f'<article class="feat"><div><h3><span class="n">2.{i}</span>{h}</h3><p>{p}</p></div>'
        f'<figure><div class="plate"><img src="{shots}{img + ("_dark" if img == "01_paper" else "")}.webp" width="840" height="1140" loading="lazy" alt="{esc(t["alt"][img])}"></div>'
        f'<figcaption><b>{t["fig"]} {i + 1}.</b>{t["alt"][img]}.</figcaption></figure></article>'
        for i, (img, h, p) in enumerate(t["feats"], start=1))
    algo = "".join(f'<li>{code}{f"<span class=c>{c}</span>" if c else ""}</li>' for code, c in t["algo_lines"])
    steps = "".join(f"<li><h3>{h}</h3><p>{p}</p></li>" for h, p in t["how"])
    faqs = "".join(f'<details><summary><span class="q">A.{i}</span>{q}</summary><p>{a}</p></details>' for i, (q, a) in enumerate(t["faq"], 1))
    social = "".join(f'<a href="{u}" target="_blank" rel="noopener" aria-label="{n}" title="{n}">'
                     + (f'<img src="{r}assets/{p}" width="22" height="22" alt="">' if k == "img" else icon(k, p)) + '</a>'
                     for n, u, p, k in SOCIAL)
    refs = "".join(f'<li>{txt} <a href="{u}" target="_blank" rel="noopener">{u.replace("https://", "")}</a></li>'
                   for txt, (_, u, _p, _k) in zip(t["refs_items"], SOCIAL))
    kws = "; ".join(f"<i>{b}</i>" for b in t["badges"])
    priv_href = f"{r}privacy/{'#es' if lang == 'es' else ''}"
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
<div class="mast"><div class="wrap">{"".join(f"<span>{m}</span>" for m in t['mast'])}</div></div>
<header class="top"><div class="wrap">
<a class="brand" href="{url}"><img src="{r}assets/icon128.png" width="32" height="32" alt="">PaperLens</a>
<nav class="links" aria-label="Main">{nav}</nav>
<a class="lang" href="{t['other']}" hreflang="{'es' if lang == 'en' else 'en'}">{t['other_label']}</a>
</div></header>
<main>
<div class="hero"><div class="wrap">
<article class="sheet">
<div class="runhead sc"><span>PaperLens</span><span>{t['meta']}</span></div>
<h1>{t['h1']}</h1>
<p class="byline"><b>Korat Solutions</b><sup>1</sup><small><sup>1</sup> {t['aff']} · <a href="https://koratsolutions.dev">koratsolutions.dev</a></small></p>
<p class="abstract"><b>{t['abstract']}</b>{t['lead']}</p>
<p class="kw"><b>{t['keywords']}:</b> {kws}</p>
{cta(t, lang, 'hero')}
</article>
<figure><div class="plate"><span class="ribbon" aria-hidden="true"></span><img src="{shots}01_paper.webp" width="840" height="1140" alt="{esc(t['alt']['01_paper'])}" fetchpriority="high"></div>
<figcaption><b>{t['fig']} 1.</b>{t['fig1']}</figcaption></figure>
</div></div>
<section id="how"><div class="wrap"><span class="kick sc">{sec[0]}</span><h2><span class="n">1</span>{t['how_h']}</h2>
<div class="algo"><div class="cap"><b>{t['algo_kw']} 1</b>{t['algo']}</div><ol>{algo}</ol></div>
<ol class="steps">{steps}</ol></div></section>
<section id="features" class="results"><div class="wrap"><span class="kick sc">{sec[1]}</span><h2><span class="n">2</span>{t['feat_h']}</h2>{feats}</div></section>
<section class="cite"><div class="wrap"><span class="kick sc">{sec[2]}</span><h2><span class="n">3</span>{t['cite_h']}</h2><p class="lead">{t['cite_p']}</p>
<div class="cites"><div class="card"><div class="tab">BibTeX · .bib</div><pre>{BIBTEX}</pre></div>
<div class="card"><div class="tab">APA 7</div><p class="apa">{APA}</p></div></div></div></section>
<section id="privacy" class="priv"><div class="wrap"><div><span class="kick sc">{sec[3]}</span><h2><span class="n">4</span>{t['priv_h']}</h2><p><a href="{priv_href}">{t['priv_link']}</a></p></div>
<div class="stmt"><span class="sc">{t['data_stmt']}</span><ul class="checks">{"".join(f"<li>{x}</li>" for x in t['priv'])}</ul></div></div></section>
<section id="faq"><div class="wrap" style="max-width:860px"><span class="kick sc">{sec[4]}</span><h2>{t['faq_h']}</h2>{faqs}</div></section>
<section class="final"><div class="wrap"><span class="kick sc">{sec[5]}</span><h2>{t['final_h']}</h2><p>{t['final_p']}</p>{cta(t, lang, 'final')}</div></section>
</main>
<footer><div class="wrap">
<div class="grid">
<div><h2>{t['refs']}</h2><ol>{refs}<li>{EMAIL}</li></ol></div>
<div><h2>{t['enjoy']}</h2><div class="social" aria-label="{t['follow']}">{social}</div><div class="support"><a class="kofi" href="{KOFI}" target="_blank" rel="noopener noreferrer">{ICON_CUP}{t['donate']}</a><a class="kofi paypal" href="{PAYPAL}" target="_blank" rel="noopener noreferrer">{ICON_PAYPAL}{t['paypal']}</a></div></div>
</div>
<div class="copy"><span>{t['copy']}</span><a href="{priv_href}">{t['privacy']}</a></div>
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
<meta name="description" content="PaperLens privacy policy: no account, no server, no analytics. Your papers and notes stay in your browser; only the optional Crossref lookup sends a DOI.">
<link rel="canonical" href="__BASE__privacy/">
<link rel="icon" href="../assets/icon32.png" type="image/png">
<style>
body{margin:0;background:#fbf8f1;color:#1a2333;font:18px/1.7 "Iowan Old Style","Charter","Sitka Text",Cambria,Georgia,serif}
.wrap{background:#fffdf8;border-left:1px solid #e4dccb;border-right:1px solid #e4dccb}
h1,h2{color:#0f1b2d}h2{border-bottom:1px solid #e4dccb;padding-bottom:4px}
table{font-family:system-ui,"Segoe UI",sans-serif}
.wrap{max-width:760px;margin:0 auto;padding:48px 22px 80px}
a{color:#0966aa}.brand{display:flex;align-items:center;gap:10px;font-weight:800;font-size:20px;color:#0f1b2d;text-decoration:none;margin-bottom:34px}
.brand img{width:36px;height:36px}h1{font-size:34px;line-height:1.1;margin:0 0 6px}h2{font-size:21px;margin:34px 0 8px}
.date{color:#41536b;margin:0 0 20px}.switch{display:inline-block;margin-bottom:24px;font-size:15px}
table{border-collapse:collapse;width:100%;font-size:15px;margin:8px 0}td,th{border-bottom:1px solid #d9e2ee;padding:9px 8px 9px 0;text-align:left;vertical-align:top}
hr{border:0;border-top:3px double #0f1b2d;margin:56px 0}
</style>
</head>
<body><div class="wrap">
<a class="brand" href="../"><img src="../assets/icon128.png" width="36" height="36" alt="">PaperLens</a>
<a class="switch" href="#es">Leer en español ↓</a>
<h1>Privacy Policy</h1>
<p class="date">Last updated: December 22, 2026 · Version @VERSION@</p>
<p>PaperLens is a Chrome and Edge extension by Korat Solutions that helps you read academic papers and take structured notes. This policy explains what it does with data. In short: <strong>PaperLens does not collect, share or sell any personal data.</strong> The only thing it ever sends out is a paper's DOI to Crossref, and only when you press "Complete from DOI".</p>
<h2>Data stored on your device</h2>
<p>Everything you save in PaperLens stays in your own browser, in <code>chrome.storage.local</code>: the papers you save (title, URL, authors, year, journal, volume, issue, pages, DOI, abstract, section headings, and the suggested notes and key figures taken from the paper), your notes, including a temporary copy of what you are typing, your checklist, status, rating, tags and collections, your reading templates, and your settings (language, theme, whether the icon opens the side panel, when you last exported a backup, and how many times the review request has been shown). Korat Solutions has no server and never receives this data. Uninstalling the extension deletes it; you can export a JSON backup first. Exports (Excel, CSV, Obsidian, BibTeX, RIS, Markdown) and imports (BibTeX, RIS, PubMed, JSON) are files you download or choose on your own computer; they never pass through a server.</p>
<h2>What PaperLens reads and when</h2>
<table><tr><th>Permission</th><th>Why</th></tr>
<tr><td>activeTab, scripting</td><td>When you click the PaperLens icon, it reads the title, URL and academic metadata of that tab only, to save the paper. If the tab shows a PDF, or a PDF from the same site, PaperLens downloads that PDF again from that site to read it on your device. That request carries your session on that site, as when your browser opened the PDF, so journals you access through your university work. PaperLens does not read or store your cookies. It does not read other tabs or browse in the background, and it does not change the page.</td></tr>
<tr><td>Optional access to a site</td><td>If a paper shows a PDF hosted on another site, your browser asks your permission for that site. With it, PaperLens downloads that PDF directly from the site, without sending your cookies, and reads it on your device. The side panel asks for access to the pages you open only if you press "Allow reading pages", so it can show the paper of the tab in front; it reads a page only when you save a paper, open one you saved from a link, or send text to a note. You can decline.</td></tr>
<tr><td>Optional access to api.crossref.org</td><td>Only if you press "Complete from DOI". Your browser asks your permission the first time. PaperLens then sends that paper's DOI, and nothing else, to Crossref's public REST API (api.crossref.org) and fills in the missing title, authors, year, journal, volume, issue, pages and abstract from the reply. It sends no notes, no cookies, no email and no identifier, and asks before replacing details you already had. Crossref receives the request like any website visit (including your IP address) under its own privacy policy: <a href="https://www.crossref.org/privacy/">crossref.org/privacy</a>.</td></tr>
<tr><td>sidePanel</td><td>Opens PaperLens next to the page, when you ask for it.</td></tr>
<tr><td>storage</td><td>Keeps your library in this browser.</td></tr>
<tr><td>contextMenus, notifications</td><td>"Save to PaperLens" on a link, which also reads the text of that link in the page to use it as the title; "Add to PaperLens" on selected text; and their confirmation notices.</td></tr>
<tr><td>Keyboard shortcuts</td><td>When you press a PaperLens shortcut, it reads the text you selected in that tab, only at that moment, and adds it to your note.</td></tr></table>
<h2>Local AI drafts (optional)</h2>
<p>In browsers that include a built-in AI model running on your device (such as Chrome on a supported computer), Quick extract can draft your empty notes. Only when you press the button, PaperLens gives the paper's text to that on-device model through the browser's Prompt API. The model runs on your computer: PaperLens does not send the text to Korat Solutions or to any AI service. The first time, the browser itself downloads its model from its maker, as part of the browser. Drafts are stored with the paper, marked as AI drafts, until you add or discard them.</p>
<h2>What PaperLens does not do</h2>
<p>No account or sign-up. No analytics, tracking, advertising or cookies. No data sold or shared with third parties; the only request to a third party is the Crossref lookup you start yourself. No remote code: everything, including the bundled PDF reader (pdf.js), ships inside the extension.</p>
<h2>Links in the extension</h2>
<p>The menu links to koratsolutions.dev, to Korat Solutions on Instagram, X, TikTok and YouTube, and to Ko-fi and PayPal to support the project. They open only when you click them, and those sites have their own privacy policies.</p>
<h2>Children</h2>
<p>PaperLens is not directed at children under 13 and collects no data from anyone.</p>
<h2>Changes and contact</h2>
<p>If this policy changes, the date above will change too. Questions: <a href="mailto:__EMAIL__">__EMAIL__</a> (also shown as text: __EMAIL__) · <a href="https://koratsolutions.dev">koratsolutions.dev</a></p>
<hr>
<section id="es" lang="es">
<h1>Política de privacidad</h1>
<p class="date">Última actualización: 22 de diciembre de 2026 · Versión @VERSION@</p>
<p>PaperLens es una extensión de Korat Solutions para Chrome y Edge que permite leer artículos académicos y guardar notas estructuradas. Esta política explica qué hace con los datos. En resumen: <strong>PaperLens no recopila, comparte ni vende datos personales.</strong> Lo único que envía fuera es el DOI de un paper a Crossref, y solo cuando pulsas «Completar desde DOI».</p>
<h2>Datos guardados en tu equipo</h2>
<p>Todo lo que guardas en PaperLens se queda en tu propio navegador, en <code>chrome.storage.local</code>: los papers que guardas (título, URL, autores, año, revista, volumen, número, páginas, DOI, resumen, títulos de sección, y las notas sugeridas y cifras clave tomadas del paper), tus notas, incluida una copia temporal de lo que estás escribiendo, tu checklist, estado, valoración, etiquetas y colecciones, tus plantillas de lectura y tus ajustes (idioma, tema, si el icono abre el panel lateral, cuándo exportaste la última copia y cuántas veces se mostró la invitación a dejar una reseña). Korat Solutions no tiene servidor y nunca recibe estos datos. Al desinstalar la extensión se borran; antes puedes exportar una copia en JSON. Las exportaciones (Excel, CSV, Obsidian, BibTeX, RIS, Markdown) y las importaciones (BibTeX, RIS, PubMed, JSON) son archivos que descargas o eliges en tu propio equipo; nunca pasan por un servidor.</p>
<h2>Qué lee PaperLens y cuándo</h2>
<table><tr><th>Permiso</th><th>Para qué</th></tr>
<tr><td>activeTab, scripting</td><td>Cuando haces clic en el icono de PaperLens, lee el título, la URL y los metadatos académicos solo de esa pestaña, para guardar el paper. Si la pestaña muestra un PDF, o un PDF del mismo sitio, PaperLens vuelve a descargar ese PDF desde ese sitio para leerlo en tu equipo. Esa descarga usa tu sesión en ese sitio, igual que cuando el navegador abrió el PDF, así que funciona con las revistas a las que entras desde tu universidad. PaperLens no lee ni guarda tus cookies. No lee otras pestañas ni navega en segundo plano, y no modifica la página.</td></tr>
<tr><td>Acceso opcional a un sitio</td><td>Si un paper muestra un PDF alojado en otro sitio, el navegador te pide permiso para ese sitio. Con él, PaperLens descarga ese PDF directo desde el sitio, sin enviar tus cookies, y lo lee en tu equipo. El panel lateral pide acceso a las páginas que abres solo si pulsas «Permitir leer páginas», para mostrar el paper de la pestaña de enfrente; lee una página solo cuando guardas un paper, abres uno que guardaste desde un enlace o envías texto a una nota. Puedes negarlo.</td></tr>
<tr><td>Acceso opcional a api.crossref.org</td><td>Solo si pulsas «Completar desde DOI». El navegador te pide permiso la primera vez. Entonces PaperLens envía el DOI de ese paper, y nada más, a la API REST pública de Crossref (api.crossref.org) y completa con la respuesta el título, los autores, el año, la revista, el volumen, el número, las páginas y el resumen que falten. No envía notas, cookies, correo ni identificadores, y pregunta antes de reemplazar datos que ya tenías. Crossref recibe la consulta como cualquier visita a un sitio web (incluida tu dirección IP), bajo su propia política de privacidad: <a href="https://www.crossref.org/privacy/">crossref.org/privacy</a>.</td></tr>
<tr><td>sidePanel</td><td>Abre PaperLens junto a la página, cuando tú lo pides.</td></tr>
<tr><td>storage</td><td>Guarda tu biblioteca en este navegador.</td></tr>
<tr><td>contextMenus, notifications</td><td>«Guardar en PaperLens» sobre un enlace, que además lee el texto de ese enlace en la página para usarlo como título; «Añadir a PaperLens» sobre texto seleccionado; y sus avisos de confirmación.</td></tr>
<tr><td>Atajos de teclado</td><td>Cuando pulsas un atajo de PaperLens, lee el texto que seleccionaste en esa pestaña, solo en ese momento, y lo añade a tu nota.</td></tr></table>
<h2>Borradores con IA local (opcional)</h2>
<p>En los navegadores que traen un modelo de IA integrado que corre en tu equipo (como Chrome en un equipo compatible), la extracción rápida puede redactar tus notas vacías. Solo cuando pulsas el botón, PaperLens le pasa el texto del paper a ese modelo local mediante la Prompt API del navegador. El modelo corre en tu computador: PaperLens no envía el texto a Korat Solutions ni a ningún servicio de IA. La primera vez, el propio navegador descarga su modelo desde su fabricante, como parte del navegador. Los borradores se guardan con el paper, marcados como borradores de IA, hasta que los añades o descartas.</p>
<h2>Lo que PaperLens no hace</h2>
<p>Sin cuenta ni registro. Sin analítica, rastreo, publicidad ni cookies. No vende ni comparte datos con terceros; la única consulta a un tercero es la de Crossref, que inicias tú. Sin código remoto: todo, incluido el lector de PDF (pdf.js), va dentro de la extensión.</p>
<h2>Enlaces en la extensión</h2>
<p>El menú enlaza a koratsolutions.dev, a Korat Solutions en Instagram, X, TikTok y YouTube, y a Ko-fi y PayPal para apoyar el proyecto. Solo se abren si haces clic, y esos sitios tienen sus propias políticas de privacidad.</p>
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
        PRIVACY.replace("@VERSION@", VERSION).replace("__BASE__", BASE).replace("__EMAIL__", EMAIL).replace(" (also shown as text: " + EMAIL + ")", ""), encoding="utf-8")
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{BASE}{p}</loc><lastmod>2026-12-22</lastmod></url>\n" for p in ("", "es/", "privacy/"))
        + "</urlset>\n", encoding="utf-8")
    print("built")


if __name__ == "__main__":
    main()
