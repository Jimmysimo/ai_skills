"""
James Simonelli — Canonical Resume Generator
Locked design system per resume_generator/SKILL.md.
Per-application use: copy this file, edit ONLY the RESUME_DATA dict below.
Never modify styles, layout, or spacing constants.
"""

from reportlab.lib.pagesizes import LETTER
from reportlab.lib.units import inch
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether
)

# ---------- DESIGN TOKENS (LOCKED — DO NOT EDIT) ----------
NAVY = HexColor("#1B2A4A")
CHARCOAL = HexColor("#2D3436")
ACCENT = HexColor("#2C5F8A")
LIGHT = HexColor("#A3BAC3")

# ---------- RESUME DATA (EDIT ONLY THIS BLOCK) ----------
RESUME_DATA = {
    "name": "James Simonelli",
    "title": "Principal Product Manager  |  AI, Platforms & Consumer Products",
    "contact": '925-953-3894  |  <a href="mailto:James.Simonelli@outlook.com" color="#2C5F8A">James.Simonelli@outlook.com</a>  |  <a href="https://www.linkedin.com/in/james-simonelli-86477a157/" color="#2C5F8A">LinkedIn</a>',

    "experience": [
        {
            "company": "SPECTRUM",
            "role": "PRINCIPAL PRODUCT MANAGER",
            "dates": "JUL 2022 – PRESENT",
            "bullets": [
                "Defined product strategy and led development of an AI-driven traffic manager on Spectrum's Wi-Fi platform (18M+ users); business case projects $500K+ savings and a $50M+ ARR premium broadband bundle.",
                "Led launch of Spectrum's next-gen mobile app, extending wireless network access to 4M+ devices and driving $11.7M in annualized cost savings via streamlined onboarding and customer activation.",
                "Built Spectrum's smart home product line 0→1, defined product strategy, launched multiple feature sets, and began roll-out of new smart home network; generated $4.9M annually in cost savings and modeled to improve CLV by 6 months across market.",
                "Launched a 3rd-party developer platform exposing Spectrum's ISP capabilities via APIs to partners, enabling reusable integrations across residential and apartment-business segments and opening a new B2B revenue stream for Charter.",
                "Manages 1 direct report on the product side and leads 3 cross-functional engineering teams (20+ engineers), setting priorities, driving outcome-driven planning, and aligning senior stakeholders across product, engineering, design, and operations.",
            ],
        },
        {
            "company": "ANALYTIKS",
            "role": "PRODUCT CONSULTANT",
            "dates": "JUL 2021 – JUL 2022",
            "bullets": [
                "Partnered directly with a mobile app startup's CPO to drive product decisions through internal data analysis, customer interviews, and market research, delivering 3 feature releases that reduced app churn by 12% in the first 3 months.",
                "Developed product requirements, user stories, and go-to-market strategy for a data product supporting digital marketing and content performance for SMB and growth-stage tech clients, driving a 25% increase in CSAT.",
                "Spearheaded the creation of dashboards and data insights using Python, SQL, &amp; Tableau, enabling multiple product teams to measure, optimize, and iterate on digital campaigns, contributing to $12M in annual revenue growth.",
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
        ("AI Product Strategy &amp; Workflows",
         "LLM-based workflows (Claude, ChatGPT, Gemini), agentic processes, AI model evaluation, and rapid prototyping with Cursor, Kiro, Figma, and GitHub Copilot"),
        ("Strategy &amp; Commercial Growth",
         "Product vision, roadmap creation, and outcome-driven planning; go-to-market strategy, churn and CLV ownership, and senior stakeholder alignment"),
        ("Analytics &amp; 0→1 Product Development",
         "SQL, Python, Tableau, Power BI, behavioral analytics, and product experimentation; multi-tenant API design, partner integrations, 0→1 discovery, in-market pilots, and scaling from prototype to production"),
        ("Cross-Functional Leadership",
         "Agile product development (Scrum, Kanban, hybrid), backlog management, sprint planning, mentoring PMs, Jira, Asana, &amp; Trello"),
    ],

    "education": {
        "degree": "Bachelor of Science — Biochemistry",
        "minor": "Minor: Business Administration",
        "school": "University of Denver",
        "dates": "SEP 2016 – JUN 2020",
    },

    "certifications": [
        "Cornell University — 3&times; Business Certifications (6-month programs)",
        "AI Product Management &amp; AWS Practitioner Certifications",
        "6 Patents Filed (2 Granted) — Edge AI &amp; IoT Connectivity, Spectrum/Charter Communications",
        "For the humans: I debug on skis, prototype on bikes, iterate on golf courses, and chef meals as good as my products.",
    ],
}

# ---------- STYLES (LOCKED) ----------
styles = {
    "name": ParagraphStyle("name", fontName="Helvetica-Bold", fontSize=18,
                           textColor=NAVY, alignment=TA_CENTER, leading=20, spaceAfter=1),
    "title": ParagraphStyle("title", fontName="Helvetica", fontSize=10,
                            textColor=ACCENT, alignment=TA_CENTER, leading=12,
                            spaceBefore=7, spaceAfter=1),
    "contact": ParagraphStyle("contact", fontName="Helvetica", fontSize=8.5,
                              textColor=CHARCOAL, alignment=TA_CENTER, leading=11, spaceAfter=4),
    "section": ParagraphStyle("section", fontName="Helvetica-Bold", fontSize=9,
                              textColor=NAVY, alignment=TA_LEFT, leading=11,
                              spaceBefore=7, spaceAfter=2),
    "role_left": ParagraphStyle("role_left", fontName="Helvetica-Bold", fontSize=9,
                                textColor=CHARCOAL, alignment=TA_LEFT, leading=11),
    "role_right": ParagraphStyle("role_right", fontName="Helvetica", fontSize=8.5,
                                 textColor=LIGHT, alignment=TA_RIGHT, leading=11),
    "bullet": ParagraphStyle("bullet", fontName="Helvetica", fontSize=8.5,
                             textColor=CHARCOAL, alignment=TA_LEFT, leading=11,
                             leftIndent=19, firstLineIndent=-5, spaceAfter=1),
    "skill_cat": ParagraphStyle("skill_cat", fontName="Helvetica-Bold", fontSize=9,
                                textColor=CHARCOAL, alignment=TA_LEFT, leading=11,
                                spaceBefore=7, spaceAfter=1),
    "skill_body": ParagraphStyle("skill_body", fontName="Helvetica", fontSize=8.5,
                                 textColor=CHARCOAL, alignment=TA_LEFT, leading=11,
                                 leftIndent=19, firstLineIndent=-5, spaceAfter=1),
    "edu_body": ParagraphStyle("edu_body", fontName="Helvetica", fontSize=8.5,
                               textColor=CHARCOAL, alignment=TA_LEFT, leading=11,
                               leftIndent=19, firstLineIndent=-5, spaceAfter=1),
    "cert_body": ParagraphStyle("cert_body", fontName="Helvetica", fontSize=8.5,
                                textColor=CHARCOAL, alignment=TA_LEFT, leading=11,
                                leftIndent=19, firstLineIndent=-5, spaceAfter=1),
}


def make_company_row(company, role, dates, first=False):
    """Two-col table for role/dates with hAlign='LEFT' to prevent phantom indent."""
    left = Paragraph(f"<b>{company}</b> &nbsp;|&nbsp; {role}", styles["role_left"])
    right = Paragraph(dates, styles["role_right"])
    t = Table([[left, right]], colWidths=[4.9 * inch, 2.3 * inch])
    t.setStyle(TableStyle([
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ]))
    t.hAlign = "LEFT"
    t.spaceBefore = 7
    return t


def build_story():
    s = []
    # Header
    s.append(Paragraph(RESUME_DATA["name"], styles["name"]))
    s.append(Paragraph(RESUME_DATA["title"], styles["title"]))
    s.append(Paragraph(RESUME_DATA["contact"], styles["contact"]))

    # Experience
    s.append(Paragraph("EXPERIENCE", styles["section"]))
    for i, job in enumerate(RESUME_DATA["experience"]):
        s.append(make_company_row(job["company"], job["role"], job["dates"], first=(i == 0)))
        for b in job["bullets"]:
            s.append(Paragraph(f"&bull;&nbsp;&nbsp;{b}", styles["bullet"]))

    # Skills
    s.append(Paragraph("SKILLS", styles["section"]))
    for cat, body in RESUME_DATA["skills"]:
        s.append(Paragraph(cat, styles["skill_cat"]))
        s.append(Paragraph(f"&bull;&nbsp;&nbsp;{body}", styles["skill_body"]))

    # Education
    s.append(Paragraph("EDUCATION", styles["section"]))
    edu = RESUME_DATA["education"]
    s.append(make_company_row(edu["school"], edu["degree"], edu["dates"], first=True))
    s.append(Paragraph(f"&bull;&nbsp;&nbsp;{edu['minor']}", styles["edu_body"]))

    # Certifications
    s.append(Paragraph("CERTIFICATIONS &amp; PATENTS", styles["section"]))
    s.append(Spacer(1, 5))
    for c in RESUME_DATA["certifications"]:
        s.append(Paragraph(f"&bull;&nbsp;&nbsp;{c}", styles["cert_body"]))

    return s


def build_pdf(path):
    doc = SimpleDocTemplate(
        path,
        pagesize=LETTER,
        leftMargin=0.65 * inch,
        rightMargin=0.65 * inch,
        topMargin=0.55 * inch,
        bottomMargin=0.55 * inch,
        title="James Simonelli — Resume",
        author="James Simonelli",
        subject="Product Management Resume",
        creator="James Simonelli",
    )
    doc.build(build_story())


if __name__ == "__main__":
    out = "/home/claude/James_Simonelli_Resume.pdf"
    build_pdf(out)
    print(f"Built: {out}")
