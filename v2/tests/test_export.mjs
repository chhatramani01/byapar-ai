import assert from "node:assert";
import { writeFileSync } from "node:fs";
import { ordersToCsv, ordersToXlsx, validateSocialLink } from "../extension/export.mjs";

const orders = [{
  order_id: "local-1", status: "buyer_confirmed", source_platform: "instagram",
  delivery: { city: "Biratnagar", ward: 5, landmark: "near, \"big\" chowk\nsecond line" },
  payment: { method: "COD" }, delivery_fee_npr: 150, discount_npr: 100,
  unresolved: ["confirm size for hoodie"],
  items: [
    { product: "कालो टिसर्ट", variant: null, size: "XL", color: "Black", quantity: 2, unit: "ota", unit_price_npr: 999 },
    { product: "=cmd|' /C calc'!A0", variant: null, size: "M", color: "White", quantity: 1, unit: "ota", unit_price_npr: 1499 },
  ],
}, {
  order_id: "local-2", status: "incomplete", source_platform: "paste",
  delivery: { city: null, ward: 4, landmark: null },
  payment: { method: null }, delivery_fee_npr: 150, discount_npr: null,
  unresolved: ["price unknown"], items: [
    { product: "चामल", quantity: 2, unit: "kg", unit_price_npr: null },
  ],
}];

const csv = ordersToCsv(orders);
assert.ok(csv.startsWith("\uFEFF"), "CSV must start with BOM");
assert.ok(csv.includes("कालो टिसर्ट"), "Nepali Unicode preserved");
assert.ok(csv.includes("'=cmd"), "formula injection neutralized");
assert.equal(csv.trim().split("\r\n").length, 4, "header + one row per item");
assert.ok(csv.includes("1998"), "line total 999x2");

const xlsx = ordersToXlsx(orders);
assert.equal(String.fromCharCode(xlsx[0], xlsx[1]), "PK", "XLSX is a ZIP");
writeFileSync(new URL("./sample_export.xlsx", import.meta.url), xlsx);
writeFileSync(new URL("./sample_export.csv", import.meta.url), csv);

assert.equal(validateSocialLink("https://www.instagram.com/p/abc/").ok, true);
assert.equal(validateSocialLink("https://web.whatsapp.com/").ok, true);
assert.equal(validateSocialLink("http://www.instagram.com/p/abc/").ok, false);
assert.equal(validateSocialLink("https://instagram.com.evil.example/p/x").ok, false);
assert.equal(validateSocialLink("https://evil.example/?u=instagram.com").ok, false);
assert.equal(validateSocialLink("not a url").ok, false);
console.log("export tests passed");
