---
name: resume_generator
description: "James Simonelli's canonical resume generator. Always use this skill whenever creating, tailoring, or modifying James's resume for any job application or general distribution (LinkedIn, recruiters, etc.). Covers the locked design system (colors, typography, spacing rhythm, layout), the per-application tailoring workflow, and the generation script. Read this BEFORE editing or producing any resume PDF or DOCX."
---

# James Simonelli — Resume Design System

This skill is the locked-in canonical design system for James's resume. Every resume produced — general LinkedIn version or tailored per-JD — follows these rules. Pair this with `SESSION_CONTEXT_Jobsearch.md` (content rules, anti-overstatement, factual ground truth) when producing application-specific resumes.

**Edit only the `RESUME_DATA` dict in `generate_resume.py`. Never modify styles, layout, or spacing constants.**

---

## Page

- Letter size (8.5" × 11")
- Margins: left/right 0.65", top/bottom 0.55"

---

## Color Palette

| Token | Hex | Used for |
|-------|-----|----------|
| `NAVY` | `#1B2A4A` | Name, section headers (EXPERIENCE, SKILLS, etc.) |
| `CHARCOAL` | `#2D3436` | Body text, bold role/company/skill-category headers |
| `ACCENT` | `#2C5F8A` | Title subtitle, hyperlinks (email, LinkedIn) |
| `LIGHT` | `#A3BAC3` | Right-aligned dates, divider lines |

Section headers (9pt) render slightly less saturated than the name (18pt) at the same hex — optical, not a bug. Don't "fix" it.

---

## Typography

| Element | Font | Size | Color | Notes |
|---------|------|------|-------|-------|
| Name | Helvetica-Bold | 18pt | NAVY | Centered, leading 20 |
| Title (subtitle) | Helvetica | 10pt | ACCENT | Centered |
| Contact | Helvetica | 8.5pt | CHARCOAL | Centered; email + LinkedIn as `<a href>` in ACCENT |
| Section header | Helvetica-Bold | 9pt | NAVY | EXPERIENCE / SKILLS / EDUCATION / CERTIFICATIONS & PATENTS |
| Role/company + skill category | Helvetica-Bold | 9pt | CHARCOAL | Same font/size — deliberate parity |
| Body | Helvetica | 8.5pt | CHARCOAL | Leading 11 |
| Dates (right col) | Helvetica | 8.5pt | LIGHT | Right-aligned in company row |

**DOCX variant:** Swap Helvetica → Calibri (Windows-native, ATS-safe across Workday, Greenhouse, Lever, iCIMS, Taleo). All other tokens identical.

---

## Spacing Rhythm — UNIFIED 7pt RULE

**Every sub-header (and the title subtitle) sits 7pt below the preceding element.** This is the single rhythm rule applied throughout the document:

| Element | spaceBefore | Notes |
|---------|-------------|-------|
| Title (subtitle under name) | **7** | Creates breathing room between name and title |
| Section header (EXPERIENCE, SKILLS, etc.) | 7 | `spaceAfter=2` |
| Role/company row | **7 (always, including first row in section)** | No more "first=True" override |
| Skill category | 7 | `spaceAfter=1` |
| Education degree row | 7 | Same `make_company_row` mechanism |
| Cert section content | 7 (via `Spacer(1, 5)` after section header) | First cert bullet needs explicit spacer because `cert_body` style doesn't carry `spaceBefore` |
| Bullets within a section | `spaceAfter=1` only | Tight rhythm inside content blocks |

**Header rhythm:** Name `spaceAfter=1`, Title `spaceBefore=7, spaceAfter=1`, Contact `spaceAfter=4`. No horizontal rule between contact and first section header — the spacing carries the structure.

---

## Bullet System — THE ONE TRUE INDENT

Applied to Experience, Skills, Education, and Certifications:

```python
ParagraphStyle(..., leftIndent=19, firstLineIndent=-5, spaceAfter=1, leading=11, ...)
```

Yields "•" at 14pt (~0.2") from left margin, with text on first line and wrapped continuation lines both at ~19pt → clean vertical edge.

**Why 19/-5:** at Helvetica 8.5pt, "• " is ~5pt wide. Any `leftIndent` > 19 creates visible misalignment on wrapped lines. Do not change without remeasuring character widths.

---

## Company Row (Role + Dates)

- Two-column `Table`: left col 4.9", right col 2.3"
- **Must set `hAlign='LEFT'`** — otherwise ReportLab centers the table, creating a ~0.35" phantom left indent misaligning role headers vs. paragraph-based section headers
- LEFTPADDING / RIGHTPADDING = 0 on all cells
- Dates right-aligned in their cell
- `spaceBefore=7` always (including first row in a section)

---

## PDF Metadata (REQUIRED on every build)

```python
SimpleDocTemplate(
    ...,
    title="James Simonelli — Resume",
    author="James Simonelli",
    subject="Product Management Resume",
    creator="James Simonelli",
)
```

Without this, the PDF header reads "Anonymous" in viewers and ATS systems.

---

## Per-Application Tailoring Workflow

The skill works by editing **only** the `RESUME_DATA` dict at the top of `generate_resume.py`. Styles and layout are locked.

For each JD:

1. Read JD carefully. Identify 3–5 keywords/frames that genuinely match base-resume content. Don't force misses.
2. Cross-check against the anti-overstatement rules in `SESSION_CONTEXT_Jobsearch.md`. If a JD keyword would tempt overstatement, find a different angle or call out the gap in the cover letter.
3. Copy `generate_resume.py` → `generate_resume_<company>.py`.
4. Edit only the `RESUME_DATA` dict:
   - Reorder Spectrum bullets to lead with the strongest match
   - Adjust title subtitle to surface the JD's keyword tier (e.g., "Mobile, AI & SaaS Growth"; "AI, Platforms & 0→1 Consumer Products"; "AI, Platforms & Consumer Products" for general/LinkedIn use)
   - Re-prioritize/rename skill categories per the rules in SESSION_CONTEXT
   - Rotate the fourth clause in the fun bullet
5. Generate + preview: `python script.py && pdftoppm -jpeg -r 200 <pdf> preview`
6. Run the one-pass QA checklist (see below).
7. Flag honest gaps to James before delivery.

---

## One-Pass QA Checklist

- [ ] Single page?
- [ ] All bullet dots at same x?
- [ ] No "orphan" wrapped word you can eliminate by tightening?
- [ ] LinkedIn + email hyperlinks render in ACCENT blue?
- [ ] Patent count = 6 filed, 2 granted?
- [ ] Connection Manager NOT claimed as 0→1?
- [ ] AI agent framed as Phase 1 development / business case projection?
- [ ] Smart home framed with leading indicator + addressable market (not delivered across 8M)?
- [ ] Exactly 4 skill categories (per SESSION_CONTEXT rules)?
- [ ] No skills outside the source pool (per SESSION_CONTEXT)?
- [ ] **7pt rhythm consistent** — title under name, every section→first-row, certifications→first cert?
- [ ] PDF metadata set (title, author, subject, creator)?
- [ ] Fun bullet present, fourth clause rotated for this application?

---

## Generation Steps

```bash
# 1. Copy canonical
cp generate_resume.py generate_resume_<company>.py

# 2. Edit RESUME_DATA dict only

# 3. Generate
python generate_resume_<company>.py

# 4. Visual QA
pdftoppm -jpeg -r 200 James_Simonelli_Resume.pdf preview

# 5. Inspect preview-1.jpg before delivery
```
