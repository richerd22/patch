(function () {
  "use strict";
  var $ = function (id) { return document.getElementById(id); };
  var all = function (sel, root) { return [].slice.call((root || document).querySelectorAll(sel)); };
  var norm = function (s) { return (s || "").normalize("NFKD").replace(/[\u0300-\u036f]/g, "").toLowerCase().replace(/\u2019/g, "'").replace(/wi[- ]fi/g, "wifi"); };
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

  /* the last few rows this device opened, shown on the front page. Kept on the device only */
  function seen(tr) {
    var s = tr && tr.querySelector(".sym"), l = [];
    if (!s) return;
    try { l = JSON.parse(store("patch-seen")) || []; } catch (e) {}
    var u = location.pathname + "#" + tr.id;
    l = l.filter(function (x) { return x.u !== u; }); l.unshift({ u: u, t: s.textContent });
    store("patch-seen", JSON.stringify(l.slice(0, 5)));
  }
  function seenHash() { var r = location.hash.length > 1 && $(location.hash.slice(1)); if (r && r.tagName === "TR") seen(r); }
  seenHash(); window.addEventListener("hashchange", seenHash);
  all("tr.deep details").forEach(function (d) { d.addEventListener("toggle", function () { if (d.open) seen(d.closest("tr").previousElementSibling); }); });

  /* send a fix to somebody as plain text */
  all("table.rows").forEach(function (t) {
    var h = [].map.call(t.tHead.rows[0].cells, function (c) { return c.textContent; });
    if (h[0] !== "Symptom") return;
    [].forEach.call(t.tBodies[0].rows, function (tr) {
      var rl = tr.querySelector(".rl"); if (!rl) return;
      var b = document.createElement("button"); b.type = "button"; b.className = "tx"; b.textContent = "send this fix";
      b.addEventListener("click", function () {
        var c = function (i) { return tr.children[i].textContent.trim(); };
        var m = tr.querySelector(".sym").textContent + "\nFirst: " + c(2) + (c(3) && c(3) !== "-" ? "\nThen: " + c(3) : "") + "\n" + rl.href;
        if (navigator.share) navigator.share({ text: m }).catch(function () {});
        else if (navigator.clipboard) navigator.clipboard.writeText(m).then(function () { b.textContent = "copied"; setTimeout(function () { b.textContent = "send this fix"; }, 1600); }, function () {});
      });
      rl.parentNode.insertBefore(b, rl.nextSibling);
    });
  });

  /* checklists: ticks stay on this device until cleared */
  ["doors", "freeze", "kit", "step-up"].forEach(function (id) {
    var sec = $(id); if (!sec) return;
    var key = "patch-tick-" + id, on = {}, trs = all("tbody tr:not(.deep)", sec), cl = document.createElement("p");
    try { on = JSON.parse(store(key)) || {}; } catch (e) {}
    cl.className = "ticks";
    cl.innerHTML = '<span></span> <button type="button">Clear ticks</button> <button type="button">Print</button>';
    function count() { cl.firstChild.textContent = trs.filter(function (r) { return on[r.id]; }).length + " of " + trs.length + " done"; }
    trs.forEach(function (r) {
      var s = r.querySelector(".sym"), l = document.createElement("label"), c = document.createElement("input");
      c.type = "checkbox"; c.checked = !!on[r.id]; r.classList.toggle("done", c.checked);
      c.addEventListener("change", function () { if (c.checked) on[r.id] = 1; else delete on[r.id]; r.classList.toggle("done", c.checked); store(key, JSON.stringify(on)); count(); });
      s.parentNode.insertBefore(l, s); l.appendChild(c); l.appendChild(s); l.className = "tick";
    });
    var bs = cl.querySelectorAll("button");
    bs[0].addEventListener("click", function () { on = {}; store(key, "{}"); trs.forEach(function (r) { r.classList.remove("done"); r.querySelector("input").checked = false; }); count(); });
    bs[1].addEventListener("click", function () { window.print(); });
    count(); sec.insertBefore(cl, sec.children[1]);
  });

  /* keep a copy of the whole guide, for rooms with no signal */
  function off() { var o = $("off"); if (o) o.hidden = false; }
  if ("serviceWorker" in navigator) window.addEventListener("load", function () {
    navigator.serviceWorker.addEventListener("message", function (e) { if (e.data === "saved") { store("patch-off", "1"); off(); } });
    navigator.serviceWorker.register("/sw.js").then(function () { return navigator.serviceWorker.ready; }).then(function (r) {
      if (navigator.connection && navigator.connection.saveData) return;
      setTimeout(function () { r.active.postMessage("fill"); }, 1500);
    }).catch(function () {});
  });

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

  /* long pages get a box that hides every row without the words typed */
  (function () {
    var art = document.querySelector("article"), secs = all("article .mod"), trs = all("article table.rows tbody tr:not(.deep)"), lis = all("article h3 + ul li");
    var list = trs.length > 24 ? trs : lis.length > 24 ? lis : null;
    if (!art || !list || $("q")) return;
    var d = document.createElement("div"); d.className = "flt";
    d.innerHTML = '<label class="sr" for="flt">Filter this page</label><input id="flt" type="search" placeholder="filter this page" autocomplete="off" enterkeyhint="search"><p class="cnt" aria-live="polite"></p>';
    var jp = document.querySelector(".jump") || art; jp.parentNode.insertBefore(d, jp);
    var box = d.querySelector("input"), out = d.querySelector("p"), text = list.map(function (x) {
      var n = x.nextElementSibling, h = x.closest("ul"); h = h && h.previousElementSibling;
      return norm(x.textContent + (n && n.className === "deep" ? " " + n.textContent : "") + (h ? " " + h.textContent : ""));
    });
    function run() {
      var w = norm(box.value).split(/\s+/).filter(Boolean), n = 0;
      art.classList.toggle("filtering", !!w.length);
      list.forEach(function (x, i) {
        var ok = w.every(function (y) { return text[i].indexOf(y) > -1; }), dp = x.nextElementSibling;
        x.hidden = !ok; if (dp && dp.className === "deep") dp.hidden = !ok; if (ok) n++;
      });
      secs.forEach(function (m) { m.hidden = !!w.length && !m.querySelector("table.rows tbody tr:not(.deep):not([hidden])"); });
      if (list === lis) all("article h3 + ul").forEach(function (u) { u.hidden = u.previousElementSibling.hidden = !u.querySelector("li:not([hidden])"); });
      out.textContent = !w.length ? "" : n ? n + (n === 1 ? " row" : " rows") : "Nothing on this page. ";
      if (w.length && !n) out.insertAdjacentHTML("beforeend", '<a href="/#q">Search the whole guide</a>');
    }
    out.addEventListener("click", function () { try { sessionStorage.setItem("patch-q", box.value.trim()); } catch (e) {} });
    box.addEventListener("input", run);
    window.addEventListener("hashchange", function () { var r = $(location.hash.slice(1)); if (r && (r.hidden || (r.closest("[hidden]")))) { box.value = ""; run(); r.scrollIntoView(); } });
  })();

  /* the finder */
  var q = $("q"), rd = $("rows-data");
  if (!q || !rd) return;
  var data = null, rows = [], ch = JSON.parse(rd.textContent), btn = "", shown = 25, failed = false;
  var STOP = " a an and the is are it its in on of to my i no not wont won't will does doesnt doesn't do for with from at any there has didnt didn't isnt isn't cant can't dont don't up too get gets went working work works worked broken broke problem issue issues help please fix ";
  var SAME = { cdj: "deck", cdjs: "deck", xdj: "deck", decks: "deck", player: "deck", dj: "", mic: "mic", microphone: "mic", mics: "mic", phones: "headphone", headphones: "headphone", cans: "headphone", stick: "usb", thumb: "usb", drive: "usb",
    lights: "light", lighting: "light", speakers: "speaker", monitors: "monitor", projector: "projector", smoke: "haze", fogger: "fog", ethernet: "ethernet", lan: "ethernet", computer: "laptop", macbook: "mac", tv: "screen", led: "led", buzzing: "buzz", humming: "hum", flickering: "flicker", strobing: "flicker", silent: "sound", silence: "sound", sound: "silent", audio: "sound", laser: "laser", lasers: "laser", hazer: "haze", mixer: "mixer", dead: "dead", crackling: "crackl", crackle: "crackl",
    beamer: "projector", static: "crackl", popping: "crackl", frozen: "froze", freezing: "froze", freeze: "froze", squeal: "howl", feedback: "howl", screech: "howl", movers: "moving", cord: "cable", lead: "cable", wire: "cable", pc: "laptop", iphone: "phone", android: "phone", thumbdrive: "usb", flashdrive: "usb", karaoke: "backing", breakers: "breaker", fuse: "breaker", wall: "led",
    beatgrid: "grid", grid: "beatgrid", grids: "grid", sub: "bass", subs: "sub", subwoofer: "sub", woofer: "sub", eject: "remove", bluescreen: "restart", dongle: "adapter", karaoke: "words", police: "officer", neighbors: "neighbor", neighbours: "neighbor", vocalist: "sing", mc: "mic", overheating: "hot", overheat: "hot", smell: "smoke", upside: "flip", wallpaper: "desktop picture", background: "desktop", crashed: "crash", stagebox: "stage box", flooding: "water", flood: "water", leak: "water", froze: "frozen", hang: "frozen", beachball: "frozen", beach: "frozen", spinning: "frozen", hung: "frozen", iem: "in-ear", ears: "in-ear", inears: "in-ear", spilled: "drink", spill: "drink", beer: "drink", fainted: "faint", collapsed: "faint", passed: "faint", noshow: "arrived", powerpoint: "powerpoint", ppt: "powerpoint", keynote: "keynote", singer: "sing", movinghead: "moving", spark: "spark", sparkular: "spark", generator: "generator", genny: "generator", stolen: "lost", evacuate: "evacuat", police: "officer", neighbor: "neighbour", neighbour: "neighbor", quieter: "noise" };
  /* a word counts for more when few rows have it, and when it starts a word */
  /* whole word or plain ending 1, start of a longer word 0.6, inside a word 0.15 */
  function at(hay, w) {
    var i = hay.indexOf(w), b = 0;
    while (i > -1) {
      if (i && /[a-z0-9]/.test(hay[i - 1])) b = Math.max(b, 0.15);
      else if (/^(s|es|ed|d|ing|er|ers|ning|ping|ting)?($|[^a-z0-9])/.test(hay.slice(i + w.length, i + w.length + 5))) return 1;
      else b = 0.6;
      i = hay.indexOf(w, i + 1);
    }
    return b;
  }
  var rcache = {}, ncache = {};
  function rare(w) { if (rcache[w]) return rcache[w]; var n = 0; rows.forEach(function (r) { if (at(r.S, w) >= 0.6) n++; }); return (rcache[w] = 1 + Math.log(rows.length / (n + 1)) / 4); }
  /* a word no row has is read as the closest one that some row does */
  var vocab = {}, fixed = "", typed = "", unknown = [];
  var words1 = [];
  /* TR-8S is also tr8s, Xone:96 is also xone96: names typed without the hyphen still land */
  function solid(s) { return s + " " + (s.match(/[a-z0-9]+(?:[-:][a-z0-9]+)+/g) || []).filter(function (w) { return w.length < 16; }).map(function (w) { return w.replace(/[-:]/g, ""); }).join(" "); }
  function ready(d) {
    data = d; rows = d.r;
    rows.forEach(function (r) { r.N = norm(r.s); r.S = solid(r.N); r.A = solid(norm([r.w, r.f, r.n, r.d || "", r.m || ""].join(" "))) + " " + r.i.replace(/-/g, " "); r.Z = norm((r.z || []).map(function (n) { return data.z[n] || ""; }).join(" ")); r.T = norm((ch[r.c] || {}).t + " " + r.c); });
    rows.forEach(function (r) { (r.S + " " + r.A + " " + r.T + " " + r.Z).split(/[^a-z0-9]+/).forEach(function (w) { if (w.length > 3) vocab[w] = (vocab[w] || 0) + 1; }); });
    words1 = Object.keys(vocab); draw();
  }
  function dist(a, b, m) {
    if (Math.abs(a.length - b.length) > m) return 9;
    var p = [], c, i, j, pp = [];
    for (j = 0; j <= b.length; j++) p[j] = j;
    for (i = 1; i <= a.length; i++) {
      c = [i];
      for (j = 1; j <= b.length; j++) {
        c[j] = Math.min(p[j] + 1, c[j - 1] + 1, p[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
        if (i > 1 && j > 1 && a[i - 1] === b[j - 2] && a[i - 2] === b[j - 1]) c[j] = Math.min(c[j], pp[j - 2] + 1);
      }
      pp = p; p = c;
    }
    return p[b.length];
  }
  function near(w) { return ncache[w] || (ncache[w] = near1(w)); }
  function near1(w) {
    if (w.length < 4 || SAME[w] !== undefined || /\d/.test(w) || words1.some(function (v) { return v.indexOf(w) > -1; })) return w;
    var m = w.length > 7 ? 2 : 1, best = w, bd = m + 1;
    words1.forEach(function (v) { var d = dist(w, v, m); if (d < bd || (d === bd && d <= m && vocab[v] > (vocab[best] || 0))) { bd = d; best = v; } });
    return bd <= m ? best : w;
  }
  /* set phrases go straight to their row, whatever the word count says */
  var PIN = [
    [/^(no (sound|music|audio)|(sound|music)( is)?( not| isn.?t| stopped)? ?work\w*|its? silent)$/, "master-down ns-everything channel-input wrong-output power-loose"],
    [/^(the )?(mic|microphone)( is)?( not|n.?t| wont| won.?t| doesn.?t| isn.?t| stopped)? ?(work\w*|dead|silent|broken|on)?$|^no mic( sound)?$/, "mi-mic-button mi-dead-wired mi-cable"],
    [/^(usb|stick|usb stick)( is)? ?(not|wont|won.?t|doesn.?t|isn.?t)? ?(read\w*|work\w*|show\w*|load\w*|recogni\w*)$/, "us-nothing us-hub us-exfat us-ntfs"],
    [/^(black screen|(screen|projector|tv|led wall)( is| went)? (black|blank|dead|not working)|no (picture|signal|video|image))$/, "bs-input bs-mute bs-pconly bs-mac"],
    [/^(no lights|lights?( are)?( not| won.?t| don.?t)? ?(work\w*|dead|respond\w*|come on|turn on))$/, "ln-gm ln-cable1 ln-blind"],
    [/^headphones?( is)?( not|n.?t| wont| won.?t| doesn.?t| isn.?t| stopped)? ?(work\w*|dead|silent|broken|on)?$/, "hp-cue-off hp-mix-cue hp-level hp-ab"],
    [/^(hum|humming|buzz|buzzing)$/, "hb-mic-on hb-find hb-charger hb-loop"],
    [/^(decks?|cdjs?) (not|wont|won.?t|arent|aren.?t) link\w*$|^link not working$/, "ln-cable ln-hub-off ln-number"],
    [/medical|ambulance|unconscious|passed out|collapsed|^emergency$/, "on-faint pp-nowake on-seizure pp-od"],
    [/overdos|\bdrugs?\b|bad trip|\bod\b|took (something|a pill|pills)/, "pp-od pp-panic"],
    [/spiked|drink spik/, "pp-spiked"],
    [/chok(e|ing)/, "pp-choke"],
    [/bleeding/, "pp-bleed pp-inwound"],
    [/crush|crowd surge/, "pp-crushme pp-crushsign on-lean"],
    [/electrocut|got a shock|got shocked/, "on-shock on-shock-ok"],
    [/^fire$|on fire|flames?$|burning|smoke from|smells? (hot|of plastic)/, "pp-smoke pp-hotplug"],
    [/\bfight/, "pp-fight"],
    [/weapon|\bgun\b|\bknife\b/, "pp-weapon"],
    [/lost (child|kid)|missing (child|kid)/, "pp-child pp-childgone"],
    [/harass|grop/, "pp-grope pp-angela"],
    [/\bdrunk/, "pp-drunk pp-drunk-ill"],
    [/(power|electric\w*) (is |went |has gone )?(out|off|cut|gone)|power ?cut|power outage|lost power$|no power anywhere/, "pp-out"],
    [/dj.*(won.?t|not|never|doesn.?t|refuses).*(get off|stop|leave|finish|end)|kick.*dj off/, "pp-wontstop"],
    [/dj.*(late|delayed)\b/, "pp-late on-noshow"],
    [/neighbou?r|noise complaint/, "on-quieter ms-nextdoor"],
    [/noise limiter|limiter.*(power|cut|trip)/, "es-limiter es-limiter-again es-limiter-wait"],
    [/stolen|robbed|nicked/, "pp-stolen on-mac-gone on-win-gone"],
    [/beach ?ball|spinning (wheel|ball|cursor)|laptop.*(froze|frozen|hung)/, "cr-mac-hang cr-mac-dead"],
    [/external (drive|disk|ssd).*(show|see|appear|missing|found)/, "nd-lt-drvgone"],
    [/(turn|switch|power) ?(it )?(on|off|up|down)? ?order|order.*(turn|switch|power)/, "ms-thump"],
    [/(cdj|xdj|deck|player).*(froze|frozen|freez|stuck|hung|locked up)/, "dk-weird dk-loop dk-static"],
    [/^wind$|windy|\bwind (is|blow|outside)/, "pp-wind"],
    [/(light\w*|lx) desk.*(crash|dead|boot|froze|lost)|show ?file/, "ov-ma3-back ov-avo-dead"],
    [/(generator|exhaust).*(fume|smell|sick|dizzy|indoor|inside|headache)|carbon monoxide/, "odv-ge-co odv-ge-sick"],
    [/boat/, "odv-bo-power odv-bo-skip odv-bo-dim odv-bo-start odv-bo-smoke"],
    [/comed(y|ian)|stand.?up|\bcomic\b/, "kar-co-mic kar-co-howl kar-co-boom kar-co-bar"],
    [/\bdrag\b/, "kar-dr-cue kar-dr-nofile kar-dr-quick kar-dr-fly"],
    [/football|soccer|big (game|match)|sports? (on|night|bar)|world cup/, "kar-tv-rights kar-tv-late kar-tv-crowd"],
    [/playstation|\bps5\b/, "kar-gm-ps5 kar-gm-ps5snd kar-gm-lag"],
    [/xbox/, "kar-gm-xbox kar-gm-lag"],
    [/(lost|losing|hoarse).*voice|voice.*(gone|lost|hoarse)/, "aft-bo-voice"],
    [/\btent\b.*(wind|storm)|gazebo/, "odv-we-gazebo odv-we-wind"],
    [/(phone|ipad|tablet).*(into|to|in|through).*(mixer|desk|pa|speaker)s?$/, "set-phone set-phonedesk on-ph-iphonec on-ph-bt2"],
    [/(play|music|song|spotify).*from (a |my |the |his |her |their )?(i?phone|ipad|tablet)/, "set-phone set-phonedesk on-ph-bt2"],
    [/forgot|left .*(at )?home/, "ffb-charger ffb-psu ffb-stick ffb-hp"],
    [/(tracking|stylus) (force|weight|pressure)|tone ?arm|counter ?weight|anti.?skat|balance.*arm/, "ffb-a1 ffb-a2 ffb-a3 ffb-a4 ffb-a5"],
    [/mic.*(smell|stink|dirty|lipstick)|clean.*mic/, "ffb-smell"],
    [/slip ?mat/, "ffb-a6"],
    [/chew|frayed|cable.*(cut|damaged|bare)/, "ffb-chew"],
    [/(crossfader|fader).*(revers|backward|wrong way)/, "sw2-xf-rev mdl-s9-rev mdl-nm-rev"],
    [/(effect|echo|filter|reverb|fx).*(stuck|won.?t (stop|go)|left on|stays? on)/, "ho-fx mx-beatfx"],
    [/^eq killed|(bass|mids?|highs?|treble) (gone|killed)/, "eq-killed ct2-eqstems"],
    [/^(the )?fire alarm( is)?( going( off)?| sounding| went off| ringing)?$/, "dbb-fr-look hz-alarm"],
    [/seizure|epilep|having a fit|convuls/, "on-seizure on-strobe-ill acc-lt-caught"],
    [/strobe.*(complain|ill|sick|safe)/, "on-strobe-ill acc-lt-rate"],
    [/over capacity|^capacity$|too many (people|guests)|too full|overcrowd|room is full|one in one out/, "pp-full dbb-dr-count"],
    [/condens|cold (van|car)|from the cold/, "on-cold-in"],
    [/council|noise officer/, "on-quieter"],
    [/sweat.*(mixer|deck|laptop|gear|controller)/, "on-spill-mixer on-spill-laptop"],
    [/unconscious|passed out|collapsed|wont wake|won.?t wake|not waking/, "em-cpr pp-nowake on-faint"],
    [/not breathing|stopped breathing|no pulse|cardiac|\bcpr\b|gasping/, "em-cpr em-aed"],
    [/defib|\baed\b/, "em-aed em-cpr"],
    [/heart attack|chest pain|pain in (the |my )?chest/, "em-heart em-cpr"],
    [/(a|having a|had a) stroke|^stroke$|face droop|slurr/, "em-stroke"],
    [/heat ?stroke|overheated person|heat exhaustion/, "em-heatstroke on-heat"],
    [/diabet|low (blood )?sugar|\bhypo\b/, "em-hypo"],
    [/nose ?bleed|bloody nose/, "em-nose"],
    [/twisted (my |an |his |her )?ankle|sprain/, "em-ankle"],
    [/broken (arm|wrist|bone)/, "em-break"],
    [/gain stag/, "ho-gain sw-channel-red pa-gain-hunt hb-hiss md-dist"],
    [/spill|spilled|spilt/, "on-spill-mixer on-spill-laptop"],
    [/cancell?ed (gig|show|night|booking)|(gig|show|night|booking)( was| got)? cancell?ed/, "aft-mo-cancel aft-mo-dep"],
    [/not? paid|didn.?t get paid|unpaid|owes? me/, "aft-mo-late aft-mo-word"],
    [/(menu|screen|deck|cdj|language).*(japanese|chinese|german|french|spanish|wrong language)|^(language|japanese|wrong language)/, "nd-dk-lang"],
    [/(crash|froz\w*|quit)\w*.*resolume|resolume.*(crash|froz\w*|quit)/, "bs-wallpaper"],
    [/dj.*(didn.?t|did not|no).*(show|turn|come)/, "on-noshow"]
  ];
  function hits(t) {
    var pin = []; PIN.forEach(function (p) { if (p[0].test(norm(t))) pin = pin.concat(p[1].split(" ")); });
    t = norm(t).replace(/\b(didn'?t|not|never|hasn'?t) (show|turn|shown|turned|come|arrive)d?\b(?! (on|off))( up)?|\bno[- ]?show\b/g, "not turned up");
    var words = norm(t).split(/[^a-z0-9.\-]+/).filter(function (w) { return w && STOP.indexOf(" " + w + " ") < 0; });
    typed = words.join(" "); unknown = [];
    if (!words.length) return null;
    words = words.map(near); fixed = words.join(" ");
    var need = Math.max(1, Math.floor(words.length * 0.6)), out = [], wt = words.map(rare);
    /* words no row uses: say so, rather than pass off the nearest rows as an answer */
    if (!pin.length) unknown = words.filter(function (w) {
      if (w.length < 3 || SAME[w] !== undefined) return false;
      return !rows.some(function (r) { return at(r.S, w) >= 0.6 || at(r.A, w) >= 0.6 || at(r.T, w) >= 0.6 || at(r.Z, w) >= 0.6; });
    });
    var pairs = [], raw = norm(t).split(/[^a-z0-9.\-]+/).filter(Boolean);
    for (var i = 1; i < raw.length; i++) pairs.push(raw[i - 1] + " " + raw[i]);
    rows.forEach(function (r) {
      if (btn && ch[r.c].b.indexOf(btn) < 0) return;
      var sc = 0, n = 0;
      words.forEach(function (w, j) {
        var alt = SAME[w], s = Math.max(at(r.S, w), alt ? 0.9 * at(r.S, alt) : 0), a = Math.max(at(r.A, w), alt ? 0.9 * at(r.A, alt) : 0), c = Math.max(at(r.T, w), alt ? 0.9 * at(r.T, alt) : 0);
        var z = Math.max(at(r.Z, w), 0) >= 0.6 ? 1 : 0, model = /\d/.test(w) && /[a-z]/.test(w);
        if (s || a || c || z) { sc += (s ? 5 * s : a ? a * (model ? 4 : 1) : 0) * wt[j] * (model ? 1.5 : 1) + 2 * c + z * (model ? 4 / Math.max(1, r.z.length / 2) : 1); n++; }
      });
      var pn = pin.indexOf(r.i);
      if (n < need && pn < 0) return;
      if (pn > -1) sc += 500 - pn;
      pairs.forEach(function (x) { if (r.S.indexOf(x) > -1) sc += 3; else if (r.A.indexOf(x) > -1) sc += 8 * (words.length === 2) + 1; });
      out.push([sc + (n === words.length ? 4 : 0) + (norm(t) === r.N ? 20 : 0) - r.k * 2 + (/^cty-/.test(r.i) && (" " + norm(t) + " ").indexOf(" " + r.N + " ") > -1 ? 520 : 0), r]);
    });
    out.sort(function (a, b) { return b[0] - a[0]; });
    /* weak matches go once there is a strong one. Pinned rows do not count as the measure */
    var top = 0; out.forEach(function (x) { var v = x[0] > 400 ? x[0] - 500 : x[0]; if (v > top) top = v; });
    if (out.length > 12) out = out.filter(function (x, i) { return i < 12 || x[0] >= top * 0.45; });
    return out.map(function (x) { return x[1]; });
  }
  function recent(show) {
    var l = []; try { l = JSON.parse(store("patch-seen")) || []; } catch (e) {}
    $("recent").innerHTML = show && l.length ? '<p class="k">You looked at</p>' + l.map(function (x) { return '<a class="hit sm" href="' + esc(x.u) + '"><b>' + esc(x.t) + "</b></a>"; }).join("") : "";
  }
  function draw() {
    recent(!q.value.trim() && !btn);
    var t = q.value.trim(), list = t ? hits(t) : null;
    if (!list) list = btn ? rows.filter(function (r) { return ch[r.c].b.indexOf(btn) > -1; }).sort(function (a, b) { return a.k - b.k; }) : null;
    if (!data && (t || btn)) { $("cnt").textContent = failed ? "Search could not load. Every chapter is listed below." : "Loading the search"; $("res").innerHTML = ""; return; }
    if (!list) { $("res").innerHTML = ""; $("cnt").textContent = ""; return; }
    $("cnt").textContent = list.length ? list.length + (list.length === 1 ? " match" : " matches") : "Nothing matches. Try fewer words, or start at the master knob.";
    if (t && fixed !== typed && list.length) $("cnt").textContent += " for " + fixed;
    if (t && unknown.length && list.length) $("cnt").textContent = 'No row mentions "' + unknown.join('" or "') + '". The nearest ones:';
    $("res").innerHTML = list.slice(0, shown).map(function (r) {
      var b = r.k ? "<span>" + [r.w, r.f, r.n].map(function (v, i) { return v && r.h[i + 1] ? "<i>" + esc(r.h[i + 1]) + "</i>" + esc(v) + " " : ""; }).join("") + "</span>"
        : "<span><i>First</i>" + esc(r.f) + "</span>" + (r.n && r.n !== "-" ? "<span><i>Then</i>" + esc(r.n) + "</span>" : "");
      return '<a class="hit" href="/' + r.c + "/#" + r.i + '"><b>' + esc(r.s) + "</b>" + b + '<span class="in">' + esc(ch[r.c].t) + (r.m ? ". " + esc(r.m) : "") + "</span></a>";
    }).join("") + (list.length > shown ? '<button type="button" class="more" id="more">Show more</button>' : "") + (t ? '<p class="miss"><a href="mailto:' + q.dataset.mail + "?subject=" + encodeURIComponent("The Patch: missing - " + t) + "&body=" + encodeURIComponent("I looked for: " + t + "\nWhat was happening:\nThe gear, make and model:\nWhat fixed it, if anything:\n") + '">Not here? Tell us what broke.</a></p>' : "");
    var m = $("more"); if (m) m.addEventListener("click", function () { shown += 50; draw(); });
  }
  var wait;
  q.addEventListener("input", function () {
    shown = 25; draw(); clearTimeout(wait);
    wait = setTimeout(function () { var t = q.value.trim(); try { history.replaceState(null, "", t ? "/?q=" + encodeURIComponent(t) : "/"); } catch (e) {} }, 400);
  });
  q.addEventListener("keydown", function (e) { if (e.key === "Enter") q.blur(); });
  var asked = /[?&]q=([^&]*)/.exec(location.search);
  if (asked) try { q.value = decodeURIComponent(asked[1].replace(/\+/g, " ")); } catch (e) {}
  /* words carried over from a chapter's filter box, kept out of the address */
  try { var carried = sessionStorage.getItem("patch-q"); if (carried) { q.value = carried; sessionStorage.removeItem("patch-q"); } } catch (e) {}
  if (store("patch-off")) off();
  all(".btns button").forEach(function (b) {
    b.addEventListener("click", function () {
      btn = btn === b.dataset.b ? "" : b.dataset.b; shown = 25;
      all(".btns button").forEach(function (x) { x.setAttribute("aria-pressed", x.dataset.b === btn ? "true" : "false"); });
      draw();
    });
  });
  if (location.hash === "#q") q.focus();
  draw();
  (function get(left) {
    fetch(rd.dataset.src).then(function (r) { if (!r.ok) throw r.status; return r.json(); }).then(ready, function () { if (left) setTimeout(function () { get(left - 1); }, 3000); else { failed = true; draw(); } });
  })(3);
})();
