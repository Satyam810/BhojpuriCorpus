<div align="center">

<img src="assets/hero.svg" alt="BhojpuriCorpus — Monolingual Pretraining Corpus for Bhojpuri" width="100%" />

<br/><br/>

[![Hugging Face](https://img.shields.io/badge/%F0%9F%A4%97%20Hugging%20Face-Satyam810%2FBhojpuriCorpus-FFD21E?style=for-the-badge)](https://huggingface.co/datasets/Satyam810/BhojpuriCorpus)
[![Code License](https://img.shields.io/badge/Code-Apache%202.0-0969da?style=for-the-badge)](LICENSE)
[![Data License](https://img.shields.io/badge/Data-Mixed%20Open-6e7781?style=for-the-badge)](#licensing)
[![Language](https://img.shields.io/badge/bho-Devanagari-2ea44f?style=for-the-badge)](https://iso639-3.sil.org/code/bho)
[![CI](https://github.com/Satyam810/BhojpuriCorpus/actions/workflows/ci.yml/badge.svg)](https://github.com/Satyam810/BhojpuriCorpus/actions/workflows/ci.yml)

</div>

---

## Overview

Bhojpuri (`bho`, Devanagari script) is spoken by roughly 50.5 million people in India (2011 Census; 52–55M+ globally), yet remains excluded from the Eighth Schedule of the Indian Constitution and severely underrepresented in language model pretraining. **BhojpuriCorpus** consolidates 13 public academic, encyclopedic, speech-transcript, parallel-target, and web-crawl sources into one cleaned, globally deduplicated monolingual corpus with per-record license provenance.

| Words | Measured Tokens (12K BPE) | Documents | Vocabulary Size | Raw → Retained | Formats (Hugging Face) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **18,499,615** | **38,779,392** (~2.10 tok/word; 1.35× est.: ~24.97M) | **386,032** | **344,449** | **509,733 → 386,032** | Parquet · JSONL · CSV |

---

## Comparison with Public Bhojpuri Corpora

Ranked against active public Bhojpuri releases, BhojpuriCorpus provides ~11.8× more documents than HPLT v3.0 (`bho_Deva`) and ~1.8× more estimated tokens than FineWeb-2 (`bho_Deva`), while unifying 13 heterogeneous sources under explicit per-record licensing.

| Corpus | Words / Tokens | Documents | Source |
| :--- | :---: | :---: | :--- |
| **BhojpuriCorpus** | **18.50M words (~24.97M est.)** | **386,032** | [Hugging Face](https://huggingface.co/datasets/Satyam810/BhojpuriCorpus) |
| HPLT v3.0 (`bho_Deva`) | 26.88M Gemma-3 tokens | ~32,790 | [hplt-project.org](https://hplt-project.org/datasets/v3.0) |
| FineWeb-2 (`bho_Deva`) | ~13.5M tokens | ~18,700 | [HuggingFaceFW/fineweb-2](https://huggingface.co/datasets/HuggingFaceFW/fineweb-2) |
| AI4Bharat Sangraha (`bho`) | 251.3B (22 langs) | — | [ai4bharat/sangraha](https://huggingface.co/datasets/ai4bharat/sangraha) |
| UD_Bhojpuri-BHTB | 6,664 tokens | 357 | [UniversalDependencies](https://github.com/UniversalDependencies/UD_Bhojpuri-BHTB) |

Note: HPLT v2.0 (39.34M uncleaned deduplicated words) is deprecated by HPLT in favor of v3.0. Because `google/fleurs` does not include `bho_in`, the `fleurs_bhojpuri` partition is drawn from a community extraction.

---

## Curation Pipeline

```mermaid
flowchart LR
    A["13 Sources\n(509,733 raw)"] --> B["Extraction\n(Parallel & Chat)"]
    B --> C["NFC & Clean\n(-1,087)"]
    C --> D["Language ID\n(-58,815)"]
    D --> E["Global Dedup\n(-63,799)"]
    E --> F["386,032 Docs\n(~24.97M tokens)"]
```

1. **Extraction:** Excluded instruction-tuning templates and conversational chat wrappers; stripped English text and alignment metadata from parallel corpora (`eng_bho`, `google_smol`).
2. **Normalization (-1,087):** Normalized Devanagari text to NFC Unicode to avoid subword fragmentation from combining characters, and removed HTML tags, Wikipedia edit markers, and stray punctuation fragments.
3. **Language Identification (-58,815):** Filtered out Hindi and Awadhi text across partitions to reduce cross-lingual contamination.
4. **Global Deduplication (-63,799):** Deduplicated normalized strings globally across all 13 partitions.

<details>
<summary>Source Distribution & Filtering Breakdown (386,032 retained from 509,733 raw)</summary>

| Source | Raw | Clean | Lang | Dup | Retained | Share | License |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `fish_food` | 262,243 | 512 | 35,942 | 9,976 | **215,813** | 55.91% | CC-BY-4.0 |
| `jnu_bhltr` | 118,070 | 200 | 7,127 | 30,859 | **79,884** | 20.69% | CC BY-NC-SA 4.0 |
| `eng_bho` | 28,999 | 34 | 1,489 | 567 | **26,909** | 6.97% | CC-BY-4.0 |
| `bhojpuri_lr_v3` | 24,612 | 0 | 1,851 | 950 | **21,811** | 5.65% | CC-BY-4.0 |
| `hplt` | 28,643 | 0 | 6,385 | 4,480 | **17,778** | 4.61% | CC0 |
| `wikipedia` | 8,612 | 0 | 634 | 375 | **7,603** | 1.97% | CC BY-SA 4.0 |
| `kumar_bhojpuri` | 9,239 | 0 | 579 | 2,093 | **6,567** | 1.70% | CC-BY-4.0 |
| `iit_bhu` | 7,800 | 279 | 265 | 2,002 | **5,254** | 1.36% | CC BY-NC-SA 4.0 |
| `fleurs_bhojpuri` | 15,818 | 0 | 1,306 | 11,804 | **2,708** | 0.70% | CC-BY-4.0 |
| `google_smol` | 3,991 | 62 | 3,026 | 59 | **844** | 0.22% | CC-BY-4.0 |
| `glotcc` | 949 | 0 | 17 | 365 | **567** | 0.15% | CC-BY-4.0 |
| `rural_women` | 400 | 0 | 189 | 0 | **211** | 0.05% | CC-BY-4.0 |
| `ud_bhtb` | 357 | 0 | 5 | 269 | **83** | 0.02% | CC BY-SA 4.0 |

Full JSON manifest: [`statistics/dataset_statistics.json`](statistics/dataset_statistics.json). Median document length is 13.0 words (mean: 47.92, min: 1, max: 70,894).

</details>

---

## Usage

```bash
git clone https://github.com/Satyam810/BhojpuriCorpus.git
cd BhojpuriCorpus
pip install -r requirements.txt
```

```python
from datasets import load_dataset

# Stream from Hugging Face without downloading the full dataset
ds_stream = load_dataset("Satyam810/BhojpuriCorpus", split="train", streaming=True)
print(next(iter(ds_stream)))

# Filter out non-commercial sources (CC BY-NC-SA 4.0: jnu_bhltr & iit_bhu)
ds = load_dataset("Satyam810/BhojpuriCorpus", split="train")
NC_LICENSES = {"CC BY-NC-SA 4.0"}
commercial_ds = ds.filter(lambda r: r["license"] not in NC_LICENSES)  # 300,894 docs (77.95%)
```

| Script | Purpose |
| :--- | :--- |
| [`examples/load_corpus.py`](examples/load_corpus.py) | Inspect streamed samples and source distribution |
| [`examples/train_tokenizer.py`](examples/train_tokenizer.py) | Train a 32K BPE tokenizer on BhojpuriCorpus |
| [`examples/generate_audit_sample.py`](examples/generate_audit_sample.py) | Export a 300-document stratified CSV for manual audit |
| [`examples/benchmark_fertility.py`](examples/benchmark_fertility.py) | Benchmark tokens/word against Llama-3 and Gemma tokenizers |

---

## Schema

| Field | Type | Description |
| :--- | :--- | :--- |
| `id` | `string` | Unique document identifier (`bho_corpus_[index]`) |
| `text` | `string` | Preprocessed Bhojpuri text in Devanagari script |
| `source` | `string` | Source partition identifier |
| `license` | `string` | License governing that specific record |
| `url` | `string` | Homepage URL of the original source |

---

## Licensing

Repository code and documentation are licensed under Apache 2.0 ([`LICENSE`](LICENSE)). Dataset records retain their original source licenses:

| Stated License | Docs | Share | Commercial Use |
| :--- | :---: | :---: | :--- |
| **CC0 1.0** (`hplt`) | 17,778 | 4.61% | Permitted\* |
| **CC-BY-4.0** (8 sources) | 275,430 | 71.35% | Permitted\* (with attribution) |
| **CC BY-SA 4.0** (`wikipedia`, `ud_bhtb`) | 7,686 | 1.99% | ShareAlike\* (attribution + ShareAlike) |
| **CC BY-NC-SA 4.0** (`jnu_bhltr`, `iit_bhu`) | 85,138 | 22.05% | No (Non-Commercial + ShareAlike) |

*\*Permitted by the dataset's stated license; rights in underlying text may vary. This summary is not legal advice.*

---

## Limitations & Future Work

* **Domain Skew:** `fish_food` (55.91%) and `jnu_bhltr` (20.69%) account for 76.60% of documents, which biases the corpus toward web and academic prose.
* **Orthography & Residual Noise:** Bhojpuri lacks a universally standardized orthography, so spelling varies across sources. Deduplication is exact-string only, and minor Hindi/Awadhi leakage or unredacted PII/toxicity may remain.
* **Validation:** Automated corpus statistics are verified in [`statistics/dataset_statistics.json`](statistics/dataset_statistics.json); manual linguistic audit and tokenizer-fertility benchmarks are provided as reproducible scripts in `examples/` and have not yet been run.
* **Planned for v2.0:** MinHash/LSH near-duplicate deduplication, historical Kaithi (`Kthi`) script support, per-document quality scoring, and PII scrubbing.

---

## Acknowledgements & Citation

<details>
<summary>Source Credits & Maintainers</summary>

* **Goldfish (`fish-food`):** Tyler A. Chang et al. ([arXiv:2408.10441](https://arxiv.org/abs/2408.10441))
* **HPLT 2.0/3.0:** Laurie Burchell, Ona de Gibert et al. ([ACL 2025](https://aclanthology.org/2025.acl-long.479/))
* **GlotCC-V1:** Amir Hossein Kargaran, François Yvon, Hinrich Schütze ([arXiv:2410.23825](https://arxiv.org/abs/2410.23825))
* **JNU-BHLTR & UD_Bhojpuri-BHTB:** Atul Kr. Ojha, Daniel Zeman et al. ([BHLTR](https://github.com/shashwatup9k/BHLTR), [UD_Bhojpuri-BHTB](https://github.com/UniversalDependencies/UD_Bhojpuri-BHTB))
* **IIT-BHU Linguistic Resources:** NLPRL, IIT (BHU) Varanasi ([Project Varanasi](https://github.com/singhakr/Bhojpuri-Magahi-and-Maithili-Linguistic-Resources))
* **Additional Sources:** Wikimedia Foundation (Bhojpuri Wikipedia) and maintainers of `eng_bho`, `bhojpuri_lr_v3`, `kumar_bhojpuri`, `fleurs_bhojpuri`, `google_smol`, and `rural_women`.

</details>

```bibtex
@misc{kumar2026bhojpuricorpus,
  author       = {Satyam Kumar},
  title        = {BhojpuriCorpus: A Monolingual Pretraining Corpus for Bhojpuri},
  year         = {2026},
  publisher    = {Hugging Face},
  howpublished = {\url{https://huggingface.co/datasets/Satyam810/BhojpuriCorpus}},
  note         = {GitHub: \url{https://github.com/Satyam810/BhojpuriCorpus}}
}
```

Release `v1.0.0` (2026-07-18) — Initial Hugging Face dataset release & GitHub repository.
