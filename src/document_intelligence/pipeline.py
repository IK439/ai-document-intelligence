from pathlib import Path

from document_intelligence.extractor import InvoiceExtractor
from document_intelligence.ingestion import extract_text
from document_intelligence.schemas import Invoice
from document_intelligence.validation import validate_invoice


class DocumentPipeline:
    def __init__(self, extractor: InvoiceExtractor) -> None:
        self.extractor = extractor

    def process(self, file_path: Path) -> Invoice:
        text = extract_text(file_path)
        invoice = self.extractor.extract(text)
        validate_invoice(invoice)

        return invoice
