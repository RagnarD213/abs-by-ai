  if (page === 'quiz') {
    var qs = CFG.quiz, cur = 0, started = false, answers = '', lastTap = 0;
    var qEl = $('#question'), label = $('#progress-label'), bar = $('.progress'), fill = $('.progress span');
    /* These ads promise the video, not a quiz. Their visitors also get a plain link straight to it. */
    var skip = $('#quiz-skip');
    if (skip && /(^|-)(l04|l05|s05)(-|$)/.test(campaign.utm_campaign || '')) {
      skip.href = campaignLink(CFG.links.sales);
      skip.hidden = false;
      skip.addEventListener('click', function () { trackNow('gat_quiz_skip', { step: cur + 1 }); });
    }
    var planScreen = CFG.planMode === 'screen' || params.get('plan') === 'screen';
    $$('.answer').forEach(function (b) {
      b.addEventListener('click', function () {
        var now = Date.now();
        if (now - lastTap < 350) return;   /* a double tap must not answer two questions */
        lastTap = now;
        if (!started) { started = true; trackNow('gat_quiz_start'); }
        if (cur >= qs.length) { cur = qs.length - 1; answers = answers.slice(0, cur); }   /* came back with the Back button: this tap changes the last answer */
        answers += /^y/i.test(b.textContent.trim()) ? 'y' : /sure/i.test(b.textContent) ? 's' : 'n';
        cur++;
        trackNow('gat_quiz_step', { step: cur });
        if (cur >= qs.length) {
          trackNow('gat_quiz_finish');
          store('gat_quiz_done', '1');
          try { window.sessionStorage.setItem('gat_plan', answers); } catch (e) {}
          var next = campaignLink(CFG.links.sales);
          if (planScreen && planCode()) {
            var box = $('.quiz-content');
            box.parentNode.replaceChild(buildPlan(planCode(), 'Watch The Free Video', function () { trackNow('gat_quiz_result_click', { place: 'screen' }); window.location.href = next; }), box);
            body.classList.add('has-plan');
            window.scrollTo(0, 0);
            trackNow('gat_quiz_result_view', { place: 'screen' });
            return;
          }
          window.location.href = next;
          return;
        }
        var hid = $('.answer[hidden]'); if (hid) hid.removeAttribute('hidden');
        body.classList.add('past-first');
        qEl.textContent = qs[cur];
        label.textContent = 'Question ' + (cur + 1) + ' of ' + qs.length;
        bar.setAttribute('aria-valuenow', cur + 1);
        fill.style.width = ((cur + 1) * 100 / qs.length) + '%';
        qEl.focus({ preventScroll: true });
      });
    });
    var early = earlyTap('.answer');
    if (early) { early.style.opacity = ''; early.click(); }
  }

