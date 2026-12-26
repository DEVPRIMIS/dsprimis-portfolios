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
  "role": "Full-stack developer in Port-de-Paix, Haiti",
  "lead": "I’m Fritz. I’ve been writing code since 2024, self-taught. I design, build and run my own web products, from the database to the interface. The first one, WhaRise, is live.",
  "logo_alt": "DsPrimis logo",
  "cta1": "See my work", "cta2": "Message me on WhatsApp",
  "clock": "Local time",
  "stats": [(2024, "Writing code since", 2000), (1, "Product live", 0), (2, "Products in development", 0), (14, "Languages on WhaRise", 0)],
  "about_t": "About",
  "about_d": "Who I am and how I work.",
  "about": [
    "I started programming in 2024, on my own, with the documentation and real projects. I learned by putting things online and fixing what broke.",
    "I build for the conditions of Haiti first: slow or unstable connections, entry-level phones, and many users sharing the same mobile network. My products stay fast and reliable in those conditions.",
  ],
  "info": [("Name", "Fritz"), ("Alias", "DsPrimis"), ("Based in", "Port-de-Paix, Haiti"), ("Coding since", "2024"), ("Company", "Syrix Vision Company")],
  "work_t": "Work",
  "work_d": "One product live, two in development.",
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
  "path_d": "From my first lines of code to today.",
  "path": [
    ("2024", "First lines of code", "Self-taught, starting with JavaScript and Node.js, then Python and PHP."),
    ("2025", "Learning by building", "Small tools, automations and websites, each one a little more serious than the last."),
    ("2026", "Co-founded Syrix Vision Company", "A community of developers and digital creators, started with InconnuBoy."),
    ("2026", "Launched WhaRise", "My first complete product in production, built and run on my own."),
    ("Now", "Building what comes next", "Two products in development, and open to freelance work."),
  ],
  "tools_t": "Tools",
  "tools_lead": "The tools behind WhaRise and the work I take on.",
  "tools": [("Languages", ["TypeScript", "JavaScript", "Python", "PHP"]), ("Front end", ["React", "Next.js", "Tailwind CSS", "HTML", "CSS"]), ("Back end", ["Node.js", "PostgreSQL", "Redis", "REST APIs"]), ("Infrastructure", ["Linux", "nginx", "systemd", "Vercel", "Git", "GitHub"]), ("Services", ["Stripe", "Cloudflare", "Resend"])],
  "syrix_t": "Syrix",
  "syrix_d": "The developer community I co-founded.",
  "syrix_role": "Co-founder",
  "syrix_h": "Syrix Vision Company",
  "syrix": "I co-founded Syrix Vision Company with InconnuBoy. It’s a small, selective community of about fifteen developers and digital creators working across web, mobile, AI, security and cloud. We build the tools we wish existed, then share them.",
  "syrix_links": [("syrix-vision.xyz", "https://syrix-vision.xyz"), ("GitHub", "https://github.com/SYRIX-COMPANY"), ("Instagram", "https://www.instagram.com/syrixcompany"), ("syrixcompany@gmail.com", "mailto:syrixcompany@gmail.com")],
  "contact_t": "Contact",
  "contact_d": "For freelance work or a collaboration. WhatsApp is the fastest way to reach me.",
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
  "role": "Développeur full-stack à Port-de-Paix, Haïti",
  "lead": "Je m’appelle Fritz. J’écris du code depuis 2024, en autodidacte. Je conçois, développe et fais tourner mes propres produits web, de la base de données à l’interface. Le premier, WhaRise, est en ligne.",
  "logo_alt": "Logo de DsPrimis",
  "cta1": "Voir mes projets", "cta2": "M’écrire sur WhatsApp",
  "clock": "Heure locale",
  "stats": [(2024, "J’écris du code depuis", 2000), (1, "Produit en ligne", 0), (2, "Produits en développement", 0), (14, "Langues sur WhaRise", 0)],
  "about_t": "À propos",
  "about_d": "Qui je suis et comment je travaille.",
  "about": [
    "J’ai commencé à programmer en 2024, seul, avec la documentation et de vrais projets. J’ai appris en mettant des choses en ligne et en réparant ce qui cassait.",
    "Je construis d’abord pour les conditions d’Haïti : connexions lentes ou instables, téléphones d’entrée de gamme, et beaucoup d’utilisateurs sur le même réseau mobile. Mes produits restent rapides et fiables dans ces conditions.",
  ],
  "info": [("Nom", "Fritz"), ("Alias", "DsPrimis"), ("Basé à", "Port-de-Paix, Haïti"), ("Développeur depuis", "2024"), ("Entreprise", "Syrix Vision Company")],
  "work_t": "Projets",
  "work_d": "Un produit en ligne, deux en développement.",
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
  "path_d": "De mes premières lignes de code à aujourd’hui.",
  "path": [
    ("2024", "Mes premières lignes de code", "En autodidacte, d’abord avec JavaScript et Node.js, puis Python et PHP."),
    ("2025", "Apprendre en construisant", "De petits outils, des automatisations et des sites web, chacun un peu plus sérieux que le précédent."),
    ("2026", "Cofondateur de Syrix Vision Company", "Une communauté de développeurs et de créateurs numériques, lancée avec InconnuBoy."),
    ("2026", "Lancement de WhaRise", "Mon premier produit complet en production, développé et géré seul."),
    ("Aujourd’hui", "Construire la suite", "Deux produits en développement, et disponible pour des missions freelance."),
  ],
  "tools_t": "Outils",
  "tools_lead": "Les outils derrière WhaRise et les projets que j’accepte.",
  "tools": [("Langages", ["TypeScript", "JavaScript", "Python", "PHP"]), ("Front-end", ["React", "Next.js", "Tailwind CSS", "HTML", "CSS"]), ("Back-end", ["Node.js", "PostgreSQL", "Redis", "API REST"]), ("Infrastructure", ["Linux", "nginx", "systemd", "Vercel", "Git", "GitHub"]), ("Services", ["Stripe", "Cloudflare", "Resend"])],
  "syrix_t": "Syrix",
  "syrix_d": "La communauté de développeurs que j’ai cofondée.",
  "syrix_role": "Cofondateur",
  "syrix_h": "Syrix Vision Company",
  "syrix": "J’ai cofondé Syrix Vision Company avec InconnuBoy. C’est une petite communauté sélective d’une quinzaine de développeurs et de créateurs numériques, qui travaillent sur le web, le mobile, l’IA, la sécurité et le cloud. Nous créons les outils que nous aimerions avoir, puis nous les partageons.",
  "syrix_links": [("syrix-vision.xyz", "https://syrix-vision.xyz"), ("GitHub", "https://github.com/SYRIX-COMPANY"), ("Instagram", "https://www.instagram.com/syrixcompany"), ("syrixcompany@gmail.com", "mailto:syrixcompany@gmail.com")],
  "contact_t": "Contact",
  "contact_d": "Pour une mission freelance ou une collaboration. WhatsApp est le moyen le plus rapide de me joindre.",
  "copy": "Copier le numéro", "copied": "Copié",
  "links": [("WhatsApp", PHONE, WA), ("Telegram", "@dsprimis", "https://t.me/dsprimis"), ("GitHub", "@DEVPRIMIS", "https://github.com/DEVPRIMIS"), ("YouTube", "@dsprimis", "https://www.youtube.com/@dsprimis")],
  "foot": "Fritz (DsPrimis). Conçu et développé à la main à Port-de-Paix.",
  "totop": "Haut de page",
},
}


STACK = ["TypeScript", "Next.js", "React", "Node.js", "PostgreSQL", "Redis", "Tailwind CSS", "Python", "PHP", "Linux", "nginx", "Stripe", "Cloudflare", "Vercel", "Git"]

e = html.escape

def ext(url):
    return ' target="_blank" rel="noopener"' if url.startswith("http") else ""

def head(id_, title, desc):
    d = f'<p>{e(desc)}</p>' if desc else ""
    return f'<header class="sec-head" data-reveal><h2 id="{id_}-t">{e(title)}</h2>{d}</header>'

ARROW = '<svg class="go" width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17 17 7M9 7h8v8" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'

def page(c):
    canon = SITE + ("/" if c["url"] == "/" else c["url"])
    person = {
        "@context": "https://schema.org", "@type": "Person", "name": "Fritz", "alternateName": "DsPrimis",
        "jobTitle": "Full-stack developer", "url": SITE + "/", "image": SITE + "/assets/logo.webp",
        "address": {"@type": "PostalAddress", "addressLocality": "Port-de-Paix", "addressCountry": "HT"},
        "sameAs": ["https://github.com/DEVPRIMIS", "https://www.youtube.com/@dsprimis", "https://t.me/dsprimis"],
        "worksFor": {"@type": "Organization", "name": "Syrix Vision Company", "url": "https://syrix-vision.xyz"},
    }
    nav = "".join(f'<li><a href="#{i}" data-nav="{i}">{e(l)}</a></li>' for i, l in c["nav"])
    mnav = "".join(f'<li style="--i:{k}"><a href="#{i}">{e(l)}</a></li>' for k, (i, l) in enumerate(c["nav"]))
    letters = "".join(f'<span style="--i:{k}">{e(ch)}</span>' for k, ch in enumerate("DsPrimis"))
    stats = "".join(
        f'<div class="stat card" data-reveal style="--d:{k}"><dt>{e(l)}</dt><dd><span data-count="{v}" data-from="{f}">{v}</span></dd></div>'
        for k, (v, l, f) in enumerate(c["stats"]))
    marquee = "".join(f"<li>{e(t)}</li>" for t in STACK)
    about = "".join(f'<p>{e(p)}</p>' for p in c["about"])
    info = "".join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a, b in c["info"])
    spec = "".join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a, b in c["spec"])
    hard = "".join(
        f'<li class="acc{" open" if k == 0 else ""}"><h4><button type="button" aria-expanded="{"true" if k == 0 else "false"}" aria-controls="hard-{k}" id="hard-b{k}">'
        f'<span>{e(h)}</span><i aria-hidden="true"></i></button></h4>'
        f'<div class="acc-p" id="hard-{k}" role="region" aria-labelledby="hard-b{k}"><div><p>{e(p)}</p></div></div></li>'
        for k, (h, p) in enumerate(c["hard"]))
    nxt = "".join(
        f'<article class="soon card" data-reveal style="--d:{k}"><div class="soon-top"><h4>{e(t)}</h4><span class="badge"><i aria-hidden="true"></i>{e(c["next_badge"])}</span></div>'
        f'<div class="skel" aria-hidden="true"><b></b><b></b><b></b></div><p>{e(d)}</p></article>'
        for k, (t, d) in enumerate(c["next"]))
    path = "".join(
        f'<li data-step><span class="node" aria-hidden="true"></span><div><span class="year">{e(y)}</span><h3>{e(h)}</h3><p>{e(p)}</p></div></li>'
        for y, h, p in c["path"])
    tools = "".join(
        f'<div class="tgroup card" data-reveal style="--d:{k}"><h3>{e(g)}</h3><ul>' + "".join(f"<li>{e(t)}</li>" for t in items) + "</ul></div>"
        for k, (g, items) in enumerate(c["tools"]))
    syl = "".join(f'<li><a href="{e(u)}"{ext(u)}>{e(l)}</a></li>' for l, u in c["syrix_links"])
    links = "".join(
        f'<li><a href="{e(u)}"{ext(u)}><span class="via">{e(a)}</span><span class="handle">{e(v)}</span>{ARROW}</a></li>'
        for a, v, u in c["links"])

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
    <a class="mark" href="#top" aria-label="DsPrimis"><img src="/assets/logo-mark.webp" width="36" height="36" alt=""><span>DsPrimis</span></a>
    <nav class="nav" aria-label="Sections"><ul>{nav}</ul><span class="nav-pill" aria-hidden="true"></span></nav>
    <div class="top-tools">
      <a class="ibtn lang" href="{c["other"]}" hreflang="{c["other_lang"]}" lang="{c["other_lang"]}" data-lang="{c["other_lang"]}" aria-label="{e(c["other_name"])}" title="{e(c["other_name"])}">{e(c["other_label"])}</a>
      <button class="ibtn theme" type="button" aria-label="{e(c["theme"])}" title="{e(c["theme"])}"><svg width="17" height="17" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 3a9 9 0 1 0 0 18V3Z"/><circle cx="12" cy="12" r="8.25" fill="none" stroke="currentColor" stroke-width="1.6"/></svg></button>
      <button class="ibtn burger" type="button" aria-expanded="false" aria-controls="mnav" aria-label="{e(c["menu"])}" data-open="{e(c["menu"])}" data-close="{e(c["close"])}"><i></i><i></i></button>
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
        <p class="pill" data-hero="0"><span class="pulse" aria-hidden="true"></span>{e(c["status"])}</p>
        <h1 id="hero-t"><span class="name" aria-label="DsPrimis"><span aria-hidden="true">{letters}</span></span><span class="role" data-hero="2">{e(c["role"])}</span></h1>
        <p class="lead" data-hero="3">{e(c["lead"])}</p>
        <p class="actions" data-hero="4"><a class="btn" href="#work" data-magnet><span>{e(c["cta1"])}</span></a><a class="btn btn-2" href="{WA}" target="_blank" rel="noopener" data-magnet><span>{e(c["cta2"])}</span></a></p>
      </div>
      <div class="hero-logo" data-hero="2">
        <div class="logo-card" data-tilt>
          <img src="/assets/logo.webp" width="640" height="640" alt="{e(c["logo_alt"])}" fetchpriority="high">
          <span class="shine" aria-hidden="true"></span>
        </div>
        <p class="clock card"><span>{e(c["clock"])}, Port-de-Paix</span><strong data-time>--:--</strong></p>
      </div>
    </div>
    <div class="wrap"><dl class="stats">{stats}</dl></div>
  </section>

  <div class="marquee" aria-hidden="true"><ul>{marquee}</ul><ul>{marquee}</ul></div>

  <section class="sec wrap" id="about" aria-labelledby="about-t">
    {head("about", c["about_t"], c["about_d"])}
    <div class="about">
      <div class="card about-txt" data-reveal>{about}</div>
      <dl class="card info" data-reveal style="--d:1">{info}</dl>
    </div>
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
      <div class="project-foot"><p class="note">{e(c["wr_note"])}</p><a class="btn" href="https://wharise.site" target="_blank" rel="noopener" data-magnet><span>{e(c["wr_visit"])}</span></a></div>
    </article>
    <h3 class="sub next-t" data-reveal>{e(c["next_t"])}</h3>
    <div class="soon-grid">{nxt}</div>
  </section>

  <section class="sec wrap" id="path" aria-labelledby="path-t">
    {head("path", c["path_t"], c["path_d"])}
    <div class="card"><ol class="timeline" data-timeline>{path}</ol></div>
  </section>

  <section class="sec wrap" id="tools" aria-labelledby="tools-t">
    {head("tools", c["tools_t"], c["tools_lead"])}
    <div class="tools">{tools}</div>
  </section>

  <section class="sec wrap" id="syrix" aria-labelledby="syrix-t">
    {head("syrix", c["syrix_t"], c["syrix_d"])}
    <div class="syrix" data-reveal>
      <div class="syrix-in">
        <span class="badge-role">{e(c["syrix_role"])}</span>
        <h3>{e(c["syrix_h"])}</h3>
        <p>{e(c["syrix"])}</p>
        <ul class="chips-links">{syl}</ul>
      </div>
    </div>
  </section>

  <section class="sec wrap" id="contact" aria-labelledby="contact-t">
    {head("contact", c["contact_t"], c["contact_d"])}
    <div class="contact">
      <div class="card contact-cta" data-reveal>
        <img src="/assets/logo-mark.webp" width="64" height="64" alt="">
        <p class="contact-num">{PHONE}</p>
        <p class="actions"><a class="btn" href="{WA}" target="_blank" rel="noopener" data-magnet><span>{e(c["cta2"])}</span></a><button class="btn btn-2 copy" type="button" data-copy="{PHONE}" data-done="{e(c["copied"])}"><span>{e(c["copy"])}</span></button></p>
      </div>
      <ul class="card contacts" data-reveal style="--d:1">{links}</ul>
    </div>
  </section>
</main>
<footer class="foot">
  <div class="wrap foot-in">
    <p class="foot-brand"><img src="/assets/logo-mark.webp" width="24" height="24" alt=""><span>© <span data-year>2026</span> {e(c["foot"])}</span></p>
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
