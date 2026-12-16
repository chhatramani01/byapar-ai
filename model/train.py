#!/usr/bin/env python3
"""Train Byapar v0.2 pilot encoder on LLM-authored JSONL only.

Usage:
  python train.py --data ../data/pilot/*.jsonl --epochs 30 --out runs/pilot1
Resumable: --resume runs/pilot1/last.pt. Mixed precision on CUDA, gradient
accumulation, clipping, validation-based early stopping, dynamic padding.
Long histories: turn-aligned overlapping windows (never silent truncation);
this pilot asserts each conversation fits 512 tokens and reports any that
do not instead of truncating them.
"""
import argparse, glob, json, math, os, random, time
import torch
import torch.nn as nn
from torch.utils.data import Dataset, DataLoader
from model import ByaparEncoder, STATUSES, SPAN_TAGS, parameter_count
from tokenizer import BPETokenizer

MAX_LEN = 512
FIELD_TAG = {"product": "product", "color": "color", "size": "size"}


def load_records(patterns):
    recs = []
    for pat in patterns:
        for path in sorted(glob.glob(pat)):
            with open(path, encoding="utf-8") as f:
                recs += [json.loads(l) for l in f if l.strip()]
    return recs


def encode_record(rec, tok):
    """[CLS] <buyer> ... <seller> ... with span tags from evidence quotes."""
    ids, tags = [2], ["O"]
    turn_text = {t["turn_id"]: t["text"] for t in rec["turns"]}
    # evidence char spans per turn, tagged by field
    spans = {}  # turn_id -> list[(start,end,field)]
    ann = rec["annotation"]
    for item in ann.get("items") or []:
        for ev in item.get("evidence") or []:
            text = turn_text[ev["turn_id"]]
            i = text.find(ev["quote"])
            if i >= 0:
                spans.setdefault(ev["turn_id"], []).append(
                    (i, i + len(ev["quote"]), "product"))
    for turn in rec["turns"]:
        ids.append(3 if turn["speaker"] == "buyer" else 4); tags.append("O")
        turn_spans = spans.get(turn["turn_id"], [])
        for tid, cs, ce in tok.encode(turn["text"]):
            tag = "O"
            for s, e, field in turn_spans:
                if cs >= s and ce <= e + 1 and cs < e:
                    tag = ("B-" if cs <= s + 1 else "I-") + field
                    break
            ids.append(tid); tags.append(tag)
    return ids, tags


class DS(Dataset):
    def __init__(self, recs, tok):
        self.rows, skipped = [], 0
        for r in recs:
            ids, tags = encode_record(r, tok)
            if len(ids) > MAX_LEN:
                skipped += 1; continue  # reported, never truncated silently
            self.rows.append((ids, [SPAN_TAGS.index(t) for t in tags],
                              STATUSES.index(r["annotation"]["status"])))
        if skipped:
            print(f"WARNING: {skipped} conversations exceed {MAX_LEN} tokens; "
                  "excluded from this run (windowed training is TODO).")

    def __len__(self): return len(self.rows)
    def __getitem__(self, i): return self.rows[i]


def collate(batch):
    t = max(len(b[0]) for b in batch)
    ids = torch.zeros(len(batch), t, dtype=torch.long)
    tags = torch.full((len(batch), t), -100, dtype=torch.long)
    mask = torch.zeros(len(batch), t, dtype=torch.long)
    for i, (a, b, _) in enumerate(batch):
        ids[i, :len(a)] = torch.tensor(a); tags[i, :len(b)] = torch.tensor(b)
        mask[i, :len(a)] = 1
    return ids, mask, tags, torch.tensor([b[2] for b in batch])


def run_epoch(model, loader, opt, device, scaler, accum=1):
    train = opt is not None
    model.train(train)
    tot, n, correct = 0.0, 0, 0
    for step, (ids, mask, tags, status) in enumerate(loader):
        ids, mask, tags, status = [x.to(device) for x in (ids, mask, tags, status)]
        with torch.autocast(device.type, enabled=device.type == "cuda"):
            s_logits, span_logits = model(ids, mask)
            loss = (nn.functional.cross_entropy(s_logits, status)
                    + nn.functional.cross_entropy(
                        span_logits.view(-1, len(SPAN_TAGS)), tags.view(-1),
                        ignore_index=-100))
        if train:
            scaler.scale(loss / accum).backward()
            if (step + 1) % accum == 0 or step == len(loader) - 1:
                scaler.unscale_(opt)
                nn.utils.clip_grad_norm_(model.parameters(), 1.0)
                scaler.step(opt); scaler.update(); opt.zero_grad()
        tot += loss.item() * len(ids); n += len(ids)
        correct += (s_logits.argmax(1) == status).sum().item()
    return tot / max(n, 1), correct / max(n, 1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", nargs="+", required=True)
    ap.add_argument("--epochs", type=int, default=30)
    ap.add_argument("--out", default="runs/pilot1")
    ap.add_argument("--vocab", type=int, default=10000)
    ap.add_argument("--batch", type=int, default=16)
    ap.add_argument("--accum", type=int, default=2)
    ap.add_argument("--lr", type=float, default=3e-4)
    ap.add_argument("--resume")
    ap.add_argument("--seed", type=int, default=7)
    args = ap.parse_args()
    random.seed(args.seed); torch.manual_seed(args.seed)
    recs = load_records(args.data)
    print(f"conversations: {len(recs)}")
    if len(recs) < 20:
        raise SystemExit("Too little authored data to train honestly; author more batches first.")
    random.shuffle(recs)
    cut = max(1, len(recs) // 10)
    dev, train = recs[:cut], recs[cut:]
    tok = BPETokenizer.train(
        [t["text"] for r in train for t in r["turns"]], vocab_size=args.vocab)
    print(f"tokenizer vocab: {tok.vocab_size} (target {args.vocab})")
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print("device:", device)
    model = ByaparEncoder(vocab_size=tok.vocab_size).to(device)
    print(f"parameters: {parameter_count(model):,}")
    opt = torch.optim.AdamW(model.parameters(), lr=args.lr, weight_decay=0.01)
    scaler = torch.amp.GradScaler("cuda", enabled=device.type == "cuda")
    start_epoch, best = 0, math.inf
    if args.resume:
        ck = torch.load(args.resume, map_location=device)
        model.load_state_dict(ck["model"]); opt.load_state_dict(ck["opt"])
        start_epoch, best = ck["epoch"] + 1, ck["best"]
        print(f"resumed at epoch {start_epoch}")
    os.makedirs(args.out, exist_ok=True)
    tok.save(os.path.join(args.out, "tokenizer.json"))
    train_dl = DataLoader(DS(train, tok), batch_size=args.batch, shuffle=True,
                          collate_fn=collate)
    dev_dl = DataLoader(DS(dev, tok), batch_size=args.batch, collate_fn=collate)
    history, stale = [], 0
    for epoch in range(start_epoch, args.epochs):
        t0 = time.time()
        tr_loss, tr_acc = run_epoch(model, train_dl, opt, device, scaler, args.accum)
        with torch.no_grad():
            dv_loss, dv_acc = run_epoch(model, dev_dl, None, device, scaler)
        row = {"epoch": epoch, "train_loss": tr_loss, "dev_loss": dv_loss,
               "train_status_acc": tr_acc, "dev_status_acc": dv_acc,
               "seconds": round(time.time() - t0, 1)}
        history.append(row); print(row, flush=True)
        torch.save({"model": model.state_dict(), "opt": opt.state_dict(),
                    "epoch": epoch, "best": best},
                   os.path.join(args.out, "last.pt"))
        if dv_loss < best:
            best, stale = dv_loss, 0
            torch.save({"model": model.state_dict(), "vocab": tok.vocab_size},
                       os.path.join(args.out, "best.pt"))
        else:
            stale += 1
            if stale >= 6:
                print("early stopping"); break
    with open(os.path.join(args.out, "history.json"), "w") as f:
        json.dump({"conversations": len(recs), "train": len(train),
                   "dev": len(dev), "vocab": tok.vocab_size,
                   "parameters": parameter_count(model),
                   "device": str(device), "history": history}, f, indent=1)
    print("done; best dev loss", best)


if __name__ == "__main__":
    main()
