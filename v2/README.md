# Byapar AI v0.2 — preview in progress (not a release)

Offline order-drafting assistant for Nepali social sellers, by
Chhatramani Yadav. v0.1 (repo root) is preserved untouched; everything
v0.2 lives under `v2/` on the `v0.2` branch until verified for release.

## What exists so far (verified, 2026-12-16)

- `docs/EXECUTION_LEDGER.md` — inspected SHAs, reproduced v0.1 tests,
  recorded blockers (GitHub not connected, no HF token here, and the
  preserve-v0.1 vs delete-old-HF conflict awaiting owner confirmation).
- `data/SCHEMA.md` + `tools/validate_dataset.py` — conversation schema and
  validator (evidence quotes must be exact substrings; offsets computed;
  duplicates, phone numbers and invented payment verification rejected).
- `data/pilot/` — LLM-authored pilot conversations, authored from scratch
  by Muse in resumable batches. **Actual counts are in
  `data/PROVENANCE.md`; the 400 pilot and 200,000 target are not yet
  reached and must not be claimed.**
- `model/model.py` — 6-layer Transformer encoder, width 256, 4 heads,
  FFN 768, 512-token context, status + span heads (parameter count printed
  by the module; ~6–7M at 10K vocab).
- `model/tokenizer.py` — byte-level BPE trained only on v0.2 authored data.
- `model/train.py` — resumable training (dynamic padding, AMP on CUDA,
  gradient accumulation/clipping, early stopping). Pilot-scale only until
  data milestones are reached; Kaggle/Colab T4 path for full training.
- `model/export_onnx.py` — FP32 ONNX export, PyTorch/ONNX parity check,
  CPU latency, INT8 dynamic quantization attempt with honest reporting.
- `extension/export.mjs` — dependency-free CSV (UTF-8 BOM, one row per
  item, formula-injection neutralized) and genuine XLSX (Orders / Items /
  Needs Review, order-level fee/discount counted once), plus exact-host
  HTTPS social-link validation. Tested by `tests/test_export.mjs` and
  reopened with openpyxl.

## Not done yet

Full 400 pilot → 5K/25K/50K/100K/200K authored batches; sealed test set;
trained/benchmarked v0.2 model; MV3 side-panel extension with the new
model bundled; evaluation figures from real metrics; publication to
GitHub/Hugging Face. Nothing here is published, and no old Hugging Face
dataset or model has been deleted.

## Data rule

Every v0.2 conversation is composed from scratch by the language model.
No generators, templates, slot filling, paraphrase families, or legacy
procedural data in v0.2 training, tokenizer fitting, dev or test.
