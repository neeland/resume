# resume

Resume for **Neelan Pather**, in two forms.

Live page: <https://neeland.github.io/resume/> (GitHub Pages, served from `main`; `index.html` forwards to the designed resume).

| File | Use it for |
| --- | --- |
| `Neelan_Pather_FIA_CERA_Actuary_Data_Science_Manager.html` | The designed resume: glass header, sidebar and photo, day and night modes. Open in a browser. Self-contained: the photo, fonts and the pages of the Gallup CliftonStrengths report (shown in an in-page viewer) are embedded as data URIs (sources kept in `assets/`). Experience and Education are laid out like a LinkedIn profile: each organisation's logo (`assets/logos/`) on the left, then title, organisation (linked to its website), and dates with time in role (worked out on the page from the `data-from`/`data-to` months). The two Liberty roles share one logo, joined by a timeline. |
| `Neelan_Pather_FIA_CERA_Actuary_Data_Science_Manager.pdf` | The same page as a two-page A4 PDF (day mode), flat: the glass effect is screen-only. `..._Night.pdf` is the night mode. |
| `Neelan_Pather_Resume_ATS.pdf`, `Neelan_Pather_Resume.txt` | Single-column, parser-safe versions for upload portals and resume scanners. |
| `Neelan_Pather.vcf` | The contact card behind the page's **Save to Contacts** button (vCard 3.0: name, Old Mutual Insure, Manager: Data Science, phone, email, links, photo). Edit the text lines by hand. |
| `reference/` | The original PDF the design is based on. |
| `research/bbussci/` | The BBusSci research report (UCT, 2008), *Examining South African Long-Term Implied Equity Volatility*, re-typeset on the UCT thesis LaTeX template ([UCT-EEE-department/uct-thesis-template](https://github.com/UCT-EEE-department/uct-thesis-template)): the original wording word for word, the template's layout, styled to the [UCT Brand Guidelines](https://www.uct.ac.za/sites/default/files/media/documents/uct-brand-guidelines-july2024-5-our-merchandise.pdf) (UCT colours, bold Montserrat headers in place of Gotham, corporate horizontal logo), with the body in 12pt Charter on 1-inch margins to match the weight of the MSc report. Text in `body.tex` and `refs.tex`; figures cropped as vectors from the original PDF. Linked from the Education section. |

## Designed resume

The wording lives in the HTML file. To make a PDF, either click **Convert to PDF**
on the page (opens the print dialog; choose "Save as PDF"), or run:

```bash
./build_pdf.sh   # writes the day and night PDFs with headless Chrome
```

## Research report

```bash
brew install tectonic
cd research/bbussci && tectonic BBusSci_QuantitativeFinanceProject_Reformatted26.tex
```

## ATS version

The wording lives in `content.py` (it is reworded for scanners, so it differs from the HTML).

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python build_ats.py    # writes the ATS PDF and the .txt
```

`LINKEDIN` in `content.py` is still a placeholder; set the real handle before sending.

## Wiki

The [wiki](https://github.com/neeland/resume/wiki) is generated: `.github/workflows/wiki-sync.yml`
runs `scripts/build_wiki.py` on every push to `main` (README → Home, `content.py` → Resume).
Edit the repo, not the wiki. To build it locally: `python3 scripts/build_wiki.py <dir>`.
