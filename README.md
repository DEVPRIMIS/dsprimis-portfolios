<div align="center">
  <img src="assets/logo-mark.webp" width="96" height="96" alt="DsPrimis logo">
  <h1>DsPrimis</h1>
  <p>Personal portfolio of Fritz (DsPrimis), a full-stack developer from Port-de-Paix, Haiti.</p>
  <p><a href="https://dsprimis.tech"><strong>dsprimis.tech</strong></a> · <a href="https://dsprimis.tech/fr">Version française</a></p>
</div>

![Preview of the portfolio](assets/og.png)

## About

This site presents my work as a developer:

- **[WhaRise](https://wharise.site)**, my product that is live.
- The products I'm building next.
- My path since 2024.
- **[Syrix Vision Company](https://syrix-vision.xyz)**, the developer community I co-founded.

## Built with

- Plain HTML, CSS and JavaScript, with no framework and no dependencies
- [Inter](https://rsms.me/inter/), hosted with the site
- A small Python script that generates the English and French pages
- Hosted on [Vercel](https://vercel.com)

## Features

- English and French, with the visitor's language detected automatically
- Light and dark themes
- Scroll animations, with full support for reduced motion
- Responsive, from small phones to large screens
- No tracking and no cookies

## Run locally

```bash
git clone https://github.com/DEVPRIMIS/dsprimis-portfolios.git
cd dsprimis-portfolios
python3 -m http.server 8000
```

Then open <http://localhost:8000>.

## Edit the content

All texts, in both languages, are in `scripts/build.py`. After a change, rebuild the pages:

```bash
python3 scripts/build.py
```

## Contact

- WhatsApp: [+509 5548 9775](https://wa.me/50955489775)
- Telegram: [@dsprimis](https://t.me/dsprimis)
- GitHub: [@DEVPRIMIS](https://github.com/DEVPRIMIS)

## License

© 2026 Fritz (DsPrimis). The code is public so others can read it. The logo, texts and screenshots belong to me and may not be reused without permission.

The Inter font is licensed under the SIL Open Font License 1.1 (see `assets/fonts/OFL.txt`).
