from pathlib import Path
import pdfplumber
import ollama
import pandas as pd
from pydantic import BaseModel, Field

# 1. Describe the data we want back
class LineItem(BaseModel):
    description: str
    quantity: float
    unit_price: float
    amount: float

class Invoice(BaseModel):
    vendor_name: str = Field(description="Company name only, no city or address")
    invoice_number: str
    invoice_date: str
    line_items: list[LineItem]
    subtotal: float
    tax: float
    total: float

rows = []
for pdf_file in sorted(Path("invoices").glob("*.pdf")):
    # 2. Read the text from the PDF
    with pdfplumber.open(pdf_file) as pdf:
        text = "\n".join(page.extract_text() for page in pdf.pages)

    # 3. Ask the local AI model to fill in our form
    response = ollama.chat(
        model="qwen2.5:3b",
        messages=[{"role": "user", "content": "Extract the invoice details from this text. The vendor is the company that sent the invoice, not the customer.\n\n" + text}],
        format=Invoice.model_json_schema(),
        options={"temperature": 0, "num_predict": 1000},
    )
    invoice = Invoice.model_validate_json(response.message.content)

    # 4. Check the math
    items_total = round(sum(item.amount for item in invoice.line_items), 2)
    math_ok = items_total == round(invoice.subtotal, 2)

    rows.append({
        "File": pdf_file.name,
        "Vendor": invoice.vendor_name,
        "Invoice #": invoice.invoice_number,
        "Date": invoice.invoice_date,
        "Subtotal": invoice.subtotal,
        "Tax": invoice.tax,
        "Total": invoice.total,
        "Math OK": "Yes" if math_ok else "CHECK",
    })
    print(f"Done: {pdf_file.name} -> {invoice.vendor_name}, {invoice.total}")

# 5. Save everything to Excel
pd.DataFrame(rows).to_excel("invoices_summary.xlsx", index=False)
print(f"Saved {len(rows)} invoices to invoices_summary.xlsx")
