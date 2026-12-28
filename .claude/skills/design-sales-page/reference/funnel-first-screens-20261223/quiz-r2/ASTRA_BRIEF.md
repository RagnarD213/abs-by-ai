# Design job: first screen of the Great Again T quiz (phone first)

You are designing one screen. Work only inside this folder. Do not touch any other file, do not use git, do not open a browser window on the desktop (headless only), do not publish anything, do not play audio. Finish in about 10 minutes.

## The problem
Men 40 to 65 tap a YouTube ad on their phone and land on this quiz. 43 of the last 51 stayed at least 3 seconds, read the screen and left. Only 5 answered the first question. The page loads fast and the buttons work. The screen just looks unrelated to the ad they were watching (`current-phone.jpg`, `current-sideways.jpg`). The ad shows Dan talking in a red news studio about "The Frog Study", or in a kitchen, and promises a personalized plan or a free video. The page opens on plain text and a picture of eggs.

## The idea (fixed)
The quiz picks up where the ad left off: a still from the ad he just watched, that ad's promise as the headline, then question 1 with big answers. He must see the whole thing, both answers included, without scrolling.

## Locked wording. Do not change, add or cut a word. Use curly apostrophes as written.
Four versions, chosen by `?ad=`:
| ad | picture | headline | line |
|---|---|---|---|
| frog | assets/gat-quiz-frog.jpg | Fight Back With A Plan Built For You | Answer 4 quick questions and get your personalized plan to boost your T. |
| lowfat | assets/gat-quiz-lowfat.jpg | Get Your Personalized Plan To Boost Your T | Answer 4 quick questions. It takes about 30 seconds. |
| plan | assets/gat-quiz-kitchen.jpg | (same as lowfat) | (same as lowfat) |
| video | assets/gat-quiz-white.jpg | Answer 4 Quick Questions And Your Free Video Starts | I’ll show you the food swaps that naturally boost your T. |

Progress label: `Question 1 of 4`. Questions, in order:
1. Are you over 40 and want to lose belly fat and build muscle? (Yes, No)
2. If a few simple food swaps could naturally increase your T, would you try them? (Yes, No, Not Sure)
3. If there was a way to get your energy and drive back without spending more time in the gym, would that interest you? (Yes, No, Not Sure)
4. Would you like to learn the science-based ways to naturally boost your T? (Yes, No, Not Sure)
Only on `video`, a plain text link under the answers: `Came for the video? Watch it now.`
Header: logo (assets/logo.svg) and a menu icon. No other words on the screen.

## Look
Same family as the page that follows (`video-page-phone.jpg`): dark green #172322, white, orange #ed811d buttons with the darker #b85a14 bottom edge, gold #e3c481, Archivo. The ads show this quiz on a phone as a light panel with the question in bold dark type and big orange answer buttons, so keep that part recognizable. No pill badges, chips, icons, gradients on text, fake countdowns or testimonials. The audience is older: nothing under 15px, high contrast, buttons at least 52px tall.

## Must hold
- Upright: 390x664, 390x797, 412x700, 375x548, 320x568. Sideways: 750x390, 832x428, 667x331. Computer: 1200x750. On every one, the headline, the question and every answer (three of them on questions 2 to 4) are fully visible without scrolling and nothing overlaps. Dan’s face is never cropped.
- The answers stay in the same place from question to question, so his thumb does not have to move.
- Sideways: he was watching YouTube full screen. Use the width.
- Plain HTML, CSS and a little JavaScript in ONE file: `index.html`. Google Fonts Archivo is the only outside request. After question 4 just show the text `Next: the video page` in the light panel.

## Deliver
`index.html`, plus headless screenshots in `shots/` for frog and video at 390x664, 375x548 and 750x390 (question 1) and frog at 390x664 on question 3. Look at your own screenshots, name the weakest thing in the design, fix it, and shoot again. End with a five-line note in `NOTE.md`: the main design decision and one idea nobody asked for that you would add (describe it, do not build it).
