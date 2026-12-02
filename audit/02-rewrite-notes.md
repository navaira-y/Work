# Rewrite Notes — what changed, and what is still open

**Date:** 2 December 2026
**Files:** `resume/Navaira-Resume-Master.{pdf,docx,md}` (1 page, remote US/EU) and `resume/Navaira-Resume-GCC.{pdf,docx,md}` (2 pages, UAE/GCC). Your original `Navaira-Resume.docx` is untouched.

---

## 1. What changed

| Change | Why |
|---|---|
| Title is now **Full-Stack Product Engineer** everywhere | "Full Stack Developer" is the lowest-signal title; "Product Engineer" matches what your record proves |
| Summary rewritten around ownership and proof | It was a stack list plus hosting panels (cPanel, Hostinger) |
| Boasis Portal added as the lead project | It is your strongest engineering artefact and was missing entirely |
| "Boasis Brain — RAG, deploying soon" rewritten as a deployed service | It is live at `brain.boasis.ae` behind authentication. No link on the resume, because a locked URL reads as a dead link |
| Boasis Portal marked **(Clause & Code client)**, dated **Sep – Nov 2026** | It is client work through the consultancy, and you said the code is complete |
| ISHUB note changed to **"not publicly deployed"** | It is not live anywhere; `ishub.ae` is the client's marketing site |
| Education now reads **expected December 2026** | You graduate on the 31st. After that, change it to just "2026" |
| "ai.clauseandcode.com — booking platform" corrected | It is a landing page with i18n, built with two other developers |
| "Real-time bidding" removed | `ishub-expert` is a sealed-bid workflow with no real-time layer |
| Timeline fixed | Clause & Code is "Contract, Nov 2024 – Present", plus an explicit "Available for full-time" line |
| Seven projects cut to three plus a line (master) | Every remaining project has a repo and a live URL |
| Skills pruned to what the code supports | See section 4 |
| Every bullet rewritten as scope + decision + effect | The old bullets were job descriptions |

The master is one page at 9.5 pt. The GCC variant is two pages and carries the extra detail a UAE employer will ask about: the authority data model, the PWA and RTL decisions, Boasis Brain as its own entry, the ISHUB and i18n projects, and the mobile apps.

## 2. Every number on the resume, and where it comes from

Nothing below is invented. If you are asked, this is the answer.

| Claim | Source |
|---|---|
| 4+ years | May 2022 to present |
| Six-package monorepo | `boasis-por/package.json` workspaces |
| 42,000 lines of strictly typed TypeScript | 42,551 lines across 272 `.ts`/`.tsx` files in `apps/` and `packages/` |
| 40 screens | 26 top-level + 14 onboarding screen files |
| 49 licensing authorities | 49 JSON files in `content/authorities/` (DMCC, DIFC, ADGM, RAKEZ, JAFZA and others) |
| 406 tests (392 unit, 14 end-to-end) | Counted across 49 test files and 6 Playwright specs |
| CI gates every pull request | `.github/workflows/ci.yml`: typecheck, lint, test, build |
| 31-route admin panel | Route handlers in `laha-space/routes/admin.js` |
| Three rate limiters, four email flows | `server.js`, `emails.js` |
| 16 KB body caps | `clauseandcode/server.js` |
| Per-route HTML, sitemap, robots.txt, llms.txt | `clauseandcode/scripts/prerender.mjs` |
| EN/FR/AR with RTL | `ai-clauseandcode/public/lang/` and `js/i18n.js` |
| Two other developers | 3 contributors, 60 commits |
| 14 FAQ entries as structured data | JSON-LD in `ai-clauseandcode/public/index.html` |
| Seven-stage vetting pipeline | Stated on `lahaspace.com` |

**Attested by you, not verifiable from public code.** These are fine to keep, but know that an interviewer cannot check them:

- 20+ client products, 8+ businesses, 80+ early users
- Boasis Brain's stack: Supabase pgvector, Voyage AI embeddings, Claude API, Node.js/Express, Hostinger VPS. No public repo contains this code. Be ready to explain chunking, retrieval, and how you evaluate answer quality.

## 3. What would make it stronger — the upgrade list

Each line below is a real slot in the resume. Give me a number and I will swap it in. Approximate is fine; say so if it is an estimate.

**Laha Space** — teachers vetted, applications processed, bookings made, time-to-vet before vs after, Lighthouse score, uptime.

**Boasis Portal** — early-access signups, demo bookings, CI run time, bundle size, Lighthouse score.

**Boasis Brain** — number of source documents in the knowledge base, queries per week, answer accuracy, retrieval latency.

**Clause & Code** — quiz completions, leads, booking conversion, AED booked, organic traffic, LCP before/after.

**ISHUB** — experts onboarded, projects run, bids collected, and what the manual process was before.

**Freelance** — earnings band, repeat or referral share, average delivery time, and one concrete before/after (LCP 4.1s to 1.8s, impressions 0 to 12k). The current SEO bullet says "most client sites" — name one site and one keyword instead.

## 4. Skills I removed, and why

| Removed | Reason |
|---|---|
| Python | No evidence in any public repo |
| Firebase | No evidence in any public repo |
| MySQL | `ishub-expert` README says MySQL, the code uses `pg` |
| VS Code | Never list an editor |
| Google Search Console, Netlify | Tool noise |
| cPanel, Hostinger | Signals shared hosting; replaced with "Linux VPS" |

**Next.js is still listed on your word alone** — no public repo uses it. Keep it only if you can talk through a project you built with it. Same test applies to anything else you add.

## 5. Still open — read this one first

**1. Who built the Boasis Portal?** The first commit on `boasis-por` is titled *"the work from the team"*, and the second is "Add files via upload". The resume now says you **architected** the monorepo, **built** the rules engine and **added** 406 tests. If you were the engineer who built it, those lines are correct and you should keep them. If other people built parts of it, tell me which parts are yours and I will reword to match — for example "built the portal frontend and the rules engine" or "co-built". This is the strongest claim on the resume, so it is the one an interviewer will test hardest. Do not leave it ambiguous.

**2. Was Boasis Brain also Clause & Code work?** I marked the Portal as a Clause & Code client and left Brain unmarked. Tell me and I will make them consistent.

**3. After 31 December**, change the education line from "expected December 2026" to "2026".

**4. Optional:** if you are willing to demo Boasis Brain, change its note from "not publicly accessible" to "walkthrough on request". That is a stronger line, but only if you mean it.

## 6. What an interviewer will probe

These are not resume problems; they are things to have an answer ready for.

- **Double booking on Laha Space.** The booking conflict check is a `SELECT` followed by an `INSERT` — not atomic. Two requests can both pass. The fix is a unique index on `(teacher_id, slot_date, slot_start_time)` where status is not cancelled, or a transaction with `SELECT ... FOR UPDATE`. Say this before they ask.
- **The Clause & Code quiz backend.** `docs/quiz-backend.md` describes it, but `server.js` only validates, rate-limits and logs. The emailed quiz result is not wired. Do not claim it is.
- **ishub-expert's stack.** README and `schema.sql` say MySQL and Mailgun; the code uses Postgres and Nodemailer. Fix the repo before anyone reads it.
- **The 961 activities on boasis.ae.** That dataset is not in your repo. Do not attribute it to yourself.
- **ai.clauseandcode.** You have 20 of 60 commits. Say "built with two other developers", which is what the resume now says.
- **Boasis Brain.** Expect "why pgvector over a managed vector store", "how do you stop it inventing a licence requirement", and "what is your evaluation set". The answer to the second one should reference the sourced-authority discipline in the portal.

## 7. GitHub fixes, in priority order

1. Rewrite the `clauseandcode` README — it still says only the header and hero are built.
2. Add a profile README with three lines and links to the three live products.
3. Pin `boasis-por`, `laha-space`, `clauseandcode`, `ishub-expert`.
4. Add descriptions and topics to every repo you keep.
5. Archive `art` (88 MB of assets), `ishub-qr-card`, `AI101-ML-Assignment-70177720`, and the empty `c-c-main-website`.
6. Make `ishub-expert`'s README match the code.
7. Consider making this `Work` repo private — it is public and contains your phone number and email.

## 8. How to use the files

- **Send the PDF.** It is the exact layout, with selectable text that ATS parsers read correctly (verified).
- **Use the `.docx` to edit.** Same content in Calibri. Keep bullets under about 175 characters so the master stays on one page.
- **Use the `.md` for ATS text boxes** and for pasting into LinkedIn or an application form.
- **Master** for remote US/EU roles. **GCC** for UAE roles and for applications where a recruiter wants detail.

### Rebuilding after an edit

All six files are generated from one source, `resume/build/build_resume.py`. Edit the text there, then:

```bash
python3 -m venv .venv
.venv/bin/pip install python-docx reportlab
.venv/bin/python resume/build/build_resume.py
```

The script prints the page count for each PDF. The master must stay at 1 page. `resume/build/fonts/` holds Carlito (SIL Open Font License 1.1), which is metric-compatible with Calibri so the PDF and the Word file lay out identically.
