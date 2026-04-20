"""
James Simonelli — Resume Generator (canonical template)
ATS-optimized, single-column, ReportLab PDF
RULE: Only content explicitly present in the base resume may be used.
Usage: edit RESUME_DATA only; do not touch styles or layout.
"""

from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable, Table, TableStyle
from reportlab.lib import colors

# ─────────────────────────────────────────────
# RESUME_DATA — only edit this block per job
# ─────────────────────────────────────────────
RESUME_DATA = {
    "name": "James Simonelli",
    "title": "Principal Product Manager | Mobile, AI & SaaS Growth",
    "contact": '925-953-3894  |  <a href="mailto:James.Simonelli@outlook.com" color="#2C5F8A">James.Simonelli@outlook.com</a>  |  <a href="https://www.linkedin.com/in/james-simonelli-86477a157/" color="#2C5F8A">LinkedIn</a>',

    "experience": [
        {
            "company": "SPECTRUM",
            "role": "PRINCIPAL PRODUCT MANAGER",
            "dates": "JUL 2022 – PRESENT",
            "bullets": [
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
        "For the humans who made it this far: I also debug on skis, prototype on bikes, iterate on golf courses, and keep a backlog of good books by the nightstand.",
    ],
}

# ─────────────────────────────────────────────
# STYLES
# ─────────────────────────────────────────────
NAVY    = colors.HexColor("#1B2A4A")
CHARCOAL= colors.HexColor("#2D3436")
ACCENT  = colors.HexColor("#2C5F8A")
LIGHT   = colors.HexColor("#A3BAC3")
WHITE   = colors.white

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
        # "•" at 14pt, text + all body content aligned at 22pt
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
    """ATS-safe invisible 2-col table: role left, dates right."""
    left = Paragraph(f"{company} — {role}", styles["role"])
    right = Paragraph(dates, ParagraphStyle("dates_r", fontName="Helvetica", fontSize=8.5,
                                            textColor=LIGHT, alignment=1, leading=11))  # right align
    t = Table([[left, right]], colWidths=[4.9*inch, 2.3*inch], hAlign='LEFT')
    t.setStyle(TableStyle([
        ("VALIGN", (0,0), (-1,-1), "TOP"),
        ("LEFTPADDING", (0,0), (-1,-1), 0),
        ("RIGHTPADDING", (0,0), (-1,-1), 0),
        ("TOPPADDING", (0,0), (-1,-1), 0),
        ("BOTTOMPADDING", (0,0), (-1,-1), 2),
    ]))
    return t


def build_resume(output_path):
    doc = SimpleDocTemplate(
        output_path,
        pagesize=letter,
        leftMargin=0.65*inch,
        rightMargin=0.65*inch,
        topMargin=0.55*inch,
        bottomMargin=0.55*inch,
    )
    styles = build_styles()
    story = []
    d = RESUME_DATA

    # ── Header ──
    story.append(Paragraph(d["name"], styles["name"]))
    story.append(Paragraph(d["title"], styles["title"]))
    story.append(Paragraph(d["contact"], styles["contact"]))

    # ── Experience ──
    story += section_header("Experience", styles)
    for job in d["experience"]:
        story.append(build_company_row(job["company"], job["role"], job["dates"], styles))
        for b in job["bullets"]:
            story.append(Paragraph(f"• {b}", styles["bullet"]))
        story.append(Spacer(1, 2))

    # ── Skills ──
    story += section_header("Skills", styles)
    for cat, body in d["skills"]:
        story.append(Paragraph(cat, styles["skill_cat"]))
        story.append(Paragraph(f"• {body}", styles["skill_body"]))

    # ── Education ──
    story += section_header("Education", styles)
    edu = d["education"]
    story.append(Paragraph(edu["degree"], styles["edu_school"]))
    story.append(Paragraph(f"• {edu['minor']}", styles["edu_detail"]))
    story.append(Paragraph(f"• {edu['school']}  |  {edu['dates']}", styles["edu_detail"]))

    # ── Certifications & Patents ──
    story += section_header("Certifications & Patents", styles)
    for c in d["certifications"]:
        story.append(Paragraph(f"• {c}", styles["cert"]))

    doc.build(story)
    print(f"✅ Resume written to {output_path}")


if __name__ == "__main__":
    # Rename output per application: James_Simonelli_<Company>.pdf
    build_resume("/mnt/user-data/outputs/James_Simonelli_Resume.pdf")
