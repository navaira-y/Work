# Rewrite Notes — what changed, and what is still open

**Updated:** 8 December 2026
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

Everything below was checked against the code, except the two figures marked **estimated** at the end of this section. If you are asked, this is the answer.

**Production portal** — checked on `portal-local-review`, 7 December 2026:

| Claim | Source |
|---|---|
| 40-screen front-end prototype | 38 routes in `apps/portal/src/app/router.tsx`; the decision log says "~40 screens" |
| Next.js 15 entry app | `apps/web/package.json`; 9,607 lines in 78 files |
| Email-code signup, session middleware, activation gate | `apps/web/app/(auth)/signup/`, `apps/web/middleware.ts`, `lib/gate.ts`, `lib/access.ts`, `lib/activation.ts` |
| 25 tables, row-level security on every one | `supabase/migrations/0001` to `0013`; counted `create table` and `alter table … enable row level security`. The migration count is no longer on the resume: one reading of the branches gave 13 and another 14, and the repository is private again, so it could not be re-checked |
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
| Sign-up data and repository no longer publicly readable | `guard` in `server.js`; the comment records that the old build served `data/*.json` and `.git/` to any `curl`. Taken off the resume on 10 December: on paper it reads as a leak you shipped. Keep it for the interview |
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
| Nine-article blog | Nine post folders in `ai-clauseandcode/public/blog/` |
| 12-question diagnostic quiz | `clauseandcode/docs/quiz-backend.md`: "12 or 13 short questions"; the thirteenth is asked only when one stage stands out |
| 18 endpoints | The five route files in `ishub-expert/server/routes/`: 1 + 3 + 5 + 7 + 2 |
| Seven-stage vetting pipeline | Stated on `lahaspace.com` |

**Attested by you, not verifiable from public code.** Fine to keep, but an interviewer cannot check them:

- 20+ client products, 8+ businesses, 80+ early users
- The RAG service's stack (Supabase pgvector, Voyage AI embeddings, Claude API, Node.js/Express, Hostinger VPS). You confirmed it on 7 December. No public repository contains this code.

**Estimated, with your permission (8 December).** These two figures were mine, not measurements. On 10 December you asked to keep the performance figure, made realistic, and to drop the bookings count.

| Figure | Where it is | How to get the real one |
|---|---|---|
| Largest Contentful Paint cut from 4.2 s to under 3 s | Freelance bullet | Still an estimate. Run PageSpeed Insights on a client site before and after, and put those numbers in |
| 300+ discovery sessions booked since launch | Removed from the Laha Space bullet on 10 December | The bookings list in the Laha Space admin panel, if you ever want it back |

If an interviewer asks how you measured one of these, you need an answer you can give honestly.

## 3. Still open — read this one first

**1. Numbers are the real gap.** This is the main reason a resume "does not look like it will work": every bullet says what you built, and almost none says what it changed. I have used only what can be verified, which is why the count is low. The upgrade list is in section 4. Four numbers from you would change the resume more than any wording I can do.

**2. The portal code is not on `main`, and you have decided to leave it that way.** The production layer lives on `arena/32c63c62-boasis-por` and `portal-local-review`; `main` still shows the team's hand-off. The resume does not link the repository, so nothing on the resume depends on this. If an interviewer asks to see the code, screen-share the branch. Two things to know before you do:

- `npm ci` fails on that branch: `package.json` and `package-lock.json` are out of sync (the lock has vitest 4.1.11, the manifest wants 5.1.2, and seven dev dependencies are missing from the lock). `npm install` rewrites the lock; the tests pass afterwards.
- The decision log records that typecheck is red in the merged tree (the portal is React 18, the web app React 19, and the two sets of `@types/react` collide). The tests and the build are unaffected.

**3. The live demo did not answer.** `boasis-por-production.up.railway.app` and `app.boasis.ae` both failed to load on 7 December. If the demo is up, it is the strongest proof you have. If it is down, bring it up or take it out of the docs.

**4. This repository is still public, and I could not change that.** It holds your phone number, your email, and these notes, which name the client. You approved making it private on 8 December. The GitHub connection in this session can push code here but cannot change repository settings, so the visibility did not change. Make it private in the browser: **Settings → General → Danger Zone → Change visibility → Make private**. The client's two repositories (`boasis-por`, `boasis-f`) are private again as of 10 December. This one is not: the notes name the client in 21 lines and are readable without signing in, and the resume links to the GitHub profile that holds it.

**5. Was the RAG service also Clause & Code work?** The portal is marked as client work through the consultancy and the RAG service is not. Tell me and I will make them consistent.

**6. Education line.** You said on 10 December that you graduate at the start of January 2027, so it now reads "expected January 2027". After you graduate, change it to the year the degree is conferred.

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
- **ishub-expert's schema.** The README fix is written (`github/readme-ishub-expert.md`) and says PostgreSQL and Nodemailer, which is what the code uses. `server/db/schema.sql` is still a MySQL draft and is missing the `skills` table, `users.skills`, `projects.status` and `projects.assigned_expert_id`. It will not create a working database. I did not rewrite it because I cannot check a new schema against the live database.
- **The Clause & Code site bullet on the resume (fixed 8 December).** The resume said the site has "a booking flow and a three.js character". In the code the booking buttons open a Google Calendar page, and the hero robot is drawn in SVG; the three.js robot is on the `/simple` page. You approved the correction, and the bullet now reads: "Built the consultancy's production site in React 18 and TypeScript: a 12-question diagnostic quiz that turns a visitor's answers into a written fix plan, and a robot in the hero whose eyes follow the pointer."
- **The 961 activities on the marketing site.** That dataset is not in your repo. Do not attribute it to yourself.
- **ai.clauseandcode.** You have 20 of 60 commits. Say "built with two other developers", which is what the resume says.

## 7. GitHub fixes, in priority order

Everything in this list is written and checked against the code. It is waiting on one thing: the GitHub connection used from this session can push code to this repository only, and cannot change repository settings, the profile, or any other repository. Reconnect GitHub in Arena with access to all repositories, then the list can be applied in one pass. See section 9.

1. Make this `Work` repository private — you have to do this one in the browser.
2. Create `navaira-y/navaira-y` with the profile README (`github/readme-profile.md`).
3. Set the bio and location.
4. Replace the READMEs: `clauseandcode`, `ai-clauseandcode`, `treo-studios`, `ishub-expert`, and add one to `art` on `main`.
5. Set the description, homepage and topics on the nine public repositories (the values are in `github/apply.json`).
6. Pin six repositories in the browser: `laha-space`, `clauseandcode`, `treo-studios`, `art`, `ishub-expert`, `smash`.
7. Make the client's two repositories private — you said you are doing this.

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

---

## 9. GitHub overhaul — 8 December

**What was checked.** Every public repository was read, cloned and compared with its README and its live site. Every link in the profile table answered when fetched. No repository has topics, none is pinned, and there is no profile README.

**What was written** (in `github/`):

| File | Goes to |
|---|---|
| `readme-profile.md` | new repository `navaira-y/navaira-y` |
| `readme-clauseandcode.md` | `clauseandcode` — replaces a README that said only the header and hero were built |
| `readme-ai-clauseandcode.md` | `ai-clauseandcode` — replaces a README with a stale "TODO before deploy" list |
| `readme-treo-studios.md` | `treo-studios` — the README was one line |
| `readme-ishub-expert.md` | `ishub-expert` — corrects MySQL to PostgreSQL and Mailgun to Nodemailer, and the bid flow |
| `readme-art.md` | `art`, `main` branch — the default branch had no README |
| `apply.json` | descriptions, homepages, topics, bio and location |

**What is blocked.** The GitHub connection can push code to this repository and nowhere else. Three pushes were refused with "Permission denied", and every settings change (repository description, topics, visibility, profile bio) was refused with "Resource not accessible by integration".

**Things found that you should decide on:**

- `clauseandcode/DEPLOY.md` is a private push note with a misspelt repository URL; `booking-payments.md` is a plan for the client's pricing. Neither belongs in a public repository. I left both alone.
- The `art` site is published from the branch `arena/01a05962-art`, and the README on that branch names an older branch. The default branch holds only the media.
- Your LinkedIn profile exists at `linkedin.com/in/navaira-y`, but LinkedIn marks it a thin profile: no headline or summary was visible.
- The profile website field is empty and I left it empty: there is no personal site, and pointing it at a client's or a former employer's site would misrepresent you.

**8 December, later.** The GitHub connection was checked again and still cannot write anywhere except this repository. `github/DO-IT-YOURSELF.md` lists every change as copy-and-paste text, in the order to do it, for the case where the connection is not widened.

**Bio, 8 December.** You rejected the skills-list bio. The new one names apps, platforms and solutions, says React Native is included, says "Open to UAE or remote roles", and says nothing about where you live. The location field on the profile is left empty for the same reason; the resume still says Wah Cantt, Pakistan.

**Resume header, 8 December.** You never said you wanted UAE relocation; I had added "or UAE relocation" to the header and you asked for it to go. It is gone. Saying that you worked with a UAE client, remotely, is fine and stays in the experience and project lines. Three other lines were corrected in the same pass: the note "Client name withheld." was removed because the title already says "Confidential client"; "gates every pull request on typecheck" became "runs typecheck, lint, tests and build on every pull request", because the decision log records that typecheck is red in the merged tree; and "no API bug can leak one company's data" became "tenant isolation is enforced by the database, not by application code", because the first is an absolute claim. "Full Stack" is now hyphenated to match the rest of the document.

**Resume, 10 December.** You asked for a recruiter's assessment before locking the resume, then told me to do what a recruiter would recommend. Findings and changes:

- **Structure.** The client platform moved from Selected Projects into Experience under Clause & Code: it was paid work through the consultancy, and it is the strongest thing on the page. The `ai.clauseandcode.com` project entry was deleted because it repeated a bullet from that role. "Mobile and interactive web" was folded into the Freelance role. Selected Projects now holds only the two projects a reader can check: Laha Space and ISHUB Expert League.
- **Repetition removed.** "20+ client products" was on the page three times and is now twice, in the summary and the Freelance bullet. The rewards app, the EN/FR/AR landing page, "custom i18n layer", "two other developers" and "canonical" each appeared twice and now appear once.
- **The RAG service** is now named in the summary and has an AI row in Skills. It was one bullet at the top of page two.
- **Wording.** "Built" opened 11 of 31 bullets; it now opens 7 of 26. Every bullet was one sentence; three are now two. Em dashes went from 15 to 8, all of them in headings. "…not by application code" is gone.
- **Numbers.** "300+ discovery sessions" is removed. The Largest Contentful Paint figure now reads "from 4.2 s to under 3 s" at your request; it stays an estimate until you measure it. The migration count is removed for the reason in section 2.
- **Marketing-site bullet.** It no longer says the sign-up data "is no longer publicly readable". The exposure was real (section 2), which makes it a good interview story and a bad resume line.
- **Education** now reads "expected January 2027".
- **Links.** `clauseandcode.com` and `ai.clauseandcode.com` are linked under Clause & Code, so the first role can be checked. The resume has eight clickable links.
- **Attribution.** Only the portal is marked as Clause & Code work, with its dates, because that is the only part you confirmed. Your original resume listed the RAG service as a project of its own, not under Clause & Code, and the marketing site was not on it at all, so the entry itself now carries no attribution and says only "2026". If the advisory service and the marketing site were also through the consultancy, say so and I will add it.
- **The hero robot.** You asked whether it is too toy-like for a resume. I kept it, as a short closing sentence after the quiz, not as a headline. It is true, a recruiter can check it by opening the link, and it is the one line on the page that could not have been generated. If you would rather not have it, it is one sentence to delete.

**Voice and accuracy, 10 December.** You asked that the resume not sound AI-generated, that every line reflect what you actually did, and that the header stop naming a time zone. It did not fully meet that, so it was changed.

- **Header.** Now "Wah Cantt, Pakistan | Open to remote | Available for full-time".
- **ai.clauseandcode.com.** The bullet claimed the EN/FR/AR landing page, the nine-article blog, the custom i18n layer and the 14 FAQ entries. The repository has 60 commits by three people and you have 20. Your commits are the French page, hreflang, JSON-LD, htaccess, llms.txt, the language selector, Bing verification and an SEO pass. The blog, the Arabic version, the FAQ schema and most of the SEO work were committed by the account that signs as "clauseandcode" (Sumaiya's), and the French copy is Choumous Mannoubi's. The bullet now says only what your commits show: "Added the French page, hreflang tags, JSON-LD and llms.txt to ai.clauseandcode.com, one of three contributors to the site."
- **Who typed the code.** On clauseandcode.com the prerender pipeline, the server hardening and the quiz were committed by "Arena Agent", the assistant in the Arena sessions where you built the site, with your commits alongside. "Wrote the prerender pipeline" was therefore not literally true. Three "Wrote" lines changed: "Made the single-page app readable without JavaScript: a prerender pipeline that…", "The availability engine generates…", "Documented the system for the client's team: …". The resume does not say how you use AI tools; that is your call.
- **Test count.** "with 747 passing tests" implied the suite was yours. The hand-off prototype had 406 tests and your layer took it to 747. The bullet now says so.
- **RAG line.** "deployed behind authentication" is removed: it was not in your confirmation of 7 December, which covered the stack only. The line now reads "Built it as a Node.js/Express app on a Hostinger VPS…". It rests on your word; no public code shows it.
- **Voice.** No em dashes remain (there were eight). "end to end" is gone. "Hardened" is used once. The 26 bullets open with 16 different words.
- **Checked this pass and found true.** The quiz is finished on the front end: `src/content/quiz.ts` holds the questions, scoring and plan wording, and `docs/quiz-backend.md` says the plan is shown on the page; the backend that emails it is not built, and the resume does not claim it. The hero robot's eyes track the pointer (`HeroRobot.tsx`, `usePointer`). Laha Space: 128 commits, all yours; public listing, slots and booking, teacher applications with photo and document upload, voice notes on the join page, 31 admin routes.

**Summary, skills and figures, 10 December.**

- **Largest Contentful Paint.** You set the figure at 2 s, so the line reads "from 4.2 s to 2 s". It is your figure, not a PageSpeed measurement.
- **Domain row removed.** It held "UAE company setup and licensing, multi-tenant SaaS". Neither helps a Canadian reader, and the multi-tenant work is already shown under the portal. Skills now has six rows.
- **Summary rewritten** so that it does not change per application and does not lead with the UAE: role and years, ownership, the most recent result in words that travel, and how you work. The last two sentences are yours: you use AI coding tools for code structure and front end, do the database and security work yourself, and review every change before it ships.
- **Migration count.** Explained to you; still off the resume until you count the files in `supabase/migrations` on the production branch.

**Final check, 10 December.** You asked whether the resume is ready to send. It was read line by line against the code that can still be read.

- **Found true.** Contact details match your original resume. The quiz has 12 questions (`src/content/quiz.ts`: business type, team size, belief, nine areas). The server caps bodies at 16 KB and sets five security headers. React 18 and TypeScript are the site's versions. The French page commit is yours (23 July). ai.clauseandcode.com has three contributors (sumaiyamsh 31, you 20, choumous 9). RTL is yours: `public/js/i18n.js` switches `dir` for Arabic, added in your commit `fcb463b`. Laha Space: 31 admin routes, three rate limiters, four email flows, 409 when a slot is taken. ISHUB: 18 endpoints, one-bid-per-project upsert, price band, admin-only middleware.
- **Removed from Skills: React Query and Zod.** Both appear only in the other team's hand-off prototype (the portal repository's `main` branch). No commit of yours that I can read uses them. Put them back if you used them in the Next.js entry app or the Supabase layer.
- **Migration count.** You think 14. The review branch showed 14 and the old resume said 13, so it stays off until the folder is counted on the production branch.
- **Domain row.** Stays off. One resume serves remote roles in any country, and the UAE work is already in four experience lines.

**Freelance start date, 10 December.** You corrected the freelance start to April 2023; the original resume said May 2022. The entry now reads "Apr 2023 – Dec 2025" and the summary says "3.5+ years", because April 2023 to November 2026 is 3 years and 8 months. The profile README draft was changed to "3.5+ years" as well, so it will not contradict the resume.

**Client count lowered, 10 December.** You asked to bring the figure down from 20+ to 15+. Both lines now say "15+ client products". Your original resume said "applications for 20+ clients"; the earlier note above ("20+ client products, attested by you") records the figure the resume no longer uses. With April 2023 as the freelance start, 15+ works out to one build every ten weeks, which a reader can believe; 20+ was one every seven. The word "products" is unchanged; "projects" is still my suggestion.

**Freelance bullet without a number, 10 December.** At your suggestion the bullet now reads "Worked as the only engineer for most clients, from scoping the work with the client through database, API, payments, deployment and the fixes that come after launch." The count (15+) now appears once, in the summary.

**Summary wording and degree name, 10 December.** The summary now says "Shipped 15+ client projects"; the freelance bullet keeps "most clients". The education line first read "Bachelor of Computer Science (BCS)" at your request; you then confirmed that was a mistake, and it now reads "Bachelor of Science in Computer Science (BSCS), COMSATS University, Islamabad, expected January 2027", the name on the university's page and on your original resume. The university's page for the Wah campus calls the degree "Bachelor of Science in Computer Science, BS(CS)" (https://cuiwah.edu.pk/departments/CS/programs/BSCS), and your original resume used that name. The bracket is yours to confirm against your transcript.

