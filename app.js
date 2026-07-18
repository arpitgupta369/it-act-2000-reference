/* it-act-2000-reference — client-side search/filter (vanilla JS, no backend) */
(function () {
  "use strict";

  var DATA = window.IT_ACT_DATA || { sections: [], rules_2021: [] };

  // Flatten sections + rules into a single searchable list.
  var ENTRIES = [];
  (DATA.sections || []).forEach(function (s) {
    ENTRIES.push(Object.assign({ _kind: "section", _id: s.section }, s));
  });
  (DATA.rules_2021 || []).forEach(function (r) {
    ENTRIES.push(Object.assign({ _kind: "rule", _id: r.rule }, r));
  });

  var CATEGORIES = ["All", "Criminal", "Data protection", "Government power",
    "Intermediary liability", "Intermediary due diligence", "Content takedown"];

  var searchEl = document.getElementById("search");
  var filtersEl = document.getElementById("filters");
  var resultsEl = document.getElementById("results");
  var countEl = document.getElementById("count");
  var emptyEl = document.getElementById("empty");

  var activeCat = "All";

  function esc(str) {
    return String(str == null ? "" : str)
      .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
  }

  function highlight(text, q) {
    var safe = esc(text);
    if (!q) return safe;
    try {
      var re = new RegExp("(" + q.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + ")", "ig");
      return safe.replace(re, "<mark>$1</mark>");
    } catch (e) { return safe; }
  }

  function matchesQuery(entry, q) {
    if (!q) return true;
    var hay = [entry._id, entry.title, entry.summary, entry.category,
      (entry.keywords || []).join(" ")].join(" ").toLowerCase();
    return hay.indexOf(q.toLowerCase()) !== -1;
  }

  function matchesCat(entry) {
    if (activeCat === "All") return true;
    return (entry.category || "").toLowerCase().indexOf(activeCat.toLowerCase()) !== -1;
  }

  function render() {
    var q = searchEl.value.trim();
    var shown = ENTRIES.filter(function (e) {
      return matchesCat(e) && matchesQuery(e, q);
    });

    resultsEl.innerHTML = shown.map(function (e) {
      var isRule = e._kind === "rule";
      var badge = isRule ? "Rule " + esc(e._id) : "Section " + esc(e._id);
      var kw = (e.keywords || []).map(function (k) {
        return "<span>" + esc(k) + "</span>";
      }).join("");
      return "" +
        '<article class="card">' +
        '  <div class="id-row">' +
        '    <span class="badge ' + (isRule ? "rule" : "") + '">' + badge + "</span>" +
        "    <h3>" + highlight(e.title, q) + "</h3>" +
        "  </div>" +
        '  <p class="cat">' + esc(e.category || "") +
        (e.cognizable ? "  ·  " + esc(e.cognizable) : "") + "</p>" +
        '  <p class="summary">' + highlight(e.summary, q) + "</p>" +
        '  <p class="penalty"><strong>Penalty:</strong> ' + highlight(e.penalty, q) + "</p>" +
        '  <div class="kw">' + kw + "</div>" +
        "</article>";
    }).join("");

    countEl.textContent = shown.length + " of " + ENTRIES.length + " provisions" +
      (activeCat !== "All" ? "  ·  filter: " + activeCat : "") +
      (q ? '  ·  search: "' + q + '"' : "");
    emptyEl.hidden = shown.length !== 0;
  }

  function buildFilters() {
    CATEGORIES.forEach(function (cat) {
      var b = document.createElement("button");
      b.className = "chip" + (cat === "All" ? " active" : "");
      b.textContent = cat;
      b.addEventListener("click", function () {
        activeCat = cat;
        Array.prototype.forEach.call(filtersEl.children, function (c) {
          c.classList.toggle("active", c === b);
        });
        render();
      });
      filtersEl.appendChild(b);
    });
  }

  searchEl.addEventListener("input", render);
  buildFilters();
  render();
})();
