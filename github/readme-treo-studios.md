# Treo Studios

The website for Treo Studios, a studio that plans and builds websites, apps, internal systems and AI automation for businesses.

**Live:** https://treo-studios.vercel.app

## What is in it

- **Home** — positioning, services, selected work, the four-step process, FAQ and contact calls to action.
- **Projects** — a card per project, each opening a step-by-step journey from the client's requirements to what was delivered.
- **About** and **Contact** pages, with a country-code picker on the phone field and a WhatsApp modal.
- A standing robot mascot whose eyes follow the pointer, and a floating "Treo-Bot" assistant with a short FAQ and a shortcut to the contact page.

## Stack

React 18, TypeScript, Vite 6, Tailwind CSS 3, Lucide icons, canvas-confetti.

Routing is hand-rolled on the History API rather than a router library: `src/App.tsx` keeps the current path in state, pushes history entries on navigation and listens for `popstate`. `vercel.json` rewrites every path to `index.html` so deep links resolve.

## Run it

```bash
npm install
npm run dev       # http://localhost:5173
npm run build
npm run preview
```

## Layout

```
src/
  components/   sections, the robot, the custom cursor, the WhatsApp modal
  pages/        Home, Projects, ProjectJourney, About, Contact
  content/      project summaries and the step-by-step journeys
  data/         country codes for the phone field
  utils/        motion helpers, click sound, WhatsApp link builder
scripts/        DOM and mobile-fit checks
```
