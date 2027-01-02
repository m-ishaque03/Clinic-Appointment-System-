(function () {
  "use strict";

  var STORAGE_KEY = "cliniccare-theme";
  var root = document.documentElement;
  var toggle = document.querySelector("[data-theme-toggle]");
  var label = document.querySelector("[data-theme-label]");
  var hero = document.querySelector("[data-hero]");
  var pageLoader = document.querySelector("[data-page-loader]");

  function hidePageLoader() {
    if (!pageLoader) return;
    pageLoader.classList.add("is-hidden");
    window.setTimeout(function () {
      if (pageLoader.parentNode) pageLoader.parentNode.removeChild(pageLoader);
    }, 450);
  }

  if (pageLoader) {
    window.addEventListener("load", hidePageLoader, { once: true });
    window.setTimeout(hidePageLoader, 1800);
  }

  function getTheme() {
    return root.getAttribute("data-theme") === "light" ? "light" : "dark";
  }

  function updateToggle(theme) {
    var nextTheme = theme === "dark" ? "light" : "dark";
    var message = "Switch to " + nextTheme + " mode";
    if (toggle) {
      toggle.setAttribute("aria-label", message);
      toggle.setAttribute("title", message);
    }
    if (label) label.textContent = message;
  }

  function setTheme(theme) {
    var selected = theme === "light" ? "light" : "dark";
    root.setAttribute("data-theme", selected);
    try { window.localStorage.setItem(STORAGE_KEY, selected); } catch (error) { /* storage may be unavailable */ }
    updateToggle(selected);
  }

  if (toggle) {
    updateToggle(getTheme());
    toggle.addEventListener("click", function () {
      setTheme(getTheme() === "dark" ? "light" : "dark");
    });
  }

  var menuToggle = document.querySelector("[data-menu-toggle]");
  var primaryNav = document.querySelector("[data-primary-nav]");
  if (menuToggle && primaryNav) {
    var siteHeader = menuToggle.closest(".site-header");
    function setMenuOpen(isOpen) {
      primaryNav.classList.toggle("is-open", isOpen);
      siteHeader.classList.toggle("mobile-menu-open", isOpen);
      menuToggle.setAttribute("aria-expanded", String(isOpen));
      menuToggle.setAttribute("aria-label", isOpen ? "Close navigation menu" : "Open navigation menu");
    }

    siteHeader.classList.add("has-mobile-nav");
    menuToggle.addEventListener("click", function () {
      setMenuOpen(menuToggle.getAttribute("aria-expanded") !== "true");
    });
    primaryNav.addEventListener("click", function (event) {
      if (event.target.closest("a")) setMenuOpen(false);
    });
    document.addEventListener("click", function (event) {
      if (!siteHeader.contains(event.target)) setMenuOpen(false);
    });
    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape" && menuToggle.getAttribute("aria-expanded") === "true") {
        setMenuOpen(false);
        menuToggle.focus();
      }
    });
    window.addEventListener("resize", function () {
      if (window.innerWidth > 900) setMenuOpen(false);
    });
  }

  if (hero) {
    var heroItems = hero.querySelectorAll(".hero-eyebrow, h1, .hero-lede, .hero-actions");
    if (window.gsap && !window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
      window.gsap.from(heroItems, { opacity: 0, y: 28, duration: .9, stagger: .12, ease: "power3.out", delay: .15 });
      window.gsap.from(hero.querySelector(".hero-video-media"), { opacity: 0, scale: 1.06, duration: 1.5, ease: "power2.out" });
    } else {
      heroItems.forEach(function (item) { item.classList.add("is-visible"); });
    }
  }

  var authPage = document.querySelector("[data-auth-page]");
  if (authPage && !window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
    authPage.querySelectorAll("[data-auth-switch]").forEach(function (link) {
      link.addEventListener("click", function (event) {
        if (event.defaultPrevented || event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey || link.target) return;
        event.preventDefault();
        authPage.classList.add("is-switching");
        window.setTimeout(function () { window.location.assign(link.href); }, 160);
      });
    });
  }

  document.querySelectorAll("form").forEach(function (form) {
    form.addEventListener("submit", function () {
      var button = form.querySelector("button[type='submit'], button:not([type])");
      if (button) { button.disabled = true; button.textContent = "Working…"; }
    });
  });

  var filter = document.querySelector("[data-table-filter]");
  if (filter) {
    filter.addEventListener("change", function () {
      var selected = filter.value;
      document.querySelectorAll("#appointments-table tbody tr[data-status]").forEach(function (row) {
        row.hidden = selected !== "all" && row.dataset.status !== selected;
      });
    });
  }
}());
