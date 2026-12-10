from decimal import Decimal
from unittest.mock import Mock

import pymupdf
import pytest

from document_intelligence.extractor import (
    InvoiceExtractionError,
    InvoiceExtractor,
)
from document_intelligence.ingestion import DocumentIngestionError
from document_intelligence.pipeline import DocumentPipeline
from document_intelligence.validation import InvoiceValidationError


@pytest.fixture
def pdf_file(tmp_path):
    file_path = tmp_path / "invoice.pdf"

    with pymupdf.open() as document:
        page = document.new_page()
        page.insert_text((72, 72), "Invoice INV-001")
        document.save(file_path)

    return file_path


@pytest.fixture
def extractor(valid_invoice):
    mock = Mock(spec=InvoiceExtractor)
    mock.extract.return_value = valid_invoice

    return mock


def test_successful_pipeline(pdf_file, extractor, valid_invoice):
    pipeline = DocumentPipeline(extractor)

    result = pipeline.process(pdf_file)

    assert result == valid_invoice
    extractor.extract.assert_called_once_with("Invoice INV-001")


def test_ingestion_failure_prevents_ai_call(tmp_path, extractor):
    pipeline = DocumentPipeline(extractor)

    with pytest.raises(DocumentIngestionError):
        pipeline.process(tmp_path / "missing.pdf")

    extractor.extract.assert_not_called()


def test_extraction_failure(pdf_file, extractor):
    extractor.extract.side_effect = InvoiceExtractionError("Extraction failed.")

    with pytest.raises(InvoiceExtractionError):
        DocumentPipeline(extractor).process(pdf_file)


def test_invalid_invoice_is_rejected(pdf_file, extractor, valid_invoice):
    valid_invoice.total = Decimal("999.00")

    with pytest.raises(InvoiceValidationError):
        DocumentPipeline(extractor).process(pdf_file)
