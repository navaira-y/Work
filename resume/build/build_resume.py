#!/usr/bin/env python3
"""Build Navaira's resume variants (DOCX + Markdown + PDF) from one content source.

Usage:
    python3 -m venv .venv && .venv/bin/pip install python-docx reportlab
    .venv/bin/python resume/build/build_resume.py

Fonts: resume/build/fonts/ holds Carlito (SIL OFL 1.1), which is metric-compatible
with Calibri, so the PDF and the Word file lay out identically.
"""

import os

from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_TAB_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.opc.constants import RELATIONSHIP_TYPE

from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)
FONTS = os.path.join(HERE, "fonts")

INK = RGBColor(0x1A, 0x1A, 0x1A)
ACCENT = RGBColor(0x1F, 0x3B, 0x57)
MUTED = RGBColor(0x55, 0x55, 0x55)
FONT = "Calibri"

PDF_INK = HexColor("#1A1A1A")
PDF_ACCENT = HexColor("#1F3B57")
PDF_MUTED = HexColor("#555555")
PDF_LINK = HexColor("#1F4E79")
PDF_RULE = HexColor("#BFC7CF")

LH = 1.22                 # line-height factor, matches Word single spacing
BULLET_INDENT = 0.17 * 72

# --------------------------------------------------------------------------
# content
# --------------------------------------------------------------------------

CONTACT = [
    ("+92 333 3128513", None),
    ("navaira.builds@gmail.com", "mailto:navaira.builds@gmail.com"),
    ("github.com/navaira-y", "https://github.com/navaira-y"),
    ("linkedin.com/in/navaira-y", "https://www.linkedin.com/in/navaira-y"),
]

BOASIS_LINKS = [
    ("github.com/navaira-y/boasis-por", "https://github.com/navaira-y/boasis-por"),
    ("boasis.ae", "https://boasis.ae"),
]
LAHA_LINKS = [
    ("github.com/navaira-y/laha-space", "https://github.com/navaira-y/laha-space"),
    ("lahaspace.com", "https://lahaspace.com"),
]
ISHUB_LINKS = [
    ("github.com/navaira-y/ishub-expert", "https://github.com/navaira-y/ishub-expert"),
]
AI_LINKS = [
    ("github.com/navaira-y/ai-clauseandcode", "https://github.com/navaira-y/ai-clauseandcode"),
    ("ai.clauseandcode.com", "https://ai.clauseandcode.com"),
]

SKILLS_MASTER = [
    ("Languages", "TypeScript, JavaScript, SQL, HTML5, CSS3"),
    ("Frontend and mobile", "React, Next.js, React Native (Expo), Tailwind CSS, React Query, three.js / React Three Fiber, GSAP"),
    ("Backend", "Node.js, Express, REST APIs, PostgreSQL, Supabase, Zod, JWT and session auth"),
    ("Testing and CI", "Vitest, Playwright, Node test runner, GitHub Actions"),
    ("Infrastructure", "Vercel, Linux VPS, Git, Core Web Vitals, prerendering, internationalisation (RTL)"),
]

SKILLS_GCC = [
    ("Languages", "TypeScript, JavaScript, SQL, HTML5, CSS3"),
    ("Frontend", "React, Next.js, Tailwind CSS, React Query, three.js / React Three Fiber, GSAP"),
    ("Backend", "Node.js, Express, REST APIs, PostgreSQL, Supabase, Zod, JWT and session auth"),
    ("Mobile", "React Native (Expo)"),
    ("Testing and CI", "Vitest, Playwright, Node test runner, GitHub Actions"),
    ("Infrastructure", "Vercel, Linux VPS, Git, Core Web Vitals, prerendering, internationalisation (RTL)"),
    ("Domain", "UAE company setup and licensing, AED pricing, Arabic RTL, structured data for search and AI assistants"),
]

EDUCATION = "BSc Computer Science, COMSATS University, Islamabad — expected December 2026"

MASTER = {
    "filename": "Navaira-Resume-Master",
    "page": "letter",
    "margins": (0.35, 0.35, 0.5, 0.5),
    "body_pt": 9.5,
    "title": "Full-Stack Product Engineer  |  TypeScript · React · Node.js · PostgreSQL",
    "meta": "Wah Cantt, Pakistan  |  Open to remote (UTC+5)  |  Available for full-time",
    "summary": (
        "Full-stack product engineer with 4+ years taking web and mobile products from empty repository to "
        "production. Shipped 20+ client products end to end, then built internal systems for UAE client teams. "
        "Most recently built the portal and AI advisory service for a UAE company-setup startup: a six-package "
        "TypeScript monorepo with a rules engine for 49 licensing authorities, 406 tests and CI on every PR."
    ),
    "blocks": [
        {"t": "section", "text": "Experience"},
        {"t": "entry", "bold": "Clause & Code", "rest": " — Full Stack Developer (Contract)",
         "right": "Nov 2024 – Present"},
        {"t": "bullet", "text": "Built the consultancy's production site in React 18 and TypeScript: a diagnostic quiz that turns a visitor's answers into a written fix plan, a booking flow and a three.js character."},
        {"t": "bullet", "text": "Wrote the prerender pipeline that makes the single-page app readable without JavaScript: per-route HTML with its own title, canonical, Open Graph tags and JSON-LD, plus sitemap.xml, robots.txt and llms.txt."},
        {"t": "bullet", "text": "Built the Node/Express server behind it: input validation, IP rate limiting, 16 KB body caps and security headers."},
        {"t": "bullet", "text": "Shipped an EN/FR/AR landing page with RTL support and a custom i18n layer, working with two other developers."},

        {"t": "entry", "bold": "Freelance Full Stack Developer", "rest": "",
         "right": "May 2022 – Dec 2025"},
        {"t": "bullet", "text": "Delivered 20+ client products end to end as the sole engineer: discovery, database schema, API, authentication, payments and third-party integrations, deployment and post-launch maintenance."},
        {"t": "bullet", "text": "Built two React Native (Expo) apps from scratch, including a rewards platform where 8+ businesses funded survey and ad campaigns and users redeemed points for cash."},
        {"t": "bullet", "text": "Improved Core Web Vitals and organic search through asset optimisation, server configuration and on-page SEO; most client sites were ranking for target keywords within 1–2 months of launch."},

        {"t": "section", "text": "Selected Projects"},
        {"t": "entry", "bold": "Boasis Portal", "rest": " — setup and management portal, UAE company-setup startup (Clause & Code client)",
         "right": "Sep – Nov 2026"},
        {"t": "links", "items": BOASIS_LINKS},
        {"t": "bullet", "text": "Architected a six-package npm workspace (portal, server, schema, rules, content, assistant) so regulatory logic, content and UI change independently: 42,000 lines of strictly typed TypeScript across 40 screens."},
        {"t": "bullet", "text": "Built a rules engine and content pipeline covering 49 UAE licensing authorities (DMCC, DIFC, ADGM, RAKEZ, JAFZA and others), where every fee, deadline and requirement is a sourced data file rather than application code."},
        {"t": "bullet", "text": "Added 406 tests (392 unit, 14 end-to-end) and a CI pipeline that gates every pull request on typecheck, lint, test and build; implemented the assistant seam so an AI layer reads the same typed facts the screens render."},
        {"t": "bullet", "text": "Built and deployed Boasis Brain, the retrieval-augmented generation service: vector search over a UAE licensing knowledge base using pgvector and Voyage AI embeddings, with Claude generating the answers."},
        {"t": "stack", "text": "Stack: TypeScript, React, Vite, React Query, Zod, NestJS, Vitest, Playwright, GitHub Actions"},

        {"t": "entry", "bold": "Laha Space", "rest": " — production teaching platform, seven-stage vetting pipeline",
         "right": "2026"},
        {"t": "links", "items": LAHA_LINKS},
        {"t": "bullet", "text": "Built the platform end to end: public listing and booking, teacher applications with document upload, a browser voice-note recorder for community onboarding and a 31-route admin panel that runs the vetting pipeline."},
        {"t": "bullet", "text": "Wrote the availability engine that generates bookable slots from each teacher's weekly hours, drops cancelled bookings and returns a 409 when a slot is taken mid-checkout."},
        {"t": "bullet", "text": "Hardened it for production: Postgres-backed sessions, Helmet, three rate limiters, admin-only media routes and four transactional email flows."},
        {"t": "stack", "text": "Stack: Node.js, Express, EJS, PostgreSQL, Supabase, Resend"},

        {"t": "para", "text": "Also: ISHUB Expert League, a sealed-bid platform (github.com/navaira-y/ishub-expert)  ·  three.js and GSAP sites"},

        {"t": "section", "text": "Skills"},
        {"t": "skills", "rows": SKILLS_MASTER},

        {"t": "section", "text": "Education"},
        {"t": "para", "text": EDUCATION},
    ],
}

GCC = {
    "filename": "Navaira-Resume-GCC",
    "page": "a4",
    "margins": (0.55, 0.55, 0.6, 0.6),
    "body_pt": 10,
    "title": "Full-Stack Product Engineer  |  TypeScript · React · Node.js · PostgreSQL",
    "meta": "Wah Cantt, Pakistan  |  Available for full-time  |  Open to UAE relocation",
    "summary": (
        "Full-stack product engineer with 4+ years taking web and mobile products from empty repository to "
        "production, including two years building systems for UAE clients. Shipped 20+ client products end to "
        "end, then built internal tools, booking flows and admin systems for UAE teams at a UAE consultancy. "
        "Most recently built the portal and AI advisory service for a UAE company-setup startup: a six-package "
        "TypeScript monorepo whose rules engine covers 49 licensing authorities, with 406 automated tests and "
        "CI gates on every pull request."
    ),
    "blocks": [
        {"t": "section", "text": "Experience"},
        {"t": "entry", "bold": "Clause & Code", "rest": " — Full Stack Developer (Contract)",
         "right": "Nov 2024 – Present", "sub": "Remote — UAE-based consultancy"},
        {"t": "bullet", "text": "Built the consultancy's production site in React 18 and TypeScript: a diagnostic quiz that turns a visitor's answers into a written fix plan, a booking flow and a three.js character."},
        {"t": "bullet", "text": "Wrote the prerender pipeline that makes the single-page app readable without JavaScript: per-route HTML with its own title, canonical, Open Graph tags and JSON-LD, plus sitemap.xml, robots.txt and llms.txt."},
        {"t": "bullet", "text": "Built the Node/Express server behind it: input validation, IP rate limiting, 16 KB body caps and security headers."},
        {"t": "bullet", "text": "Shipped an EN/FR/AR landing page with RTL support, a custom i18n layer and FAQ structured data, working with two other developers."},
        {"t": "bullet", "text": "Built a React Native (Expo) data-collection screen for a client survey app, working inside the client's sprint cycle with code reviews and client demos."},
        {"t": "bullet", "text": "Handled the URL layer for search: canonical tags per page, www-to-non-www redirects and legacy path handling, so cached links keep resolving."},

        {"t": "entry", "bold": "Freelance Full Stack Developer", "rest": "",
         "right": "May 2022 – Dec 2025", "sub": "Remote — 20+ clients across e-commerce, services and corporate sectors"},
        {"t": "bullet", "text": "Delivered 20+ client products end to end as the sole engineer: discovery, database schema, API, authentication, payments and third-party integrations, deployment and post-launch maintenance."},
        {"t": "bullet", "text": "Built two React Native (Expo) apps from scratch, including a rewards platform where 8+ businesses funded survey and ad campaigns and users redeemed points for cash."},
        {"t": "bullet", "text": "Integrated booking systems, payment gateways and CRM connectors where off-the-shelf tools did not cover the requirement."},
        {"t": "bullet", "text": "Improved Core Web Vitals and organic search through asset optimisation, server configuration and on-page SEO; most client sites were ranking for target keywords within 1–2 months of launch."},

        {"t": "section", "text": "Selected Projects"},
        {"t": "entry", "bold": "Boasis Portal", "rest": " — setup and management portal, UAE company-setup startup (Clause & Code client)",
         "right": "Sep – Nov 2026"},
        {"t": "links", "items": BOASIS_LINKS},
        {"t": "bullet", "text": "Architected a six-package npm workspace (portal, server, schema, rules, content, assistant) so regulatory logic, content and UI change independently: 42,000 lines of strictly typed TypeScript across 40 screens."},
        {"t": "bullet", "text": "Built a rules engine and content pipeline covering 49 UAE licensing authorities (DMCC, DIFC, ADGM, RAKEZ, JAFZA and others): each authority is one typed shape (licence fees and validity, premises and visa quota, people and passport rules, playbooks) parsed through the shared schema at load, so adding an authority is a content change and a malformed file throws instead of rendering."},
        {"t": "bullet", "text": "Added 406 tests (392 unit, 14 end-to-end across six Playwright specs) and a CI pipeline that runs typecheck, lint, test and build on every pull request."},
        {"t": "bullet", "text": "Implemented the assistant seam so an AI layer reads the same typed facts the screens render."},
        {"t": "bullet", "text": "Built it as an installable PWA with relative asset paths and hash routing, so the same build can be served from any path or wrapped as a phone app without a rewrite rule."},
        {"t": "bullet", "text": "Every screen works in light and dark at phone and desktop widths and uses logical CSS properties throughout, so Arabic RTL costs nothing later."},
        {"t": "stack", "text": "Stack: TypeScript, React, Vite, React Query, Zod, NestJS, Vitest, Playwright, GitHub Actions"},

        {"t": "entry", "bold": "Boasis Brain", "rest": " — retrieval-augmented advisory service for UAE licensing",
         "right": "2026"},
        {"t": "note", "text": "Deployed behind authentication — not publicly accessible"},
        {"t": "bullet", "text": "Built and deployed the RAG service: vector search over a UAE licensing knowledge base using Supabase pgvector and Voyage AI embeddings, with Claude generating the answers."},
        {"t": "bullet", "text": "Runs as a Node.js/Express service on a Hostinger VPS, behind authentication."},
        {"t": "stack", "text": "Stack: Node.js, Express, Supabase (pgvector), Voyage AI, Claude API"},

        {"t": "entry", "bold": "Laha Space", "rest": " — production teaching platform, seven-stage vetting pipeline",
         "right": "2026"},
        {"t": "links", "items": LAHA_LINKS},
        {"t": "bullet", "text": "Built the platform end to end: public listing and booking, teacher applications with document upload, a browser voice-note recorder for community onboarding and a 31-route admin panel that runs the vetting pipeline."},
        {"t": "bullet", "text": "Modelled the vetting pipeline as staged applicant records with per-stage notes and protected document storage, so the team can see where every applicant is and why."},
        {"t": "bullet", "text": "Wrote the availability engine that generates bookable slots from each teacher's weekly hours, drops cancelled bookings and returns a 409 when a slot is taken mid-checkout."},
        {"t": "bullet", "text": "Hardened it for production: Postgres-backed sessions, Helmet, three rate limiters, admin-only media routes and four transactional email flows."},
        {"t": "bullet", "text": "Kept the public pages server-rendered with no client framework, so listing and booking stay fast on mobile connections without a SPA bundle."},
        {"t": "stack", "text": "Stack: Node.js, Express, EJS, PostgreSQL, Supabase, Resend"},

        {"t": "entry", "bold": "ISHUB Expert League", "rest": " — sealed-bid platform for a UAE expert network",
         "right": "2026"},
        {"t": "links", "items": ISHUB_LINKS},
        {"t": "note", "text": "Internal tool — not publicly deployed"},
        {"t": "bullet", "text": "Built a sealed-bid workflow where admins create projects, assign vetted experts and collect one bid per expert inside a price band; experts see only their own assignments."},
        {"t": "bullet", "text": "Implemented JWT authentication with role-scoped middleware, bcrypt hashing, one-bid-per-project upserts and automated invitation and assignment emails."},
        {"t": "stack", "text": "Stack: React, Node.js, Express, PostgreSQL, JWT"},

        {"t": "entry", "bold": "ai.clauseandcode.com", "rest": " — multi-language landing page for a service launch",
         "right": "2026"},
        {"t": "links", "items": AI_LINKS},
        {"t": "bullet", "text": "Built an EN/FR/AR landing page with a custom i18n layer that switches copy and layout direction at runtime, and 14 FAQ entries published as structured data."},
        {"t": "bullet", "text": "Shipped with two other developers; the copy was client-approved and locked, so the work was design, layout and performance."},
        {"t": "stack", "text": "Stack: Node.js, Express, JavaScript, JSON-LD"},

        {"t": "entry", "bold": "Mobile apps", "rest": " — React Native (Expo)", "right": "Freelance"},
        {"t": "bullet", "text": "Planner and fitness app: daily planning, habit tracking and reminders, tested with 80+ early users, with a Node.js/Express backend syncing data across devices."},
        {"t": "bullet", "text": "Rewards app: users earn redeemable cash from surveys and ads, funded by 8+ businesses running campaigns; built point-to-cash conversion, payout thresholds and a campaign dashboard."},

        {"t": "entry", "bold": "Frontend craft", "rest": " — Valery Residences, SMASH", "right": "2026"},
        {"t": "bullet", "text": "Scroll-driven React, three.js and GSAP sites, including a canvas video that scrubs frame by frame with scroll position."},

        {"t": "section", "text": "Skills"},
        {"t": "skills", "rows": SKILLS_GCC},

        {"t": "section", "text": "Education"},
        {"t": "para", "text": EDUCATION},
    ],
}

# --------------------------------------------------------------------------
# DOCX
# --------------------------------------------------------------------------

def docx_setup(doc, spec):
    sec = doc.sections[0]
    if spec["page"] == "letter":
        sec.page_width, sec.page_height = Inches(8.5), Inches(11)
    else:
        sec.page_width, sec.page_height = Inches(8.27), Inches(11.69)
    t, b, l, r = spec["margins"]
    sec.top_margin, sec.bottom_margin = Inches(t), Inches(b)
    sec.left_margin, sec.right_margin = Inches(l), Inches(r)
    width = sec.page_width - sec.left_margin - sec.right_margin

    normal = doc.styles["Normal"]
    normal.font.name = FONT
    normal.font.size = Pt(spec["body_pt"])
    normal.font.color.rgb = INK
    normal.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    normal.paragraph_format.space_after = Pt(0)
    normal.paragraph_format.line_spacing = 1.0
    return width


def run(p, text, size=None, bold=False, italic=False, color=None, caps=False, spacing=None):
    r = p.add_run(text)
    r.font.name = FONT
    if size:
        r.font.size = Pt(size)
    r.bold = bold
    r.italic = italic
    if color:
        r.font.color.rgb = color
    if caps:
        r.font.all_caps = True
    if spacing:
        rPr = r._element.get_or_add_rPr()
        el = OxmlElement("w:spacing")
        el.set(qn("w:val"), str(spacing))
        rPr.append(el)
    return r


def hyperlink(p, text, url, size):
    r_id = p.part.relate_to(url, RELATIONSHIP_TYPE.HYPERLINK, is_external=True)
    link = OxmlElement("w:hyperlink")
    link.set(qn("r:id"), r_id)
    r = OxmlElement("w:r")
    rPr = OxmlElement("w:rPr")
    fonts = OxmlElement("w:rFonts")
    fonts.set(qn("w:ascii"), FONT)
    fonts.set(qn("w:hAnsi"), FONT)
    rPr.append(fonts)
    col = OxmlElement("w:color")
    col.set(qn("w:val"), "1F4E79")
    rPr.append(col)
    u = OxmlElement("w:u")
    u.set(qn("w:val"), "single")
    rPr.append(u)
    sz = OxmlElement("w:sz")
    sz.set(qn("w:val"), str(int(size * 2)))
    rPr.append(sz)
    r.append(rPr)
    t = OxmlElement("w:t")
    t.text = text
    r.append(t)
    link.append(r)
    p._p.append(link)


def bottom_border(p, color="BFC7CF", sz=6):
    pPr = p._p.get_or_add_pPr()
    pBdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), str(sz))
    bottom.set(qn("w:space"), "2")
    bottom.set(qn("w:color"), color)
    pBdr.append(bottom)
    pPr.append(pBdr)


def build_docx(spec):
    doc = Document()
    width = docx_setup(doc, spec)
    body = spec["body_pt"]

    cp = doc.core_properties
    cp.author = "Navaira Y"
    cp.title = "Navaira Y - Resume"
    cp.subject = spec["title"]

    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(1)
    run(p, "NAVAIRA Y", size=19, bold=True, color=ACCENT, spacing=30)

    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(1)
    run(p, spec["title"], size=10.5, bold=True)

    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(1)
    run(p, spec["meta"], size=9.5, color=MUTED)

    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(2)
    for i, (text, url) in enumerate(CONTACT):
        if i:
            run(p, "  |  ", size=9.5, color=MUTED)
        if url:
            hyperlink(p, text, url, 9.5)
        else:
            run(p, text, size=9.5)

    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(5)
    p.paragraph_format.space_after = Pt(1)
    run(p, spec["summary"], size=body)

    for b in spec["blocks"]:
        kind = b["t"]
        if kind == "section":
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(4)
            p.paragraph_format.space_after = Pt(2)
            run(p, b["text"], size=9.5, bold=True, color=ACCENT, caps=True, spacing=24)
            bottom_border(p)
        elif kind == "entry":
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(3)
            p.paragraph_format.space_after = Pt(1)
            p.paragraph_format.tab_stops.add_tab_stop(width, WD_TAB_ALIGNMENT.RIGHT)
            run(p, b["bold"], size=body, bold=True)
            if b.get("rest"):
                run(p, b["rest"], size=body)
            run(p, "\t" + b["right"], size=body, bold=True)
            if b.get("sub"):
                p2 = doc.add_paragraph()
                p2.paragraph_format.space_after = Pt(1)
                run(p2, b["sub"], size=9, italic=True, color=MUTED)
        elif kind == "links":
            p = doc.add_paragraph()
            p.paragraph_format.space_after = Pt(2)
            for i, (text, url) in enumerate(b["items"]):
                if i:
                    run(p, "  |  ", size=9, color=MUTED)
                hyperlink(p, text, url, 9)
        elif kind == "note":
            p = doc.add_paragraph()
            p.paragraph_format.space_after = Pt(2)
            run(p, b["text"], size=9, italic=True, color=MUTED)
        elif kind == "bullet":
            p = doc.add_paragraph()
            pf = p.paragraph_format
            pf.left_indent = Inches(0.17)
            pf.first_line_indent = Inches(-0.17)
            pf.space_after = Pt(1.5)
            pf.tab_stops.add_tab_stop(Inches(0.17))
            run(p, "•\t" + b["text"], size=body)
        elif kind == "stack":
            p = doc.add_paragraph()
            p.paragraph_format.space_after = Pt(2)
            run(p, b["text"], size=9, italic=True, color=MUTED)
        elif kind == "skills":
            for label, text in b["rows"]:
                p = doc.add_paragraph()
                p.paragraph_format.space_after = Pt(1)
                run(p, label + ": ", size=9.5, bold=True)
                run(p, text, size=9.5)
        elif kind == "para":
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(3)
            p.paragraph_format.space_after = Pt(1)
            run(p, b["text"], size=9.5)

    path = os.path.join(OUT, spec["filename"] + ".docx")
    doc.save(path)
    return path


# --------------------------------------------------------------------------
# Markdown
# --------------------------------------------------------------------------

def build_md(spec):
    lines = ["# NAVAIRA Y", "",
             "**" + spec["title"].replace("  |  ", " | ") + "**", "",
             spec["meta"].replace("  |  ", " | "), "",
             " | ".join(t for t, _ in CONTACT), "",
             "## Summary", "", spec["summary"], ""]
    for b in spec["blocks"]:
        kind = b["t"]
        if kind == "section":
            lines += ["## " + b["text"], ""]
        elif kind == "entry":
            head = "**" + b["bold"] + "**" + b.get("rest", "")
            lines += ["### " + head + "  \n*" + b["right"] + "*", ""]
            if b.get("sub"):
                lines += ["*" + b["sub"] + "*", ""]
        elif kind == "links":
            lines += [" · ".join("[%s](%s)" % (t, u) for t, u in b["items"]), ""]
        elif kind == "note":
            lines += ["*" + b["text"] + "*", ""]
        elif kind == "bullet":
            lines += ["- " + b["text"]]
        elif kind == "stack":
            lines += ["", "*" + b["text"] + "*", ""]
        elif kind == "skills":
            lines += ["- **" + label + ":** " + text for label, text in b["rows"]]
            lines += [""]
        elif kind == "para":
            lines += [b["text"], ""]
    path = os.path.join(OUT, spec["filename"] + ".md")
    with open(path, "w") as f:
        f.write("\n".join(lines).rstrip() + "\n")
    return path


# --------------------------------------------------------------------------
# PDF
# --------------------------------------------------------------------------

def register_fonts():
    for name, fn in (("Carlito", "Carlito-Regular.ttf"),
                     ("Carlito-Bold", "Carlito-Bold.ttf"),
                     ("Carlito-Italic", "Carlito-Italic.ttf")):
        pdfmetrics.registerFont(TTFont(name, os.path.join(FONTS, fn)))


def sw(text, font, size):
    return pdfmetrics.stringWidth(text, font, size)


def wrap_rich(segs, width):
    """segs: list of (text, font, size, colour, link). Returns list of lines of tokens."""
    tokens = []
    for text, font, size, colour, link in segs:
        for word in text.split(" "):
            if word:
                tokens.append((word, font, size, colour, link))
    lines, cur, curw = [], [], 0.0
    for tok in tokens:
        w = sw(tok[0], tok[1], tok[2])
        gap = sw(" ", tok[1], tok[2]) if cur else 0.0
        if curw + gap + w <= width or not cur:
            cur.append(tok)
            curw += gap + w
        else:
            lines.append(cur)
            cur, curw = [tok], w
    if cur:
        lines.append(cur)
    return lines or [[]]


class Renderer:
    def __init__(self, spec):
        self.spec = spec
        self.path = os.path.join(OUT, spec["filename"] + ".pdf")
        self.ps = (612.0, 792.0) if spec["page"] == "letter" else (595.28, 841.89)
        t, b, l, r = spec["margins"]
        self.ml, self.mr = l * 72, r * 72
        self.top = self.ps[1] - t * 72
        self.bottom = b * 72
        self.width = self.ps[0] - self.ml - self.mr
        self.c = canvas.Canvas(self.path, pagesize=self.ps)
        self.c.setTitle("Navaira Y - Resume")
        self.c.setAuthor("Navaira Y")
        self.y = self.top
        self.pages = 1

    def newpage(self):
        self.c.showPage()
        self.pages += 1
        self.y = self.top

    def ensure(self, height):
        if self.y - height < self.bottom:
            self.newpage()

    def draw_line(self, y_top, x, tokens, char_space=0.0):
        size = max(t[2] for t in tokens) if tokens else 10
        baseline = y_top - size * 0.92
        cx = x
        for word, font, sz, colour, link in tokens:
            self.c.setFont(font, sz)
            self.c.setFillColor(colour)
            self.c.drawString(cx, baseline, word, charSpace=char_space)
            w = sw(word, font, sz) + char_space * len(word)
            if link:
                self.c.linkURL(link, (cx, baseline - 2, cx + w, baseline + sz),
                               relative=0, thickness=0)
            cx += w + sw(" ", font, sz) + char_space
        return y_top - size * LH

    def para(self, segs, space_before=0, space_after=0, x=None, width=None,
             char_space=0.0, min_next=0.0):
        x = self.ml if x is None else x
        width = self.width if width is None else width
        lines = wrap_rich(segs, width)
        size = max(s[2] for s in segs)
        self.ensure(space_before + len(lines) * size * LH + space_after + min_next)
        self.y -= space_before
        for line in lines:
            self.y = self.draw_line(self.y, x, line, char_space)
        self.y -= space_after

    def section(self, text):
        self.para([(text.upper(), "Carlito-Bold", 9.5, PDF_ACCENT, None)],
                  space_before=4, space_after=2, char_space=1.2, min_next=26)
        self.c.setStrokeColor(PDF_RULE)
        self.c.setLineWidth(0.5)
        self.c.line(self.ml, self.y + 1.5, self.ml + self.width, self.y + 1.5)

    def entry(self, bold, rest, right, sub=None):
        size = self.spec["body_pt"]
        date_w = sw(right, "Carlito-Bold", size)
        segs = [(bold, "Carlito-Bold", size, PDF_INK, None)]
        if rest:
            segs.append((rest, "Carlito", size, PDF_INK, None))
        lines = wrap_rich(segs, self.width - date_w - 10)
        height = 3 + len(lines) * size * LH + 1
        if sub:
            height += 9 * LH + 1
        self.ensure(height + 26)
        self.y -= 3
        for i, line in enumerate(lines):
            self.y = self.draw_line(self.y, self.ml, line)
            if i == 0:
                baseline = self.y + size * LH - size * 0.92
                self.c.setFont("Carlito-Bold", size)
                self.c.setFillColor(PDF_INK)
                self.c.drawString(self.ml + self.width - date_w, baseline, right)
        self.y -= 1
        if sub:
            self.y = self.draw_line(self.y, self.ml,
                                    [(sub, "Carlito-Italic", 9, PDF_MUTED, None)])
            self.y -= 1

    def links(self, items):
        segs = []
        for i, (text, url) in enumerate(items):
            if i:
                segs.append(("|", "Carlito", 9, PDF_MUTED, None))
            segs.append((text, "Carlito", 9, PDF_LINK, url))
        self.para(segs, space_after=2)

    def note(self, text):
        self.para([(text, "Carlito-Italic", 9, PDF_MUTED, None)], space_after=2)

    def bullet(self, text):
        size = self.spec["body_pt"]
        segs = [(text, "Carlito", size, PDF_INK, None)]
        lines = wrap_rich(segs, self.width - BULLET_INDENT)
        self.ensure(len(lines) * size * LH + 1.5)
        self.c.setFont("Carlito", size)
        self.c.setFillColor(PDF_INK)
        self.c.drawString(self.ml, self.y - size * 0.92, "•")
        self.para(segs, space_after=1.5, x=self.ml + BULLET_INDENT,
                  width=self.width - BULLET_INDENT)

    def stack(self, text):
        self.para([(text, "Carlito-Italic", 9, PDF_MUTED, None)], space_after=2)

    def skills(self, rows):
        for label, text in rows:
            self.para([(label + ":", "Carlito-Bold", 9.5, PDF_INK, None),
                       (text, "Carlito", 9.5, PDF_INK, None)], space_after=1)

    def build(self):
        spec = self.spec
        body = spec["body_pt"]

        self.para([("NAVAIRA Y", "Carlito-Bold", 19, PDF_ACCENT, None)],
                  space_after=1, char_space=1.5)
        self.para([(spec["title"], "Carlito-Bold", 10.5, PDF_INK, None)], space_after=1)
        self.para([(spec["meta"], "Carlito", 9.5, PDF_MUTED, None)], space_after=1)

        segs = []
        for i, (text, url) in enumerate(CONTACT):
            if i:
                segs.append(("|", "Carlito", 9.5, PDF_MUTED, None))
            segs.append((text, "Carlito", 9.5, PDF_LINK if url else PDF_INK, url))
        self.para(segs, space_after=2)

        self.para([(spec["summary"], "Carlito", body, PDF_INK, None)],
                  space_before=5, space_after=1)

        for b in spec["blocks"]:
            k = b["t"]
            if k == "section":
                self.section(b["text"])
            elif k == "entry":
                self.entry(b["bold"], b.get("rest", ""), b["right"], b.get("sub"))
            elif k == "links":
                self.links(b["items"])
            elif k == "note":
                self.note(b["text"])
            elif k == "bullet":
                self.bullet(b["text"])
            elif k == "stack":
                self.stack(b["text"])
            elif k == "skills":
                self.skills(b["rows"])
            elif k == "para":
                self.para([(b["text"], "Carlito", 9.5, PDF_INK, None)],
                          space_before=3, space_after=1)

        self.c.save()
        return self.path, self.pages


if __name__ == "__main__":
    register_fonts()
    for spec in (MASTER, GCC):
        print(build_docx(spec))
        print(build_md(spec))
        path, pages = Renderer(spec).build()
        print("%s  (%d page%s)" % (path, pages, "" if pages == 1 else "s"))
