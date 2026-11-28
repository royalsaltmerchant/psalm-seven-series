"use strict";

const header = document.querySelector(".site-header");
if (header) {
  const syncHeader = () => {
    document.documentElement.style.setProperty("--header-height", header.offsetHeight + "px");
  };
  syncHeader();
  if ("ResizeObserver" in window) new ResizeObserver(syncHeader).observe(header);
  const updateHeader = () => header.classList.toggle("is-scrolled", window.scrollY > 40);
  updateHeader();
  window.addEventListener("scroll", updateHeader, { passive: true });
}

// Keep content visible without JavaScript and respect reduced motion.
if ("IntersectionObserver" in window &&
    !window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
  const observer = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        entry.target.classList.remove("is-waiting");
        observer.unobserve(entry.target);
      }
    });
  }, { threshold: 0.08 });
  document.querySelectorAll(".reveal").forEach((element) => {
    element.classList.add("is-waiting");
    observer.observe(element);
  });
}

