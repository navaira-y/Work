# ai.clauseandcode.com

The landing page and blog for Clause & Code's AI discoverability service, in English, French and Arabic. Static HTML served by a small Express app.

**Live:** https://ai.clauseandcode.com

## What is in it

- `public/index.html` — the landing page: the problem, the five parts of the system, the timeline, the comparison and the FAQ.
- `public/blog/` — nine posts, one folder each, plus an index.
- `public/book-call/` and `public/contact/` — the booking and contact pages.
- `public/fr/` and `public/ar/` — French and Arabic copies of every page.
- `public/lang/fr.json` and `public/lang/ar.json` — the strings the language switcher swaps in on the English pages.

The copy is client-approved and locked. Layout and design can change; the wording should not.

## Languages

English is the source and lives in the HTML. The French and Arabic pages are separate files with their own URLs and `hreflang` tags, and the Arabic pages are right-to-left.

On the English pages, `public/js/i18n.js` swaps text from the JSON dictionaries when the visitor picks a language, stores the choice in `localStorage` and accepts `?lang=fr` or `?lang=ar` in the URL.

## Search

Every page has its own title, description, canonical, Open Graph tags and `hreflang` links for `en`, `fr`, `ar` and `x-default`. The FAQ is marked up as `FAQPage` JSON-LD. `sitemap.xml`, `robots.txt` and `llms.txt` sit in `public/`.

## Run it

```bash
npm install
npm start     # http://localhost:3000
```

`server.js` serves `public/`, sets a content security policy and the usual security headers, and reads `PORT` from the environment. There is no build step and no database.
