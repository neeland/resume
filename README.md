# resume

ATS / AI-screening-friendly resume for **Neelan Pather**, generated from a single
source of truth (`build_resume.py`) into a clean, single-column PDF.

## Why this exists

The previous design (a two-column template with a photo, sidebar, and the name
rendered as *"Neelan Pather FIA CERA"*) tripped up automated parsers:

- Applicant Tracking Systems (ATS) read **CERA** (a credential) as the surname.
- The two-column layout interleaved **Skills**, **Education**, and **Work
  Experience**, so parsed records came out scrambled.

This repo fixes that by following ATS best practice:

| Problem | Fix |
| --- | --- |
| Surname parsed as "CERA" | Name line is **only** `Neelan Pather`; credentials moved into the summary + a **Certifications** section, spelled out |
| Sections merged | **Single-column, linear** reading order — no tables, sidebars, text boxes, header/footer, icons, or images |
| Degrees vs. qualifications mixed | Separate **Education** (degrees) and **Certifications** (FIA, CERA) sections |
| Acronyms missed | Spelled out at least once: Generative AI (Gen AI), Automatic Speech Recognition (ASR), FIA, CERA, etc. |
| Unparseable fonts/colour | One standard sans-serif (Helvetica/Arial-class), black on white, real selectable text |

## Files

| File | What |
| --- | --- |
| `build_resume.py` | **Source of truth.** Resume content as structured data + the renderer. |
| `Neelan_Pather_Resume.pdf` | The deliverable — ATS-friendly, 2 pages, A4. |
| `Neelan_Pather_Resume.txt` | Plain-text twin (the most ATS-safe format of all). |
| `assets/profile.png` | Headshot — **intentionally not** in the ATS PDF (images hurt parsing); kept here for an optional designed/LinkedIn version. |
| `reference/` | The original PDF, for comparison. |

## Build

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python build_resume.py     # writes the .pdf and .txt
```

Edit the `CONTENT` constants near the top of `build_resume.py` and re-run.

## Before sending — confirm

- **LinkedIn handle**: `LINKEDIN` in `build_resume.py` is a placeholder
  (`linkedin.com/in/neelan-pather`) — set your real URL and rebuild.
- Save/submit as **PDF** by default, or export a `.docx` if a posting requires it.
