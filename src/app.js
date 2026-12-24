(function () {
  "use strict";
  var $ = function (id) { return document.getElementById(id); };
  var all = function (sel, root) { return [].slice.call((root || document).querySelectorAll(sel)); };
  var norm = function (s) { return (s || "").normalize("NFKD").replace(/[\u0300-\u036f]/g, "").toLowerCase(); };
  var esc = function (s) { return (s || "").replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/"/g, "&quot;"); };
  function store(k, v) { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch (e) { return null; } }

  /* theme: dark unless the reader asks for light */
  var tb = $("theme-btn"), root = document.documentElement;
  function label() { if (tb) tb.textContent = root.dataset.theme === "light" ? "Lights down" : "House lights"; }
  if (tb) { label(); tb.addEventListener("click", function () { var n = root.dataset.theme === "light" ? "dark" : "light"; root.dataset.theme = n; store("patch-theme", n); label(); }); }

  all("sup.fn a").forEach(function (a) { var li = $("src-" + a.dataset.n); if (li) a.title = li.textContent.trim(); });

  /* row links copy their address, so one tech can text a fix to another */
  all(".rl").forEach(function (a) {
    a.addEventListener("click", function () {
      if (navigator.clipboard) navigator.clipboard.writeText(a.href).then(function () { a.textContent = "link copied"; setTimeout(function () { a.textContent = "link"; }, 1600); }, function () {});
    });
  });

  /* a link to a row opens the part under it */
  function openRow() { var r = location.hash.length > 1 && $(location.hash.slice(1)), n = r && r.nextElementSibling; if (n && n.className === "deep") n.querySelector("details").open = true; }
  openRow(); window.addEventListener("hashchange", openRow);

  /* decision trees: one step at a time, with the flat table underneath */
  all("table.tree").forEach(function (t) {
    var box = document.createElement("div"), trail = [];
    box.className = "step"; box.setAttribute("aria-live", "polite");
    t.parentNode.parentNode.insertBefore(box, t.parentNode);
    function show(tr) {
      var td = tr.children, q = td[0].querySelector(".sym").textContent;
      box.innerHTML = "<p>" + esc(q) + '</p><div class="yn"></div>';
      var yn = box.lastChild;
      ["Yes", "No"].forEach(function (w, i) {
        var b = document.createElement("button"); b.type = "button"; b.textContent = w;
        b.addEventListener("click", function () {
          trail.push(tr);
          var go = td[i + 1].querySelector("a.go");
          if (go) return show($(go.getAttribute("href").slice(1)));
          box.innerHTML = "<p>" + td[i + 1].innerHTML + '</p><div class="yn"></div>'; back(box.lastChild);
        });
        yn.appendChild(b);
      });
      back(yn);
    }
    function back(yn) {
      if (!trail.length) return;
      var b = document.createElement("button"); b.type = "button"; b.className = "back"; b.textContent = "Back";
      b.addEventListener("click", function () { show(trail.pop()); }); yn.appendChild(b);
    }
    show(t.tBodies[0].rows[0]);
  });

  /* the finder */
  var q = $("q"), rd = $("rows-data");
  if (!q || !rd) return;
  var data = JSON.parse(rd.textContent), rows = data.r, ch = data.c, btn = "", shown = 25;
  var STOP = " a an and the is are it its in on of to my i no not wont won't will does doesnt doesn't do for with from at any there has ";
  var SAME = { cdj: "deck", cdjs: "deck", xdj: "deck", decks: "deck", player: "deck", dj: "", mic: "mic", microphone: "mic", mics: "mic", phones: "headphone", headphones: "headphone", cans: "headphone", stick: "usb", thumb: "usb", drive: "usb",
    lights: "light", lighting: "light", speakers: "speaker", monitors: "monitor", projector: "projector", smoke: "haze", fogger: "fog", ethernet: "ethernet", lan: "ethernet", computer: "laptop", macbook: "mac", tv: "screen", led: "led", buzzing: "buzz", humming: "hum", flickering: "flicker", strobing: "flicker", silent: "sound", silence: "sound", sound: "silent", audio: "sound", laser: "laser", lasers: "laser", hazer: "haze", mixer: "mixer", dead: "dead", crackling: "crackl", crackle: "crackl" };
  rows.forEach(function (r) { r.S = norm(r.s); r.A = norm([r.w, r.f, r.n, r.d || "", r.i.replace(/-/g, " "), (ch[r.c] || {}).t].join(" ")); });
  function hits(t) {
    var words = norm(t).split(/[^a-z0-9.\-]+/).filter(function (w) { return w && STOP.indexOf(" " + w + " ") < 0; });
    if (!words.length) return null;
    var need = Math.max(1, Math.floor(words.length * 0.6)), out = [];
    rows.forEach(function (r) {
      if (btn && ch[r.c].b.indexOf(btn) < 0) return;
      var sc = 0, n = 0;
      words.forEach(function (w) {
        var alt = SAME[w], s = r.S.indexOf(w) > -1 || (alt && r.S.indexOf(alt) > -1), a = r.A.indexOf(w) > -1 || (alt && r.A.indexOf(alt) > -1);
        if (s) { sc += 5; n++; } else if (a) { sc += 1; n++; }
      });
      if (n >= need) out.push([sc + (n === words.length ? 4 : 0) - r.k, r]);
    });
    return out.sort(function (a, b) { return b[0] - a[0]; }).map(function (x) { return x[1]; });
  }
  function draw() {
    var t = q.value.trim(), list = t ? hits(t) : null;
    if (!list) list = btn ? rows.filter(function (r) { return ch[r.c].b.indexOf(btn) > -1; }).sort(function (a, b) { return a.k - b.k; }) : null;
    if (!list) { $("res").innerHTML = ""; $("cnt").textContent = ""; return; }
    $("cnt").textContent = list.length ? list.length + (list.length === 1 ? " match" : " matches") : "Nothing matches. Try fewer words, or start at the master knob.";
    $("res").innerHTML = list.slice(0, shown).map(function (r) {
      var b = r.k ? "<span>" + [r.w, r.f, r.n].map(function (v, i) { return v && r.h[i + 1] ? "<i>" + esc(r.h[i + 1]) + "</i>" + esc(v) + " " : ""; }).join("") + "</span>"
        : "<span><i>First</i>" + esc(r.f) + "</span><span><i>Then</i>" + esc(r.n) + "</span>";
      return '<a class="hit" href="/' + r.c + "/#" + r.i + '"><b>' + esc(r.s) + "</b>" + b + '<span class="in">' + esc(ch[r.c].t) + "</span></a>";
    }).join("") + (list.length > shown ? '<button type="button" class="more" id="more">Show more</button>' : "");
    var m = $("more"); if (m) m.addEventListener("click", function () { shown += 50; draw(); });
  }
  q.addEventListener("input", function () { shown = 25; draw(); });
  all(".btns button").forEach(function (b) {
    b.addEventListener("click", function () {
      btn = btn === b.dataset.b ? "" : b.dataset.b; shown = 25;
      all(".btns button").forEach(function (x) { x.setAttribute("aria-pressed", x.dataset.b === btn ? "true" : "false"); });
      draw();
    });
  });
  if (location.hash === "#q") q.focus();
  draw();
})();
