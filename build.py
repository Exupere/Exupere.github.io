#!/usr/bin/env python3
"""Génère le site statique (FR à la racine, EN dans /en/). Lancer : python3 build.py"""
import os, html

V = "20261215e"
ROOT = os.path.dirname(os.path.abspath(__file__))
E = html.escape

EMAIL = "exuperehounkpe@gmail.com"
PHONE = "+1 (581) 688-3102"
PHONE_TEL = "+15816883102"
SOCIAL = {  # remplace les # par tes vrais liens
    "linkedin": "https://www.linkedin.com/in/axel-hounkpe-281551237/",
    "behance": "https://www.behance.net/sdjrohounkpe",
}
CV = "assets/cv/CV_Axel_Hounkpe.pdf"

# ------------------------------------------------------------------ textes
T = {
 "fr": {
  "lang": "fr", "other": "en",
  "nav": ["Projets", "À propos", "Contact"],
  "cv": "Télécharger mon CV", "contact_btn": "Me contacter",
  "title": "Axel Hounkpe · Designer graphique, branding & UX/UI",
  "desc": "Portfolio d’Axel Hounkpe, designer basé à Québec : identité visuelle, UX/UI et motion design.",
  "hero_t": "Bonjour, moi c’est Axel.",
  "hero_p": "Designer basé à Québec, j’explore les liens entre identité visuelle et expérience utilisateur pour créer des univers de marque cohérents.",
  "hero_btn": "Voir mes projets ↓", "scroll": "Faites défiler",
  "work_eb": "Portfolio", "work_t": "Mes projets",
  "filters": ["Tout", "Branding", "UX/UI"], "keep": "Continuez à défiler →", "view": "Voir",
  "about_eb": "À propos", "about_t": "J’ai commencé par le code puis j’ai viré en design graphique.",
  "about_p": "J’ai d’abord étudié le génie logiciel. Lors d’un projet de site web, je me suis chargé des maquettes pendant que mon équipe codait, et j’ai compris que c’était le côté créatif qui m’animait. Aujourd’hui, je termine un baccalauréat en design graphique à l’Université Laval et je crée des logos et des sites web en pige depuis trois ans. Comprendre le code m’aide à concevoir des interfaces réalistes, faciles à intégrer.",
  "cols": [("Expertises", ["Identité visuelle", "UX/UI design", "Motion design"]),
           ("Outils", ["Figma", "Illustrator · Photoshop", "InDesign"]),
           ("Disponibilité", ["Contrats et pige", "Québec et à distance", "Français et anglais"])],
  "f_eb": "Contact", "f_t": "Bonjour,",
  "f_p": "Je serai ravi d’écouter vos idées, vos défis, ou simplement d’échanger autour d’un projet.",
  "f_int": "Vous êtes intéressé par…", "chips": ["Branding", "UX/UI", "Application mobile", "Autre"],
  "f_you": "À propos de vous…", "f_name": "Votre nom *", "f_mail": "Votre e-mail *", "f_msg": "Un résumé de votre projet",
  "f_send": "Envoyer le message", "f_role": "Designer graphique · Branding & UX/UI", "f_top": "Retour en haut ↑",
  "f_ok": "Merci ! Votre logiciel de courriel va s’ouvrir avec le message prêt à envoyer.",
  "loc": "Québec, Canada",
  "back": "← Tous les projets", "client": "Client", "deliv": "Livrables", "defi": "Le défi",
  "next_eb": "Et ensuite ?", "next_t": "Découvrir d’autres projets",
  "prev": "← Précédent", "nxt": "Suivant →", "cta": "Parlez-moi de votre projet",
  "snd_on": "Activer le son", "snd_off": "Couper le son",
  "pdir": "projets",
 },
 "en": {
  "lang": "en", "other": "fr",
  "nav": ["Work", "About", "Contact"],
  "cv": "Download CV", "contact_btn": "Get in touch",
  "title": "Axel Hounkpe · Graphic designer, branding & UX/UI",
  "desc": "Portfolio of Axel Hounkpe, a Québec-based designer: visual identity, UX/UI and motion design.",
  "hero_t": "Hi, I’m Axel.",
  "hero_p": "A Québec-based designer exploring the link between visual identity and user experience to build consistent brand worlds.",
  "hero_btn": "See my work ↓", "scroll": "Scroll",
  "work_eb": "Portfolio", "work_t": "My projects",
  "filters": ["All", "Branding", "UX/UI"], "keep": "Keep scrolling →", "view": "View",
  "about_eb": "About", "about_t": "I started out in code, then switched to graphic design.",
  "about_p": "I first studied software engineering. On a website project, I took charge of the mockups while my team wrote the code, and I realized the creative side was what drove me. Today I’m finishing a bachelor’s in graphic design at Université Laval, and I’ve been freelancing on logos and websites for three years. Understanding code helps me design realistic interfaces that are easy to build.",
  "cols": [("Expertise", ["Visual identity", "UX/UI design", "Motion design"]),
           ("Tools", ["Figma", "Illustrator · Photoshop", "InDesign"]),
           ("Availability", ["Contracts and freelance", "Québec and remote", "French and English"])],
  "f_eb": "Contact", "f_t": "Hello,",
  "f_p": "I’d love to hear your ideas, your challenges, or simply chat about a project.",
  "f_int": "You’re interested in…", "chips": ["Branding", "UX/UI", "Mobile app", "Other"],
  "f_you": "About you…", "f_name": "Your name *", "f_mail": "Your email *", "f_msg": "A summary of your project",
  "f_send": "Send message", "f_role": "Graphic designer · Branding & UX/UI", "f_top": "Back to top ↑",
  "f_ok": "Thank you! Your email app will open with the message ready to send.",
  "loc": "Québec, Canada",
  "back": "← All projects", "client": "Client", "deliv": "Deliverables", "defi": "The challenge",
  "next_eb": "What’s next?", "next_t": "Explore more projects",
  "prev": "← Previous", "nxt": "Next →", "cta": "Tell me about your project",
  "snd_on": "Sound on", "snd_off": "Sound off",
  "pdir": "projects",
 },
}

# ------------------------------------------------------------------ projets
# blocs : ("full", img) | ("half", img, img) | ("defi", img) | ("video", key) | ("phone", key)
P = [
 dict(slug="ecogestimmo-identite", name="Ecogestimmo", tag="branding", card="card-eco-identite",
      video=("eco-identite", "#23585e"),
      fr=dict(cat="Identité visuelle · 2026", ccat="Immobilier · Identité visuelle", client="Digit Consults",
              deliv=["Logo & monogramme", "Identité visuelle", "Papeterie", "Signalétique & affichage"],
              line="On veille sur votre bien, que vous le louiez ou que vous y viviez.",
              defi="Rassurer à la fois les propriétaires et les locataires, sans tomber dans les clichés de l’immobilier. J’ai construit une identité chaleureuse autour d’un toit protecteur et du monogramme eG.",
              alt={"eco-id-01-papeterie": "Papeterie Ecogestimmo", "eco-id-02-porte-cles": "Porte-clés en cuir avec le monogramme eG", "eco-id-03-abribus": "Affiche Ecogestimmo dans un abribus", "eco-id-04-totem-rue": "Totem publicitaire dans la rue", "eco-id-05-totem-hall": "Totem numérique dans un hall", "eco-id-06-palissade": "Palissade de chantier Ecogestimmo", "eco-id-07-icone": "Icône d’application Ecogestimmo"}),
      en=dict(cat="Visual identity · 2026", ccat="Real estate · Visual identity", client="Digit Consults",
              deliv=["Logo & monogram", "Visual identity", "Stationery", "Signage & posters"],
              line="We look after your property, whether you rent it out or live in it.",
              defi="Reassure owners and tenants alike, without falling into real-estate clichés. I built a warm identity around a protective roof and the eG monogram.",
              alt={"eco-id-01-papeterie": "Ecogestimmo stationery", "eco-id-02-porte-cles": "Leather key ring with the eG monogram", "eco-id-03-abribus": "Ecogestimmo poster in a bus shelter", "eco-id-04-totem-rue": "Street advertising totem", "eco-id-05-totem-hall": "Digital totem in a lobby", "eco-id-06-palissade": "Ecogestimmo construction hoarding", "eco-id-07-icone": "Ecogestimmo app icon"}),
      blocks=[("full", "eco-id-01-papeterie"), ("half", "eco-id-02-porte-cles", "eco-id-03-abribus"),
              ("defi", "eco-id-04-totem-rue"), ("full", "eco-id-05-totem-hall"),
              ("full", "eco-id-06-palissade"), ("full", "eco-id-07-icone")]),
 dict(slug="ecogestimmo-site-web", name="Ecogestimmo", tag="ux", card="card-eco-site",
      video=("eco-site", "#23585e"),
      fr=dict(cat="Refonte du site web · 2026", ccat="Immobilier · Refonte du site web", client="Digit Consults",
              deliv=["Landing page", "Fiche bien", "Espace locataire", "User flows & prototype"],
              line="On veille sur votre bien, que vous le louiez ou que vous y viviez.",
              defi="Le site existant était dense et difficile à parcourir. J’ai simplifié la recherche de biens et créé un espace locataire pour payer son loyer en quelques clics.",
              alt={"eco-site-flux-navigation": "User flow : navigation du site web", "eco-site-hero": "Hero du site Ecogestimmo", "eco-site-flux-locataire": "User flow : parcours locataire", "eco-site-connexion": "Écran de connexion locataire", "eco-site-dashboard": "Tableau de bord du locataire", "eco-site-loyer": "Écran Mon loyer", "eco-site-paiement": "Paiement confirmé"}),
      en=dict(cat="Website redesign · 2026", ccat="Real estate · Website redesign", client="Digit Consults",
              deliv=["Landing page", "Property page", "Tenant portal", "User flows & prototype"],
              line="We look after your property, whether you rent it out or live in it.",
              defi="The existing site was dense and hard to navigate. I simplified the property search and created a tenant portal to pay rent in a few clicks.",
              alt={"eco-site-flux-navigation": "User flow: website navigation", "eco-site-hero": "Ecogestimmo website hero", "eco-site-flux-locataire": "User flow: tenant journey", "eco-site-connexion": "Tenant login screen", "eco-site-dashboard": "Tenant dashboard", "eco-site-loyer": "My rent screen", "eco-site-paiement": "Payment confirmed"}),
      blocks=[("flow", "eco-site-flux-navigation"), ("full", "eco-site-hero"), ("flow", "eco-site-flux-locataire"),
              ("full", "eco-site-connexion"), ("full", "eco-site-dashboard"),
              ("defi", "eco-site-loyer"), ("full", "eco-site-paiement")]),
 dict(slug="skinnies", name="Skinnies", tag="branding", card="card-skinnies",
      video=("skinnies", "#3159a5"),
      fr=dict(cat="Branding · 2026", ccat="Restauration · Branding", client="Projet personnel (concept)",
              deliv=["Nom & logo", "Identité visuelle", "Packaging", "Affichage & réseaux sociaux"],
              line="Une marque de burgers où l’on prend du volume.",
              defi="Skinny veut dire « très mince », et pourtant ici, le burger prend des étages et grossit autant qu’on le veut. Avec « On prend du volume », le on désigne à la fois le burger et les personnes minces qui veulent prendre du volume.",
              alt={"skin-hero": "Hero du site Skinnies", "skin-01-mur": "Mur d’affiches Skinnies", "skin-02-teeshirts": "Tee-shirts de l’équipe", "skin-03-sac": "Sac Skinnies", "skin-04-casquette": "Casquette brodée Skinnies", "skin-05-instagram": "Publications Instagram", "skin-06-volume": "Emballage Volume", "skin-07-drive": "Service au volant"}),
      en=dict(cat="Branding · 2026", ccat="Food · Branding", client="Personal project (concept)",
              deliv=["Name & logo", "Visual identity", "Packaging", "Posters & social media"],
              line="A burger brand where everyone bulks up.",
              defi="Skinny means “very thin”, yet here the burger stacks up and grows as big as you want. In “On prend du volume” (“we’re bulking up”), the “we” means both the burger and thin people who want to bulk up.",
              alt={"skin-hero": "Skinnies website hero", "skin-01-mur": "Skinnies poster wall", "skin-02-teeshirts": "Staff T-shirts", "skin-03-sac": "Skinnies bag", "skin-04-casquette": "Embroidered Skinnies cap", "skin-05-instagram": "Instagram posts", "skin-06-volume": "Volume wrapper", "skin-07-drive": "Drive-through"}),
      blocks=[("full", "skin-hero"), ("full", "skin-01-mur"), ("half", "skin-02-teeshirts", "skin-03-sac"),
              ("defi", "skin-04-casquette"), ("full", "skin-05-instagram"), ("full", "skin-06-volume"),
              ("full", "skin-07-drive")]),
 dict(slug="sojahoue", name="Sojahoué", tag="ux", card="card-sojahoue",
      video=("soja-transformateur", "#e2dcd0", "phone"),
      fr=dict(cat="Application mobile · 2026", ccat="Agriculture · Application mobile", client="Projet de fin d’études (collaboration)",
              deliv=["User flows", "Design system", "App consommateur", "Espace producteur"],
              line="Le soja local, du producteur jusqu’à l’assiette.",
              defi="Rapprocher les producteurs de soja des consommateurs. L’application permet de commander près de chez soi, l’espace producteur de gérer ses produits et ses commandes.",
              alt={"soja-flux-transformateur": "User flow : parcours transformateur", "soja-flux-producteur": "User flow : parcours producteur", "soja-01-main": "L’application Sojahoué en main", "soja-02-ecrans": "Écrans de l’application", "soja-03-icone": "Icône de l’application", "soja-04-vue": "Vue d’ensemble des écrans"}),
      en=dict(cat="Mobile app · 2026", ccat="Agriculture · Mobile app", client="Final-year project (collaboration)",
              deliv=["User flows", "Design system", "Consumer app", "Producer space"],
              line="Local soy, from the farm to your plate.",
              defi="Bring soy farmers closer to consumers. The app lets people order close to home, and the producer space lets farmers manage their products and orders.",
              alt={"soja-flux-transformateur": "User flow: processor journey", "soja-flux-producteur": "User flow: producer journey", "soja-01-main": "The Sojahoué app in hand", "soja-02-ecrans": "App screens", "soja-03-icone": "App icon", "soja-04-vue": "Screens overview"}),
      blocks=[("flow", "soja-flux-transformateur"), ("phone", "soja-producteur"), ("flow", "soja-flux-producteur"),
              ("full", "soja-01-main"), ("full", "soja-02-ecrans"), ("defi", "soja-03-icone"), ("full", "soja-04-vue")]),
]

TRAIL = ["eco-id-01-papeterie", "skin-01-mur", "eco-id-02-porte-cles", "skin-04-casquette", "soja-01-main",
         "eco-site-hero", "skin-03-sac", "eco-id-04-totem-rue", "soja-03-icone", "skin-05-instagram",
         "eco-id-06-palissade", "skin-07-drive", "eco-site-dashboard", "eco-id-07-icone"]

# ------------------------------------------------------------------ helpers
def url_page(lang, slug=None):
    base = "" if lang == "fr" else "en/"
    if slug is None:
        return base + "index.html"
    return base + T[lang]["pdir"] + "/" + slug + ".html"

def head(lang, r, title, desc):
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:image" content="https://exupere.github.io/assets/img/card-skinnies.jpg">
<link rel="icon" href="{r}assets/img/favicon.svg" type="image/svg+xml">
<link rel="preload" href="{r}assets/fonts/rethink-sans-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{r}assets/fonts/manrope-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}assets/css/style.css?v={V}">
<script>document.documentElement.classList.add("js")</script>
</head>
"""

def btn(label, href, kind="primary", extra=""):
    return f'<a class="btn btn--{kind}" href="{href}"{extra}><span class="btn__dots" aria-hidden="true"></span><span class="btn__label">{E(label)}</span></a>'

def navbar(lang, r, slug, home):
    t = T[lang]
    h = "" if home else r + url_page(lang)
    other = r + url_page(t["other"], slug)
    fr_cls = ' class="is-on"' if lang == "fr" else ""
    en_cls = ' class="is-on"' if lang == "en" else ""
    fr_href = other if lang == "en" else "#"
    en_href = other if lang == "fr" else "#"
    return f"""<header class="nav" data-nav>
  <a class="nav__logo" href="{r}{url_page(lang)}" aria-label="Axel Hounkpe">Axel H.</a>
  <nav class="nav__links" aria-label="Menu">
    <a href="{h}#projets">{t['nav'][0]}</a><a href="{h}#a-propos">{t['nav'][1]}</a><a href="#contact" data-to-contact>{t['nav'][2]}</a>
  </nav>
  <div class="nav__right">
    <div class="nav__lang"><a href="{fr_href}" hreflang="fr"{fr_cls}>FR</a><span>/</span><a href="{en_href}" hreflang="en"{en_cls}>EN</a></div>
    {btn(t['cv'], r + CV + "?v=" + V, 'outline', ' download')}
    {btn(t['contact_btn'], '#contact', 'primary', ' data-to-contact')}
  </div>
</header>
"""

ICONS = {
 "linkedin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><rect x="3" y="3" width="18" height="18" rx="4"/><path d="M8 10.5V16M8 7.6v.1M11.5 16v-3.2c0-1.4.9-2.3 2.1-2.3s1.9.9 1.9 2.3V16M11.5 10.5V16" stroke-linecap="round"/></svg>',
 "behance": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M3 6.5h5.2c1.9 0 3 1 3 2.5 0 1-.6 1.7-1.4 2 1.1.3 1.8 1.2 1.8 2.4 0 1.8-1.4 3-3.4 3H3V6.5zm2 1.7v2.8h2.8c.9 0 1.4-.5 1.4-1.4s-.5-1.4-1.4-1.4H5zm0 4.4v3.1h3.1c1 0 1.6-.6 1.6-1.6s-.6-1.5-1.6-1.5H5zM17.2 9.4c2.3 0 3.6 1.6 3.5 4.2h-5.3c.1 1.3.9 2 2 2 .8 0 1.4-.4 1.6-1h1.6c-.4 1.6-1.6 2.5-3.3 2.5-2.2 0-3.6-1.5-3.6-3.8 0-2.4 1.4-3.9 3.5-3.9zm-1.8 3h3.6c-.1-1-.8-1.7-1.8-1.7s-1.7.7-1.8 1.7zM14.9 7h4.6v1.2h-4.6z"/></svg>',
 "instagram": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="3.8"/><circle cx="17.2" cy="6.8" r=".6" fill="currentColor"/></svg>',
 "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><rect x="3.5" y="5.5" width="17" height="13" rx="2"/><path d="m4 7 8 6 8-6"/></svg>',
 "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M6.5 3.8h3l1.5 4-2 1.3a10 10 0 0 0 5.9 5.9l1.3-2 4 1.5v3a2 2 0 0 1-2.2 2A16.5 16.5 0 0 1 4.5 6a2 2 0 0 1 2-2.2z" stroke-linejoin="round"/></svg>',
 "pin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M12 21s-6.5-5.4-6.5-11a6.5 6.5 0 0 1 13 0c0 5.6-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.3"/></svg>',
}

def footer(lang, r):
    t = T[lang]
    chips = "".join(f'<button type="button" class="chip{" is-on" if i == 0 else ""}" aria-pressed="{"true" if i == 0 else "false"}">{E(c)}</button>' for i, c in enumerate(t["chips"]))
    soc = "".join(f'<a class="ico" href="{SOCIAL[k]}" target="_blank" rel="noopener" aria-label="{k.title()}">{ICONS[k]}</a>' for k in ["linkedin", "behance"])
    return f"""<footer class="foot" id="contact">
  <div class="foot__grid">
    <div class="foot__left">
      <p class="eyebrow eyebrow--light" data-reveal>{t['f_eb']}</p>
      <h2 class="foot__title" data-split>{t['f_t']}</h2>
      <p class="foot__intro" data-reveal>{E(t['f_p'])}</p>
      <div class="foot__soc" data-reveal>{soc}</div>
      <ul class="foot__info" data-reveal>
        <li><span class="ico">{ICONS['mail']}</span><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li><span class="ico">{ICONS['phone']}</span><a href="tel:{PHONE_TEL}">{PHONE}</a></li>
        <li><span class="ico">{ICONS['pin']}</span><span>{t['loc']}</span></li>
      </ul>
    </div>
    <form class="foot__form" data-form data-mail="{EMAIL}" data-ok="{E(t['f_ok'])}" novalidate>
      <h3 data-reveal>{E(t['f_int'])}</h3>
      <div class="chips" data-reveal>{chips}</div>
      <h3 data-reveal>{E(t['f_you'])}</h3>
      <label class="field" data-reveal><span>{E(t['f_name'])}</span><input name="name" required autocomplete="name"></label>
      <label class="field" data-reveal><span>{E(t['f_mail'])}</span><input name="email" type="email" required autocomplete="email"></label>
      <label class="field" data-reveal><span>{E(t['f_msg'])}</span><textarea name="msg" rows="3"></textarea></label>
      <button class="btn btn--primary btn--glow" type="submit" data-reveal><span class="btn__dots" aria-hidden="true"></span><span class="btn__label">{E(t['f_send'])} →</span></button>
      <p class="foot__ok" role="status" aria-live="polite"></p>
    </form>
  </div>
  <div class="foot__bar">
    <span>© 2026 Axel Hounkpe</span><span>{E(t['f_role'])}</span><a href="#top" data-top>{E(t['f_top'])}</a>
  </div>
</footer>
"""

def scripts(r, page):
    return f"""<div class="cursor is-hidden" aria-hidden="true"><span class="cursor__ring"></span><span class="cursor__dot"></span><span class="cursor__label"></span></div>
<script src="{r}assets/js/vendor/gsap.min.js"></script>
<script src="{r}assets/js/vendor/ScrollTrigger.min.js"></script>
<script src="{r}assets/js/vendor/lenis.min.js"></script>
<script src="{r}assets/js/main.js?v={V}"></script>
</body>
</html>
"""

def img(r, name, alt, cls="", eager=False):
    load = "eager" if eager else "lazy"
    return f'<img src="{r}assets/img/{name}.jpg?v={V}" alt="{E(alt)}" loading="{load}" decoding="async" class="{cls}">'

def card(lang, r, p, i, small=False):
    t = T[lang]; d = p[lang]
    href = r + url_page(lang, p["slug"])
    if small:
        return f"""<a class="mini" href="{href}" data-cursor="{t['view']}" data-reveal>
      <div class="mini__img">{img(r, p['card'], p['name'])}</div>
      <p class="mini__cat">{E(d['ccat'])}</p><p class="mini__name">{E(p['name'])}</p></a>"""
    return f"""<article class="card" data-tag="{p['tag']}">
      <a class="card__visual" href="{href}" data-cursor="{t['view']}">{img(r, p['card'], p['name'] + ' · ' + d['ccat'], eager=i < 2)}</a>
      <div class="card__info">
        <div><p class="card__cat">{E(d['ccat'])}</p><h3 class="card__name"><a href="{href}">{E(p['name'])}</a></h3></div>
        <div class="card__num"><span>{i+1:02d}</span><a class="arrow" href="{href}" aria-label="{E(p['name'])}">↗</a></div>
      </div>
    </article>"""

# ------------------------------------------------------------------ pages
def page_home(lang):
    t = T[lang]; r = "" if lang == "fr" else "../"
    trail = ",".join(f"{r}assets/img/{n}.jpg" for n in TRAIL)
    cards = "\n    ".join(card(lang, r, p, i) for i, p in enumerate(P))
    cols = "".join(f'<div class="about__col" data-reveal><p class="label">{E(h)}</p><p class="about__list">{"<br>".join(E(x) for x in items)}</p></div>' for h, items in t["cols"])
    filt = "".join(f'<button type="button" class="pill{" is-on" if i == 0 else ""}" data-filter="{f}" aria-pressed="{"true" if i == 0 else "false"}">{E(lbl)}</button>' for i, (f, lbl) in enumerate(zip(["all", "branding", "ux"], t["filters"])))
    return head(lang, r, t["title"], t["desc"]) + f"""<body class="is-home" id="top">
{navbar(lang, r, None, True)}
<main>
  <section class="hero" data-trail="{trail}">
    <div class="hero__inner">
      <h1 class="hero__title" data-split>{E(t['hero_t'])}</h1>
      <p class="hero__lead" data-reveal>{E(t['hero_p'])}</p>
      <div data-reveal>{btn(t['hero_btn'], '#projets', 'primary', ' data-scrollto="#projets"')}</div>
    </div>
    <p class="hero__scroll">{E(t['scroll'])}</p>
  </section>

  <section class="work" id="projets">
    <div class="work__pin">
      <div class="work__head">
        <div><p class="eyebrow" data-reveal>{t['work_eb']}</p><h2 class="h2" data-split>{E(t['work_t'])}</h2></div>
        <div class="work__filters" role="group" aria-label="Filtres">{filt}</div>
      </div>
      <div class="work__track">
    {cards}
      </div>
      <div class="work__foot">
        <span>{E(t['keep'])}</span>
        <div class="work__count"><span data-count>01 / 04</span><span class="work__bar"><i data-bar></i></span></div>
      </div>
    </div>
  </section>

  <section class="about" id="a-propos">
    <div class="about__top">
      <div class="about__head"><p class="eyebrow" data-reveal>{t['about_eb']}</p><h2 class="display" data-split>{E(t['about_t'])}</h2></div>
      <div class="about__body"><p data-reveal>{E(t['about_p'])}</p><div class="about__btns" data-reveal>{btn(t['cv'], r + CV + "?v=" + V, 'outline', ' download')}{btn(t['cta'], '#contact', 'primary', ' data-to-contact')}</div></div>
    </div>
    <div class="about__cols">{cols}</div>
  </section>
</main>
{footer(lang, r)}
{scripts(r, 'home')}"""

def media_video(r, t, key, bg, kind="video"):
    ctrl = f'<button class="vctrl" type="button" data-on="{E(t["snd_on"])}" data-off="{E(t["snd_off"])}"><span class="vctrl__ico" aria-hidden="true"></span><span class="vctrl__lbl">{E(t["snd_on"])}</span></button>'
    v = f'<video src="{r}assets/video/{key}.mp4?v={V}" poster="{r}assets/video/{key}.jpg?v={V}" muted loop playsinline preload="metadata" data-autoplay></video>'
    if kind == "phone":
        return f'<div class="vbox vbox--phone" style="--bg:{bg}" data-reveal-media><div class="phone">{v}</div>{ctrl}</div>'
    return f'<div class="vbox" style="--bg:{bg}" data-reveal-media>{v}{ctrl}</div>'

def page_project(lang, idx):
    t = T[lang]; r = "../" if lang == "fr" else "../../"
    p = P[idx]; d = p[lang]
    blocks = []
    for b in p["blocks"]:
        k = b[0]
        if k in ("full", "flow"):
            blocks.append(f'<figure class="fig fig--{k}" data-reveal-media>{img(r, b[1], d["alt"][b[1]])}</figure>')
        elif k == "half":
            blocks.append(f'<div class="row2"><figure class="fig" data-reveal-media>{img(r, b[1], d["alt"][b[1]])}</figure><figure class="fig" data-reveal-media>{img(r, b[2], d["alt"][b[2]])}</figure></div>')
        elif k == "defi":
            blocks.append(f'<div class="row2 defi"><div class="defi__txt"><p class="eyebrow" data-reveal>{t["defi"]}</p><p class="defi__p" data-split-lines>{E(d["defi"])}</p></div><figure class="fig" data-reveal-media>{img(r, b[1], d["alt"][b[1]])}</figure></div>')
        elif k == "phone":
            blocks.append(media_video(r, t, b[1], "#e2dcd0", "phone"))
    vid = p["video"]
    top_media = media_video(r, t, vid[0], vid[1], vid[2] if len(vid) > 2 else "video")
    others = [P[(idx + k) % len(P)] for k in (1, 2, 3)]
    prev_p = P[(idx - 1) % len(P)]; next_p = P[(idx + 1) % len(P)]
    deliv = "".join(f"<li>{E(x)}</li>" for x in d["deliv"])
    minis = "".join(card(lang, r, o, 0, small=True) for o in others)
    home = r + url_page(lang)
    title = f"{p['name']} · {d['cat'].split(' · ')[0]} · Axel Hounkpe"
    return head(lang, r, title, d["line"]) + f"""<body class="is-project" id="top">
{navbar(lang, r, p['slug'], False)}
<main class="proj">
  <a class="proj__back" href="{home}#projets" data-reveal>{E(t['back'])}</a>
  <div class="proj__head">
    <h1 class="proj__title" data-split>{E(p['name'])}</h1>
    <p class="proj__cat" data-reveal>{E(d['cat'])}</p>
  </div>
  {top_media}
  <div class="proj__info">
    <div data-reveal><p class="label">{t['client']}</p><p class="proj__val">{E(d['client'])}</p></div>
    <div data-reveal><p class="label">{t['deliv']}</p><ul class="proj__list">{deliv}</ul></div>
    <p class="proj__line" data-split>{E(d['line'])}</p>
  </div>
  <div class="proj__blocks">
    {''.join(blocks)}
  </div>
  <section class="more">
    <p class="eyebrow" data-reveal>{t['next_eb']}</p>
    <h2 class="h2" data-split>{E(t['next_t'])}</h2>
    <div class="more__grid">{minis}</div>
    <div class="more__nav">
      {btn(t['prev'], r + url_page(lang, prev_p['slug']), 'outline')}
      {btn(t['cta'], '#contact', 'primary', ' data-to-contact')}
      {btn(t['nxt'], r + url_page(lang, next_p['slug']), 'outline')}
    </div>
  </section>
</main>
{footer(lang, r)}
{scripts(r, 'project')}"""

def write(path, s):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(s)

if __name__ == "__main__":
    for lang in ("fr", "en"):
        write(url_page(lang), page_home(lang))
        for i, p in enumerate(P):
            write(url_page(lang, p["slug"]), page_project(lang, i))
    print("ok")
