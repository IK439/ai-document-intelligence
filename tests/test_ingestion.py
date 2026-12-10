from pathlib import Path

import pymupdf
import pytest

from document_intelligence.ingestion import (
    DocumentIngestionError,
    extract_text,
)


def create_pdf(file_path: Path, text: str = "") -> Path:
    with pymupdf.open() as document:
        page = document.new_page()

        if text:
            page.insert_text((72, 72), text)

        document.save(file_path)

    return file_path


def test_extract_valid_pdf(tmp_path):
    file_path = create_pdf(tmp_path / "invoice.pdf", "Invoice 001")

    assert extract_text(file_path) == "Invoice 001"


def test_missing_file(tmp_path):
    with pytest.raises(DocumentIngestionError, match="does not exist"):
        extract_text(tmp_path / "missing.pdf")


def test_unsupported_file_type(tmp_path):
    file_path = tmp_path / "invoice.txt"
    file_path.write_text("Invoice 001")

    with pytest.raises(DocumentIngestionError, match="Only PDF"):
        extract_text(file_path)


def test_empty_document(tmp_path):
    file_path = create_pdf(tmp_path / "empty.pdf")

    with pytest.raises(DocumentIngestionError, match="no extractable text"):
        extract_text(file_path)


def test_corrupted_pdf(tmp_path):
    file_path = tmp_path / "corrupted.pdf"
    file_path.write_bytes(b"Invalid PDF content")

    with pytest.raises(DocumentIngestionError):
        extract_text(file_path)


def test_oversized_file(tmp_path, monkeypatch):
    monkeypatch.setattr("document_intelligence.ingestion.MAX_FILE_SIZE", 10)

    file_path = create_pdf(tmp_path / "large.pdf", "Invoice 001")

    with pytest.raises(DocumentIngestionError, match="file exceeds|File exceeds"):
        extract_text(file_path)


def test_page_limit(tmp_path, monkeypatch):
    monkeypatch.setattr("document_intelligence.ingestion.MAX_PAGES", 1)

    file_path = tmp_path / "multiple_pages.pdf"

    with pymupdf.open() as document:
        document.new_page()
        document.new_page()
        document.save(file_path)

    with pytest.raises(DocumentIngestionError, match="page limit"):
        extract_text(file_path)


def test_text_limit(tmp_path, monkeypatch):
    monkeypatch.setattr("document_intelligence.ingestion.MAX_TEXT_LENGTH", 5)

    file_path = create_pdf(tmp_path / "invoice.pdf", "Invoice 001")

    with pytest.raises(DocumentIngestionError, match="text limit"):
        extract_text(file_path)


def test_password_protected_pdf(tmp_path):
    file_path = tmp_path / "protected.pdf"

    with pymupdf.open() as document:
        document.new_page()
        document.save(
            file_path,
            encryption=pymupdf.PDF_ENCRYPT_AES_256,
            owner_pw="owner-password",
            user_pw="user-password",
        )

    with pytest.raises(DocumentIngestionError, match="Password-protected"):
        extract_text(file_path)
