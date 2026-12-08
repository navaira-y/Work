# Rewrite Notes — what changed, and what is still open

**Updated:** 7 December 2026
**Files:** `resume/Navaira-Resume.{pdf,docx,md}` — one resume, two pages. Your original `Navaira-Resume.docx` is untouched.

> **This file names the client and the repositories.** That is deliberate: it is your evidence record, and you need the branch names to find the work again. The resume names none of it. Keep this repository private.

---

## 0. What changed on 7 December

| Change | Why |
|---|---|
| **One resume, two pages.** The regional pair and the one-page cut are gone. | You asked for one resume, and you said the one-pager felt short. Two pages carry the RAG service, the marketing site, ISHUB, the mobile apps and the full portal story that one page had to drop. |
| **The client's name is off the resume.** | You said it is confidential. The three deliverables are grouped under "Confidential client — UAE company-setup platform", with no links, because every URL would give the name away. |
| Headline is now **Full Stack Engineer** | It is what recruiters search for and what job posts say. The ownership positioning moved into the first words of the summary: "Product-minded full-stack engineer…" |
| **Boasis Portal rewritten** around the production layer | Section 1. The old lines credited you with the front end and rules engine — the team's work. |
| **Marketing site added** | You built it. 79 tests verified. The repository was public for review and is private again. |
| Clause & Code dated **Nov 2024 – Nov 2026** | You first said October on 8 December, then corrected it to November. Your original resume said July. |
| Skills gained **Next.js, Docker, Railway, row-level security** | All four are in the portal repository. |

### Why two pages is the right length for you

One page is the default for remote US/EU roles, and it is what I built first. For your profile it costs too much: it drops the RAG service, the marketing site, ISHUB and the mobile apps, and cuts the portal from seven bullets to four. Those are the items that make you look like someone who has shipped production systems rather than someone who has only built screens.

Two pages is normal in the UAE and accepted anywhere when page one stands on its own. Page one now carries your summary, both roles and the lead project in full. A recruiter who reads only page one has already seen the strongest material.

## 1. Boasis: what the code shows, and who built what

I was wrong on 2 December. I read only the `main` branch, where the portal is a front-end prototype with demo data and a mock login, and I wrote that the repository contains no backend. The backend is on two other branches. Here is the whole picture.

| Branch | Commits | Files | What it is |
|---|---|---|---|
| `main` | 2 (2 Oct, 16 Oct) | 443 | The team's hand-off: React + Vite portal, about 40 screens, rules engine, 406 tests, demo data, mock login. The second commit adds only the two spec PDFs. |
| `arena/32c63c62-boasis-por` | 19 on top of `main` | 577 | The production layer (below). |
| `portal-local-review` | 20 on top of `main` | 577 | The same, plus a lockfile conflict fix on 11 Nov. |

The repository's own decision log (`docs/DECISIONS.md`, 3 October) settles the authorship question: *"Other team's Vite interior imported onto the branch UNTOUCHED … ~40 screens but mock-data only … we implement the Supabase data layer they left unwritten."*

**So, plainly:**

- **You are right** that you built the backend and the functionality. The Next.js entry app, the Supabase data layer, the database, auth, billing, MFA and the deployment are yours.
- **You are wrong** that the team commit is "just the html… basic info". It is 441 files: 179 `.ts` and 95 `.tsx`, a rules engine, and 406 passing tests. It is a front-end prototype, not HTML.

The resume now says exactly that: you took a front-end prototype and made it a product.

## 2. Every number on the resume, and where it comes from

Nothing below is invented. If you are asked, this is the answer.

**Production portal** — checked on `portal-local-review`, 7 December 2026:

| Claim | Source |
|---|---|
| 40-screen front-end prototype | 38 routes in `apps/portal/src/app/router.tsx`; the decision log says "~40 screens" |
| Next.js 15 entry app | `apps/web/package.json`; 9,607 lines in 78 files |
| Email-code signup, session middleware, activation gate | `apps/web/app/(auth)/signup/`, `apps/web/middleware.ts`, `lib/gate.ts`, `lib/access.ts`, `lib/activation.ts` |
| 13 migrations, 25 tables, row-level security on every one | `supabase/migrations/0001` to `0013`; counted `create table` and `alter table … enable row level security` |
| Duplicate licence number impossible | `companies_no_duplicates unique (authority_id, licence_number)` in `0001`; unique index in `0004` |
| Race fixed with a lock row | `0012_company_creation_guard.sql` — `company_creation_locks` serialises inserts, including direct REST and service-role writes |
| 30/14/7/1-day reminders, recorded idempotently | `RENEWAL_THRESHOLDS = [30, 14, 7, 1]` in `apps/web/lib/renewals.ts`; `subscription_reminders` ledger |
| TOTP MFA enforced in the database | `0013_authenticator_mfa.sql` — `mfa_session_allowed()` requires `aal2` once a factor is verified; restrictive policy on 19 tables |
| Content security policy, rate limiting, health endpoint | `lib/csp.ts`, `lib/rate-limit.ts`, `app/api/health/route.ts` |
| 747 passing tests | Ran `npm test`: 71 files, 747 tests, all green |
| Docker image on Railway | `Dockerfile`, `railway.json`, `docs/DEPLOY.md` |
| Architecture notes, decision log, runbook | `docs/ARCHITECTURE.md`, `docs/DECISIONS.md`, `docs/DEPLOY.md` |

**Public marketing site** — checked on `boasis-f`, 7 December 2026:

| Claim | Source |
|---|---|
| 79 tests | Ran `npm test`: 79 pass |
| Waitlist and contact flow, notification and receipt emails | `/api/waitlist`, `/api/contact`, `lib/mail-templates.js` |
| Sign-up data and repository no longer publicly readable | `guard` in `server.js`; the comment records that the old build served `data/*.json` and `.git/` to any `curl` |
| Forms rate-limited | `formGateLimit` in `lib/protect.js`; `test/rate-limit.test.js` |
| Visitor IPs stored only as salted hashes | `/api/first-visit` in `server.js` |
| Atomic writes | temp file plus rename, mode 0600 |
| Scroll-driven walkthrough, canvas orb | `js/site.js`, `js/yara-orb.js` |

**Everything else:**

| Claim | Source |
|---|---|
| 4+ years | May 2022 to present |
| 31-route admin panel | Route handlers in `laha-space/routes/admin.js` |
| Three rate limiters, four email flows | `server.js`, `emails.js` |
| 16 KB body caps | `clauseandcode/server.js` |
| Per-route HTML, sitemap, robots.txt, llms.txt | `clauseandcode/scripts/prerender.mjs` |
| EN/FR/AR with RTL | `ai-clauseandcode/public/lang/` and `js/i18n.js` |
| Two other developers | 3 contributors, 60 commits |
| 14 FAQ entries as structured data | JSON-LD in `ai-clauseandcode/public/index.html` |
| Seven-stage vetting pipeline | Stated on `lahaspace.com` |

**Attested by you, not verifiable from public code.** Fine to keep, but an interviewer cannot check them:

- 20+ client products, 8+ businesses, 80+ early users
- The RAG service's stack (Supabase pgvector, Voyage AI embeddings, Claude API, Node.js/Express, Hostinger VPS). You confirmed it on 7 December. No public repository contains this code.

## 3. Still open — read this one first

**1. Numbers are the real gap.** This is the main reason a resume "does not look like it will work": every bullet says what you built, and almost none says what it changed. I have used only what can be verified, which is why the count is low. The upgrade list is in section 4. Four numbers from you would change the resume more than any wording I can do.

**2. The portal code is not on `main`, and you have decided to leave it that way.** The production layer lives on `arena/32c63c62-boasis-por` and `portal-local-review`; `main` still shows the team's hand-off. The resume does not link the repository, so nothing on the resume depends on this. If an interviewer asks to see the code, screen-share the branch. Two things to know before you do:

- `npm ci` fails on that branch: `package.json` and `package-lock.json` are out of sync (the lock has vitest 4.1.11, the manifest wants 5.1.2, and seven dev dependencies are missing from the lock). `npm install` rewrites the lock; the tests pass afterwards.
- The decision log records that typecheck is red in the merged tree (the portal is React 18, the web app React 19, and the two sets of `@types/react` collide). The tests and the build are unaffected.

**3. The live demo did not answer.** `boasis-por-production.up.railway.app` and `app.boasis.ae` both failed to load on 7 December. If the demo is up, it is the strongest proof you have. If it is down, bring it up or take it out of the docs.

**4. This repository is public.** It holds your phone number, your email, and these notes, which name the client. You made the client's repositories public for this audit and are making them private again. This one is still public — make it private too, or tell me to.

**5. Was the RAG service also Clause & Code work?** The portal is marked as client work through the consultancy and the RAG service is not. Tell me and I will make them consistent.

**6. After 31 December**, change the education line from "expected December 2026" to "2026".

## 4. What would make it stronger — the upgrade list

Each line is a real slot in the resume. Give me a number and I will swap it in. Approximate is fine; say so if it is an estimate.

**Production portal** — early-access signups, companies created, demo sessions run, time from hand-off to first deploy, Lighthouse score, CI run time.

**Marketing site** — waitlist signups, contact-form submissions, monthly visitors, Lighthouse score, load time on mobile.

**Laha Space** — teachers vetted, applications processed, bookings made, time-to-vet before vs after, Lighthouse score, uptime.

**RAG service** — number of source documents in the knowledge base, queries per week, answer accuracy, retrieval latency.

**Clause & Code** — quiz completions, leads, booking conversion, AED booked, organic traffic, LCP before/after.

**ISHUB** — experts onboarded, projects run, bids collected, and what the manual process was before.

**Freelance** — earnings band, repeat or referral share, average delivery time, and one concrete before/after (LCP 4.1s to 1.8s, impressions 0 to 12k). The SEO bullet says "most client sites" — name one site and one keyword instead.

## 5. Skills I removed, and why

| Removed | Reason |
|---|---|
| Python | No evidence in any public repo |
| Firebase | No evidence in any public repo |
| MySQL | `ishub-expert` README says MySQL, the code uses `pg` |
| VS Code | Never list an editor |
| Google Search Console, Netlify | Tool noise |
| cPanel, Hostinger | Signals shared hosting; replaced with "Linux VPS" |

Next.js was previously listed on your word alone. It is now verified: the portal's entry app is Next.js 15.

## 6. What an interviewer will probe

These are not resume problems; they are things to have an answer ready for. For the portal, `docs/DECISIONS.md` is the best preparation document you have — read it before every interview.

- **Portal, tenancy.** "Why row-level security instead of filtering in the API?" Answer: a bug in a route cannot leak another company's data, because the database refuses the read.
- **Portal, activation.** "What stops a user from making themselves active?" Answer: activation is server-side only; the self-insert path on subscriptions was removed in migration 0011.
- **Portal, concurrency.** "Two requests create a company at the same time — what happens?" Answer: the count check alone let both through, so a private lock row with a revision counter now serialises inserts and aborts stale transactions.
- **Portal, MFA.** "What does `aal2` mean, and why enforce it in the database?" Answer: an authenticator-assurance level in the Supabase JWT; the restrictive policy means a session that has not passed the second factor cannot read the 19 tables even if the UI is bypassed.
- **Portal, payments.** "Why is there no payment gateway?" Answer: the provider is abstracted behind an interface; the free year activates without a card; the paid plan is parked until the client's gateway is chosen. Say this before they ask — it is a decision, not a gap.
- **Portal, stack split.** "Why Next.js for the entry app and Vite for the portal?" Answer: the portal was the team's hand-off and was not rewritten; the entry app needed server-side auth, middleware and a gate, which Next.js gives in one deploy.
- **Marketing site, the hole you closed.** "What was wrong, and how did you find it?" Answer: the server served its own directory, so the sign-up list and `.git` were downloadable; a guard now blocks them, and writes are atomic with 0600 permissions so a shared host cannot read a customer list mid-write.
- **Double booking on Laha Space.** The conflict check is a `SELECT` followed by an `INSERT` — not atomic. The fix is a partial unique index on `(teacher_id, slot_date, slot_start_time)` where status is not cancelled, or a transaction with `SELECT … FOR UPDATE`. Say this before they ask.
- **The Clause & Code quiz backend.** `docs/quiz-backend.md` describes it, but `server.js` only validates, rate-limits and logs. The emailed result is not wired. Do not claim it is.
- **ishub-expert's stack.** README and `schema.sql` say MySQL and Mailgun; the code uses Postgres and Nodemailer. Fix the repo before anyone reads it.
- **The 961 activities on the marketing site.** That dataset is not in your repo. Do not attribute it to yourself.
- **ai.clauseandcode.** You have 20 of 60 commits. Say "built with two other developers", which is what the resume says.

## 7. GitHub fixes, in priority order

1. Make this `Work` repository private (section 3, item 4).
2. Rewrite the `clauseandcode` README — it still says only the header and hero are built.
3. Add a profile README with three lines and links to the live products.
4. Pin `laha-space`, `clauseandcode`, `ishub-expert`.
5. Add descriptions and topics to every repo you keep.
6. Archive `art` (88 MB of assets), `ishub-qr-card`, `AI101-ML-Assignment-70177720`, and the empty `c-c-main-website`.
7. Make `ishub-expert`'s README match the code.

## 8. How to use the files

- **Send the PDF.** It is the exact layout, with selectable text that ATS parsers read correctly (verified with pypdf).
- **Use the `.docx` to edit.** Same content in Calibri.
- **Use the `.md` for ATS text boxes** and for pasting into LinkedIn or an application form.
- The PDF is two pages. Page one must keep the summary, both roles and the lead project; if you add a bullet, check that page one has not spilled.

### Rebuilding after an edit

All three files are generated from one source, `resume/build/build_resume.py`. Edit the text there, then:

```bash
python3 -m venv .venv
.venv/bin/pip install python-docx reportlab
.venv/bin/python resume/build/build_resume.py
```

The script prints the page count. `resume/build/fonts/` holds Carlito (SIL Open Font License 1.1), which is metric-compatible with Calibri so the PDF and the Word file lay out identically.
