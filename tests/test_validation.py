from datetime import date
from decimal import Decimal

import pytest

from document_intelligence.validation import (
    InvoiceValidationError,
    validate_invoice,
)


def test_valid_invoice(valid_invoice):
    validate_invoice(valid_invoice)


def test_inconsistent_line_item(valid_invoice):
    valid_invoice.line_items[0].total = Decimal("90.00")

    with pytest.raises(InvoiceValidationError, match="Line item"):
        validate_invoice(valid_invoice)


def test_inconsistent_subtotal(valid_invoice):
    valid_invoice.subtotal = Decimal("90.00")

    with pytest.raises(InvoiceValidationError, match="Subtotal"):
        validate_invoice(valid_invoice)


def test_inconsistent_total(valid_invoice):
    valid_invoice.total = Decimal("150.00")

    with pytest.raises(InvoiceValidationError, match="Invoice total"):
        validate_invoice(valid_invoice)


def test_invalid_due_date(valid_invoice):
    valid_invoice.due_date = date(2025, 12, 31)

    with pytest.raises(InvoiceValidationError, match="Due date"):
        validate_invoice(valid_invoice)


def test_missing_due_date(valid_invoice):
    valid_invoice.due_date = None

    validate_invoice(valid_invoice)


def test_acceptable_rounding_difference(valid_invoice):
    valid_invoice.total = Decimal("120.01")

    validate_invoice(valid_invoice)


def test_unacceptable_rounding_difference(valid_invoice):
    valid_invoice.total = Decimal("120.02")

    with pytest.raises(InvoiceValidationError, match="Invoice total"):
        validate_invoice(valid_invoice)
