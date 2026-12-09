/* Supermarket Decoder: daily game "Which is more processed?" (play/index.html).
   Reads the rounds and texts from <script type="application/json" id="pl-data"> (made by scripts/make_play.py),
   picks today's round from the date, keeps one answer per day in localStorage (optional) and offers a Share text.
   Without JavaScript the page lists every round with its answer in a <details> element. */
(function () {
  "use strict";

  // Whole days since 1970-01-01 for an ISO date (YYYY-MM-DD), the same everywhere on Earth for a given date.
  function dayNumber(iso) {
    var p = String(iso).split("-");
    return Math.floor(Date.UTC(+p[0], +p[1] - 1, +p[2]) / 86400000);
  }
  // Today's round: the same pair for every visitor on a given date, cycling through all rounds.
  function roundIndex(day, n) { return ((day % n) + n) % n; }
  // Game number shown and shared: 1 on the launch date (and before it), then one more each day.
  function gameNumber(todayIso, startIso) { return Math.max(1, dayNumber(todayIso) - dayNumber(startIso) + 1); }
  // Which round to show: round 1 on the launch date (and on any day before it), then one per day, cycling.
  function roundFor(todayIso, startIso, n) { return roundIndex(Math.max(0, dayNumber(todayIso) - dayNumber(startIso)), n); }
  function shareText(no, correct) { return "Supermarket Decoder #" + no + " " + (correct ? "✅" : "❌"); }
  // localStorage is an extra: blocked storage, private mode or bad data must never break the game.
  function makeStore(storage, key) {
    return {
      get: function () {
        try { var v = storage && storage.getItem(key); return v ? JSON.parse(v) : null; } catch (e) { return null; }
      },
      set: function (value) {
        try { if (!storage) return false; storage.setItem(key, JSON.stringify(value)); return true; } catch (e) { return false; }
      }
    };
  }

  if (typeof module !== "undefined" && module.exports) {
    module.exports = { dayNumber: dayNumber, roundIndex: roundIndex, roundFor: roundFor, gameNumber: gameNumber, shareText: shareText, makeStore: makeStore };
  }
  if (typeof document === "undefined") return;

  var app = document.getElementById("pl-app"), src = document.getElementById("pl-data");
  if (!app || !src) return;
  var data;
  try { data = JSON.parse(src.textContent); } catch (e) { return; }
  var T = data.ui, rounds = data.rounds;
  if (!rounds || !rounds.length) return;

  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; });
  }
  function todayIso() {
    var d = new Date(), p = function (n) { return (n < 10 ? "0" : "") + n; };
    return d.getFullYear() + "-" + p(d.getMonth() + 1) + "-" + p(d.getDate());
  }
  var storage = null;
  try { storage = window.localStorage; } catch (e) { storage = null; }
  var store = makeStore(storage, "sd-play-v1");

  var today = todayIso();
  var r = rounds[roundFor(today, data.start, rounds.length)];
  var no = gameNumber(today, data.start);

  function card(side) {
    var f = r[side];
    return '<button type="button" class="pl-pick" data-side="' + side + '"><span class="pl-name">' + esc(f.name) + "</span>" +
      '<span class="pl-ing"><b>' + esc(T.ingredients) + "</b> " + esc(f.ingredients) + "</span></button>";
  }
  function ask() {
    app.innerHTML = '<p class="pl-no">' + esc(T.game.replace("{n}", no)) + "</p><h2>" + esc(T.question) + "</h2>" +
      '<div class="pl-pair">' + card("a") + '<span class="pl-or" aria-hidden="true">' + esc(T.or) + "</span>" + card("b") + "</div>" +
      '<p class="pl-hint">' + esc(T.hint) + "</p>";
    [].forEach.call(app.querySelectorAll(".pl-pick"), function (b) {
      b.addEventListener("click", function () {
        var saved = { day: today, pick: b.getAttribute("data-side"), no: no };
        store.set(saved);
        result(saved.pick, true);
      });
    });
  }
  function result(pick, focus) {
    var right = pick === r.answer, winner = r[r.answer].name;
    app.innerHTML = '<p class="pl-no">' + esc(T.game.replace("{n}", no)) + "</p>" +
      '<div class="pl-result ' + (right ? "ok" : "no") + '" tabindex="-1"><p class="pl-verdict">' + (right ? "✅ " + esc(T.right) : "❌ " + esc(T.wrong)) + "</p>" +
      "<p><strong>" + esc(T.answer.replace("{name}", winner)) + "</strong></p><p>" + esc(r.why) + "</p>" +
      (r.links.length ? '<p class="pl-links"><b>' + esc(T.learn) + "</b> " + r.links.map(function (l) {
        return '<a href="' + esc(l.u) + '">' + esc(l.t) + "</a>";
      }).join(" · ") + "</p>" : "") +
      '<p class="pl-share"><button type="button" class="pl-share-btn">' + esc(T.share) + '</button> <span class="pl-copied" role="status" dir="auto"></span></p>' +
      '<p class="pl-next">' + esc(T.tomorrow) + "</p></div>";
    var box = app.querySelector(".pl-result");
    if (focus) box.focus();
    app.querySelector(".pl-share-btn").addEventListener("click", function () {
      var text = shareText(no, right), url = location.href.split("#")[0], status = app.querySelector(".pl-copied");
      function copy() {
        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(text + " " + url).then(function () { status.textContent = T.copied; },
            function () { status.textContent = text + " " + url; });
        } else {
          status.textContent = text + " " + url; // last resort: show it so it can be copied by hand
        }
      }
      if (navigator.share) {
        navigator.share({ text: text, url: url }).catch(function (err) {
          if (!err || err.name !== "AbortError") copy(); // the visitor cancelling is fine; any other failure: copy instead
        });
      } else {
        copy();
      }
    });
  }

  var saved = store.get();
  if (saved && saved.day === today && (saved.pick === "a" || saved.pick === "b")) result(saved.pick, false);
  else ask();
  app.hidden = false;
  var all = document.getElementById("pl-all");
  if (all) all.hidden = true; // the full list (with every answer) is for readers without JavaScript
  ["pl-all-note", "pl-all-h"].forEach(function (id) { var el = document.getElementById(id); if (el) el.hidden = true; });
})();
