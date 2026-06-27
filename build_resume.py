#!/usr/bin/env python3
"""Build an ATS / AI-screening-friendly resume PDF (and a plain-text companion).

Design rules (per ATS best practice):
- Single column, reverse-chronological, linear reading order (NO tables, NO
  text boxes, NO sidebars, NO header/footer, NO images/icons).
- Black text on white, one standard sans-serif font (Helvetica == Arial-class),
  selectable real text so parsers extract it cleanly.
- The NAME line is *only* the name, so an Applicant Tracking System (ATS) does
  not mistake post-nominal credentials (FIA, CERA) for a surname.
- Degrees live under "Education"; professional qualifications live under
  "Certifications" — kept apart so the two don't get merged by a parser.
- Acronyms are spelled out at least once.

Edit the CONTENT below and re-run:  python build_resume.py
Outputs: Neelan_Pather_Resume.pdf  and  Neelan_Pather_Resume.txt
"""

from __future__ import annotations

from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    HRFlowable,
    ListFlowable,
    ListItem,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
)

# ── Contact details ───────────────────────────────────────────────────────────
# NOTE: update LINKEDIN with your real profile handle before sending.
NAME = "Neelan Pather"
TITLE = "Data Science Manager  |  Qualified Actuary (Generative AI &amp; Financial Services)"
LOCATION = "Johannesburg, South Africa"
PHONE = "+27 82 796 2719"
EMAIL = "neelan.pather@gmail.com"
GITHUB = "github.com/neeland"
LINKEDIN = "linkedin.com/in/neelan-pather"  # <-- TODO: confirm/replace handle

SUMMARY = (
    "Data Science Manager and qualified actuary (Fellow of the Institute and "
    "Faculty of Actuaries, FIA; Chartered Enterprise Risk Actuary, CERA) with "
    "14+ years in financial services. Specialises in Generative AI (Gen AI), "
    "applied machine learning, and financial risk modelling, leading delivery "
    "of production AI applications at scale across complex legacy insurance "
    "environments. Pairs technical depth in Python with a pragmatic grasp of "
    "the organisational change AI adoption requires. Currently driving "
    "Generative AI sales and servicing applications in short-term insurance."
)

# ── Key skills (grouped, using target-role terminology) ───────────────────────
SKILLS = [
    ("Programming &amp; Data", "Python, R, Java, Visual Basic for Applications (VBA), Excel"),
    (
        "Machine Learning &amp; Generative AI",
        "Applied Machine Learning, Generative AI (Gen AI), Large Language Model "
        "(LLM) applications, Automatic Speech Recognition (ASR), Predictive "
        "Maintenance / Digital Twin modelling",
    ),
    (
        "Actuarial &amp; Financial Risk",
        "Financial Risk Modelling, Actuarial Valuation, Prophet, Enterprise Risk "
        "Management, Market-Risk Hedging, Pricing",
    ),
    (
        "Leadership &amp; Delivery",
        "Technical Leadership, Data Science Team Management, Strategic Planning, "
        "Actuarial Consulting, Stakeholder Engagement",
    ),
]

# ── Work experience (reverse chronological) ───────────────────────────────────
EXPERIENCE = [
    {
        "title": "Data Science Manager",
        "org": "Old Mutual Insure, Johannesburg",
        "dates": "Oct 2024 – Present",
        "focus": "Generative AI Sales &amp; Servicing Applications Manager",
        "bullets": [
            "Lead delivery of Generative AI (Gen AI) applications at scale across "
            "a complex legacy short-term insurance environment.",
            "Built end-to-end quote automation for Personal and Commercial Lines.",
            "Delivered a bulk book take-on workflow to streamline large-scale "
            "policy onboarding.",
            "Produced market pricing insights to inform underwriting and pricing "
            "decisions.",
        ],
    },
    {
        "title": "Data Science Manager (Consulting)",
        "org": "Analytix Engine, Johannesburg",
        "dates": "Nov 2022 – Oct 2024",
        "focus": "Consulting Manager — Insurance &amp; Banking",
        "bullets": [
            "Managed data science specialist projects across insurance and "
            "banking clients as consulting manager.",
            "Developed bespoke Python-based tools that enhanced customer "
            "acquisition, pricing, cross-selling, and retention strategies.",
        ],
    },
    {
        "title": "Data Scientist",
        "org": "Elucidate AI, Johannesburg",
        "dates": "Jan 2022 – Oct 2022",
        "focus": "Research &amp; Development",
        "bullets": [
            "Developed an Automatic Speech Recognition (ASR) system.",
            "Built airtime-credit analytics models.",
        ],
    },
    {
        "title": "Machine Learning Engineer",
        "org": "Kriterion AI, Johannesburg",
        "dates": "Jun 2021 – Dec 2021",
        "focus": "Product Development",
        "bullets": [
            "Developed a digital-twin predictive-maintenance system using "
            "generative AI.",
        ],
    },
    {
        "title": "Actuarial Specialist — Complex Risk Products Valuation Analytics",
        "org": "Liberty, Johannesburg",
        "dates": "Jan 2016 – Jan 2019",
        "focus": "Valuations Actuary",
        "bullets": [
            "Owned quantification of approximately R7 billion of in-force "
            "liability.",
            "Hedged earnings against market risk.",
            "Led migration of valuation to a yield-curve basis across all risk "
            "products, engaging group-wide stakeholders on an approximately "
            "R300 million reserving impact and developing operational and "
            "market-risk controls.",
            "Assessed valuation model-change impacts, including notable work on "
            "an Income Protection extended-formula Prophet model — among the "
            "most complex parts of the group valuation model, involving "
            "simultaneous modelling and assumption change.",
        ],
    },
    {
        "title": "Actuarial Specialist — Complex Risk Product Development",
        "org": "Liberty, Johannesburg",
        "dates": "Aug 2010 – Dec 2015",
        "focus": "",
        "bullets": [
            "Implemented an as-and-when commission solution for the Lifestyle "
            "Protector product.",
            "Redeveloped the valuation model and profit-tested proposed changes.",
            "Served as the complex risk product quote-model expert.",
        ],
    },
]

# ── Education (degrees only) ──────────────────────────────────────────────────
EDUCATION = [
    {
        "title": "Master of Science (MSc), Computer Science",
        "org": "University of the Witwatersrand, Johannesburg",
        "dates": "Dec 2022",
        "note": "Dissertation: Exploring latent regularisation bias in "
        "disentangled representation learning.",
    },
    {
        "title": "Bachelor of Business Science (BBusSci), Actuarial Science &amp; "
        "Quantitative Finance",
        "org": "University of Cape Town, Cape Town",
        "dates": "Dec 2009",
        "note": "",
    },
]

# ── Certifications (professional qualifications — kept separate from degrees) ──
CERTIFICATIONS = [
    {
        "title": "Fellow of the Institute and Faculty of Actuaries (FIA), UK — "
        "Life Insurance",
        "org": "Institute and Faculty of Actuaries",
        "dates": "Dec 2018",
    },
    {
        "title": "Chartered Enterprise Risk Actuary (CERA)",
        "org": "CERA Global Association",
        "dates": "Dec 2018",
    },
]

ADDITIONAL = [
    "Gallup CliftonStrengths — Top 5 themes.",
    "References available on request.",
]


# ── Styles ────────────────────────────────────────────────────────────────────
def styles() -> dict[str, ParagraphStyle]:
    base = ParagraphStyle(
        "base",
        fontName="Helvetica",
        fontSize=10,
        leading=13.5,
        textColor="#000000",
        alignment=TA_LEFT,
    )
    return {
        "name": ParagraphStyle("name", parent=base, fontName="Helvetica-Bold", fontSize=21, leading=24, spaceAfter=2),
        "title": ParagraphStyle("title", parent=base, fontSize=11.5, leading=15, spaceAfter=4),
        "contact": ParagraphStyle("contact", parent=base, fontSize=9.5, leading=13),
        "section": ParagraphStyle("section", parent=base, fontName="Helvetica-Bold", fontSize=11.5, leading=14, spaceBefore=12, spaceAfter=3),
        "summary": ParagraphStyle("summary", parent=base, fontSize=10, leading=14),
        "jobhead": ParagraphStyle("jobhead", parent=base, fontName="Helvetica-Bold", fontSize=10.5, leading=13, spaceBefore=7),
        "jobmeta": ParagraphStyle("jobmeta", parent=base, fontSize=9.5, leading=12.5, textColor="#333333", spaceAfter=1),
        "focus": ParagraphStyle("focus", parent=base, fontName="Helvetica-Oblique", fontSize=9.5, leading=12.5, spaceAfter=2),
        "body": base,
        "skillcat": ParagraphStyle("skillcat", parent=base, fontSize=10, leading=14),
    }


def section(flow, label, st):
    flow.append(Paragraph(label.upper(), st["section"]))
    flow.append(HRFlowable(width="100%", thickness=0.6, color="#000000", spaceBefore=1, spaceAfter=5))


def bullets(items, st):
    return ListFlowable(
        [ListItem(Paragraph(b, st["body"]), leftIndent=10, value="•") for b in items],
        bulletType="bullet",
        start="•",
        leftIndent=12,
        bulletFontName="Helvetica",
        bulletFontSize=10,
        spaceBefore=2,
        spaceAfter=2,
    )


def build_pdf(path: str) -> None:
    st = styles()
    doc = SimpleDocTemplate(
        path,
        pagesize=A4,
        topMargin=16 * mm,
        bottomMargin=16 * mm,
        leftMargin=18 * mm,
        rightMargin=18 * mm,
        title=f"{NAME} — Resume",
        author=NAME,
    )
    f: list = []

    # Header (name alone, then title, then contact — all real body text).
    f.append(Paragraph(NAME, st["name"]))
    f.append(Paragraph(TITLE, st["title"]))
    f.append(Paragraph(f"{LOCATION}  |  {PHONE}  |  {EMAIL}", st["contact"]))
    f.append(Paragraph(f"{GITHUB}  |  {LINKEDIN}", st["contact"]))

    section(f, "Professional Summary", st)
    f.append(Paragraph(SUMMARY, st["summary"]))

    section(f, "Key Skills", st)
    for cat, items in SKILLS:
        f.append(Paragraph(f"<b>{cat}:</b> {items}", st["skillcat"]))

    section(f, "Work Experience", st)
    for job in EXPERIENCE:
        f.append(Paragraph(f"{job['title']} — {job['org']}", st["jobhead"]))
        f.append(Paragraph(job["dates"], st["jobmeta"]))
        if job["focus"]:
            f.append(Paragraph(job["focus"], st["focus"]))
        f.append(bullets(job["bullets"], st))

    section(f, "Education", st)
    for ed in EDUCATION:
        f.append(Paragraph(f"{ed['title']}", st["jobhead"]))
        f.append(Paragraph(f"{ed['org']}  |  {ed['dates']}", st["jobmeta"]))
        if ed["note"]:
            f.append(Paragraph(ed["note"], st["focus"]))

    section(f, "Certifications", st)
    for c in CERTIFICATIONS:
        f.append(Paragraph(f"{c['title']}", st["jobhead"]))
        f.append(Paragraph(f"{c['org']}  |  {c['dates']}", st["jobmeta"]))

    section(f, "Additional", st)
    f.append(bullets(ADDITIONAL, st))

    doc.build(f)


def _plain(s: str) -> str:
    return s.replace("&amp;", "&")


def build_txt(path: str) -> None:
    """Plain-text twin — the most ATS-safe format of all."""
    lines = [NAME, _plain(TITLE), f"{LOCATION} | {PHONE} | {EMAIL}", f"{GITHUB} | {LINKEDIN}", ""]
    lines += ["PROFESSIONAL SUMMARY", _plain(SUMMARY), ""]
    lines += ["KEY SKILLS"]
    for cat, items in SKILLS:
        lines.append(f"{_plain(cat)}: {_plain(items)}")
    lines += ["", "WORK EXPERIENCE"]
    for job in EXPERIENCE:
        lines.append(f"{_plain(job['title'])} — {job['org']} | {job['dates']}")
        if job["focus"]:
            lines.append(_plain(job["focus"]))
        lines += [f"- {_plain(b)}" for b in job["bullets"]]
        lines.append("")
    lines += ["EDUCATION"]
    for ed in EDUCATION:
        lines.append(f"{_plain(ed['title'])} — {ed['org']} | {ed['dates']}")
        if ed["note"]:
            lines.append(_plain(ed["note"]))
    lines += ["", "CERTIFICATIONS"]
    for c in CERTIFICATIONS:
        lines.append(f"{_plain(c['title'])} — {c['org']} | {c['dates']}")
    lines += ["", "ADDITIONAL"]
    lines += [f"- {_plain(a)}" for a in ADDITIONAL]
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    build_pdf("Neelan_Pather_Resume.pdf")
    build_txt("Neelan_Pather_Resume.txt")
    print("Wrote Neelan_Pather_Resume.pdf and Neelan_Pather_Resume.txt")
