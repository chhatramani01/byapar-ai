# Byapar AI v0.2 extension (preview)

Manifest V3 side panel for Chrome/Edge. Offline: code and rules are
bundled locally, no network calls, no analytics, no chat storage after
clearing. Permissions: activeTab + scripting (only to read text the
seller selected, on explicit click) and sidePanel.

Install: unzip `byapar-extension-v0.2-preview.zip`, open
chrome://extensions, enable Developer mode, Load unpacked, choose the
folder. Or serve this folder locally for the web demo:
`python3 -m http.server 8000 -d v2/extension`.

Support levels, honestly: paste + selected-text import are tested;
social links are validated (exact HTTPS hosts) and opened for the
seller to sign in normally — a link alone grants no private access;
live platform adapters are NOT implemented (fixture/fallback only).
Parser is the deterministic rules fallback; the ONNX model joins after
the 5K data milestone. Exports require explicit seller approval.
