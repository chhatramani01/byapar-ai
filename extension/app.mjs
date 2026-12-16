import { parseConversation } from "./parser.mjs";
import { ordersToCsv, ordersToXlsx, validateSocialLink } from "./export.mjs";

const $ = id => document.getElementById(id);
let draft = null, history = [];

function snapshot() { if (draft) history.push(JSON.stringify(draft)); }

function render() {
  if (!draft) { $("result").textContent = ""; $("items").innerHTML = ""; return; }
  $("result").textContent =
    `Status: ${draft.status} · City: ${draft.delivery.city ?? "—"} · ` +
    `Ward: ${draft.delivery.ward ?? "—"} · Payment: ${draft.payment.method ?? "—"} · ` +
    `Delivery fee: ${draft.delivery_fee_npr ?? "—"}`;
  const rows = draft.items.map((it, i) => `<tr>
    ${["product", "color", "size", "quantity", "unit", "unit_price_npr"]
      .map(f => `<td><input data-i="${i}" data-f="${f}" value="${it[f] ?? ""}"></td>`).join("")}
    <td><button data-del="${i}">✕</button></td></tr>`).join("");
  $("items").innerHTML = draft.items.length
    ? `<table><tr><th>Product</th><th>Color</th><th>Size</th><th>Qty</th>
       <th>Unit</th><th>Unit price</th><th></th></tr>${rows}</table>
       <p class="note">Evidence: ${draft.items.map(i =>
         i.evidence?.[0]?.quote ?? "").join(" | ")}</p>` : "<p>No items yet.</p>";
  $("unresolved").textContent = draft.unresolved.length
    ? "Needs review: " + draft.unresolved.join("; ") : "";
  document.querySelectorAll("#items input").forEach(inp =>
    inp.addEventListener("change", () => {
      snapshot();
      const it = draft.items[+inp.dataset.i], f = inp.dataset.f;
      it[f] = ["quantity", "unit_price_npr"].includes(f)
        ? (inp.value === "" ? null : Number(inp.value)) : (inp.value || null);
    }));
  document.querySelectorAll("[data-del]").forEach(btn =>
    btn.addEventListener("click", () => {
      snapshot(); draft.items.splice(+btn.dataset.del, 1); render();
    }));
}

$("parse").addEventListener("click", () => {
  snapshot();
  draft = { order_id: "local-" + Date.now(), source_platform: "paste",
            ...parseConversation($("chat").value) };
  render();
});
$("undo").addEventListener("click", () => {
  if (history.length) { draft = JSON.parse(history.pop()); render(); }
});
$("clear").addEventListener("click", () => {
  draft = null; history = []; $("chat").value = ""; $("link").value = "";
  $("approved").checked = false; render();
});
$("openLink").addEventListener("click", () => {
  const v = validateSocialLink($("link").value.trim());
  if (!v.ok) { $("linkMsg").textContent = "Not opened: " + v.reason; return; }
  $("linkMsg").textContent = "Opening " + v.host +
    " — sign in normally; a link alone gives no access to private chats.";
  window.open(v.href, "_blank", "noopener");
});
$("importSelection").addEventListener("click", async () => {
  // Explicit user action only, temporary active-tab access, visible
  // selection only. No cookies, hidden endpoints or monitoring.
  try {
    const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
    const [{ result }] = await chrome.scripting.executeScript({
      target: { tabId: tab.id },
      func: () => window.getSelection()?.toString() ?? "",
    });
    if (result) { $("chat").value = result; }
    else $("linkMsg").textContent = "No text selected on the tab; select messages first, or paste.";
  } catch {
    $("linkMsg").textContent = "Selection import unavailable here; paste the conversation instead.";
  }
});
function download(name, blob) {
  const a = document.createElement("a");
  a.href = URL.createObjectURL(blob); a.download = name; a.click();
  URL.revokeObjectURL(a.href);
}
function approvedDraft() {
  if (!draft) { alert("Parse a conversation first."); return null; }
  if (!$("approved").checked) { alert("Review and approve the draft before export."); return null; }
  return draft;
}
$("csv").addEventListener("click", () => {
  const d = approvedDraft(); if (!d) return;
  download("byapar-orders.csv",
    new Blob([ordersToCsv([d])], { type: "text/csv;charset=utf-8" }));
});
$("xlsx").addEventListener("click", () => {
  const d = approvedDraft(); if (!d) return;
  download("byapar-orders.xlsx", new Blob([ordersToXlsx([d])], {
    type: "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet" }));
});
