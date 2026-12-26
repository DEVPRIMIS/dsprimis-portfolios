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

  function isDark() { return root.dataset.theme ? root.dataset.theme === "dark" : matchMedia("(prefers-color-scheme: dark)").matches; }
  function toggleTheme(from) {
    var next = isDark() ? "light" : "dark";
    function apply() { root.dataset.theme = next; try { localStorage.setItem("theme", next); } catch (e) {} }
    if (!document.startViewTransition || reduce || !from) { apply(); return; }
    var r = from.getBoundingClientRect();
    var x = r.left + r.width / 2, y = r.top + r.height / 2;
    var end = Math.hypot(Math.max(x, innerWidth - x), Math.max(y, innerHeight - y));
    document.startViewTransition(apply).ready.then(function () {
      root.animate({ clipPath: ["circle(0px at " + x + "px " + y + "px)", "circle(" + end + "px at " + x + "px " + y + "px)"] },
        { duration: 650, easing: "cubic-bezier(.22,1,.36,1)", pseudoElement: "::view-transition-new(root)" });
    });
  }
  $$("[data-theme-toggle]").forEach(function (b) { b.addEventListener("click", function () { toggleTheme(b); }); });

  var burger = $(".burger"), mnav = $("#mnav"), scrim = $(".scrim");
  function setMenu(open) {
    if (!burger || !mnav) return;
    if ((burger.getAttribute("aria-expanded") === "true") === open) return;
    burger.setAttribute("aria-expanded", String(open));
    burger.setAttribute("aria-label", open ? burger.dataset.close : burger.dataset.open);
    if (open) {
      mnav.hidden = false; scrim.hidden = false;
      requestAnimationFrame(function () { requestAnimationFrame(function () { mnav.classList.add("open"); scrim.classList.add("on"); }); });
    } else {
      mnav.classList.remove("open"); scrim.classList.remove("on");
      setTimeout(function () { if (!mnav.classList.contains("open")) { mnav.hidden = true; scrim.hidden = true; } }, 450);
    }
  }
  if (burger) burger.addEventListener("click", function () { setMenu(burger.getAttribute("aria-expanded") !== "true"); });
  if (mnav) $$("a", mnav).forEach(function (a) { a.addEventListener("click", function () { setMenu(false); }); });
  if (scrim) scrim.addEventListener("click", function () { setMenu(false); });
  document.addEventListener("keydown", function (ev) { if (ev.key === "Escape") { setMenu(false); closeCmd(); } });
  addEventListener("resize", function () { if (innerWidth > 1000) setMenu(false); });

  var cmd = $(".cmd"), cmdIn = cmd && $("input", cmd), cmdList = cmd && $(".cmd-list", cmd), cmdEmpty = cmd && $(".cmd-empty", cmd);
  var items = [], sel = 0, shown = [];
  try { items = JSON.parse($("#cmd-data").textContent); } catch (e) {}
  function norm(t) { return t.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, ""); }
  function render() {
    var q = norm(cmdIn.value.trim());
    shown = items.filter(function (it) { return !q || norm(it.t + " " + it.k).indexOf(q) >= 0; });
    if (sel >= shown.length) sel = Math.max(0, shown.length - 1);
    cmdList.innerHTML = shown.map(function (it, k) {
      return '<li role="option" data-k="' + k + '" aria-selected="' + (k === sel) + '"><svg class="ic" width="18" height="18" aria-hidden="true"><use href="/assets/icons.svg#' + it.i + '"/></svg><span></span><small></small></li>';
    }).join("");
    $$("li", cmdList).forEach(function (li, k) { $("span", li).textContent = shown[k].t; $("small", li).textContent = shown[k].k; });
    cmdEmpty.hidden = shown.length > 0;
  }
  function run(it) {
    if (!it) return;
    closeCmd();
    if (it.a === "theme") { toggleTheme(null); return; }
    if (it.lang) { try { localStorage.setItem("lang", it.lang); } catch (e) {} }
    if (it.h.charAt(0) === "#") { var t = $(it.h); if (t) t.scrollIntoView({ behavior: reduce ? "auto" : "smooth" }); return; }
    if (/^https?:/.test(it.h)) window.open(it.h, "_blank", "noopener"); else location.href = it.h;
  }
  var lastFocus = null;
  function openCmd() {
    if (!cmd) return;
    setMenu(false);
    lastFocus = document.activeElement;
    cmd.hidden = false; cmdIn.value = ""; sel = 0; render();
    requestAnimationFrame(function () { cmd.classList.add("on"); cmdIn.focus(); });
  }
  function closeCmd() {
    if (!cmd || cmd.hidden) return;
    cmd.classList.remove("on");
    setTimeout(function () { cmd.hidden = true; }, 250);
    if (lastFocus && lastFocus.focus) lastFocus.focus();
  }
  if (cmd) {
    $$("[data-cmd]").forEach(function (b) { b.addEventListener("click", openCmd); });
    document.addEventListener("keydown", function (ev) {
      if ((ev.ctrlKey || ev.metaKey) && ev.key.toLowerCase() === "k") { ev.preventDefault(); cmd.hidden ? openCmd() : closeCmd(); }
    });
    cmdIn.addEventListener("input", function () { sel = 0; render(); });
    cmdIn.addEventListener("keydown", function (ev) {
      if (ev.key === "ArrowDown") { ev.preventDefault(); sel = Math.min(shown.length - 1, sel + 1); render(); }
      else if (ev.key === "ArrowUp") { ev.preventDefault(); sel = Math.max(0, sel - 1); render(); }
      else if (ev.key === "Enter") { ev.preventDefault(); run(shown[sel]); }
    });
    cmdList.addEventListener("click", function (ev) { var li = ev.target.closest("li"); if (li) run(shown[+li.dataset.k]); });
    cmdList.addEventListener("mousemove", function (ev) { var li = ev.target.closest("li"); if (li && +li.dataset.k !== sel) { sel = +li.dataset.k; render(); } });
    cmd.addEventListener("click", function (ev) { if (ev.target === cmd) closeCmd(); });
  }

  var dn = $("[data-dn]");
  function dayNight() {
    if (!dn) return;
    var h = +new Intl.DateTimeFormat("en-US", { hour: "numeric", hourCycle: "h23", timeZone: "America/Port-au-Prince" }).format(new Date());
    dn.textContent = h >= 7 && h < 22 ? dn.dataset.day : dn.dataset.night;
  }
  dayNight();
  setInterval(dayNight, 60000);

  $$(".svc").forEach(function (card) {
    card.addEventListener("pointermove", function (ev) {
      var r = card.getBoundingClientRect();
      card.style.setProperty("--sx", (ev.clientX - r.left) + "px");
      card.style.setProperty("--sy", (ev.clientY - r.top) + "px");
    });
  });

  var stepsEl = $("[data-steps]");
  if (stepsEl && "IntersectionObserver" in window) {
    var stepsObs = new IntersectionObserver(function (en) {
      if (!en[0].isIntersecting) return;
      stepsObs.disconnect();
      var list = $$(".step", stepsEl);
      list.forEach(function (st, k) {
        setTimeout(function () {
          st.classList.add("on");
          stepsEl.style.setProperty("--sp", Math.round((k / (list.length - 1)) * 100) + "%");
        }, reduce ? 0 : 350 + k * 380);
      });
    }, { threshold: .4 });
    stepsObs.observe(stepsEl);
  }

  var top = $(".top"), bar = $(".progress i"), lastY = scrollY;
  function onScroll() {
    var y = scrollY, max = document.documentElement.scrollHeight - innerHeight;
    if (top) {
      top.classList.toggle("scrolled", y > 8);
      var menuOpen = burger && burger.getAttribute("aria-expanded") === "true";
      if (menuOpen && Math.abs(y - lastY) > 4) setMenu(false);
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
    if (!reduce) paintParallax();
    paintTimeline();
  }
  function req() { if (!ticking) { ticking = true; requestAnimationFrame(frame); } }
  addEventListener("scroll", req, { passive: true });
  addEventListener("resize", req);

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

  var tilt = $("[data-tilt]");
  if (tilt && fine && !reduce) {
    tilt.addEventListener("pointermove", function (ev) {
      var r = tilt.getBoundingClientRect();
      var x = (ev.clientX - r.left) / r.width - .5, y = (ev.clientY - r.top) / r.height - .5;
      tilt.style.setProperty("--ry", (x * 10).toFixed(2) + "deg");
      tilt.style.setProperty("--rx", (-y * 10).toFixed(2) + "deg");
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
    frame();
  }

  var seen = false;
  try { seen = sessionStorage.getItem("intro") === "1"; sessionStorage.setItem("intro", "1"); } catch (e) { seen = true; }
  if (seen || reduce || location.hash) { begin(); return; }
  var scr = document.createElement("div");
  scr.className = "intro-screen";
  scr.setAttribute("aria-hidden", "true");
  scr.innerHTML = "<div><img src=\"/assets/logo-mark.webp\" width=\"120\" height=\"120\" alt=\"\"><i></i><span>0</span></div>";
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
