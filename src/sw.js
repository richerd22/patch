/* The Patch, offline. Written by build.py: V and ALL are filled in there.
   Pages come from the network when it answers within 2.5 seconds, else from the phone. */
var V = "__V__", CORE = __CORE__, ALL = __ALL__;
function put(c, u) { return fetch(u, { cache: "no-cache" }).then(function (r) { if (!r.ok) throw r.status; return c.put(u, r); }); }
function saved(u) { return caches.open(V).then(function (c) { return c.match(u, { ignoreSearch: true }); }).then(function (r) { return r || caches.match(u, { ignoreSearch: true }); }); }
self.addEventListener("install", function (e) { e.waitUntil(caches.open(V).then(function (c) { return Promise.all(CORE.map(function (u) { return put(c, u); })); }).then(function () { return self.skipWaiting(); })); });
self.addEventListener("activate", function (e) { e.waitUntil(self.clients.claim()); });
self.addEventListener("message", function (e) {
  if (e.data !== "fill") return;
  e.waitUntil(caches.open(V).then(function (c) {
    var left = ALL.slice(), bad = 0;
    function next() {
      var u = left.shift();
      if (!u) return;
      return c.match(u).then(function (r) { return r || put(c, u).catch(function () { bad++; }); }).then(next);
    }
    return Promise.all([next(), next(), next(), next()]).then(function () {
      if (bad) return;
      return caches.keys().then(function (ks) { return Promise.all(ks.filter(function (k) { return k.indexOf("patch-") === 0 && k !== V; }).map(function (k) { return caches.delete(k); })); })
        .then(function () { if (e.source) e.source.postMessage("saved"); });
    });
  }));
});
self.addEventListener("fetch", function (e) {
  var u = new URL(e.request.url);
  if (u.pathname === "/find.json") { e.respondWith(saved(u.pathname).then(function (r) { return r || fetch(e.request); })); return; }
  if (e.request.method !== "GET" || u.origin !== location.origin || /\.(json|txt|xml)$/.test(u.pathname)) return;
  if (/^\/fonts\/|\.(png|svg)$/.test(u.pathname)) { e.respondWith(saved(u.pathname).then(function (r) { return r || fetch(e.request); })); return; }
  e.respondWith(new Promise(function (ok) {
    var done = false;
    function give(r) { if (r && !done) { done = true; ok(r); } }
    var net = fetch(e.request).then(function (r) { if (r.ok) { var k = r.clone(); caches.open(V).then(function (c) { c.put(u.pathname, k); }); } give(r); }, function () { return saved(u.pathname).then(function (r) { return r || saved("/404.html"); }).then(function (r) { give(r || Response.error()); }); });
    setTimeout(function () { if (!done) saved(u.pathname).then(give); }, 2500);
    e.waitUntil(net);
  }));
});
