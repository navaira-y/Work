# Positioning & Resume Audit — Navaira Y

> **Update, 7 December 2026.** The Boasis evidence in this audit was read from the `main` branch only. The production work is on `arena/32c63c62-boasis-por` and `portal-local-review`; the resume lines that credited Navaira with the front end and rules engine have been corrected. See `02-rewrite-notes.md`, section 1.

> **Update, 8 December 2026.** Two corrections to this audit. (1) `art` is not an asset dump: it is the source media for a live scroll-driven gallery site for the artist Dana Habayeb, published at `navaira-y.github.io/art/` from the `arena/01a05962-art` branch. `ishub-qr-card` is a live QR business card. Do not archive either. (2) `AI101-ML-Assignment` and `c-c-main-website` no longer exist. See `02-rewrite-notes.md`, section 9, for the GitHub work.

**Date:** 2 December 2026
**Evidence base:** `Navaira-Resume.docx` (2 pages, 765 words), all 18 public repos on `github.com/navaira-y`, and the live sites `lahaspace.com`, `ishub.ae`, `boasis.ae`.

---

## 0. Verdict

**It needs a rewrite, not a polish.**

The raw material is better than the resume. The resume is a task list written from the inside ("I built X with Y"); a recruiter reads it as a mid-level developer who has used a lot of tools. Meanwhile the strongest thing you have — the Boasis portal monorepo — is not on the resume at all, and three claims on the resume are contradicted by your own public repos.

The single biggest risk is not weak wording. It is **credibility drift**: a technical interviewer who opens your GitHub for five minutes will find mismatches between what the resume says and what the code shows. Fix those first; they cost you more than any phrasing.

The structure, on the other hand, is clean: single column, no tables, no text boxes, real bullet lists, live links. It will parse in any ATS. You do not have an ATS problem. You have a *positioning and evidence* problem.

---

## 1. What the evidence actually says

| Repo | What it really is | Size / history | Tests & CI | Verdict |
|---|---|---|---|---|
| **boasis-por** | npm-workspaces monorepo (6 packages) for a UAE company-setup portal. Zod schema package, a rules engine (`cards.ts`, `requirements.ts`, `onboarding.ts`), content-as-data with sourced authority files (DMCC, DIFC, ADGM, RAKEZ, Dubai Mainland, SRIP), React Query + PWA frontend, NestJS server scaffold, an "assistant" seam | 437 code files, 179 `.ts` + 95 `.tsx`, ~2.6 MB incl. content JSON. 2 commits (Sep–Nov 2026) | Vitest unit tests, Playwright e2e, ESLint + Prettier, CI runs typecheck → lint → test → build | **Your strongest engineering artefact. Not on the resume.** |
| **laha-space** | Live production platform: 7-stage teacher vetting pipeline, custom slot/availability engine, booking flow, admin panel, voice-note recording, Resend email, Postgres-backed sessions, Helmet, three rate limiters, protected uploads | 29 code files, ~234 KB, 100+ commits (May–Jun 2026) | None | **Best "real users, real ops" proof.** |
| **clauseandcode** | Company site: React 18 + TS + Vite + Tailwind, three.js robot (r3f/drei), quiz lead funnel, booking popup, SEO config, SSG prerender script, Express server | 90 code files, ~1.3 MB code (plus 11.6 MB `.glb`), 2 commits (history force-pushed), active Nov 2026 | oxlint, one CI workflow | Strong product/frontend work. **README says "only header and hero are built" — stale and self-sabotaging.** |
| **boasis-f** | Marketing site + hardened Node backend: validation, rate limiting, bot traps, mail templates, readiness endpoint | 7 test files (~60 KB), 6 commits | Node test suite, no CI | Good hygiene evidence. Undersold. |
| **ishub-expert** | Sealed-bid internal tool: role-scoped access, JWT, bcrypt, email invites, admin dashboard | 37 files, ~154 KB, **1 commit** | None | Real but small. **Not real-time** (no sockets, no polling). README says MySQL/Mailgun; `package.json` uses `pg`/nodemailer. |
| **ai-clauseandcode** | Static Express landing page with a custom i18n layer (EN/FR/AR + RTL) and JSON-LD | 60 commits by **3 people** (you: 20) | None | **Not a booking platform.** Booking buttons point at `/book-call/`; README still has TODOs to wire them. |
| valery-residences, smash, treo-studios, coffee-website, yard-new, burger-site | Scroll-driven animation sites (GSAP, Lenis, three.js, canvas video scrubbing) | Varies | None | Good craft, wrong story for a systems/product positioning. Keep one. |
| art, ishub-qr-card, AI101-ML-Assignment, c-c-main-website | Asset dump (88 MB), a 7 KB QR card, a coursework notebook, an empty repo | — | — | Noise. Archive or delete. |

**Live-site check:** `lahaspace.com` is live and matches the README. `boasis.ae` is live and further along than your resume says — it ships "Mira", a setup flow, a Manage product, and claims all 961 SPARK activities mapped. `ishub.ae` is a **WordPress marketing site**, not the internal platform you link it as.

**Profile:** 469 contributions in the last year. No profile README, no pinned repos, no descriptions on most repos.

---

## 2. Task 1 — Title and positioning

### Recommended title

> **Full-Stack Product Engineer**
> TypeScript · React · Node.js · PostgreSQL

Use exactly this on the resume header, LinkedIn headline, and GitHub. One title everywhere.

### Why this and not the others

- **"Full Stack Developer"** (current) is the highest-volume keyword but the lowest-signal title. It puts you in a pile of ten thousand identical resumes. Keep the keywords in the skills section; change the title.
- **"Systems Architect"** is not defensible. There is no distributed system, no scale evidence, no architectural leadership in the public record. It invites staff-level questioning you cannot pass.
- **"Lead Product Engineer"** implies you led people. Nothing in the repos or resume shows mentoring, hiring, or owning a technical roadmap with a team. "Lead" at 4.5 years reads as inflation.
- **"Product Engineer"** is the word that fits your actual record: you take a product from blank repo to production *including the parts engineers usually hand off* — schema, auth, payments, deployment, SEO. That is what 20+ solo client builds and the Boasis portal prove.

### Level

Target **mid-level to early senior** (US startup L4/L5; "Software Engineer II/III"). Use "Senior" only for seed-stage startups, agencies, and product studios, where breadth and autonomy matter more than scale experience. Do not apply to staff/principal roles yet.

### The wedge

Most candidates at four years have built *features inside one product*. You have built *whole products*, repeatedly, for other people, and you are now building the portal and assistant for a live UAE startup. That is **ownership** — the hardest thing for a startup to hire. Lead with ownership and shipping. Do not lead with architecture or scale; you cannot evidence them.

Secondary wedge, if the RAG/assistant work is real: **AI-native builder**. The `CLAUDE.md` in `boasis-por` (role worktrees, PR gates, "no `any`", "never invent a rule — cite a source") is a genuinely unusual artefact for a 4-year engineer. In 2026 that reads as someone who has figured out how to ship with agents without losing rigor.

### Target lanes (pick one primary)

1. **Full-Stack Product Engineer** — remote-first startups, seed to Series B, and product studios. *Primary.*
2. **Founding / Product Engineer, AI startups** — same resume, Boasis and Mira moved to the top.
3. **Frontend / Design Engineer** — only for creative agencies. Your GSAP/three.js work is genuinely good, but this lane caps your leverage and pits you against specialists.

### Draft header and summary (placeholders in `[]`)

```
NAVAIRA Y
Full-Stack Product Engineer — TypeScript · React · Node.js · PostgreSQL
Wah Cantt, Pakistan · Open to remote (UTC+5) or UAE relocation
+92 333 3128513 · navaira.builds@gmail.com · github.com/navaira-y · linkedin.com/in/navaira-y

Full-stack product engineer with 4.5 years taking web and mobile products from empty repo to
production. Shipped 20+ client products end to end — schema, API, auth, payments, deployment,
SEO — then built internal systems for client teams at a UAE consultancy. Currently building the
portal and AI assistant for a UAE company-setup startup: a TypeScript monorepo whose rules engine
maps 961 licensed activities across [N] authorities, with Vitest and Playwright coverage and CI
gates on every pull request.
```

---

## 3. Task 2 — Resume audit

### 3.1 What already works — do not lose this

- Single column, no tables or text boxes, real list paragraphs. Parses cleanly.
- A consistent `Stack:` line per project. Good for keyword matching and skimming.
- Live links on most entries.
- Restrained language. There is no "rockstar", "synergy", "passionate", or "results-driven" anywhere. You are closer to credible than most.

### 3.2 Credibility mismatches — fix these first

| # | Resume says | Evidence says | Fix |
|---|---|---|---|
| 1 | "ai.clauseandcode.com — a multi-language booking platform … booking flow … end to end" | Static landing page with i18n (EN/FR/AR, RTL) and JSON-LD. Booking links go to `/book-call/`. 3 contributors; you have 20 of 60 commits | "Multi-language (EN/FR/AR + RTL) landing page with a custom i18n layer and structured data, shipped with a 3-person team." Move the booking story to the main Clause & Code site, where `BookingPopup` and the Ziina payment plan actually exist |
| 2 | "ISHUB — Live: ishub.ae" | `ishub.ae` is WordPress marketing. The tool is not there | Link the real app, or write "internal tool — demo on request" |
| 3 | "Real-time bidding platform" (your brief) | `ishub-expert` is sealed bids, one per project. No sockets, no polling, 1 commit, ~150 KB, no tests | "Sealed-bid procurement workflow with role-scoped access." Never say real-time |
| 4 | "Boasis Brain — RAG (pgvector, Voyage AI, Claude API), deploying soon … built the frontend" | `boasis.ae` is live with Mira; `boasis-por` has the rules engine, assistant seam, tests and CI. No RAG code is public. "Built the frontend" describes maybe 30% of what is in that repo | Lead with the portal as the project. Describe the assistant precisely: what is live, what is in progress, where the code is |
| 5 | "Laha Space — Live: lahaspace.com/admin" | Login wall | Link `lahaspace.com`; offer the admin as a demo |
| 6 | (repo) `clauseandcode` README: "Only the header and hero section are built" | Quiz funnel, 3D robot, booking popup, prerender pipeline | Rewrite the README. It is the first thing a recruiter reads |
| 7 | (repo) `ishub-expert` README: MySQL + Mailgun | `package.json`: `pg` + `nodemailer`; `schema.sql` is MySQL | Make the story consistent before an interviewer asks |

### 3.3 Structure, in priority order

1. **No current role.** Clause & Code ends Jul 2026 and freelance ends Dec 2025, so as of today the resume shows a four-month gap and nothing current — while your GitHub shows Boasis and Clause & Code work through late November. Add the current engagement.
2. **Summary is a stack list plus hosting panels.** "Vercel, Hostinger, cPanel" tells a top-tier recruiter you deploy to shared hosting. Replace with positioning and proof (draft above).
3. **Experience bullets are job descriptions.** "Build internal web applications for clients using React, Node.js, and Express, including database schema design, REST API development, and deployment" describes the role, not what you achieved. Every bullet needs X–Y–Z.
4. **Skills list is not defensible.** Python and Firebase appear with no evidence in any repo. MySQL conflicts with the code. "VS Code" should never be listed. Missing and provable: strict TypeScript, Zod, React Query, Vitest, Playwright, NestJS, three.js, Supabase, pgvector (if real).
5. **Seven projects, uneven weight, no repo links.** Two mobile apps have no link at all, so they are unverifiable. A portfolio-driven candidate must make verification one click.
6. **Education is stale.** "Expected 2026" is wrong in December 2026.
7. **No location or work-authorization line.** For cross-border roles this is the first thing a recruiter looks for.
8. **Length.** Two pages is acceptable at 4.5 years, but only if the second page is dense with outcomes. Right now it is not.

### 3.4 Language: what to delete, what to replace it with

| Cut | Why | Replace with |
|---|---|---|
| "end to end" (6+ uses) | Noise once it is repeated | Name the actual scope: "schema, auth, payments, deploy" |
| "production-ready", "custom", "streamline", "proper" | Unverifiable adjectives | A number or a decision |
| "Build internal web applications for clients" | Duty, not accomplishment | "Shipped [N] internal tools for [N] client teams, owning schema through deployment" |
| "Improved page speed and Core Web Vitals" | No baseline, no result | "Cut LCP from [X]s to [Y]s on [N] client sites by [specific change]" |
| "most client sites ranking on Google within 1 to 2 months" | "Most" is unfalsifiable and invites doubt | "Took [N] client sites to page 1 for [keyword class] in [time]; [tool] impressions [before → after]" |
| "where off-the-shelf tools didn't cover the requirement" | Throat-clearing | The specific integration and what it unlocked |
| "20+ clients" alone | Counts activity, not value | Add outcome: revenue, repeat rate, referral share, or delivery time |

### 3.5 Project selection

**Keep and lead with (in this order):**

1. **Boasis Portal** (`boasis-por`, live `boasis.ae`) — monorepo, rules engine, sourced content, tests, CI. The only project that shows engineering maturity.
2. **Laha Space** (`laha-space`, live) — real users, real pipeline, real security and ops. Your production proof.
3. **Clause & Code** (`clauseandcode`, live) — product surface: quiz funnel, booking, 3D, SSG, performance.

**Keep as one supporting line:** ISHUB sealed-bid tool (`ishub-expert`) — "internal tool, demo on request", framed as role-scoped access and workflow, not real-time.

**Cut or compress to a single "Additional work" line:** Valery Residences / SMASH (keep one as a craft sample), the two mobile apps unless you can link a repo or demo, ai.clauseandcode (fold its i18n/RTL work into the Clause & Code entry).

That takes you from seven uneven entries to three strong ones plus a line — and every one of the three has a repo and a live URL.

### 3.6 Metrics I need from you before the rewrite

The rewrite is blocked on numbers. For each, give me a rough figure — approximate is fine, and say so if it is an estimate.

- **Laha Space:** teachers vetted, applications processed, bookings made, time-to-vet before vs after, page-load or Lighthouse scores, uptime, any revenue.
- **Boasis:** authorities covered, activities mapped (961 for SPARK is public), test count, CI run time, bundle size, early-access signups, your actual role and whether it is paid.
- **Clause & Code:** quiz completions, leads, booking conversion, AED booked, organic traffic, LCP/CLS, the size of the team you worked in.
- **ISHUB:** experts onboarded, projects run, bids collected, and what the manual process was before.
- **Freelance:** total revenue or earnings band, repeat/referral share, average delivery time, and any before/after performance or SEO numbers you can stand behind.
- **Mobile apps:** are there repos, store links, or demos? "80+ early users" and "8+ businesses" are the only figures and neither is verifiable.

If a number does not exist, we will use a proxy you can defend (scope, complexity, time saved, error rate) rather than invent one. Never invent metrics — a fabricated number is a failed interview, not a stronger resume.

---

## 4. GitHub as a portfolio — fix this week

Your resume will send people to your GitHub. Today it works against you.

1. **Add a profile README** (`navaira-y/navaira-y`) — three lines: what you build, your stack, links to the three live products.
2. **Pin four repos:** `boasis-por`, `laha-space`, `clauseandcode`, `ishub-expert`.
3. **Rewrite the `clauseandcode` README** — it currently tells recruiters the project is half-built.
4. **Add one-line descriptions and topics** to every repo you keep.
5. **Archive the noise:** `art` (88 MB of assets), `ishub-qr-card`, `AI101-ML-Assignment-70177720`, and the empty `c-c-main-website`.
6. **Fix `ishub-expert`'s stack story** (MySQL vs Postgres, Mailgun vs Nodemailer).
7. **Consider making the `Work` repo private.** It is public and contains your phone number and email.

---

## 5. Plan

1. You answer the four blocking questions (market, current status, metrics, claim verification).
2. I rewrite the resume: new title and summary, X–Y–Z bullets, three-project selection, defensible skills, current role, education fix.
3. I produce a one-page variant and a two-page variant, plus an ATS plain-text check.
4. I fix the GitHub profile and READMEs with you.
5. Then: LinkedIn headline and About, and a target-company list for the lane you choose.
