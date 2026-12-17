#!/usr/bin/env python3
"""Validate Byapar v0.2 LLM-authored conversation JSONL. Code validates only;
it never authors dialogue. Usage: validate_dataset.py file.jsonl [...]"""
import json, re, sys, hashlib, collections, unicodedata
from pathlib import Path

GROUPS = {"ne_devanagari", "en", "roman_ne", "mixed"}
DOMAINS = {"clothing","footwear","grocery","cosmetics","home","accessories",
           "electronics","gift","printing","other"}
STATUSES = {"inquiry","incomplete","buyer_confirmed","cancelled","disputed","needs_review"}
LANGS = {"ne","en","roman_ne","mixed"}
PHONE = re.compile(r"(?<!\d)(?:\+?977[\s-]?)?9[678]\d{8}(?!\d)")

def norm(text):
    return " ".join(unicodedata.normalize("NFC", text).lower().split())

def utf16_len(s):
    return len(s.encode("utf-16-le")) // 2

def check(rec, seen_ids, seen_text, errors, where):
    def err(m): errors.append(f"{where}: {m}")
    if rec.get("id") in seen_ids: err(f"duplicate id {rec.get('id')}")
    seen_ids.add(rec.get("id"))
    if rec.get("group") not in GROUPS: err("bad group")
    if rec.get("domain") not in DOMAINS: err("bad domain")
    if rec.get("source_type") != "llm_authored_fictional": err("bad source_type")
    turns = rec.get("turns") or []
    if not turns: err("no turns")
    by_id = {}
    for t in turns:
        if t.get("speaker") not in {"buyer","seller"}: err("bad speaker")
        if t.get("lang") not in LANGS: err("bad lang")
        if not (t.get("text") or "").strip(): err("empty turn text")
        if PHONE.search(t.get("text","")): err("possible real phone number")
        by_id[t.get("turn_id")] = t.get("text","")
    key = norm(" || ".join(t.get("text","") for t in turns))
    if key in seen_text: err("exact duplicate conversation")
    seen_text.add(key)
    ann = rec.get("annotation") or {}
    if ann.get("status") not in STATUSES: err("bad status")
    pay = ann.get("payment") or {}
    if pay.get("verified"): err("payment.verified must be false in authored data")
    def evidence(evs, label):
        if not evs: err(f"{label}: missing evidence"); return
        for ev in evs:
            text = by_id.get(ev.get("turn_id"))
            if text is None: err(f"{label}: evidence turn missing"); continue
            q = ev.get("quote","")
            i = text.find(q)
            if i < 0: err(f"{label}: quote not exact substring: {q!r}"); continue
            # code-point offsets [i, i+len(q)); UTF-16 conversion sanity
            assert utf16_len(text[:i]) + utf16_len(q) == utf16_len(text[:i+len(q)])
    for it in ann.get("items") or []:
        if not it.get("product"): err("item without product")
        q = it.get("quantity")
        if q is not None and (not isinstance(q,(int,float)) or q <= 0): err("bad quantity")
        evidence(it.get("evidence"), f"item {it.get('item_id')}")
    for it in ann.get("removed_items") or []:
        evidence(it.get("evidence"), "removed_item")
    d = ann.get("delivery") or {}
    if d.get("ward") is not None and not isinstance(d["ward"], int): err("ward must be int/null")

def main(paths):
    errors, seen_ids, seen_text = [], set(), set()
    stats = collections.Counter(); total = 0
    for p in paths:
        raw = Path(p).read_bytes()
        print(f"{p}: sha256={hashlib.sha256(raw).hexdigest()}")
        for n, line in enumerate(raw.decode("utf-8").splitlines(), 1):
            if not line.strip(): continue
            total += 1
            try: rec = json.loads(line)
            except Exception as e: errors.append(f"{p}:{n}: bad JSON {e}"); continue
            check(rec, seen_ids, seen_text, errors, f"{p}:{n} {rec.get('id')}")
            stats[("group", rec.get("group"))] += 1
            stats[("status", (rec.get("annotation") or {}).get("status"))] += 1
            stats[("domain", rec.get("domain"))] += 1
            stats[("turns", "multi" if len(rec.get("turns") or []) > 1 else "single")] += 1
            if len(rec.get("annotation",{}).get("items") or []) > 1: stats[("multi_item","yes")] += 1
    print(f"total={total}")
    for k in sorted(stats, key=str): print(k, stats[k])
    if errors:
        print(f"\n{len(errors)} ERRORS"); [print(" -", e) for e in errors[:80]]; return 1
    print("VALID"); return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
