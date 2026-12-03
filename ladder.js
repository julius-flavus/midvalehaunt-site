// Jacob's ladder arc: climbs the two rods, breaks at the top, starts again.
(function () {
  var arc = document.getElementById("arc");
  if (!arc) return;

  // Rods run from (94,400)->(58,30) and (106,400)->(142,30).
  var BOTTOM = 392, TOP = 40;
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  function rodX(y, side) {
    var t = (400 - y) / 370; // 0 at bottom, 1 at top
    return side < 0 ? 94 - 36 * t : 106 + 36 * t;
  }

  function draw(y) {
    var x1 = rodX(y, -1), x2 = rodX(y, 1);
    var steps = 9, pts = [];
    // arcs bow upward as they get longer, like hot air lifting them
    var lift = (x2 - x1) * 0.28;
    for (var i = 0; i <= steps; i++) {
      var t = i / steps;
      var x = x1 + (x2 - x1) * t;
      var bow = -Math.sin(Math.PI * t) * lift;
      var jitter = (i === 0 || i === steps) ? 0 : (Math.random() - 0.5) * 9;
      pts.push(x.toFixed(1) + "," + (y + bow + jitter).toFixed(1));
    }
    arc.setAttribute("points", pts.join(" "));
  }

  if (reduce) { draw(230); return; }

  var y = BOTTOM;
  setInterval(function () {
    y -= 3.2 + Math.random() * 2;
    if (y < TOP) {
      arc.setAttribute("points", "");
      y = BOTTOM + 30; // brief dark gap before the next spark
      return;
    }
    if (y > BOTTOM) { arc.setAttribute("points", ""); return; }
    draw(y);
  }, 55);
})();
