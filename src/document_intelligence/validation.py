from decimal import Decimal

from document_intelligence.schemas import Invoice

# Allow minor financial rounding discrepancies.
TOLERANCE = Decimal("0.01")


class InvoiceValidationError(Exception):
    """Raised when an invoice violates business rules."""


def validate_invoice(invoice: Invoice) -> None:
    for item in invoice.line_items:
        expected_total = item.quantity * item.unit_price

        if abs(expected_total - item.total) > TOLERANCE:
            raise InvoiceValidationError("Line item total is inconsistent.")

    expected_subtotal = sum(
        (item.total for item in invoice.line_items),
        Decimal("0"),
    )

    if abs(expected_subtotal - invoice.subtotal) > TOLERANCE:
        raise InvoiceValidationError("Subtotal is inconsistent.")

    expected_total = invoice.subtotal + invoice.tax

    if abs(expected_total - invoice.total) > TOLERANCE:
        raise InvoiceValidationError("Invoice total is inconsistent.")

    if invoice.due_date and invoice.due_date < invoice.invoice_date:
        raise InvoiceValidationError("Due date cannot precede invoice date.")
