const test = require("node:test");
const assert = require("node:assert/strict");
const { match, fold } = require("../../assets/nav.js");

const pages = (names) => names.map((t) => ({ t, k: "" }));

test("english ranking unchanged", () => {
  const r = match(pages(["Hidden sugars", "Sugar names", "E471"]), "sugar", 5).map((p) => p.t);
  assert.deepEqual(r, ["Sugar names", "Hidden sugars"]);
});
test("french accents fold", () => {
  assert.equal(fold("Édulcorants Œufs"), "edulcorants oeufs");
  assert.deepEqual(match(pages(["Édulcorants", "Sucre"]), "edulco", 5).map((p) => p.t), ["Édulcorants"]);
});
test("arabic article and hamza fold", () => {
  assert.deepEqual(match(pages(["السكر الخفي", "الأرز"]), "سكر", 5).map((p) => p.t), ["السكر الخفي"]);
  assert.deepEqual(match(pages(["الأرز"]), "ارز", 5).map((p) => p.t), ["الأرز"]);
});
test("e-codes still found", () => {
  assert.deepEqual(match(pages(["E471 Mono- and diglycerides"]), "e471", 5).length, 1);
});

const { sectionOf, SECTIONS } = require("../../assets/nav.js");

test("sectionOf finds the section in EN, FR and AR paths", () => {
  assert.equal(sectionOf("dictionary/"), "dictionary");
  assert.equal(sectionOf("dictionary/uht.html"), "dictionary");
  assert.equal(sectionOf("fr/additives/e471.html"), "additives");
  assert.equal(sectionOf("ar/factory-vs-kitchen/oreos.html"), "factory-vs-kitchen");
  assert.equal(sectionOf("ar/decoder/"), "decoder");
  assert.equal(sectionOf("free-resources/hidden-sugar-names.html"), "free-resources");
  assert.equal(sectionOf("how-its-made/milk.html"), "how-its-made");
  assert.equal(sectionOf("fr/how-its-made/"), "how-its-made");
  assert.equal(sectionOf("ar/how-its-made/yogurt.html"), "how-its-made");
});
test("sectionOf returns null for the homepage and pages outside the sections", () => {
  for (const p of ["", "index.html", "fr/", "ar/index.html", "about.html", "story/", "fr/articles/x.html", "dictionaryx/a.html"]) {
    assert.equal(sectionOf(p), null, p);
  }
});
test("every section has a label in all three languages", () => {
  const src = require("node:fs").readFileSync(require.resolve("../../assets/nav.js"), "utf8");
  for (const s of SECTIONS) assert.equal((src.match(new RegExp('"' + s + '": "', "g")) || []).length, 3, s);
});

const { currentWeek } = require("../../assets/nav.js");

test("currentWeek picks the latest week that has started", () => {
  const weeks = [{ s: "2026-12-21" }, { s: "2026-12-14" }, { s: "2027-01-04" }]; // order doesn't matter
  assert.equal(currentWeek(weeks, "2026-12-14").s, "2026-12-14");
  assert.equal(currentWeek(weeks, "2026-12-20").s, "2026-12-14");
  assert.equal(currentWeek(weeks, "2026-12-21").s, "2026-12-21");
  assert.equal(currentWeek(weeks, "2027-06-30").s, "2027-01-04"); // after the queue ends: keep the last one
});
test("currentWeek before the first week shows the soonest one; empty list gives null", () => {
  assert.equal(currentWeek([{ s: "2026-12-21" }, { s: "2026-12-14" }], "2026-12-09").s, "2026-12-14");
  assert.equal(currentWeek([], "2026-12-09"), null);
});
