#!/usr/bin/env python3
"""ATS / AI-screening-friendly resume — single column, no images, linear text.

Use this output for automated uploads and Applicant Tracking Systems (ATS):
single column, no tables/sidebars/photos/icons, one standard sans-serif font,
black on white, real selectable text. The name stands alone so post-nominal
credentials (FIA, CERA) are never mistaken for a surname; degrees and
professional qualifications live in separate sections.

Outputs: Neelan_Pather_Resume_ATS.pdf and Neelan_Pather_Resume.txt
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
)

import content as C


def _esc(s: str) -> str:
    return s.replace("&", "&amp;")


def styles() -> dict:
    base = ParagraphStyle("base", fontName="Helvetica", fontSize=10, leading=13.5,
                          textColor="#000000", alignment=TA_LEFT)
    return {
        "name": ParagraphStyle("name", parent=base, fontName="Helvetica-Bold",
                               fontSize=21, leading=24, spaceAfter=2),
        "title": ParagraphStyle("title", parent=base, fontSize=11.5, leading=15, spaceAfter=4),
        "contact": ParagraphStyle("contact", parent=base, fontSize=9.5, leading=13),
        "section": ParagraphStyle("section", parent=base, fontName="Helvetica-Bold",
                                  fontSize=11.5, leading=14, spaceBefore=12, spaceAfter=3),
        "summary": ParagraphStyle("summary", parent=base, fontSize=10, leading=14),
        "jobhead": ParagraphStyle("jobhead", parent=base, fontName="Helvetica-Bold",
                                  fontSize=10.5, leading=13, spaceBefore=7),
        "jobmeta": ParagraphStyle("jobmeta", parent=base, fontSize=9.5, leading=12.5,
                                  textColor="#333333", spaceAfter=1),
        "focus": ParagraphStyle("focus", parent=base, fontName="Helvetica-Oblique",
                                fontSize=9.5, leading=12.5, spaceAfter=2),
        "body": base,
        "skillcat": ParagraphStyle("skillcat", parent=base, fontSize=10, leading=14),
    }


def section(flow, label, st):
    flow.append(Paragraph(label.upper(), st["section"]))
    flow.append(HRFlowable(width="100%", thickness=0.6, color="#000000",
                           spaceBefore=1, spaceAfter=5))


def bullets(items, st):
    return ListFlowable(
        [ListItem(Paragraph(_esc(b), st["body"]), leftIndent=10, value="•") for b in items],
        bulletType="bullet", leftIndent=12, bulletFontName="Helvetica",
        bulletFontSize=10, spaceBefore=2, spaceAfter=2,
    )


def build_pdf(path: str) -> None:
    st = styles()
    doc = SimpleDocTemplate(
        path, pagesize=A4, topMargin=16 * mm, bottomMargin=16 * mm,
        leftMargin=18 * mm, rightMargin=18 * mm,
        title=f"{C.NAME} — Resume", author=C.NAME,
    )
    f: list = []
    f.append(Paragraph(_esc(C.NAME), st["name"]))
    f.append(Paragraph(_esc(C.TITLE), st["title"]))
    f.append(Paragraph(f"{_esc(C.LOCATION)}  |  {C.PHONE}  |  {C.EMAIL}", st["contact"]))
    f.append(Paragraph(f"{C.GITHUB}  |  {C.LINKEDIN}", st["contact"]))

    section(f, "Professional Summary", st)
    f.append(Paragraph(_esc(C.SUMMARY), st["summary"]))

    section(f, "Key Skills", st)
    for cat, items in C.SKILLS:
        f.append(Paragraph(f"<b>{_esc(cat)}:</b> {_esc(items)}", st["skillcat"]))

    section(f, "Work Experience", st)
    for job in C.EXPERIENCE:
        f.append(Paragraph(f"{_esc(job['title'])} — {_esc(job['org'])}", st["jobhead"]))
        f.append(Paragraph(job["dates"], st["jobmeta"]))
        if job["focus"]:
            f.append(Paragraph(_esc(job["focus"]), st["focus"]))
        f.append(bullets(job["bullets"], st))

    section(f, "Education", st)
    for ed in C.EDUCATION:
        f.append(Paragraph(_esc(ed["title"]), st["jobhead"]))
        f.append(Paragraph(f"{_esc(ed['org'])}  |  {ed['dates']}", st["jobmeta"]))
        if ed["note"]:
            f.append(Paragraph(_esc(ed["note"]), st["focus"]))

    section(f, "Certifications", st)
    for c in C.CERTIFICATIONS:
        f.append(Paragraph(_esc(c["title"]), st["jobhead"]))
        f.append(Paragraph(f"{_esc(c['org'])}  |  {c['dates']}", st["jobmeta"]))

    section(f, "Additional", st)
    f.append(bullets(C.ADDITIONAL, st))
    doc.build(f)


def build_txt(path: str) -> None:
    """Plain-text twin — the most ATS-safe format of all."""
    L = [C.NAME, C.TITLE, f"{C.LOCATION} | {C.PHONE} | {C.EMAIL}",
         f"{C.GITHUB} | {C.LINKEDIN}", "", "PROFESSIONAL SUMMARY", C.SUMMARY, "", "KEY SKILLS"]
    for cat, items in C.SKILLS:
        L.append(f"{cat}: {items}")
    L += ["", "WORK EXPERIENCE"]
    for job in C.EXPERIENCE:
        L.append(f"{job['title']} — {job['org']} | {job['dates']}")
        if job["focus"]:
            L.append(job["focus"])
        L += [f"- {b}" for b in job["bullets"]]
        L.append("")
    L += ["EDUCATION"]
    for ed in C.EDUCATION:
        L.append(f"{ed['title']} — {ed['org']} | {ed['dates']}")
        if ed["note"]:
            L.append(ed["note"])
    L += ["", "CERTIFICATIONS"]
    for c in C.CERTIFICATIONS:
        L.append(f"{c['title']} — {c['org']} | {c['dates']}")
    L += ["", "ADDITIONAL"] + [f"- {a}" for a in C.ADDITIONAL]
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(L) + "\n")


if __name__ == "__main__":
    build_pdf("Neelan_Pather_Resume_ATS.pdf")
    build_txt("Neelan_Pather_Resume.txt")
    print("Wrote Neelan_Pather_Resume_ATS.pdf and Neelan_Pather_Resume.txt")
