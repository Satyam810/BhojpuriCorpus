"""Generate a stratified 300-document CSV sample for manual linguistic auditing."""

import argparse
import csv
import math
import random
from collections import defaultdict
from pathlib import Path

from datasets import load_dataset

DATASET_ID = "Satyam810/BhojpuriCorpus"


def main() -> None:
    """Sample 300 documents stratified proportionally by source and write audit CSV."""
    parser = argparse.ArgumentParser(description="Create stratified manual audit CSV.")
    parser.add_argument("--total", type=int, default=300, help="Total sample size (default: 300).")
    parser.add_argument("--seed", type=int, default=42, help="Random seed (default: 42).")
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("audit_sample.csv"),
        help="Output CSV path (default: audit_sample.csv).",
    )
    args = parser.parse_args()

    rng = random.Random(args.seed)
    ds = load_dataset(DATASET_ID, split="train")

    by_source: dict[str, list[dict]] = defaultdict(list)
    for row in ds:
        by_source[row["source"]].append(row)

    total_docs = len(ds)
    sampled: list[dict] = []
    for source, rows in sorted(by_source.items()):
        quota = max(1, math.floor(args.total * (len(rows) / total_docs)))
        k = min(quota, len(rows))
        sampled.extend(rng.sample(rows, k))

    # Top up or trim to exact target size
    if len(sampled) < args.total:
        sampled_ids = {r["id"] for r in sampled}
        remaining = [r for r in ds if r["id"] not in sampled_ids]
        sampled.extend(rng.sample(remaining, args.total - len(sampled)))
    elif len(sampled) > args.total:
        sampled = rng.sample(sampled, args.total)

    rng.shuffle(sampled)

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["id", "source", "license", "text", "is_bhojpuri", "has_noise", "notes"],
        )
        writer.writeheader()
        for row in sampled:
            writer.writerow(
                {
                    "id": row["id"],
                    "source": row["source"],
                    "license": row["license"],
                    "text": row["text"],
                    "is_bhojpuri": "",
                    "has_noise": "",
                    "notes": "",
                }
            )

    print(f"Wrote {len(sampled)} stratified rows to {args.output}")


if __name__ == "__main__":
    main()
