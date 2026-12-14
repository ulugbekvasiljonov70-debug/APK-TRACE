/* Raqamli Qalqon · jonli orqa fon: to'g'ri chiziqli tarmoq, qalqon va yozuvlar (kutubxonasiz).
   Shaffoflik va ranglar cyber-bg.css da. "Harakatni kamaytirish" yoqilsa, bitta qotgan kadr chiziladi. */
(function () {
  "use strict";

  var canvas = document.createElement("canvas");
  var ctx = canvas.getContext && canvas.getContext("2d");
  if (!ctx) return;
  canvas.className = "cyber-bg";
  canvas.setAttribute("aria-hidden", "true");
  document.body.insertBefore(canvas, document.body.firstChild);
  document.documentElement.classList.add("has-cyber");

  var root = document.documentElement;
  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)");
  var systemDark = window.matchMedia("(prefers-color-scheme: dark)");
  var isLogin = document.body.classList.contains("auth-page");

  var LINK = 175;          // tugunlar shu masofadan yaqin bo'lsa ulanadi, px
  var REPEL = 150;         // sichqoncha ta'siri radiusi, px
  var LABELS = [           // [matn, belgi, x, y] - joyi ekran ulushida
    ["DOMEN", "globe", 0.3, 0.2], ["IP", "node", 0.44, 0.28], ["SMISHING", "mail", 0.9, 0.25],
    ["FISHING", "hook", 0.27, 0.5], ["INTERNET", "globe", 0.45, 0.82],
    ["IP ADDRESSES", "node", 0.9, 0.7], ["DOMAINS", "globe", 0.7, 0.9]
  ];
  var ICONS = {
    globe: "M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18M3 12h18M12 3c3.4 3 3.4 15 0 18M12 3c-3.4 3-3.4 15 0 18",
    node: "M5 5h14v6H5zM5 13h14v6H5zM8 8h1M8 16h1",
    mail: "M3 6h18v12H3zM3 7l9 6 9-6",
    hook: "M14 3v10a4 4 0 1 1-8 0v-2l3 3M14 3h.01"
  };
  var SHIELD = "M50 4 92 18V50C92 78 74 98 50 108 26 98 8 78 8 50V18Z";

  var width = 0, height = 0, dpr = 1, frame = 0, last = 0, slow = 0, matrixTime = 0;
  var nodes = [], labels = [], colors = {}, sprites = {};
  var matrix = document.createElement("canvas");
  var pointer = { x: -9999, y: -9999, px: 0, py: 0 };

  function random(a, b) { return a + Math.random() * (b - a); }

  function readColors() {
    var chosen = root.getAttribute("data-theme");
    var dark = chosen ? chosen === "dark" : systemDark.matches;
    colors = dark
      ? { main: "125,211,252", blue: "56,140,248", gold: "94,234,212", white: "224,242,254" }
      : { main: "2,132,199", blue: "79,110,240", gold: "13,148,136", white: "90,130,175" };
    sprites = {};
    ["main", "blue", "gold", "white"].forEach(function (name) { sprites[name] = glow(colors[name]); });
  }

  // Yorug'lik oldindan chiziladi: har kadrda shadowBlur ishlatish juda sekin.
  function glow(rgb) {
    var c = document.createElement("canvas");
    c.width = c.height = 64;
    var g = c.getContext("2d");
    var fill = g.createRadialGradient(32, 32, 0, 32, 32, 32);
    fill.addColorStop(0, "rgba(" + rgb + ",1)");
    fill.addColorStop(0.14, "rgba(" + rgb + ",0.75)");
    fill.addColorStop(0.35, "rgba(" + rgb + ",0.16)");
    fill.addColorStop(1, "rgba(" + rgb + ",0)");
    g.fillStyle = fill;
    g.fillRect(0, 0, 64, 64);
    return c;
  }

  function makeNode(x, y) {
    var pick = Math.random();
    return {
      x: x, y: y, vx: random(-11, 11), vy: random(-11, 11), ox: 0, oy: 0,
      size: random(5, 13), phase: random(0, 6.28), depth: random(0.4, 1),
      color: pick < 0.6 ? "main" : pick < 0.78 ? "blue" : pick < 0.93 ? "gold" : "white"
    };
  }

  function resize() {
    dpr = Math.min(window.devicePixelRatio || 1, 1.5);
    width = window.innerWidth;
    height = window.innerHeight;
    canvas.width = Math.round(width * dpr);
    canvas.height = Math.round(height * dpr);
    var count = Math.round(Math.min(95, Math.max(26, width * height / 15000)));
    nodes = [];
    for (var i = 0; i < count; i += 1) nodes.push(makeNode(random(0, width), random(0, height)));
    labels = LABELS.slice(0, width < 700 ? 4 : LABELS.length).map(function (item) {
      // Kirish sahifasida o'rtada forma bor: yozuvlar uning ikki yoniga suriladi.
      var place = isLogin && width > 900 ? (item[2] < 0.5 ? item[2] * 0.55 : Math.max(item[2] * 0.96, 0.68)) : item[2];
      ctx.font = "600 " + (width < 700 ? 14 : 19) + "px Inter, system-ui, sans-serif";
      var limit = Math.max(20, width - ctx.measureText(item[0]).width - 80);
      var node = makeNode(Math.min(place * width, limit), item[3] * height);
      node.color = "main";
      node.text = item[0];
      node.icon = new Path2D(ICONS[item[1]]);
      node.homeX = node.x;
      node.homeY = node.y;
      nodes.push(node);
      return node;
    });
    matrix.width = width;
    matrix.height = height;
    drawMatrix();
  }

  function drawMatrix() {
    var m = matrix.getContext("2d");
    m.clearRect(0, 0, width, height);
    m.font = "13px ui-monospace, Consolas, monospace";
    for (var x = 8; x < width; x += 30) {
      var start = Math.random() * height;
      for (var k = 0, n = 5 + Math.random() * 12; k < n; k += 1) {
        m.fillStyle = "rgba(" + colors.blue + "," + (0.3 * (1 - k / n)).toFixed(3) + ")";
        m.fillText(Math.random() < 0.5 ? "0" : "1", x, (start + k * 19) % height);
      }
    }
  }

  function move(dt, time) {
    for (var i = 0; i < nodes.length; i += 1) {
      var n = nodes[i];
      n.x += n.vx * dt;
      n.y += n.vy * dt;
      if (n.text) {                     // yozuvlar o'z joyi atrofida suzadi
        n.vx += (n.homeX - n.x) * 0.25 * dt + Math.sin(time * 0.6 + n.phase) * 5 * dt;
        n.vy += (n.homeY - n.y) * 0.25 * dt + Math.cos(time * 0.5 + n.phase) * 5 * dt;
      } else {
        if (n.x < -30) n.x = width + 30; else if (n.x > width + 30) n.x = -30;
        if (n.y < -30) n.y = height + 30; else if (n.y > height + 30) n.y = -30;
      }
      var dx = n.x - pointer.x, dy = n.y - pointer.y, d = Math.sqrt(dx * dx + dy * dy);
      var tx = pointer.px * 14 * n.depth, ty = pointer.py * 14 * n.depth;
      if (d < REPEL && d > 0.1) {
        var push = (1 - d / REPEL) * 42;
        tx += dx / d * push;
        ty += dy / d * push;
      }
      var ease = Math.min(1, dt * 5);
      n.ox += (tx - n.ox) * ease;
      n.oy += (ty - n.oy) * ease;
      n.dx = n.x + n.ox + Math.sin(time * 1.7 + n.phase) * 1.2;   // yengil tebranish
      n.dy = n.y + n.oy + Math.cos(time * 1.5 + n.phase) * 1.2;
    }
  }

  function drawLinks() {
    ctx.lineWidth = 1;
    for (var i = 0; i < nodes.length; i += 1) {
      var a = nodes[i];
      for (var j = i + 1; j < nodes.length; j += 1) {
        var b = nodes[j], dx = a.dx - b.dx, dy = a.dy - b.dy, d2 = dx * dx + dy * dy;
        if (d2 > LINK * LINK) continue;
        var strength = 1 - Math.sqrt(d2) / LINK;
        ctx.strokeStyle = "rgba(" + colors[a.color === "gold" ? "gold" : "main"] + "," + (strength * 0.5).toFixed(2) + ")";
        ctx.beginPath();
        ctx.moveTo(a.dx, a.dy);
        ctx.lineTo(b.dx, b.dy);
        ctx.stroke();
      }
    }
  }

  function drawNodes(time) {
    for (var i = 0; i < nodes.length; i += 1) {
      var n = nodes[i], size = n.size * (1 + 0.18 * Math.sin(time * 2 + n.phase)) * 2;
      ctx.globalAlpha = 0.55 + 0.35 * n.depth;
      ctx.drawImage(sprites[n.color], n.dx - size / 2, n.dy - size / 2, size, size);
    }
    ctx.globalAlpha = 1;
  }

  function drawLabels(time) {
    var font = width < 700 ? 14 : 19;
    ctx.font = "600 " + font + "px Inter, system-ui, sans-serif";
    ctx.textBaseline = "middle";
    ctx.lineWidth = 1.6;
    labels.forEach(function (n) {
      ctx.globalAlpha = 0.72 + 0.2 * Math.sin(time * 1.1 + n.phase);
      ctx.strokeStyle = ctx.fillStyle = "rgb(" + colors.main + ")";
      ctx.save();
      ctx.translate(n.dx + 12, n.dy - 12);
      ctx.stroke(n.icon);
      ctx.restore();
      ctx.fillText(n.text, n.dx + 44, n.dy + 1);
    });
    ctx.globalAlpha = 1;
  }

  var shieldPath = new Path2D(SHIELD);
  function drawShield(time) {
    var scale = Math.min(width, height) * (width < 700 ? 0.0042 : 0.0036);
    var x = width * (isLogin && width > 900 ? 0.79 : width > 900 ? 0.62 : 0.5) + pointer.px * 8 + Math.sin(time * 0.5) * 5;
    var y = height * 0.5 + pointer.py * 8 + Math.cos(time * 0.6) * 6;
    var pulse = 0.5 + 0.5 * Math.sin(time * 1.2);
    var strength = isLogin ? 1 : 0.5;    // ish sahifalarida qalqon xiraroq
    ctx.save();
    ctx.globalAlpha = (0.32 + 0.12 * pulse) * strength;
    ctx.drawImage(sprites.blue, x - scale * 100, y - scale * 100, scale * 200, scale * 200);
    ctx.globalAlpha = strength;
    ctx.translate(x, y);
    ctx.scale(scale, scale);
    ctx.translate(-50, -56);
    var fill = ctx.createLinearGradient(0, 4, 0, 108);
    fill.addColorStop(0, "rgba(" + colors.main + ",0.34)");
    fill.addColorStop(1, "rgba(" + colors.blue + ",0.14)");
    ctx.fillStyle = fill;
    ctx.fill(shieldPath);
    ctx.lineJoin = "round";
    [[7, 0.1], [4, 0.2], [1.6, 0.9]].forEach(function (line) {
      ctx.lineWidth = line[0];
      ctx.strokeStyle = "rgba(" + colors.main + "," + line[1] * (0.8 + 0.2 * pulse) + ")";
      ctx.stroke(shieldPath);
    });
    // Android: bosh, tana, qo'l va oyoqlar
    ctx.fillStyle = ctx.strokeStyle = "rgba(" + colors.main + ",0.9)";
    ctx.beginPath();
    ctx.arc(50, 39, 13, Math.PI, 0);
    ctx.fill();
    ctx.lineCap = "round";
    ctx.lineWidth = 1.5;
    ctx.beginPath();
    ctx.moveTo(43, 28); ctx.lineTo(40, 23);
    ctx.moveTo(57, 28); ctx.lineTo(60, 23);
    ctx.stroke();
    ctx.fillRect(37, 41, 26, 22);
    ctx.lineWidth = 5;
    ctx.beginPath();
    ctx.moveTo(32, 45); ctx.lineTo(32, 57);
    ctx.moveTo(68, 45); ctx.lineTo(68, 57);
    ctx.moveTo(45, 62); ctx.lineTo(45, 70);
    ctx.moveTo(55, 62); ctx.lineTo(55, 70);
    ctx.stroke();
    ctx.fillStyle = "rgba(3,11,23,0.85)";
    ctx.fillRect(43.5, 33, 2.4, 2.4);
    ctx.fillRect(54.1, 33, 2.4, 2.4);
    ctx.fillStyle = "rgba(" + colors.main + ",0.95)";
    ctx.font = "700 15px Inter, system-ui, sans-serif";
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.fillText("APK", 50, 84);
    ctx.restore();
  }

  function draw(time) {
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.clearRect(0, 0, width, height);
    ctx.globalAlpha = 0.6;
    ctx.drawImage(matrix, pointer.px * 4, pointer.py * 4);
    ctx.globalAlpha = 1;
    drawLinks();
    drawShield(time);
    drawNodes(time);
    drawLabels(time);
  }

  function loop(now) {
    frame = window.requestAnimationFrame(loop);
    // 30 kadr yetarli: shisha panellardagi blur har kadrda qayta hisoblanadi.
    if (last && now - last < 30) return;
    var gap = last ? now - last : 33;
    last = now;
    // Kuchsiz kompyuterda tugunlar soni o'zi kamayadi.
    slow = gap > 48 && gap < 200 ? slow + 1 : Math.max(0, slow - 2);
    if (slow > 40 && nodes.length > 34) {
      nodes.splice(0, 12);
      slow = 0;
    }
    if (now - matrixTime > 1400) {
      matrixTime = now;
      drawMatrix();
    }
    move(Math.min(gap, 50) / 1000, now / 1000);
    draw(now / 1000);
  }

  function start() {
    window.cancelAnimationFrame(frame);
    frame = last = 0;
    move(0, 0);
    draw(0);
    if (!document.hidden && !reduceMotion.matches) frame = window.requestAnimationFrame(loop);
  }

  function themeChanged() {
    readColors();
    drawMatrix();
    draw(0);
  }

  readColors();
  resize();
  start();

  var resizeTimer;
  window.addEventListener("resize", function () {
    window.clearTimeout(resizeTimer);
    resizeTimer = window.setTimeout(function () { resize(); start(); }, 150);
  });
  window.addEventListener("pointermove", function (event) {
    pointer.x = event.clientX;
    pointer.y = event.clientY;
    pointer.px = event.clientX / width * 2 - 1;
    pointer.py = event.clientY / height * 2 - 1;
  }, { passive: true });
  function pointerAway() { pointer.x = pointer.y = -9999; }
  document.documentElement.addEventListener("pointerleave", pointerAway);
  window.addEventListener("pointerup", function (event) {
    if (event.pointerType === "touch") pointerAway();
  });
  document.addEventListener("visibilitychange", start);
  reduceMotion.addEventListener("change", start);
  systemDark.addEventListener("change", themeChanged);
  new MutationObserver(themeChanged).observe(root, { attributes: true, attributeFilter: ["data-theme"] });
})();
