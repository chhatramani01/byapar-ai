// Byapar v0.2 export: UTF-8 CSV with BOM (one row per active item) and a
// genuine XLSX (Orders / Items / Needs Review) built locally, no deps.
// Only seller-approved drafts are exported; raw chats and private URLs are
// excluded by default; contact fields require explicit opt-in.

const FORMULA_START = /^[=+\-@\t\r]/;

export function safeCell(value) {
  if (value === null || value === undefined) return "";
  let s = String(value);
  if (FORMULA_START.test(s)) s = "'" + s; // neutralize formula injection
  return s;
}

function csvField(value) {
  const s = safeCell(value);
  return /[",\n\r]/.test(s) ? '"' + s.replaceAll('"', '""') + '"' : s;
}

export const CSV_COLUMNS = ["order_id", "product", "variant", "size", "color",
  "quantity", "unit", "unit_price_npr", "line_total_npr", "city", "ward",
  "payment", "status", "source_platform"];

export function ordersToCsv(orders) {
  const lines = [CSV_COLUMNS.join(",")];
  for (const o of orders) {
    for (const it of o.items) {
      const lineTotal = (it.unit_price_npr != null && it.quantity != null)
        ? it.unit_price_npr * it.quantity : "";
      lines.push([o.order_id, it.product, it.variant, it.size, it.color,
        it.quantity, it.unit, it.unit_price_npr, lineTotal,
        o.delivery?.city, o.delivery?.ward, o.payment?.method,
        o.status, o.source_platform].map(csvField).join(","));
    }
  }
  return "\uFEFF" + lines.join("\r\n") + "\r\n"; // BOM for Excel + Nepali Unicode
}

// --- minimal XLSX (store-only ZIP + SpreadsheetML), no external deps ---
const CRC_TABLE = (() => {
  const t = new Int32Array(256);
  for (let n = 0; n < 256; n++) {
    let c = n;
    for (let k = 0; k < 8; k++) c = c & 1 ? 0xEDB88320 ^ (c >>> 1) : c >>> 1;
    t[n] = c;
  }
  return t;
})();

function crc32(bytes) {
  let c = 0xFFFFFFFF;
  for (const b of bytes) c = CRC_TABLE[(c ^ b) & 0xFF] ^ (c >>> 8);
  return (c ^ 0xFFFFFFFF) >>> 0;
}

function zipStore(files) { // files: [{name, bytes:Uint8Array}]
  const enc = new TextEncoder();
  const chunks = [], central = [];
  let offset = 0;
  for (const f of files) {
    const name = enc.encode(f.name), crc = crc32(f.bytes);
    const head = new DataView(new ArrayBuffer(30));
    head.setUint32(0, 0x04034b50, true); head.setUint16(4, 20, true);
    head.setUint32(14, crc, true);
    head.setUint32(18, f.bytes.length, true);
    head.setUint32(22, f.bytes.length, true);
    head.setUint16(26, name.length, true);
    chunks.push(new Uint8Array(head.buffer), name, f.bytes);
    const cen = new DataView(new ArrayBuffer(46));
    cen.setUint32(0, 0x02014b50, true); cen.setUint16(4, 20, true);
    cen.setUint16(6, 20, true); cen.setUint32(16, crc, true);
    cen.setUint32(20, f.bytes.length, true);
    cen.setUint32(24, f.bytes.length, true);
    cen.setUint16(28, name.length, true);
    cen.setUint32(42, offset, true);
    central.push(new Uint8Array(cen.buffer), name);
    offset += 30 + name.length + f.bytes.length;
  }
  const cenSize = central.reduce((a, c) => a + c.length, 0);
  const end = new DataView(new ArrayBuffer(22));
  end.setUint32(0, 0x06054b50, true);
  end.setUint16(8, files.length, true); end.setUint16(10, files.length, true);
  end.setUint32(12, cenSize, true); end.setUint32(16, offset, true);
  const all = [...chunks, ...central, new Uint8Array(end.buffer)];
  const out = new Uint8Array(all.reduce((a, c) => a + c.length, 0));
  let p = 0; for (const c of all) { out.set(c, p); p += c.length; }
  return out;
}

const xmlEsc = s => String(s).replaceAll("&", "&amp;").replaceAll("<", "&lt;")
  .replaceAll(">", "&gt;").replaceAll('"', "&quot;");

function sheetXml(rows) {
  const body = rows.map((row, r) => "<row>" + row.map((v, c) => {
    const ref = String.fromCharCode(65 + c) + (r + 1);
    if (v === null || v === undefined || v === "") return `<c r="${ref}"/>`;
    if (typeof v === "number") return `<c r="${ref}"><v>${v}</v></c>`;
    return `<c r="${ref}" t="inlineStr"><is><t xml:space="preserve">${xmlEsc(safeCell(v))}</t></is></c>`;
  }).join("") + "</row>").join("");
  return `<?xml version="1.0" encoding="UTF-8" standalone="yes"?>` +
    `<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">` +
    `<sheetData>${body}</sheetData></worksheet>`;
}

export function ordersToXlsx(orders) {
  const enc = new TextEncoder();
  // Order-level fee/discount live only on Orders so multi-item totals
  // never double-count them.
  const ordersRows = [["order_id", "status", "city", "ward", "landmark",
    "payment", "items_total_npr", "delivery_fee_npr", "discount_npr",
    "grand_total_npr", "source_platform"]];
  const itemsRows = [CSV_COLUMNS];
  const reviewRows = [["order_id", "unresolved"]];
  for (const o of orders) {
    let itemsTotal = 0, priced = true;
    for (const it of o.items) {
      const line = (it.unit_price_npr != null && it.quantity != null)
        ? it.unit_price_npr * it.quantity : null;
      if (line === null) priced = false; else itemsTotal += line;
      itemsRows.push([o.order_id, it.product, it.variant, it.size, it.color,
        it.quantity, it.unit, it.unit_price_npr, line, o.delivery?.city,
        o.delivery?.ward, o.payment?.method, o.status, o.source_platform]);
    }
    const fee = o.delivery_fee_npr ?? null, disc = o.discount_npr ?? null;
    ordersRows.push([o.order_id, o.status, o.delivery?.city, o.delivery?.ward,
      o.delivery?.landmark, o.payment?.method, priced ? itemsTotal : null,
      fee, disc,
      priced ? itemsTotal + (fee ?? 0) - (disc ?? 0) : null,
      o.source_platform]);
    for (const q of o.unresolved ?? []) reviewRows.push([o.order_id, q]);
  }
  const sheets = [["Orders", ordersRows], ["Items", itemsRows],
                  ["Needs Review", reviewRows]];
  const workbook = `<?xml version="1.0" encoding="UTF-8" standalone="yes"?>` +
    `<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" ` +
    `xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><sheets>` +
    sheets.map(([n], i) => `<sheet name="${n}" sheetId="${i + 1}" r:id="rId${i + 1}"/>`).join("") +
    `</sheets></workbook>`;
  const rels = `<?xml version="1.0" encoding="UTF-8" standalone="yes"?>` +
    `<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">` +
    sheets.map((_, i) => `<Relationship Id="rId${i + 1}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet${i + 1}.xml"/>`).join("") +
    `</Relationships>`;
  const types = `<?xml version="1.0" encoding="UTF-8" standalone="yes"?>` +
    `<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">` +
    `<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>` +
    `<Default Extension="xml" ContentType="application/xml"/>` +
    `<Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>` +
    sheets.map((_, i) => `<Override PartName="/xl/worksheets/sheet${i + 1}.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>`).join("") +
    `</Types>`;
  const rootRels = `<?xml version="1.0" encoding="UTF-8" standalone="yes"?>` +
    `<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">` +
    `<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/></Relationships>`;
  return zipStore([
    { name: "[Content_Types].xml", bytes: enc.encode(types) },
    { name: "_rels/.rels", bytes: enc.encode(rootRels) },
    { name: "xl/workbook.xml", bytes: enc.encode(workbook) },
    { name: "xl/_rels/workbook.xml.rels", bytes: enc.encode(rels) },
    ...sheets.map(([, rows], i) =>
      ({ name: `xl/worksheets/sheet${i + 1}.xml`, bytes: enc.encode(sheetXml(rows)) })),
  ]);
}

// --- social link import guard: exact allowed hosts, HTTPS only ---
export const ALLOWED_HOSTS = new Set([
  "www.instagram.com", "instagram.com",
  "www.facebook.com", "facebook.com", "m.facebook.com",
  "www.messenger.com", "messenger.com",
  "web.whatsapp.com",
]);

export function validateSocialLink(raw) {
  let url;
  try { url = new URL(raw); } catch { return { ok: false, reason: "not a URL" }; }
  if (url.protocol !== "https:") return { ok: false, reason: "HTTPS only" };
  if (!ALLOWED_HOSTS.has(url.hostname))
    return { ok: false, reason: `host not allowed: ${url.hostname}` };
  // A link alone grants no access to private content; the seller signs in
  // normally and import happens only from the visible tab on explicit action.
  return { ok: true, host: url.hostname, href: url.href };
}
