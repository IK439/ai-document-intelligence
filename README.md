# AI Document Intelligence

An AI-powered document processing engine that transforms unstructured PDF invoices into structured, machine-readable financial data through schema-constrained LLM extraction and deterministic business validation.

## Features

- PDF document ingestion and text extraction.
- OpenAI-powered structured data extraction.
- Pydantic schema enforcement.
- Deterministic financial consistency validation.
- Decimal-based financial arithmetic.
- File size, page count and text length restrictions.
- Corrupted and password-protected document rejection.
- Document prompt injection mitigation.
- Configurable AI model selection.
- Provider timeouts, retries and output token restrictions.
- Command-line interface with structured JSON output.
- Reproducible document ingestion benchmarking.
- Successfully verified live API execution.
- 42 passing automated tests.

## Architecture

```mermaid
flowchart TD
    A[PDF Invoice] --> B[Document Ingestion]
    B --> C{Valid Document?}
    C -->|Yes| D[Text Extraction]
    C -->|No| J[Error Handling]
    D --> E[OpenAI Structured Extraction]
    E --> F[Pydantic Schema Validation]
    F --> G[Deterministic Business Validation]
    G --> H{Financially Consistent?}
    H -->|Yes| I[Structured JSON Output]
    H -->|No| J
    E -->|Provider Failure| J
    F -->|Invalid Schema| J
```

## Validation Strategy

| Validation Layer | Responsibility |
|---|---|
| Document ingestion | File format, size, page count and text length |
| Schema validation | Required fields, data types and value constraints |
| Line item validation | Quantity multiplied by unit price |
| Subtotal validation | Sum of all line item totals |
| Financial validation | Subtotal plus tax equals invoice total |
| Date validation | Due date cannot precede invoice date |

Financial calculations use decimal arithmetic with a configurable rounding tolerance.

Deterministic validation reduces reliance on AI judgement and avoids unnecessary API calls.

## Performance Benchmark

Benchmark conducted locally using 10 synthetic PDF invoices.

| Metric | Result |
|---|---:|
| Documents processed | 10 |
| Characters extracted | 2,420 |
| Total duration | 0.0180s |
| Average latency | 1.80ms |
| Median latency | 1.11ms |
| Maximum latency | 7.84ms |
| Throughput | 554.28 documents/s |

The benchmark measures sequential local document ingestion performance, excluding AI inference, network latency and business validation.

## Technology Stack

- Python 3.12
- PyMuPDF
- Pydantic
- OpenAI SDK
- python-dotenv
- Pytest
- Ruff

## Getting Started

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
python generate_samples.py
```

Sample documents are generated locally using synthetic invoice data.

Automated tests and ingestion benchmarks require no API credentials.

## Live Execution

Copy `.env.example` to `.env` and configure your OpenAI API key.

```bash
python main.py samples/invoice_001.pdf
```

The default extraction model is `gpt-4.1-mini`.

Live execution incurs API charges.

## Example Output

```json
{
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
      "total": "100.00"
    }
  ],
  "subtotal": "100.00",
  "tax": "20.00",
  "total": "120.00"
}
```

## Live AI Verification

A live extraction was successfully performed against a synthetic PDF invoice.

| Verification | Result |
|---|---|
| OpenAI connectivity | Passed |
| Structured output compatibility | Passed |
| Extracted field accuracy | All fields matched |
| Financial consistency | Passed |
| JSON serialisation | Passed |

All extracted values matched the original invoice. This verifies live provider integration but does not establish general extraction accuracy.

## Testing

```bash
python -m pytest -q
```

The automated test suite covers document ingestion, resource restrictions, schema validation, financial inconsistencies, provider failures and pipeline orchestration.

| Component | Passing Tests |
|---|---:|
| Document ingestion | 9 |
| Schema validation | 14 |
| Business validation | 8 |
| AI extraction | 7 |
| Processing pipeline | 4 |
| **Total** | **42** |

AI provider calls are mocked during automated testing to eliminate API costs and external service dependencies.

**Current result: 42 passing tests.**

Linting and formatting checks also passed.

```bash
ruff check .
ruff format --check .
```

## Benchmarking

```bash
python generate_samples.py
python benchmark.py
```

## Engineering Considerations

- Modular architecture and separation of concerns.
- Dependency injection for isolated testing.
- Schema-constrained AI response generation.
- Deterministic validation of probabilistic AI outputs.
- Precision-safe financial arithmetic.
- Fail-fast resource validation.
- Exception translation and consistent error handling.
- Defensive handling of untrusted document content.
- Cost-aware API integration.
- Credential isolation through environment variables.
- Explicit disabling of API response storage.

## Limitations

- Supports text-based PDF invoices only.
- OCR and scanned document processing are outside the current scope.
- Extraction is restricted to a fixed invoice schema.
- Complex invoice layouts, discounts and credit notes are not explicitly supported.
- Financial rounding tolerance is simplified.
- Currency validation checks formatting rather than recognised currency membership.
- Prompt injection mitigation does not guarantee adversarial resistance.
- Financial consistency does not guarantee factual extraction accuracy.
- Disabling API response storage does not guarantee zero provider-side data retention.
- Resource restrictions do not replace sandboxed processing of hostile documents.
- Live extraction has been verified against only one synthetic invoice.
- Benchmark results exclude AI inference and network latency and are based on a small, uniform dataset.