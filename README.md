<div align="center">

# BhojpuriCorpus

**One of the largest publicly available, cleaned, and deduplicated monolingual pretraining corpora for Bhojpuri (`bho`) — 18.50M words (~24.97M est. tokens) across 386,032 documents from 13 public sources.**

[![Hugging Face](https://img.shields.io/badge/%F0%9F%A4%97%20Hugging%20Face-Satyam810%2FBhojpuriCorpus-FFD21E?style=flat-square)](https://huggingface.co/datasets/Satyam810/BhojpuriCorpus)
[![Code License](https://img.shields.io/badge/Code-Apache%202.0-blue?style=flat-square)](LICENSE)
[![Data License](https://img.shields.io/badge/Data-Mixed%20(see%20table)-lightgrey?style=flat-square)](#licensing)
[![Language](https://img.shields.io/badge/Language-bho%20%7C%20Deva-2ea44f?style=flat-square)](https://iso639-3.sil.org/code/bho)
[![Words](https://img.shields.io/badge/Words-18.50M-brightgreen?style=flat-square)](#statistics--sources)

</div>

---

## Overview

Bhojpuri (`bho`, Devanagari script) is spoken by ~50.5M people in India (2011 Census; 52–55M+ globally) yet remains underrepresented in LLM pretraining and excluded from India's Eighth Schedule. **BhojpuriCorpus** unifies **13** public academic, encyclopedic, speech-transcript, parallel-target, and web sources into one standardized corpus, with **per-record license provenance** and **global deduplication**.

* **Scale:** **18,499,615** words · **~24,974,480** est. tokens (1.35×) · **386,032** docs · **344,449** vocab size (mean: `47.92`, median: `13.0`, min: `1`, max: `70,894` words).
* **Filtering:** Parsed **509,733** raw docs; removed **123,701** (`63,799` duplicates, `58,815` language-filtered, `1,087` cleaned).
* **Host:** Parquet (`~93.4 MB`), JSONL (`~294 MB`), and CSV (`~272 MB`) on [Hugging Face](https://huggingface.co/datasets/Satyam810/BhojpuriCorpus).

### Comparison with Public Bhojpuri Corpora

Ranked by **words/tokens**, BhojpuriCorpus (**18.50M words**) is larger than **FineWeb-2 `bho_Deva` (~13.5M tokens)**, **GlotCC-V1 `bho_Deva` (949 rows)**, **Bhojpuri Wikipedia (~9,456 articles)**, and **UD_Bhojpuri-BHTB (6,664 tokens)**; among published web-scale releases, **HPLT v2.0 `bho-Deva` (39.34M words)** is larger in raw word count, and **AI4Bharat Sangraha** includes a `bho` split.

| Corpus | Words / Tokens | # Docs / Rows | Dedup & Cleaning | License | Source |
| :--- | :---: | :---: | :--- | :--- | :--- |
| **HPLT v2.0 (`bho-Deva`)** | **39.34M words** (`wc`) | ~226,960 | HPLT v2 cleaning, LID, doc dedup | CC0 / Web crawl | [hplt-project.org](https://hplt-project.org/datasets/v2.0) |
| **BhojpuriCorpus (Ours)** | **18.50M words (~24.97M est.)** | **386,032** | NFC, HTML/template removal, LID, global exact dedup | Mixed (see table) | [HF Dataset](https://huggingface.co/datasets/Satyam810/BhojpuriCorpus) |
| **FineWeb-2 (`bho_Deva`)** | ~13.5M tokens | ~18,700 | GlotLID, quality filters, PII, MinHash LSH | ODC-By 1.0 | [FineWeb-2](https://huggingface.co/datasets/HuggingFaceFW/fineweb-2) |
| **AI4Bharat Sangraha (`bho`)** | 251.3B total (22 langs; `bho` in [paper](https://arxiv.org/abs/2403.06350)) | — | Indic cleaning, OCR, synthetic, doc dedup | CC0 / Mixed | [Sangraha](https://huggingface.co/datasets/ai4bharat/sangraha) |
| **Goldfish (`bho_deva`)** | Tiers: 5MB–1GB scaled (~1M–200M base tokens) | — | Goldfish preprocessing, intra-corpus | See source | [fish-food](https://huggingface.co/datasets/goldfish-models/fish-food) |
| **UD_Bhojpuri-BHTB** | 6,664 tokens | 357 sentences | Manual UD/BIS annotation | CC BY-SA 4.0 | [UD_Bhojpuri-BHTB](https://github.com/UniversalDependencies/UD_Bhojpuri-BHTB) |
| **GlotCC-V1 (`bho_Deva`)** | — | 949 | Ungoliant, GlotLID, intra-corpus | CC0 (meta) / CC ToU | [GlotCC-V1](https://huggingface.co/datasets/cis-lmu/GlotCC-V1) |
| **Bhojpuri Wikipedia** | — | ~9,456 articles | Raw MediaWiki XML | CC BY-SA 4.0 | [bh.wikipedia.org](https://bh.wikipedia.org) |
| **mC4 / OSCAR-2301 (`bho`)** | — | — | Web crawl LID & basic/Gopher filtering | ODC-By / CC0 | [mC4](https://huggingface.co/datasets/allenai/c4) · [OSCAR](https://oscar-project.org/) |

*(BhojpuriCorpus ingested a 28,643-doc subset of HPLT; `google/fleurs` does not list `bho_in`, so `fleurs_bhojpuri` comes from a community extraction.)*

---

## Curation Pipeline

```mermaid
flowchart LR
    A["13 Sources\n(509,733 raw)"] --> B["Extract\n(Parallel & Chat)"]
    B --> C["NFC & Clean\n(-1,087)"]
    C --> D["Language ID\n(-58,815)"]
    D --> E["Global Dedup\n(-63,799)"]
    E --> F["386,032 Docs\n(~24.97M tokens)"]
```

1. **Extraction:** Excluded instruction templates/chat wrappers; stripped English text and alignment metadata from parallel sets (`eng_bho`, `google_smol`).
2. **Normalization (`-1,087`):** Normalized Devanagari to NFC Unicode (prevents NFD/NFC tokenizer fragmentation) and stripped HTML, Wikipedia edit markers, and stray fragments.
3. **Language ID (`-58,815`):** Filtered out Hindi/Awadhi text across partitions to prevent higher-resource drift (original filtering script not archived in this repo).
4. **Global Dedup (`-63,799`):** Deduplicated normalized text strings across all 13 partitions (original dedup script not archived in this repo).

---

## Statistics & Sources

<details>
<summary>📊 Source Distribution & Filtering Breakdown (386,032 retained from 509,733 raw — click to expand)</summary>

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

Full JSON manifest: [`statistics/dataset_statistics.json`](statistics/dataset_statistics.json).

</details>

---

## Quickstart

```bash
git clone https://github.com/Satyam810/BhojpuriCorpus.git
cd BhojpuriCorpus
pip install -r requirements.txt
```

```python
from datasets import load_dataset

# Stream from Hugging Face
ds_stream = load_dataset("Satyam810/BhojpuriCorpus", split="train", streaming=True)
print(next(iter(ds_stream)))

# Commercial-safe subset (excludes CC BY-NC-SA 4.0: jnu_bhltr & iit_bhu)
ds = load_dataset("Satyam810/BhojpuriCorpus", split="train")
NC_LICENSES = {"CC BY-NC-SA 4.0"}
commercial_ds = ds.filter(lambda r: r["license"] not in NC_LICENSES)  # 300,894 docs (77.95%)
```

| Script | Purpose |
| :--- | :--- |
| [`examples/load_corpus.py`](examples/load_corpus.py) | Inspect streamed samples and source breakdown |
| [`examples/train_tokenizer.py`](examples/train_tokenizer.py) | Train a 32K BPE tokenizer on `BhojpuriCorpus` |
| [`examples/generate_audit_sample.py`](examples/generate_audit_sample.py) | Export a 300-doc stratified CSV for manual audit |
| [`examples/benchmark_fertility.py`](examples/benchmark_fertility.py) | Benchmark tokens/word vs. Llama-3 / Gemma |

---

## Schema

| Field | Type | Description |
| :--- | :--- | :--- |
| `id` | `string` | Unique document ID (`bho_corpus_[index]`) |
| `text` | `string` | Preprocessed Bhojpuri text (Devanagari) |
| `source` | `string` | Original source partition name |
| `license` | `string` | License governing that specific record |
| `url` | `string` | Homepage URL of the original source |

---

## Licensing

Code and documentation are licensed under **Apache 2.0** ([`LICENSE`](LICENSE)). Dataset records retain their original source licenses:

| Stated License | Docs | Share | Commercial Use |
| :--- | :---: | :---: | :--- |
| **CC0 1.0** (`hplt`) | 17,778 | 4.61% | Permitted by stated license; underlying text rights may vary |
| **CC-BY-4.0** (8 sources) | 275,430 | 71.35% | Permitted by stated license (with attribution); underlying text rights may vary |
| **CC BY-SA 4.0** (`wikipedia`, `ud_bhtb`) | 7,686 | 1.99% | ShareAlike; permitted by stated license (attribution & ShareAlike) |
| **CC BY-NC-SA 4.0** (`jnu_bhltr`, `iit_bhu`) | 85,138 | 22.05% | **No** (Non-Commercial + ShareAlike) |

<sub>*This summary is for convenience only and does not constitute legal advice.*</sub>

---

## Limitations & Roadmap

**Known Limitations**
* **Domain Skew:** `fish_food` (55.91%) and `jnu_bhltr` (20.69%) account for 76.60% of documents.
* **Orthography & Noise:** Spelling varies across sources; minor Hindi/Awadhi leakage and near-duplicates may remain (exact-only dedup; no automated PII or toxicity filtering).
* **Validation:** Automated corpus counts are verified; manual audit and fertility benchmarks are ready to run via `examples/`.

**Roadmap (v2.0)**
* [ ] MinHash/LSH near-duplicate deduplication
* [ ] Historical Kaithi (`Kthi`) script support
* [ ] Per-document quality scoring & PII scrubbing

---

## Acknowledgements & Citation

<details>
<summary>🙏 Source Credits & Maintainers (click to expand)</summary>

* **Goldfish (`fish-food`):** Tyler A. Chang et al. ([arXiv:2408.10441](https://arxiv.org/abs/2408.10441))
* **HPLT 2.0:** Laurie Burchell, Ona de Gibert et al. ([ACL 2025](https://aclanthology.org/2025.acl-long.479/))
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

<sub>**Release:** `v1.0.0` (2026-07-18) — Initial Hugging Face dataset release & GitHub repository.</sub>
