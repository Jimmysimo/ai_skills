---
name: resume_generator
description: "James Simonelli's ATS-optimized resume generator. Always invoke this skill whenever James asks to tailor, update, generate, rewrite, adjust, or build a resume for a specific job application — or whenever he pastes a job description into the Job Search project. Covers the canonical design system (palette, typography, indent math), the no-fabrication content rule, the per-application workflow, and a ready-to-run Python template. Read this BEFORE writing any code or editing any RESUME_DATA dict."
---

# Resume Generator — James Simonelli

**This skill is the single source of truth for building James's resume as an ATS-safe PDF. When a job description appears in context, follow this skill end-to-end.**

---

## 0. Non-negotiables (read first, every time)

1. **No-fabrication rule.** Only content explicitly present in James's base resume or `Professional_Personal_Statement.docx` may appear in the output. No inferred bullets, no invented metrics, no filler. If a JD keyword isn't backed by real base-resume content, either rephrase an existing bullet to surface the angle or leave it out.
2. **The three permitted roles** — no others:
   - **Spectrum / Charter Communications** — Principal PM (Jul 2022 – Present)
   - **Analytiks** — Product Consultant (Jul 2021 – Jul 2022)
   - **Zayo Group** — Data Analyst (Aug 2020 – Jul 2021)
3. **One page.** If content overflows, tighten bullet wording before tweaking spacing. The layout system is locked.
4. **Honest gaps get flagged to James**, not papered over. If the JD asks for 8+ years SaaS PM and James has 4, surface it and recommend addressing it in the cover letter.

---

## 1. Workflow when a JD is provided

### Step 1 — Parse the JD
Identify the 3–5 keywords/frames that have real parallels in James's base resume. Ignore ones that don't.

Typical JD signals and what they map to:
| JD signal | Base resume anchor |
|-----------|-------------------|
| Mobile / mobile-first | Spectrum next-gen mobile app bullet (4M+ devices, $11.7M savings) |
| AI / LLM / AI-enabled PDLC | Spectrum AI classification agent bullet; AI Product Management cert |
| Retention / churn / growth | Analytiks CPO partnership (12% churn reduction); Spectrum smart home CLV (+6 months) |
| SaaS / platform | Spectrum Wi-Fi management platform (18M+ users) |
| Experimentation | Spectrum smart home discovery work |
| Leadership / mentoring | 3 engineering teams (20+ engineers); 1 direct report |
| SMB | Analytiks — "SMB and growth-stage tech clients" |
| Data / analytics | Zayo + Analytiks dashboards/SQL/Python/Tableau |
| Stakeholder alignment | Spectrum senior-stakeholder line |

### Step 2 — Adjust the RESUME_DATA dict
Copy the canonical `generate_resume.py` template (§4 below). Edit **only** the `RESUME_DATA` dict at the top. Do not touch styles, layout code, or the render functions.

What to change per application:
- **Title line** — adjust the 3 keywords after the pipe (e.g., "Mobile, AI & SaaS Growth" for Constant Contact)
- **Bullet order within each role** — lead with the bullet that maps most directly to the top JD signal
- **Bullet wording** — reframe existing achievements to surface JD-relevant angles; never invent
- **Skill category order/naming** — put the most JD-relevant category first; rename categories to match JD vocabulary if the underlying content supports it

What NEVER to change:
- The fixed set of three roles, their dates, or the underlying achievements
- Any style definitions, page margins, or font sizes
- The signature "fun bullet" pattern (only the fourth clause rotates — see §5)

### Step 3 — Generate and preview
```bash
python generate_resume.py
pdftoppm -jpeg -r 200 /mnt/user-data/outputs/<filename>.pdf preview
```
View `preview-1.jpg` before presenting.

### Step 4 — Visual QA checklist
- Single page? (If not, tighten wording, not spacing)
- All "•" dots at the same x-position across Experience, Skills, Education, Certifications?
- No orphan words on their own wrapped line you can eliminate by editing the bullet?
- LinkedIn + email render as ACCENT-blue hyperlinks?
- The "fun bullet" is present as the last item under Certifications & Patents?

### Step 5 — Flag honest gaps
Before delivery, surface any requirement-vs-experience mismatch to James (e.g., "JD asks for 8+ years in SaaS PM; you have ~4 — recommend addressing in cover letter").

---

## 2. Design system (LOCKED — do not re-derive)

### Page
- US Letter
- Margins: left/right **0.65"**, top/bottom **0.55"**

### Color palette
| Token | Hex | Used for |
|-------|-----|----------|
| `NAVY` | `#1B2A4A` | Name + all section headers (EXPERIENCE, SKILLS, EDUCATION, CERTIFICATIONS & PATENTS) |
| `CHARCOAL` | `#2D3436` | Body text + bold role/company/skill-category headers + degree line |
| `ACCENT` | `#2C5F8A` | Title subtitle + hyperlinks (email, LinkedIn) |
| `LIGHT` | `#A3BAC3` | Right-aligned dates + divider lines |

**Optical note:** Section headers at 9pt render as less saturated than the name at 18pt despite identical hex. This is a rendering artifact — do NOT "correct" it by brightening the smaller text.

### Typography
- **Name**: Helvetica-Bold 18pt NAVY, centered, leading 20
- **Title subtitle**: Helvetica 10pt ACCENT, centered
- **Contact line**: Helvetica 8.5pt CHARCOAL, centered; email + LinkedIn wrapped as `<a href>` in ACCENT
- **Section headers** (EXPERIENCE / SKILLS / EDUCATION / CERTIFICATIONS & PATENTS): Helvetica-Bold 9pt NAVY
- **Role + company headers, skill category headers, degree line**: Helvetica-Bold 9pt CHARCOAL (deliberate parity — same font, size, color)
- **Body text / bullets**: Helvetica 8.5pt CHARCOAL, leading 11 (bullets) or 11.5 (experience bullets)
- **Dates** (right column of role row): Helvetica 8.5pt LIGHT, right-aligned

### Header rhythm
- `name.spaceAfter = 1`, `title.spaceAfter = 1`, `contact.spaceAfter = 4`
- NO horizontal rule between contact and the first section header — the document starts with EXPERIENCE's own divider

### The indent system (MISSION CRITICAL)

**Every bulleted paragraph in the document uses identical indent:**
```python
leftIndent=19, firstLineIndent=-5
```

This yields:
- "•" dot at **14pt** from left margin (≈ 0.2")
- First-line text (after "• ") starts at ~19pt
- Wrapped continuation lines also at 19pt → clean vertical edge

**Why these specific values:** At Helvetica 8.5pt, the "• " prefix (bullet + space) is ~5pt wide. If `leftIndent` is set higher than 19 (e.g., 22 or 23), wrapped lines land further right than where the first-line text starts, producing a visible "1 space too indented" misalignment. 19/-5 is the measured-correct value. **Do not change these numbers without re-measuring character widths.**

Applied to four styles:
- `bullet` (experience)
- `skill_body` (skills descriptions — with `• ` prefix prepended at render)
- `edu_detail` (education lines — also bulleted)
- `cert` (certifications)

### The company-row table (THIS IS A TRAP — read carefully)

Role + dates are rendered as a 2-column invisible Table:
- Left column: 4.9" wide, role+company bold
- Right column: 2.3" wide, dates right-aligned, LIGHT color
- `LEFTPADDING = RIGHTPADDING = 0` on all cells
- **`hAlign='LEFT'` is REQUIRED.** Without it, ReportLab centers the table within the 7.2" frame, producing a ~0.35" phantom left indent on every role header and making them misalign with the paragraph-based section headers.

### Hyperlink format (contact line)
```python
'<a href="mailto:...@outlook.com" color="#2C5F8A">James.Simonelli@outlook.com</a>'
'<a href="https://www.linkedin.com/in/james-simonelli-86477a157/" color="#2C5F8A">LinkedIn</a>'
```

---

## 3. Locked content pool

These are the only facts/claims permitted. Reframe wording freely; do not invent new ones.

### Current Certifications & Patents block
- `Cornell University — 3× Business Certifications (6-month programs)`
- `AI Product Management & AWS Practitioner Certifications`
- `5 Patents Filed (2 Granted) — Edge AI & IoT Connectivity, Spectrum/Charter Communications`
- Signature fun bullet (see §5)

### Headline metrics available for emphasis
- Spectrum mobile app: **4M+ devices**, **$11.7M annualized cost savings**
- Spectrum AI agent: **$500K+ annualized savings**, **$50M+ projected ARR bundle**
- Spectrum Wi-Fi platform: **18M+ users**
- Spectrum smart home: **8M homes**, **+6 months CLV**
- Spectrum leadership: **3 engineering teams / 20+ engineers / 1 direct report**
- Analytiks mobile app: **12% churn reduction in 3 months**
- Analytiks data product: **25% CSAT increase**, **$12M annual revenue**
- Zayo DB migration: **200K hours saved annually**

---

## 4. Canonical template — `generate_resume.py`

Copy this file per application, edit ONLY `RESUME_DATA`, then generate.

```python
"""
James Simonelli — Resume Generator (canonical)
ATS-optimized, single-column, ReportLab PDF
RULE: Only content explicitly present in the base resume may be used.
"""

from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable, Table, TableStyle
from reportlab.lib import colors

# ─────────────────────────────────────────────
# RESUME_DATA — ONLY EDIT THIS BLOCK PER JOB
# ─────────────────────────────────────────────
RESUME_DATA = {
    "name": "James Simonelli",
    "title": "Principal Product Manager | <3 JD-aligned keywords>",  # <-- EDIT
    "contact": '925-953-3894  |  <a href="mailto:James.Simonelli@outlook.com" color="#2C5F8A">James.Simonelli@outlook.com</a>  |  <a href="https://www.linkedin.com/in/james-simonelli-86477a157/" color="#2C5F8A">LinkedIn</a>',

    "experience": [
        {
            "company": "SPECTRUM",
            "role": "PRINCIPAL PRODUCT MANAGER",
            "dates": "JUL 2022 – PRESENT",
            "bullets": [
                # Reorder these per JD; lead with the strongest JD match. Do not invent.
                "Launched & defined product requirements for Spectrum's next-generation mobile app, extending wireless network access capabilities to 4M+ mobile devices and driving $11.7M in annualized cost savings through reduced operational overhead.",
                "Led delivery of an AI-driven application classification and prioritization agent on the Wi-Fi platform, generating $500K+ in annualized cost savings and establishing the foundation for a $50M+ projected ARR premium broadband bundle.",
                "Created Spectrum's smart home product line from inception — defined product roadmap, ran rapid experimentation cycles, and delivered features that directly extended customer lifetime value by 6 months across 8M homes.",
                "Drove product roadmap for Spectrum's customer-facing Wi-Fi software management platform, balancing UX, new feature development, and operational scalability for 18M+ users.",
                "Leads 3 cross-functional engineering teams (20+ engineers) as product lead, setting priorities, coordinating execution, and driving alignment across senior stakeholders; manages 1 direct report on the product side.",
            ],
        },
        {
            "company": "ANALYTIKS",
            "role": "PRODUCT CONSULTANT",
            "dates": "JUL 2021 – JUL 2022",
            "bullets": [
                "Partnered directly with a mobile app startup's CPO to drive product decisions through internal data analysis and market research, delivering 3 feature releases that reduced app churn by 12% in the first 3 months.",
                "Developed product requirements, user stories, and go-to-market strategy for a data product supporting digital marketing and content performance for SMB and growth-stage tech clients, driving a 25% increase in CSAT.",
                "Spearheaded the creation of dashboards and data insights using Python, SQL, & Tableau, enabling multiple product teams to measure, optimize, and iterate on digital campaigns, contributing to $12M in annual revenue growth.",
            ],
        },
        {
            "company": "ZAYO GROUP",
            "role": "DATA ANALYST",
            "dates": "AUG 2020 – JUL 2021",
            "bullets": [
                "Played a central role in migrating a legacy database platform, redesigning internal workflows and tooling to streamline operations and deliver 200K company-wide hours saved annually.",
                "Conducted market research and built analytical models to inform product strategy and prioritization across key initiatives.",
            ],
        },
    ],

    "skills": [
        # Reorder/rename per JD vocabulary. Do not add claims not backed by base resume.
        ("SaaS Product Strategy & Execution",
         "Product vision, roadmap creation, backlog prioritization, outcome-driven planning, and senior stakeholder alignment"),
        ("Mobile & Growth Product Development",
         "Mobile-first product design, retention and growth metric ownership, rapid experimentation, and behavioral analytics"),
        ("AI-Driven Workflows & PDLC",
         "LLM-based workflows (Claude, ChatGPT, Gemini), AEO principles, rapid prototyping with Cursor, v0, Figma, and GitHub Copilot"),
        ("Customer Research & Behavioral Metrics",
         "Product analytics, customer interviewing, survey design, and insights using SQL, Python, Tableau, and Power BI"),
        ("Cross-Functional Leadership",
         "Agile product development (Scrum, Kanban), backlog management, sprint planning, mentoring PMs, Jira, Asana, & Trello"),
        ("Cloud & Platform",
         "Cloud platforms and AI services across AWS, Google Cloud, and Microsoft Azure"),
    ],

    "education": {
        "degree": "Bachelor of Science — Biochemistry",
        "minor": "Minor: Business Administration",
        "school": "University of Denver",
        "dates": "SEP 2016 – JUN 2020",
    },

    "certifications": [
        "Cornell University — 3× Business Certifications (6-month programs)",
        "AI Product Management & AWS Practitioner Certifications",
        "5 Patents Filed (2 Granted) — Edge AI & IoT Connectivity, Spectrum/Charter Communications",
        # Rotate the fourth clause of the fun bullet per application if desired. See §5.
        "For the humans who made it this far: I also debug on skis, prototype on bikes, iterate on golf courses, and keep a backlog of good books by the nightstand.",
    ],
}

# ─────────────────────────────────────────────
# STYLES — DO NOT EDIT without re-reading SKILL.md §2
# ─────────────────────────────────────────────
NAVY     = colors.HexColor("#1B2A4A")
CHARCOAL = colors.HexColor("#2D3436")
ACCENT   = colors.HexColor("#2C5F8A")
LIGHT    = colors.HexColor("#A3BAC3")


def build_styles():
    return {
        "name": ParagraphStyle("name", fontName="Helvetica-Bold", fontSize=18,
                               textColor=NAVY, spaceAfter=1, alignment=TA_CENTER, leading=20),
        "title": ParagraphStyle("title", fontName="Helvetica", fontSize=10,
                                textColor=ACCENT, spaceAfter=1, alignment=TA_CENTER, leading=12),
        "contact": ParagraphStyle("contact", fontName="Helvetica", fontSize=8.5,
                                  textColor=CHARCOAL, spaceAfter=4, alignment=TA_CENTER, leading=11),
        "section": ParagraphStyle("section", fontName="Helvetica-Bold", fontSize=9,
                                  textColor=NAVY, spaceBefore=6, spaceAfter=2,
                                  borderPad=0, leading=11),
        "role": ParagraphStyle("role", fontName="Helvetica-Bold", fontSize=9,
                               textColor=CHARCOAL, spaceAfter=1, leading=11),
        "dates": ParagraphStyle("dates", fontName="Helvetica", fontSize=8.5,
                                textColor=LIGHT, spaceAfter=3, alignment=TA_LEFT, leading=11),
        # THE ONE TRUE INDENT: "•" at 14pt, text at 19pt
        "bullet": ParagraphStyle("bullet", fontName="Helvetica", fontSize=8.5,
                                 textColor=CHARCOAL, leftIndent=19, firstLineIndent=-5,
                                 spaceAfter=2, leading=11.5),
        "skill_cat": ParagraphStyle("skill_cat", fontName="Helvetica-Bold", fontSize=9,
                                    textColor=CHARCOAL, spaceAfter=1, leading=11),
        "skill_body": ParagraphStyle("skill_body", fontName="Helvetica", fontSize=8.5,
                                     textColor=CHARCOAL, leftIndent=19, firstLineIndent=-5,
                                     spaceAfter=3, leading=11),
        "edu_school": ParagraphStyle("edu_school", fontName="Helvetica-Bold", fontSize=9,
                                     textColor=CHARCOAL, spaceAfter=1, leading=11),
        "edu_detail": ParagraphStyle("edu_detail", fontName="Helvetica", fontSize=8.5,
                                     textColor=CHARCOAL, leftIndent=19, firstLineIndent=-5,
                                     spaceAfter=2, leading=11),
        "cert": ParagraphStyle("cert", fontName="Helvetica", fontSize=8.5,
                               textColor=CHARCOAL, leftIndent=19, firstLineIndent=-5,
                               spaceAfter=2, leading=11),
    }


def divider():
    return HRFlowable(width="100%", thickness=0.5, color=LIGHT, spaceAfter=4, spaceBefore=2)


def section_header(text, styles):
    return [Paragraph(text.upper(), styles["section"]), divider()]


def build_company_row(company, role, dates, styles):
    """ATS-safe invisible 2-col table: role left, dates right.
    hAlign='LEFT' is REQUIRED or ReportLab centers the table in the frame,
    creating a ~0.35" phantom left indent."""
    left = Paragraph(f"{company} — {role}", styles["role"])
    right = Paragraph(dates, ParagraphStyle("dates_r", fontName="Helvetica", fontSize=8.5,
                                            textColor=LIGHT, alignment=1, leading=11))
    t = Table([[left, right]], colWidths=[4.9 * inch, 2.3 * inch], hAlign='LEFT')
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
    ]))
    return t


def build_resume(output_path):
    doc = SimpleDocTemplate(
        output_path, pagesize=letter,
        leftMargin=0.65 * inch, rightMargin=0.65 * inch,
        topMargin=0.55 * inch, bottomMargin=0.55 * inch,
    )
    styles = build_styles()
    story = []
    d = RESUME_DATA

    story.append(Paragraph(d["name"], styles["name"]))
    story.append(Paragraph(d["title"], styles["title"]))
    story.append(Paragraph(d["contact"], styles["contact"]))

    story += section_header("Experience", styles)
    for job in d["experience"]:
        story.append(build_company_row(job["company"], job["role"], job["dates"], styles))
        for b in job["bullets"]:
            story.append(Paragraph(f"• {b}", styles["bullet"]))
        story.append(Spacer(1, 2))

    story += section_header("Skills", styles)
    for cat, body in d["skills"]:
        story.append(Paragraph(cat, styles["skill_cat"]))
        story.append(Paragraph(f"• {body}", styles["skill_body"]))

    story += section_header("Education", styles)
    edu = d["education"]
    story.append(Paragraph(edu["degree"], styles["edu_school"]))
    story.append(Paragraph(f"• {edu['minor']}", styles["edu_detail"]))
    story.append(Paragraph(f"• {edu['school']}  |  {edu['dates']}", styles["edu_detail"]))

    story += section_header("Certifications & Patents", styles)
    for c in d["certifications"]:
        story.append(Paragraph(f"• {c}", styles["cert"]))

    doc.build(story)
    print(f"✅ Resume written to {output_path}")


if __name__ == "__main__":
    # Change output filename per application
    build_resume("/mnt/user-data/outputs/James_Simonelli_<Company>.pdf")
```

---

## 5. The signature "fun bullet"

The last item under **Certifications & Patents** is always a human-voice closer. Pattern:

> *"For the humans who made it this far: I also debug on skis, prototype on bikes, iterate on golf courses, and \<hobby-as-PM-metaphor\>."*

**Rules:**
- The ski / bike / golf triad is fixed
- The fourth clause rotates per application (reading is the current anchor; bourbon, coffee, travel, etc. could all work)
- Keep the self-aware "For the humans who made it this far:" opener
- Stay under one line of wrap if possible

**Variants on hand for the reading clause:**
- `…and keep a backlog of good books by the nightstand.` (PM backlog pun — current)
- `…and load fresh context from a good book.` (AI/context pun)
- `…and commit a few chapters before bed most nights.` (git pun)
- `…and batch-process a good book when screens get heavy.` (honest + techy)
- `…and curl up with a good book when the build is done.` (warmest / least techy)

---

## 6. Output conventions

- **Filename**: `James_Simonelli_<Company>.pdf` in `/mnt/user-data/outputs/`
- **Preview DPI**: `pdftoppm -jpeg -r 200` for visual QA
- **Present with**: the `present_files` tool so James can download/view
- **Never** skip the visual QA step — bullet alignment issues are not visible until rendered

---

## 7. Related files in the Job Search project

- `SESSION_CONTEXT.md` — broader project memory: design-decision history, open items, cover-letter rubric
- `James_Simonelli_Product_Resume.pdf` — base resume (source of truth for permitted content)
- `Professional_Personal_Statement.docx` — narrative source for voice and supplementary context
