---
name: client-deadline-phone-alerts
description: Every client send or deadline gets phone alerts set the moment the date is known, plus a missed alert; Dan must never discover a miss himself
metadata:
  type: feedback
---

Whenever a client message, delivery or promise gets a date or clock time, set the alerts in the same turn:

1. A private Google Calendar event (marked free, popup and email reminders) well before, at the time, and right after as a "not sent yet" check. The Calendar app alerts his phone even with the Mac off. Check his calendar for flights and events first and move the working dates around them.
2. If a send waits on Dan's approval, show the finished page and message hours ahead, not minutes. Say plainly: "Nothing goes out until you say yes. If I have no yes by <time>, it does not go." Offer up front: "Or say 'send at 7:04 unless I object'."
3. No yes 60 minutes before, and again 15 minutes before: PushNotification to his phone naming the client, the time and the one word needed. If the time passes, alert at once and say what the delay costs.
4. For a job lasting more than a few days, set up a cloud scheduled task that reads the client thread (read-only) and alerts him through the calendar. Never sends anything or starts a round.

5. The alert is a Claude app push (PushNotification), never email: Dan, 12-23: "I don't check my emails on my phone that much." Cloud scheduled tasks can push with the Mac off (tested 12-23, tool answered "Mobile push requested"). A calendar popup is the backup.

**Why:** 2026-12-22 a client review page missed its 7:04 PM slot. The session waited silently for his approval, the only alert was a Mac banner saying "ready for review", and Dan found out the next morning. Dan, 12-23: "Can you send me an alert to my phone if we miss something critical like this in the future. We need to avoid missing key dates to deliver things to clients."

**How to apply:** phone push needs `agentPushNotifEnabled: true` in `~/.claude/settings.json` (turned on 2026-12-23) and Remote Control connected. A chat only acts while it is running, so a deadline is never held by the chat alone. Related: [[notify-when-video-ready-for-review]], [[openai-dots-and-plan-tier]].
