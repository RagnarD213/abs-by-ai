a=rd('assets/aag.js')
i=a.index("      var ySound = false, yt = null, ytReady = false, pendingStart = false;\n\n      var activateSound"); j=a.index("        for (var i = 0; i < marks.length; i++) {\n          if (t >= marks[i] && !hit[marks[i]]) {\n            hit[marks[i]] = 1;\n            track(prefix + '_video_watch', { seconds: marks[i] });\n          }\n        }\n        if (revealAt > 0 && t >= revealAt) onReveal('video');\n      };\n      window.setInterval(checkTime, 250);")
a=a[:i]+"""      var ySound = false, yt = null, ytReady = false, pendingStart = false;
      /* 2026-12-23: the prompt stays up until the film is really playing with sound. Before, a tap made while YouTube
         was still loading hid the prompt and the film never started. */
      var live = false, needTap = false, waitFrom = 0, tapAt = 0, retries = 0, stuckFrom = 0, loadSeen = false;
      var sayBox = function (sub, main) {
        var s1 = overlay && overlay.querySelector('.sound-sub'), m1 = overlay && overlay.querySelector('.sound-main');
        if (s1) s1.textContent = sub;
        if (m1) m1.textContent = main;
      };

      var activateSound = function () {
        if (!yt || !ytReady) return;
        waitFrom = Date.now();
        try {
          if (!mutedPreviewSrc || retries) yt.seekTo(0, true);
          yt.unMute();
          yt.setVolume(100);
          yt.playVideo();
        } catch (e) {}
      };
      var yStart = function () {
        if (live) return;
        if (!ySound) { ySound = true; tapAt = Date.now(); track(prefix + '_video_play'); }
        else if (needTap) { needTap = false; retries++; }
        else return;
        sayBox('One second', 'Loading your video');
        if (ytReady) activateSound();
        else pendingStart = true;
      };
      var goLive = function () {
        live = true;
        if (overlay) overlay.hidden = true;
        shield.hidden = true;
        if (pv) {
          try { pv.pause(); pv.removeAttribute('src'); pv.load(); } catch (e) {}
        }
        stage.classList.add('is-playing', 'sound-active');
        stage.setAttribute('data-sound', 'on');
        track(prefix + '_video_started', { wait_ms: Date.now() - tapAt, retries: retries });
      };
      stage.addEventListener('click', function () { if (!live) yStart(); });
      shield.addEventListener('click', function (e) { e.stopPropagation(); yStart(); });

      var checkTime = function () {
        if (!ySound || !yt || !ytReady || typeof yt.getCurrentTime !== 'function') return;
        var t = 0, st = -1, mu = true;
        try { t = yt.getCurrentTime() || 0; st = yt.getPlayerState(); mu = yt.isMuted(); } catch (e) { return; }
        if (!live) {
          if (st === 1 && !mu && t > 0.05) { goLive(); }
          else {
            if (needTap || !waitFrom) return;
            var now = Date.now();
            if (st === 3) loadSeen = true;
            if (st === 3 || (st === 1 && !mu)) stuckFrom = 0;
            else if (!stuckFrom) stuckFrom = now;
            if ((stuckFrom && now - stuckFrom > (loadSeen ? 1000 : 4000)) || now - waitFrom > 20000) {
              needTap = true; stuckFrom = 0; loadSeen = false;
              sayBox('Your video is ready', 'Tap for sound');
              track(prefix + '_video_needs_tap', { state: st, muted: mu });
            }
            return;
          }
        }
"""+a[j:]
a=sub(a,"track('aag_' + (page || 'page') + '_view'","track('aag_' + (page || 'page') + '_view'",'aag view event') if a.count("track('aag_' + (page || 'page') + '_view'")==1 else a
a=sub(a,"      return { kind: 'youtube', start: yStart, checkTime: checkTime };","      if (earlyTap('.player-stage')) yStart();\n      return { kind: 'youtube', start: yStart, checkTime: checkTime };",'aag early tap')
a=sub(a,"  function store(k, v) {",TAKE+MARK+"  function store(k, v) {",'aag preview mark')
wr('assets/aag.js',a)
w=rd('layout/aag.liquid')
k="{{ 'aag-app.css' | asset_url | stylesheet_tag }}{% endif %}"
w=sub(w,k,k+"\n{% if aag == 'sales' or aag == 'quiz' %}{{ 'aag-first-screen.css' | asset_url | stylesheet_tag }}{% endif %}\n{% if aag == 'sales' %}<link rel=\"preconnect\" href=\"https://www.youtube-nocookie.com\"><link rel=\"preconnect\" href=\"https://www.youtube.com\"><script async src=\"https://www.youtube.com/iframe_api\"></script>{% endif %}",'aag.liquid css')
k="""<body data-aag="{{ aag }}"{% if aag contains 'upsell-' %} data-step="{{ aag | remove: 'upsell-' }}"{% endif %}>"""
w=sub(w,k,k+'\n'+EARLY('.player-stage'),'aag early tap')
wr('layout/aag.liquid',w)
wr('assets/aag-first-screen.css',src('aag-first-screen.css'))
