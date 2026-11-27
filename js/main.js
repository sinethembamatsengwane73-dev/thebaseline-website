// The Baseline — small progressive enhancements (site works without JS).
(function () {
  "use strict";

  // Mobile navigation
  var toggle = document.querySelector(".menu-toggle");
  var mobileNav = document.getElementById("mobile-navigation");
  function setMenu(open) {
    toggle.setAttribute("aria-expanded", String(open));
    toggle.setAttribute("aria-label", open ? "Close navigation" : "Open navigation");
    mobileNav.hidden = !open;
  }
  if (toggle && mobileNav) {
    toggle.addEventListener("click", function () {
      setMenu(toggle.getAttribute("aria-expanded") !== "true");
    });
    mobileNav.querySelectorAll('a[href^="#"]').forEach(function (a) {
      a.addEventListener("click", function () { setMenu(false); });
    });
  }

  // Process accordion (one open at a time)
  var stepButtons = document.querySelectorAll(".step button[aria-controls]");
  stepButtons.forEach(function (btn) {
    btn.addEventListener("click", function () {
      var willOpen = btn.getAttribute("aria-expanded") !== "true";
      stepButtons.forEach(function (other) {
        var open = other === btn && willOpen;
        other.setAttribute("aria-expanded", String(open));
        document.getElementById(other.getAttribute("aria-controls")).hidden = !open;
        other.closest(".step").classList.toggle("active", open);
        other.querySelector(".plus").textContent = open ? "−" : "+";
      });
    });
  });

  // Dialogs (service details & privacy)
  function openDialog(id) {
    var d = document.getElementById(id);
    if (!d || typeof d.showModal !== "function") return;
    d.showModal();
    document.body.style.overflow = "hidden";
  }
  document.querySelectorAll("[data-open]").forEach(function (btn) {
    btn.addEventListener("click", function () { openDialog(btn.getAttribute("data-open")); });
  });
  document.querySelectorAll("dialog.detail-dialog").forEach(function (d) {
    d.addEventListener("close", function () { document.body.style.overflow = ""; });
    d.addEventListener("click", function (e) { if (e.target === d) d.close(); });
    d.querySelectorAll("[data-close]").forEach(function (b) {
      b.addEventListener("click", function () { d.close(); });
    });
  });

  // Keep the copyright year current
  var y = document.querySelector("[data-year]");
  if (y) y.textContent = String(new Date().getFullYear());
})();
