# Byapar v0.2 conversation schema (JSONL, one conversation per line)

```json
{
  "id": "pilot-ne-0001",
  "split": "pilot",
  "group": "ne_devanagari | en | roman_ne | mixed",
  "domain": "clothing|footwear|grocery|cosmetics|home|accessories|electronics|gift|printing|other",
  "source_type": "llm_authored_fictional",
  "batch_id": "pilot-001",
  "turns": [
    {"turn_id": "t1", "speaker": "buyer|seller", "lang": "ne|en|roman_ne|mixed",
     "reply_to": null, "text": "original text, preserved exactly"}
  ],
  "annotation": {
    "status": "inquiry|incomplete|buyer_confirmed|cancelled|disputed|needs_review",
    "items": [
      {"item_id": "i1", "product": "…", "variant": null, "size": null,
       "color": null, "quantity": 1, "unit": "ota|kg|packet|pair|…|null",
       "unit_price_npr": null,
       "evidence": [{"turn_id": "t1", "quote": "exact substring of that turn"}]}
    ],
    "removed_items": [{"product": "…", "evidence": [{"turn_id": "t2", "quote": "…"}]}],
    "delivery": {"city": null, "ward": null, "landmark": null},
    "payment": {"method": "COD|eSewa|Khalti|Fonepay|bank|null",
                "buyer_claimed_paid": false, "verified": false},
    "delivery_fee_npr": null, "discount_npr": null,
    "unresolved": ["questions a seller still must ask"]
  }
}
```

Rules enforced by `v2/tools/validate_dataset.py`:

- IDs unique; group/domain/status/speaker/lang from the enums above.
- Every evidence `quote` is an exact substring of the named turn; the
  validator computes zero-based, end-exclusive Unicode code-point offsets
  (and checks UTF-16 length conversion for emoji/combining marks).
- Unknown values are `null`, never invented. A seller suggestion alone
  cannot make status `buyer_confirmed`. `payment.verified` is always
  false in authored data (a buyer claim is not settlement).
- Ward is never a quantity: ward lives only under `delivery.ward`.
- No real names with contact details, phone numbers, or payment
  credentials; all details fictional.
- Exact-duplicate normalized conversations are rejected; near-duplicate
  screening (character shingles) runs across batches before any split.
