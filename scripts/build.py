#!/usr/bin/env python3
import html, json, sys, pathlib

SITE = "https://dsprimis.tech"
WA = "https://wa.me/50955489775"
PHONE = "+509 5548 9775"

SOCIAL = [
    ("WhatsApp", PHONE, WA, "whatsapp", "#25D366"),
    ("Telegram", "@dsprimis", "https://t.me/dsprimis", "telegram", "#26A5E4"),
    ("TikTok", "@dsprimis0", "https://www.tiktok.com/@dsprimis0", "tiktok", "#FE2C55"),
    ("YouTube", "@dsprimis", "https://www.youtube.com/@dsprimis", "youtube", "#FF0000"),
    ("GitHub", "@DEVPRIMIS", "https://github.com/DEVPRIMIS", "github", "var(--fg)"),
]

TECH = {
    "TypeScript": ("typescript", "#3178C6"), "JavaScript": ("javascript", "#F7DF1E"), "Python": ("python", "#3776AB"), "PHP": ("php", "#777BB4"),
    "React": ("react", "#61DAFB"), "Next.js": ("nextdotjs", "var(--fg)"), "Tailwind CSS": ("tailwindcss", "#06B6D4"), "HTML": ("html5", "#E34F26"), "CSS": ("css", "#663399"),
    "Node.js": ("nodedotjs", "#5FA04E"), "PostgreSQL": ("postgresql", "#4169E1"), "Redis": ("redis", "#FF4438"),
    "Linux": ("linux", "#FCC624"), "nginx": ("nginx", "#009639"), "Vercel": ("vercel", "var(--fg)"), "Git": ("git", "#F05032"), "GitHub": ("github", "var(--fg)"),
    "Stripe": ("stripe", "#635BFF"), "Cloudflare": ("cloudflare", "#F38020"), "Resend": ("resend", "var(--fg)"),
}
MARQUEE = ["TypeScript", "Next.js", "React", "Node.js", "PostgreSQL", "Redis", "Tailwind CSS", "Python", "PHP", "Linux", "nginx", "Stripe", "Cloudflare", "Vercel", "Git"]

C = {
"en": {
  "lang": "en", "url": "/", "other": "/fr", "other_label": "FR", "other_name": "Français", "other_lang": "fr",
  "title": "DsPrimis (Fritz), full-stack developer in Haiti",
  "desc": "Fritz, known as DsPrimis, is a self-taught full-stack developer from Port-de-Paix, Haiti. Creator of WhaRise and co-founder of Syrix Vision Company.",
  "skip": "Skip to content", "menu": "Menu", "close": "Close",
  "nav": [("services", "Services", "i-web"), ("work", "Work", "i-work"), ("process", "Process", "i-steps"), ("about", "About", "i-user"), ("tools", "Stack", "i-tools"), ("contact", "Contact", "i-chat")],
  "theme": "Switch between light and dark", "theme_short": "Theme",
  "search": "Search", "search_ph": "Go to a section or a link…", "search_empty": "Nothing found", "search_hint": "to open",
  "go_section": "Section", "go_link": "Link", "go_action": "Action", "lang_action": "Version française",
  "status": "Available for freelance work",
  "role": "Full-stack developer in Port-de-Paix, Haiti",
  "lead": "I’m Fritz. I’ve been coding since 2024 and taught myself, one project at a time. Today I build complete web applications, from the server to the interface. My first product, WhaRise, is live.",
  "cta1": "See my work", "cta2": "Message me on WhatsApp",
  "logo_alt": "DsPrimis logo",
  "facts": [("Based in", "Port-de-Paix, Haiti"), ("Coding since", "2024"), ("Live product", "WhaRise")],
  "services_t": "Services", "services_d": "What I can build for you.",
  "services": [
    ("i-web", "Websites", "Fast, bilingual business sites and landing pages that are easy to update."),
    ("i-app", "Web applications", "Customer areas, dashboards and internal tools, with accounts and roles."),
    ("i-pay", "Payments", "Card payments with Stripe, subscriptions, credits and refunds."),
    ("i-api", "APIs and automation", "Documented APIs, connections between services and scheduled tasks."),
  ],
  "work_t": "Work", "work_d": "One product live, two in development.",
  "wr_status": "Live", "wr_visit": "Visit wharise.site",
  "wr_lead": "WhaRise helps WhatsApp Channel owners grow their channel: followers, post reactions, poll votes and automatic reactions on every new post. Customers pay with tokens or a monthly plan, and developers get an API.",
  "wr_role_t": "My role", "wr_role": "I built it alone: product, design, front end, back end, payments, emails, server and support.",
  "wr_alt_desk": "WhaRise home page on a desktop screen", "wr_alt_mob": "WhaRise home page on a phone",
  "spec_t": "Project sheet",
  "spec": [("Stack", "Next.js 14, TypeScript, Tailwind CSS, PostgreSQL, Redis"), ("Payments", "Stripe, Haitian mobile money coming soon"), ("Languages", "14, including Arabic (right to left)"), ("Hosting", "Linux server (VPS)"), ("Status", "Live since 2026")],
  "hard_t": "Technical challenges",
  "hard": [
    ("Proving every delivery", "WhaRise compares the counter before and after each order. Whatever didn’t arrive is refunded automatically."),
    ("Protecting the platform", "Free bonuses attract fake accounts. I built a protection layer that catches them without blocking real customers."),
    ("Fourteen languages", "Every screen, every email and the API documentation are translated, including Arabic, which reads right to left."),
    ("A public API", "Developers can place orders from their own code, with an API key and full documentation."),
  ],
  "wr_note": "WhaRise is an independent service, not affiliated with WhatsApp or Meta.",
  "next_t": "In development",
  "next": [("Two new products", "I’ll present them here as soon as they’re live.")],
  "next_badge": "Building",
  "process_t": "Process", "process_d": "Four steps, from the first message to launch.",
  "process": [
    ("Talk", "We discuss your project on WhatsApp. Then I send you a clear plan, a timeline and a price."),
    ("Design", "I show you the screens before writing code, so we agree on them together."),
    ("Build", "I build it, test it on phones and computers, and show you the progress."),
    ("Launch", "I put it online and stay available for fixes and new features."),
  ],
  "about_t": "About", "about_d": "My path since 2024.",
  "about": [
    "I started in 2024, on my own, with the documentation and a lot of practice. I learned by putting projects online and fixing what didn’t work.",
    "I work from Haiti, and it shows in what I build: my sites stay fast on slow connections and work well on small phones.",
  ],
  "path": [
    ("2024", "First lines of code", "JavaScript and Node.js first, then Python and PHP."),
    ("2025", "Learning by building", "Small tools, automations and websites, each a little more serious than the last."),
    ("2026", "Co-founded Syrix Vision Company", "A community of developers and digital creators, started with InconnuBoy."),
    ("2026", "Launched WhaRise", "My first complete product in production."),
    ("Now", "What comes next", "Two products in development, and open to freelance work."),
  ],
  "tools_t": "Stack", "tools_d": "The tools behind WhaRise and my client work.",
  "tools": [("Languages", ["TypeScript", "JavaScript", "Python", "PHP"]), ("Front end", ["React", "Next.js", "Tailwind CSS", "HTML", "CSS"]), ("Back end", ["Node.js", "PostgreSQL", "Redis"]), ("Infrastructure and services", ["Linux", "nginx", "Vercel", "Git", "GitHub", "Stripe", "Cloudflare", "Resend"])],
  "syrix_role": "Co-founder",
  "syrix_h": "Syrix Vision Company",
  "syrix": "I co-founded Syrix Vision Company with InconnuBoy. It’s a small, selective community of about fifteen developers and digital creators working on web, mobile, AI, security and cloud. We build tools we need, then share them.",
  "syrix_links": [("syrix-vision.xyz", "https://syrix-vision.xyz", ""), ("GitHub", "https://github.com/SYRIX-COMPANY", "github"), ("Instagram", "https://www.instagram.com/syrixcompany", "instagram"), ("syrixcompany@gmail.com", "mailto:syrixcompany@gmail.com", "")],
  "contact_t": "Contact", "contact_d": "For freelance work or a collaboration. WhatsApp is the fastest way to reach me.",
  "copy": "Copy number", "copied": "Copied",
  "now": "In Port-de-Paix it’s", "day": "Daytime here", "night": "Night here, I’ll reply in the morning",
  "follow": "Find me on",
  "foot": "Fritz (DsPrimis). Designed and built in Port-de-Paix.",
  "totop": "Back to top",
},
"fr": {
  "lang": "fr", "url": "/fr", "other": "/", "other_label": "EN", "other_name": "English", "other_lang": "en",
  "title": "DsPrimis (Fritz), développeur full-stack en Haïti",
  "desc": "Fritz, alias DsPrimis, est un développeur full-stack autodidacte de Port-de-Paix, en Haïti. Créateur de WhaRise et cofondateur de Syrix Vision Company.",
  "skip": "Aller au contenu", "menu": "Menu", "close": "Fermer",
  "nav": [("services", "Services", "i-web"), ("work", "Projets", "i-work"), ("process", "Méthode", "i-steps"), ("about", "Parcours", "i-user"), ("tools", "Stack", "i-tools"), ("contact", "Contact", "i-chat")],
  "theme": "Passer du mode clair au mode sombre", "theme_short": "Thème",
  "search": "Rechercher", "search_ph": "Aller à une section ou un lien…", "search_empty": "Aucun résultat", "search_hint": "pour ouvrir",
  "go_section": "Section", "go_link": "Lien", "go_action": "Action", "lang_action": "English version",
  "status": "Disponible pour des missions freelance",
  "role": "Développeur full-stack à Port-de-Paix, Haïti",
  "lead": "Je m’appelle Fritz. Je code depuis 2024 et j’ai appris seul, projet après projet. Aujourd’hui, je crée des applications web complètes, du serveur à l’interface. Mon premier produit, WhaRise, est en ligne.",
  "cta1": "Voir mes projets", "cta2": "M’écrire sur WhatsApp",
  "logo_alt": "Logo de DsPrimis",
  "facts": [("Basé à", "Port-de-Paix, Haïti"), ("Développeur depuis", "2024"), ("Produit en ligne", "WhaRise")],
  "services_t": "Services", "services_d": "Ce que je peux construire pour vous.",
  "services": [
    ("i-web", "Sites web", "Sites vitrines et pages de vente rapides, bilingues et faciles à mettre à jour."),
    ("i-app", "Applications web", "Espaces clients, tableaux de bord et outils internes, avec comptes et rôles."),
    ("i-pay", "Paiements", "Paiement par carte avec Stripe, abonnements, crédits et remboursements."),
    ("i-api", "API et automatisations", "API documentées, connexions entre services et tâches programmées."),
  ],
  "work_t": "Projets", "work_d": "Un produit en ligne, deux en développement.",
  "wr_status": "En ligne", "wr_visit": "Visiter wharise.site",
  "wr_lead": "WhaRise aide les propriétaires de chaînes WhatsApp à faire grandir leur chaîne : abonnés, réactions, votes de sondage et réactions automatiques sur chaque nouvelle publication. On paie avec des tokens ou un abonnement, et les développeurs ont accès à une API.",
  "wr_role_t": "Mon rôle", "wr_role": "Je l’ai construit seul : produit, design, front-end, back-end, paiements, e-mails, serveur et support.",
  "wr_alt_desk": "Page d’accueil de WhaRise sur un écran d’ordinateur", "wr_alt_mob": "Page d’accueil de WhaRise sur un téléphone",
  "spec_t": "Fiche du projet",
  "spec": [("Technologies", "Next.js 14, TypeScript, Tailwind CSS, PostgreSQL, Redis"), ("Paiements", "Stripe, paiement mobile haïtien bientôt"), ("Langues", "14, dont l’arabe (droite à gauche)"), ("Hébergement", "Serveur Linux (VPS)"), ("Statut", "En ligne depuis 2026")],
  "hard_t": "Défis techniques",
  "hard": [
    ("Prouver chaque livraison", "WhaRise compare le compteur avant et après chaque commande. Ce qui n’est pas arrivé est remboursé automatiquement."),
    ("Protéger la plateforme", "Les bonus gratuits attirent les faux comptes. J’ai mis en place une protection qui les repère sans bloquer les vrais clients."),
    ("Quatorze langues", "Chaque écran, chaque e-mail et la documentation de l’API sont traduits, y compris l’arabe, qui se lit de droite à gauche."),
    ("Une API publique", "Les développeurs peuvent passer des commandes depuis leur propre code, avec une clé API et une documentation complète."),
  ],
  "wr_note": "WhaRise est un service indépendant, non affilié à WhatsApp ni à Meta.",
  "next_t": "En développement",
  "next": [("Deux nouveaux produits", "Je les présenterai ici dès leur sortie.")],
  "next_badge": "En cours",
  "process_t": "Méthode", "process_d": "Quatre étapes, du premier message à la mise en ligne.",
  "process": [
    ("Échange", "On parle de votre projet sur WhatsApp. Je vous envoie ensuite un plan clair, un délai et un prix."),
    ("Maquette", "Je vous montre les écrans avant d’écrire le code, pour les valider ensemble."),
    ("Développement", "Je construis, je teste sur téléphone et sur ordinateur, et je vous montre l’avancement."),
    ("Mise en ligne", "Je mets le projet en ligne et je reste disponible pour les corrections et les évolutions."),
  ],
  "about_t": "Parcours", "about_d": "Mon chemin depuis 2024.",
  "about": [
    "J’ai commencé en 2024, seul, avec la documentation et beaucoup de pratique. J’ai appris en mettant des projets en ligne et en corrigeant ce qui ne marchait pas.",
    "Je travaille depuis Haïti, et ça se voit dans ce que je construis : mes sites restent rapides sur une connexion lente et marchent bien sur les petits téléphones.",
  ],
  "path": [
    ("2024", "Mes premières lignes de code", "D’abord JavaScript et Node.js, puis Python et PHP."),
    ("2025", "Apprendre en construisant", "De petits outils, des automatisations et des sites web, chacun un peu plus sérieux que le précédent."),
    ("2026", "Cofondateur de Syrix Vision Company", "Une communauté de développeurs et de créateurs numériques, lancée avec InconnuBoy."),
    ("2026", "Lancement de WhaRise", "Mon premier produit complet en production."),
    ("Aujourd’hui", "La suite", "Deux produits en développement, et disponible pour des missions freelance."),
  ],
  "tools_t": "Stack", "tools_d": "Les outils derrière WhaRise et mes projets clients.",
  "tools": [("Langages", ["TypeScript", "JavaScript", "Python", "PHP"]), ("Front-end", ["React", "Next.js", "Tailwind CSS", "HTML", "CSS"]), ("Back-end", ["Node.js", "PostgreSQL", "Redis"]), ("Infrastructure et services", ["Linux", "nginx", "Vercel", "Git", "GitHub", "Stripe", "Cloudflare", "Resend"])],
  "syrix_role": "Cofondateur",
  "syrix_h": "Syrix Vision Company",
  "syrix": "J’ai cofondé Syrix Vision Company avec InconnuBoy. C’est une petite communauté sélective d’une quinzaine de développeurs et de créateurs numériques, qui travaillent sur le web, le mobile, l’IA, la sécurité et le cloud. Nous créons les outils dont nous avons besoin, puis nous les partageons.",
  "syrix_links": [("syrix-vision.xyz", "https://syrix-vision.xyz", ""), ("GitHub", "https://github.com/SYRIX-COMPANY", "github"), ("Instagram", "https://www.instagram.com/syrixcompany", "instagram"), ("syrixcompany@gmail.com", "mailto:syrixcompany@gmail.com", "")],
  "contact_t": "Contact", "contact_d": "Pour une mission freelance ou une collaboration. Le plus rapide, c’est WhatsApp.",
  "copy": "Copier le numéro", "copied": "Copié",
  "now": "À Port-de-Paix, il est", "day": "En journée ici", "night": "C’est la nuit ici, je réponds le matin",
  "follow": "Me suivre",
  "foot": "Fritz (DsPrimis). Conçu et développé à Port-de-Paix.",
  "totop": "Haut de page",
},
}

e = html.escape

def ext(url):
    return ' target="_blank" rel="noopener"' if url.startswith("http") else ""

def icon(name, size=20, cls="ic"):
    return f'<svg class="{cls}" width="{size}" height="{size}" aria-hidden="true"><use href="/assets/icons.svg#{name}"/></svg>'

def head(id_, title, desc):
    return f'<header class="sec-head" data-reveal><h2 id="{id_}-t">{e(title)}</h2><p>{e(desc)}</p></header>'

def tech_chip(name):
    ic, col = TECH[name]
    return f'<li style="--c:{col}">{icon(ic, 18)}<span>{e(name)}</span></li>'

def page(c):
    canon = SITE + ("/" if c["url"] == "/" else c["url"])
    person = {
        "@context": "https://schema.org", "@type": "Person", "name": "Fritz", "alternateName": "DsPrimis",
        "jobTitle": "Full-stack developer", "url": SITE + "/", "image": SITE + "/assets/logo.webp",
        "address": {"@type": "PostalAddress", "addressLocality": "Port-de-Paix", "addressCountry": "HT"},
        "sameAs": [u for _, _, u, _, _ in SOCIAL if "wa.me" not in u],
        "worksFor": {"@type": "Organization", "name": "Syrix Vision Company", "url": "https://syrix-vision.xyz"},
    }
    nav = "".join(f'<li><a href="#{i}" data-nav="{i}">{e(l)}</a></li>' for i, l, _ in c["nav"])
    mnav = "".join(f'<li style="--i:{k}"><a href="#{i}">{icon(ic, 18)}<span>{e(l)}</span></a></li>' for k, (i, l, ic) in enumerate(c["nav"]))
    socials_small = "".join(f'<a href="{e(u)}"{ext(u)} aria-label="{e(n)}" title="{e(n)}" style="--c:{col}">{icon(ic, 18)}</a>' for n, _, u, ic, col in SOCIAL)
    letters = "".join(f'<span style="--i:{k}">{e(ch)}</span>' for k, ch in enumerate("DsPrimis"))
    facts = "".join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a, b in c["facts"])
    marquee = "".join(f'<li>{icon(TECH[t][0], 20)}{e(t)}</li>' for t in MARQUEE)
    services = "".join(
        f'<article class="svc card" data-reveal style="--d:{k}"><span class="svc-ic">{icon(ic, 22)}</span><h3>{e(t)}</h3><p>{e(d)}</p></article>'
        for k, (ic, t, d) in enumerate(c["services"]))
    spec = "".join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a, b in c["spec"])
    hard = "".join(
        f'<li class="acc{" open" if k == 0 else ""}"><h4><button type="button" aria-expanded="{"true" if k == 0 else "false"}" aria-controls="hard-{k}" id="hard-b{k}">'
        f'<span>{e(h)}</span><i aria-hidden="true"></i></button></h4>'
        f'<div class="acc-p" id="hard-{k}" role="region" aria-labelledby="hard-b{k}"><div><p>{e(p)}</p></div></div></li>'
        for k, (h, p) in enumerate(c["hard"]))
    nxt = "".join(
        f'<article class="soon card" data-reveal><div><h4>{e(t)}</h4><p>{e(d)}</p></div><span class="badge"><i aria-hidden="true"></i>{e(c["next_badge"])}</span></article>'
        for t, d in c["next"])
    process = "".join(
        f'<li class="step card" data-reveal style="--d:{k}"><span class="step-n">{k + 1:02d}</span><h3>{e(t)}</h3><p>{e(d)}</p></li>'
        for k, (t, d) in enumerate(c["process"]))
    about = "".join(f'<p>{e(p)}</p>' for p in c["about"])
    path = "".join(
        f'<li data-step><span class="node" aria-hidden="true"></span><div><span class="year">{e(y)}</span><h3>{e(h)}</h3><p>{e(p)}</p></div></li>'
        for y, h, p in c["path"])
    tools = "".join(
        f'<div class="tgroup card" data-reveal style="--d:{k}"><h3>{e(g)}</h3><ul>' + "".join(tech_chip(t) for t in items) + "</ul></div>"
        for k, (g, items) in enumerate(c["tools"]))
    syl = "".join(f'<li><a href="{e(u)}"{ext(u)}>{icon(ic, 16) if ic else ""}<span>{e(l)}</span></a></li>' for l, u, ic in c["syrix_links"])
    links = "".join(
        f'<li><a href="{e(u)}"{ext(u)} style="--c:{col}"><span class="brand">{icon(ic, 20)}</span><span class="lk"><span class="via">{e(n)}</span><span class="handle">{e(v)}</span></span>{icon("i-arrow", 18, "go")}</a></li>'
        for n, v, u, ic, col in SOCIAL if ic != "whatsapp")

    cmd = [{"t": l, "k": c["go_section"], "h": "#" + i, "i": ic} for i, l, ic in c["nav"]]
    cmd += [{"t": "WhaRise", "k": c["go_link"], "h": "https://wharise.site", "i": "i-ext"}]
    cmd += [{"t": n, "k": c["go_link"], "h": u, "i": ic} for n, _, u, ic, _ in SOCIAL]
    cmd += [{"t": c["theme_short"], "k": c["go_action"], "a": "theme", "i": "i-moon"}, {"t": c["lang_action"], "k": c["go_action"], "h": c["other"], "lang": c["other_lang"], "i": "i-globe"}]

    redir = ('var l=localStorage.getItem("lang");if(l==="fr"||(!l&&/^fr\\b/i.test(navigator.language||"")))location.replace("/fr"+location.hash);' if c["lang"] == "en" else "")
    return f'''<!doctype html>
<html lang="{c["lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(c["title"])}</title>
<meta name="description" content="{e(c["desc"])}">
<link rel="canonical" href="{canon}">
<link rel="alternate" hreflang="en" href="{SITE}/">
<link rel="alternate" hreflang="fr" href="{SITE}/fr">
<link rel="alternate" hreflang="x-default" href="{SITE}/">
<meta name="theme-color" content="#F6F7F9" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#09090B" media="(prefers-color-scheme: dark)">
<meta name="robots" content="index, follow">
<meta property="og:type" content="website">
<meta property="og:url" content="{canon}">
<meta property="og:title" content="{e(c["title"])}">
<meta property="og:description" content="{e(c["desc"])}">
<meta property="og:image" content="{SITE}/assets/og.png">
<meta property="og:locale" content="{"en_US" if c["lang"] == "en" else "fr_FR"}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="preload" href="/assets/fonts/inter-400.woff" as="font" type="font/woff" crossorigin>
<link rel="preload" href="/assets/fonts/inter-display-700.woff" as="font" type="font/woff" crossorigin>
<link rel="stylesheet" href="/assets/site.css">
<script>try{{var t=localStorage.getItem("theme");if(t)document.documentElement.dataset.theme=t;{redir}}}catch(e){{}}document.documentElement.classList.add("js");</script>
<script type="application/ld+json">{json.dumps(person, ensure_ascii=False)}</script>
</head>
<body>
<a class="skip" href="#main">{e(c["skip"])}</a>
<div class="progress" aria-hidden="true"><i></i></div>
<header class="top">
  <div class="wrap top-in">
    <a class="mark" href="#top" aria-label="DsPrimis"><img src="/assets/logo-mark.webp" width="34" height="34" alt=""><span>DsPrimis</span></a>
    <nav class="nav" aria-label="Sections"><ul>{nav}</ul><span class="nav-pill" aria-hidden="true"></span></nav>
    <div class="top-tools">
      <button class="ibtn kbtn" type="button" data-cmd aria-label="{e(c["search"])}" title="{e(c["search"])}">{icon("i-search", 16)}<kbd>Ctrl K</kbd></button>
      <a class="ibtn lang" href="{c["other"]}" hreflang="{c["other_lang"]}" lang="{c["other_lang"]}" data-lang="{c["other_lang"]}" aria-label="{e(c["other_name"])}" title="{e(c["other_name"])}">{e(c["other_label"])}</a>
      <button class="ibtn theme" type="button" data-theme-toggle aria-label="{e(c["theme"])}" title="{e(c["theme"])}">{icon("i-sun", 17, "ic sun")}{icon("i-moon", 17, "ic moon")}</button>
      <button class="ibtn burger" type="button" aria-expanded="false" aria-controls="mnav" aria-label="{e(c["menu"])}" data-open="{e(c["menu"])}" data-close="{e(c["close"])}"><i></i><i></i><i></i></button>
    </div>
  </div>
  <div class="mnav" id="mnav" hidden>
    <div class="mnav-card">
      <ul class="mnav-grid">{mnav}</ul>
      <div class="mnav-foot">
        <div class="socials">{socials_small}</div>
        <div class="mnav-acts">
          <a class="ibtn" href="{c["other"]}" hreflang="{c["other_lang"]}" lang="{c["other_lang"]}" data-lang="{c["other_lang"]}">{icon("i-globe", 16)}<span>{e(c["other_name"])}</span></a>
          <button class="ibtn" type="button" data-theme-toggle aria-label="{e(c["theme"])}">{icon("i-sun", 16, "ic sun")}{icon("i-moon", 16, "ic moon")}<span>{e(c["theme_short"])}</span></button>
        </div>
      </div>
    </div>
  </div>
</header>
<div class="scrim" hidden></div>
<main id="main">
  <section class="hero" id="top" aria-labelledby="hero-t">
    <div class="hero-bg" aria-hidden="true"></div>
    <div class="wrap hero-in">
      <div class="hero-main">
        <p class="pill" data-hero="0"><span class="pulse" aria-hidden="true"></span>{e(c["status"])}</p>
        <h1 id="hero-t"><span class="name" aria-label="DsPrimis"><span aria-hidden="true">{letters}</span></span><span class="role" data-hero="2">{e(c["role"])}</span></h1>
        <p class="lead" data-hero="3">{e(c["lead"])}</p>
        <p class="actions" data-hero="4"><a class="btn" href="#work" data-magnet><span>{e(c["cta1"])}</span></a><a class="btn btn-2" href="{WA}" target="_blank" rel="noopener" data-magnet>{icon("whatsapp", 17, "ic wa")}<span>{e(c["cta2"])}</span></a></p>
        <div class="hero-social" data-hero="4"><span>{e(c["follow"])}</span><div class="socials">{socials_small}</div></div>
      </div>
      <div class="hero-logo" data-hero="2">
        <div class="logo-card" data-tilt>
          <img src="/assets/logo.webp" width="640" height="640" alt="{e(c["logo_alt"])}" fetchpriority="high">
          <span class="shine" aria-hidden="true"></span>
        </div>
        <dl class="facts card">{facts}</dl>
      </div>
    </div>
  </section>

  <div class="marquee" aria-hidden="true"><ul>{marquee}</ul><ul>{marquee}</ul></div>

  <section class="sec wrap" id="services" aria-labelledby="services-t">
    {head("services", c["services_t"], c["services_d"])}
    <div class="svc-grid" data-spot>{services}</div>
  </section>

  <section class="sec wrap" id="work" aria-labelledby="work-t">
    {head("work", c["work_t"], c["work_d"])}
    <article class="card project" data-reveal>
      <div class="project-head">
        <div class="project-id">
          <img src="/assets/wharise-icon.svg" width="48" height="48" alt="">
          <div><h3>WhaRise</h3><a class="plain" href="https://wharise.site" target="_blank" rel="noopener">wharise.site</a></div>
        </div>
        <span class="status"><span class="pulse" aria-hidden="true"></span>{e(c["wr_status"])}</span>
      </div>
      <p class="project-lead">{e(c["wr_lead"])}</p>
      <p class="role-line"><strong>{e(c["wr_role_t"])}.</strong> {e(c["wr_role"])}</p>
      <figure class="shots" data-parallax>
        <div class="shot-desk"><img src="/assets/wharise-desktop.webp" width="1920" height="1200" alt="{e(c["wr_alt_desk"])}" loading="lazy" decoding="async"></div>
        <div class="shot-mob" data-speed><img src="/assets/wharise-mobile.webp" width="780" height="1688" alt="{e(c["wr_alt_mob"])}" loading="lazy" decoding="async"></div>
      </figure>
      <div class="project-grid">
        <section aria-labelledby="spec-t"><h4 id="spec-t" class="sub">{e(c["spec_t"])}</h4><dl class="sheet">{spec}</dl></section>
        <section aria-labelledby="hard-t"><h4 id="hard-t" class="sub">{e(c["hard_t"])}</h4><ul class="accs">{hard}</ul></section>
      </div>
      <div class="project-foot"><p class="note">{e(c["wr_note"])}</p><a class="btn" href="https://wharise.site" target="_blank" rel="noopener" data-magnet><span>{e(c["wr_visit"])}</span>{icon("i-ext", 16, "ic")}</a></div>
    </article>
    <h3 class="sub next-t" data-reveal>{e(c["next_t"])}</h3>
    {nxt}
  </section>

  <section class="sec wrap" id="process" aria-labelledby="process-t">
    {head("process", c["process_t"], c["process_d"])}
    <ol class="steps" data-steps>{process}</ol>
  </section>

  <section class="sec wrap" id="about" aria-labelledby="about-t">
    {head("about", c["about_t"], c["about_d"])}
    <div class="about">
      <div class="about-side">
        <div class="card about-txt" data-reveal>{about}</div>
        <div class="card syrix" data-reveal style="--d:1">
          <div class="syrix-top"><span class="badge-role">{e(c["syrix_role"])}</span></div>
          <h3>{e(c["syrix_h"])}</h3>
          <p>{e(c["syrix"])}</p>
          <ul class="chips-links">{syl}</ul>
        </div>
      </div>
      <div class="card"><ol class="timeline" data-timeline>{path}</ol></div>
    </div>
  </section>

  <section class="sec wrap" id="tools" aria-labelledby="tools-t">
    {head("tools", c["tools_t"], c["tools_d"])}
    <div class="tools">{tools}</div>
  </section>

  <section class="sec wrap" id="contact" aria-labelledby="contact-t">
    {head("contact", c["contact_t"], c["contact_d"])}
    <div class="contact">
      <div class="card contact-cta" data-reveal>
        <div class="cta-top"><img src="/assets/logo-mark.webp" width="56" height="56" alt=""><p class="now"><span>{e(c["now"])}</span> <strong data-time>--:--</strong><em class="dn" data-dn data-day="{e(c["day"])}" data-night="{e(c["night"])}"></em></p></div>
        <p class="contact-num">{PHONE}</p>
        <p class="actions"><a class="btn" href="{WA}" target="_blank" rel="noopener" data-magnet>{icon("whatsapp", 17, "ic")}<span>{e(c["cta2"])}</span></a><button class="btn btn-2 copy" type="button" data-copy="{PHONE}" data-done="{e(c["copied"])}">{icon("i-copy", 16, "ic")}<span>{e(c["copy"])}</span></button></p>
      </div>
      <ul class="card contacts" data-reveal style="--d:1">{links}</ul>
    </div>
  </section>
</main>
<footer class="foot">
  <div class="wrap foot-in">
    <p class="foot-brand"><img src="/assets/logo-mark.webp" width="24" height="24" alt=""><span>© <span data-year>2026</span> {e(c["foot"])}</span></p>
    <div class="socials">{socials_small}</div>
    <p class="foot-links"><a href="{c["other"]}" hreflang="{c["other_lang"]}" lang="{c["other_lang"]}" data-lang="{c["other_lang"]}">{e(c["other_name"])}</a><a href="#top">{e(c["totop"])}</a></p>
  </div>
</footer>
<div class="cmd" hidden role="dialog" aria-modal="true" aria-label="{e(c["search"])}">
  <div class="cmd-box">
    <label class="cmd-in">{icon("i-search", 18)}<input type="text" placeholder="{e(c["search_ph"])}" aria-label="{e(c["search_ph"])}" autocomplete="off" spellcheck="false"><kbd>Esc</kbd></label>
    <ul class="cmd-list" role="listbox"></ul>
    <p class="cmd-empty" hidden>{e(c["search_empty"])}</p>
  </div>
</div>
<script type="application/json" id="cmd-data">{json.dumps(cmd, ensure_ascii=False)}</script>
<script src="/assets/site.js" defer></script>
</body>
</html>
'''

def main(out):
    out = pathlib.Path(out)
    (out / "fr").mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_text(page(C["en"]), encoding="utf-8")
    fr = page(C["fr"]).replace(" :", "\u00a0:").replace(" ?", "\u00a0?")
    (out / "fr" / "index.html").write_text(fr, encoding="utf-8")

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else str(pathlib.Path(__file__).resolve().parent.parent))
