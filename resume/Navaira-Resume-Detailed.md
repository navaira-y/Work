# NAVAIRA Y

**Full-Stack Product Engineer | TypeScript · React · Next.js · Node.js · PostgreSQL**

Wah Cantt, Pakistan | Open to remote (UTC+5) or UAE relocation | Available for full-time

+92 333 3128513 | navaira.builds@gmail.com | github.com/navaira-y | linkedin.com/in/navaira-y

## Summary

Full-stack product engineer with 4+ years taking web and mobile products from empty repository to production. Shipped 20+ client products end to end. Most recently took a UAE company-setup portal from front-end prototype to deployed product: Next.js entry app, Supabase data layer, row-level security, subscriptions and MFA.

## Experience

### **Clause & Code** — Full Stack Developer (Contract)  
*Nov 2024 – Jul 2026*

*Remote — UAE-based consultancy*

- Built the consultancy's production site in React 18 and TypeScript: a diagnostic quiz that turns a visitor's answers into a written fix plan, a booking flow and a three.js character.
- Wrote the prerender pipeline that makes the single-page app readable without JavaScript: per-route HTML with its own title, canonical, Open Graph tags and JSON-LD, plus sitemap.xml, robots.txt and llms.txt.
- Built the Node/Express server behind it: input validation, IP rate limiting, 16 KB body caps and security headers.
- Shipped an EN/FR/AR landing page with RTL support, a custom i18n layer and FAQ structured data, working with two other developers.
- Built a React Native (Expo) data-collection screen for a client survey app, working inside the client's sprint cycle with code reviews and client demos.
- Handled the URL layer for search: canonical tags per page, www-to-non-www redirects and legacy path handling, so cached links keep resolving.
### **Freelance Full Stack Developer**  
*May 2022 – Dec 2025*

*Remote — 20+ clients across e-commerce, services and corporate sectors*

- Delivered 20+ client products end to end as the sole engineer: discovery, database schema, API, authentication, payments and third-party integrations, deployment and post-launch maintenance.
- Built two React Native (Expo) apps from scratch, including a rewards platform where 8+ businesses funded survey and ad campaigns and users redeemed points for cash.
- Integrated booking systems, payment gateways and CRM connectors where off-the-shelf tools did not cover the requirement.
- Improved Core Web Vitals and organic search through asset optimisation, server configuration and on-page SEO; most client sites were ranking for target keywords within 1–2 months of launch.
## Selected Projects

### **Boasis Portal** — production platform for a UAE company-setup portal (Clause & Code client)  
*Sep – Nov 2026*

[github.com/navaira-y/boasis-por](https://github.com/navaira-y/boasis-por) · [boasis.ae](https://boasis.ae)

- Took a 40-screen front-end prototype from the client's team and made it a product: built the Next.js 15 entry app (email-code signup, session middleware, activation gate) and served the existing React portal behind it.
- Wrote the Supabase data layer the prototype was missing — every repository the screens expect, with per-field history and one audit row per write.
- Designed the schema in 13 migrations: 25 tables with row-level security on all of them, company rows scoped to their owner, and a unique constraint that makes a duplicate licence number impossible.
- Fixed a race in company creation: a count check alone let two simultaneous requests both pass, so a private lock row now serialises inserts, including direct REST and service-role writes.
- Built the subscription lifecycle: free-year activation, 30/14/7/1-day reminders recorded idempotently in a reminder ledger, and expiry that locks the portal and routes the account to payment.
- Added TOTP multi-factor authentication enforced below the UI — a restrictive policy on 19 tables requires a second factor once one is enrolled — plus a content security policy, rate limiting and a health/diagnostics endpoint.
- Containerised the app and deployed it on Railway with Supabase; 747 unit and integration tests pass, and typecheck, lint, tests and build gate every pull request.
- Wrote the architecture notes, an append-only decision log and the deploy runbook.

*Stack: Next.js 15, TypeScript, React, Supabase (Postgres, RLS, Auth), Docker, Railway, Vitest, Playwright*

### **Boasis Brain** — retrieval-augmented advisory service for UAE licensing  
*2026*

*Deployed behind authentication — not publicly accessible*

- Built and deployed the RAG service: vector search over a UAE licensing knowledge base using Supabase pgvector and Voyage AI embeddings, with Claude generating the answers.
- Runs as a Node.js/Express service on a Hostinger VPS, behind authentication.

*Stack: Node.js, Express, Supabase (pgvector), Voyage AI, Claude API*

### **Laha Space** — production teaching platform, seven-stage vetting pipeline  
*2026*

[github.com/navaira-y/laha-space](https://github.com/navaira-y/laha-space) · [lahaspace.com](https://lahaspace.com)

- Built the platform end to end: public listing and booking, teacher applications with document upload, a browser voice-note recorder for community onboarding and a 31-route admin panel that runs the vetting pipeline.
- Wrote the availability engine that generates bookable slots from each teacher's weekly hours, drops cancelled bookings and returns a 409 when a slot is taken mid-checkout.
- Hardened it for production: Postgres-backed sessions, Helmet, three rate limiters, admin-only media routes and four transactional email flows.

*Stack: Node.js, Express, EJS, PostgreSQL, Supabase, Resend*

- Kept the public pages server-rendered with no client framework, so listing and booking stay fast on mobile connections without a SPA bundle.
### **ISHUB Expert League** — sealed-bid platform for a UAE expert network  
*2026*

[github.com/navaira-y/ishub-expert](https://github.com/navaira-y/ishub-expert)

*Internal tool — not publicly deployed*

- Built a sealed-bid workflow where admins create projects, assign vetted experts and collect one bid per expert inside a price band; experts see only their own assignments.
- Implemented JWT authentication with role-scoped middleware, bcrypt hashing, one-bid-per-project upserts and automated invitation and assignment emails.

*Stack: React, Node.js, Express, PostgreSQL, JWT*

### **ai.clauseandcode.com** — multi-language landing page for a service launch  
*2026*

[github.com/navaira-y/ai-clauseandcode](https://github.com/navaira-y/ai-clauseandcode) · [ai.clauseandcode.com](https://ai.clauseandcode.com)

- Built an EN/FR/AR landing page with a custom i18n layer that switches copy and layout direction at runtime, and 14 FAQ entries published as structured data.
- Shipped with two other developers; the copy was client-approved and locked, so the work was design, layout and performance.

*Stack: Node.js, Express, JavaScript, JSON-LD*

### **Mobile apps** — React Native (Expo)  
*Freelance*

- Planner and fitness app: daily planning, habit tracking and reminders, tested with 80+ early users, with a Node.js/Express backend syncing data across devices.
- Rewards app: users earn redeemable cash from surveys and ads, funded by 8+ businesses running campaigns; built point-to-cash conversion, payout thresholds and a campaign dashboard.
### **Frontend craft** — Valery Residences, SMASH  
*2026*

- Scroll-driven React, three.js and GSAP sites, including a canvas video that scrubs frame by frame with scroll position.
## Skills

- **Languages:** TypeScript, JavaScript, SQL, HTML5, CSS3
- **Frontend:** React, Next.js, Tailwind CSS, React Query, three.js / React Three Fiber, GSAP
- **Backend:** Node.js, Express, REST APIs, PostgreSQL (schema design, row-level security), Supabase, Zod, JWT and session auth
- **Mobile:** React Native (Expo)
- **Testing and CI:** Vitest, Playwright, Node test runner, GitHub Actions
- **Infrastructure:** Docker, Railway, Vercel, Linux VPS, Git, Core Web Vitals, prerendering, internationalisation (RTL)
- **Domain:** UAE company setup and licensing, AED pricing, Arabic RTL, structured data for search and AI assistants

## Education

BSc Computer Science, COMSATS University, Islamabad — expected December 2026
