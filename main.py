import argparse
import sys
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI, OpenAIError

from document_intelligence.extractor import (
    InvoiceExtractionError,
    InvoiceExtractor,
)
from document_intelligence.ingestion import DocumentIngestionError
from document_intelligence.pipeline import DocumentPipeline
from document_intelligence.validation import InvoiceValidationError


def main() -> int:
    load_dotenv()

    parser = argparse.ArgumentParser(
        description="AI-powered invoice extraction engine."
    )

    parser.add_argument("file", type=Path, help="Path to a PDF invoice.")
    args = parser.parse_args()

    try:
        with OpenAI(timeout=30.0, max_retries=2) as client:
            extractor = InvoiceExtractor(client)
            pipeline = DocumentPipeline(extractor)

            invoice = pipeline.process(args.file)

        print(invoice.model_dump_json(indent=2))

        return 0

    except (
        DocumentIngestionError,
        InvoiceExtractionError,
        InvoiceValidationError,
        OpenAIError,
    ) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
