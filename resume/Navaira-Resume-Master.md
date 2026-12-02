# NAVAIRA Y

**Full-Stack Product Engineer | TypeScript · React · Node.js · PostgreSQL**

Wah Cantt, Pakistan | Open to remote (UTC+5) | Available for full-time

+92 333 3128513 | navaira.builds@gmail.com | github.com/navaira-y | linkedin.com/in/navaira-y

## Summary

Full-stack product engineer with 4+ years taking web and mobile products from empty repository to production. Shipped 20+ client products end to end, then built internal systems for UAE client teams. Most recently built the portal and AI advisory service for a UAE company-setup startup: a six-package TypeScript monorepo with a rules engine for 49 licensing authorities, 406 tests and CI on every PR.

## Experience

### **Clause & Code** — Full Stack Developer (Contract)  
*Nov 2024 – Present*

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

### **Boasis Portal** — setup and management portal, UAE company-setup startup (Clause & Code client)  
*Sep – Nov 2026*

[github.com/navaira-y/boasis-por](https://github.com/navaira-y/boasis-por) · [boasis.ae](https://boasis.ae)

- Architected a six-package npm workspace (portal, server, schema, rules, content, assistant) so regulatory logic, content and UI change independently: 42,000 lines of strictly typed TypeScript across 40 screens.
- Built a rules engine and content pipeline covering 49 UAE licensing authorities (DMCC, DIFC, ADGM, RAKEZ, JAFZA and others), where every fee, deadline and requirement is a sourced data file rather than application code.
- Added 406 tests (392 unit, 14 end-to-end) and a CI pipeline that gates every pull request on typecheck, lint, test and build; implemented the assistant seam so an AI layer reads the same typed facts the screens render.
- Built and deployed Boasis Brain, the retrieval-augmented generation service: vector search over a UAE licensing knowledge base using pgvector and Voyage AI embeddings, with Claude generating the answers.

*Stack: TypeScript, React, Vite, React Query, Zod, NestJS, Vitest, Playwright, GitHub Actions*

### **Laha Space** — production teaching platform, seven-stage vetting pipeline  
*2026*

[github.com/navaira-y/laha-space](https://github.com/navaira-y/laha-space) · [lahaspace.com](https://lahaspace.com)

- Built the platform end to end: public listing and booking, teacher applications with document upload, a browser voice-note recorder for community onboarding and a 31-route admin panel that runs the vetting pipeline.
- Wrote the availability engine that generates bookable slots from each teacher's weekly hours, drops cancelled bookings and returns a 409 when a slot is taken mid-checkout.
- Hardened it for production: Postgres-backed sessions, Helmet, three rate limiters, admin-only media routes and four transactional email flows.

*Stack: Node.js, Express, EJS, PostgreSQL, Supabase, Resend*

Also: ISHUB Expert League, a sealed-bid platform (github.com/navaira-y/ishub-expert)  ·  three.js and GSAP sites

## Skills

- **Languages:** TypeScript, JavaScript, SQL, HTML5, CSS3
- **Frontend and mobile:** React, Next.js, React Native (Expo), Tailwind CSS, React Query, three.js / React Three Fiber, GSAP
- **Backend:** Node.js, Express, REST APIs, PostgreSQL, Supabase, Zod, JWT and session auth
- **Testing and CI:** Vitest, Playwright, Node test runner, GitHub Actions
- **Infrastructure:** Vercel, Linux VPS, Git, Core Web Vitals, prerendering, internationalisation (RTL)

## Education

BSc Computer Science, COMSATS University, Islamabad — expected December 2026
