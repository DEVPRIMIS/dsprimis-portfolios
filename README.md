# DsPrimis — portfolio

Personal website of **Fritz (DsPrimis)**, a self-taught full-stack developer based in Port-de-Paix, Haiti.

**Live:** [dsprimis-portfolio.zone.id](https://dsprimis-portfolio.zone.id) · English at `/`, French at `/fr`

![Preview of the portfolio](assets/og.png)

## About

This site presents my path since 2024, my live product [WhaRise](https://wharise.site), the products I'm building next, and [Syrix Vision Company](https://syrix-vision.xyz), the developer community I co-founded.

## How it's built

The site is plain HTML, CSS and JavaScript, with no framework and no dependencies.

- **Motion.** An intro screen with the logo plays on the first visit of a session. The name reveals letter by letter, and the logo glows and reacts to the pointer. Counters count up, sections fade in as you scroll, the timeline fills as you read, and the phone screenshot moves with parallax. The theme switch spreads out in a circle. All motion turns off for visitors who ask for reduced motion.
- **Bilingual.** English and French pages are generated from one content file. A visitor whose browser is set to French lands on `/fr`, and a language they pick themselves is remembered.
- **Light and dark themes.** The site follows the system setting, and visitors can switch theme by hand.
- **Fast on slow connections.** The HTML, CSS and JS together weigh about 57 KB before compression. Images are WebP and load lazily. The fonts are hosted with the site.
- **Accessible.** The markup is semantic, with a skip link and visible keyboard focus. Contrast is checked in both themes.
- **Private by default.** There is no analytics, tracking or cookie banner.
- **Search and sharing.** Each page has a canonical URL, `hreflang` links, Open Graph tags and JSON-LD (`Person`). The repo also includes `sitemap.xml` and `robots.txt`.

## Project structure

```
.
├── index.html            English page (generated)
├── fr/index.html         French page (generated)
├── 404.html
├── assets/
│   ├── site.css
│   ├── site.js           animations, local clock, theme, menu, language memory
│   ├── fonts/            Inter, WOFF (SIL Open Font License)
│   ├── logo.webp         official logo
│   ├── og.png            social preview image
│   └── wharise-*.webp    product screenshots
├── scripts/build.py      content (EN + FR) and page generator
├── sitemap.xml
├── robots.txt
└── vercel.json           clean URLs, security and cache headers
```

## Editing content

All text, in both languages, lives in `scripts/build.py`. After editing it, regenerate the pages:

```bash
python3 scripts/build.py
```

Don't edit `index.html` or `fr/index.html` by hand, because the next build overwrites them. The script needs only Python 3.

## Running locally

```bash
python3 -m http.server 8000
```

Then open <http://localhost:8000>.

## Deployment

The site is deployed on [Vercel](https://vercel.com) as a static site, with no build step. Every push to `main` goes live. `vercel.json` sets clean URLs, security headers (`nosniff`, `DENY` framing, a strict referrer policy and permissions policy), and long-term caching for fonts and images.

## Contact

- WhatsApp: [+509 5688 0231](https://wa.me/50956880231)
- Telegram: [@dsprimis](https://t.me/dsprimis)
- YouTube: [@dsprimis](https://www.youtube.com/@dsprimis)

## License

© 2026 Fritz (DsPrimis). The code is published so others can read it. The logo, the written content, the WhaRise screenshots and the personal information belong to me and may not be reused without permission.

Inter is licensed under the SIL Open Font License 1.1 (see `assets/fonts/OFL.txt`).
