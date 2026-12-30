(function () {
  "use strict";

  var STORAGE_KEY = "cliniccare-theme";
  var root = document.documentElement;
  var toggle = document.querySelector("[data-theme-toggle]");
  var label = document.querySelector("[data-theme-label]");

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

  document.querySelectorAll("form").forEach(function (form) {
    form.addEventListener("submit", function () {
      var button = form.querySelector("button[type='submit'], button:not([type])");
      if (button) { button.disabled = true; button.textContent = "Working…"; }
    });
  });
}());
