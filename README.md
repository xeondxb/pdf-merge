# PDF Merge

Merges every new PDF in a folder into one PDF, in natural filename order (`file2.pdf` before
`file10.pdf`). Merged files are marked so they are never merged twice. Everything runs on your own
computer; no file is uploaded anywhere.

## Requirements

- Python 3.10 or newer (tested with Python 3.12)
- Works on Windows, macOS and Linux

## Install

```
pip install -r requirements.txt
```

On Windows you can double-click `run_merge.bat` instead; it installs what's missing on the first run.

## Run

1. Put the PDFs you want to merge in a folder called `multiple_pdfs` next to `merge_pdfs.py`
   (it's created on the first run).
2. Run:

   ```
   python merge_pdfs.py
   ```

3. The merged file appears in `single_pdf` as `merged_YYYYMMDD_HHMMSS.pdf`.

After a successful merge each input file is renamed with `_processed` (`invoice.pdf` becomes
`invoice_processed.pdf`), so the next run only merges new files. To merge a file again, remove
`_processed` from its name.

### Example

```
> python merge_pdfs.py
Merging 3 PDF(s):
  + 01_cover.pdf
  + 02_report.pdf
  + 10_appendix.pdf

Output: ...\single_pdf\merged_20261221_113747.pdf
Marked 3 file(s) as _processed.
```

To set the page order, start the file names with numbers: `01_cover.pdf`, `02_contents.pdf`, ...

## Good to know

- **Nothing is overwritten.** Each run creates a new file with a timestamp.
- **Input files are renamed only after the merged file is saved.** If something fails, your files stay
  as they were.
- **Damaged or password-protected PDFs are skipped** with a message and are not renamed.
- **No new files?** It prints `No new PDFs found` and creates nothing.

## Limits

- Pages are copied as they are; bookmarks, forms and links may not carry over from every file.
- Encrypted PDFs are skipped; open and re-save them without a password first.

## Licence

MIT, see [LICENSE](LICENSE). The library it uses is listed in
[THIRD_PARTY_LICENSES.md](THIRD_PARTY_LICENSES.md).

## No warranty

This is a hobby project, provided as is, without warranty of any kind. Use it at your own risk; the
author is not liable for any damage or data loss. Keep copies of your original files.
