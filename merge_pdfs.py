"""Merge all new PDFs in multiple_pdfs/ into one PDF in single_pdf/.

Merged input files are renamed to <name>_processed.pdf so they are
skipped on the next run.
"""
import re
import sys
from datetime import datetime
from pathlib import Path

from pypdf import PdfWriter

BASE_DIR = Path(__file__).resolve().parent
INPUT_DIR = BASE_DIR / "multiple_pdfs"
OUTPUT_DIR = BASE_DIR / "single_pdf"
PROCESSED_SUFFIX = "_processed"


def natural_key(path):
    # Sort "file2.pdf" before "file10.pdf"
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", path.name)]


def main():
    INPUT_DIR.mkdir(exist_ok=True)
    OUTPUT_DIR.mkdir(exist_ok=True)

    pdfs = sorted(
        (p for p in INPUT_DIR.iterdir()
         if p.is_file() and p.suffix.lower() == ".pdf"
         and not p.stem.endswith(PROCESSED_SUFFIX)),
        key=natural_key,
    )

    if not pdfs:
        print(f"No new PDFs found in {INPUT_DIR}")
        return 0

    print(f"Merging {len(pdfs)} PDF(s):")
    writer = PdfWriter()
    merged = []
    for pdf in pdfs:
        try:
            writer.append(str(pdf))
            merged.append(pdf)
            print(f"  + {pdf.name}")
        except Exception as e:
            print(f"  ! Skipped {pdf.name}: {e}")

    if not merged:
        print("Nothing could be merged.")
        return 1

    output = OUTPUT_DIR / f"merged_{datetime.now():%Y%m%d_%H%M%S}.pdf"
    with open(output, "wb") as f:
        writer.write(f)
    writer.close()
    print(f"\nOutput: {output}")

    # Rename only after the merged file was written successfully
    for pdf in merged:
        target = pdf.with_name(f"{pdf.stem}{PROCESSED_SUFFIX}{pdf.suffix}")
        n = 1
        while target.exists():
            target = pdf.with_name(f"{pdf.stem}{PROCESSED_SUFFIX}_{n}{pdf.suffix}")
            n += 1
        pdf.rename(target)
    print(f"Marked {len(merged)} file(s) as {PROCESSED_SUFFIX}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
