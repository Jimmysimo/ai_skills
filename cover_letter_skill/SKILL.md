---
name: cover_letter_generator
description: "James Simonelli's cover letter generator. Always invoke this skill alongside resume_generator whenever James pastes a job description into the Job Search project, or asks to build, write, or tailor a cover letter for a specific role. Covers the single-page constraint, matched-resume design system, four-paragraph structure, personal voice rules, and a ready-to-run Python template. Read this BEFORE writing any letter content or code."
---

# Cover Letter Generator — James Simonelli

**This skill always runs alongside `resume_generator`. When a job description appears in context, both skills fire: resume_generator tailors the PDF resume, this skill produces the matching cover letter.**

---

## 0. Non-negotiables

1. **Single page, always.** If content overflows, tighten prose. Do not reduce font size below 9.5pt or margins below 0.6".
2. **Matched header.** The cover letter uses the identical name/title/contact header block as the resume — same fonts, same colors, same divider line — so both documents read as a pair.
3. **Voice.** Write in first person, conversational but confident. No corporate filler. James's personal statement sets the tone: self-aware, growth-oriented, honest about the journey. Never start a paragraph with "I".
4. **Sign off with "Thanks,"** followed by bold name and contact line. No other closing.
5. **Content must be grounded.** Every claim must be traceable to the base resume, the personal statement, or information James provides directly in the conversation. Do not invent metrics, company names, or experiences.

---

## 1. Workflow when a JD is provided

### Step 1 — Find the emotional hook
Read the JD for the *feeling* it's trying to hire for, not just the keywords. What problem is this team trying to solve? What does "success" look like to them in year one? The opening paragraph should speak directly to that.

### Step 2 — Select the strongest 2–3 resume anchors
Pick the achievements from the base resume that most directly answer the JD's core ask. These go in paragraph 2. Prioritize specificity and numbers over breadth.

### Step 3 — Find the personal connection
Identify any story from the base resume or personal statement that makes the JD's domain feel personal to James — not just a career move, but something he cares about. This goes in paragraph 3.

### Step 4 — Draft the four paragraphs

| Para | Purpose | Rules |
|------|---------|-------|
| **1 — Hook** | Why this company, why this role, why now | Opens with the company's mission or the JD's emotional core; positions James as someone already living this problem space. Never start with "I". |
| **2 — Proof** | 2–3 strongest resume anchors with metrics | Lead with the most relevant achievement. Weave in patents and/or Cornell certs naturally if they reinforce the JD's ask. End with a sentence that frames these as a *pattern*, not a list. |
| **3 — Personal connection** | Story that makes this domain personal | Draw from Analytiks, personal statement, or any detail James provides. Can name specific companies/products if James has confirmed them (e.g., Play Magnus). Close with what specifically draws James to *this company*. |
| **4 — Closing personal** | Relocation context + hobbies + growth mindset | Mention wife's medical residency in Massachusetts as the relocation driver. Include dogs (two). Weave in 2–3 hobbies from: skiing ⛷, cycling 🚴, golf ⛳, travel ✈. End on the growth/learning theme and express genuine excitement about this specific team. |

### Step 5 — Generate and preview
```bash
python generate_cover_letter.py
pdftoppm -jpeg -r 200 /mnt/user-data/outputs/<filename>.pdf preview
```
View `preview-1.jpg` before presenting. Confirm single page.

### Step 6 — Flag anything notable
If the JD asks for something James explicitly can't claim (e.g., B2B SaaS sales experience, specific tech stack), note it to James — don't paper over it in the letter.

---

## 2. Design system (mirrors resume exactly)

### Page
- US Letter
- Margins: left/right **0.65"**, top/bottom **0.55"**

### Colors
| Token | Hex | Used for |
|-------|-----|----------|
| `NAVY` | `#1B2A4A` | Name header, signature name |
| `CHARCOAL` | `#2D3436` | All body text, date, recipient block |
| `ACCENT` | `#2C5F8A` | Title subtitle, hyperlinks |
| `LIGHT` | `#A3BAC3` | Divider line under header |

### Typography
- **Name**: Helvetica-Bold 18pt NAVY, centered, leading 20
- **Title subtitle**: Helvetica 10pt ACCENT, centered
- **Contact header**: Helvetica 8.5pt CHARCOAL, centered, with `<a href>` hyperlinks in ACCENT
- **Date / recipient**: Helvetica 9pt CHARCOAL, left-aligned
- **Salutation**: Helvetica 9.5pt CHARCOAL, left-aligned
- **Body paragraphs**: Helvetica 9.5pt CHARCOAL, justified, leading 14, spaceAfter 7
- **Closing / signature name**: Helvetica-Bold 10pt NAVY (name), Helvetica 9.5pt CHARCOAL (closing word)
- **Signature contact line**: Helvetica 8.5pt CHARCOAL with ACCENT hyperlinks

### Header
Identical to resume: Name → Title → Contact → LIGHT divider (0.5pt, full width).

---

## 3. Locked personal details

These rotate in naturally where relevant — do not force all of them into every letter:

- **Relocation reason**: Wife beginning medical residency in Massachusetts
- **Pets**: Two dogs (unnamed in letters)
- **Hobbies**: Skiing, cycling, golf, travel
- **Growth signals**: 3 promotions in 3 years at Spectrum; Spectrum's highest award (top 30 of 7,500+ employees); 3 Cornell business certifications; 5 patents filed (2 granted)
- **Named client**: Play Magnus (chess strategy app, Analytiks era) — use when gaming/consumer app/SMB retention angle is relevant
- **Sign-off**: Always "Thanks," — no alternatives

---

## 4. Canonical template — `generate_cover_letter.py`

Copy this file per application, edit only `COVER_LETTER_DATA`, then generate.

```python
"""
James Simonelli — Cover Letter Generator (canonical template)
Single-page, matched-resume header, ReportLab PDF
RULE: All claims must be traceable to base resume, personal statement,
      or information James has confirmed directly.
Usage: edit COVER_LETTER_DATA only; do not touch styles or layout.
"""

from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable
from reportlab.lib import colors

# ─────────────────────────────────────────────
# COVER_LETTER_DATA — ONLY EDIT THIS BLOCK PER JOB
# ─────────────────────────────────────────────
COVER_LETTER_DATA = {
    "date":         "April 20, 2026",          # Update per application
    "company":      "Company Name",
    "company_city": "City, ST",
    "salutation":   "To the Hiring Team,",     # Change if hiring manager name is known

    # Four paragraphs — see SKILL.md §1 for what each should contain
    "paragraphs": [
        # Para 1 — Hook: why this company/role/moment. Don't start with "I".
        "PLACEHOLDER — hook paragraph.",

        # Para 2 — Proof: 2-3 resume anchors + patents/certs if relevant.
        "PLACEHOLDER — proof paragraph.",

        # Para 3 — Personal connection: story that makes this domain personal.
        "PLACEHOLDER — personal connection paragraph.",

        # Para 4 — Closing: relocation, dogs, hobbies, growth mindset.
        "PLACEHOLDER — closing personal paragraph.",
    ],

    "closing": "Thanks",
}

# ─────────────────────────────────────────────
# STYLES — DO NOT EDIT
# ─────────────────────────────────────────────
NAVY     = colors.HexColor("#1B2A4A")
CHARCOAL = colors.HexColor("#2D3436")
ACCENT   = colors.HexColor("#2C5F8A")
LIGHT    = colors.HexColor("#A3BAC3")


def build_styles():
    return {
        "name_hdr":    ParagraphStyle("name_hdr",    fontName="Helvetica-Bold", fontSize=18,
                                      textColor=NAVY,     spaceAfter=1, alignment=TA_CENTER, leading=20),
        "title_hdr":   ParagraphStyle("title_hdr",   fontName="Helvetica",      fontSize=10,
                                      textColor=ACCENT,   spaceAfter=1, alignment=TA_CENTER, leading=12),
        "contact_hdr": ParagraphStyle("contact_hdr", fontName="Helvetica",      fontSize=8.5,
                                      textColor=CHARCOAL, spaceAfter=0, alignment=TA_CENTER, leading=11),
        "date":        ParagraphStyle("date",        fontName="Helvetica",      fontSize=9,
                                      textColor=CHARCOAL, spaceAfter=2, alignment=TA_LEFT,   leading=12),
        "recipient":   ParagraphStyle("recipient",   fontName="Helvetica",      fontSize=9,
                                      textColor=CHARCOAL, spaceAfter=1, alignment=TA_LEFT,   leading=13),
        "salutation":  ParagraphStyle("salutation",  fontName="Helvetica",      fontSize=9.5,
                                      textColor=CHARCOAL, spaceAfter=6, alignment=TA_LEFT,   leading=13),
        "body":        ParagraphStyle("body",        fontName="Helvetica",      fontSize=9.5,
                                      textColor=CHARCOAL, spaceAfter=7, alignment=TA_JUSTIFY, leading=14),
        "closing":     ParagraphStyle("closing",     fontName="Helvetica",      fontSize=9.5,
                                      textColor=CHARCOAL, spaceAfter=2, alignment=TA_LEFT,   leading=14),
        "sig_name":    ParagraphStyle("sig_name",    fontName="Helvetica-Bold", fontSize=10,
                                      textColor=NAVY,     spaceAfter=1, alignment=TA_LEFT,   leading=13),
        "sig_contact": ParagraphStyle("sig_contact", fontName="Helvetica",      fontSize=8.5,
                                      textColor=CHARCOAL, alignment=TA_LEFT,                 leading=11),
    }


def divider():
    return HRFlowable(width="100%", thickness=0.5, color=LIGHT, spaceBefore=3, spaceAfter=8)


def build_cover_letter(output_path):
    doc = SimpleDocTemplate(
        output_path, pagesize=letter,
        leftMargin=0.65 * inch, rightMargin=0.65 * inch,
        topMargin=0.55 * inch,  bottomMargin=0.55 * inch,
    )
    styles = build_styles()
    d = COVER_LETTER_DATA
    story = []

    # ── Header (mirrors resume) ──
    story.append(Paragraph("James Simonelli", styles["name_hdr"]))
    story.append(Paragraph("Principal Product Manager | Mobile, AI &amp; SaaS Growth",
                            styles["title_hdr"]))
    story.append(Paragraph(
        '925-953-3894  ·  '
        '<a href="mailto:James.Simonelli@outlook.com" color="#2C5F8A">James.Simonelli@outlook.com</a>'
        '  ·  '
        '<a href="https://www.linkedin.com/in/james-simonelli-86477a157/" color="#2C5F8A">LinkedIn</a>',
        styles["contact_hdr"]
    ))
    story.append(divider())

    # ── Date + recipient ──
    story.append(Paragraph(d["date"], styles["date"]))
    story.append(Paragraph("Hiring Team", styles["recipient"]))
    story.append(Paragraph(d["company"],  styles["recipient"]))
    story.append(Paragraph(d["company_city"],
                            ParagraphStyle("rec_last", fontName="Helvetica", fontSize=9,
                                           textColor=CHARCOAL, spaceAfter=10, leading=13)))

    # ── Salutation ──
    story.append(Paragraph(d["salutation"], styles["salutation"]))

    # ── Body paragraphs ──
    for para in d["paragraphs"]:
        story.append(Paragraph(para, styles["body"]))

    # ── Sign-off ──
    story.append(Spacer(1, 4))
    story.append(Paragraph(f"{d['closing']},", styles["closing"]))
    story.append(Paragraph("James Simonelli",  styles["sig_name"]))
    story.append(Paragraph(
        '925-953-3894  ·  '
        '<a href="mailto:James.Simonelli@outlook.com" color="#2C5F8A">James.Simonelli@outlook.com</a>'
        '  ·  '
        '<a href="https://www.linkedin.com/in/james-simonelli-86477a157/" color="#2C5F8A">LinkedIn</a>',
        styles["sig_contact"]
    ))

    doc.build(story)
    print(f"✅ Cover letter written to {output_path}")


if __name__ == "__main__":
    # Rename per application: James_Simonelli_CoverLetter_<Company>.pdf
    build_cover_letter("/mnt/user-data/outputs/James_Simonelli_CoverLetter.pdf")
```

---

## 5. Related files in the Job Search project

- `resume_generator/SKILL.md` — resume skill; always runs alongside this one
- `SESSION_CONTEXT.md` — full design-decision history and open items
- `James_Simonelli_Product_Resume.pdf` — base resume (content source of truth)
- `Professional_Personal_Statement.docx` — narrative voice and supplementary context
