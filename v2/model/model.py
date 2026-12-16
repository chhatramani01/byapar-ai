"""Byapar v0.2 compact Transformer encoder (pilot implementation).

6 layers, width 256, 4 heads, FFN 768, 512-token context, ~10K vocab.
Heads: conversation status (CLS), per-token span tags. Item linking and
cart reconstruction stay in deterministic, inspectable code (parser layer),
separate from learned decisions, per the master brief.
"""
import torch
import torch.nn as nn

STATUSES = ["inquiry", "incomplete", "buyer_confirmed", "cancelled",
            "disputed", "needs_review"]
SPAN_TAGS = ["O", "B-product", "I-product", "B-color", "I-color",
             "B-size", "B-quantity", "I-quantity", "B-city", "I-city",
             "B-ward", "B-payment", "I-payment", "B-price", "I-price"]


class ByaparEncoder(nn.Module):
    def __init__(self, vocab_size=10000, d_model=256, n_layers=6,
                 n_heads=4, ffn=768, max_len=512, dropout=0.1):
        super().__init__()
        self.max_len = max_len
        self.tok = nn.Embedding(vocab_size, d_model, padding_idx=0)
        self.pos = nn.Embedding(max_len, d_model)
        layer = nn.TransformerEncoderLayer(
            d_model=d_model, nhead=n_heads, dim_feedforward=ffn,
            dropout=dropout, batch_first=True, activation="gelu",
            norm_first=True)
        self.encoder = nn.TransformerEncoder(layer, num_layers=n_layers)
        self.norm = nn.LayerNorm(d_model)
        self.status_head = nn.Linear(d_model, len(STATUSES))
        self.span_head = nn.Linear(d_model, len(SPAN_TAGS))

    def forward(self, input_ids, attention_mask=None):
        # input_ids: [B, T] with T <= 512; never silently truncate upstream —
        # callers window turn-aligned with overlap for longer histories.
        t = input_ids.size(1)
        x = self.tok(input_ids) + self.pos(torch.arange(t, device=input_ids.device))
        pad_mask = None if attention_mask is None else attention_mask == 0
        x = self.norm(self.encoder(x, src_key_padding_mask=pad_mask))
        return self.status_head(x[:, 0]), self.span_head(x)


def parameter_count(model):
    return sum(p.numel() for p in model.parameters())


if __name__ == "__main__":
    m = ByaparEncoder()
    print(f"parameters: {parameter_count(m):,} "
          f"({parameter_count(m)/1e6:.2f}M) fp32={parameter_count(m)*4/1e6:.1f}MB "
          f"int8~{parameter_count(m)/1e6:.1f}MB")
    ids = torch.randint(3, 9999, (2, 512))
    s, spans = m(ids, (ids != 0).long())
    print("status logits", tuple(s.shape), "span logits", tuple(spans.shape))
