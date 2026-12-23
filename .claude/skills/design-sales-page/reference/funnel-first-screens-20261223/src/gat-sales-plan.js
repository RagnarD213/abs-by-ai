    /* a visitor who took the quiz gets the plan the ad promised, right under the video */
    var planTaken = planCode(), heroSec = $('section.hero');
    if (planTaken && heroSec) {
      var planSec = buildPlan(planTaken, 'Play The Video With Sound', function () {
        trackNow('gat_quiz_result_click', { place: 'below' });
        heroSec.scrollIntoView({ behavior: 'smooth', block: 'start' });
        if (window.__gatPlayer) window.__gatPlayer.start();
      });
      heroSec.parentNode.insertBefore(planSec, heroSec.nextSibling);
      var ready = el('p', 'plan-ready', 'Your plan is ready. It’s right under this video.');
      $('.stage').insertBefore(ready, $('.stage h1'));
      var placePlan = function () { var o = $('#offer'); if (body.classList.contains('revealed') && o) o.parentNode.insertBefore(planSec, o.nextSibling); };
      placePlan();
      if (window.MutationObserver) new MutationObserver(placePlan).observe(body, { attributes: true, attributeFilter: ['class'] });
      if (window.IntersectionObserver) {
        var seenPlan = new IntersectionObserver(function (es) {
          if (es.some(function (e) { return e.isIntersecting; })) { seenPlan.disconnect(); trackNow('gat_quiz_result_view', { place: 'below' }); }
        }, { threshold: 0.25 });
        seenPlan.observe(planSec);
      }
    }

