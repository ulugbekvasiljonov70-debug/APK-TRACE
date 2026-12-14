/* Preview shared finding values without saving or discarding the student's inputs. */
(function () {
  "use strict";
  var form = document.querySelector("[data-finding-matches-url]");
  if (!form || !window.fetch) return;
  var preview = form.querySelector("[data-finding-preview]");
  var results = preview.querySelector("[data-finding-preview-results]");
  var fields = form.querySelectorAll("textarea");
  var timer;
  var controller;
  var sequence = 0;

  function schedule() {
    window.clearTimeout(timer);
    if (controller) controller.abort();
    var current = ++sequence;
    var hasInput = Array.prototype.some.call(fields, function (field) { return field.value.trim(); });
    preview.hidden = !hasInput;
    if (!hasInput) {
      preview.removeAttribute("aria-busy");
      results.textContent = "";
      return;
    }
    preview.setAttribute("aria-busy", "true");
    results.textContent = preview.getAttribute("data-loading");
    timer = window.setTimeout(function () {
      controller = window.AbortController ? new AbortController() : null;
      fetch(form.getAttribute("data-finding-matches-url"), {
        method: "POST",
        credentials: "same-origin",
        headers: { "Accept": "application/json" },
        body: new FormData(form),
        signal: controller ? controller.signal : undefined
      }).then(function (response) {
        if (!response.ok) throw new Error("Preview failed");
        return response.json();
      }).then(function (data) {
        if (current !== sequence) return;
        // The server renders an autoescaped template; input is never used as raw markup.
        results.innerHTML = data.html;
        preview.removeAttribute("aria-busy");
      }).catch(function (error) {
        if (current !== sequence || error.name === "AbortError") return;
        results.textContent = preview.getAttribute("data-error");
        preview.removeAttribute("aria-busy");
      });
    }, 350);
  }
  fields.forEach(function (field) { field.addEventListener("input", schedule); });
  window.addEventListener("pageshow", schedule);
})();
