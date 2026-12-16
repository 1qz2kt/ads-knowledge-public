"use strict";
// Pagefind's ready-made search box; words handed over by the header box arrive after "#q=".
const ui = new PagefindUI({
  element: "#search",
  bundlePath: new URL("pagefind/", location.href).pathname,
  showSubResults: true,
  showImages: false,
  // on a narrow screen the filter list and the on-screen keyboard would cover the results
  openFilters: matchMedia("(min-width: 40rem)").matches ? ["Platform"] : [],
  autofocus: !location.hash,
});
function fromAddress() {
  const found = location.hash.match(/^#q=(.+)$/);
  if (!found) return;
  let words = found[1];
  try { words = decodeURIComponent(words); } catch { /* a stray "%" in the address: search for it as typed */ }
  ui.triggerSearch(words);
}
addEventListener("hashchange", fromAddress);
fromAddress();
