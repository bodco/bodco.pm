# bodco.pm

The front page of bodco: Bohdan N. and his two products, Control Tower and Pacenote.
A maker's page, not a CV. EN at `/`, UK at `/uk/`.

The CV lives apart at `/cv/` and `/uk/cv/`: not linked from the site, `noindex`, not in the sitemap.
Share that link with recruiters directly.

## Look

Broadsheet, the theme shared with Pacenote: Inter Tight (up to Black) and IBM Plex Mono, ink rules
(3 px section, 4 px card top, hairlines between items), square corners, giant numbers, ultramarine
(#2B2BF0 light, #5552FF dark) only for actions and the full stop. Light, dark or auto (follows the system).
Token values are copied from the Pacenote generated theme; if Pacenote changes them, update
`src/styles/broadsheet.css` by hand.

## Logo

`bodco` in Inter Tight Black with an ultramarine square full stop. Outlined paths, no font needed.

| File | Use |
|---|---|
| `public/brand/bodco-wordmark-ink.svg` | wordmark on light |
| `public/brand/bodco-wordmark-white.svg` | wordmark on dark |
| `public/brand/bodco-symbol-ink.svg` | square symbol, "b." on ink (app icon, avatar) |
| `public/brand/bodco-symbol-paper.svg` | square symbol on paper |
| `src/components/Wordmark.astro` | inline wordmark, letters in `currentColor`, stop in `--accent` |

Rebuild after a change in `scripts/make-logo.py`: `npm run logo`, then
`python3 scripts/make-images.py "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"` for
favicon-32.png, apple-touch-icon.png and og.png (needs `pip install fonttools brotli playwright`).

## Where the content lives

| What | File |
|---|---|
| Front page copy, EN and UK side by side, product versions | `src/data/site.mjs` |
| CV facts and file names (from the Truth Bank) | `src/data/cv.mjs` |
| CV files | `public/cv/` |
| Theme tokens | `src/styles/broadsheet.css` |
| Layout | `src/styles/site.css` |

## Rules for the text

Name is always "Bohdan N.". No client, employer or product names from client work on the front page,
no employer timeline, no "open to work", no CV buttons on the front page, no long dashes.
`npm run check:text` fails on a long dash or on any word from the git-ignored `.private-words`.

## Run

```
npm install
npm run dev          # http://localhost:4321
npm run check:text
npm run build        # dist/, then scripts/csp.mjs adds the Content-Security-Policy
npm run cv           # regenerate public/cv/*.pdf and *.docx from src/data/cv.mjs (Chrome: CHROMIUM_PATH=...)
```

## Analytics

Google Analytics 4 with Consent Mode v2 (`src/components/Analytics.astro`): nothing is stored until the visitor accepts.

## Deploy

Same as before: GitHub Pages from the `bodco/bodco.pm` repository, workflow `.github/workflows/deploy.yml`,
custom domain in `public/CNAME`. Push to `main`.
