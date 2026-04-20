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

NAVY     = colors.HexColor("#1B2A4A")
CHARCOAL = colors.HexColor("#2D3436")
ACCENT   = colors.HexColor("#2C5F8A")
LIGHT    = colors.HexColor("#A3BAC3")

BODY = [
    ("date", "April 20, 2026"),
    ("recipient", "Hiring Team\nConstant Contact\nBoston, MA"),
    ("salutation", "To the Hiring Team,"),
    ("para", (
        "I'll be honest — when I read through your job description, I didn't feel like I was "
        "reading a wishlist. I felt like I was reading a description of the last four years of my career. "
        "Mobile-first product development, AI-enabled PDLC, rapid experimentation, leading through influence, "
        "championing small business owners — I've been living in this space at Spectrum, and I'm ready to "
        "bring that experience somewhere it can compound."
    )),
    ("para", (
        "At Spectrum, I've led product end-to-end across a mobile app serving 4M+ devices "
        "($11.7M in annualized cost savings), an AI-driven network intelligence agent that generated "
        "$500K+ in savings and laid the foundation for a $50M+ projected ARR premium bundle, and a "
        "smart home product line I built from inception that extended customer lifetime value by six months "
        "across 8M homes. Along the way I've filed 5 patents — two granted — in edge AI and IoT "
        "connectivity, and completed three Cornell business certifications alongside my AI product "
        "management work. I don't say any of this to rattle off a list; I say it because every one of "
        "those efforts started with a customer problem and a strong hypothesis, which is exactly the "
        "operating model your job description describes."
    )),
    ("para", (
        "The SMB thread matters to me personally. Early in my career at Analytiks, I worked directly "
        "with the CPO of Play Magnus — a chess strategy app competing in the same space as Chess.com — "
        "just the two of us and their engineering team — to instrument their "
        "product, understand why users were leaving, and ship three targeted feature releases that reduced "
        "churn by 12% in 90 days. Watching a resource-constrained team gain that kind of traction was the "
        "moment I became a product manager for real. I've carried that empathy for smaller operators into "
        "every role since, and the chance to work on tools that give SMBs a genuine competitive edge is a "
        "big part of what draws me to Constant Contact specifically."
    )),
    ("para", (
        "On the personal side: my wife is beginning her medical residency in Massachusetts this fall, "
        "which is what's driving my search right now. Our two dogs are less opinionated about the move. "
        "When I'm not building products, you'll find me on skis, a bike, or a golf course — or somewhere "
        "in the world I haven't been yet. I'm someone who genuinely can't stop learning, and I'm looking "
        "for a team that feels the same way. From what I've read about Constant Contact's culture and this "
        "year's AI ambitions, I think I've found it."
    )),
    ("closing", "Thanks,"),
    ("name", "James Simonelli"),
    ("contact", '925-953-3894  ·  <a href="mailto:James.Simonelli@outlook.com" color="#2C5F8A">James.Simonelli@outlook.com</a>  ·  <a href="https://www.linkedin.com/in/james-simonelli-86477a157/" color="#2C5F8A">LinkedIn</a>'),
]


def build_styles():
    return {
        "name_header": ParagraphStyle("name_header", fontName="Helvetica-Bold", fontSize=18,
                                      textColor=NAVY, spaceAfter=1, alignment=TA_CENTER, leading=20),
        "title_header": ParagraphStyle("title_header", fontName="Helvetica", fontSize=10,
                                       textColor=ACCENT, spaceAfter=1, alignment=TA_CENTER, leading=12),
        "contact_header": ParagraphStyle("contact_header", fontName="Helvetica", fontSize=8.5,
                                         textColor=CHARCOAL, spaceAfter=0, alignment=TA_CENTER, leading=11),
        "date": ParagraphStyle("date", fontName="Helvetica", fontSize=9,
                               textColor=CHARCOAL, spaceAfter=4, alignment=TA_LEFT, leading=12),
        "recipient": ParagraphStyle("recipient", fontName="Helvetica", fontSize=9,
                                    textColor=CHARCOAL, spaceAfter=8, alignment=TA_LEFT, leading=13),
        "salutation": ParagraphStyle("salutation", fontName="Helvetica", fontSize=9.5,
                                     textColor=CHARCOAL, spaceAfter=6, alignment=TA_LEFT, leading=13),
        "body": ParagraphStyle("body", fontName="Helvetica", fontSize=9.5,
                               textColor=CHARCOAL, spaceAfter=7, alignment=TA_JUSTIFY, leading=14),
        "closing": ParagraphStyle("closing", fontName="Helvetica", fontSize=9.5,
                                  textColor=CHARCOAL, spaceAfter=2, alignment=TA_LEFT, leading=14),
        "sig_name": ParagraphStyle("sig_name", fontName="Helvetica-Bold", fontSize=10,
                                   textColor=NAVY, spaceAfter=1, alignment=TA_LEFT, leading=13),
        "sig_contact": ParagraphStyle("sig_contact", fontName="Helvetica", fontSize=8.5,
                                      textColor=CHARCOAL, alignment=TA_LEFT, leading=11),
    }


def divider():
    return HRFlowable(width="100%", thickness=0.5, color=LIGHT, spaceBefore=3, spaceAfter=8)


def build_cover_letter(output_path):
    doc = SimpleDocTemplate(
        output_path, pagesize=letter,
        leftMargin=0.65 * inch, rightMargin=0.65 * inch,
        topMargin=0.55 * inch, bottomMargin=0.55 * inch,
    )
    styles = build_styles()
    story = []

    # ── Matched header ──
    story.append(Paragraph("James Simonelli", styles["name_header"]))
    story.append(Paragraph("Principal Product Manager | Mobile, AI &amp; SaaS Growth", styles["title_header"]))
    story.append(Paragraph(
        '925-953-3894  ·  <a href="mailto:James.Simonelli@outlook.com" color="#2C5F8A">James.Simonelli@outlook.com</a>  ·  <a href="https://www.linkedin.com/in/james-simonelli-86477a157/" color="#2C5F8A">LinkedIn</a>',
        styles["contact_header"]
    ))
    story.append(divider())

    # ── Body ──
    for kind, text in BODY:
        if kind == "date":
            story.append(Paragraph(text, styles["date"]))
        elif kind == "recipient":
            for line in text.split("\n"):
                story.append(Paragraph(line, styles["recipient"]))
                story[-1].style = ParagraphStyle("rec_inner", fontName="Helvetica", fontSize=9,
                                                  textColor=CHARCOAL, spaceAfter=1, leading=13)
            story[-1].style = ParagraphStyle("rec_last", fontName="Helvetica", fontSize=9,
                                              textColor=CHARCOAL, spaceAfter=10, leading=13)
        elif kind == "salutation":
            story.append(Paragraph(text, styles["salutation"]))
        elif kind == "para":
            story.append(Paragraph(text, styles["body"]))
        elif kind == "closing":
            story.append(Spacer(1, 4))
            story.append(Paragraph(text, styles["closing"]))
        elif kind == "name":
            story.append(Paragraph(text, styles["sig_name"]))
        elif kind == "contact":
            story.append(Paragraph(text, styles["sig_contact"]))

    doc.build(story)
    print(f"✅ Cover letter written to {output_path}")


if __name__ == "__main__":
    # Rename per application: James_Simonelli_CoverLetter_<Company>.pdf
    build_cover_letter("/mnt/user-data/outputs/James_Simonelli_CoverLetter.pdf")
