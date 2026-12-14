/* Raqamli Qalqon · APK tahlil — kichik interfeys yordamchilari (kutubxonasiz). */
(function () {
  "use strict";

  // CSRF tokenini cookie'dan formalarga yangilab qo'yish (orqaga qaytilganda eskirmasin).
  function getCookie(name) {
    var parts = (document.cookie || "").split("; ");
    for (var i = 0; i < parts.length; i += 1) {
      if (parts[i].indexOf(name + "=") === 0) {
        return decodeURIComponent(parts[i].slice(name.length + 1));
      }
    }
    return "";
  }

  function syncCsrfTokens() {
    var token = getCookie("csrftoken");
    if (!token) return;
    document.querySelectorAll("input[name='csrfmiddlewaretoken']").forEach(function (input) {
      input.value = token;
    });
  }

  document.addEventListener("submit", syncCsrfTokens, true);
  window.addEventListener("pageshow", syncCsrfTokens);
  syncCsrfTokens();

  // Tungi / kunduzgi rejim. Tanlov brauzerda saqlanadi; tanlanmagan bo'lsa
  // kompyuter sozlamasiga ergashadi.
  var themeToggle = document.querySelector("[data-theme-toggle]");
  var root = document.documentElement;
  var systemDark = window.matchMedia ? window.matchMedia("(prefers-color-scheme: dark)") : null;

  function currentTheme() {
    var chosen = root.getAttribute("data-theme");
    if (chosen === "dark" || chosen === "light") return chosen;
    return systemDark && systemDark.matches ? "dark" : "light";
  }

  function syncThemeButton() {
    if (!themeToggle) return;
    var dark = currentTheme() === "dark";
    var label = themeToggle.getAttribute(dark ? "data-label-light" : "data-label-dark");
    themeToggle.setAttribute("aria-label", label);
    themeToggle.setAttribute("title", label);
  }

  if (themeToggle) {
    themeToggle.addEventListener("click", function () {
      var next = currentTheme() === "dark" ? "light" : "dark";
      root.setAttribute("data-theme", next);
      try {
        localStorage.setItem("theme", next);
      } catch (error) {}
      syncThemeButton();
    });
    if (systemDark && systemDark.addEventListener) {
      systemDark.addEventListener("change", syncThemeButton);
    }
    syncThemeButton();
  }

  // Vertikal menyu: keng ekranda yig'iladi (tanlov saqlanadi), torida chapdan chiqadi.
  var toggle = document.querySelector("[data-nav-toggle]");
  var sidebar = document.getElementById("mainNav");
  if (toggle && sidebar) {
    var narrow = window.matchMedia("(max-width: 1400px)");
    var drawerOpen = false;

    function syncNav() {
      var open = narrow.matches ? drawerOpen : root.getAttribute("data-sidebar") !== "closed";
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
      document.body.classList.toggle("nav-open", narrow.matches && drawerOpen);
    }

    function closeNav() {
      drawerOpen = false;
      syncNav();
    }

    toggle.addEventListener("click", function () {
      if (narrow.matches) {
        drawerOpen = !drawerOpen;
      } else {
        var closed = root.getAttribute("data-sidebar") === "closed";
        if (closed) root.removeAttribute("data-sidebar");
        else root.setAttribute("data-sidebar", "closed");
        try {
          localStorage.setItem("sidebar", closed ? "open" : "closed");
        } catch (error) {}
      }
      syncNav();
      if (narrow.matches && drawerOpen) {
        var first = sidebar.querySelector("a.is-active") || sidebar.querySelector("a");
        if (first) first.focus();
      }
    });

    document.querySelector("[data-nav-close]").addEventListener("click", closeNav);
    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape" && narrow.matches && drawerOpen) {
        closeNav();
        toggle.focus();
      }
    });
    window.addEventListener("resize", syncNav);
    window.addEventListener("pageshow", closeNav);
    syncNav();

    // Yumshoq yorug'lik sichqoncha ustidagi bandga siljiydi, keyin faol bandga qaytadi.
    var list = sidebar.querySelector("[data-nav-list]");
    var glow = sidebar.querySelector("[data-nav-glow]");
    var activeLink = list.querySelector("a.is-active");

    function moveGlow(link) {
      glow.classList.toggle("is-visible", !!link);
      if (!link) return;
      glow.style.height = link.offsetHeight + "px";
      glow.style.transform = "translateY(" + link.offsetTop + "px)";
    }

    list.querySelectorAll("a").forEach(function (link) {
      link.addEventListener("mouseenter", function () { moveGlow(link); });
      link.addEventListener("focus", function () { moveGlow(link); });
    });
    function resetGlow() { moveGlow(activeLink); }
    list.addEventListener("mouseleave", resetGlow);
    list.addEventListener("focusout", resetGlow);
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(resetGlow);
    // Sahifa ochilganda yorug'lik siljimasdan, darhol joyida tursin.
    glow.style.transition = "none";
    resetGlow();
    void glow.offsetHeight;
    glow.style.transition = "";
  }

  // Tasdiq talab qiladigan formalar: <form data-confirm="...">.
  document.addEventListener("submit", function (event) {
    var form = event.target;
    var message = form.getAttribute && form.getAttribute("data-confirm");
    if (message && !window.confirm(message)) {
      event.preventDefault();
      event.stopImmediatePropagation();
    }
  });

  // Butun qator bosiladigan jadvallar: <tr data-href="...">.
  document.addEventListener("click", function (event) {
    var row = event.target.closest("tr[data-href]");
    if (!row) return;
    if (event.target.closest("a, button, input, select, textarea, label, form")) return;
    if (window.getSelection && String(window.getSelection())) return;
    window.location.href = row.getAttribute("data-href");
  });

  // Nusxalash tugmasi: <button data-copy="qiymat">.
  document.addEventListener("click", function (event) {
    var button = event.target.closest("[data-copy]");
    if (!button) return;
    var value = button.getAttribute("data-copy");
    var done = function () {
      var original = button.getAttribute("aria-label");
      button.setAttribute("aria-label", button.getAttribute("data-copied") || "OK");
      button.classList.add("is-copied");
      window.setTimeout(function () {
        button.setAttribute("aria-label", original);
        button.classList.remove("is-copied");
      }, 1500);
    };
    if (navigator.clipboard && window.isSecureContext) {
      navigator.clipboard.writeText(value).then(done);
    } else {
      var area = document.createElement("textarea");
      area.value = value;
      area.setAttribute("readonly", "");
      area.style.position = "absolute";
      area.style.left = "-9999px";
      document.body.appendChild(area);
      area.select();
      try {
        document.execCommand("copy");
        done();
      } finally {
        document.body.removeChild(area);
      }
    }
  });

  // Tahlil izohi: yozish to'xtagach o'zi saqlanadi; saqlanmasa yuborishdan oldin ogohlantiriladi.
  var noteForm = document.querySelector("[data-note-form]");
  if (noteForm) {
    var field = noteForm.querySelector("textarea");
    var flag = noteForm.querySelector("[data-note-dirty]");
    var noteCheck = document.querySelector("[data-note-check]");
    var initial = field.value;
    var noteTimer;
    var saving = false;
    var isDirty = function () {
      return field.value !== initial;
    };
    var showNote = function (key) {
      flag.textContent = noteForm.getAttribute("data-" + key);
      flag.hidden = false;
    };
    var saveNote = function () {
      window.clearTimeout(noteTimer);
      if (!isDirty() || saving) return;
      var value = field.value;
      saving = true;
      showNote("saving");
      syncCsrfTokens();
      fetch(noteForm.action, {
        method: "POST",
        credentials: "same-origin",
        headers: { "X-Requested-With": "XMLHttpRequest" },
        body: new FormData(noteForm)
      }).then(function (response) {
        // Sessiya tugagan bo'lsa kirish sahifasi qaytadi - bu saqlanish emas.
        if (!response.ok || response.redirected) throw new Error("not saved");
        return response.json();
      }).then(function () {
        saving = false;
        initial = value;
        if (noteCheck) noteCheck.classList.toggle("is-ok", !!value.trim());
        if (isDirty()) noteTimer = window.setTimeout(saveNote, 1200);
        else showNote("saved");
      }).catch(function () {
        saving = false;
        showNote("failed");
      });
    };
    field.addEventListener("input", function () {
      showNote("dirty");
      window.clearTimeout(noteTimer);
      noteTimer = window.setTimeout(saveNote, 1200);
    });
    field.addEventListener("blur", saveNote);
    noteForm.addEventListener("submit", function () {
      window.clearTimeout(noteTimer);
      initial = field.value;
    });
    document.querySelectorAll("[data-guard-note]").forEach(function (form) {
      form.addEventListener("submit", function (event) {
        if (isDirty() && !window.confirm(form.getAttribute("data-guard-note"))) {
          event.preventDefault();
          event.stopImmediatePropagation();
        }
      });
    });
  }

  // Jadval zichligi: keng yoki ixcham. Tanlov brauzerda saqlanadi.
  var density = document.querySelector("[data-density-toggle]");
  if (density) {
    var syncDensity = function () {
      density.setAttribute("aria-pressed", root.getAttribute("data-density") === "compact" ? "true" : "false");
    };
    density.addEventListener("click", function () {
      var compact = root.getAttribute("data-density") !== "compact";
      if (compact) root.setAttribute("data-density", "compact");
      else root.removeAttribute("data-density");
      try {
        localStorage.setItem("density", compact ? "compact" : "wide");
      } catch (error) {}
      syncDensity();
    });
    syncDensity();
  }

  // "/" bosilganda qidiruv maydoniga o'tish.
  document.addEventListener("keydown", function (event) {
    if (event.key !== "/" || event.ctrlKey || event.metaKey || event.altKey) return;
    if (event.target.closest && event.target.closest("input, textarea, select, [contenteditable]")) return;
    var search = document.querySelector(".shell input[type='search']");
    if (!search) return;
    event.preventDefault();
    search.focus();
    search.select();
  });

  // Bir nechta ishni belgilash.
  var bulkForm = document.querySelector("[data-bulk-form]");
  function syncBulk() {
    if (!bulkForm) return;
    var items = document.querySelectorAll("[data-bulk-item]");
    var checked = document.querySelectorAll("[data-bulk-item]:checked").length;
    var all = document.querySelector("[data-bulk-all]");
    bulkForm.hidden = checked === 0;
    bulkForm.querySelector("[data-bulk-count]").textContent = checked;
    if (all) {
      all.disabled = items.length === 0;
      all.checked = checked > 0 && checked === items.length;
      all.indeterminate = checked > 0 && checked < items.length;
    }
  }
  document.addEventListener("change", function (event) {
    if (event.target.matches("[data-bulk-all]")) {
      document.querySelectorAll("[data-bulk-item]").forEach(function (item) {
        item.checked = event.target.checked;
      });
      syncBulk();
    } else if (event.target.matches("[data-bulk-item]")) {
      syncBulk();
    }
  });
  window.addEventListener("pageshow", syncBulk);
  syncBulk();

  // Jonli filtr: natija sahifa to'liq yangilanmasdan chiqadi. Xato bo'lsa oddiy so'rovga o'tadi.
  var liveForm = document.querySelector("[data-live-form]");
  if (liveForm && window.fetch && window.DOMParser && window.AbortController && window.URLSearchParams) {
    var liveTimer;
    var liveRequest;
    var runLive = function () {
      window.clearTimeout(liveTimer);
      if (liveRequest) liveRequest.abort();
      var request = liveRequest = new AbortController();
      var params = new URLSearchParams();
      new FormData(liveForm).forEach(function (value, key) {
        if (value) params.append(key, value);
      });
      var query = params.toString();
      var url = window.location.pathname + (query ? "?" + query : "");
      fetch(url, { credentials: "same-origin", signal: request.signal }).then(function (response) {
        if (!response.ok || response.redirected) throw new Error("live filter failed");
        return response.text();
      }).then(function (html) {
        if (request !== liveRequest) return;
        var page = new DOMParser().parseFromString(html, "text/html");
        document.querySelectorAll("[data-live-part]").forEach(function (part) {
          var fresh = page.querySelector("[data-live-part='" + part.getAttribute("data-live-part") + "']");
          if (fresh) part.innerHTML = fresh.innerHTML;
        });
        window.history.replaceState(null, "", url);
        syncCsrfTokens();
        syncBulk();
      }).catch(function (error) {
        if (error.name !== "AbortError" && request === liveRequest) window.location.assign(url);
      });
    };
    liveForm.addEventListener("input", function (event) {
      if (event.target.type !== "search") return;
      window.clearTimeout(liveTimer);
      liveTimer = window.setTimeout(runLive, 400);
    });
    liveForm.addEventListener("change", function (event) {
      if (event.target.tagName === "SELECT") runLive();
    });
    liveForm.addEventListener("submit", function (event) {
      event.preventDefault();
      runLive();
    });
  }
})();
