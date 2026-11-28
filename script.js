"use strict";

// Reveal the archive in pages of six; without JavaScript all links stay usable.
function setupVideoPagination(container, pageSize = 6) {
  const cards = Array.from(container.querySelectorAll(".episode"));
  const controls = container.querySelector(".video-pagination");
  if (!controls || !cards.length) return;
  const button = controls.querySelector("button");
  const status = controls.querySelector(".video-count");
  let visible = Math.min(pageSize, cards.length);
  const update = () => {
    cards.forEach((card, index) => { card.hidden = index >= visible; });
    status.textContent = "Showing " + visible + " of " + cards.length + " videos";
    controls.hidden = false;
    button.hidden = visible >= cards.length;
  };
  button.addEventListener("click", () => {
    const firstNew = cards[visible];
    visible = Math.min(visible + pageSize, cards.length);
    update();
    if (firstNew) firstNew.focus({ preventScroll: true });
  });
  update();
}
const archive = document.querySelector(".video-archive");
if (archive) setupVideoPagination(archive);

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

