# NAVAIRA Y

**Full Stack Engineer | TypeScript · React · Next.js · Node.js · PostgreSQL**

Wah Cantt, Pakistan | Open to remote (UTC+5) or UAE relocation | Available for full-time

+92 333 3128513 | navaira.builds@gmail.com | github.com/navaira-y | linkedin.com/in/navaira-y

## Summary

Product-minded full-stack engineer with 4+ years taking web and mobile products from empty repository to production. Shipped 20+ client products end to end. Most recently took a UAE company-setup platform from front-end prototype to deployed product: Next.js entry app, Supabase data layer, row-level security, subscriptions and MFA.

## Experience

### **Clause & Code** — Full Stack Developer (Contract)  
*Nov 2024 – Nov 2026*

*Remote — UAE-based consultancy*

- Built the consultancy's production site in React 18 and TypeScript: a 12-question diagnostic quiz that turns a visitor's answers into a written fix plan, and a robot in the hero whose eyes follow the pointer.
- Wrote the prerender pipeline that makes the single-page app readable without JavaScript: per-route HTML with its own title, canonical, Open Graph tags and JSON-LD, plus sitemap.xml, robots.txt and llms.txt.
- Built the Node/Express server behind it: input validation, IP rate limiting, 16 KB body caps and security headers.
- Shipped an EN/FR/AR landing page and nine-article blog with RTL support, a custom i18n layer and FAQ structured data, working with two other developers.
- Built a React Native (Expo) data-collection screen for a client survey app, working inside the client's sprint cycle with code reviews and client demos.
- Handled the URL layer for search: canonical tags per page, www-to-non-www redirects and legacy path handling, so cached links keep resolving.
### **Freelance Full Stack Developer**  
*May 2022 – Dec 2025*

*Remote — 20+ clients across e-commerce, services and corporate sectors*

- Delivered 20+ client products end to end as the sole engineer: discovery, database schema, API, authentication, payments and third-party integrations, deployment and post-launch maintenance.
- Built two React Native (Expo) apps from scratch, including a rewards platform where 8+ businesses funded survey and ad campaigns and users redeemed points for cash.
- Integrated booking systems, payment gateways and CRM connectors where off-the-shelf tools did not cover the requirement.
- Improved Core Web Vitals and organic search through asset optimisation, server configuration and on-page SEO: cut Largest Contentful Paint from 4.2 s to 1.8 s, and most client sites ranked for their target keywords within two months.
## Selected Projects

### **Confidential client — UAE company-setup platform** (through Clause & Code)  
*Jul – Oct 2026*

*Client name withheld.*

**Production portal** — a 40-screen front-end prototype from the client's team, taken to a deployed product

- Built the Next.js 15 entry app the prototype needed — email-code signup, session middleware and an activation gate — and the Supabase data layer behind its screens.
- Made the platform multi-tenant at the database level: 13 migrations, 25 tables, row-level security on every one, so no API bug can leak one company's data to another.
- Built the subscription lifecycle: free-year activation, a renewal engine with 30/14/7/1-day reminders, and automatic lock-out when a period ends.
- Closed the gaps a launch would have exposed: TOTP multi-factor authentication enforced in the database, a content security policy, rate limiting and a health endpoint.
- Fixed a race that let two simultaneous requests create the same company twice; a lock row now serialises writes, including direct API and admin writes.
- Shipped it as a Docker image on Railway with 747 passing tests and a pipeline that gates every pull request on typecheck, lint, tests and build.
- Wrote the architecture notes, the decision log and the deploy runbook the client's team works from.

*Stack: Next.js 15, TypeScript, React, Supabase (Postgres, RLS, Auth), Docker, Railway, Vitest, Playwright*

**AI advisory service** — retrieval-augmented answers on UAE licensing, deployed behind authentication

- Built and deployed the RAG service, a Node.js/Express app on a Hostinger VPS: vector search over a UAE licensing knowledge base using Supabase pgvector and Voyage AI embeddings, with Claude generating the answers.

*Stack: Node.js, Express, Supabase (pgvector), Voyage AI, Claude API*

**Public marketing site** — live; the client's main acquisition page

- Built the site and the Express server behind it, working in the client's repository: a scroll-driven product walkthrough with a canvas orb, a waitlist and contact flow, and sign-up storage with notification and receipt emails.
- Hardened it after launch: the sign-up data and the repository are no longer publicly readable, forms are rate-limited, visitor IPs are stored only as salted hashes, and writes are atomic; 79 tests cover the server.

*Stack: Node.js, Express, Nodemailer, HTML5, CSS3, JavaScript*

### **Laha Space** — production teaching platform, seven-stage vetting pipeline  
*2026*

[github.com/navaira-y/laha-space](https://github.com/navaira-y/laha-space) · [lahaspace.com](https://lahaspace.com)

- Built the platform end to end: public listing and booking, teacher applications with document upload, a browser voice-note recorder for community onboarding and a 31-route admin panel that runs the vetting pipeline.
- Wrote the availability engine that generates bookable slots from each teacher's weekly hours, drops cancelled bookings and returns a 409 when a slot is taken mid-checkout.
- Hardened it for production: Postgres-backed sessions, Helmet, three rate limiters, admin-only media routes and four transactional email flows.
- Server-rendered with no client framework, so booking stays fast on mobile; 300+ discovery sessions booked since launch.

*Stack: Node.js, Express, EJS, PostgreSQL, Supabase, Resend*

### **ISHUB Expert League** — sealed-bid platform for a UAE expert network  
*2026*

[github.com/navaira-y/ishub-expert](https://github.com/navaira-y/ishub-expert)

*Internal tool — not publicly deployed*

- Built a sealed-bid workflow where admins create projects, assign vetted experts and collect one bid per expert inside a price band; experts see only their own assignments.
- Implemented JWT authentication with role-scoped middleware, bcrypt hashing, one-bid-per-project upserts and automated emails across 18 endpoints.

*Stack: React, Node.js, Express, PostgreSQL, JWT*

### **ai.clauseandcode.com** — multi-language landing page for a service launch  
*2026*

[github.com/navaira-y/ai-clauseandcode](https://github.com/navaira-y/ai-clauseandcode) · [ai.clauseandcode.com](https://ai.clauseandcode.com)

- Built an EN/FR/AR landing page with a custom i18n layer that switches copy and layout direction at runtime, and 14 FAQ entries published as structured data.
- Shipped with two other developers; the copy was client-approved and locked, so the work was design, layout and performance.

*Stack: Node.js, Express, JavaScript, JSON-LD*

### **Mobile and interactive web** — React Native (Expo) apps and scroll-driven three.js / GSAP sites  
*Freelance*

- Planner and fitness app: daily planning, habit tracking and reminders, tested with 80+ early users, with a Node.js/Express backend syncing data across devices.
- Rewards app: users earn redeemable cash from surveys and ads, funded by 8+ businesses running campaigns; built point-to-cash conversion, payout thresholds and a campaign dashboard.
- Scroll-driven React, three.js and GSAP sites for other clients, including a canvas video that scrubs frame by frame with scroll position.
## Skills

- **Languages:** TypeScript, JavaScript, SQL, HTML5, CSS3
- **Frontend and mobile:** React, Next.js, React Native (Expo), Tailwind CSS, React Query, three.js / React Three Fiber, GSAP
- **Backend:** Node.js, Express, REST APIs, PostgreSQL (schema design, row-level security), Supabase, Zod, JWT and session auth
- **Testing and CI:** Vitest, Playwright, Node test runner, GitHub Actions
- **Infrastructure:** Docker, Railway, Vercel, Linux VPS, Git, Core Web Vitals, prerendering, internationalisation (RTL)
- **Domain:** UAE company setup and licensing, AED pricing, Arabic RTL, structured data for search and AI assistants

## Education

BSc Computer Science, COMSATS University, Islamabad — expected December 2026
