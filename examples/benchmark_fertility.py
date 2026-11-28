"""Compare tokenizer fertility (tokens/word) on a held-out BhojpuriCorpus sample."""

import argparse
from pathlib import Path

from datasets import load_dataset
from tokenizers import Tokenizer
from transformers import AutoTokenizer

DATASET_ID = "Satyam810/BhojpuriCorpus"


def measure_hf_tokenizer(model_id: str, texts: list[str], total_words: int) -> float | None:
    """Return tokens-per-word fertility for a Hugging Face Hub tokenizer."""
    try:
        tok = AutoTokenizer.from_pretrained(model_id)
    except Exception as exc:
        print(f"Skipping {model_id}: {exc}")
        return None
    total_tokens = sum(len(tok.encode(t, add_special_tokens=False)) for t in texts)
    return total_tokens / total_words


def main() -> None:
    """Benchmark custom BPE vs. pretrained multilingual tokenizers on 1,000 docs."""
    parser = argparse.ArgumentParser(description="Benchmark Bhojpuri tokenizer fertility.")
    parser.add_argument(
        "--bpe-path",
        type=Path,
        default=Path("tokenizer_output/tokenizer.json"),
        help="Path to custom trained tokenizer.json.",
    )
    parser.add_argument(
        "--skip",
        type=int,
        default=50000,
        help="Leading docs to skip so evaluation uses held-out docs (default: 50000).",
    )
    parser.add_argument(
        "--eval-docs",
        type=int,
        default=1000,
        help="Number of held-out documents to evaluate (default: 1000).",
    )
    parser.add_argument(
        "--baselines",
        nargs="+",
        default=["google/gemma-2-2b", "meta-llama/Meta-Llama-3-8B"],
        help="Hugging Face tokenizer IDs to compare against.",
    )
    args = parser.parse_args()

    ds = load_dataset(DATASET_ID, split="train", streaming=True)
    texts: list[str] = []
    for idx, row in enumerate(ds):
        if idx < args.skip:
            continue
        text = row["text"].strip()
        if text:
            texts.append(text)
        if len(texts) >= args.eval_docs:
            break

    total_words = sum(len(t.split()) for t in texts)
    print(f"Evaluated on {len(texts)} held-out docs ({total_words:,} words)\n")

    if args.bpe_path.exists():
        bpe = Tokenizer.from_file(str(args.bpe_path))
        bpe_tokens = sum(len(bpe.encode(t).ids) for t in texts)
        print(f"Custom BPE ({args.bpe_path}): {bpe_tokens / total_words:.3f} tokens/word")
    else:
        print(f"Custom BPE not found at {args.bpe_path} (run examples/train_tokenizer.py first)")

    for model_id in args.baselines:
        fertility = measure_hf_tokenizer(model_id, texts, total_words)
        if fertility is not None:
            print(f"{model_id}: {fertility:.3f} tokens/word")


if __name__ == "__main__":
    main()
