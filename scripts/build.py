#!/usr/bin/env python3
import html, json, sys, pathlib

SITE = "https://dsprimis-portfolio.zone.id"
WA = "https://wa.me/50956880231"
PHONE = "+509 5688 0231"

C = {
"en": {
  "lang": "en", "url": "/", "other": "/fr", "other_label": "FR", "other_name": "Français", "other_lang": "fr",
  "title": "Fritz (DsPrimis), full-stack developer in Haiti",
  "desc": "Fritz, also known as DsPrimis, is a self-taught full-stack developer from Port-de-Paix, Haiti. Builder of WhaRise and co-founder of Syrix Vision Company.",
  "skip": "Skip to content", "menu": "Menu", "close": "Close",
  "nav": [("about", "About"), ("work", "Work"), ("path", "Path"), ("tools", "Tools"), ("syrix", "Syrix"), ("contact", "Contact")],
  "theme": "Switch between light and dark",
  "status": "Available for freelance work",
  "h1a": "I build", "rot": ["web products", "solid APIs", "safe payments", "fast interfaces"], "h1c": "from Haiti.",
  "lead": "I’m Fritz, also known as DsPrimis, a self-taught full-stack developer from Port-de-Paix. I’ve been writing code since 2024, and I design, build and run my own products end to end. The first one, WhaRise, is live.",
  "cta1": "See my work", "cta2": "Message me on WhatsApp",
  "clock": "Local time in Port-de-Paix",
  "stats": [(2024, "Writing code since", 2000), (1, "Product live", 0), (2, "Products in development", 0), (14, "Languages on WhaRise", 0)],
  "about_t": "About",
  "statement": "I care about the parts people never see but always feel.",
  "about": [
    "I started programming in 2024, without a degree or a bootcamp: an editor, the documentation and a lot of late nights. I learned by shipping things and fixing what broke, one project at a time.",
    "Pages that stay fast on a slow mobile connection, payments that never charge twice, error messages that say what to do next, and products that speak the language of the person using them.",
    "Building from Haiti shapes how I work. Connections drop, many people browse on entry-level phones, and a lot of them share the same mobile network address. I design for those conditions first.",
  ],
  "work_t": "Work",
  "wr_status": "Live", "wr_visit": "Visit wharise.site",
  "wr_lead": "A platform for WhatsApp Channel owners who want their channel to grow: followers, post reactions, poll votes and automatic reactions on every new post. Customers pay with tokens or a monthly plan, and developers can use the public API.",
  "wr_role_t": "My role", "wr_role": "Everything, alone: product, interface design, front end, back end, payments, emails, infrastructure and support.",
  "wr_alt_desk": "WhaRise home page on a desktop screen", "wr_alt_mob": "WhaRise home page on a phone",
  "spec_t": "Project sheet",
  "spec": [("Stack", "Next.js 14, TypeScript, Tailwind CSS, PostgreSQL, Redis"), ("Payments", "Stripe, with Haitian mobile money in progress"), ("Languages", "14, including Arabic written right to left"), ("Hosting", "Linux server with nginx and systemd"), ("Status", "Live since 2026")],
  "hard_t": "What took the most work",
  "hard": [
    ("Proving every delivery", "A confirmation from WhatsApp doesn’t prove that a reaction was counted. WhaRise reads the real counter before and after each delivery, and refunds automatically whatever didn’t arrive."),
    ("Stopping abuse without hurting real users", "Free welcome tokens attract fake accounts. I added disposable email blocking, one welcome bonus per device, a sign-up limit per network sized for Haitian mobile networks, and a risk score reviewed from an admin dashboard."),
    ("Fourteen languages", "Every screen, every email and the API documentation exist in 14 languages, including Arabic, Hindi, Chinese and Japanese."),
    ("Emails that always leave", "Account and payment emails go through three providers in turn, so one provider going down never blocks a sign-up."),
  ],
  "wr_note": "WhaRise is an independent service, not affiliated with WhatsApp or Meta.",
  "next_t": "In development",
  "next": [("Product 02", "Details when it launches."), ("Product 03", "Details when it launches.")],
  "next_badge": "Building",
  "path_t": "Path",
  "path": [
    ("2024", "First lines of code", "Self-taught, starting with JavaScript and Node.js, then Python and PHP."),
    ("2025", "Learning by building", "Small tools, automations and websites, each one a little more serious than the last."),
    ("2026", "Co-founded Syrix Vision Company", "A community of developers and digital creators, started with InconnuBoy."),
    ("2026", "Launched WhaRise", "My first complete product in production, built and run on my own."),
    ("Now", "Building what comes next", "Two products in development, and open to freelance work."),
  ],
  "tools_t": "Tools",
  "tools_lead": "TypeScript is home base. These are the tools behind WhaRise and the work I take on.",
  "tools": [("Languages", ["TypeScript", "JavaScript", "Python", "PHP"]), ("Front end", ["React", "Next.js", "Tailwind CSS", "HTML", "CSS"]), ("Back end", ["Node.js", "PostgreSQL", "Redis", "REST APIs"]), ("Infrastructure", ["Linux", "nginx", "systemd", "Vercel", "Git", "GitHub"]), ("Services", ["Stripe", "Cloudflare", "Resend"])],
  "syrix_t": "Syrix",
  "syrix_role": "Co-founder",
  "syrix_h": "Syrix Vision Company",
  "syrix": "I co-founded Syrix Vision Company with InconnuBoy. It’s a small, selective community of about fifteen developers and digital creators working across web, mobile, AI, security and cloud. We build the tools we wish existed, then share them.",
  "syrix_links": [("syrix-vision.xyz", "https://syrix-vision.xyz"), ("GitHub", "https://github.com/SYRIX-COMPANY"), ("Instagram", "https://www.instagram.com/syrixcompany"), ("syrixcompany@gmail.com", "mailto:syrixcompany@gmail.com")],
  "contact_t": "Contact",
  "contact_h": "Have a project or a role in mind?",
  "contact": "I take on freelance work and I’m open to collaborations, wherever you are. WhatsApp is the fastest way to reach me.",
  "copy": "Copy number", "copied": "Copied",
  "links": [("WhatsApp", PHONE, WA), ("Telegram", "@dsprimis", "https://t.me/dsprimis"), ("GitHub", "@DEVPRIMIS", "https://github.com/DEVPRIMIS"), ("YouTube", "@dsprimis", "https://www.youtube.com/@dsprimis")],
  "foot": "Fritz (DsPrimis). Designed and built by hand in Port-de-Paix.",
  "totop": "Back to top",
},
"fr": {
  "lang": "fr", "url": "/fr", "other": "/", "other_label": "EN", "other_name": "English", "other_lang": "en",
  "title": "Fritz (DsPrimis), développeur full-stack en Haïti",
  "desc": "Fritz, alias DsPrimis, est un développeur full-stack autodidacte de Port-de-Paix, en Haïti. Créateur de WhaRise et cofondateur de Syrix Vision Company.",
  "skip": "Aller au contenu", "menu": "Menu", "close": "Fermer",
  "nav": [("about", "À propos"), ("work", "Projets"), ("path", "Parcours"), ("tools", "Outils"), ("syrix", "Syrix"), ("contact", "Contact")],
  "theme": "Passer du mode clair au mode sombre",
  "status": "Disponible pour des missions freelance",
  "h1a": "Je conçois des", "rot": ["produits web", "API solides", "paiements sûrs", "interfaces"], "h1c": "depuis Haïti.",
  "lead": "Je m’appelle Fritz, alias DsPrimis. Je suis développeur full-stack autodidacte à Port-de-Paix et j’écris du code depuis 2024. Je conçois, développe et fais tourner mes propres produits de bout en bout. Le premier, WhaRise, est en ligne.",
  "cta1": "Voir mes projets", "cta2": "M’écrire sur WhatsApp",
  "clock": "Heure locale à Port-de-Paix",
  "stats": [(2024, "J’écris du code depuis", 2000), (1, "Produit en ligne", 0), (2, "Produits en développement", 0), (14, "Langues sur WhaRise", 0)],
  "about_t": "À propos",
  "statement": "Je soigne ce que les gens ne voient jamais, mais ressentent toujours.",
  "about": [
    "J’ai commencé à programmer en 2024, sans diplôme ni formation accélérée : un éditeur, la documentation et beaucoup de nuits blanches. J’ai appris en mettant des projets en ligne et en réparant ce qui cassait, un projet après l’autre.",
    "Des pages qui restent rapides sur une connexion mobile lente, des paiements qui ne débitent jamais deux fois, des messages d’erreur qui disent quoi faire, et des produits qui parlent la langue de la personne qui les utilise.",
    "Travailler depuis Haïti influence ma façon de construire. La connexion coupe, beaucoup de gens naviguent sur des téléphones d’entrée de gamme, et beaucoup partagent la même adresse de réseau mobile. Je conçois d’abord pour ces conditions-là.",
  ],
  "work_t": "Projets",
  "wr_status": "En ligne", "wr_visit": "Visiter wharise.site",
  "wr_lead": "Une plateforme pour les propriétaires de chaînes WhatsApp qui veulent faire grandir leur chaîne : abonnés, réactions sur les publications, votes de sondage et réactions automatiques sur chaque nouvelle publication. Les clients paient avec des tokens ou un abonnement mensuel, et les développeurs peuvent utiliser l’API publique.",
  "wr_role_t": "Mon rôle", "wr_role": "Tout, seul : produit, design de l’interface, front-end, back-end, paiements, e-mails, infrastructure et support.",
  "wr_alt_desk": "Page d’accueil de WhaRise sur un écran d’ordinateur", "wr_alt_mob": "Page d’accueil de WhaRise sur un téléphone",
  "spec_t": "Fiche du projet",
  "spec": [("Technologies", "Next.js 14, TypeScript, Tailwind CSS, PostgreSQL, Redis"), ("Paiements", "Stripe, et paiement mobile haïtien en cours d’intégration"), ("Langues", "14, dont l’arabe écrit de droite à gauche"), ("Hébergement", "Serveur Linux avec nginx et systemd"), ("Statut", "En ligne depuis 2026")],
  "hard_t": "Ce qui m’a demandé le plus de travail",
  "hard": [
    ("Prouver chaque livraison", "Une confirmation de WhatsApp ne prouve pas qu’une réaction a été comptée. WhaRise lit le vrai compteur avant et après chaque livraison, et rembourse automatiquement ce qui n’est pas arrivé."),
    ("Bloquer les abus sans gêner les vrais utilisateurs", "Les tokens de bienvenue gratuits attirent les faux comptes. J’ai ajouté le blocage des e-mails jetables, un seul bonus de bienvenue par appareil, une limite d’inscriptions par réseau adaptée aux réseaux mobiles haïtiens, et un score de risque vérifié depuis un tableau de bord d’administration."),
    ("Quatorze langues", "Chaque écran, chaque e-mail et la documentation de l’API existent en 14 langues, dont l’arabe, le hindi, le chinois et le japonais."),
    ("Des e-mails qui partent toujours", "Les e-mails de compte et de paiement passent par trois fournisseurs à tour de rôle : la panne de l’un d’eux ne bloque jamais une inscription."),
  ],
  "wr_note": "WhaRise est un service indépendant, non affilié à WhatsApp ni à Meta.",
  "next_t": "En développement",
  "next": [("Produit 02", "Les détails à sa sortie."), ("Produit 03", "Les détails à sa sortie.")],
  "next_badge": "En cours",
  "path_t": "Parcours",
  "path": [
    ("2024", "Mes premières lignes de code", "En autodidacte, d’abord avec JavaScript et Node.js, puis Python et PHP."),
    ("2025", "Apprendre en construisant", "De petits outils, des automatisations et des sites web, chacun un peu plus sérieux que le précédent."),
    ("2026", "Cofondateur de Syrix Vision Company", "Une communauté de développeurs et de créateurs numériques, lancée avec InconnuBoy."),
    ("2026", "Lancement de WhaRise", "Mon premier produit complet en production, développé et géré seul."),
    ("Aujourd’hui", "Construire la suite", "Deux produits en développement, et disponible pour des missions freelance."),
  ],
  "tools_t": "Outils",
  "tools_lead": "TypeScript est ma base. Voici les outils derrière WhaRise et les projets que j’accepte.",
  "tools": [("Langages", ["TypeScript", "JavaScript", "Python", "PHP"]), ("Front-end", ["React", "Next.js", "Tailwind CSS", "HTML", "CSS"]), ("Back-end", ["Node.js", "PostgreSQL", "Redis", "API REST"]), ("Infrastructure", ["Linux", "nginx", "systemd", "Vercel", "Git", "GitHub"]), ("Services", ["Stripe", "Cloudflare", "Resend"])],
  "syrix_t": "Syrix",
  "syrix_role": "Cofondateur",
  "syrix_h": "Syrix Vision Company",
  "syrix": "J’ai cofondé Syrix Vision Company avec InconnuBoy. C’est une petite communauté sélective d’une quinzaine de développeurs et de créateurs numériques, qui travaillent sur le web, le mobile, l’IA, la sécurité et le cloud. Nous créons les outils que nous aimerions avoir, puis nous les partageons.",
  "syrix_links": [("syrix-vision.xyz", "https://syrix-vision.xyz"), ("GitHub", "https://github.com/SYRIX-COMPANY"), ("Instagram", "https://www.instagram.com/syrixcompany"), ("syrixcompany@gmail.com", "mailto:syrixcompany@gmail.com")],
  "contact_t": "Contact",
  "contact_h": "Un projet ou un poste en tête ?",
  "contact": "J’accepte des missions freelance et je suis ouvert aux collaborations, où que vous soyez. WhatsApp est le moyen le plus rapide de me joindre.",
  "copy": "Copier le numéro", "copied": "Copié",
  "links": [("WhatsApp", PHONE, WA), ("Telegram", "@dsprimis", "https://t.me/dsprimis"), ("GitHub", "@DEVPRIMIS", "https://github.com/DEVPRIMIS"), ("YouTube", "@dsprimis", "https://www.youtube.com/@dsprimis")],
  "foot": "Fritz (DsPrimis). Conçu et développé à la main à Port-de-Paix.",
  "totop": "Haut de page",
},
}

STACK = ["TypeScript", "Next.js", "React", "Node.js", "PostgreSQL", "Redis", "Tailwind CSS", "Python", "PHP", "Linux", "nginx", "Stripe", "Cloudflare", "Vercel", "Git"]

CODE = [
    [("k", "const"), ("", " "), ("v", "dev"), ("", " = {")],
    [("", "  "), ("p", "name"), ("", ": "), ("s", '"Fritz"'), ("", ",")],
    [("", "  "), ("p", "alias"), ("", ": "), ("s", '"DsPrimis"'), ("", ",")],
    [("", "  "), ("p", "base"), ("", ": "), ("s", '"Port-de-Paix, HT"'), ("", ",")],
    [("", "  "), ("p", "since"), ("", ": "), ("n", "2024"), ("", ",")],
    [("", "  "), ("p", "stack"), ("", ": ["), ("s", '"TypeScript"'), ("", ", "), ("s", '"Next.js"'), ("", "],")],
    [("", "  "), ("p", "db"), ("", ": "), ("s", '"PostgreSQL"'), ("", ",")],
    [("", "  "), ("p", "live"), ("", ": ["), ("s", '"wharise.site"'), ("", "],")],
    [("", "  "), ("p", "building"), ("", ": "), ("n", "2"), ("", ",")],
    [("", "};")],
]

e = html.escape

def ext(url):
    return ' target="_blank" rel="noopener"' if url.startswith("http") else ""

def code_html():
    out = []
    for line in CODE:
        out.append("".join(f'<span class="t-{k}">{e(t)}</span>' if k else e(t) for k, t in line))
    return "\n".join(out)

def head_row(n, id_, title):
    return f'<header class="sec-head" data-reveal><span class="sec-n">{n:02d}</span><h2 id="{id_}-t">{e(title)}</h2></header>'

def page(c):
    canon = SITE + ("/" if c["url"] == "/" else c["url"])
    person = {
        "@context": "https://schema.org", "@type": "Person", "name": "Fritz", "alternateName": "DsPrimis",
        "jobTitle": "Full-stack developer", "url": SITE + "/",
        "address": {"@type": "PostalAddress", "addressLocality": "Port-de-Paix", "addressCountry": "HT"},
        "sameAs": ["https://github.com/DEVPRIMIS", "https://www.youtube.com/@dsprimis", "https://t.me/dsprimis"],
        "worksFor": {"@type": "Organization", "name": "Syrix Vision Company", "url": "https://syrix-vision.xyz"},
    }
    nav = "".join(f'<li><a href="#{i}" data-nav="{i}">{e(l)}</a></li>' for i, l in c["nav"])
    mnav = "".join(f'<li style="--i:{k}"><a href="#{i}"><span>{k + 1:02d}</span>{e(l)}</a></li>' for k, (i, l) in enumerate(c["nav"]))
    rot = "".join(f'<span class="rot-w">{e(w)}</span>' for w in c["rot"])
    stats = "".join(
        f'<div class="stat" data-reveal style="--d:{k}"><dd><span data-count="{v}" data-from="{f}">{v}</span></dd><dt>{e(l)}</dt></div>'
        for k, (v, l, f) in enumerate(c["stats"]))
    marquee = "".join(f"<li>{e(t)}</li>" for t in STACK)
    words = "".join(f'<span class="w">{e(w)}</span> ' for w in c["statement"].split(" "))
    about = "".join(f'<p data-reveal style="--d:{k}">{e(p)}</p>' for k, p in enumerate(c["about"]))
    spec = "".join(f'<div data-reveal style="--d:{k}"><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for k, (a, b) in enumerate(c["spec"]))
    hard = "".join(
        f'<li class="acc{" open" if k == 0 else ""}" data-reveal style="--d:{k}"><h4><button type="button" aria-expanded="{"true" if k == 0 else "false"}" aria-controls="hard-{k}" id="hard-b{k}">'
        f'<span>{e(h)}</span><i aria-hidden="true"></i></button></h4>'
        f'<div class="acc-p" id="hard-{k}" role="region" aria-labelledby="hard-b{k}"><div><p>{e(p)}</p></div></div></li>'
        for k, (h, p) in enumerate(c["hard"]))
    nxt = "".join(
        f'<article class="soon" data-reveal style="--d:{k}"><span class="badge"><i aria-hidden="true"></i>{e(c["next_badge"])}</span>'
        f'<h4>{e(t)}</h4><div class="skel" aria-hidden="true"><b></b><b></b><b></b></div><p>{e(d)}</p></article>'
        for k, (t, d) in enumerate(c["next"]))
    path = "".join(
        f'<li data-step><span class="year">{e(y)}</span><span class="node" aria-hidden="true"></span><div><h3>{e(h)}</h3><p>{e(p)}</p></div></li>'
        for y, h, p in c["path"])
    tools = "".join(
        f'<div class="tgroup" data-reveal style="--d:{k}"><h3>{e(g)}</h3><ul>' + "".join(f"<li>{e(t)}</li>" for t in items) + "</ul></div>"
        for k, (g, items) in enumerate(c["tools"]))
    syl = "".join(f'<li><a href="{e(u)}"{ext(u)}>{e(l)}</a></li>' for l, u in c["syrix_links"])
    links = "".join(
        f'<li data-reveal style="--d:{k}"><a href="{e(u)}"{ext(u)}><span class="via">{e(a)}</span><span class="handle">{e(v)}</span>'
        f'<svg class="go" width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17 17 7M9 7h8v8" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg></a></li>'
        for k, (a, v, u) in enumerate(c["links"]))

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
<meta name="theme-color" content="#F4F6FB" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#070B17" media="(prefers-color-scheme: dark)">
<meta name="robots" content="index, follow">
<meta property="og:type" content="website">
<meta property="og:url" content="{canon}">
<meta property="og:title" content="{e(c["title"])}">
<meta property="og:description" content="{e(c["desc"])}">
<meta property="og:image" content="{SITE}/assets/og.png">
<meta property="og:locale" content="{"en_US" if c["lang"] == "en" else "fr_FR"}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/assets/fonts/dm-sans.woff" as="font" type="font/woff" crossorigin>
<link rel="stylesheet" href="/assets/site.css">
<script>try{{var t=localStorage.getItem("theme");if(t)document.documentElement.dataset.theme=t;{redir}}}catch(e){{}}document.documentElement.classList.add("js");</script>
<script type="application/ld+json">{json.dumps(person, ensure_ascii=False)}</script>
</head>
<body>
<a class="skip" href="#main">{e(c["skip"])}</a>
<div class="progress" aria-hidden="true"><i></i></div>
<header class="top">
  <div class="wrap top-in">
    <a class="mark" href="#top" aria-label="DsPrimis"><span class="mono" aria-hidden="true">DP</span><span class="mark-t">DsPrimis</span></a>
    <nav class="nav" aria-label="Sections"><ul>{nav}</ul><span class="nav-pill" aria-hidden="true"></span></nav>
    <div class="top-tools">
      <a class="lang" href="{c["other"]}" hreflang="{c["other_lang"]}" lang="{c["other_lang"]}" data-lang="{c["other_lang"]}" aria-label="{e(c["other_name"])}" title="{e(c["other_name"])}">{e(c["other_label"])}</a>
      <button class="theme" type="button" aria-label="{e(c["theme"])}" title="{e(c["theme"])}"><svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 3a9 9 0 1 0 0 18V3Z"/><circle cx="12" cy="12" r="8.25" fill="none" stroke="currentColor" stroke-width="1.5"/></svg></button>
      <button class="burger" type="button" aria-expanded="false" aria-controls="mnav" aria-label="{e(c["menu"])}" data-open="{e(c["menu"])}" data-close="{e(c["close"])}"><i></i><i></i></button>
    </div>
  </div>
</header>
<div class="mnav" id="mnav" hidden>
  <ul>{mnav}</ul>
  <a class="mnav-lang" href="{c["other"]}" hreflang="{c["other_lang"]}" lang="{c["other_lang"]}" data-lang="{c["other_lang"]}">{e(c["other_name"])}</a>
</div>
<main id="main">
  <section class="hero" id="top" aria-labelledby="hero-t">
    <div class="hero-bg" aria-hidden="true"></div>
    <div class="wrap hero-in">
      <div class="hero-main">
        <p class="avail" data-hero="0"><span class="pulse" aria-hidden="true"></span>{e(c["status"])}</p>
        <h1 id="hero-t" aria-label="{e(c["h1a"] + " " + c["rot"][0] + " " + c["h1c"])}">
          <span class="ln" aria-hidden="true"><span data-hero="1">{e(c["h1a"])}</span></span>
          <span class="ln" aria-hidden="true"><span data-hero="2" class="rot" data-rot>{rot}<i class="rot-bar"></i></span></span>
          <span class="ln" aria-hidden="true"><span data-hero="3">{e(c["h1c"])}</span></span>
        </h1>
        <p class="lead" data-hero="4">{e(c["lead"])}</p>
        <p class="actions" data-hero="5"><a class="btn" href="#work" data-magnet><span>{e(c["cta1"])}</span></a><a class="btn btn-ghost" href="{WA}" target="_blank" rel="noopener" data-magnet><span>{e(c["cta2"])}</span></a></p>
      </div>
      <aside class="hero-side" data-hero="4">
        <div class="code" data-tilt>
          <div class="code-bar"><span class="code-file">fritz.ts</span><span class="code-lang">TS</span></div>
          <pre class="code-body" aria-hidden="true"><code class="ghost">{code_html()}</code><code class="typed" data-type></code><span class="caret"></span></pre>
        </div>
        <p class="clock"><span>{e(c["clock"])}</span><strong data-time>--:--</strong></p>
      </aside>
    </div>
    <div class="wrap"><dl class="stats">{stats}</dl></div>
  </section>

  <div class="marquee" aria-hidden="true"><ul>{marquee}</ul><ul>{marquee}</ul></div>

  <section class="sec wrap" id="about" aria-labelledby="about-t">
    {head_row(1, "about", c["about_t"])}
    <p class="statement" data-words>{words}</p>
    <div class="about-cols">{about}</div>
  </section>

  <section class="sec wrap" id="work" aria-labelledby="work-t">
    {head_row(2, "work", c["work_t"])}
    <article class="project">
      <div class="project-top">
        <div class="project-id" data-reveal>
          <h3>WhaRise</h3>
          <p class="status"><span class="pulse" aria-hidden="true"></span>{e(c["wr_status"])}</p>
        </div>
        <div class="project-txt">
          <p class="project-lead" data-reveal>{e(c["wr_lead"])}</p>
          <p class="role" data-reveal style="--d:1"><strong>{e(c["wr_role_t"])}.</strong> {e(c["wr_role"])}</p>
          <p data-reveal style="--d:2"><a class="btn" href="https://wharise.site" target="_blank" rel="noopener" data-magnet><span>{e(c["wr_visit"])}</span></a></p>
        </div>
      </div>
      <figure class="shots" data-parallax>
        <div class="shot-desk" data-reveal="scale"><img src="/assets/wharise-desktop.webp" width="1920" height="1200" alt="{e(c["wr_alt_desk"])}" loading="lazy" decoding="async"></div>
        <div class="shot-mob" data-speed><img src="/assets/wharise-mobile.webp" width="780" height="1688" alt="{e(c["wr_alt_mob"])}" loading="lazy" decoding="async"></div>
      </figure>
      <div class="project-grid">
        <section aria-labelledby="spec-t"><h4 id="spec-t" class="sub" data-reveal>{e(c["spec_t"])}</h4><dl class="sheet">{spec}</dl></section>
        <section aria-labelledby="hard-t"><h4 id="hard-t" class="sub" data-reveal>{e(c["hard_t"])}</h4><ul class="accs">{hard}</ul></section>
      </div>
      <p class="note" data-reveal>{e(c["wr_note"])}</p>
    </article>
    <div class="next">
      <h3 class="sub" data-reveal>{e(c["next_t"])}</h3>
      <div class="soon-grid">{nxt}</div>
    </div>
  </section>

  <section class="sec wrap" id="path" aria-labelledby="path-t">
    {head_row(3, "path", c["path_t"])}
    <ol class="timeline" data-timeline>{path}</ol>
  </section>

  <section class="sec wrap" id="tools" aria-labelledby="tools-t">
    {head_row(4, "tools", c["tools_t"])}
    <p class="intro" data-reveal>{e(c["tools_lead"])}</p>
    <div class="tools">{tools}</div>
  </section>

  <section class="sec wrap" id="syrix" aria-labelledby="syrix-t">
    {head_row(5, "syrix", c["syrix_t"])}
    <div class="syrix" data-reveal="scale">
      <div class="syrix-in">
        <p class="syrix-role">{e(c["syrix_role"])}</p>
        <h3>{e(c["syrix_h"])}</h3>
        <p>{e(c["syrix"])}</p>
        <ul class="inline-links">{syl}</ul>
      </div>
    </div>
  </section>

  <section class="sec wrap contact" id="contact" aria-labelledby="contact-t">
    {head_row(6, "contact", c["contact_t"])}
    <p class="contact-h" data-words>{"".join(f'<span class="w">{e(w)}</span> ' for w in c["contact_h"].split(" "))}</p>
    <div class="contact-grid">
      <div>
        <p class="intro" data-reveal>{e(c["contact"])}</p>
        <p class="actions" data-reveal style="--d:1"><a class="btn btn-big" href="{WA}" target="_blank" rel="noopener" data-magnet><span>{e(c["cta2"])}</span></a>
        <button class="copy" type="button" data-copy="{PHONE}" data-done="{e(c["copied"])}"><span>{e(c["copy"])}</span></button></p>
      </div>
      <ul class="contacts">{links}</ul>
    </div>
  </section>
</main>
<footer class="foot">
  <div class="wrap foot-in">
    <p>© <span data-year>2026</span> {e(c["foot"])}</p>
    <p class="foot-links"><a href="{c["other"]}" hreflang="{c["other_lang"]}" lang="{c["other_lang"]}" data-lang="{c["other_lang"]}">{e(c["other_name"])}</a><a href="#top">{e(c["totop"])}</a></p>
  </div>
</footer>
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
