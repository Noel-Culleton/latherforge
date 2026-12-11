(function () {
  "use strict";
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* mobile menu */
  var btn = $(".menu-btn"), nav = $("#site-nav");
  if (btn && nav) {
    btn.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      btn.setAttribute("aria-expanded", open);
    });
    $$("a", nav).forEach(function (a) { a.addEventListener("click", function () { nav.classList.remove("open"); btn.setAttribute("aria-expanded", "false"); }); });
  }

  /* services dropdown */
  var dd = $(".dd-btn");
  if (dd) {
    var close = function () { dd.setAttribute("aria-expanded", "false"); };
    dd.addEventListener("click", function (ev) { ev.stopPropagation(); dd.setAttribute("aria-expanded", dd.getAttribute("aria-expanded") !== "true"); });
    document.addEventListener("click", function (ev) { if (!ev.target.closest(".dd")) close(); });
    document.addEventListener("keydown", function (ev) { if (ev.key === "Escape") { close(); dd.focus(); } });
  }

  /* hide the sticky phone button while the form is on screen */
  var sticky = $("#sticky-cta"), book = $("#book");
  if (sticky && book && "IntersectionObserver" in window) {
    new IntersectionObserver(function (en) { sticky.classList.toggle("hide", en[0].isIntersecting); }, { threshold: 0.05 }).observe(book);
  }

  /* hero video: only after the page has loaded, never for reduced motion / data saver */
  var hero = $(".hero");
  if (hero && hero.dataset.videoWide && !reduce) {
    var c = navigator.connection || {};
    if (!c.saveData && !/2g/.test(c.effectiveType || "")) {
      var load = function () {
        var tall = window.innerWidth < 700 && hero.dataset.videoTall;
        var v = document.createElement("video");
        v.muted = true; v.loop = true; v.playsInline = true; v.setAttribute("aria-hidden", "true");
        v.preload = "none";
        v.src = "video/" + (tall ? hero.dataset.videoTall : hero.dataset.videoWide);
        v.addEventListener("canplay", function () { v.classList.add("on"); v.play().catch(function () {}); }, { once: true });
        hero.insertBefore(v, hero.querySelector(".hero-scrim"));
        v.load();
      };
      (window.requestIdleCallback || function (f) { setTimeout(f, 1500); })(load);
    }
  }

  /* the street: shops light one by one as you scroll */
  var story = $(".story"), stage = $(".stage");
  if (story && stage) {
    var shops = $$(".shop", stage), caps = $$(".cap", stage), world = $(".world", stage);
    var cx = [250, 620, 990, 1360], last = -1, tick = false;
    var apply = function (step) {
      if (step === last) return; last = step;
      stage.dataset.step = step;
      shops.forEach(function (s, i) { s.classList.toggle("lit", i < step); });
      caps.forEach(function (c, i) { c.classList.toggle("on", i === step); });
      var sc = $(".scene", stage), r = sc.getBoundingClientRect(), aspect = r.width / r.height;
      var tx = 0;
      if (aspect < 1.5) { /* narrow screens: slide the street so the active shop is centred */
        var focus = step === 0 ? 800 : cx[step - 1];
        tx = Math.max(-520, Math.min(520, 800 - focus));
      }
      world.style.transform = "translateX(" + tx + "px)";
    };
    var update = function () {
      tick = false;
      var r = story.getBoundingClientRect(), total = r.height - window.innerHeight;
      var p = Math.max(0, Math.min(0.9999, -r.top / total));
      apply(Math.min(caps.length - 1, Math.floor(p * caps.length)));
    };
    var onScroll = function () { if (!tick) { tick = true; requestAnimationFrame(update); } };
    window.addEventListener("scroll", onScroll, { passive: true });
    window.addEventListener("resize", function () { last = -1; onScroll(); });
    update();
  }

  /* three-step form */
  $$(".stepform").forEach(function (f) {
    var steps = $$(".step", f), dots = $$(".steps li", f), i = 0;
    var next = $("[data-next]", f), back = $("[data-back]", f), done = $(".done", f);
    var show = function (n) {
      i = n;
      steps.forEach(function (s, k) { s.classList.toggle("on", k === n); });
      dots.forEach(function (d, k) { d.classList.toggle("on", k === n); d.classList.toggle("past", k < n); });
      back.hidden = n === 0;
      next.textContent = n === steps.length - 1 ? "Send my request" : "Next";
      var first = $("input,select", steps[n]); if (first && n > 0) first.focus({ preventScroll: true });
    };
    var valid = function (n) {
      var s = steps[n], ok = true, err = $(".err", s);
      if (n === 0) ok = $$("input:checked", s).length > 0;
      else $$("input[required]", s).forEach(function (inp) {
        var good = inp.value.trim() !== "" && inp.checkValidity();
        inp.setAttribute("aria-invalid", good ? "false" : "true");
        if (!good) ok = false;
      });
      err.hidden = ok;
      if (!ok && n > 0) { var bad = $("[aria-invalid=true]", s); if (bad) bad.focus(); }
      return ok;
    };
    next.addEventListener("click", function () {
      if (!valid(i)) return;
      if (i < steps.length - 1) return show(i + 1);
      var data = new FormData(f), action = f.dataset.action;
      next.disabled = true;
      var finish = function (msg) {
        done.textContent = msg; done.hidden = false; next.hidden = true; back.hidden = true;
        steps.forEach(function (s) { s.classList.remove("on"); }); done.focus && done.setAttribute("tabindex", "-1"); done.focus();
      };
      if (!action) return finish("Preview mode: nothing was sent. On the live site this goes straight to Noel, who will ring you at your chosen time.");
      fetch(action, { method: "POST", body: data, headers: { Accept: "application/json" } })
        .then(function (r) { if (!r.ok) throw 0; finish("Thank you. We have your details and will ring you at your chosen time."); })
        .catch(function () { next.disabled = false; finish("That did not send. Please try again, or use the phone number on this page."); next.hidden = false; });
    });
    back.addEventListener("click", function () { show(i - 1); });
    f.addEventListener("keydown", function (e) { if (e.key === "Enter" && e.target.tagName !== "BUTTON") { e.preventDefault(); next.click(); } });
    show(0);
  });
})();
