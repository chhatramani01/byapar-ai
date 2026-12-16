---
license: mit
language: [ne, en]
library_name: onnxruntime
pipeline_tag: token-classification
tags: [onnx, nepali, social-commerce, browser]
---
# Byapar AI • Nepali order parser
Chhatramani Yadav · experimental v0.1

An FP32 Transformer trained from scratch on 180,000 generated retail requests. Two encoder blocks, width 224, four heads, FFN 896, learned positions, 1,266,733 parameters. Input IDs are int64 [batch,48] with CLS=2, padding=0, unknown=1. Lowercase and normalize decimal digits using config.json. Outputs are token logits for nine labels and CLS logits for four intents. Use the [reference decoder](https://github.com/chhatramani01/byapar-ai/blob/main/extension/parser.mjs) for field grouping, catalog mapping, review flags and intent overrides. The ONNX file alone returns logits.

One epoch of AdamW on CPU, batch 128, learning rate 0.0007. On 10,000 synthetic test examples, intent accuracy was 100%, joint intent and full tag sequence accuracy 99.06% and non-O token micro F1 99.89%. With catalog and rule overrides, 9,975 complete outputs including intent matched exactly. Controlled templates share vocabulary across splits. These scores do not establish performance on real conversations. Always review. Limited to the included catalog, single-message drafts and 47 tokens. No automatic order placement.

```python
import json,numpy as np,onnxruntime as ort
c=json.load(open("config.json"))
x=np.zeros((1,48),dtype=np.int64)
x[0,:4]=[2]+[c["vocab"].get(w,1) for w in "black hoodie chaiyo".split()]
tags,intent=ort.InferenceSession("model.onnx").run(None,{"ids":x})
print(c["intents"][intent.argmax()], [c["labels"][i] for i in tags[0,1:4].argmax(-1)])
```
