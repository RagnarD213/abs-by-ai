(function () {
  var g = window.gatAd || { promise: 'plan', src: PIC.base }, h = document.getElementById('hero-head'), l = document.getElementById('hero-line');
  document.getElementById('hero-pic').src = g.src;
  function say(first, last, line) { h.firstChild.data = first + ' '; h.lastChild.textContent = last; l.textContent = line; }
  if (g.promise === 'frog') say('Fight Back With A', 'Plan Built For You', 'Answer 4 quick questions and get your personalized plan to boost your T.');
  if (g.promise === 'video') say('Answer 4 Quick Questions', 'And Your Free Video Starts', 'I’ll show you the food swaps that naturally boost your T.');
  document.body.setAttribute('data-promise', g.promise);
})();
