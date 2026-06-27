#!/usr/bin/env python3
"""Build both resume versions from the shared content.

  python build.py

Outputs:
  Neelan_Pather_Resume_Designed.pdf  — two-column, photo, colour (for humans)
  Neelan_Pather_Resume_ATS.pdf       — single column, parser-safe (for uploads)
  Neelan_Pather_Resume.txt           — plain-text twin of the ATS version
"""

import build_ats
import build_designed

if __name__ == "__main__":
    build_designed.build("Neelan_Pather_Resume_Designed.pdf")
    build_ats.build_pdf("Neelan_Pather_Resume_ATS.pdf")
    build_ats.build_txt("Neelan_Pather_Resume.txt")
    print("Built: Designed PDF, ATS PDF, and plain-text resume.")
