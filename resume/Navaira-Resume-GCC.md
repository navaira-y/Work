# NAVAIRA Y

**Full-Stack Product Engineer | TypeScript · React · Node.js · PostgreSQL**

Wah Cantt, Pakistan | Available for full-time | Open to UAE relocation

+92 333 3128513 | navaira.builds@gmail.com | github.com/navaira-y | linkedin.com/in/navaira-y

## Summary

Full-stack product engineer with 4+ years taking web and mobile products from empty repository to production, including two years building systems for UAE clients. Shipped 20+ client products end to end, then built internal tools, booking flows and admin systems for UAE teams at a UAE consultancy. Most recently built the portal and AI advisory service for a UAE company-setup startup: a six-package TypeScript monorepo whose rules engine covers 49 licensing authorities, with 406 automated tests and CI gates on every pull request.

## Experience

### **Clause & Code** — Full Stack Developer (Contract)  
*Nov 2024 – Present*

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

### **Boasis Portal** — setup and management portal, UAE company-setup startup (Clause & Code client)  
*Sep – Nov 2026*

[github.com/navaira-y/boasis-por](https://github.com/navaira-y/boasis-por) · [boasis.ae](https://boasis.ae)

- Architected a six-package npm workspace (portal, server, schema, rules, content, assistant) so regulatory logic, content and UI change independently: 42,000 lines of strictly typed TypeScript across 40 screens.
- Built a rules engine and content pipeline covering 49 UAE licensing authorities (DMCC, DIFC, ADGM, RAKEZ, JAFZA and others): each authority is one typed shape (licence fees and validity, premises and visa quota, people and passport rules, playbooks) parsed through the shared schema at load, so adding an authority is a content change and a malformed file throws instead of rendering.
- Added 406 tests (392 unit, 14 end-to-end across six Playwright specs) and a CI pipeline that runs typecheck, lint, test and build on every pull request.
- Implemented the assistant seam so an AI layer reads the same typed facts the screens render.
- Built it as an installable PWA with relative asset paths and hash routing, so the same build can be served from any path or wrapped as a phone app without a rewrite rule.
- Every screen works in light and dark at phone and desktop widths and uses logical CSS properties throughout, so Arabic RTL costs nothing later.

*Stack: TypeScript, React, Vite, React Query, Zod, NestJS, Vitest, Playwright, GitHub Actions*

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
- Modelled the vetting pipeline as staged applicant records with per-stage notes and protected document storage, so the team can see where every applicant is and why.
- Wrote the availability engine that generates bookable slots from each teacher's weekly hours, drops cancelled bookings and returns a 409 when a slot is taken mid-checkout.
- Hardened it for production: Postgres-backed sessions, Helmet, three rate limiters, admin-only media routes and four transactional email flows.
- Kept the public pages server-rendered with no client framework, so listing and booking stay fast on mobile connections without a SPA bundle.

*Stack: Node.js, Express, EJS, PostgreSQL, Supabase, Resend*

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
- **Backend:** Node.js, Express, REST APIs, PostgreSQL, Supabase, Zod, JWT and session auth
- **Mobile:** React Native (Expo)
- **Testing and CI:** Vitest, Playwright, Node test runner, GitHub Actions
- **Infrastructure:** Vercel, Linux VPS, Git, Core Web Vitals, prerendering, internationalisation (RTL)
- **Domain:** UAE company setup and licensing, AED pricing, Arabic RTL, structured data for search and AI assistants

## Education

BSc Computer Science, COMSATS University, Islamabad — expected December 2026
