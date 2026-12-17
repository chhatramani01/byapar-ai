# Byapar AI v0.2 execution ledger

Author: Chhatramani Yadav (GitHub chhatramani01, Hugging Face chhatramani)
Started: 2026-12-16 (Asia/Katmandu). Status: **preview / in progress — not a release.**

## Verified starting point (2026-12-16)

- GitHub `chhatramani01/byapar-ai` main SHA inspected:
  `7f02edc5fcf4bfbecb2cf28de2bb9a0c57906cd4` (no tags found in clone).
- Hugging Face model `chhatramani/byapar-ai` SHA
  `bfbc04d03d03fe9eb67c7c1f8188c7b99dd55dad`, files: README.md, config.json,
  metrics.json, model.onnx, parser-metrics.json.
- Hugging Face dataset `chhatramani/byapar-orders` SHA
  `f66ef0dc8e36d986359c3427cad4d8b30f6af1a8`, files: README.md,
  train/dev/test.jsonl.gz. Its card states it is the seeded-generator corpus.
- v0.1 reproduced locally without regenerating data:
  `python3 hf_connector.py` → "Checked 9 release files";
  `sha256sum -c release.sha256` → all 9 OK;
  legacy counts counted from the shipped gzip files: train 180,000,
  dev 10,000, test 10,000 (messages, not conversations);
  `npm ci && npm run build && npm test` → passed (11 fixture parses printed).
- v0.1 facts confirmed from repo: 47 usable input words (length 48 with CLS),
  ~1.27M-parameter Transformer (README), catalog rules, MV3 popup extension
  with activeTab+scripting only.
- Local machine: Python 3.12.3, Node v24.22.1, 4 CPUs, ~7.8 GiB RAM,
  no GPU, PyTorch not installed. Training at target scale needs the
  Kaggle/Colab T4 path in the spec or a CPU pilot only.

## Conflicts / blockers recorded, not silently resolved

1. The master brief says preserve v0.1 (data, model, tags) and publish v0.2
   as a distinct configuration/revision. The chat instruction afterwards said
   "Delete old HF dataset and model & update github codes." Deletion is
   irreversible and contradicts the brief, so **nothing has been deleted**.
   Needs the owner's explicit confirmation of exactly what to delete, and
   only after a verified v0.2 replacement exists.
2. GitHub connector status: `not_connected`. No push is possible until the
   owner connects GitHub and selects this repository.
3. No Hugging Face token is available in this environment (the existing
   workflow expects an `HF_TOKEN` Actions secret). No HF upload or deletion
   is possible from here until access is provided through that secret or a
   secure connection. Tokens must never be pasted in chat.
4. 200,000 LLM-authored conversations cannot be authored in one session.
   Per brief §2, genuine partial data is preserved with actual counts and a
   resumable batch plan; missing output is never replaced by a generator.

## Data authorship rule (binding for v0.2)

Every v0.2 conversation is composed from scratch by Muse (the language
model). No seed generators, templates, slot filling, paraphrase families or
legacy procedural data in v0.2 training/tokenizer/dev/test. Code only
schedules, validates, deduplicates, computes offsets, splits and scores.

Batch plan: pilot 400 (100/group) → 5K → 25K → 50K → 100K → 200K,
each batch a separate JSONL file under `v2/data/` with provenance
(batch id, authoring system, prompt revision, accepted/rejected counts,
content hash) recorded in `v2/data/PROVENANCE.md`.

## Resume steps

1. Owner: connect GitHub (link given in chat) and select `byapar-ai`;
   confirm preserve-vs-delete for the old HF repos.
2. Continue authoring pilot batches until 100/group, validating each with
   `python3 v2/tools/validate_dataset.py v2/data/pilot/*.jsonl`.
3. Train pilot model (`v2/model/train.py`), export ONNX, benchmark.
4. Only then scale batches and prepare publication allowlist/manifest.

## Update 2026-12-16 evening

- Pilot batches 001-003 authored and validated: 300/400 conversations
  (75/group), all LLM-authored from scratch. Batch 004 in progress.
- GitHub connected by owner; repository access verified as
  chhatramani01. Remote branch `v0.2` created from main and snapshot
  pushed: commit c9a21ff8a38cf4cabc97c3b380df370411e6f304
  (25 text files under v2/; binary sample XLSX excluded from snapshot).
  Main/v0.1 untouched. Nothing deleted on Hugging Face.
- PyTorch 2.15.0+cpu and onnxruntime 1.32.0 installed in local venv.
  Model parameter count measured: 6,647,573 (6.65M) at 10K vocab.
- Pilot smoke training on 300 conversations started; results are
  pipeline verification only, not a release model or benchmark claim.
