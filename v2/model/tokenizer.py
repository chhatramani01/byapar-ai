"""Byte-level BPE tokenizer (training-data only) + conversation encoding.

Special tokens: <pad>=0 <unk>=1 <cls>=2 <buyer>=3 <seller>=4.
Byte fallback means Devanagari, Roman Nepali, English and emoji are all
representable; vocabulary target 8K-12K learned from v0.2 authored data only
(never from the legacy procedural corpus).
"""
import json, re, collections

SPECIALS = ["<pad>", "<unk>", "<cls>", "<buyer>", "<seller>"]
PRETOKEN = re.compile(r"\s+|[^\s\w]+|\w+", re.UNICODE)


class BPETokenizer:
    def __init__(self, merges=None):
        self.merges = merges or []          # list of (bytes, bytes) in rank order
        self.rank = {p: i for i, p in enumerate(self.merges)}
        vocab = list(SPECIALS) + [bytes([b]) for b in range(256)]
        for a, b in self.merges:
            vocab.append(a + b)
        self.vocab = vocab
        self.id_of = {t: i for i, t in enumerate(vocab)}

    @property
    def vocab_size(self):
        return len(self.vocab)

    @classmethod
    def train(cls, texts, vocab_size=10000):
        # word frequencies over pretokens (bytes)
        freq = collections.Counter()
        for text in texts:
            for m in PRETOKEN.finditer(text):
                if m.group().isspace():
                    continue
                freq[tuple(bytes([b]) for b in m.group().encode())] += 1
        merges = []
        target = vocab_size - len(SPECIALS) - 256
        while len(merges) < target:
            pairs = collections.Counter()
            for word, c in freq.items():
                for a, b in zip(word, word[1:]):
                    pairs[(a, b)] += c
            if not pairs:
                break
            best = max(pairs, key=pairs.get)
            if pairs[best] < 2:
                break
            merges.append(best)
            new_freq = collections.Counter()
            for word, c in freq.items():
                out, i = [], 0
                while i < len(word):
                    if i < len(word) - 1 and (word[i], word[i + 1]) == best:
                        out.append(best[0] + best[1]); i += 2
                    else:
                        out.append(word[i]); i += 1
                new_freq[tuple(out)] += c
            freq = new_freq
        return cls(merges)

    def encode_word(self, word_bytes):
        parts = [bytes([b]) for b in word_bytes]
        while len(parts) > 1:
            ranked = [(self.rank.get((a, b), 10 ** 9), i)
                      for i, (a, b) in enumerate(zip(parts, parts[1:]))]
            best_rank, i = min(ranked)
            if best_rank == 10 ** 9:
                break
            parts[i:i + 2] = [parts[i] + parts[i + 1]]
        return parts

    def encode(self, text):
        """Return list of (token_id, char_start, char_end)."""
        out = []
        for m in PRETOKEN.finditer(text):
            if m.group().isspace():
                continue
            pieces = self.encode_word(m.group().encode())
            # distribute the pretoken char span across pieces in order
            span = m.end() - m.start()
            for j, p in enumerate(pieces):
                cs = m.start() + (span * j // len(pieces))
                ce = m.start() + (span * (j + 1) // len(pieces))
                out.append((self.id_of.get(p, 1), cs, max(ce, cs + 1)))
        return out

    def save(self, path):
        data = {"specials": SPECIALS,
                "merges": [[a.hex(), b.hex()] for a, b in self.merges]}
        with open(path, "w") as f:
            json.dump(data, f)

    @classmethod
    def load(cls, path):
        with open(path) as f:
            data = json.load(f)
        return cls([(bytes.fromhex(a), bytes.fromhex(b))
                    for a, b in data["merges"]])
