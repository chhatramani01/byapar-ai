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
| ne_devanagari | `v2/data/pilot/pilot-001-ne_devanagari.jsonl` | 25 |
| en | `v2/data/pilot/pilot-001-en.jsonl` | 25 |
| roman_ne | `v2/data/pilot/pilot-001-roman_ne.jsonl` | 25 |
| mixed | `v2/data/pilot/pilot-001-mixed.jsonl` | 25 |
| **Total** | | **100** |

- Rejected: 0. Fixed after combined validation: 0 (the combined
  validator run passed on the first attempt; each writer had already
  self-validated its own file, except the English writer, which
  replicated the validator checks independently — the official
  validator was then run on all four files together by the
  coordinator and passed).

### SHA-256 (as printed by `v2/tools/validate_dataset.py`)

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
| ne_devanagari | `v2/data/pilot/pilot-002-ne_devanagari.jsonl` | 25 |
| en | `v2/data/pilot/pilot-002-en.jsonl` | 25 |
| roman_ne | `v2/data/pilot/pilot-002-roman_ne.jsonl` | 25 |
| mixed | `v2/data/pilot/pilot-002-mixed.jsonl` | 25 |
| **Total** | | **100** |

- Rejected: 0. Fixed after validation: 1 JSON typo in the mixed
  file (line 9), corrected by its writer before the combined run.
  The combined validator run over all eight pilot files passed on
  the first attempt (total=200, VALID, no exact duplicates across
  batches).

### SHA-256 (as printed by `v2/tools/validate_dataset.py`)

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
| ne_devanagari | `v2/data/pilot/pilot-003-ne_devanagari.jsonl` | 25 |
| en | `v2/data/pilot/pilot-003-en.jsonl` | 25 |
| roman_ne | `v2/data/pilot/pilot-003-roman_ne.jsonl` | 25 |
| mixed | `v2/data/pilot/pilot-003-mixed.jsonl` | 25 |
| **Total** | | **100** |

- Rejected: 0. Fixed after validation: 0. Each writer self-validated
  its own file; the combined validator run over this batch's four
  files and over all twelve pilot files both passed on the first
  attempt (batch total=100 VALID; cumulative total=300 VALID, no
  exact duplicates across batches).

### SHA-256 (as printed by `v2/tools/validate_dataset.py`)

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
