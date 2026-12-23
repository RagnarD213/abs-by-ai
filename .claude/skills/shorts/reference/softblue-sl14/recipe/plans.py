"""SL-14 round 1: Shorts A, B, C from "Getting Abs At 40 vs 25" (Zeeshan Video 5, MD5 dfdad6d0...). Film seconds = master seconds.
Dan picked A, B, C on 2026-12-22, titles as written. Covers are DRAFT until each clip's frames are viewed."""
import json, os
W9 = "/Volumes/SSK SSD/_edit_work/SL-14/round1/"
CAND = json.load(open(W9 + "clips/candidates.json"))
def L(i): return CAND[i].get("path") or CAND[i]["file"]
DISC = {}; Y0 = {"full": 0, "mid": 0}; KEEP = 0.90; TRIM = {}; PICKUP = {}
# his hard cuts, first frame of the new shot (round1/edges_*.json, native frames, none missing). His blur moves and animated zooms are NOT cuts:
# 440.51-441.11, 577.14-577.64, 601.43-, 643.01-643.61, 678.55- are blur moves (each under a cover); 445.18-445.41 and 646.05-646.25 are zooms on camera
ZCUTS = [n * 1001 / 30000 for n in (12709, 15046, 15151, 15152, 18602, 18603, 19380, 19528, 19694, 19695)]
SEG = {"A": [[400.43, 449.85], [499.60, 505.54]], "B": [[565.10, 601.55], [669.48, 678.70]], "C": [[613.58, 669.20]]}
ORDER = {"A": 1, "B": 2, "C": 3}
NAME = {"A": "abs40-short1_4-lifts-id-never-do-after-40", "B": "abs40-short2_you-should-never-be-sore-after-40", "C": "abs40-short3_why-2-hour-workouts-backfire-after-40"}
TITLE = {"A": ("Training After 40", ["4 Lifts I'd Never Do", "After 40"]), "B": ("Training After 40", ["You Should Never", "Be Sore After 40"]), "C": ("Training After 40", ["Why 2-Hour Workouts", "Backfire After 40"])}
MASTER = "/Volumes/SSK SSD/_edit_work/SL-14/src/getting abs at 40 vs 25 | zeeshan | 16x9 | video 5.mp4"
SQUAT = "P35585586"
COVERS = {
 "A": [dict(id="sling", a="o0.0", b="o4.27", src=L("A0179"), t=0.0, fy=0.5, ai=True),                 # covers his blur move to o0.4 and his lower third; the man goes to the leg press (3.3 s) as Dan says "low-risk exercises"
       dict(id="row", a="o4.27", b="o5.80", src=L("B0648"), t=2.0, fx=0.70),                            # Dan's cable row: a low-risk exercise
       dict(id="tape", a="o7.25", b="o9.45", src=L("A0249"), t=1.3, fy=0.5, ai=True),                   # "totally eliminated every high-risk move"; his lower third ends o8.98
       dict(id="medics", a="o10.80", b="o12.58", src=L("A0250"), t=0.85, fy=0.5, ai=True),              # "I never deadlift"
       dict(id="squat", a="o12.58", b="o14.85", src=L(SQUAT), t=0.5, fx=0.5, fy=0.35),                  # "a barbell squat" (Pexels 35585586, free barbell in a rack)
       dict(id="museum", a="o14.85", b="o17.10", src=L("A0252"), t=0.5, fy=1.0, ai=True),               # "flat bench press"
       dict(id="clean", a="o19.18", b="o21.10", src=L("B0555"), t=8.05, fx=0.48),                       # "no power clean, no clean and jerk"
       dict(id="dead", a="o31.50", b="o34.25", src=W9 + "clips/stock/deadlift_rep_B0554.mp4", lib=L("B0554"), t=0.05, fy=0.02),                          # "power cleans and deadlifts"; his second lower third o32.20-37.04
       dict(id="back", a="o34.25", b="o37.50", src=L("A0245"), t=0.03, fx=0.52, ai=True),               # "But what about the long term?"
       dict(id="sign", a="o40.0", b="o42.45", src=L("A0251"), t=0.02, fy=0.0, ai=True),                 # "In the long term, this injury"; his blur move o40.08-40.68
       dict(id="squat2", a="o49.02", b="o51.80", src=L("P4921644"), t=0.02, fx=0.5, fy=0.5),                # "avoid the high-risk moves": one full squat; covers his look to the side at o50.98
       dict(id="press", a="o51.80", b="o53.60", src=L("B0620"), t=7.0, fx=0.68),                        # "focus mostly on machines"; replaces his AI pulldown 502.03-505.54
       dict(id="dips", a="o53.60", b="o55.36", src=L("B0605"), t=3.35, fx=0.50)],                       # to the end, which is the last word "yourself"
 "B": [dict(id="stairs", a="o0.0", b="o4.85", src=L("A0159"), t=0.1, fx=0.51, ai=True),                # "Recovery is much harder"
       dict(id="legday", a="o6.55", b="o9.15", src=L("B0621"), t=12.0, fx=0.79),                        # "that leg day ... blast your legs"
       dict(id="floor", a="o11.95", b="o14.60", src=L("A0172"), t=4.0, fx=0.28, ai=True),               # "in your 40s, that plan does not work anymore": he groans and pushes himself up; his blur move o12.04-12.54
       dict(id="legclose", a="o19.45", b="o23.42", src=L("B0623"), t=8.4, fx=0.67),                     # "wreck them with a leg day"; his zoom o20.15-20.4
       dict(id="sofa", a="o23.42", b="o26.95", src=L("A0182"), t=0.6, fx=0.45, ai=True),                # "won't even train anymore"
       dict(id="cablecurl", a="o32.20", b="o36.55", src=L("B0655"), t=3.0, fx=0.36),                    # "Your next workout is going to be less effective"; to o36.55 it also covers his blur move from o36.33 and two frames of his wider shot after the join (Neon). The AI sit-up (A0268) kept flickering on his face, so real footage replaced it
       dict(id="pulldown", a="o40.75", b="o45.67", src=L("B0688"), t=4.9, fx=0.51)],                    # "If you're training right"; his blur move from o45.51
 "C": [dict(id="dbpress", a="o0.0", b="o3.30", src=L("B0697"), t=0.4, fx=0.50),                        # "lifting weights, you're strong"
       dict(id="curl", a="o3.30", b="o4.95", src=MASTER, t=614.2, fx=0.63),                             # Zeeshan's own stock curl, "another half hour"
       dict(id="locker", a="o4.95", b="o7.18", src=L("B0128"), t=2.5, fy=0.0),                          # "dragging by the end"; Dan's shot starts o7.14
       dict(id="phone", a="o9.55", b="o11.35", src=L("A0258"), t=1.0, fy=0.6, ai=True),                 # "just going through the motions"
       dict(id="lunge", a="o27.45", b="o30.35", src=L("B0750"), t=2.1, fx=0.72),                        # "as often as you possibly can"; his blur move o29.43-30.03
       dict(id="bwsquat", a="o33.03", b="o38.0", src=L("B0764"), t=2.4, fx=0.49),                       # "five-minute bodyweight workouts"
       dict(id="abs", a="o38.0", b="o43.57", src=L("B0467"), t=3.0, fit="span", span=(0.20, 0.88)),                           # the same exercise he cut in here, from its clean library copy
       dict(id="pushup", a="o46.40", b="o48.72", src=L("B0766"), t=1.9, fit="span", span=(0.13, 0.85)),  # his lower third o44.98-50.78
       dict(id="glunge", a="o48.72", b="o51.60", src=L("B0477"), t=2.6, fx=0.55)],
}
EQ = {'row': 'eq=gamma=1.15:contrast=1.08:saturation=1.3,colorbalance=rm=0.035:bm=-0.035',
      'tape': 'eq=gamma=1.08:contrast=1.04:saturation=1.25,colorbalance=rm=0.035:bm=-0.035',
      'sling': 'eq=saturation=1.25',
      'medics': 'eq=saturation=1.15',
      'squat': 'eq=gamma=1.25:contrast=1.12:saturation=1.1',
      'clean': 'eq=gamma=1.12:contrast=1.1:saturation=1.05',
      'dead': 'eq=gamma=1.12:contrast=1.03:saturation=1.05',
      'back': 'eq=gamma=1.2:contrast=1.1:saturation=1.0,colorbalance=gm=-0.02:rm=0.01',
      'press': 'eq=gamma=1.38:contrast=1.06:saturation=1.3,colorbalance=rm=0.035:bm=-0.035',
      'dips': 'eq=gamma=1.36:contrast=1.05:saturation=1.35,colorbalance=rm=0.035:bm=-0.035',
      'legday': 'eq=gamma=1.38:contrast=1.06:saturation=1.3,colorbalance=rm=0.035:bm=-0.035',
      'legclose': 'eq=gamma=1.38:contrast=1.06:saturation=1.2,colorbalance=rm=0.035:bm=-0.035',
      'sofa': 'eq=gamma=1.18:contrast=1.05',
      'cablecurl': 'eq=gamma=1.36:contrast=1.06:saturation=1.25,colorbalance=rm=0.035:bm=-0.035',
      'pulldown': 'eq=gamma=1.36:contrast=1.06:saturation=1.3,colorbalance=rm=0.035:bm=-0.035',
      'situp': 'eq=gamma=1.1:contrast=1.08:saturation=1.2',
      'dbpress': 'eq=gamma=1.36:contrast=1.06:saturation=1.3,colorbalance=rm=0.035:bm=-0.035',
      'locker': 'eq=gamma=1.22:contrast=1.05:saturation=1.15',
      'lunge': 'eq=gamma=1.3:contrast=1.06:saturation=1.25,colorbalance=rm=0.035:bm=-0.035',
      'pushup': 'eq=gamma=1.18:contrast=1.05',
      'glunge': 'eq=saturation=0.88'}       # measured against Dan's own shots (grade.py): p50 0.33, p98 0.87, saturation 0.36, warm
for _c in (c for v in COVERS.values() for c in v): _c["eq"] = EQ.get(_c["id"], "")
_AC = "/Volumes/SSK SSD/_edit_work/SL-14/round1/clips/ai_clean/"
for _c in (c for v in COVERS.values() for c in v):          # AI clips play from their steadied copy (recipe/steady.py); "lib" keeps the library file
    if _c.get("ai"):
        _c["lib"] = _c["src"]; _f = _AC + os.path.basename(_c["src"])
        if os.path.exists(_f): _c["src"] = _f
SPLIT = {"C": [("On the other hand though", 0.0)]}; SHOTS = {"A": {}, "B": {}, "C": {}}; NOLT = [556, 830]        # a window from row 0 that ends above his lower third (top edge near row 850)
SHOTS_AT = {"B": [(575.5, dict(win="mid"))], "A": [(406.6, dict(wh=NOLT)), (411.0, dict(cx=1014)), (422.5, dict(cx=1014, win="mid", y0=6)), (500.0, dict(win="mid", y0=60))], "C": [(627.0, dict(win="mid")), (636.0, dict(win="full")), (658.5, dict(wh=NOLT)), (666.5, dict(cx=1044))]}       # his list card fills x 0-644 from 411.61 to 424.02: the window starts at x 652
BARS = {        # only over his medium shots: on the closer framing the bar would sit on his chin
 "A": [dict(id="G1", topic="Key Point", parts=[["One Injury Erases", "or a year"], ["The Extra Muscle", "gain less muscle"]], a=-0.1, b=2.0)],
 "B": [dict(id="G1", topic="Key Point", parts=[["If You Can't Come Back,", "In my experience"], ["You Went Too Hard", "worked with in"]], a=-0.1, b=1.6)],
 "C": [dict(id="G1", topic="Key Point", parts=[["Short Daily Workouts", "The solution for"], ["Beat One Long Session", "everyday training."]], a=-0.1, b=2.0)],
}
TEXT = {
 "A": "It is critical when you're in your 40s,{forties} 50s,{fifties} and 60s{sixties} to stick to low-risk{low risk} exercises. For this reason, I have totally eliminated every high-risk{high risk} move from my routine. That means I never deadlift. I never do a barbell squat. I never do flat bench press, and of course, no power clean, no clean and jerk, no powerlifting, nothing high-risk.{high risk} And here's why I've come to this conclusion. Now, in the short term, if you're able to maintain injury-free{injury free} training, then you're going to gain more muscle when you're doing power cleans and deadlifts and all the high-risk{high risk} moves. But what about the long term? In my experience, you're going to eventually get injured when you do this kind of stuff. In the long term, this injury will set back your training and that means over the course of, say, six months or a year, you're going to gain less muscle doing this kind of workout. | So that means avoid the high-risk{high risk} moves and focus mostly on machines where it's much harder to injure yourself.",
 "B": "Recovery is much harder in your 40s,{forties} 50s,{fifties} and 60s{sixties} than it was in your 20s.{twenties} Again, when you're in your 20s,{twenties} you can do that leg day. You can blast your legs and still be functional, still get a decent workout in a couple days later. When you're in your 40s,{forties} that plan does not work anymore. In my experience, most guys I've worked with in their 40s{forties} and 50s,{fifties} if you wreck them with a leg day, then they're probably not going to come back. They're going to be so deterred that they won't even train anymore. So quitting is a real risk if you go too hard and you're just too sore and you don't go back. Even if you don't quit, your next workout is going to be less effective if you're sore. | If you're getting sore from your workouts, you're doing it wrong. You should not get sore from your workouts. If you're training right, then you should never be sore and it should be easy for you to recover.",
 "C": "Your first half hour lifting weights, you're strong, you're going good. If you go another half hour, you're dragging by the end of that half hour. If you go another half hour, by the end of it, you're just going through the motions. If you go two hours, by the end of that, it's probably counterproductive. You're doing more harm than good and you're risking injury by training that long. On the other hand though, you still got to get in the volume. The solution for that is everyday training. If you can't do every day, at least do every weekday or do as often as you possibly can. Now I know you're probably thinking, Dan, I'm in my 50s.{fifties} There's no way I can train every day. But you can train every day if you started with five-minute{five minute} bodyweight workouts. You can do five minutes a day, even if you haven't worked out in years. The soreness from a workout like that will be minimal. And once you're adapted to five minutes a day of bodyweight workouts, then it's gonna be easy for you to do. Once you're doing that, you step it up to 10{ten} minutes. Once you're doing that, you step it up to 15{fifteen} minutes.",
}

CUES = {        # hand-set caption breaks
 "A": "It is critical when / you're in your 40s, / 50s, and 60s / to stick to / low-risk exercises. / For this reason, / I have totally / eliminated every / high-risk move / from my routine. / That means / I never deadlift. / I never do / a barbell squat. / I never do / flat bench press, / and of course, / no power clean, / no clean and jerk, / no powerlifting, / nothing high-risk. / And here's why I've / come to this conclusion. / Now, in the short term, / if you're able / to maintain / injury-free training, / then you're going / to gain more muscle / when you're doing / power cleans / and deadlifts / and all the / high-risk moves. / But what about / the long term? / In my experience, / you're going to / eventually get injured / when you do / this kind of stuff. / In the long term, / this injury will / set back your training / and that means / over the course of, / say, six months / or a year, / you're going to / gain less muscle / doing this kind / of workout. / So that means / avoid the / high-risk moves / and focus mostly / on machines / where it's much harder / to injure yourself.",
 "B": "Recovery is / much harder / in your 40s, / 50s, and 60s / than it was / in your 20s. / Again, when you're / in your 20s, / you can do / that leg day. / You can blast / your legs and still / be functional, / still get a / decent workout in / a couple days later. / When you're / in your 40s, / that plan does / not work anymore. / In my experience, / most guys / I've worked with / in their 40s and 50s, / if you wreck them / with a leg day, / then they're probably / not going / to come back. / They're going to be / so deterred / that they won't / even train anymore. / So quitting / is a real risk / if you go too hard / and you're just too sore / and you don't go back. / Even if you don't quit, / your next workout / is going to be / less effective / if you're sore. / If you're getting sore / from your workouts, / you're doing it wrong. / You should not get sore / from your workouts. / If you're training right, / then you should / never be sore / and it should be easy / for you to recover.",
 "C": "Your first half hour / lifting weights, / you're strong, / you're going good. / If you go / another half hour, / you're dragging / by the end of / that half hour. / If you go / another half hour, / by the end of it, / you're just going / through the motions. / If you go two hours, / by the end of that, / it's probably / counterproductive. / You're doing / more harm than good / and you're risking injury / by training that long. / On the other hand though, / you still got to / get in the volume. / The solution for that / is everyday training. / If you can't do every day, / at least do / every weekday / or do as often / as you possibly can. / Now I know / you're probably thinking, / Dan, I'm in my 50s. / There's no way / I can train every day. / But you can / train every day / if you started with / five-minute / bodyweight workouts. / You can do / five minutes a day, / even if you haven't / worked out in years. / The soreness from / a workout like that / will be minimal. / And once you're adapted / to five minutes a day / of bodyweight workouts, / then it's gonna be / easy for you to do. / Once you're doing that, / you step it up / to 10 minutes. / Once you're doing that, / you step it up / to 15 minutes.",
}
