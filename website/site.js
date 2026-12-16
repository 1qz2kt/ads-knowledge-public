"use strict";
// Search box: the words go after "#", which the browser does not send to the server.
for (const form of document.querySelectorAll("form.search-box")) {
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    const words = form.querySelector("input").value.trim();
    location.href = form.getAttribute("action") + (words ? "#q=" + encodeURIComponent(words) : "");
  });
}
// The page list and the section list start open where there is room for them.
for (const [selector, query] of [[".side .fold", "(min-width: 62rem)"], [".toc .fold", "(min-width: 82rem)"]]) {
  const fold = document.querySelector(selector);
  if (!fold) continue;
  const wide = matchMedia(query);
  const set = () => { fold.open = wide.matches; };
  wide.addEventListener("change", set);
  set();
}
