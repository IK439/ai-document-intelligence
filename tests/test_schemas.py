from decimal import Decimal

import pytest
from pydantic import ValidationError

from document_intelligence.schemas import Invoice


def test_valid_invoice(valid_invoice):
    assert valid_invoice.invoice_number == "INV-001"
    assert valid_invoice.total == Decimal("120.00")


@pytest.mark.parametrize(
    "field,value",
    [
        ("invoice_number", ""),
        ("supplier_name", ""),
        ("currency", "gbp"),
        ("currency", "GB"),
        ("invoice_date", "invalid-date"),
        ("subtotal", "-100"),
        ("tax", "-20"),
        ("total", "-120"),
        ("line_items", []),
    ],
)
def test_invalid_fields(invoice_data, field, value):
    invoice_data[field] = value

    with pytest.raises(ValidationError):
        Invoice.model_validate(invoice_data)


def test_missing_required_field(invoice_data):
    del invoice_data["invoice_number"]

    with pytest.raises(ValidationError):
        Invoice.model_validate(invoice_data)


def test_unexpected_field(invoice_data):
    invoice_data["unexpected"] = "value"

    with pytest.raises(ValidationError):
        Invoice.model_validate(invoice_data)


def test_nullable_due_date(invoice_data):
    invoice_data["due_date"] = None

    invoice = Invoice.model_validate(invoice_data)

    assert invoice.due_date is None


def test_invalid_quantity(invoice_data):
    invoice_data["line_items"][0]["quantity"] = "0"

    with pytest.raises(ValidationError):
        Invoice.model_validate(invoice_data)
