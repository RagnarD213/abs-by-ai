from playwright.sync_api import sync_playwright; import h,re
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',args=['--mute-audio']); c=h.ctx(b,390,664,new=False); pg=c.new_page()
    r=pg.goto(h.QUIZ,wait_until='commit'); t=r.text(); (h.O.parent/'tests/live-quiz.html').write_text(t); print(r.status,len(t))
    live=re.search(r'<main class="c1 quiz">.*?</main>',t,re.S).group(0); mine=(h.O.parent.parent/'theme-new/templates/page.gat-quiz.liquid').read_text()
    n=lambda s:re.sub(r'\s+',' ',re.sub(r'src="[^"]*"','',s)); print('live markup equals our Dec 23 copy:',n(live)==n(mine[mine.index('<main'):mine.index('</main>')+7])); b.close()
