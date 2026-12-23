  /* ---------------- quiz answers -> short plan (2026-12-23) ----------------
     Answers live only in this browser tab (sessionStorage). They are never sent to analytics.
     Wording comes from the sales video, the sales letter and the approved ads. */
  var PLAN = {
    title: { y: 'Your Plan To Lose Belly Fat And Build Muscle After 40', n: 'Your Plan To Naturally Boost Your T' },
    said1: {
      y: ['You told me you’re ', 'over 40 and want to lose belly fat and build muscle', '. '],
      n: ['You told me ', 'losing belly fat and building muscle after 40', ' isn’t your goal right now. ']
    },
    said2: {
      y: ['You’d ', 'try a few simple food swaps', ', '],
      n: ['You’re ', 'not sold on food swaps', ' yet, '],
      s: ['You’re ', 'not sure about food swaps', ' yet, ']
    },
    said3: {
      y: ['and you want ', 'your energy and drive back without more time in the gym', '.'],
      n: ['and ', 'your energy and drive', ' aren’t what you’re worried about.'],
      s: ['and you’re ', 'not sure you need more energy and drive', '.']
    },
    eggs: {
      y: ['Make Your First Swap Tomorrow Morning', 'Stop throwing out the yolks. Eat whole eggs instead of egg whites. Then add one more swap every day.'],
      n: ['Start With Just One Swap', 'Same breakfast, one change. Stop throwing out the yolks and eat the whole egg.'],
      s: ['Try One Swap For A Week', 'Eat whole eggs instead of egg whites this week. Then decide on the rest.']
    },
    focus: {
      y: ['Cut Back On The Shakes And Bars', 'If you’re trying to lose your gut, you’ve probably loaded up on protein. I’ll show you what to put back on your plate instead.'],
      n: ['Stop Cooking With Butter', 'Cook the same dinner in a different oil. And that’s the smallest swap I’ve got.']
    },
    gym: {
      y: ['Change Your Plate Before Your Workouts', 'Most of my problems came down to the foods I was eating. Eat less chicken breast and more steak before you add any gym time.'],
      n: ['Keep Your Workouts The Same', 'This plan only changes what’s on your plate. Eat less chicken breast and more steak.'],
      s: ['Try It At Dinner Tonight', 'Eat less chicken breast and more steak. I’ll show you why in the video.']
    },
    watch: {
      y: ['Watch For The One Mineral', 'Your body literally cannot make T without it. I’ll show you which foods are loaded with it.'],
      n: ['Don’t Take My Word For It', 'I put links to every one of the studies right below this video. Go and read them for yourself.'],
      s: ['Start With The Egg Study', '30 men lifted weights for 12 weeks. One group ate whole eggs. The other ate egg whites. I’ll show you what happened.']
    }
  };
  function planCode() {
    try { var c = window.sessionStorage.getItem('gat_plan') || ''; return /^[yn][yns]{3}$/.test(c) ? c : ''; } catch (e) { return ''; }
  }
  function assetBase() {
    var i = $('img[src*="gat-"]');
    return i ? i.src.replace(/[^\/]*$/, '') : '';
  }
  function el(tag, cls, text) { var n = document.createElement(tag); if (cls) n.className = cls; if (text) n.textContent = text; return n; }
  function buildPlan(code, buttonText, onClick) {
    var a = code.split(''), base = assetBase();
    var sec = el('section', 'plan ph-no-capture');
    sec.id = 'your-plan';
    var wrap = el('div', 'plan-in');
    wrap.appendChild(el('h2', '', PLAN.title[a[0]]));
    var said = el('p', 'plan-said');
    [PLAN.said1[a[0]], PLAN.said2[a[1]], PLAN.said3[a[2]]].forEach(function (s) {
      said.appendChild(document.createTextNode(s[0])); said.appendChild(el('strong', '', s[1])); said.appendChild(document.createTextNode(s[2]));
    });
    said.appendChild(document.createTextNode(' So I built this plan around your answers.'));
    wrap.appendChild(said);
    var rows = [
      [PLAN.eggs[a[1]], ['gat-food-food-egg-whites.jpg', 'Egg whites, crossed out'], ['gat-food-food-whole-eggs.jpg', 'Whole eggs']],
      a[0] === 'y' ? [PLAN.focus.y, ['gat-plan-shake-bar.jpg', 'Protein shake and protein bar, crossed out'], ['?', 'Revealed in the video']]
                   : [PLAN.focus.n, ['gat-food-food-butter.jpg', 'Butter, crossed out'], ['?', 'Revealed in the video']],
      [PLAN.gym[a[2]], ['gat-food-food-chicken.jpg', 'Chicken breast, crossed out'], ['gat-food-food-steak.jpg', 'Steak']],
      a[3] === 'y' ? [PLAN.watch.y, null, ['gat-plan-mineral.jpg', 'A blurred plate of food, revealed in the video', '?']]
                   : a[3] === 'n' ? [PLAN.watch.n, null, ['gat-plan-studies.jpg', 'A published study shown in the video']]
                   : [PLAN.watch.s, null, ['gat-plan-egg-study.jpg', 'An egg yolk from the video']]
    ];
    var ol = el('ol', 'plan-rows');
    rows.forEach(function (r) {
      var li = el('li'), pics = el('div', 'plan-pics' + (r[1] ? '' : ' one'));
      [r[1], r[2]].forEach(function (p, i) {
        if (!p) return;
        var t = el('span', 'tile ' + (i === 0 ? 'less' : 'more'));
        if (p[0] === '?') { t.className = 'tile q'; t.textContent = '?'; t.setAttribute('role', 'img'); t.setAttribute('aria-label', p[1]); }
        else {
          var im = el('img'); im.src = base + p[0]; im.alt = p[1]; im.width = 520; im.height = 520; t.appendChild(im);
          if (p[2]) { t.className += ' veil'; t.appendChild(el('b', '', p[2])); }
        }
        pics.appendChild(t);
      });
      var tx = el('div', 'plan-tx');
      tx.appendChild(el('h3', '', r[0][0])); tx.appendChild(el('p', '', r[0][1]));
      li.appendChild(pics); li.appendChild(tx); ol.appendChild(li);
    });
    wrap.appendChild(ol);
    var go = el('button', 'plan-go', buttonText); go.type = 'button';
    go.addEventListener('click', onClick);
    wrap.appendChild(go);
    sec.appendChild(wrap);
    return sec;
  }

