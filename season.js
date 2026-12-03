// Show the "Text SCARE" banner near the top only while the display is running.
// Season window: September 1 through November 3. Outside it, the info lives in the Visiting questions.
(function () {
  var now = new Date(), m = now.getMonth(), d = now.getDate(); // Jan = 0
  var inSeason = m === 8 || m === 9 || (m === 10 && d <= 3);
  if (!inSeason) return;
  var el = document.getElementById('scare');
  if (el) el.hidden = false;
})();
