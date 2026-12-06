/* Behaviour of the site: language selection, mobile menu, reveal animation. */
(function () {
  "use strict";

  var STORAGE_KEY = "lang";
  var DEFAULT_LANG = "en";
  var root = document.documentElement;

  function isSupported(lang) {
    return I18N_SUPPORTED.indexOf(lang) !== -1;
  }

  function readStored() {
    try { return window.localStorage.getItem(STORAGE_KEY); } catch (e) { return null; }
  }

  function saveLanguage(lang) {
    try { window.localStorage.setItem(STORAGE_KEY, lang); } catch (e) { /* storage blocked: ignore */ }
  }

  /* Order: ?lang= parameter, saved choice, browser language, default. */
  function pickLanguage() {
    var param = new URLSearchParams(window.location.search).get("lang");
    if (param && isSupported(param)) return param;
    var stored = readStored();
    if (stored && isSupported(stored)) return stored;
    var browser = (navigator.language || "").slice(0, 2).toLowerCase();
    if (isSupported(browser)) return browser;
    return DEFAULT_LANG;
  }

  function t(lang, key) {
    var dict = I18N[lang] || I18N[DEFAULT_LANG];
    if (Object.prototype.hasOwnProperty.call(dict, key)) return dict[key];
    if (window.console) console.warn("i18n: missing key '" + key + "' for language '" + lang + "'");
    return I18N[DEFAULT_LANG][key];
  }

  function applyLanguage(lang) {
    var i, el, nodes;
    nodes = document.querySelectorAll("[data-i18n]");
    for (i = 0; i < nodes.length; i++) {
      el = nodes[i];
      var value = t(lang, el.getAttribute("data-i18n"));
      if (typeof value === "string") el.textContent = value;
    }
    /* data-i18n-attr="aria-label:menu.open;alt:intro.img" */
    nodes = document.querySelectorAll("[data-i18n-attr]");
    for (i = 0; i < nodes.length; i++) {
      el = nodes[i];
      var pairs = el.getAttribute("data-i18n-attr").split(";");
      for (var j = 0; j < pairs.length; j++) {
        var parts = pairs[j].split(":");
        if (parts.length === 2) {
          var v = t(lang, parts[1].trim());
          if (typeof v === "string") el.setAttribute(parts[0].trim(), v);
        }
      }
    }
    root.lang = lang;
    var titleKey = document.body.getAttribute("data-title-key") || "meta.title";
    document.title = t(lang, titleKey);
    var meta = document.querySelector('meta[name="description"]');
    if (meta) meta.setAttribute("content", t(lang, "meta.description"));

    var buttons = document.querySelectorAll("[data-lang]");
    for (i = 0; i < buttons.length; i++) {
      buttons[i].setAttribute("aria-pressed", buttons[i].getAttribute("data-lang") === lang ? "true" : "false");
    }
    updateMenuLabel(lang);
  }

  function setLanguage(lang) {
    if (!isSupported(lang)) return;
    applyLanguage(lang);
    saveLanguage(lang);
    try {
      var url = new URL(window.location.href);
      url.searchParams.set("lang", lang);
      window.history.replaceState(null, "", url.pathname + url.search + url.hash);
    } catch (e) { /* old browser: URL stays as it is */ }
  }

  /* ---- mobile menu ---- */
  var menuBtn = document.querySelector('[data-testid="menu"]');
  var nav = document.getElementById("site-nav");

  function menuIsOpen() {
    return menuBtn && menuBtn.getAttribute("aria-expanded") === "true";
  }

  function updateMenuLabel(lang) {
    if (!menuBtn) return;
    menuBtn.setAttribute("aria-label", t(lang || root.lang, menuIsOpen() ? "menu.close" : "menu.open"));
  }

  function setMenu(open) {
    if (!menuBtn || !nav) return;
    menuBtn.setAttribute("aria-expanded", open ? "true" : "false");
    nav.classList.toggle("is-open", open);
    updateMenuLabel();
  }

  if (menuBtn) {
    menuBtn.addEventListener("click", function () { setMenu(!menuIsOpen()); });
  }
  if (nav) {
    nav.addEventListener("click", function (e) {
      if (e.target.closest && e.target.closest("a")) setMenu(false);
    });
  }
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && menuIsOpen()) { setMenu(false); menuBtn.focus(); }
  });

  /* ---- language buttons ---- */
  var langButtons = document.querySelectorAll("[data-lang]");
  for (var k = 0; k < langButtons.length; k++) {
    langButtons[k].addEventListener("click", function () {
      setLanguage(this.getAttribute("data-lang"));
    });
  }

  /* ---- reveal animation (only when motion is allowed) ---- */
  function revealOnScroll() {
    var items = document.querySelectorAll(".reveal");
    var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (reduce || !("IntersectionObserver" in window)) {
      for (var i = 0; i < items.length; i++) items[i].classList.add("is-visible");
      return;
    }
    root.classList.add("motion");
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-visible");
          io.unobserve(entry.target);
        }
      });
    }, { rootMargin: "0px 0px -8% 0px" });
    for (var j = 0; j < items.length; j++) io.observe(items[j]);
  }

  applyLanguage(pickLanguage());
  revealOnScroll();
})();
