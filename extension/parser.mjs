// Byapar v0.2 deterministic draft parser (fallback layer).
// Learned model (ONNX) joins at the 5K milestone; until then this
// inspectable rule layer produces editable drafts and flags uncertainty.
// It never confirms a seller suggestion, never sends messages, and never
// infers payment settlement. Evidence quotes are kept per field.

const PRODUCTS = [
  ["t-shirt", ["tshirt", "t-shirt", "tee", "टिसर्ट"]],
  ["hoodie", ["hoodie", "hudi", "हुडी"]],
  ["shirt", ["shirt", "सर्ट"]], ["jeans", ["jeans", "जिन्स"]],
  ["jacket", ["jacket", "ज्याकेट"]], ["kurta", ["kurta", "कुर्ता"]],
  ["kurti", ["kurti", "कुर्ती"]], ["sweater", ["sweater", "स्वेटर"]],
  ["shoes", ["shoes", "jutta", "जुत्ता"]], ["sneakers", ["sneakers"]],
  ["dress", ["dress", "ड्रेस"]], ["cap", ["cap", "topi", "टोपी"]],
  ["bag", ["bag", "jhola", "झोला"]], ["saree", ["saree", "sari", "साडी"]],
  ["rice", ["rice", "chamal", "चामल"]], ["tea", ["tea", "chiya", "चिया"]],
  ["dal", ["dal", "दाल"]], ["oil", ["oil", "tel", "तेल"]],
  ["sugar", ["sugar", "chini", "चिनी"]], ["salt", ["salt", "nun", "नुन"]],
  ["watch", ["watch", "ghadi", "घडी"]], ["earbuds", ["earbuds"]],
  ["charger", ["charger"]], ["lipstick", ["lipstick", "लिपस्टिक"]],
  ["sunscreen", ["sunscreen"]], ["sandals", ["sandals", "chappal", "चप्पल"]],
  ["wallet", ["wallet"]], ["blanket", ["blanket", "kammal", "कम्मल"]],
];
const COLORS = [
  ["black", ["black", "kalo", "कालो"]], ["white", ["white", "seto", "सेतो"]],
  ["red", ["red", "rato", "रातो"]], ["blue", ["blue", "nilo", "नीलो"]],
  ["green", ["green", "hariyo", "हरियो"]], ["pink", ["pink", "gulabi", "गुलाबी"]],
  ["yellow", ["yellow", "pahelo", "पहेँलो"]], ["grey", ["grey", "gray"]],
  ["maroon", ["maroon"]], ["navy", ["navy"]], ["brown", ["brown", "khairo"]],
  ["purple", ["purple", "baijani"]], ["orange", ["orange", "suntala"]],
];
const CITIES = ["biratnagar", "kathmandu", "pokhara", "lalitpur", "patan",
  "dharan", "butwal", "chitwan", "janakpur", "hetauda", "bhaktapur",
  "nepalgunj", "itahari", "birgunj", "dhangadhi", "damak", "banepa",
  "विराटनगर", "काठमाडौं", "पोखरा", "धरान", "बुटवल", "ललितपुर"];
const NUM_WORDS = { "ek": 1, "euta": 1, "एउटा": 1, "dui": 2, "duita": 2,
  "दुई": 2, "दुईवटा": 2, "tin": 3, "tinta": 3, "तीन": 3, "char": 4,
  "चार": 4, "panch": 5, "पाँच": 5, "one": 1, "two": 2, "three": 3,
  "four": 4, "five": 5 };
const DEV_DIGITS = "०१२३४५६७८९";
const normDigits = s => s.replace(/[०-९]/g, d => DEV_DIGITS.indexOf(d));
const has = (text, words) => words.find(w =>
  new RegExp(`(^|[^\\p{L}\\p{N}])${w.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")}([^\\p{L}\\p{N}]|$)`, "iu").test(text));

function findQty(text) {
  const t = normDigits(text.toLowerCase());
  let m = t.match(/(\d+(?:\.\d+)?)\s*(ota|wata|वटा|pcs|piece|kg|केजी|packet|प्याकेट|pair|jora|dozen|litre|liter)/i);
  if (m) return { quantity: parseFloat(m[1]), unit: m[2] };
  for (const [w, n] of Object.entries(NUM_WORDS))
    if (has(t, [w])) return { quantity: n, unit: "ota" };
  return { quantity: null, unit: null };
}

export function parseConversation(raw) {
  const lines = raw.split(/\n+/).map(s => s.trim()).filter(Boolean);
  const turns = lines.map(line => {
    const m = line.match(/^(buyer|seller|customer|shop|ग्राहक|पसले)\s*:\s*(.*)$/i);
    if (m) return { speaker: /seller|shop|पसले/i.test(m[1]) ? "seller" : "buyer", text: m[2] };
    return { speaker: "buyer", text: line };
  });
  const items = [], removed = [], unresolved = [];
  let city = null, ward = null, payment = null, fee = null;
  let inquiry = false, confirmed = false, cancelledAll = false;

  for (const turn of turns) {
    const text = turn.text, low = normDigits(text.toLowerCase());
    if (turn.speaker === "seller") continue; // suggestions never confirm
    if (/\b(price|kati|कति|how much|available|chha\?|छ\?)\b/i.test(low) &&
        !/(confirm|pathaidinu|पठाइदिनु|rakhidinu|राखिदिनु|order|linchu|लिन्छु)/i.test(low))
      inquiry = true;
    if (/(confirm|pathaidinu|पठाइदिनु|rakhidinu|राखिदिनु|order gar|linchu|लिन्छु|chahiyo|चाहियो|chaiyo)/i.test(low))
      confirmed = true;

    // delivery / payment / fee (ward is never a quantity)
    const wardM = low.match(/(?:ward|वडा|wada)\s*(?:no\.?|नं)?\s*(\d{1,2})/) ||
                  low.match(new RegExp(`(${CITIES.join("|")})\\s*-?\\s*(\\d{1,2})\\b`, "i"));
    if (wardM) ward = parseInt(wardM[wardM.length - 1], 10);
    const cityHit = has(low, CITIES);
    if (cityHit) city = cityHit;
    if (/\bcod\b|cash on delivery|सीओडी|सामान आएपछि/i.test(low)) payment = "COD";
    else if (/esewa|इसेवा/i.test(low)) payment = "eSewa";
    else if (/khalti|खल्ती/i.test(low)) payment = "Khalti";
    else if (/fonepay/i.test(low)) payment = "Fonepay";
    const feeM = low.match(/delivery(?: charge| fee)?\s*(?:rs\.?|रु)?\s*(\d{2,5})/i);
    if (feeM) fee = parseInt(feeM[1], 10);

    // cancellations / corrections referencing existing items
    const cancelFirst = /(pahilo|first|पहिलो).{0,20}(cancel|रद्द|hataunu|हटाउनु)/i.test(low) ||
                        /(cancel|रद्द).{0,20}(pahilo|first|पहिलो)/i.test(low);
    const cancelSecond = /(dosro|second|दोस्रो).{0,20}(cancel|रद्द)/i.test(low);
    const secondRef = items[1] || null; // resolve references before removal
    if (cancelFirst && items.length) removed.push(items.shift());
    else if (cancelSecond && items.length > 1) removed.push(items.splice(1, 1)[0]);
    else if (/\b(cancel|रद्द)\b/i.test(low) && !items.length) cancelledAll = true;
    const sizeSecond = low.match(/(?:dosro|second|दोस्रो).{0,30}size\s*(xs|s|m|l|xl|xxl|3xl)/i);
    if (sizeSecond && secondRef && items.includes(secondRef))
      secondRef.size = sizeSecond[1].toUpperCase();

    // color correction: "kalo hoina seto" / "कालो होइन सेतो"
    const corr = low.match(/(black|kalo|कालो|white|seto|सेतो|red|rato|रातो|blue|nilo|नीलो)\s+(hoina|होइन|not)\s+(black|kalo|कालो|white|seto|सेतो|red|rato|रातो|blue|nilo|नीलो)/i);
    if (corr && items.length) {
      const target = COLORS.find(([, ws]) => ws.includes(corr[3].toLowerCase()));
      if (target) items[items.length - 1].color = target[0];
    }
    // quantity-only correction: "euta matra" / "एउटा मात्र"
    if (/(matra|मात्र|only)/i.test(low) && items.length) {
      const q = findQty(low);
      if (q.quantity != null) items[items.length - 1].quantity = q.quantity;
    }

    // new items: one per product mention in this turn
    for (const [product, words] of PRODUCTS) {
      if (!has(low, words)) continue;
      if (items.some(i => i.product === product) && corr) continue;
      const color = COLORS.find(([, ws]) => has(low, ws));
      const sizeM = low.match(/\b(xs|s|m|l|xl|xxl|3xl)\b/i);
      // quantity from the comma/and segment containing this product
      const segment = low.split(/,|\band\b|\bani\b|र/).find(s => has(s, words)) || low;
      const q = findQty(segment);
      const priceM = low.match(/(?:rs\.?|रु\.?|npr)\s*(\d{2,6})/i);
      items.push({ product, variant: null,
        size: sizeM && /size|साइज/i.test(low) || sizeM && q.quantity != null
          ? sizeM[1].toUpperCase() : (sizeM ? sizeM[1].toUpperCase() : null),
        color: color ? color[0] : null, quantity: q.quantity, unit: q.unit,
        unit_price_npr: priceM ? parseInt(priceM[1], 10) : null,
        evidence: [{ quote: text }] });
    }
  }
  if (!city && items.length) unresolved.push("delivery city not stated");
  if (!payment && items.length) unresolved.push("payment method not stated");
  for (const i of items) {
    if (i.quantity == null) unresolved.push(`quantity for ${i.product} not stated`);
    if (i.unit_price_npr == null) unresolved.push(`price for ${i.product} not stated`);
  }
  let status = "incomplete";
  if (cancelledAll && !items.length) status = "cancelled";
  else if (!items.length || (inquiry && !confirmed)) status = "inquiry";
  else if (confirmed) status = "buyer_confirmed";
  return { status, items, removed_items: removed,
    delivery: { city, ward, landmark: null },
    payment: { method: payment, buyer_claimed_paid: false, verified: false },
    delivery_fee_npr: fee, discount_npr: null, unresolved,
    turns: turns.length, parser: "rules-fallback-v0.2-preview" };
}
