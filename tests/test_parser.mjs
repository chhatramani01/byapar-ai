import assert from "node:assert";
import { parseConversation } from "../extension/parser.mjs";

// Acceptance cases from the master brief §3 (software tests only,
// never training records).
let r = parseConversation(
  "dai malai black tshirt XL 2 ota\nani white hoodie M 1 ota pathaidinu\nbiratnagar 5 ma COD");
assert.equal(r.items.length, 2);
assert.deepEqual(r.items.map(i => [i.product, i.color, i.size, i.quantity]),
  [["t-shirt", "black", "XL", 2], ["hoodie", "white", "M", 1]]);
assert.equal(r.delivery.ward, 5); assert.equal(r.payment.method, "COD");

r = parseConversation("कालो हुडी दुईवटा\nकालो होइन सेतो\nएउटा मात्र राख्नु होला");
assert.equal(r.items.length, 1);
assert.equal(r.items[0].color, "white"); assert.equal(r.items[0].quantity, 1);
assert.equal(r.items[0].size, null); assert.equal(r.delivery.city, null);

r = parseConversation("buyer: How much for the blue one?\nseller: Only red left");
assert.notEqual(r.status, "buyer_confirmed");

r = parseConversation("black hoodie 1 ota\nwhite tshirt 1 ota\npahilo wala cancel, dosro ko size XL banau");
assert.equal(r.items.length, 1); assert.equal(r.items[0].product, "t-shirt");
assert.equal(r.items[0].size, "XL"); assert.equal(r.removed_items.length, 1);

r = parseConversation("Delivery 150, ward 4, 2 kg rice, 1 packet tea");
assert.equal(r.delivery_fee_npr, 150); assert.equal(r.delivery.ward, 4);
assert.deepEqual(r.items.map(i => [i.product, i.quantity]),
  [["rice", 2], ["tea", 1]]);
assert.ok(r.unresolved.some(u => u.includes("price")), "totals unresolved");

console.log("parser acceptance tests passed");
