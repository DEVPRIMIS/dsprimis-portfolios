(function () {
  var root = document.documentElement;
  var reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  var fine = matchMedia("(hover: hover) and (pointer: fine)").matches;
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };

  var fmt = new Intl.DateTimeFormat(root.lang === "fr" ? "fr-FR" : "en-US", { hour: "2-digit", minute: "2-digit", timeZone: "America/Port-au-Prince" });
  function tick() { var s = fmt.format(new Date()); $$("[data-time]").forEach(function (n) { n.textContent = s; }); }
  tick();
  setInterval(tick, 10000);
  var yr = $("[data-year]");
  if (yr) yr.textContent = String(new Date().getFullYear());

  $$("[data-lang]").forEach(function (a) {
    a.addEventListener("click", function () { try { localStorage.setItem("lang", a.dataset.lang); } catch (e) {} });
  });

  var themeBtn = $(".theme");
  function isDark() { return root.dataset.theme ? root.dataset.theme === "dark" : matchMedia("(prefers-color-scheme: dark)").matches; }
  if (themeBtn) themeBtn.addEventListener("click", function () {
    var next = isDark() ? "light" : "dark";
    function apply() { root.dataset.theme = next; try { localStorage.setItem("theme", next); } catch (e) {} }
    if (!document.startViewTransition || reduce) { apply(); return; }
    var r = themeBtn.getBoundingClientRect();
    var x = r.left + r.width / 2, y = r.top + r.height / 2;
    var end = Math.hypot(Math.max(x, innerWidth - x), Math.max(y, innerHeight - y));
    document.startViewTransition(apply).ready.then(function () {
      root.animate({ clipPath: ["circle(0px at " + x + "px " + y + "px)", "circle(" + end + "px at " + x + "px " + y + "px)"] },
        { duration: 650, easing: "cubic-bezier(.22,1,.36,1)", pseudoElement: "::view-transition-new(root)" });
    });
  });

  var burger = $(".burger"), mnav = $("#mnav");
  function setMenu(open) {
    if (!burger || !mnav) return;
    burger.setAttribute("aria-expanded", String(open));
    burger.setAttribute("aria-label", open ? burger.dataset.close : burger.dataset.open);
    if (open) { mnav.hidden = false; requestAnimationFrame(function () { requestAnimationFrame(function () { mnav.classList.add("open"); }); }); }
    else { mnav.classList.remove("open"); setTimeout(function () { if (!mnav.classList.contains("open")) mnav.hidden = true; }, 700); }
    document.body.style.overflow = open ? "hidden" : "";
  }
  if (burger) burger.addEventListener("click", function () { setMenu(burger.getAttribute("aria-expanded") !== "true"); });
  if (mnav) $$("a", mnav).forEach(function (a) { a.addEventListener("click", function () { setMenu(false); }); });
  document.addEventListener("keydown", function (ev) { if (ev.key === "Escape") setMenu(false); });

  var top = $(".top"), bar = $(".progress i"), lastY = scrollY;
  function onScroll() {
    var y = scrollY, max = document.documentElement.scrollHeight - innerHeight;
    if (top) {
      top.classList.toggle("scrolled", y > 8);
      var menuOpen = burger && burger.getAttribute("aria-expanded") === "true";
      top.classList.toggle("hide", !menuOpen && y > 160 && y > lastY + 2);
      if (y < lastY - 2) top.classList.remove("hide");
    }
    if (bar) bar.style.setProperty("--p", max > 0 ? (y / max).toFixed(4) : 0);
    lastY = y;
  }

  var navLinks = $$(".nav a[data-nav]"), pill = $(".nav-pill");
  function movePill(a) {
    if (!pill) return;
    if (!a) { pill.style.opacity = 0; return; }
    pill.style.opacity = 1;
    pill.style.width = a.offsetWidth + "px";
    pill.style.transform = "translateX(" + a.offsetLeft + "px)";
  }
  if ("IntersectionObserver" in window && navLinks.length) {
    var current = null;
    var secObs = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) {
          current = en.target.id;
          navLinks.forEach(function (a) { a.classList.toggle("on", a.dataset.nav === current); });
          movePill(navLinks.filter(function (a) { return a.dataset.nav === current; })[0]);
        }
      });
    }, { rootMargin: "-45% 0px -50% 0px" });
    navLinks.forEach(function (a) { var s = document.getElementById(a.dataset.nav); if (s) secObs.observe(s); });
    var heroEl = $(".hero");
    if (heroEl) new IntersectionObserver(function (en) {
      if (en[0].isIntersecting) { navLinks.forEach(function (a) { a.classList.remove("on"); }); movePill(null); }
    }, { rootMargin: "-45% 0px -50% 0px" }).observe(heroEl);
  }

  function countUp(el) {
    var to = +el.dataset.count, from = +(el.dataset.from || 0), t0 = null, dur = 1400;
    if (reduce || from === to) { el.textContent = to; return; }
    function step(t) {
      if (!t0) t0 = t;
      var k = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - k, 4);
      el.textContent = Math.round(from + (to - from) * e);
      if (k < 1) requestAnimationFrame(step);
    }
    el.textContent = from;
    requestAnimationFrame(step);
  }

  if ("IntersectionObserver" in window) {
    var revObs = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        en.target.classList.add("in");
        $$("[data-count]", en.target).forEach(countUp);
        revObs.unobserve(en.target);
      });
    }, { rootMargin: "0px 0px -10% 0px", threshold: .08 });
    $$("[data-reveal]").forEach(function (n) { revObs.observe(n); });
  } else {
    $$("[data-reveal]").forEach(function (n) { n.classList.add("in"); });
  }

  var wordBlocks = $$("[data-words]").map(function (b) { return { el: b, words: $$(".w", b) }; });
  function paintWords() {
    wordBlocks.forEach(function (b) {
      var r = b.el.getBoundingClientRect();
      var start = innerHeight * .9, end = innerHeight * .35;
      var p = Math.min(1, Math.max(0, (start - r.top) / (start - end + r.height * .6)));
      var n = b.words.length;
      b.words.forEach(function (w, i) {
        var local = Math.min(1, Math.max(0, p * n - i));
        w.style.setProperty("--o", (.18 + .82 * local).toFixed(3));
      });
    });
  }

  var tl = $("[data-timeline]"), steps = $$("[data-step]");
  function paintTimeline() {
    if (!tl) return;
    var r = tl.getBoundingClientRect(), mark = innerHeight * .6;
    var p = Math.min(1, Math.max(0, (mark - r.top) / r.height));
    tl.style.setProperty("--tl", p.toFixed(4));
    steps.forEach(function (s) { s.classList.toggle("on", s.getBoundingClientRect().top + 10 < mark); });
  }

  var shots = $("[data-parallax]"), phone = $("[data-speed]");
  function paintParallax() {
    if (!shots || !phone) return;
    var r = shots.getBoundingClientRect();
    var p = (r.top + r.height / 2 - innerHeight / 2) / innerHeight;
    phone.style.setProperty("--py", (p * 90).toFixed(1) + "px");
  }

  var ticking = false;
  function frame() {
    ticking = false;
    onScroll();
    if (!reduce) { paintWords(); paintParallax(); }
    paintTimeline();
  }
  function req() { if (!ticking) { ticking = true; requestAnimationFrame(frame); } }
  addEventListener("scroll", req, { passive: true });
  addEventListener("resize", req);
  if (reduce) wordBlocks.forEach(function (b) { b.words.forEach(function (w) { w.style.setProperty("--o", 1); }); });

  $$(".acc").forEach(function (li) {
    var b = $("button", li);
    b.addEventListener("click", function () {
      var open = !li.classList.contains("open");
      li.classList.toggle("open", open);
      b.setAttribute("aria-expanded", String(open));
    });
  });

  $$("[data-copy]").forEach(function (btn) {
    var label = $("span", btn), base = label.textContent;
    btn.addEventListener("click", function () {
      var done = function () {
        btn.classList.add("done"); label.textContent = btn.dataset.done;
        setTimeout(function () { btn.classList.remove("done"); label.textContent = base; }, 1800);
      };
      if (navigator.clipboard) navigator.clipboard.writeText(btn.dataset.copy).then(done, function () {});
    });
  });

  var rot = $("[data-rot]");
  function startRotator() {
    if (!rot) return;
    var words = $$(".rot-w", rot), barEl = $(".rot-bar", rot), i = 0, hold = 2800;
    rot.style.setProperty("--rt", hold + "ms");
    function size(w) { rot.style.width = w.offsetWidth + "px"; }
    words[0].classList.add("on");
    size(words[0]);
    if (reduce || words.length < 2) return;
    function run() { barEl.classList.remove("run"); void barEl.offsetWidth; barEl.classList.add("run"); }
    run();
    setInterval(function () {
      var cur = words[i]; i = (i + 1) % words.length; var nx = words[i];
      cur.classList.remove("on"); cur.classList.add("out");
      nx.classList.remove("out");
      nx.classList.add("on");
      size(nx);
      setTimeout(function () { cur.classList.remove("out"); }, 700);
      run();
    }, hold);
    addEventListener("resize", function () { size(words[i]); });
  }

  var typed = $("[data-type]");
  function startTyping() {
    if (!typed) return;
    var ghost = $(".ghost", typed.parentNode), caret = $(".caret", typed.parentNode), pre = typed.parentNode;
    if (reduce) { typed.innerHTML = ghost.innerHTML; placeCaret(); return; }
    var chunks = [];
    Array.prototype.forEach.call(ghost.childNodes, function (n) {
      chunks.push({ cls: n.nodeType === 1 ? n.className : "", text: n.textContent });
    });
    var ci = 0, pos = 0, span = null;
    function placeCaret() {
      var range = document.createRange();
      var last = typed.lastChild;
      while (last && last.lastChild) last = last.lastChild;
      if (!last) return;
      range.setStart(last, last.textContent.length);
      range.collapse(true);
      var rr = range.getBoundingClientRect(), pr = pre.getBoundingClientRect();
      if (!rr.height && !rr.width) return;
      caret.style.setProperty("--cx", (rr.left - pr.left + 2) + "px");
      caret.style.setProperty("--cy", (rr.top - pr.top + 2) + "px");
    }
    function step() {
      if (ci >= chunks.length) { placeCaret(); return; }
      var c = chunks[ci];
      if (pos === 0) {
        span = c.cls ? document.createElement("span") : document.createTextNode("");
        if (c.cls) span.className = c.cls;
        typed.appendChild(span);
      }
      var take = c.text.charAt(pos) === "\n" ? 1 : (Math.random() < .3 ? 2 : 1);
      var add = c.text.substr(pos, take);
      if (span.nodeType === 3) span.textContent += add; else span.textContent += add;
      pos += take;
      if (pos >= c.text.length) { ci++; pos = 0; }
      placeCaret();
      var delay = add.indexOf("\n") >= 0 ? 90 : 10 + Math.random() * 22;
      setTimeout(step, delay);
    }
    setTimeout(step, 350);
  }

  var tilt = $("[data-tilt]");
  if (tilt && fine && !reduce) {
    tilt.addEventListener("pointermove", function (ev) {
      var r = tilt.getBoundingClientRect();
      var x = (ev.clientX - r.left) / r.width - .5, y = (ev.clientY - r.top) / r.height - .5;
      tilt.style.setProperty("--ry", (x * 8).toFixed(2) + "deg");
      tilt.style.setProperty("--rx", (-y * 8).toFixed(2) + "deg");
    });
    tilt.addEventListener("pointerleave", function () { tilt.style.setProperty("--ry", "0deg"); tilt.style.setProperty("--rx", "0deg"); });
  }

  var bg = $(".hero-bg"), heroSec = $(".hero");
  if (bg && heroSec && fine && !reduce) {
    heroSec.addEventListener("pointermove", function (ev) {
      var r = heroSec.getBoundingClientRect();
      bg.style.setProperty("--mx", (ev.clientX - r.left) + "px");
      bg.style.setProperty("--my", (ev.clientY - r.top) + "px");
    });
  }

  if (fine && !reduce) $$("[data-magnet]").forEach(function (b) {
    var inner = $("span", b);
    b.addEventListener("pointermove", function (ev) {
      var r = b.getBoundingClientRect();
      var x = ev.clientX - r.left - r.width / 2, y = ev.clientY - r.top - r.height / 2;
      b.style.transform = "translate(" + (x * .18).toFixed(1) + "px," + (y * .3).toFixed(1) + "px)";
      if (inner) inner.style.transform = "translate(" + (x * .08).toFixed(1) + "px," + (y * .12).toFixed(1) + "px)";
    });
    b.addEventListener("pointerleave", function () { b.style.transform = ""; if (inner) inner.style.transform = ""; });
  });

  function begin() {
    root.classList.add("ready");
    startRotator();
    startTyping();
    frame();
  }

  var seen = false;
  try { seen = sessionStorage.getItem("intro") === "1"; sessionStorage.setItem("intro", "1"); } catch (e) { seen = true; }
  if (seen || reduce || location.hash) { begin(); return; }
  var scr = document.createElement("div");
  scr.className = "intro-screen";
  scr.setAttribute("aria-hidden", "true");
  scr.innerHTML = "<div><b>DP</b><i></i><span>0</span></div>";
  document.body.appendChild(scr);
  var num = $("span", scr), t0 = performance.now();
  (function count(t) {
    var k = Math.min(1, (t - t0) / 900);
    num.textContent = Math.round(100 * (1 - Math.pow(1 - k, 3)));
    if (k < 1) requestAnimationFrame(count);
  })(t0);
  setTimeout(function () {
    scr.classList.add("go");
    setTimeout(begin, 250);
    setTimeout(function () { scr.remove(); }, 1100);
  }, 1050);
})();
