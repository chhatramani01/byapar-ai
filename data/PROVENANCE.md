# Byapar AI v0.2 data provenance

Author: Chhatramani Yadav (GitHub chhatramani01, Hugging Face chhatramani)

Every v0.2 conversation is composed from scratch by a language model.
No seed generators, sentence templates, slot replacement, paraphrase
families, or legacy procedurally generated data are used. Code only
validates, counts, deduplicates, and computes offsets.

## Batch pilot-001

- Date: 2026-12-16 (Asia/Katmandu)
- Authoring system: Muse (language model, direct authorship)
- Prompt revision: master-brief-v02 + schema v1
- Method: four parallel writer agents, one per language group, each
  inventing products, voices, and situations independently; dialogue
  written first, annotation derived from the dialogue only.
- Split: `pilot`; source_type: `llm_authored_fictional`
- Progress: 100 of the 400-conversation pilot (25 per group). The
  400 pilot and the 200,000 target do not exist yet.

### Accepted counts

| Group | File | Accepted |
|---|---|---:|
| ne_devanagari | `data/pilot/pilot-001-ne_devanagari.jsonl` | 25 |
| en | `data/pilot/pilot-001-en.jsonl` | 25 |
| roman_ne | `data/pilot/pilot-001-roman_ne.jsonl` | 25 |
| mixed | `data/pilot/pilot-001-mixed.jsonl` | 25 |
| **Total** | | **100** |

- Rejected: 0. Fixed after combined validation: 0 (the combined
  validator run passed on the first attempt; each writer had already
  self-validated its own file, except the English writer, which
  replicated the validator checks independently — the official
  validator was then run on all four files together by the
  coordinator and passed).

### SHA-256 (as printed by `tools/validate_dataset.py`)

- `pilot-001-ne_devanagari.jsonl`: `173410c9561b7bb410e86dae0d0e6e4b27587af41dcccca55213092b88c022cf`
- `pilot-001-en.jsonl`: `e4d542cee0a3202705557f4c7634672364013908a4c81d680b7646e50902a4eb`
- `pilot-001-roman_ne.jsonl`: `3c8b441709246e893a46213d120ae4a6c761e40ecfa0b4a492652d602642867b`
- `pilot-001-mixed.jsonl`: `0c6d6e45f1a8a80e8084dc687b1e71b34e2acbf5d985e8514340a2750dcf765c`

### Distribution (validator output, all four files together)

- total=100, VALID
- Groups: en 25, mixed 25, ne_devanagari 25, roman_ne 25
- Status: buyer_confirmed 43, inquiry 26, incomplete 19,
  cancelled 4, disputed 4, needs_review 4
- Domain: clothing 12, footwear 12, grocery 12, home 12,
  cosmetics 11, electronics 10, accessories 8, gift 8, printing 8,
  other 7
- Turns: multi-turn 80, single-turn 20 (282 turns total)
- Multi-item records: 31

### Additional counts (counting only, from annotations)

- Payment method stated: COD 30, eSewa 6, Khalti 4, Fonepay 4, bank 2
- Buyer claimed paid (verified always false): 11
- Delivery fee stated: 16; discount stated: 5; ward stated: 27
- Records with removed_items: 5; records with unresolved questions: 78

### Known quality weaknesses (honest notes from the writers)

- Dialogue is cleaner and more regularly structured (often
  buyer → seller price → buyer) than real Facebook/WhatsApp threads;
  spelling variation and emoji are light. Later batches should add
  heavier typos/abbreviations and messier turn shapes.
- Some `buyer_confirmed` records still lack exact address or payment
  method (captured in `unresolved`); a stricter annotator might label
  some `incomplete`.
- Annotation judgment calls needing a convention decision before
  scale-up: comparison/alternative inquiries listing both candidate
  products as items (downstream must respect status `inquiry`);
  ambiguous-reference records with a vague product label or empty
  items; total-only prices leaving `unit_price_npr` null; free
  delivery/free item recorded as 0; "Chitwan" recorded as city though
  it is a district; cancelled item sometimes kept in `items` rather
  than moved to `removed_items`.

## Batch pilot-002

- Date: 2026-12-16 (Asia/Katmandu)
- Authoring system: Muse (language model, direct authorship)
- Prompt revision: master-brief-v02 + schema v1 + conventions v2
- Method: four parallel writer agents, one per language group, each
  inventing products, voices, and situations independently from
  scratch; dialogue written first, annotation derived from the
  dialogue only. Writers did not read batch pilot-001 files or any
  legacy data; the coordinator validated all eight pilot files
  (001 + 002) together, which also screens exact-duplicate
  conversations across batches.
- Split: `pilot`; source_type: `llm_authored_fictional`
- IDs: `pilot-ne-0026..0050`, `pilot-en-0026..0050`,
  `pilot-roman-0026..0050`, `pilot-mixed-0026..0050`
- Progress: cumulative pilot count is now 200 of 400 (100 in this
  batch). The 400 pilot and the 200,000 target do not exist yet.

### Accepted counts

| Group | File | Accepted |
|---|---|---:|
| ne_devanagari | `data/pilot/pilot-002-ne_devanagari.jsonl` | 25 |
| en | `data/pilot/pilot-002-en.jsonl` | 25 |
| roman_ne | `data/pilot/pilot-002-roman_ne.jsonl` | 25 |
| mixed | `data/pilot/pilot-002-mixed.jsonl` | 25 |
| **Total** | | **100** |

- Rejected: 0. Fixed after validation: 1 JSON typo in the mixed
  file (line 9), corrected by its writer before the combined run.
  The combined validator run over all eight pilot files passed on
  the first attempt (total=200, VALID, no exact duplicates across
  batches).

### SHA-256 (as printed by `tools/validate_dataset.py`)

- `pilot-002-ne_devanagari.jsonl`: `d210b7cae42e5b25fc23661f5b17f1ebfb3986d87d87949312bce9fcecc7805e`
- `pilot-002-en.jsonl`: `7500750f4f8775d2651be2178312ad3bad9f515354c3c56f6329f3d8c275d38a`
- `pilot-002-roman_ne.jsonl`: `65752177bb1398de291d093c1d5bebac5ddbf57285c4b7bc171b573da280a57b`
- `pilot-002-mixed.jsonl`: `193d11a661fd09418831c2a8f6e8190e218cdc5fb8e7af0bc184d45c05dd4b22`

### Distribution (validator output, this batch's four files together)

- total=100, VALID
- Groups: en 25, mixed 25, ne_devanagari 25, roman_ne 25
- Status: buyer_confirmed 40, inquiry 24, incomplete 16,
  cancelled 8, disputed 6, needs_review 6
- Domain: clothing 12, grocery 12, home 12, footwear 11,
  electronics 10, accessories 9, cosmetics 9, gift 9, other 8,
  printing 8
- Turns: multi-turn 99, single-turn 1 (420 turns total, lengths
  1–7)
- Multi-item records: 40

### Distribution (validator output, all eight pilot files together)

- total=200, VALID
- Groups: en 50, mixed 50, ne_devanagari 50, roman_ne 50
- Status: buyer_confirmed 83, inquiry 50, incomplete 35,
  cancelled 12, disputed 10, needs_review 10
- Domain: clothing 24, grocery 24, home 24, footwear 23,
  cosmetics 20, electronics 20, accessories 17, gift 17,
  printing 16, other 15
- Turns: multi-turn 179, single-turn 21
- Multi-item records: 71

### Additional counts (counting only, from this batch's annotations)

- Payment method stated: COD 25, eSewa 9, Khalti 7, Fonepay 4,
  bank 0, unstated 55
- Buyer claimed paid (verified always false): 13
- Delivery fee stated: 25 (of which free delivery = 0: 5);
  discount stated: 6; ward stated: 35
- Records with removed_items: 13; records with unresolved
  questions: 81; records containing emoji: 10
- Records with empty items: 14 (8 cancelled with the item only in
  removed_items, 6 needs_review with unresolvable reference)

### Conventions applied (settled after pilot-001)

- Cancelled/removed items only in `removed_items`; comparison
  inquiries may list candidates in `items` with status `inquiry`;
  total-only price leaves `unit_price_npr` null; free delivery/item
  recorded as 0; district-only location has city null with the
  district in landmark; ambiguous unresolvable reference has
  `items: []` and status `needs_review`; `buyer_confirmed` requires
  the buyer explicitly confirming item + quantity; a seller
  suggestion alone never confirms.

### Known quality weaknesses (honest notes from the writers)

- Turn-length spread is narrower than aimed for: lengths run 1–7
  with only one single-turn chat and no 8–10-turn chats; most
  records are 3–6 turns.
- Texture is messier than pilot-001 (typos, abbreviations, bursts,
  voice-note references, mixed digits, smaller towns, fresh product
  families) but still cleaner than real chat: emoji in only 10/100
  records, English-group spelling fairly clean with some repeated
  seller phrasing, and several `buyer_confirmed` records use an
  explicit "confirm" word, which is slightly formulaic.
- No `bank` payment example in this batch; payment method is
  unstated in 55/100 records.
- Multi-item count (40) is partly inflated by free add-ons (e.g.
  greeting card, rain cover) annotated as items at price 0, and one
  mixed record lists a gift hamper plus its components as separate
  items, which could double-count downstream.
- A few status calls are judgement boundaries (incomplete vs
  inquiry mid-order); disputed-item quantities are sometimes null
  or inferred as 1 from singular reference, inconsistently across
  groups.
- Near-duplicate (shingle) screening across batches has not yet
  been run; only exact-duplicate rejection via the validator.

## Batch pilot-003

- Date: 2026-12-16 (Asia/Katmandu)
- Authoring system: Muse (language model, direct authorship)
- Prompt revision: master-brief-v02 + schema v1 + conventions v2
- Method: four parallel writer agents, one per language group, each
  inventing products, voices, and situations independently from
  scratch; dialogue written first, annotation derived from the
  dialogue only. Writers did not read batch pilot-001/002 files or
  any legacy data (only PROVENANCE.md summaries informed the
  coordinator's brief); the coordinator validated all twelve pilot
  files (001 + 002 + 003) together, which also screens
  exact-duplicate conversations across batches.
- Split: `pilot`; source_type: `llm_authored_fictional`
- IDs: `pilot-ne-0051..0075`, `pilot-en-0051..0075`,
  `pilot-roman-0051..0075`, `pilot-mixed-0051..0075`
- Progress: cumulative pilot count is now 300 of 400 (100 in this
  batch). The 400 pilot and the 200,000 target do not exist yet.

### Accepted counts

| Group | File | Accepted |
|---|---|---:|
| ne_devanagari | `data/pilot/pilot-003-ne_devanagari.jsonl` | 25 |
| en | `data/pilot/pilot-003-en.jsonl` | 25 |
| roman_ne | `data/pilot/pilot-003-roman_ne.jsonl` | 25 |
| mixed | `data/pilot/pilot-003-mixed.jsonl` | 25 |
| **Total** | | **100** |

- Rejected: 0. Fixed after validation: 0. Each writer self-validated
  its own file; the combined validator run over this batch's four
  files and over all twelve pilot files both passed on the first
  attempt (batch total=100 VALID; cumulative total=300 VALID, no
  exact duplicates across batches).

### SHA-256 (as printed by `tools/validate_dataset.py`)

- `pilot-003-ne_devanagari.jsonl`: `f36d7dd9f563e0e9169b3c9e1f8069f35e2e389fe3bedfd8f36a52e2d0468abd`
- `pilot-003-en.jsonl`: `e8103b8087ee15920952a2c5b3da089aab3ce5eebcf3e0fba9ef7e1052ac22fa`
- `pilot-003-roman_ne.jsonl`: `a252461d7458142507346e92569684cbbe962dff89799dca27aeb571f03f1fee`
- `pilot-003-mixed.jsonl`: `415e98f662c9150c8da9e4e49bbb95ddcc86806c8996f5ffef19f1113d66c04b`

### Distribution (validator output, this batch's four files together)

- total=100, VALID
- Groups: en 25, mixed 25, ne_devanagari 25, roman_ne 25
- Status: buyer_confirmed 40, inquiry 24, cancelled 8, disputed 8,
  incomplete 16, needs_review 4
- Domain: clothing 12, grocery 12, home 12, footwear 11,
  electronics 10, gift 10, accessories 8, cosmetics 9, other 8,
  printing 8
- Turns: multi-turn 80, single-turn 20 (407 turns total, lengths
  1–11; 10 chats of 8–11 turns, none of 7 or 12)
- Multi-item records: 27 (validator count; includes a few inquiry
  comparison-candidate records, so genuine multi-item orders are
  slightly fewer)

### Distribution (validator output, all twelve pilot files together)

- total=300, VALID
- Groups: en 75, mixed 75, ne_devanagari 75, roman_ne 75
- Status: buyer_confirmed 123, inquiry 74, incomplete 51,
  cancelled 20, disputed 18, needs_review 14
- Domain: clothing 36, grocery 36, home 36, footwear 34,
  electronics 30, cosmetics 29, gift 27, accessories 25,
  printing 24, other 23
- Turns: multi-turn 259, single-turn 41
- Multi-item records: 98

### Additional counts (counting only, from this batch's annotations)

- Payment method stated: COD 21, bank 8, Khalti 7, eSewa 6,
  Fonepay 4, unstated 54. Bank transfer, deposits, and partial
  advance + remaining COD each appear in every language group.
- Buyer claimed paid (verified always false): 26
- Delivery fee stated: 19 (of which free delivery = 0: 3);
  discount stated: 3; ward stated: 43
- Records with removed_items: 10; records with unresolved
  questions: 62; records containing emoji: 24
- Records with empty items: 14 (cancelled items only in
  removed_items, needs_review unresolvable references, and a few
  incomplete comparisons kept out of items)
- Item units include ota 45, pair 11, packet 10, dozen 5,
  litre 4, kg 4, set 3, pcs 2, bottle 2, unstated 33

### Conventions applied (settled after pilot-001, unchanged)

- Cancelled/removed items only in `removed_items`; comparison
  candidates in `items` only with status `inquiry`; total-only
  price leaves `unit_price_npr` null; free delivery/item recorded
  as 0 and free add-ons are not items (no hamper+components
  double-listing); district-only location has city null with the
  district in landmark; ambiguous unresolvable reference has
  `items: []` and status `needs_review`; `buyer_confirmed` requires
  the buyer explicitly confirming item + quantity; a seller
  suggestion alone never confirms; disputed quantity unknown is
  `quantity: null`, never inferred as 1; `payment.verified` always
  false; ward never a quantity; unknown values null; no real phone
  numbers or credentials.

### Known quality weaknesses (honest notes from the writers)

- Status quotas landed identically in all four groups
  (10/6/4/2/2/1), which is tidier than real data and reflects the
  brief's targets rather than natural variation.
- Turn lengths improved (20 single-turn, 10 chats of 8–11 turns)
  but still cluster at 3–5 turns, with only one 2-turn chat and no
  7- or 12-turn chats.
- Texture is messier (typos, abbreviations, emoji in 24/100,
  mixed Devanagari/Arabic digits, smaller towns and village
  landmarks, fresh products avoiding the pilot-001/002 overused
  items) but Devanagari typing remains fairly clean, the mixed
  group's turns are almost uniformly tagged `mixed` with little
  pure-language turn contrast, and English turns containing Nepali
  words are mostly tagged `en`.
- Split payments (partial advance + remaining COD, deposit +
  balance) cannot be represented by the single `payment.method`
  enum: writers recorded the advance method and put the COD
  remainder in dialogue/`unresolved`. This needs a schema decision
  before scale-up if split payments stay common.
- Payment method is still unstated in 54/100 records (mostly
  inquiry/incomplete/cancelled); discount appears in only 3.
- A few annotation judgment calls: one mixed record maps two
  quoted prices to two products by list order; one bedsheet colour
  comes from the buyer's request without seller confirmation; one
  English single-turn confirmation references a price "as
  discussed" with no prior chat in the record.
- Near-duplicate (shingle) screening across batches has not yet
  been run; only exact-duplicate rejection via the validator.

## Batch pilot-004

- Date: 2026-12-16 (Asia/Katmandu)
- Authoring system: Muse (language model, direct authorship)
- Prompt revision: master-brief-v02 + schema v1 + conventions v2
- Method: four parallel writer agents, one per language group, each
  inventing products, voices, and situations independently from
  scratch; dialogue written first, annotation derived from the
  dialogue only. Writers did not read earlier pilot dialogues or any
  legacy data (only PROVENANCE.md summaries informed the
  coordinator's brief); the coordinator validated all sixteen pilot
  files (001–004) together, which also screens exact-duplicate
  conversations across batches. Status mixes were deliberately
  uneven per group (no identical quotas): Devanagari
  incomplete/disputed-heavy, English inquiry-leaning, Roman
  confirmed-heavy, mixed needs_review/disputed-heavy.
- Split: `pilot`; source_type: `llm_authored_fictional`
- IDs: `pilot-ne-0076..0100`, `pilot-en-0076..0100`,
  `pilot-roman-0076..0100`, `pilot-mixed-0076..0100`
- Progress: cumulative pilot count is now **400 of 400** (100 per
  language group). The pilot is complete; the 200,000 target does
  not exist.

### Accepted counts

| Group | File | Accepted |
|---|---|---:|
| ne_devanagari | `data/pilot/pilot-004-ne_devanagari.jsonl` | 25 |
| en | `data/pilot/pilot-004-en.jsonl` | 25 |
| roman_ne | `data/pilot/pilot-004-roman_ne.jsonl` | 25 |
| mixed | `data/pilot/pilot-004-mixed.jsonl` | 25 |
| **Total** | | **100** |

- Rejected: 0. Each writer self-validated its own file (all passed;
  pre-validation authoring fixes included Devanagari converting 3
  records to single-turn to hit the multi-turn share, English
  correcting 4 per-turn lang tags, Roman fixing a grocery-list
  total/discount arithmetic). The combined validator run over this
  batch's four files (total=100 VALID) and over all sixteen pilot
  files (total=400 VALID, no exact duplicates across batches) both
  passed on the first attempt.

### SHA-256 (as printed by `tools/validate_dataset.py`)

- `pilot-004-ne_devanagari.jsonl`: `df1b7d9cb1b25faa256d8f3c5d742c7b8420f74e33e6431e39f92dee333c0389`
- `pilot-004-en.jsonl`: `9e33068c582993dd964d85d819c8b87eecd67cc5e6a2ca21f897042ab821c8c0`
- `pilot-004-roman_ne.jsonl`: `3f738489321c6a849d4592fae2379489a60803d3ee6bdf365c419d83051b1248`
- `pilot-004-mixed.jsonl`: `daa9d3d6803325dbbb92ffcf79dd35a2c5da7262c306d87072048b61997a2515`

### Distribution (validator output, this batch's four files together)

- total=100, VALID
- Groups: en 25, mixed 25, ne_devanagari 25, roman_ne 25
- Status: buyer_confirmed 34, inquiry 21, incomplete 17,
  disputed 11, needs_review 9, cancelled 8
- Per-group status: ne_devanagari incomplete 8 / disputed 5 /
  inquiry 5 / buyer_confirmed 5 / cancelled 1 / needs_review 1;
  en buyer_confirmed 11 / inquiry 7 / incomplete 3 / cancelled 2 /
  disputed 1 / needs_review 1; roman_ne buyer_confirmed 12 /
  inquiry 6 / cancelled 3 / incomplete 2 / disputed 1 /
  needs_review 1; mixed buyer_confirmed 6 / needs_review 6 /
  disputed 4 / incomplete 4 / inquiry 3 / cancelled 2
- Domain: clothing 16, grocery 14, electronics 12, home 12,
  footwear 9, accessories 8, cosmetics 8, gift 8, printing 8,
  other 5
- Turns: multi-turn 72, single-turn 28 (435 turns total, lengths
  1–11; 11 chats of 8–11 turns)
- Multi-item records: 25 (validator count; includes a few inquiry
  comparison-candidate records)

### Additional counts (counting only, from this batch's annotations)

- Payment method stated: COD 21, eSewa 11, Khalti 6, bank 6,
  Fonepay 5, unstated 51. Split payments (advance + COD remainder)
  appear in every group, recorded as the advance method with the
  remainder in `unresolved` — a schema limit, see weaknesses.
- Buyer claimed paid (verified always false): 18
- Delivery fee stated: 30 (of which free delivery = 0: 9);
  discount stated: 21 (up from 3–6 in earlier batches, as briefed);
  ward stated: 25
- Records with removed_items: 12; records with unresolved
  questions: 77; records containing emoji: 6; records with empty
  items: 12
- Per-turn lang tags (435 turns): ne 136, roman_ne 131, en 108,
  mixed 60 — mixed-group turns are no longer uniformly `mixed`;
  pure Devanagari/English/Roman turns are tagged honestly.

### Conventions applied (unchanged)

- Cancelled/removed items only in `removed_items`; comparison
  candidates in `items` only with status `inquiry`; total-only
  price leaves `unit_price_npr` null; free delivery/item recorded
  as 0 and free add-ons are not items; district-only location has
  city null with the district in landmark; ambiguous unresolvable
  reference has `items: []` and status `needs_review`;
  `buyer_confirmed` requires explicit buyer confirmation of
  item + quantity; a seller suggestion alone never confirms;
  disputed unknown quantity is null; `payment.verified` always
  false; ward never a quantity; unknown values null; no real phone
  numbers or credentials. Split payment: advance method in
  `payment.method`, COD remainder in `unresolved`.

### Known quality weaknesses (honest notes from the writers)

- Dialogue remains cleaner and more complete-sentence than real
  Facebook/WhatsApp/Messenger threads in all groups: Devanagari
  typing errors are present but light (colloquial shortenings,
  missing-halant style), Roman spelling variation is light, emoji
  in only 6/100 records this batch, seller voices somewhat uniform
  in politeness.
- A few single-turn confirmations reference prior context not in
  the record (price/address unstated, annotated null + unresolved).
- One mixed record conveys ward 6 by a Roman homophone, which a
  model may find hard; a couple of confirmed orders lack a delivery
  address in-chat (flagged in `unresolved`); combo/total pricing
  leaves several unit prices null by design.
- Split payments still cannot be represented by the single
  `payment.method` enum (advance method + remainder in
  `unresolved`); needs a schema decision before scale-up.
- Payment method unstated in 51/100 records (mostly
  inquiry/incomplete/cancelled/needs_review).
- Near-duplicate (shingle) screening across batches has not yet
  been run; only exact-duplicate rejection via the validator.

## Pilot summary (batches pilot-001 to pilot-004)

- **400 conversations total, 100 per language group**
  (ne_devanagari / en / roman_ne / mixed), all composed from
  scratch by Muse on 2026-12-16 in four batches of 100 (four
  parallel writers per batch, one per group). No generators,
  templates, slot replacement, paraphrase families, or legacy
  procedural data were used at any point; code only validated,
  counted, and computed offsets. The 200,000-conversation target
  does **not** exist; the next milestone is 5,000.
- Throughput note: the full 400 pilot (16 files, 1,544 turns) was
  authored and validated within a single day (2026-12-16) across
  four sequential batches. At this observed rate, 5,000 is a
  multi-day effort and 200,000 is far beyond a single session or
  day; scale-up must stay in resumable, validated batches with
  provenance per batch, and counts must always be reported as
  actually authored, never projected as done.
- Cumulative distribution (validator, all sixteen files):
  total=400 VALID; status buyer_confirmed 157, inquiry 95,
  incomplete 68, disputed 29, cancelled 28, needs_review 23;
  domain clothing 52, grocery 50, home 48, footwear 43,
  electronics 42, cosmetics 37, gift 35, accessories 33,
  printing 32, other 28; turns multi-turn 331, single-turn 69
  (1,544 turns, lengths 1–11, 21 chats of 8–11 turns);
  multi-item records 123.
- Cumulative additional counts: payment COD 97, eSewa 32,
  Khalti 24, Fonepay 17, bank 16, unstated 214; buyer claimed
  paid 68 (verified always false); delivery fee stated 90
  (free = 0: 18); discount stated 35; ward stated 130; records
  with removed_items 40; records with unresolved questions 298;
  records with empty items 42; records containing emoji 47.
  Per-turn lang tags (1,544 turns): roman_ne 431, ne 417, en 359,
  mixed 337.
- Pilot-level honest weaknesses: dialogue is systematically
  cleaner and more regularly structured than real seller inboxes
  (light typos/emoji, uniform seller politeness, explicit
  "confirm" wording); status/domain mixes reflect brief targets
  more than natural variation, though batch 004 was deliberately
  uneven; payment method is unstated in over half of records;
  split payments exceed the current schema; a minority of
  annotations involve judgment calls (incomplete vs inquiry,
  comparison candidates, total-only prices); near-duplicate
  shingle screening and any human review have **not** been done —
  second-pass Muse review must never be described as independent
  human review. No human-authored examples exist (0).
- Next steps toward 5K: settle the split-payment schema question,
  run near-duplicate screening across the pilot, keep per-batch
  provenance and uneven natural mixes, increase typo/emoji/voice
  messiness, and reserve split-specific shops/catalogs/scenario
  groups before authoring train/dev/sealed-test partitions.

## Batch batch-005 (first train batch beyond the pilot)

- Date: 2026-12-16 (Asia/Katmandu)
- Authoring system: Muse (language model, direct authorship)
- Prompt revision: master-brief-v02 + schema v1 + conventions v2
- Method: four parallel writer agents, one per language group, each
  inventing products, voices, and situations independently from
  scratch; dialogue written first, annotation derived from the
  dialogue only. Writers did not read earlier pilot dialogues or any
  legacy data (only PROVENANCE.md summaries informed the
  coordinator's brief); the coordinator validated all sixteen pilot
  files plus this batch's four train files together (total=500),
  which also screens exact-duplicate conversations across batches.
  Status mixes were deliberately uneven per group: Devanagari
  incomplete/disputed-leaning, English inquiry-leaning, Roman
  confirmed-heavy, mixed needs_review/disputed-leaning.
- Split: `train`; source_type: `llm_authored_fictional`
- IDs: `byapar-ne-000101..000125`, `byapar-en-000101..000125`,
  `byapar-roman-000101..000125`, `byapar-mixed-000101..000125`
- Progress: cumulative authored count is now **500** (400 pilot +
  100 train), i.e. 500 toward the 5,000 milestone. The 200,000
  target does **not** exist.

### Accepted counts

| Group | File | Accepted |
|---|---|---:|
| ne_devanagari | `data/train/batch-005-ne_devanagari.jsonl` | 25 |
| en | `data/train/batch-005-en.jsonl` | 25 |
| roman_ne | `data/train/batch-005-roman_ne.jsonl` | 25 |
| mixed | `data/train/batch-005-mixed.jsonl` | 25 |
| **Total** | | **100** |

- Rejected: 0. Each writer self-validated its own file (all passed
  total=25 VALID). The combined validator run over this batch's
  four files (total=100 VALID) and over pilot + train together
  (total=500 VALID, no exact duplicates across batches) both passed
  on the first attempt.

### SHA-256 (as printed by `tools/validate_dataset.py`)

- `batch-005-ne_devanagari.jsonl`: `163b964569551f589afc7882393feb2c243f620a95e073e9ffed1380c3f67fd1`
- `batch-005-en.jsonl`: `6e59a3e0a0b9ee65dc653429c7c21d72e511f4c555f06525624f6856b13760f0`
- `batch-005-roman_ne.jsonl`: `4db0c7dd4ecd0720a85ef0b6a367fc9dd572cfdacec4489a32d4005487729277`
- `batch-005-mixed.jsonl`: `605d82bc6ace0c187fbf0631e05ab41f59dcdb924c86e37eb1ac8bb09bdce14c`

### Distribution (validator output, this batch's four files together)

- total=100, VALID
- Groups: en 25, mixed 25, ne_devanagari 25, roman_ne 25
- Status: buyer_confirmed 34, inquiry 22, incomplete 18,
  disputed 10, cancelled 8, needs_review 8
- Per-group status: ne_devanagari buyer_confirmed 8 / incomplete 6 /
  inquiry 4 / disputed 3 / cancelled 2 / needs_review 2;
  en buyer_confirmed 8 / inquiry 8 / incomplete 4 / cancelled 2 /
  disputed 2 / needs_review 1; roman_ne buyer_confirmed 11 /
  inquiry 5 / incomplete 4 / cancelled 2 / disputed 2 /
  needs_review 1; mixed buyer_confirmed 7 / inquiry 5 /
  incomplete 4 / needs_review 4 / disputed 3 / cancelled 2
- Domain: clothing 13, electronics 12, grocery 12, home 12,
  other 10, accessories 9, cosmetics 8, footwear 8, gift 8,
  printing 8
- Turns: multi-turn 81, single-turn 19 (439 turns total, lengths
  1–11; 12 chats of 8–11 turns, only one 2-turn chat)
- Multi-item records: 32 (validator count; includes inquiry
  comparison-candidate records, so genuine multi-item orders are
  fewer — writers estimate ~6–9 per group)

### Distribution (validator output, pilot + train together)

- total=500, VALID
- Groups: en 125, mixed 125, ne_devanagari 125, roman_ne 125
- Status: buyer_confirmed 191, inquiry 117, incomplete 86,
  disputed 39, cancelled 36, needs_review 31
- Domain: clothing 65, grocery 62, home 60, electronics 54,
  footwear 51, cosmetics 45, gift 43, accessories 42, printing 40,
  other 38
- Turns: multi-turn 412, single-turn 88
- Multi-item records: 155

### Additional counts (counting only, from this batch's annotations)

- Payment method stated: COD 15, eSewa 7, Khalti 6, Fonepay 5,
  bank 4, unstated 63. Split payments (advance + COD remainder)
  appear in every group, recorded as the advance method with the
  remainder in `unresolved` — a schema limit, see weaknesses.
- Buyer claimed paid (verified always false): 10
- Delivery fee stated: 32 (of which free delivery = 0: 9);
  discount stated: 8; ward stated: 31
- Records with removed_items: 14; records with unresolved
  questions: 76; records containing emoji: 11; records with empty
  items: 15
- Per-turn lang tags (439 turns): roman_ne 140, ne 107, mixed 106,
  en 86
- Situations include monthly grocery lists, custom printing
  (visiting cards, flex banners, team tshirts, stickers), gift
  hampers, electronics warranty/surge disputes, deposits and
  advance-refund-pending cancellations, smaller towns and village
  landmarks (Banepa, Dhulikhel, Ilam, Fungling, Tansen, Waling,
  Dhankuta, Sandhikharka, Musikot, Besisahar, Charikot, a Gorkha
  gaupalika and Rukum Paschim district-only addresses with
  city null).

### Conventions applied (unchanged)

- Cancelled/removed items only in `removed_items`; comparison
  candidates in `items` only with status `inquiry`; total-only
  price leaves `unit_price_npr` null; free delivery/item recorded
  as 0 and free add-ons are not items; district-only location has
  city null with the district in landmark; ambiguous unresolvable
  reference has `items: []` and status `needs_review`;
  `buyer_confirmed` requires explicit buyer confirmation of
  item + quantity; a seller suggestion alone never confirms;
  disputed unknown quantity is null; `payment.verified` always
  false; ward never a quantity; unknown values null; no real phone
  numbers or credentials. Split payment: advance method in
  `payment.method`, COD remainder in `unresolved`.

### Known quality weaknesses (honest notes from the writers)

- Dialogue remains cleaner, more complete-sentence and more
  turn-taking-regular than real Facebook/WhatsApp/Messenger
  threads in all groups: typos/abbreviations/fragmented messages
  are light, emoji in only 11/100 records, seller voices somewhat
  uniform in politeness, no voice-note or image-only turns, little
  mid-chat topic drift.
- Multi-turn share is 81% (above the ~70% guide) and turn lengths
  cluster at 4–5 with only one 2-turn chat; multi-item validator
  count (32) is inflated by comparison-candidate inquiries.
- Prices are plausible invented, mostly round figures, not checked
  against current market rates.
- Payment method unstated in 63/100 records (mostly
  inquiry/incomplete/cancelled/needs_review); buyer-claimed-paid
  down to 10.
- Split payments still cannot be represented by the single
  `payment.method` enum (advance method + remainder in
  `unresolved`); needs a schema decision before scale-up.
- Judgment calls: one mixed gift hamper's contents are in the
  hamper's `variant` field rather than separate items; lang
  tagging of loanword-heavy Roman turns involves judgment.
- Near-duplicate (shingle) screening across batches has not yet
  been run; only exact-duplicate rejection via the validator. No
  human review has been done and no human-authored examples exist
  (0); a second Muse pass must never be described as independent
  human review.

## Batch batch-006

- Date: 2026-12-16 (Asia/Katmandu)
- Authoring system: Muse (language model, direct authorship)
- Prompt revision: master-brief-v02 + schema v1 + conventions v2
- Method: four parallel writer agents, one per language group, each
  composing from scratch; none read earlier dialogues or legacy data.
  Code only validated/counted.
- Split: `train`; source_type: `llm_authored_fictional`
- Progress: cumulative 600 toward the 5K milestone (400 pilot +
  batches 005–006). The 200,000 target does not exist.

### Accepted counts

| Group | File | Accepted |
|---|---|---:|
| ne_devanagari | `data/train/batch-006-ne_devanagari.jsonl` | 25 |
| en | `data/train/batch-006-en.jsonl` | 25 |
| roman_ne | `data/train/batch-006-roman_ne.jsonl` | 25 |
| mixed | `data/train/batch-006-mixed.jsonl` | 25 |
| **Total** | | **100** |

IDs `byapar-<group>-000126..000150`. Rejected: 0.

### SHA-256

- `batch-006-ne_devanagari.jsonl`: `b5a67d7dff91fe10d5af3a90c9f3a5055d526b6547d16b6462d8f86296d7ffeb`
- `batch-006-en.jsonl`: `460e475ba908cdb5647301d4b7899a8ab6d19b070bfcf022a4f7e1275fe0a5d3`
- `batch-006-roman_ne.jsonl`: `6ea5e91ecad89910d133512d9a598d6e555c0f138464430893d7fca6e9d31014`
- `batch-006-mixed.jsonl`: `ac82178841d53cbb959d37fda0b2a488122b91428dcf812a4d6bf95edf2d6863`

### Distribution (batch 006; validator + counting only)

- total=100, VALID; combined pilot+train total=600, VALID,
  groups 150 each, no exact duplicates across batches
- Status: buyer_confirmed 35, inquiry 24, incomplete 19,
  cancelled 8, needs_review 8, disputed 6
- Domain: clothing 13, grocery/home 12, footwear 11,
  cosmetics/electronics 10, accessories/gift/printing/other 8
- Turns: multi-turn 75, single-turn 25 (391 turns; 11 chats of
  8–11 turns); multi-item records 29 (partly comparison inquiries;
  genuine multi-item roughly 20–23 per writers)
- Payment: COD 32, eSewa 15, Khalti 10, Fonepay 9, bank 8,
  unstated 26 (improved from 63 in batch 005; aim <40 met).
  Split advance+COD in every group (advance method + remainder in
  `unresolved`). Buyer claimed paid 17, verified always false.
- Delivery fee stated 37 (free=0: 6); discount 8; ward 36;
  removed_items records 15; unresolved 74; emoji 22; empty items 16
- Situations: festival-season (Dashain/Teej), school/office bulk,
  hostel, trekking, wedding; smaller towns throughout;
  voice-note/image references without invented content.

### Known quality weaknesses

- Dialogue still cleaner and more complete-sentence than real
  Facebook/WhatsApp threads; typos/emoji present but modest
  (emoji 22/100), sellers uniformly helpful, little mid-chat drift.
- Single-turn records skew toward inquiries; single-turn confirmed
  orders underrepresented. A few single-turn confirmations reference
  prices/terms from an implied earlier exchange (fields null).
- Split payments still exceed the single `payment.method` enum;
  schema decision needed before scale-up.
- Prices/fees are plausible invented round figures, not
  market-checked. Near-duplicate shingle screening and human review
  not done (0 human examples; second Muse pass ≠ human review).

## Batch batch-007

- Date: 2026-12-16 (Asia/Katmandu)
- Authoring system: Muse (language model, direct authorship)
- Prompt revision: master-brief-v02 + schema v1 + conventions v2
- Method: four parallel writer agents, one per language group, each
  composing from scratch; none read earlier dialogues or legacy data.
  Code only validated/counted.
- Split: `train`; source_type: `llm_authored_fictional`
- Progress: cumulative 700 toward the 5K milestone (400 pilot +
  batches 005–007). The 200,000 target does not exist.

### Accepted counts

| Group | File | Accepted |
|---|---|---:|
| ne_devanagari | `data/train/batch-007-ne_devanagari.jsonl` | 25 |
| en | `data/train/batch-007-en.jsonl` | 25 |
| roman_ne | `data/train/batch-007-roman_ne.jsonl` | 25 |
| mixed | `data/train/batch-007-mixed.jsonl` | 25 |
| **Total** | | **100** |

IDs `byapar-<group>-000151..000175`. Rejected: 0.

### SHA-256

- `batch-007-ne_devanagari.jsonl`: `05f63e4fcc0dcded6f30c8e9b3155a7dfb423effc49b3899bc9de697f8876ca2`
- `batch-007-en.jsonl`: `0dbfe6ae103c8af0eefa0f193d5766d89d30402cb4a3d6e19385eb4cfe7505eb`
- `batch-007-roman_ne.jsonl`: `49cad184fd6f5a8a2149260047c850ddc256fa4256ec41159fb0d7e42b04acc1`
- `batch-007-mixed.jsonl`: `e0547b84da8746d4c13262ee5b75e0a857ad18344fbc0b3a1007312ce228d246`

### Distribution (batch 007; validator + counting only)

- total=100, VALID; combined pilot+train total=700, VALID,
  groups 175 each, no exact duplicates across batches
- Status: buyer_confirmed 37, inquiry 24, incomplete 17,
  cancelled 8, disputed 7, needs_review 7
- Domain: clothing/grocery/home/electronics 12, footwear 11,
  other 9, accessories/cosmetics/gift/printing 8
- Turns: multi-turn 74, single-turn 26 (398 turns; 12 chats of
  8+ turns); multi-item records 44 validator-counted (includes
  inquiry comparison candidates; genuine multi-item roughly
  25–27 per writers)
- Payment: COD 32, eSewa 12, Khalti 9, Fonepay 7, bank 6,
  unstated 34. Split advance+COD in every group (advance method +
  remainder in `unresolved`). Buyer claimed paid 21, verified
  always false.
- Delivery fee stated 31 (free=0: 6); discount 11; ward 35;
  removed_items records 11; unresolved 78; emoji 13; empty items 15
- Situations: winter cold, monsoon, exam season, new baby,
  housewarming, sports, farming inputs; smaller towns throughout.

### Known quality weaknesses

- Dialogue still cleaner and more complete-sentence than real
  Facebook/WhatsApp threads; typos/emoji modest (emoji 13/100),
  sellers uniformly helpful, little mid-chat drift. Single-turn
  records skew to inquiries; single-turn confirmed orders scarce.
- Quantity 1 sometimes inferred from singular phrasing rather than
  stated; inquiry/incomplete boundary subjective in a few records;
  some conditional payment mentions recorded as chosen method.
- Split payments still exceed the single `payment.method` enum;
  schema decision needed before scale-up.
- Prices/fees are plausible invented round figures, not
  market-checked. Near-duplicate shingle screening and human review
  not done (0 human examples; second Muse pass ≠ human review).

## Batch batch-008

- Date: 2026-12-16 (Asia/Katmandu)
- Authoring system: Muse (language model, direct authorship)
- Prompt revision: master-brief-v02 + schema v1 + conventions v2
- Method: four parallel writer agents, one per language group, each
  composing from scratch; none read earlier dialogues or legacy data.
  Code only validated/counted.
- Split: `train`; source_type: `llm_authored_fictional`
- Progress: cumulative 800 toward the 5K milestone (400 pilot +
  batches 005–008). The 200,000 target does not exist.

### Accepted counts

| Group | File | Accepted |
|---|---|---:|
| ne_devanagari | `data/train/batch-008-ne_devanagari.jsonl` | 25 |
| en | `data/train/batch-008-en.jsonl` | 25 |
| roman_ne | `data/train/batch-008-roman_ne.jsonl` | 25 |
| mixed | `data/train/batch-008-mixed.jsonl` | 25 |
| **Total** | | **100** |

IDs `byapar-<group>-000176..000200`. Rejected: 0.

### SHA-256

- `batch-008-ne_devanagari.jsonl`: `8020de559becdcff0415bd531e24da56f632c72874ba53633995364bf9203de3`
- `batch-008-en.jsonl`: `d29bde304c088fe689310881a2bc4e3c740d7444571298a13fb51a4b9296f5e2`
- `batch-008-roman_ne.jsonl`: `bf2144a036b067db62e972a4f65ae35fc481472bb638e419bdd3dcb03c717bc6`
- `batch-008-mixed.jsonl`: `49c2997e236343c45c7c03610ac972a2e5513e9f88da07367ca8526290c3b37b`

### Distribution (batch 008; validator + counting only)

- total=100, VALID; combined pilot+train total=800, VALID,
  groups 200 each, no exact duplicates across batches
- Status: buyer_confirmed 40, inquiry 24, incomplete 20,
  cancelled 6, disputed 6, needs_review 4
- Domain: clothing/grocery/home/electronics 12, footwear/other 10,
  accessories/cosmetics/gift/printing 8
- Turns: multi-turn 84, single-turn 16 (460 turns; 13 chats of
  8+ turns); multi-item records 38 validator-counted (includes
  inquiry comparison candidates; genuine multi-item roughly
  27 per writers)
- Payment: COD 36, eSewa 15, Khalti 10, Fonepay 7, bank 7,
  unstated 25. Split advance+COD in every group (advance method +
  remainder in `unresolved`). Buyer claimed paid 14, verified
  always false.
- Delivery fee stated 33 (free=0: 9); discount 12; ward 35;
  removed_items records 13; unresolved 71; emoji 6; empty items 10
- Situations: Dashain/Tihar, wedding season, back-to-school,
  travel, new shop opening, elderly buyers, ordering for parents;
  smaller towns throughout.

### Known quality weaknesses

- Status quotas landed near-identically per group (10 confirmed /
  6 inquiry in every group) — tidier than real data; multi-turn
  share 84% above the ~70% target, emoji only 6/100.
- Dialogue still cleaner and more polite/complete-sentence than
  real Facebook/WhatsApp threads; typos light, sellers uniformly
  helpful, tidy price→address→confirm arcs, little mid-chat drift
  or seller delay. English group especially clean.
- Split payments still exceed the single `payment.method` enum;
  schema decision needed before scale-up.
- Prices/fees are plausible invented round figures, not
  market-checked. Near-duplicate shingle screening and human review
  not done (0 human examples; second Muse pass ≠ human review).
