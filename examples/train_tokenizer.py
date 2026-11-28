"""Train a Hugging Face BPE tokenizer on Satyam810/BhojpuriCorpus."""

import argparse
from pathlib import Path

from datasets import load_dataset
from tokenizers import Tokenizer
from tokenizers.models import BPE
from tokenizers.pre_tokenizers import Whitespace
from tokenizers.trainers import BpeTrainer

DATASET_ID = "Satyam810/BhojpuriCorpus"


def iter_texts(max_docs: int):
    """Yield Bhojpuri text documents from the streamed Hugging Face dataset."""
    dataset = load_dataset(DATASET_ID, split="train", streaming=True)
    for idx, record in enumerate(dataset):
        if idx >= max_docs:
            break
        text = record.get("text", "").strip()
        if text:
            yield text


def main() -> None:
    """Train and save a BPE tokenizer on BhojpuriCorpus."""
    parser = argparse.ArgumentParser(description="Train a BPE tokenizer on BhojpuriCorpus.")
    parser.add_argument("--vocab-size", type=int, default=32000, help="Target vocabulary size.")
    parser.add_argument(
        "--max-docs",
        type=int,
        default=50000,
        help="Maximum documents to stream for training (default: 50000).",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("tokenizer_output"),
        help="Directory to save tokenizer.json.",
    )
    args = parser.parse_args()

    tokenizer = Tokenizer(BPE(unk_token="<unk>"))
    tokenizer.pre_tokenizer = Whitespace()
    trainer = BpeTrainer(
        vocab_size=args.vocab_size,
        special_tokens=["<pad>", "<unk>", "<s>", "</s>"],
    )

    print(f"Training BPE tokenizer (vocab_size={args.vocab_size}, max_docs={args.max_docs})...")
    tokenizer.train_from_iterator(iter_texts(args.max_docs), trainer=trainer)

    args.output_dir.mkdir(parents=True, exist_ok=True)
    out_path = args.output_dir / "tokenizer.json"
    tokenizer.save(str(out_path))
    print(f"Saved tokenizer to {out_path}")


if __name__ == "__main__":
    main()
