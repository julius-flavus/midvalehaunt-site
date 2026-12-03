// Fade through past-season photos in the header. Holds still if the visitor prefers reduced motion.
(function () {
  var slides = document.querySelectorAll('.reel .slide');
  if (slides.length < 2) return;
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var i = 0;
  setInterval(function () {
    slides[i].classList.remove('is-on');
    i = (i + 1) % slides.length;
    slides[i].classList.add('is-on');
  }, 4000);
})();
