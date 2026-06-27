#!/usr/bin/env python3
"""Designed resume PDF — two-column, with photo, colour, and a tinted sidebar.

This is the *human-facing* version (recruiters, LinkedIn, direct email): it
recreates the polished look of the original template. For automated uploads /
Applicant Tracking Systems, use the single-column build_ats.py output instead.

Real selectable text is still used throughout (the photo is the only image), and
the name stands alone in the main column so the surname parses correctly even
here.
"""

from __future__ import annotations

from reportlab.lib.colors import HexColor
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader
from reportlab.platypus import (
    BaseDocTemplate,
    Flowable,
    Frame,
    FrameBreak,
    HRFlowable,
    ListFlowable,
    ListItem,
    NextPageTemplate,
    PageTemplate,
    Paragraph,
    Spacer,
)

import content as C

# ── Palette ───────────────────────────────────────────────────────────────────
INK = HexColor("#1A1A1A")
MUTED = HexColor("#4A4A4A")
ACCENT = HexColor("#1F3A5F")  # navy
ACCENT_SOFT = HexColor("#2E5A87")
SIDEBAR_BG = HexColor("#EEF2F7")
PHOTO_RING = HexColor("#D8E2EE")
RULE = HexColor("#C9D4E0")

# ── Geometry (A4) ─────────────────────────────────────────────────────────────
PAGE_W, PAGE_H = A4
SIDEBAR_W = 64 * mm
GUTTER = 7 * mm
MARGIN = 14 * mm
SIDE_PAD = 9 * mm  # inner padding within the sidebar

MAIN_X = SIDEBAR_W + GUTTER
MAIN_W = PAGE_W - MAIN_X - MARGIN

PHOTO_D = 36 * mm
PHOTO_CY = PAGE_H - 30 * mm  # circle centre y


def _esc(s: str) -> str:
    return s.replace("&", "&amp;")


# ── Styles ────────────────────────────────────────────────────────────────────
def styles() -> dict:
    base = ParagraphStyle("base", fontName="Helvetica", fontSize=9.6, leading=13,
                          textColor=INK, alignment=TA_LEFT)
    return {
        "name": ParagraphStyle("name", parent=base, fontName="Helvetica-Bold",
                               fontSize=24, leading=26, textColor=ACCENT, spaceAfter=1),
        "subtitle": ParagraphStyle("subtitle", parent=base, fontSize=11.5,
                                   leading=15, textColor=MUTED, spaceAfter=2),
        "sec": ParagraphStyle("sec", parent=base, fontName="Helvetica-Bold",
                              fontSize=12, leading=15, textColor=ACCENT,
                              spaceBefore=11, spaceAfter=2),
        "summary": ParagraphStyle("summary", parent=base, fontSize=9.8, leading=13.6),
        "jobhead": ParagraphStyle("jobhead", parent=base, fontName="Helvetica-Bold",
                                  fontSize=10.4, leading=13, textColor=INK, spaceBefore=7),
        "jobmeta": ParagraphStyle("jobmeta", parent=base, fontSize=9, leading=12,
                                  textColor=ACCENT_SOFT),
        "focus": ParagraphStyle("focus", parent=base, fontName="Helvetica-Oblique",
                                fontSize=9, leading=12, textColor=MUTED, spaceAfter=1),
        "body": base,
        # sidebar
        "sb_head": ParagraphStyle("sb_head", parent=base, fontName="Helvetica-Bold",
                                  fontSize=10, leading=13, textColor=ACCENT,
                                  spaceBefore=8, spaceAfter=3),
        "sb_text": ParagraphStyle("sb_text", parent=base, fontSize=9, leading=12.6,
                                  textColor=INK),
        "sb_skill": ParagraphStyle("sb_skill", parent=base, fontSize=9, leading=12,
                                   textColor=INK, spaceAfter=3),
    }


class Rule(Flowable):
    """A thin accent underline used beneath section headings."""

    def __init__(self, width, color=RULE, thickness=0.8):
        super().__init__()
        self.width, self.color, self.thickness = width, color, thickness
        self.height = thickness

    def draw(self):
        self.canv.setStrokeColor(self.color)
        self.canv.setLineWidth(self.thickness)
        self.canv.line(0, 0, self.width, 0)


def section(label, st, width):
    return [Paragraph(label.upper(), st["sec"]), Rule(width), Spacer(1, 3)]


def bullets(items, st):
    return ListFlowable(
        [ListItem(Paragraph(_esc(b), st["body"]), leftIndent=10, value="•")
         for b in items],
        bulletType="bullet", leftIndent=12, bulletColor=ACCENT,
        bulletFontName="Helvetica", bulletFontSize=9, spaceBefore=2, spaceAfter=2,
    )


# ── Page furniture (backgrounds + photo), drawn under the frames ──────────────
def _draw_sidebar_bg(canvas):
    canvas.setFillColor(SIDEBAR_BG)
    canvas.rect(0, 0, SIDEBAR_W, PAGE_H, stroke=0, fill=1)


def _draw_photo(canvas):
    cx = SIDEBAR_W / 2
    r = PHOTO_D / 2
    # soft ring
    canvas.setFillColor(PHOTO_RING)
    canvas.circle(cx, PHOTO_CY, r + 2.4, stroke=0, fill=1)
    # clip image to a circle
    canvas.saveState()
    p = canvas.beginPath()
    p.circle(cx, PHOTO_CY, r)
    canvas.clipPath(p, stroke=0, fill=0)
    img = ImageReader("assets/profile.png")
    canvas.drawImage(img, cx - r, PHOTO_CY - r, width=PHOTO_D, height=PHOTO_D,
                     preserveAspectRatio=True, mask="auto")
    canvas.restoreState()


def on_first(canvas, doc):
    canvas.saveState()
    _draw_sidebar_bg(canvas)
    _draw_photo(canvas)
    canvas.restoreState()


def on_later(canvas, doc):
    canvas.saveState()
    _draw_sidebar_bg(canvas)
    canvas.restoreState()


def build(path: str) -> None:
    st = styles()
    doc = BaseDocTemplate(
        path, pagesize=A4, title=f"{C.NAME} — Resume", author=C.NAME,
        leftMargin=0, rightMargin=0, topMargin=0, bottomMargin=0,
    )

    sb_w = SIDEBAR_W - 2 * SIDE_PAD
    sidebar_top = PHOTO_CY - PHOTO_D / 2 - 6 * mm
    sidebar_frame = Frame(SIDE_PAD, MARGIN, sb_w, sidebar_top - MARGIN,
                          leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    main_frame_first = Frame(MAIN_X, MARGIN, MAIN_W, PAGE_H - MARGIN - 16 * mm,
                             leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    main_frame_later = Frame(MAIN_X, MARGIN, MAIN_W, PAGE_H - 2 * MARGIN,
                             leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)

    doc.addPageTemplates([
        PageTemplate(id="first", frames=[sidebar_frame, main_frame_first], onPage=on_first),
        PageTemplate(id="later", frames=[main_frame_later], onPage=on_later),
    ])

    f: list = []

    # ---- Sidebar (page 1 only) ----
    f.append(Paragraph("CONTACT", st["sb_head"]))
    f.append(Paragraph(_esc(C.LOCATION), st["sb_text"]))
    f.append(Paragraph(C.PHONE, st["sb_text"]))
    f.append(Paragraph(C.EMAIL, st["sb_text"]))
    f.append(Spacer(1, 5))
    f.append(Paragraph("LINKS", st["sb_head"]))
    f.append(Paragraph(C.LINKEDIN, st["sb_text"]))
    f.append(Paragraph(C.GITHUB, st["sb_text"]))
    f.append(Spacer(1, 5))
    f.append(Paragraph("NATIONALITY", st["sb_head"]))
    f.append(Paragraph(_esc(C.NATIONALITY), st["sb_text"]))
    f.append(Spacer(1, 5))
    f.append(Paragraph("KEY SKILLS", st["sb_head"]))
    for s in C.SKILLS_FLAT:
        f.append(Paragraph(f"•  {_esc(s)}", st["sb_skill"]))

    # ---- Jump to main column, and route overflow to the 'later' template ----
    f.append(FrameBreak())
    f.append(NextPageTemplate("later"))

    f.append(Paragraph(_esc(C.NAME), st["name"]))
    f.append(Paragraph(_esc(C.TITLE), st["subtitle"]))
    f.append(Spacer(1, 2))
    f.append(Rule(MAIN_W, color=ACCENT, thickness=1.4))

    f += section("Professional Summary", st, MAIN_W)
    f.append(Paragraph(_esc(C.SUMMARY), st["summary"]))

    f += section("Work Experience", st, MAIN_W)
    for job in C.EXPERIENCE:
        f.append(Paragraph(f"{_esc(job['title'])} — {_esc(job['org'])}", st["jobhead"]))
        f.append(Paragraph(job["dates"], st["jobmeta"]))
        if job["focus"]:
            f.append(Paragraph(_esc(job["focus"]), st["focus"]))
        f.append(bullets(job["bullets"], st))

    f += section("Education", st, MAIN_W)
    for ed in C.EDUCATION:
        f.append(Paragraph(_esc(ed["title"]), st["jobhead"]))
        f.append(Paragraph(f"{_esc(ed['org'])}  ·  {ed['dates']}", st["jobmeta"]))
        if ed["note"]:
            f.append(Paragraph(_esc(ed["note"]), st["focus"]))

    f += section("Certifications", st, MAIN_W)
    for c in C.CERTIFICATIONS:
        f.append(Paragraph(_esc(c["title"]), st["jobhead"]))
        f.append(Paragraph(f"{_esc(c['org'])}  ·  {c['dates']}", st["jobmeta"]))

    f += section("Additional", st, MAIN_W)
    f.append(bullets(C.ADDITIONAL, st))

    doc.build(f)


if __name__ == "__main__":
    build("Neelan_Pather_Resume_Designed.pdf")
    print("Wrote Neelan_Pather_Resume_Designed.pdf")
