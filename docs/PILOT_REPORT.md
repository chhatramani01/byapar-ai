# Byapar v0.2 pilot report (2026-12-16)

## Dataset pilot — complete

400 LLM-authored conversations, 100 per group (Devanagari, English,
Roman Nepali, mixed), 1,544 turns, validator VALID across all 16 files,
no exact duplicates. Near-duplicate 4-gram shingle screen: highest pair
similarity 0.137, six pairs above 0.08 — no copies, but some shared
phrasing. Status: buyer_confirmed 157, inquiry 95, incomplete 68,
disputed 29, cancelled 28, needs_review 23. Multi-turn 331, multi-item
123. Human-authored examples: 0. A second Muse pass is not human review.
The 200,000 target does not exist; next milestone is 5,000.

Throughput observed: 4 batches of 100 authored in one evening session
with 4 parallel writers per batch. At that rate 5K is multi-day work and
200K is far beyond a single session. Counts stay actuals.

## Pilot smoke training (pipeline proof, not a release model)

Trained on batches 001–003 only (300 conversations, 270 train / 30 dev,
random split — not the sealed-test design), CPU, PyTorch 2.15.0+cpu.

- Tokenizer: byte-level BPE from pilot text only; vocab reached 2,331
  (target 10,000 cannot be filled from 300 conversations).
- Parameters at that vocab: 4,684,309. At 10K vocab the same
  architecture measures 6,647,573 (6.65M), inside the 6–10M target.
- Best dev epoch 3: dev loss 1.606, dev status accuracy 0.60 (30 dev
  conversations — wide uncertainty). Later epochs overfit (train status
  accuracy 0.99, dev loss rising); early stopping fired at epoch 9.
  ~72 s/epoch on this CPU.
- ONNX FP32 export: 18,929,714 bytes, PyTorch/ONNX parity max abs diff
  4.3e-06. INT8 dynamic: 5,041,913 bytes. CPU latency at 128 tokens:
  p50 5.5 ms, p95 69.5 ms (shared, throttled CPU; browser WASM numbers
  still to measure — do not quote these as browser performance).

Conclusion: the pipeline (author → validate → tokenize → train → export
→ quantize → parity) works end to end. Model quality at pilot scale is
not usable for sellers; it needs the 5K+ milestones and proper splits.

## Published so far

GitHub branch `v0.2` pushed (commit
6ce7aa103527cd0bcbf0ba2bc380328f3fc638b7 at pilot completion).
Main/v0.1 untouched. Hugging Face: nothing uploaded, nothing deleted —
preserve-vs-delete decision and HF access still pending.
