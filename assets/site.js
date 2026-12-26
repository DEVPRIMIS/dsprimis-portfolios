(function () {
  var root = document.documentElement;

  var fmt = new Intl.DateTimeFormat(root.lang === "fr" ? "fr-FR" : "en-US", { hour: "2-digit", minute: "2-digit", timeZone: "America/Port-au-Prince" });
  var clocks = document.querySelectorAll("[data-time]");
  function tick() { var s = fmt.format(new Date()); clocks.forEach(function (n) { n.textContent = s; }); }
  tick();
  setInterval(tick, 15000);

  var y = document.querySelector("[data-year]");
  if (y) y.textContent = String(new Date().getFullYear());

  var btn = document.querySelector(".theme");
  if (btn) btn.addEventListener("click", function () {
    var dark = root.dataset.theme ? root.dataset.theme === "dark" : matchMedia("(prefers-color-scheme: dark)").matches;
    var next = dark ? "light" : "dark";
    root.dataset.theme = next;
    try { localStorage.setItem("theme", next); } catch (e) {}
  });

  document.querySelectorAll("[data-lang]").forEach(function (a) {
    a.addEventListener("click", function () { try { localStorage.setItem("lang", a.dataset.lang); } catch (e) {} });
  });

  var top = document.querySelector(".top");
  function onScroll() { if (top) top.classList.toggle("scrolled", window.scrollY > 8); }
  onScroll();
  window.addEventListener("scroll", onScroll, { passive: true });
})();
