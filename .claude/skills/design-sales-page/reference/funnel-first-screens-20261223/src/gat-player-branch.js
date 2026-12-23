    } else if (player && film && film.youtubeId) {
      /* 2026-12-23: a silent loop of the film's own first 16 seconds plays until the tap, so YouTube's controls,
         title and length never cover the opening. The prompt stays up until the film is really playing with sound. */
      var pv = null, previewSrc = player.getAttribute('data-preview') || '';
      var blockAuto = /[?&]noautoplay=1(&|$)/.test(window.location.search);
      var boxSub = $('#soundBox .sb-sub'), boxMain = $('#soundBox strong');
      var boxSay = function (sub, main) { if (boxSub) boxSub.textContent = sub; if (boxMain) boxMain.textContent = main; };

      var ytBox = document.createElement('div');
      ytBox.className = 'yt-box';
      var ytTarget = document.createElement('div');
      ytTarget.id = 'gatYtTarget';
      ytBox.appendChild(ytTarget);
      var shield = document.createElement('div');
      shield.className = 'yt-shield';
      shield.setAttribute('aria-hidden', 'true');
      player.insertBefore(ytBox, box);
      if (previewSrc) {
        player.classList.add('has-preview');
        pv = document.createElement('video');
        pv.className = 'gat-preview';
        pv.muted = true; pv.defaultMuted = true; pv.playsInline = true; pv.loop = true; pv.preload = 'auto';
        ['muted', 'playsinline', 'webkit-playsinline'].forEach(function (k) { pv.setAttribute(k, ''); });
        pv.setAttribute('aria-hidden', 'true');
        pv.src = previewSrc;
        player.insertBefore(pv, box);
        pv.addEventListener('playing', function () { if (phase === 'idle') boxSay('Your video is playing', 'Tap for sound'); });
      }
      player.insertBefore(shield, box);

      var yMarks = [30, 60, 120, 300, 600, 900], yHit = {}, yt = null, ytReady = false;
      var phase = 'idle', pending = false, needTap = false, tapAt = 0, waitFrom = 0, retries = 0, covering = false, stuckFrom = 0, loadSeen = false;

      /* phones in Low Power Mode refuse silent autoplay: say what is true */
      var notPlaying = function () { if (phase === 'idle' && (!pv || pv.paused)) boxSay('Your video is ready', 'Tap to play'); };
      if (pv && !blockAuto) {
        var pp = pv.play();
        if (pp && pp.catch) pp.catch(notPlaying);
      } else notPlaying();

      var dropPreview = function () {
        covering = false;
        if (!pv) return;
        var old = pv; pv = null;
        player.classList.add('film-on');
        window.setTimeout(function () { try { old.pause(); old.removeAttribute('src'); old.load(); old.parentNode.removeChild(old); } catch (e) {} }, 350);
      };

      var go = function () {
        waitFrom = Date.now();
        try {
          if (retries) yt.seekTo(0, true);
          yt.unMute();
          yt.setVolume(100);
          yt.playVideo();
        } catch (e) {}
      };

      var yStart = function () {
        if (phase === 'live') return;
        if (phase === 'idle') { phase = 'starting'; tapAt = Date.now(); trackNow('gat_video_play'); }
        else if (needTap) { needTap = false; retries++; }
        else return;
        boxSay('One second', 'Loading your video');
        if (ytReady) go(); else pending = true;
      };
      box.addEventListener('click', yStart);
      shield.addEventListener('click', yStart);

      var goLive = function (t) {
        phase = 'live';
        box.hidden = true;
        shield.hidden = true;
        player.classList.add('is-playing');
        trackNow('gat_video_started', { wait_ms: Date.now() - tapAt, retries: retries });
        if (pv && !pv.error && pv.readyState > 1 && t < 2.5) {
          covering = true;   /* same footage, same moment, on top until YouTube's opening controls fade */
          try { pv.loop = false; pv.currentTime = t + 0.08; var c = pv.play(); if (c && c.catch) c.catch(dropPreview); } catch (e) { dropPreview(); }
        } else dropPreview();
      };

      var checkTime = function () {
        if (phase === 'idle' || !yt || !ytReady || typeof yt.getCurrentTime !== 'function') return;
        var t = 0, st = -1, m = true;
        try { t = yt.getCurrentTime() || 0; st = yt.getPlayerState(); m = yt.isMuted(); } catch (e) { return; }
        if (phase === 'starting') {
          if (st === 1 && !m && t > 0.05) { goLive(t); return; }
          if (needTap || !waitFrom) return;
          var now = Date.now();
          if (st === 3) loadSeen = true;
          if (st === 3 || (st === 1 && !m)) stuckFrom = 0;   /* loading or just starting: keep waiting */
          else if (!stuckFrom) stuckFrom = now;
          if ((stuckFrom && now - stuckFrom > (loadSeen ? 1000 : 4000)) || now - waitFrom > 20000) {   /* the browser held the sound back: ask for one more tap */
            needTap = true; stuckFrom = 0; loadSeen = false;
            boxSay('Your video is ready', 'Tap for sound');
            track('gat_video_needs_tap', { state: st, muted: m });
          }
          return;
        }
        if (covering && t >= 3.6) dropPreview();
        for (var i = 0; i < yMarks.length; i++) {
          if (t >= yMarks[i] && !yHit[yMarks[i]]) { yHit[yMarks[i]] = 1; track('gat_video_watch', { seconds: yMarks[i] }); }
        }
        if (CFG.revealAt > 0 && t >= CFG.revealAt) reveal('video');
      };
      window.setInterval(checkTime, 200);

      var mountYt = function () {
        if (yt || !window.YT || !window.YT.Player) return;
        var vars = { autoplay: 0, mute: 1, playsinline: 1, controls: 1, rel: 0, modestbranding: 1, iv_load_policy: 3, cc_load_policy: 0, fs: 1, enablejsapi: 1 };
        if (window.location.origin && window.location.origin !== 'null') vars.origin = window.location.origin;
        yt = new window.YT.Player('gatYtTarget', {
          host: 'https://www.youtube-nocookie.com',
          videoId: film.youtubeId,
          width: '100%',
          height: '100%',
          playerVars: vars,
          events: {
            onApiChange: function (ev) {
              try { ev.target.setOption('captions', 'track', {}); } catch (e) {}
            },
            onReady: function (ev) {
              yt = ev.target;
              ytReady = true;
              try {
                var iframe = yt.getIframe && yt.getIframe();
                if (iframe) iframe.setAttribute('title', 'Video: Daniel Rose, founder of SixPackAbs.com');
              } catch (e) {}
              if (pending) { pending = false; go(); }
            },
            onStateChange: function (ev) {
              var S = window.YT && window.YT.PlayerState;
              if (!S) return;
              if (ev.data === S.PAUSED && covering) dropPreview();
              else if (ev.data === S.ENDED && phase === 'live') { track('gat_video_end'); reveal('video-end'); }
            },
            onError: function () { dropPreview(); shield.hidden = true; box.hidden = true; player.classList.add('is-playing'); }
          }
        });
      };

      window.__gatPlayer = {
        getPlayer: function () { return yt; },
        isReady: function () { return ytReady; },
        isSound: function () { return phase === 'live'; },
        isPlaying: function () { return phase === 'live'; },
        phase: function () { return phase + (needTap ? ':needs-tap' : ''); },
        start: yStart,
        checkTime: checkTime,
        revealAt: CFG.revealAt
      };
      if (earlyTap('#player')) yStart();

      if (window.YT && window.YT.Player) {
        mountYt();
      } else {
        var prevReady = window.onYouTubeIframeAPIReady;
        window.onYouTubeIframeAPIReady = function () {
          if (typeof prevReady === 'function') prevReady();
          mountYt();
        };
        if (!$('script[src*="youtube.com/iframe_api"]')) {
          var s = document.createElement('script');
          s.src = 'https://www.youtube.com/iframe_api';
          s.async = true;
          document.head.appendChild(s);
        }
      }
