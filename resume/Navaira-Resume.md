# NAVAIRA Y

**Full-Stack Engineer | TypeScript · React · Next.js · Node.js · PostgreSQL**

Wah Cantt, Pakistan | Open to remote (UTC+5) | Available for full-time

+92 333 3128513 | navaira.builds@gmail.com | github.com/navaira-y | linkedin.com/in/navaira-y

## Summary

Full-stack engineer with 4+ years taking web and mobile products from empty repository to production, usually as the only engineer. Shipped 20+ client products end to end. Most recently took a UAE company-setup platform from a 40-screen prototype to a deployed, multi-tenant product in four months, and shipped a retrieval-augmented advisory service alongside it.

## Experience

### **Clause & Code** — Full-Stack Developer (Contract)  
*Nov 2024 – Nov 2026*

*Remote — UAE-based consultancy*

[clauseandcode.com](https://clauseandcode.com) · [ai.clauseandcode.com](https://ai.clauseandcode.com)

- Built the consultancy’s production site in React 18 and TypeScript. Its 12-question diagnostic quiz turns a visitor’s answers into a written fix plan, and the robot in the hero follows the pointer with its eyes.
- Wrote the prerender pipeline that makes the single-page app readable without JavaScript: per-route HTML with its own title, canonical, Open Graph tags and JSON-LD, plus sitemap.xml, robots.txt and llms.txt.
- Hardened the Node/Express server behind it: input validation, IP rate limiting, 16 KB body caps and security headers.
- Shipped the EN/FR/AR landing page and nine-article blog at ai.clauseandcode.com, with RTL support, a custom i18n layer and 14 FAQ entries published as structured data, working with two other developers.
- Joined a client’s sprint cycle to build a React Native (Expo) data-collection screen for their survey app, with code reviews and client demos.
### **Confidential client** — UAE company-setup platform (through Clause & Code)  
*Jul – Oct 2026*

**Production portal** — a 40-screen front-end prototype from the client’s team, taken to a deployed product

- Built the Next.js 15 entry app the prototype needed (email-code signup, session middleware, an activation gate) and the Supabase data layer behind its screens.
- Made the platform multi-tenant at the database level: 25 tables with row-level security on every one, so the database enforces tenant isolation.
- Implemented the subscription lifecycle: free-year activation, a renewal engine with 30/14/7/1-day reminders, and automatic lock-out when a period ends.
- Closed the security gaps before launch: TOTP multi-factor authentication enforced in the database, a content security policy, rate limiting and a health endpoint.
- Fixed a race that let two simultaneous requests create the same company twice; a lock row now serialises writes, including direct API and admin writes.
- Shipped it as a Docker image on Railway with 747 passing tests and a pipeline that runs typecheck, lint, tests and build on every pull request.
- Wrote the architecture notes, the decision log and the deploy runbook the client’s team works from.

*Stack: Next.js 15, TypeScript, React, Supabase (Postgres, RLS, Auth), Docker, Railway, Vitest, Playwright*

**AI advisory service** — retrieval-augmented answers on UAE licensing, deployed behind authentication

- Deployed it as a Node.js/Express app on a Hostinger VPS: vector search over a UAE licensing knowledge base using Supabase pgvector and Voyage AI embeddings, with Claude generating the answers.

*Stack: Node.js, Express, Supabase (pgvector), Voyage AI, Claude API*

**Public marketing site** — the client’s main acquisition page

- Built the site and its Express server in the client’s repository: a scroll-driven product walkthrough with a canvas orb, a waitlist and contact flow, and sign-up storage with notification and receipt emails. Hardened it after launch: rate-limited forms, visitor IPs stored only as salted hashes, atomic writes and 79 tests covering the server.

*Stack: Node.js, Express, Nodemailer, HTML5, CSS3, JavaScript*

### **Freelance Full-Stack Developer**  
*May 2022 – Dec 2025*

*Remote, for e-commerce, services and corporate clients*

- Delivered 20+ client products end to end as the sole engineer: discovery, database schema, API, authentication, payments and third-party integrations, deployment and post-launch maintenance.
- Built two React Native (Expo) apps from scratch, including a rewards platform where 8+ businesses funded survey and ad campaigns and users redeemed points for cash.
- The second was a planner and fitness app with a Node.js/Express backend that syncs data across devices; 80+ early users tested it.
- Integrated booking systems, payment gateways and CRM connectors where off-the-shelf tools did not cover the requirement.
- Improved Core Web Vitals and organic search through asset optimisation, server configuration and on-page SEO: cut Largest Contentful Paint from 4.2 s to under 3 s, and moved client sites up the rankings for their target keywords.
- Built scroll-driven React, three.js and GSAP sites for other clients, including a canvas video that scrubs frame by frame with scroll position.
## Selected Projects

### **Laha Space** — production teaching platform, seven-stage vetting pipeline  
*2026*

[github.com/navaira-y/laha-space](https://github.com/navaira-y/laha-space) · [lahaspace.com](https://lahaspace.com)

- Built the platform end to end: public listing and booking, teacher applications with document upload, a browser voice-note recorder for community onboarding and a 31-route admin panel that runs the vetting pipeline.
- Wrote the availability engine that generates bookable slots from each teacher’s weekly hours, drops cancelled bookings and returns a 409 when a slot is taken mid-checkout.
- Hardened it for production: Postgres-backed sessions, Helmet, three rate limiters, admin-only media routes and four transactional email flows.
- Server-rendered with no client framework, so booking stays fast on mobile.

*Stack: Node.js, Express, EJS, PostgreSQL, Supabase, Resend*

### **ISHUB Expert League** — sealed-bid platform for a UAE expert network  
*2026*

[github.com/navaira-y/ishub-expert](https://github.com/navaira-y/ishub-expert)

*Internal tool, not publicly deployed*

- Built a sealed-bid workflow where admins create projects, assign vetted experts and collect one bid per expert inside a price band; experts see only their own assignments.
- Implemented JWT authentication with role-scoped middleware, bcrypt hashing, one-bid-per-project upserts and automated emails across 18 endpoints.

*Stack: React, Node.js, Express, PostgreSQL, JWT*

## Skills

- **Languages:** TypeScript, JavaScript, SQL, HTML5, CSS3
- **Frontend and mobile:** React, Next.js, React Native (Expo), Tailwind CSS, React Query, three.js / React Three Fiber, GSAP
- **Backend:** Node.js, Express, REST APIs, PostgreSQL (schema design, row-level security), Supabase, Zod, JWT and session auth
- **AI:** RAG with pgvector, Voyage AI embeddings, Claude API, llms.txt and JSON-LD for AI search
- **Testing and CI:** Vitest, Playwright, Node test runner, GitHub Actions
- **Infrastructure:** Docker, Railway, Vercel, Linux VPS, Git, Core Web Vitals, prerendering, internationalisation (RTL)
- **Domain:** UAE company setup and licensing, multi-tenant SaaS

## Education

BSc Computer Science, COMSATS University, Islamabad, expected January 2027
