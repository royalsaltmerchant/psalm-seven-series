const { test } = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const vm = require("node:vm");

test("archive reveals six at a time without skipping videos", () => {
  const context = { document: { querySelector: () => null }, window: {} };
  vm.createContext(context);
  vm.runInContext(fs.readFileSync("script.js", "utf8"), context);
  let click;
  let focused;
  const cards = Array.from({ length: 14 }, (_, index) => ({
    hidden: false, focus: () => { focused = index; }
  }));
  const button = { addEventListener: (_, handler) => { click = handler; } };
  const status = {};
  const controls = {
    hidden: true,
    querySelector: selector => selector === "button" ? button : status
  };
  const container = { querySelectorAll: () => cards, querySelector: () => controls };
  context.setupVideoPagination(container);
  assert.equal(cards.filter(card => !card.hidden).length, 6);
  assert.equal(button.hidden, false);
  click();
  assert.equal(cards.filter(card => !card.hidden).length, 12);
  assert.equal(focused, 6);
  click();
  assert.equal(cards.filter(card => !card.hidden).length, 14);
  assert.equal(status.textContent, "Showing 14 of 14 videos");
  assert.equal(button.hidden, true);
});
