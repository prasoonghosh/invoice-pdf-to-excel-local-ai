# Invoice PDFs to Excel with a free local AI model

Turn a folder of PDF invoices into one clean Excel file, using a small open-source AI model that runs **on your own computer**. No invoice is uploaded anywhere, no API key, no subscription.

📺 **Video walkthrough:** [Extract Invoice Data from PDF to Excel with Free AI (Runs on Your PC)](https://youtu.be/C93cORbHlXM)
📚 Part of the playlist **AI Document Automation with Python** on [Quanta Minds](https://www.youtube.com/@QuantaMinds)

## What it does

For every PDF in `invoices/`, the script:

1. Reads the text out of the PDF with **pdfplumber**
2. Asks a local model (**Qwen 2.5 3B** via **Ollama**) to fill in a strict form (a Pydantic schema), so the answer is always valid JSON with the fields we asked for
3. **Checks the math**: adds up the line items and compares them with the subtotal the AI read. Mismatches are flagged `CHECK` so a person looks at them
4. Saves one row per invoice to `invoices_summary.xlsx`

Output columns: File, Vendor, Invoice #, Date, Subtotal, Tax, Total, Math OK.

## Quick start

1. Install [Python 3.10+](https://www.python.org/downloads/) and [Ollama](https://ollama.com/download)
2. Download the model (about 2 GB):
   ```bash
   ollama pull qwen2.5:3b
   ```
3. Install the Python libraries:
   ```bash
   pip install -r requirements.txt
   ```
4. Run it from this folder:
   ```bash
   python invoice_to_excel.py
   ```
5. Open `invoices_summary.xlsx`

To use your own invoices, replace the files in `invoices/` with your PDFs.

## How well does it work?

On the 10 sample invoices (all fake, made with `tools/make_sample_invoices.py`; correct answers in `tools/expected_results.json`):

- Invoice numbers, dates, subtotals, tax and totals: **10 / 10 correct**
- Vendor names: **8 / 10**. On two layouts the city sits on the same line as the company name, and the small model kept it ("Crescent Electric, Phoenix, AZ")
- Math check: all 10 passed

Lesson from the video: the AI is good but not perfect, so build in a check. Wrong numbers are the dangerous kind of mistake, and the math check is what catches them. A bigger model (for example `qwen2.5:7b`) usually fixes the vendor-name slips.

## Limits

- Works on PDFs that contain real text. **Scanned** invoices (images) need OCR first; that is the next lesson in the series.
- Speed depends on your machine. On a normal laptop CPU expect a few seconds to a few tens of seconds per invoice.
- Always review rows marked `CHECK` before they go into your accounts.

## Files

```
invoice_to_excel.py            the script from the video
invoices/                      10 sample invoices (fake data)
requirements.txt
tools/make_sample_invoices.py  regenerates the sample invoices
tools/expected_results.json    correct answers for the samples
```

## License

MIT. Use it, change it, ship it.
