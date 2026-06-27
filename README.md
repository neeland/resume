# resume

Two resume builds for **Neelan Pather** from one source of truth (`content.py`):

| Output | Use it for | Format |
| --- | --- | --- |
| `Neelan_Pather_Resume_Designed.pdf` | **Humans** — recruiters, LinkedIn, direct email | Two-column, photo, colour sidebar (recreates the original template) |
| `Neelan_Pather_Resume_ATS.pdf` | **Automated uploads / Applicant Tracking Systems (ATS)** | Single column, no images/tables, parser-safe |
| `Neelan_Pather_Resume.txt` | Pasting into plain-text upload boxes | Plain text (most parser-safe of all) |

**Which do I send?** If a posting says "upload your CV" into a portal that
auto-fills fields, send the **ATS** PDF (or paste the `.txt`). If a person will
read it, send the **Designed** PDF. Both carry identical wording.

## Why two versions

The original design (two-column, photo, name shown as *"Neelan Pather FIA CERA"*)
looks great to a person but broke automated parsers:

- ATS read **CERA** (a credential) as the surname.
- The two-column flow interleaved Skills / Education / Experience when parsed.

Both builds fix the content-level issues regardless of layout:

| Problem | Fix (in both builds) |
| --- | --- |
| Surname parsed as "CERA" | Name line is **only** `Neelan Pather`; FIA/CERA live in the summary + a **Certifications** section, spelled out |
| Degrees vs. qualifications mixed | Separate **Education** (degrees) and **Certifications** (FIA, CERA) |
| Acronyms missed | Spelled out once: Generative AI (Gen AI), Automatic Speech Recognition (ASR), VBA, FIA, CERA |

The **ATS build** additionally drops the photo, sidebar, and colour and goes
fully single-column — the layout choices that parsers handle most reliably.

## Files

| File | What |
| --- | --- |
| `content.py` | **Single source of truth** — all resume wording. Edit here. |
| `build_designed.py` | Renders the two-column designed PDF (photo + sidebar). |
| `build_ats.py` | Renders the single-column ATS PDF + the `.txt`. |
| `build.py` | Builds everything. |
| `assets/profile.png` | Headshot (used only in the designed PDF). |
| `reference/` | The original PDF, for comparison. |

## Build

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python build.py        # writes both PDFs + the .txt
```

Edit wording in `content.py`, then re-run `python build.py`.

## Before sending — confirm

- **LinkedIn handle**: `LINKEDIN` in `content.py` is a placeholder
  (`linkedin.com/in/neelan-pather`) — set your real URL and rebuild.
- Export a `.docx` from the designed PDF only if a posting specifically asks for
  Word; otherwise PDF is fine.
