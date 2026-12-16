# Byapar AI | व्यापार
**An offline order-drafting tool for Nepali social sellers.** Select a buyer's message on WhatsApp Web, Instagram or Facebook, or paste it manually. Review each field and copy or save the JSON. Nothing connects to a store, sends replies or submits an order.

## Start in the browser
Clone the project, run `npm ci && npm run build && npm test` with Node 22+, then open Chrome or Edge extensions, enable Developer mode, click Load unpacked and choose the extension folder. Pin Byapar AI and choose Try example → Parse order. For a web-only version run `python -m http.server 8000 -d extension` and open http://localhost:8000. No API key required. Runtime assets are bundled at build time.

```text
dai malai black tshirt XL 2 ota
ani white hoodie M 1 ota pathaidinu
biratnagar 5 ma COD
```
```json
{"items":[{"product":"T-shirt","color":"Black","size":"XL","quantity":2},{"product":"Hoodie","color":"White","size":"M","quantity":1}],"location":"Biratnagar-5","payment":"COD"}
```

## How it works
1. Tokenize and normalize case, digits and common phrases. Limit input to 47 tokens.
2. A 1.27M parameter Transformer predicts intent and token roles locally with ONNX Runtime Web. [Model card](model/README.md)
3. A catalog lookup canonicalizes known words. Quantity, ward and intent rules resolve common conflicts. Join words separate items. Results remain editable. Non-order exports include the intent.
4. The extension requests activeTab and scripting only to read a user-selected snippet on click. No persistent chat storage or analytics. Closing the popup clears the draft. Clipboard and downloaded files may contain private information.

## Results and limits
The [dataset](data/README.md) includes 200,000 distinct synthetic messages. The 10,000 test messages gave 99.06% exact neural tag sequence plus intent and 99.75% complete hybrid output including intent. Shared catalog and explicit intent keywords make this an easy test. Synthetic data cannot validate real inbox accuracy. Unknown products, ambiguous quantities, multiple addresses, partial cancellations, negation and corrections across messages can produce wrong drafts. Check every item. No direct social platform integration or background inbox scraping.

## Reproduce
Use Python 3.12. Run from the repository root.
```sh
pip install -r requirements.txt
python generate.py
python train.py
python export.py
python evaluate.py
node tests/score.mjs
npm ci && npm run build && npm test
```
To score the shipped model skip generation, training and export. Training regenerates config and weights. Regenerate the ONNX immediately afterwards. Each training run can differ by device. The evaluator saves predictions locally, then the Node scorer reconstructs the same label decisions and compares ordered JSON fields. The WebAssembly tests run independently. Public upload for the owner only uses hf auth login followed by python publish.py.

MIT · Chhatramani Yadav · Third-party ONNX Runtime Web is distributed under its own license.
