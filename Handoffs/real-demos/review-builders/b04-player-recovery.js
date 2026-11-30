/* Batch 4 page lifecycle repair. Refresh paused decoders; never start playback. */
(function (install) {
  if (typeof module === 'object' && module.exports) module.exports = install;
  else install(window, document);
})(function install(win, doc) {
  'use strict';
  if (win.__b04RecoveryInstalled) return;
  win.__b04RecoveryInstalled = true;
  const IDLE = 60000, pending = new Map();
  let lastRefresh = 0, lastTick = Date.now(), hiddenAt = 0, status;
  const mode = () => win.AbsReviewAudio && win.AbsReviewAudio.state().mode;
  const source = v => v.getAttribute('src') || v.currentSrc;
  function cancel(v) {
    const old = pending.get(v);
    if (old) v.removeEventListener('loadedmetadata', old.restore);
    pending.delete(v);
  }
  function cancelRestores() { [...pending.keys()].forEach(cancel); }
  function refreshPaused(manual = false) {
    const now = Date.now();
    if (!manual && (mode() !== 'owner' || now - lastRefresh < IDLE)) return 0;
    let count = 0;
    doc.querySelectorAll('video').forEach(v => {
      // In particular, focus changes must not interrupt Dan's playing video.
      if (!v.paused || !source(v)) return;
      const old = pending.get(v);
      const time = old ? old.time : v.currentTime || 0;
      const rate = v.playbackRate, src = source(v);
      cancel(v);
      const restore = () => {
        cancel(v);
        if (source(v) !== src) return;
        v.playbackRate = rate;
        const target = Number.isFinite(v.duration)
          ? Math.min(time, Math.max(0, v.duration - .04)) : time;
        if (target > .04) v.currentTime = target;
        if (status) status.textContent = 'Videos refreshed. Press Play when ready.';
      };
      pending.set(v, {time, restore});
      v.addEventListener('loadedmetadata', restore);
      v.autoplay = false; v.removeAttribute('autoplay');
      // load() resets the stale visual surface even when readyState still says 4.
      // The shared audio helper handles mute/owner mode. Volume is untouched.
      v.load(); count++;
    });
    lastRefresh = now;
    if (status) status.textContent = count ? 'Refreshing paused videos…' : 'Playing videos left running.';
    return count;
  }
  function boot() {
    const box = doc.createElement('div');
    box.style.cssText = 'display:flex;gap:8px;align-items:center;flex-wrap:wrap;padding:0 8px 8px;font:13px system-ui';
    const button = doc.createElement('button');
    button.type = 'button'; button.textContent = 'Refresh paused videos';
    button.addEventListener('click', () => refreshPaused(true));
    status = doc.createElement('span'); status.setAttribute('role', 'status');
    box.append(button, status); doc.body.insertAdjacentElement('afterbegin', box);
    refreshPaused(true);
  }
  win.addEventListener('focus', () => { if (!doc.hidden) refreshPaused(); });
  win.addEventListener('pageshow', e => { if (e.persisted && mode() === 'owner') refreshPaused(true); });
  doc.addEventListener('visibilitychange', () => {
    if (doc.hidden) hiddenAt = Date.now();
    else { if (hiddenAt && Date.now() - hiddenAt >= IDLE) refreshPaused(); hiddenAt = 0; }
  });
  // Some in-app views do not emit visibilitychange when the Mac sleeps.
  win.setInterval(() => {
    const now = Date.now(), woke = now - lastTick >= IDLE;
    lastTick = now;
    if (woke && !doc.hidden) refreshPaused();
  }, 2000);
  doc.addEventListener('click', e => {
    const button = e.target.closest && e.target.closest('button');
    if (button && /^(Start silent checks|Finish checks for owner)$/.test(button.textContent.trim())) cancelRestores();
  }, true);
  if (doc.readyState === 'loading') doc.addEventListener('DOMContentLoaded', boot, {once:true});
  else boot();
  return {refreshPaused, cancelRestores};
});
