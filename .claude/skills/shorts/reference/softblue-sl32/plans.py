"""SL-32 R1: three Shorts from RO-37 (approved R4 master 5310603b), as data. Film seconds on that master. Dan 2026-12-22: "Cut all three".
Look: native portrait pool rolls, parent grade F. Voice: the parent's own mix, verbatim. No new look or voice options (his start brief)."""
import json, glob
W = "/Volumes/SSK SSD/_edit_work/SL-32/src"
_G = json.load(open(f"{W}/parent/grade.json"))
def f(cid): return glob.glob(f"{W}/{cid}_*.mp4")[0]
# The parent's gym lift (broll_tune) sat behind a dark 16:9 field. Full screen beside the poolside presenter it reads gray (gradetest.py, 2026-12-22:
# saturation 0.12 against his 0.54), so every October 23 gym clip gets one richer grade: same midtone level, real blacks, warmer skin.
GYM = "curves=all='0/0 0.06/0.05 0.2/0.27 0.4/0.53 0.7/0.83 1/1',eq=saturation=1.38,colorbalance=rm=0.035:gm=0.004:bm=-0.035"
def g(key): return GYM
K1 = K2 = GYM
MASTER_CUTS = []; DISC = {}; TRIM = {}; PICKUP = {}; WORDFIX = {}; PATCH = {}
SHOTS = {"A": {}, "B": {}, "C": {}}
SPLIT = {"A": [("But right now", 0.0)], "B": [("When you only do", 0.0), ("But an hour twice", 0.0)], "C": [("That's the most common", 0.0), ("And a lot of guys", 0.0)]}      # size steps in real pauses, so no talking shot sits still for long; SHOTS = {"A": {}, "B": {}, "C": {}}
ROOM = {"C": 95}                                    # delivered px of room over his hair (default 64); frame judge 21:02: C read tight under the title band
KEEP = 0.90; FADEIN = {}
SEG = {"A": [[0.0, 8.30], [148.48, 193.80]], "B": [[42.20, 88.80], [466.30, 469.75]], "C": [[346.90, 384.90]]}
NAME = {"A": "firsttimegym-short1_your-first-day-the-15-minute-workout", "B": "firsttimegym-short2_15-minutes-every-day-beats-an-hour-twice-a-week",
        "C": "firsttimegym-short3_only-use-machines-and-cables"}
TITLE = {"A": ("DAY ONE AT THE GYM", ["Your First Day:", "The 15-Minute Workout"]),
         "B": ("HOW LONG TO TRAIN", ["15 Minutes Every Day", "Beats 1 Hour Twice A Week"]),
         "C": ("NEW TO THE GYM?", ["Only Use Machines", "And Cables"])}
LEG = dict(fit="span", span=(0.25, 0.92), y=400); ROW = dict(fit="span", span=(0.34, 0.84), y=330)
BIKE_LOW = dict(fit="span", span=(0.372, 0.772), y=400)      # his head is near the top of that take: the picture starts 90 px under the title band
PRESS_FRONT = dict(fit="span", span=(0.20, 0.93), y=440); LEG_CU = dict(fit="span", span=(0.05, 0.95), y=480)      # reviewers, A 21:16: sat still in B0678, hair cut in B0681, leg press cropped
PRESS_SIDE = dict(fit="span", span=(0.05, 0.86), y=500)
COVERS = {
 "A": [dict(id="WALK", a=0.0, b=2.550, src=f("B0711"), t=0.35, fx=0.55, eq=GYM),                                # opening clip (Dan's rule 2026-12-22): walking lunges down the gym floor under "If I walked into a gym"
       dict(id="BENCH", a=2.550, b=3.670, src=f("B0290"), t=4.0, fx=0.5, eq="eq=contrast=1.06:saturation=1.10"),  # stock, a real bench press under "I wouldn't bench press"
       dict(id="M1", a=6.407, b=7.074, src=f("B0575"), t=1.0, eq=g("B0575@1.0")), dict(id="M2", a=7.074, b=7.741, src=f("B0623"), t=0.4, eq=g("B0623@1.0"), **LEG_CU),
       dict(id="M3", a=7.741, b=8.30, src=f("B0679"), t=3.45, eq=GYM, **PRESS_FRONT),                  # parent C01a-c, his approved montage
       dict(id="BIKE", a=148.48, b=151.68, src=f("B0566"), t=13.5, fx=0.61, eq=g("B0566@8.0")),                   # parent C02
       dict(id="LEG1", a=153.28, b=154.26, src=f("B0621"), t=18.95, eq=g("B0621@3.0"), **LEG),                    # parent C03's clip, on a stretch where the sled moves
       dict(id="CHEST1", a=154.26, b=155.40, src=f("B0680"), t=3.6, fx=0.55, eq=GYM),                 # parent C04
       dict(id="ROW1", a=155.40, b=156.80, src=f("B0648"), t=22.35, eq=g("B0648@2.0"), **ROW),                     # parent C05
       dict(id="TEMPO", a=163.47, b=167.36, src=f("B0681"), t=3.36, eq=g("B0681@1.0"), **PRESS_SIDE),            # NEW: lowers 4.45-6.1 under "two to three seconds on the way down", drives up 6.2-7.0 under "explode up"
       dict(id="LEG2", a=178.98, b=180.00, src=f("B0621"), t=13.3, eq=g("B0621@3.0"), **LEG),
       dict(id="CHEST2", a=180.00, b=181.00, src=f("B0679"), t=6.4, eq=GYM, **PRESS_FRONT),
       dict(id="ROW2", a=181.00, b=182.30, src=f("B0648"), t=5.4, eq=g("B0648@2.0"), **ROW),                     # "the same three basic exercises every day": the same three machines
       dict(id="LEG3", a=188.720, b=190.30, src=f("B0621"), t=20.1, eq=g("B0621@3.0"), **LEG),
       dict(id="CHEST3", a=190.30, b=191.38, src=f("B0681"), t=6.1, eq=g("B0681@1.0"), **PRESS_SIDE),
       dict(id="ROW3", a=191.38, b=192.66, src=f("B0648"), t=8.7, eq=g("B0648@2.0"), **ROW)],
 "B": [dict(id="STAND", a=42.20, b=43.30, src=f("B0567"), t=2.4, fx=0.55, eq=GYM),                                # opening clip: riding the bike standing up
       dict(id="CHEST", a=43.30, b=44.60, src=f("B0680"), t=3.5, fx=0.55, eq=GYM),     # "done every day": first 5 seconds get a moving shot
       dict(id="A3", a=55.700, b=57.900, src=f"{W}/ai_clean/A3.mp4", t=0.0, fx=0.5, ai=True),                          # parent A3, approved
       dict(id="SHP2", a=57.900, b=60.29, src=f("B0682"), t=2.8, fx=0.47, eq=g("B0682@1.0")),
       dict(id="WORK", a=64.720, b=68.380, src=f("B0494"), t=0.45, fx=0.50, eq="curves=all='0/0 0.25/0.20 0.5/0.42 0.75/0.62 1/0.76',eq=saturation=1.15"),      # stock, real man at his desk: "You're sitting at work thinking about it". The film's AI clip A4 lost its gym bag and read as two mismatched legs in this crop (Neon, 23:09)
       dict(id="BIKE2", a=74.36, b=75.95, src=f("B0566"), t=7.0, eq=g("B0566@8.0"), **BIKE_LOW),
       dict(id="TIRED", a=83.74, b=85.95, src=f("B0535"), t=0.5, fx=0.45, eq="curves=all='0/0 0.25/0.20 0.5/0.42 0.75/0.62 1/0.76',eq=saturation=1.22"),                                # stock, real man asleep on his desk: "or you're tired" (B0553 was filmed with his head cut by the frame edge; frame judge, 21:02)
       dict(id="CRUNCH", a=466.30, b=469.75, src=f("B0583"), t=1.0, fit="span", span=(0.12, 0.76), y=400, eq="eq=contrast=1.10:saturation=1.30,colorbalance=rm=0.03:bm=-0.03")],     # parent C11 under the same words
 "C": [dict(id="MACH", a=346.90, b=348.10, src=f("B0680"), t=3.5, fx=0.62, eq=GYM),                   # "machines"
       dict(id="CABLE", a=348.10, b=349.18, src=f("B0660"), t=1.9, fx=0.53, eq=K1),                              # "and cables"
       dict(id="SHP", a=351.34, b=352.60, src=f("B0682"), t=3.2, fx=0.47, eq=GYM),     # parent C10's clip
       dict(id="PLATE", a=352.60, b=355.15, src=f("B0283"), t=3.5),                                              # stock: "add barbells"
       dict(id="LATR", a=357.12, b=358.62, src=f("B0673"), t=16.5, fx=0.63, eq=K2),                              # "I've been lifting for 20 years"
       dict(id="SLING", a=364.30, b=366.12, src=f"{W}/ai_clean/A0179.mp4", t=0.0, fy=0.35, ai=True),                            # approved for RA-04; only the stretch before the phone appears
       dict(id="LAT", a=382.38, b=384.90, src=f("B0688"), t=1.9, fx=0.56, eq=g("B0688@1.0"))],
}
BARS = {
 "A": [dict(id="G1", topic="EACH MACHINE", parts=[["1 Warm-Up Set: 10-15 Reps", "warm-up"], ["2 Working Sets: 8-12 Reps", "two working"]], a=-0.1, b=1.6),
       dict(id="G2", topic="YOUR WHOLE WORKOUT", parts=[["About 15 Minutes", "about 15"]], a=-0.1, b=1.5),
       dict(id="G3", topic="KEY POINT", parts=[["Simple Beats Perfect", "simple"]], a=-0.1, b=2.3)],
 "B": [dict(id="G1", topic="KEY POINT", parts=[["15 Minutes Daily", "beat hour"], ["Beats An Hour Twice A Week", "twice"]], a=0.05, b=1.4),
       dict(id="G2", topic="REASON 1", parts=[["You Won't Get Sore", "get sore"]], a=-0.1, b=2.6),
       dict(id="G3", topic="REASON 2", parts=[["You Won't Dread It", "dread"]], a=-0.1, b=2.2),
       dict(id="G4", topic="REASON 3", parts=[["You Can Do It Every Day", "busiest"]], a=-0.1, b=2.0)],
 "C": [dict(id="G1", topic="THE RULE", parts=[["Machines And Cables Only", "Machines and cables are"]], a=0.17, b=1.8),
       dict(id="G2", topic="WHY IT MATTERS", parts=[["An Injury Can End It", "the end"]], a=-0.1, b=2.0)],
}
TEXT = {
 "A": "If I walked into a gym / for the first time today, I wouldn't bench press, I wouldn't squat, and I wouldn't do / a two hour workout. Here's exactly / what I would do instead. | "
      "First, / get on the bike / and ride for five minutes / to warm up. Then I go / to three machines, the leg press, the chest press machine, and the seated cable rows. "
      "On each machine, you're going to do / one easy warm-up set / of 10{ten} to 15{fifteen} reps. Then you're going to do / two working sets / of 8{eight} to 12{twelve} reps. "
      "On every rep, take two to three seconds / on the way down / and then explode up. That's it. That's your whole workout / and it takes / about 15{fifteen} minutes. "
      "Then come back tomorrow / and do it again. Now you might be thinking, wait a minute, I'm doing the same exercises / every day? Yes, / you're gonna do / the same three basic exercises / every day. "
      "Is that ideal physically? No. But right now, keeping it simple / is more important / than doing / the perfect workout. / And these three exercises / will give you / an effective / total body workout / in just a few minutes.",
 "B": "15{fifteen} minute workouts / done every day / beat hour long workouts / done twice a week. And here's why. Number one, / you won't get sore / with 15{fifteen} minute workouts, even if you do them / every day. "
      "When you only do / 15{fifteen} minutes, you're not gonna / wake + up + the next day / so sore / you can barely walk. So nothing stops you / from coming back tomorrow. Second, / you won't dread / the next workout. "
      "An hour in the gym / feels like a chore. / You're sitting at work / thinking about it, and you're already looking / for a reason not to go. But 15{fifteen} minutes / doesn't feel like a chore. 15{fifteen} minutes is easy. "
      "Third, / you can actually do / 15{fifteen} minutes every day. Even on your busiest day, you can find 15{fifteen} minutes. But an hour twice a week, that's the plan / that gets skipped. Something comes up at work, "
      "or you're tired, you get home late, and all of a sudden, you haven't been to the gym / in two weeks. | "
      "Get into the gym, do your 15{fifteen} minutes / and then do it again / tomorrow.",
 "C": "Only work out / with machines and cables. Machines and cables / are the lowest risk, simplest way to start. You can add barbells / and dumbbells later / if you want to. But you don't need them / to get started. "
      "I've been lifting / for 20{twenty} years / and I still never do / high-risk barbell lifts / like deadlifts. Never. Here's why this matters / so much when you're new. An injury + when + you're / first + getting + started / is probably gonna be / the end of your / fitness journey. "
      "I'm just keeping it real / with you guys. That's the most common reason / why people quit / or take a long time off. You get hurt, you're out / for a few weeks, and the habit you just built / is gone. "
      "And a lot of guys / will never come back. So when you're new, the safest exercises / are the right exercises.",
}
NEG = {
 "A": "the footage is Dan shirtless by his pool talking, and Dan's own October 23 gym B-roll (walking lunges, bike, leg press, chest press machine, seated cable row), and one stock clip of an older man bench pressing; no AI clips, no app screens, no belly pinching or belly-centred framing",
 "B": "the footage is Dan shirtless by his pool talking, Dan's own October 23 gym B-roll, two stock clips of real men (one at an office desk with his face in his hands, one asleep on his desk), and one approved AI clip from the film (a sore man on stairs) with the small gray disclosure line; no app screens, no belly pinching",
 "C": "the footage is Dan shirtless by his pool talking, Dan's own October 23 gym B-roll, one stock clip of a barbell plate, and one approved AI clip of a man with his arm in a sling with the small gray disclosure line; no app screens, no belly pinching",
}
