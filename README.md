# DsPrimis, portfolio

Site personnel de Fritz (DsPrimis), en anglais (`/`) et en français (`/fr`). Site statique : aucune étape de build sur Vercel.

## Structure

- `index.html`, `fr/index.html` : les deux pages, générées par `scripts/build.py`.
- `assets/site.css`, `assets/site.js` : style et petits scripts (heure de Port-de-Paix, thème clair/sombre, langue mémorisée).
- `assets/fonts/` : Fira Sans (licence OFL, voir `OFL.txt`), hébergée ici, sans Google Fonts.
- `assets/wharise-*.webp` : captures de WhaRise. `assets/og.png` : image d'aperçu pour les partages.

## Modifier un texte

Les textes anglais et français sont en haut de `scripts/build.py`. Après une modification :

```
python3 scripts/build.py
```

Le script réécrit `index.html` et `fr/index.html`. Ne modifiez pas ces deux fichiers à la main : ils seraient écrasés.

## Langue

Un visiteur dont le navigateur est en français arrive sur `/fr`. Le lien de langue mémorise le choix du visiteur.
