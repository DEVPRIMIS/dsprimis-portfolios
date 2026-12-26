#!/usr/bin/env python3
import html, json, sys, pathlib

SITE = "https://dsprimis-portfolio.zone.id"
WA = "https://wa.me/50956880231"

C = {
"en": {
  "lang": "en", "url": "/", "other": "/fr", "other_label": "Français", "other_lang": "fr",
  "title": "Fritz (DsPrimis), full-stack developer in Haiti",
  "desc": "Fritz, also known as DsPrimis, is a self-taught full-stack developer from Port-de-Paix, Haiti. Builder of WhaRise and co-founder of Syrix Vision Company.",
  "skip": "Skip to content",
  "nav": [("about", "About"), ("work", "Work"), ("path", "Path"), ("tools", "Tools"), ("syrix", "Syrix"), ("contact", "Contact")],
  "theme": "Switch between light and dark",
  "h1": "I build web products from Port‑de‑Paix, Haiti.",
  "lead": "I’m Fritz, also known as DsPrimis. I’m a self-taught full-stack developer, writing code since 2024. I design, build and run my own products end to end, from the database to the last pixel. The first one, WhaRise, is live.",
  "cta1": "See WhaRise", "cta2": "Message me on WhatsApp",
  "facts": [("Based in", "Port-de-Paix, Haiti"), ("Writing code since", "2024"), ("Working on", "WhaRise and two new products"), ("Local time", "__TIME__")],
  "time_suffix": "in Port-de-Paix",
  "about_t": "About",
  "about": [
    "I started programming in 2024, without a degree or a bootcamp: an editor, the documentation and a lot of late nights. I learned by shipping things and fixing what broke, one project at a time.",
    "I care about the parts people never see but always feel: pages that stay fast on a slow mobile connection, payments that never charge twice, error messages that say what to do next, and products that speak the language of the person using them.",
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
  "next_t": "Next", "next": "Two more products are in development. They’ll appear here once they’re live.",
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
  "tools": [("Languages", "TypeScript, JavaScript, Python, PHP"), ("Front end", "React, Next.js, Tailwind CSS, HTML, CSS"), ("Back end", "Node.js, PostgreSQL, Redis, REST APIs"), ("Infrastructure", "Linux, nginx, systemd, Vercel, Git and GitHub"), ("Services", "Stripe, Cloudflare, Resend")],
  "syrix_t": "Syrix",
  "syrix_h": "Syrix Vision Company",
  "syrix": "I co-founded Syrix Vision Company with InconnuBoy. It’s a small, selective community of about fifteen developers and digital creators working across web, mobile, AI, security and cloud. We build the tools we wish existed, then share them.",
  "syrix_links": [("syrix-vision.xyz", "https://syrix-vision.xyz"), ("GitHub", "https://github.com/SYRIX-COMPANY"), ("Instagram", "https://www.instagram.com/syrixcompany"), ("syrixcompany@gmail.com", "mailto:syrixcompany@gmail.com")],
  "contact_t": "Contact",
  "contact_h": "Have a project or a role in mind?",
  "contact": "I take on freelance work and I’m open to collaborations, wherever you are. WhatsApp is the fastest way to reach me.",
  "links": [("WhatsApp", "+509 5688 0231", WA), ("Telegram", "@dsprimis", "https://t.me/dsprimis"), ("GitHub", "@DEVPRIMIS", "https://github.com/DEVPRIMIS"), ("YouTube", "@dsprimis", "https://www.youtube.com/@dsprimis")],
  "foot": "Fritz (DsPrimis). Designed and built by hand in Port-de-Paix.",
},
"fr": {
  "lang": "fr", "url": "/fr", "other": "/", "other_label": "English", "other_lang": "en",
  "title": "Fritz (DsPrimis), développeur full-stack en Haïti",
  "desc": "Fritz, alias DsPrimis, est un développeur full-stack autodidacte de Port-de-Paix, en Haïti. Créateur de WhaRise et cofondateur de Syrix Vision Company.",
  "skip": "Aller au contenu",
  "nav": [("about", "À propos"), ("work", "Projets"), ("path", "Parcours"), ("tools", "Outils"), ("syrix", "Syrix"), ("contact", "Contact")],
  "theme": "Passer du mode clair au mode sombre",
  "h1": "Je crée des produits web depuis Port‑de‑Paix, en Haïti.",
  "lead": "Je m’appelle Fritz, on me connaît aussi sous le nom de DsPrimis. Je suis développeur full-stack autodidacte et j’écris du code depuis 2024. Je conçois, développe et fais tourner mes propres produits de bout en bout, de la base de données jusqu’au dernier pixel. Le premier, WhaRise, est en ligne.",
  "cta1": "Voir WhaRise", "cta2": "M’écrire sur WhatsApp",
  "facts": [("Basé à", "Port-de-Paix, Haïti"), ("Développeur depuis", "2024"), ("En ce moment", "WhaRise et deux nouveaux produits"), ("Heure locale", "__TIME__")],
  "time_suffix": "à Port-de-Paix",
  "about_t": "À propos",
  "about": [
    "J’ai commencé à programmer en 2024, sans diplôme ni formation accélérée : un éditeur, la documentation et beaucoup de nuits blanches. J’ai appris en mettant des projets en ligne et en réparant ce qui cassait, un projet après l’autre.",
    "Je fais attention à ce que les gens ne voient jamais mais ressentent toujours : des pages qui restent rapides sur une connexion mobile lente, des paiements qui ne débitent jamais deux fois, des messages d’erreur qui disent quoi faire, et des produits qui parlent la langue de la personne qui les utilise.",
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
  "next_t": "La suite", "next": "Deux autres produits sont en cours de développement. Ils apparaîtront ici dès qu’ils seront en ligne.",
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
  "tools": [("Langages", "TypeScript, JavaScript, Python, PHP"), ("Front-end", "React, Next.js, Tailwind CSS, HTML, CSS"), ("Back-end", "Node.js, PostgreSQL, Redis, API REST"), ("Infrastructure", "Linux, nginx, systemd, Vercel, Git et GitHub"), ("Services", "Stripe, Cloudflare, Resend")],
  "syrix_t": "Syrix",
  "syrix_h": "Syrix Vision Company",
  "syrix": "J’ai cofondé Syrix Vision Company avec InconnuBoy. C’est une petite communauté sélective d’une quinzaine de développeurs et de créateurs numériques, qui travaillent sur le web, le mobile, l’IA, la sécurité et le cloud. Nous créons les outils que nous aimerions avoir, puis nous les partageons.",
  "syrix_links": [("syrix-vision.xyz", "https://syrix-vision.xyz"), ("GitHub", "https://github.com/SYRIX-COMPANY"), ("Instagram", "https://www.instagram.com/syrixcompany"), ("syrixcompany@gmail.com", "mailto:syrixcompany@gmail.com")],
  "contact_t": "Contact",
  "contact_h": "Un projet ou un poste en tête ?",
  "contact": "J’accepte des missions freelance et je suis ouvert aux collaborations, où que vous soyez. WhatsApp est le moyen le plus rapide de me joindre.",
  "links": [("WhatsApp", "+509 5688 0231", WA), ("Telegram", "@dsprimis", "https://t.me/dsprimis"), ("GitHub", "@DEVPRIMIS", "https://github.com/DEVPRIMIS"), ("YouTube", "@dsprimis", "https://www.youtube.com/@dsprimis")],
  "foot": "Fritz (DsPrimis). Conçu et développé à la main à Port-de-Paix.",
},
}

e = html.escape

def ext(url):
    return ' target="_blank" rel="noopener"' if url.startswith("http") else ""

def page(c):
    root = "" if c["lang"] == "en" else "../"
    canon = SITE + ("/" if c["url"] == "/" else c["url"])
    person = {
        "@context": "https://schema.org", "@type": "Person", "name": "Fritz", "alternateName": "DsPrimis",
        "jobTitle": "Full-stack developer", "url": SITE + "/",
        "address": {"@type": "PostalAddress", "addressLocality": "Port-de-Paix", "addressCountry": "HT"},
        "sameAs": ["https://github.com/DEVPRIMIS", "https://www.youtube.com/@dsprimis", "https://t.me/dsprimis"],
        "worksFor": {"@type": "Organization", "name": "Syrix Vision Company", "url": "https://syrix-vision.xyz"},
    }
    nav = "".join(f'<li><a href="#{i}">{e(l)}</a></li>' for i, l in c["nav"])
    facts = "".join(
        f'<div><dt>{e(k)}</dt><dd>' + (f'<span data-time>--:--</span> {e(c["time_suffix"])}' if v == "__TIME__" else e(v)) + '</dd></div>'
        for k, v in c["facts"])
    about = "".join(f"<p>{e(p)}</p>" for p in c["about"])
    spec = "".join(f"<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>" for k, v in c["spec"])
    hard = "".join(f'<li><h4>{e(h)}</h4><p>{e(p)}</p></li>' for h, p in c["hard"])
    path = "".join(f'<li><span class="year">{e(y)}</span><div><h3>{e(h)}</h3><p>{e(p)}</p></div></li>' for y, h, p in c["path"])
    tools = "".join(f"<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>" for k, v in c["tools"])
    syl = "".join(f'<li><a href="{e(u)}"{ext(u)}>{e(l)}</a></li>' for l, u in c["syrix_links"])
    links = "".join(f'<li><span class="via">{e(k)}</span><a href="{e(u)}"{ext(u)}>{e(v)}</a></li>' for k, v, u in c["links"])

    def row(id_, title, body):
        return f'<section class="row" id="{id_}" aria-labelledby="{id_}-t"><h2 id="{id_}-t">{e(title)}</h2><div class="body">{body}</div></section>'

    work = f'''
      <article class="project">
        <header class="project-head">
          <h3>WhaRise</h3>
          <p class="status"><span class="dot" aria-hidden="true"></span>{e(c["wr_status"])}</p>
        </header>
        <p class="project-lead">{e(c["wr_lead"])}</p>
        <p class="role"><strong>{e(c["wr_role_t"])}.</strong> {e(c["wr_role"])}</p>
        <p class="visit"><a class="btn" href="https://wharise.site" target="_blank" rel="noopener">{e(c["wr_visit"])}</a></p>
        <figure class="shots">
          <img class="shot-desk" src="{root}assets/wharise-desktop.webp" width="1920" height="1200" alt="{e(c["wr_alt_desk"])}" loading="lazy" decoding="async">
          <img class="shot-mob" src="{root}assets/wharise-mobile.webp" width="780" height="1688" alt="{e(c["wr_alt_mob"])}" loading="lazy" decoding="async">
        </figure>
        <div class="split">
          <section aria-labelledby="spec-t"><h4 id="spec-t" class="sub">{e(c["spec_t"])}</h4><dl class="sheet">{spec}</dl></section>
          <section aria-labelledby="hard-t"><h4 id="hard-t" class="sub">{e(c["hard_t"])}</h4><ul class="hard">{hard}</ul></section>
        </div>
        <p class="note">{e(c["wr_note"])}</p>
      </article>
      <div class="next"><h3>{e(c["next_t"])}</h3><p>{e(c["next"])}</p></div>'''

    body = (
        row("about", c["about_t"], f'<div class="prose">{about}</div>')
        + row("work", c["work_t"], work)
        + row("path", c["path_t"], f'<ol class="timeline">{path}</ol>')
        + row("tools", c["tools_t"], f'<p class="intro">{e(c["tools_lead"])}</p><dl class="sheet">{tools}</dl>')
        + row("syrix", c["syrix_t"], f'<h3>{e(c["syrix_h"])}</h3><p class="intro">{e(c["syrix"])}</p><ul class="inline-links">{syl}</ul>')
        + row("contact", c["contact_t"], f'<p class="contact-h">{e(c["contact_h"])}</p><p class="intro">{e(c["contact"])}</p><ul class="contacts">{links}</ul>')
    )

    redir = ('var l=localStorage.getItem("lang");if(l==="fr"||(!l&&/^fr\\b/i.test(navigator.language||"")))location.replace("/fr"+location.hash);' if c["lang"] == "en" else "")
    return f'''<!doctype html>
<html lang="{c["lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(c["title"])}</title>
<meta name="description" content="{e(c["desc"])}">
<link rel="canonical" href="{canon}">
<link rel="alternate" hreflang="en" href="{SITE}/">
<link rel="alternate" hreflang="fr" href="{SITE}/fr">
<link rel="alternate" hreflang="x-default" href="{SITE}/">
<meta name="theme-color" content="#F5F6F8" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0D1524" media="(prefers-color-scheme: dark)">
<meta name="robots" content="index, follow">
<meta property="og:type" content="website">
<meta property="og:url" content="{canon}">
<meta property="og:title" content="{e(c["title"])}">
<meta property="og:description" content="{e(c["desc"])}">
<meta property="og:image" content="{SITE}/assets/og.png">
<meta property="og:locale" content="{"en_US" if c["lang"] == "en" else "fr_FR"}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{root}assets/favicon.svg" type="image/svg+xml">
<link rel="preload" href="{root}assets/fonts/fira-sans-400.woff" as="font" type="font/woff" crossorigin>
<link rel="preload" href="{root}assets/fonts/fira-sans-700.woff" as="font" type="font/woff" crossorigin>
<link rel="stylesheet" href="{root}assets/site.css">
<script>try{{var t=localStorage.getItem("theme");if(t)document.documentElement.dataset.theme=t;{redir}}}catch(e){{}}</script>
<script type="application/ld+json">{json.dumps(person, ensure_ascii=False)}</script>
</head>
<body>
<a class="skip" href="#main">{e(c["skip"])}</a>
<header class="top">
  <div class="wrap top-in">
    <a class="mark" href="#top" aria-label="DsPrimis"><span aria-hidden="true">DP</span>DsPrimis</a>
    <nav aria-label="Sections"><ul>{nav}</ul></nav>
    <div class="tools-top">
      <a class="lang" href="{c["other"]}" hreflang="{c["other_lang"]}" lang="{c["other_lang"]}" data-lang="{c["other_lang"]}">{e(c["other_label"])}</a>
      <button class="theme" type="button" aria-label="{e(c["theme"])}" title="{e(c["theme"])}"><svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 3a9 9 0 1 0 0 18V3Z"/><circle cx="12" cy="12" r="8.25" fill="none" stroke="currentColor" stroke-width="1.5"/></svg></button>
    </div>
  </div>
</header>
<main id="main" class="wrap">
  <section class="hero" id="top">
    <h1>{e(c["h1"])}</h1>
    <div class="hero-grid">
      <div>
        <p class="lead">{e(c["lead"])}</p>
        <p class="actions"><a class="btn" href="#work">{e(c["cta1"])}</a><a class="link" href="{WA}" target="_blank" rel="noopener">{e(c["cta2"])}</a></p>
      </div>
      <dl class="facts">{facts}</dl>
    </div>
  </section>
  {body}
</main>
<footer class="foot wrap"><div class="foot-in">
  <p>© <span data-year>2026</span> {e(c["foot"])}</p>
  <p><a href="{c["other"]}" hreflang="{c["other_lang"]}" lang="{c["other_lang"]}" data-lang="{c["other_lang"]}">{e(c["other_label"])}</a></p>
</div></footer>
<script src="{root}assets/site.js" defer></script>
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
