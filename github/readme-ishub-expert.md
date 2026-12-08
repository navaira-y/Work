# ISHUB Expert League ( Bidding Platform )

A full-stack bidding platform built for [iSHub.ae](https://ishub.ae), allowing the admin to manage experts, create projects, and collect sealed bids — all in one place.

---

## What it does

The admin creates a project with a shortlist of vetted experts. Each expert on the shortlist logs in, sees only the projects they were shortlisted for, and submits a single bid within the allowed range. The admin sees everything — all experts, all projects, all bids, from a clean dashboard — and awards the project to one expert.

There are two roles:

**Admin**: logs in with credentials stored in the environment (no database row needed). Can add experts, create projects, shortlist experts for a project, award a project, mark it completed, and view all bids across the platform.

**Expert**: created by the admin only, no self-registration. Gets an email with their login credentials when their account is created. Logs in and sees only their shortlisted projects. Can submit or update one bid per project, as long as the amount falls within the project's allowed range.

A project is open while it collects bids, ongoing once it has been awarded, and completed when the admin closes it. Bids can only be submitted or changed while the project is open.

---

## Tech stack

| Layer | What's used |
|---|---|
| Frontend | React 18, React Router v6, Axios |
| Backend | Node.js, Express |
| Database | PostgreSQL (node-postgres) |
| Auth | JWT — 8 hour expiry |
| Email | Nodemailer (Gmail SMTP) |

Express serves the built React client, so the API and the front end run as one process.

---

## Database schema

The app runs on PostgreSQL. `server/db/schema.sql` is an early MySQL draft that has not been kept in step with the code: it is missing the `skills` table, the `users.skills` column, and the `projects.status` and `projects.assigned_expert_id` columns the controllers use. It will not create a working database as it stands.

---

## Expert categories

Every expert belongs to exactly one category:

- **Financial** — budgets, audits, revenue, investment, cost analysis
- **Technical / Engineering** — software, infrastructure, APIs, engineering
- **Contractual** — contracts, legal, compliance, procurement, agreements

Experts also carry a list of skills, and the admin maintains a list of skills per category.

When creating a project, the category can be auto-suggested based on keywords in the project name and description — but the admin can always override it manually.

---

## Automated emails

Three emails go out automatically:

- **Expert invitation**: sent when the admin adds a new expert, includes their login credentials and a link to the platform
- **Project assignment**: sent to every expert on the shortlist when a project is created, with the project name and category
- **Project won**: sent to the expert the project is awarded to

---

## Security

- Passwords are hashed with bcrypt (12 salt rounds)
- JWTs expire after 8 hours
- All routes except `/api/auth/login` require a valid token
- Admin routes check for `role === 'admin'` at the middleware level
- Experts can only see the projects they were shortlisted for and their own bids

---

## Project structure

```
server/
  controllers/        Business logic
  db/                 DB connection + schema.sql
  middleware/         JWT auth
  routes/             API route definitions
  utils/mailer.js     email utility
  index.js            Entry point
client/
  src/
    api/              Axios API calls
    components/       Navbar, forms for experts, projects and skills
    pages/            Login, AdminDashboard, ExpertDashboard
```

---

Built for **ISHUB Expert League**.
