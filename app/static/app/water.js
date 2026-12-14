/* Suyuq shisha effektlari: bosilganda to'lqin, sichqoncha ostida yorug'lik, til tugmasi siljishi. */
(function () {
  "use strict";
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)");
  var PRESS = ".btn, .side-link, .status-tab, .lang-switch__btn, .filter-chip, .chat__item";
  var GLASS = ".card, .table-card, .dash-card, .kpi, .mini-stat, .filterbar, .auth__card, .team-stat, .org-node";

  // To'lqin alohida qatlamda chiziladi: tugmaning o'lchami va joylashuvi o'zgarmaydi.
  document.addEventListener("pointerdown", function (event) {
    if (reduce.matches || event.button) return;
    var target = event.target.closest(PRESS);
    if (!target || target.disabled) return;
    var box = target.getBoundingClientRect();
    var layer = document.createElement("span");
    var ring = document.createElement("span");
    layer.className = "water-ripple";
    layer.setAttribute("aria-hidden", "true");
    layer.style.cssText = "left:" + box.left + "px;top:" + box.top + "px;width:" + box.width +
      "px;height:" + box.height + "px;border-radius:" + getComputedStyle(target).borderRadius;
    ring.style.left = event.clientX - box.left + "px";
    ring.style.top = event.clientY - box.top + "px";
    ring.style.setProperty("--size", Math.max(box.width, box.height) * 2.2 + "px");
    layer.appendChild(ring);
    document.body.appendChild(layer);
    window.setTimeout(function () { layer.remove(); }, 750);
  }, { passive: true });

  var lit = null;
  var queued = false;
  var lastMove = null;
  document.addEventListener("pointermove", function (event) {
    if (event.pointerType === "touch" || reduce.matches) return;
    lastMove = event;
    if (queued) return;
    queued = true;
    window.requestAnimationFrame(function () {
      queued = false;
      var card = lastMove.target.closest ? lastMove.target.closest(GLASS) : null;
      if (lit && lit !== card) lit.classList.remove("is-lit");
      lit = card;
      if (!card) return;
      var box = card.getBoundingClientRect();
      card.style.setProperty("--mx", lastMove.clientX - box.left + "px");
      card.style.setProperty("--my", lastMove.clientY - box.top + "px");
      card.classList.add("is-lit");
    });
  }, { passive: true });

  // Yangi til ochilguncha shisha tugma tanlangan tomonga suzib o'tadi.
  document.querySelectorAll("[data-lang-switch]").forEach(function (form) {
    form.addEventListener("submit", function (event) {
      if (!event.submitter) return;
      form.querySelectorAll("button").forEach(function (button) {
        button.setAttribute("aria-pressed", button === event.submitter ? "true" : "false");
      });
    });
  });
})();
