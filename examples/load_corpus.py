"""Load and inspect Satyam810/BhojpuriCorpus from Hugging Face."""

import argparse
from collections import Counter

from datasets import load_dataset

DATASET_ID = "Satyam810/BhojpuriCorpus"


def main() -> None:
    """Stream or load BhojpuriCorpus and print sample documents."""
    parser = argparse.ArgumentParser(description="Inspect BhojpuriCorpus from Hugging Face.")
    parser.add_argument(
        "--streaming",
        action="store_true",
        help="Stream records instead of downloading the full dataset.",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=5,
        help="Number of sample records to display (default: 5).",
    )
    args = parser.parse_args()

    dataset = load_dataset(DATASET_ID, split="train", streaming=args.streaming)
    source_counts: Counter[str] = Counter()

    print(f"Loaded {DATASET_ID} (streaming={args.streaming})\n")
    for idx, record in enumerate(dataset):
        source_counts[record["source"]] += 1
        if idx < args.limit:
            preview = record["text"][:160].replace("\n", " ")
            print(f"[{record['id']}] source={record['source']} | license={record['license']}")
            print(f"  {preview}...\n")
        if args.streaming and idx + 1 >= max(args.limit, 1000):
            break

    print("Sampled source distribution:", dict(source_counts))


if __name__ == "__main__":
    main()
