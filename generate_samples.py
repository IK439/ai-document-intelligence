from pathlib import Path

import pymupdf

SAMPLES_DIR = Path("samples")

INVOICE_TEXT = """
INVOICE

Supplier: Example Supplies Ltd
Invoice Number: INV-001
Invoice Date: 2026-01-01
Due Date: 2026-01-31
Currency: GBP

Description: Office supplies
Quantity: 2
Unit Price: 50.00
Line Total: 100.00

Subtotal: 100.00
Tax: 20.00
Total: 120.00
"""


def generate_samples() -> None:
    SAMPLES_DIR.mkdir(exist_ok=True)

    for index in range(1, 11):
        invoice_text = INVOICE_TEXT.replace("INV-001", f"INV-{index:03d}")

        with pymupdf.open() as document:
            page = document.new_page()
            page.insert_text((72, 72), invoice_text)
            document.save(SAMPLES_DIR / f"invoice_{index:03d}.pdf")

    print("Generated 10 synthetic PDF invoices.")


if __name__ == "__main__":
    generate_samples()
