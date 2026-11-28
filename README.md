# BhojpuriCorpus

**One of the largest publicly available, cleaned, and deduplicated monolingual pretraining datasets for Bhojpuri (`bho`).**

[![Hugging Face Dataset](https://img.shields.io/badge/%F0%9F%A4%97%20Hugging%20Face-Satyam810%2FBhojpuriCorpus-yellow)](https://huggingface.co/datasets/Satyam810/BhojpuriCorpus)
[![Language](https://img.shields.io/badge/Language-Bhojpuri%20(bho)-blue)](https://iso639-3.sil.org/code/bho)
[![Script](https://img.shields.io/badge/Script-Devanagari%20(Deva)-informational)](https://en.wikipedia.org/wiki/Devanagari)
[![Documents](https://img.shields.io/badge/Documents-386%2C032-brightgreen)](#dataset-statistics)
[![Estimated Tokens](https://img.shields.io/badge/Est.%20Tokens-~24.97M-orange)](#dataset-statistics)
[![License](https://img.shields.io/badge/Code%20License-Apache%202.0-lightgrey)](LICENSE)

> **Dataset Host:** The full dataset (Parquet, JSONL, and CSV formats) is hosted on Hugging Face at **[Satyam810/BhojpuriCorpus](https://huggingface.co/datasets/Satyam810/BhojpuriCorpus)**.  
> This GitHub repository serves as the technical documentation, curation breakdown, statistics manifest, and quickstart codebase.

---

## Overview

Bhojpuri (ISO 639-3: `bho`) is a major Indo-Aryan language spoken by tens of millions of people, yet it remains severely underrepresented in modern Large Language Model (LLM) pretraining corpora. **BhojpuriCorpus** addresses this gap by aggregating, cleaning, language-filtering, and globally deduplicating **13 public Bhojpuri text sources** into a single standardized, pretraining-ready corpus of **386,032 documents** and **~24.97 million estimated tokens**.

## Curation & Filtering Pipeline

Raw low-resource web crawls and multi-source dumps frequently contain Hindi/Awadhi contamination, instruction-tuning templates, HTML noise, and heavy cross-source duplication. Every document in BhojpuriCorpus passed through a multi-stage curation pipeline:

```mermaid
flowchart LR
    A["13 Public Sources\n(509,733 raw docs)"] --> B["Instruction & Parallel\nTarget Extraction"]
    B --> C["NFC Unicode & HTML\nCleaning (-1,087)"]
    C --> D["Grammatical Language\nFiltering (-58,815)"]
    D --> E["Global Deduplication\n(-63,799)"]
    E --> F["BhojpuriCorpus\n(386,032 docs | ~24.97M tokens)"]
```

### Pipeline Stages
1. **Instruction Exclusion:** Excluded instruction-tuning templates and conversational chat segments to preserve natural monolingual prose.
2. **Translation Extraction:** Stripped English translations and alignment metadata from parallel datasets, retaining only monolingual Bhojpuri text.
3. **Unicode & Text Normalization:** Normalized Devanagari text to NFC Unicode and removed HTML tags, Wikipedia section edit markers, and stray numeric/punctuation fragments (`1,087` records removed).
4. **Grammatical Language Identification:** Applied language filtering to remove Hindi and Awadhi text (`58,815` records removed).
5. **Global Deduplication:** Deduplicated normalized text strings globally across all 13 partitions (`63,799` duplicates removed).

---

## Dataset Statistics

All metrics below are verified in [`statistics/dataset_statistics.json`](statistics/dataset_statistics.json):

| Metric | Value |
| :--- | :--- |
| **Final Documents** | **386,032** |
| **Total Words** | **18,499,615** |
| **Estimated Tokens (1.35x)** | **24,974,480** |
| **Vocabulary Size** | **344,449** |
| **Avg. Document Length** | 47.92 words (median: 13.0, max: 70,894) |
| **Raw Documents Parsed** | 509,733 |
| **Total Filtered / Deduplicated** | 123,701 (`63,799` duplicates, `58,815` language-filtered, `1,087` cleaned) |
| **Language / Script** | Bhojpuri (`bho`) / Devanagari (`Deva`) |
| **Formats (on Hugging Face)** | Parquet (~93.4 MB), JSONL (~294 MB), CSV (~272 MB) |

### Source Distribution & Filtering Breakdown

| Source Partition | Domain | Raw Parsed | Clean Removed | Lang Removed | Duplicates Removed | Final Retained | License |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| `fish_food` | Web / Goldfish (`bho_deva`) | 262,243 | 512 | 35,942 | 9,976 | **215,813** | CC-BY-4.0 |
| `jnu_bhltr` | Academic / Literary | 118,070 | 200 | 7,127 | 30,859 | **79,884** | CC BY-NC-SA 4.0 |
| `eng_bho` | Parallel Target | 28,999 | 34 | 1,489 | 567 | **26,909** | CC-BY-4.0 |
| `bhojpuri_lr_v3` | Low-Resource Corpus | 24,612 | 0 | 1,851 | 950 | **21,811** | CC-BY-4.0 |
| `hplt` | HPLT 2.0 Web Crawl | 28,643 | 0 | 6,385 | 4,480 | **17,778** | CC0 |
| `wikipedia` | Bhojpuri Wikipedia | 8,612 | 0 | 634 | 375 | **7,603** | CC BY-SA 4.0 |
| `kumar_bhojpuri` | Public Text Collection | 9,239 | 0 | 579 | 2,093 | **6,567** | CC-BY-4.0 |
| `iit_bhu` | IIT-BHU SSF Chunked | 7,800 | 279 | 265 | 2,002 | **5,254** | CC BY-NC-SA 4.0 |
| `fleurs_bhojpuri` | Google FLEURS Transcripts | 15,818 | 0 | 1,306 | 11,804 | **2,708** | CC-BY-4.0 |
| `google_smol` | Parallel Target | 3,991 | 62 | 3,026 | 59 | **844** | CC-BY-4.0 |
| `glotcc` | GlotCC-V1 Blogs | 949 | 0 | 17 | 365 | **567** | CC-BY-4.0 |
| `rural_women` | ASR Speech Transcripts | 400 | 0 | 189 | 0 | **211** | CC-BY-4.0 |
| `ud_bhtb` | Universal Dependencies BHTB | 357 | 0 | 5 | 269 | **83** | CC BY-SA 4.0 |
| **Total** | **13 Sources** | **509,733** | **1,087** | **58,815** | **63,799** | **386,032** | **Mixed Open** |

---

## Dataset Schema

The dataset contains a single `train` split with 5 fields per record:

* `id` (`string`): Unique document identifier (`bho_corpus_[index]`).
* `text` (`string`): Preprocessed Bhojpuri text in Devanagari script.
* `source` (`string`): Identifier of the original source partition.
* `license` (`string`): License governing the source text.
* `url` (`string`): Homepage URL of the original source.

```json
{
  "id": "bho_corpus_10250",
  "text": "अउर भाषा सभ के तुलना में भोजपुरी में बहुत कम साहित्य उपलब्ध बा, जवना के मुख्य वजह एकरा के सरकारी मान्यता ना मिलल बा।",
  "source": "wikipedia",
  "license": "CC BY-SA 4.0",
  "url": "https://bh.wikipedia.org"
}
```

---

## Quickstart

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Load or Stream from Hugging Face
```python
from datasets import load_dataset

# Stream without downloading the entire dataset upfront
dataset = load_dataset("Satyam810/BhojpuriCorpus", split="train", streaming=True)
print(next(iter(dataset)))
```

Or run the included example scripts:

```bash
# Inspect sample records and source breakdown
python examples/load_corpus.py --streaming --limit 5

# Train a BPE tokenizer on BhojpuriCorpus
python examples/train_tokenizer.py --vocab-size 32000 --max-docs 50000
```

---

## Intended Uses & Limitations

* **Intended Uses:**
  * Training BPE / SentencePiece subword tokenizers for Bhojpuri and Indic NLP.
  * Continual Pre-Training (CPT) of multilingual foundation models to improve Bhojpuri representation.
  * Pretraining small decoder-only Transformer models from scratch.
* **Limitations:**
  * **Orthographic Variation:** Bhojpuri lacks a single universally standardized spelling dictionary, so spelling varies across academic, web, and spoken-transcript partitions.
  * **Scale:** At ~24.97M estimated tokens, training large-parameter models from scratch is data-constrained; continual pretraining or tokenizer adaptation is recommended.

---

## Licensing

* **Code & Documentation:** Licensed under the **Apache License 2.0** (see [`LICENSE`](LICENSE)).
* **Dataset Records:** Distributed under a **mixed open-source license**. Individual records retain their original source licenses (`CC0`, `CC-BY-4.0`, `CC BY-SA 4.0`, or `CC BY-NC-SA 4.0`), recorded in each row's `license` field.

## Citation

If you use **BhojpuriCorpus** in your research or project, please cite:

```bibtex
@misc{kumar2026bhojpuricorpus,
  author = {Satyam Kumar},
  title = {BhojpuriCorpus: A Monolingual Pretraining Corpus for Bhojpuri},
  year = {2026},
  publisher = {Hugging Face},
  howpublished = {\url{https://huggingface.co/datasets/Satyam810/BhojpuriCorpus}},
  note = {GitHub: \url{https://github.com/satyam810/BhojpuriCorpus}}
}
```
