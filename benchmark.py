from pathlib import Path
from statistics import mean, median
from time import perf_counter

from document_intelligence.ingestion import extract_text


def benchmark() -> None:
    files = sorted(Path("samples").glob("*.pdf"))

    if not files:
        raise SystemExit("No sample PDFs found.")

    durations = []
    total_characters = 0

    for file_path in files:
        start = perf_counter()
        text = extract_text(file_path)
        duration = perf_counter() - start

        durations.append(duration)
        total_characters += len(text)

    total_time = sum(durations)

    print("\nDocument Ingestion Benchmark")
    print("-" * 40)
    print(f"Documents processed: {len(files)}")
    print(f"Characters extracted: {total_characters}")
    print(f"Total duration: {total_time:.4f}s")
    print(f"Average latency: {mean(durations) * 1000:.2f}ms")
    print(f"Median latency: {median(durations) * 1000:.2f}ms")
    print(f"Maximum latency: {max(durations) * 1000:.2f}ms")
    print(f"Throughput: {len(files) / total_time:.2f} documents/s")


if __name__ == "__main__":
    benchmark()
