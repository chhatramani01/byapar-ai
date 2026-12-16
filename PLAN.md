# Byapar AI development plan

| Stage | Evidence or next acceptance test |
|---|---|
| 0.1 · Baseline | Recreate 180k/10k/10k splits, train the CPU model, check ONNX parity, score all held-out messages and run the example in WASM. |
| 0.1 · Release | Install the unpacked browser build on desktop. Check selection, permissions and offline behavior. Verify both Hub uploads with checksums. |
| 0.2 · Realistic language | Collect independent fictional requests and hold out whole catalogs. Include inquiries, no-sale messages and ambiguous numbers. Report false orders separately. |
| 0.3 · Conversation state | Add speaker-aware turns and link corrections to cart items. Test cancellations and changes before enabling any order workflow. |
| 1.0 · Seller pilot | Have consenting sellers review fictional orders. Measure edits, latency and time saved. Keep every export human-controlled. |

## Architecture

Selected text → local tokenizer → 2-block Transformer → intent and per-token roles → catalog and number rules → editable draft → explicit JSON export.

Training uses the same vocabulary and fixed input length as inference. Training data never comes from the extension. Read generate.py to understand labeling, train.py for attention and losses, export.py for graph conversion and extension/parser.mjs for the limitations of catalog matching. A useful first exercise is to add a new color and compare behavior before and after retraining.
