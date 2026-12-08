# Clause & Code

The website for Clause & Code, a UAE consultancy that maps how a business runs and builds the systems and AI agents around it.

**Live:** https://clauseandcode.com

This repository is a snapshot of the site. The live site has moved on since: it now has more blog posts and case-study pages than this code has.

## What is in it

- **Home** — a day-in-the-business comparison, the four service lines, selected work, the process, a blog strip and a diagnostic quiz.
- **Projects** — the work index, with a project finder, an agent lab and a workflow walkthrough.
- **Blog** — seven posts, each on its own URL.
- **Contact, privacy and terms** pages, and a `/simple` page with a three.js robot.
- A robot in the hero whose eyes follow the pointer, drawn in SVG and animated with `requestAnimationFrame`.

## The quiz

The quiz asks 12 or 13 questions about how work moves through a business and writes a plan in the browser: what to fix first, the answers behind it, and a check the visitor can run on their own records. The questions, scoring and wording are in `src/content/quiz.ts`. No free text from the visitor goes into a plan.

The plan appears on the page straight away and can be saved as a PDF or sent to WhatsApp; neither needs a server. The "Keep a copy" email form is not wired yet. `docs/quiz-backend.md` describes what the backend has to do.

## Stack

React 18, TypeScript, Vite 6, Tailwind CSS, three.js (React Three Fiber) on the `/simple` page, Express.

## How it is built

`npm run build` runs `vite build` and then `scripts/prerender.mjs`. The app draws its content behind a loading screen, so a crawler or an AI assistant that does not run JavaScript would see an empty page. The prerender step writes one HTML file per URL into `dist/`, each with:

- its own title, description, canonical, robots, Open Graph and Twitter tags, and JSON-LD;
- a plain, semantic copy of the page's content beside `#root`, which React removes when the app mounts;
- `sitemap.xml` with last-modified dates taken from git, plus `robots.txt`, `llms.txt` and `llms-full.txt`.

## Run it

```bash
npm install
npm run dev         # http://localhost:5173
npm run build       # builds and prerenders into dist/
npm start           # serves dist/ and the API on http://localhost:3000
npm run typecheck   # tsc -b
npm run lint        # oxlint
```

Node 18.18 or newer.

## Server

`server.js` serves the built site and hosts three endpoints: `/api/health`, `/api/contact` and `/api/drop-problem`. It validates input, rate-limits by IP, caps request bodies at 16 KB and sets security headers. The two form endpoints log the sender and the message length, never the message body, and return `202`; they do not send email yet.

The file is CommonJS on purpose: Hostinger's Passenger loads the entry file with `require()`.

`scripts/indexnow.mjs` pings IndexNow after a deploy so Bing and the engines that share its index recrawl the changed URLs.

## Layout

```
src/
  components/   home sections, the quiz, the hero robot, and the projects / simple / blog sets
  pages/        one component per route
  content/      copy, quiz questions and scoring, blog posts, legal text
  config/       site.ts (contact details and links), seo.ts (metadata and JSON-LD)
  context/      the robot's mood, shared between buttons and the hero
  hooks/        pointer tracking, scroll state, reveal-on-scroll
  lib/          keeps the document head correct after client-side navigation
scripts/
  prerender.mjs   per-route HTML, sitemap, robots and llms files
  indexnow.mjs    IndexNow ping
  shots/          Playwright screenshots, run by .github/workflows/project-shots.yml
docs/             quiz backend notes
server.js         Express server for the built site
```

## Notes

The "Book a consultation" buttons open a Google Calendar booking page. `booking-payments.md` is a plan for taking payment before the calendar opens; it is not implemented.
