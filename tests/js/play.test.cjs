const test = require("node:test");
const assert = require("node:assert/strict");
const { roundIndex, dayNumber, gameNumber, shareText, makeStore } = require("../../assets/play.js");

test("roundIndex cycles through the rounds, also for negative days", () => {
  assert.equal(roundIndex(0, 30), 0);
  assert.equal(roundIndex(31, 30), 1);
  assert.equal(roundIndex(-1, 30), 29);
  assert.equal(roundIndex(20800, 32), 20800 % 32);
});
test("dayNumber counts whole days from 1970-01-01 and ignores the time zone", () => {
  assert.equal(dayNumber("1970-01-02"), 1);
  assert.equal(dayNumber("2026-12-09") + 1, dayNumber("2026-12-10"));
  assert.equal(dayNumber("2027-01-01") - dayNumber("2026-12-31"), 1);
});
test("gameNumber is 1 on the launch day and counts up", () => {
  assert.equal(gameNumber("2026-12-14", "2026-12-14"), 1);
  assert.equal(gameNumber("2027-01-24", "2026-12-14"), 42);
  assert.equal(gameNumber("2026-12-10", "2026-12-14"), 1); // before launch: still #1
});
test("shareText", () => {
  assert.equal(shareText(42, true), "Supermarket Decoder #42 ✅");
  assert.equal(shareText(7, false), "Supermarket Decoder #7 ❌");
});
test("makeStore survives a missing or throwing localStorage", () => {
  const broken = { getItem() { throw new Error("blocked"); }, setItem() { throw new Error("quota"); } };
  for (const s of [broken, undefined, null]) {
    const st = makeStore(s, "k");
    assert.equal(st.get(), null);
    assert.equal(st.set({ a: 1 }), false);
  }
  const mem = {}; const ok = { getItem: (k) => (k in mem ? mem[k] : null), setItem: (k, v) => { mem[k] = String(v); } };
  const st = makeStore(ok, "k");
  assert.equal(st.set({ day: "2026-12-09", pick: "a" }), true);
  assert.deepEqual(st.get(), { day: "2026-12-09", pick: "a" });
  mem.k = "{not json"; assert.equal(st.get(), null);
});
