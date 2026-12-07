# NAVAIRA Y

**Full-Stack Product Engineer | TypeScript · React · Next.js · Node.js · PostgreSQL**

Wah Cantt, Pakistan | Open to remote (UTC+5) or UAE relocation | Available for full-time

+92 333 3128513 | navaira.builds@gmail.com | github.com/navaira-y | linkedin.com/in/navaira-y

## Summary

Full-stack product engineer with 4+ years taking web and mobile products from empty repository to production. Shipped 20+ client products end to end. Most recently took a UAE company-setup portal from front-end prototype to deployed product: Next.js entry app, Supabase data layer, row-level security, subscriptions and MFA.

## Experience

### **Clause & Code** — Full Stack Developer (Contract)  
*Nov 2024 – Jul 2026*

- Built the consultancy's production site in React 18 and TypeScript: a diagnostic quiz that turns a visitor's answers into a written fix plan, a booking flow and a three.js character.
- Wrote the prerender pipeline that makes the single-page app readable without JavaScript: per-route HTML with its own title, canonical, Open Graph tags and JSON-LD, plus sitemap.xml, robots.txt and llms.txt.
- Built the Node/Express server behind it: input validation, IP rate limiting, 16 KB body caps and security headers.
- Shipped an EN/FR/AR landing page with RTL support and a custom i18n layer, working with two other developers.
### **Freelance Full Stack Developer**  
*May 2022 – Dec 2025*

- Delivered 20+ client products end to end as the sole engineer: discovery, database schema, API, authentication, payments and third-party integrations, deployment and post-launch maintenance.
- Built two React Native (Expo) apps from scratch, including a rewards platform where 8+ businesses funded survey and ad campaigns and users redeemed points for cash.
- Improved Core Web Vitals and organic search through asset optimisation, server configuration and on-page SEO; most client sites were ranking for target keywords within 1–2 months of launch.
## Selected Projects

### **Boasis Portal** — production platform for a UAE company-setup portal (Clause & Code client)  
*Sep – Nov 2026*

[github.com/navaira-y/boasis-por](https://github.com/navaira-y/boasis-por) · [boasis.ae](https://boasis.ae)

- Took a 40-screen front-end prototype from the client's team and made it a product: built the Next.js 15 entry app (email-code signup, session middleware, activation gate) and the Supabase data layer the prototype was missing.
- Designed the database in 13 migrations — 25 tables with row-level security on all of them, so a bug in an API route cannot leak one company's data to another.
- Built the subscription lifecycle: free-year activation, 30/14/7/1-day renewal reminders recorded idempotently, and expiry that locks the portal until the account pays.
- Added TOTP multi-factor authentication enforced in the database, a content security policy, rate limiting and a health endpoint; 747 tests pass and the app ships as a Docker image on Railway.

*Stack: Next.js 15, TypeScript, React, Supabase (Postgres, RLS, Auth), Docker, Railway, Vitest, Playwright*

### **Laha Space** — production teaching platform, seven-stage vetting pipeline  
*2026*

[github.com/navaira-y/laha-space](https://github.com/navaira-y/laha-space) · [lahaspace.com](https://lahaspace.com)

- Built the platform end to end: public listing and booking, teacher applications with document upload, a browser voice-note recorder for community onboarding and a 31-route admin panel that runs the vetting pipeline.
- Wrote the availability engine that generates bookable slots from each teacher's weekly hours, drops cancelled bookings and returns a 409 when a slot is taken mid-checkout.
- Hardened it for production: Postgres-backed sessions, Helmet, three rate limiters, admin-only media routes and four transactional email flows.

*Stack: Node.js, Express, EJS, PostgreSQL, Supabase, Resend*

Also: Boasis Brain, a retrieval-augmented advisory service  ·  ISHUB Expert League, a sealed-bid platform (github.com/navaira-y/ishub-expert)  ·  three.js and GSAP sites

## Skills

- **Languages:** TypeScript, JavaScript, SQL, HTML5, CSS3
- **Frontend and mobile:** React, Next.js, React Native (Expo), Tailwind CSS, React Query, three.js / React Three Fiber, GSAP
- **Backend:** Node.js, Express, REST APIs, PostgreSQL (schema design, row-level security), Supabase, Zod, JWT and session auth
- **Testing and CI:** Vitest, Playwright, Node test runner, GitHub Actions
- **Infrastructure:** Docker, Railway, Vercel, Linux VPS, Git, Core Web Vitals, prerendering, internationalisation (RTL)

## Education

BSc Computer Science, COMSATS University, Islamabad — expected December 2026
