// 1) Show the "Text SCARE" banner only while the display is running (Sept 1 - Nov 3).
// 2) Count down to opening night (date set in index.html, data-open on #countdown).
(function () {
  var now = new Date(), m = now.getMonth(), d = now.getDate(); // Jan = 0
  var inSeason = m === 8 || m === 9 || (m === 10 && d <= 3);
  var scare = document.getElementById('scare');
  if (scare && inSeason) scare.hidden = false;

  var cd = document.getElementById('countdown');
  if (!cd || !cd.dataset.open) return;
  var p = cd.dataset.open.split('-');
  var open = new Date(+p[0], +p[1] - 1, +p[2]);
  var today = new Date(now.getFullYear(), now.getMonth(), now.getDate());
  var days = Math.round((open - today) / 86400000);
  if (days < 1) return; // opening night has arrived (or passed): hide
  document.getElementById('cd-days').textContent = days;
  if (days === 1) cd.querySelector('.cd-num').innerHTML = '<span>1</span> day';
  cd.hidden = false;
})();
