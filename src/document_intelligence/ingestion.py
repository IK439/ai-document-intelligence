from pathlib import Path

import pymupdf

MAX_FILE_SIZE = 10 * 1024 * 1024
MAX_PAGES = 20
MAX_TEXT_LENGTH = 50_000


class DocumentIngestionError(Exception):
    """Raised when a document cannot be safely processed."""


def validate_file(file_path: Path) -> None:
    if not file_path.is_file():
        raise DocumentIngestionError("File does not exist.")

    if file_path.suffix.lower() != ".pdf":
        raise DocumentIngestionError("Only PDF files are supported.")

    if file_path.stat().st_size > MAX_FILE_SIZE:
        raise DocumentIngestionError("File exceeds the 10 MB limit.")


def extract_text(file_path: Path) -> str:
    try:
        validate_file(file_path)

        with pymupdf.open(file_path) as document:
            # Verify the actual format rather than trusting the extension.
            if not document.is_pdf:
                raise DocumentIngestionError("File is not a valid PDF.")

            if document.needs_pass:
                raise DocumentIngestionError(
                    "Password-protected PDFs are not supported."
                )

            if len(document) > MAX_PAGES:
                raise DocumentIngestionError("Document exceeds the page limit.")

            texts = []
            total_length = 0

            for page in document:
                page_text = page.get_text()

                # Include newline separators in the character limit.
                total_length += len(page_text) + (1 if texts else 0)

                # Enforce the limit early to avoid unnecessary processing.
                if total_length > MAX_TEXT_LENGTH:
                    raise DocumentIngestionError("Document exceeds the text limit.")

                texts.append(page_text)

            text = "\n".join(texts).strip()

            if not text:
                raise DocumentIngestionError("Document contains no extractable text.")

            return text

    except (pymupdf.FileDataError, OSError) as exc:
        raise DocumentIngestionError("Unable to process the PDF document.") from exc
