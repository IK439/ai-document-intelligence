import pytest

from document_intelligence.schemas import Invoice


@pytest.fixture
def invoice_data():
    return {
        "invoice_number": "INV-001",
        "supplier_name": "Example Supplies Ltd",
        "invoice_date": "2026-01-01",
        "due_date": "2026-01-31",
        "currency": "GBP",
        "line_items": [
            {
                "description": "Office supplies",
                "quantity": "2",
                "unit_price": "50.00",
                "total": "100.00",
            }
        ],
        "subtotal": "100.00",
        "tax": "20.00",
        "total": "120.00",
    }


@pytest.fixture
def valid_invoice(invoice_data):
    return Invoice.model_validate(invoice_data)
