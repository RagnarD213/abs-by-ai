'use strict';

// Offsets are cumulative seconds from clock-in. Rounding the boundaries once
// keeps every second of a shift accounted for, even with many quick switches.
function elapsed(active, now) {
  return Math.max(0, Math.round((now - Date.parse(active.startedAt)) / 1000));
}

function clockIn(now, task = null) {
  return {startedAt: new Date(now).toISOString(), segments: [{from: 0, task}]};
}

function focus(active, task, now) {
  if (!active) return task === null ? null : clockIn(now, task);
  const last = active.segments?.at(-1);
  if (last && last.task === task) return active;
  const from = Math.max(last?.from || 0, elapsed(active, now));
  const segments = (active.segments || []).filter(s => s.from < from);
  return {...active, segments: [...segments, {from, task}]};
}

function closeSession(active, now) {
  const seconds = Math.max(active.segments?.at(-1)?.from || 0, elapsed(active, now));
  return {start: active.startedAt, end: new Date(now).toISOString(), seconds,
    ...(active.segments && {segments: active.segments})};
}

// Existing sessions without segments are historical, never an untracked gap.
// Include historical paid sessions even after their tasks leave the board.
function intervals(sheet) {
  const rows = [];
  function collect(entry, paid, running = false) {
    const start = Date.parse(entry.start || entry.startedAt);
    const segments = entry.segments || [];
    segments.forEach(({task, from}, i) => {
      const end = segments[i + 1]?.from ?? (running ? null : entry.seconds);
      if (end === null || end > from) {
        rows.push({task, start: start + from * 1000, seconds: end === null ? null : end - from, paid});
      }
    });
  }
  for (const payment of sheet.payments) for (const entry of payment.entries || []) collect(entry, true);
  for (const entry of sheet.entries) collect(entry, false);
  if (sheet.active) collect(sheet.active, false, true);
  return rows;
}

module.exports = {clockIn, focus, closeSession, intervals};
