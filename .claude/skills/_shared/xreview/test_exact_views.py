"""Synthetic transport records. No actual reviewer, fixture or export can be cleared by these tests."""
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import exact_views as ev
import xreview as x

class Coverage(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name).resolve()
        self.parts = [{'part':'view-%04d.mp4'%i,'duration':2.0} for i in range(2)]
        self.pages = ev.Pages(self.folder,{'parts':self.parts})
    def metadata(self,n):
        return dict(tool='video_understanding.get_metadata',
                    arguments={'path':str(self.folder/self.parts[n]['part'])},
                    result={'structured_content':dict(duration_seconds=2.,has_audio=True,source_ref=str(n))})
    def view(self,n,cursor=None,terminal=False):
        args = dict(source_ref=str(n),modalities=['frames','audio'],fps=2,resolution=160,cursor=cursor)
        h = dict(window_seconds=[0.,2.],frame_count=2,has_audio=True,
                 audio_status='present' if terminal else 'pending', next_cursor=None if terminal else 'p2')
        media = [dict(type='text',text=json.dumps(h)),dict(type='image'),dict(type='image')]
        if terminal:
            media.append(dict(type='audio'))
        return dict(tool='video_understanding.video_view',arguments=args,result=dict(content=media))
    def events(self):
        return [it for n in range(2) for it in (self.metadata(n),self.view(n),self.view(n,'p2',True))]
    def run_events(self,events):
        stream = [dict(type='item.completed',item=dict(it,type='mcp_tool_call',status='completed')) for it in events]
        stream.append(dict(type='item.completed',item=dict(type='agent_message',text='{}')))
        rec={'clip':'clip.mp4'}
        x.response('astra',io.StringIO('\n'.join(map(json.dumps,stream))),rec,self.pages)
        return rec
    def test_full_media(self):
        result=self.run_events(self.events())
        self.assertEqual(list(result['exact_pages']),[p['part'] for p in self.parts])
        self.assertEqual(result['exact_pages']['view-0001.mp4'],{'audio':1,'images':4,'pages':2})
    def test_skipped_part(self):
        with self.assertRaises(ValueError):self.run_events(self.events()[:3])
    def test_no_audio(self):
        e=self.events()
        e[-1]['result']['content'].pop()
        with self.assertRaises(ValueError):self.run_events(e)
    def test_incomplete_images(self):
        e=self.events()
        e[-1]['result']['content'].pop(1)
        with self.assertRaises(ValueError):self.run_events(e)
    def test_missing_page(self):
        e=self.events()
        del e[1]
        with self.assertRaises(ValueError):self.run_events(e)
    def test_changed_settings(self):
        e=self.events()
        e[2]['arguments']['resolution']=180
        with self.assertRaises(ValueError):self.run_events(e)
    def test_missing_last_cursor(self):
        e=self.events()
        e[-1]['arguments']['cursor']='other'
        with self.assertRaises(ValueError):self.run_events(e)
    def test_unrelated_metadata(self):
        e=self.events()
        e[0]['arguments']['path']=str(self.folder.parent/self.parts[0]['part'])
        with self.assertRaises(ValueError):self.run_events(e)
    def test_bad_ref(self):
        e=self.events()
        e[-1]['arguments']['source_ref']='0'
        with self.assertRaises(ValueError):self.run_events(e)
    def test_partial_range(self):
        e=self.events()
        e[1]['arguments']['end']=1
        with self.assertRaises(ValueError):self.run_events(e)
    def test_original_check_kept(self):
        self.pages=None
        with self.assertRaisesRegex(ValueError,'Missing actual'):self.run_events(self.events())

class Input(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root=Path(tmp.name)
        self.orig=self.root/'film.mp4'
        self.orig.write_bytes(b'test source')
        self.index=self.root/'continuity.json'
        self.folder=self.root/'exact'
        self.index_data=dict(sha256=x.sha(self.orig),ranges=[])
        self.stream=[{'start_time':0,'duration':4,'codec_name':k} for k in ('h264','aac')]
        self.packets=[[(j,j,30,'SHA256:'+str(j+n*10),True) for j in range(4)] for n in (0,1)]
        self.probes={self.orig.name:(self.stream,self.packets)}
        for i in (0,1):
            p=self.root/('view-%04d.mp4'%i)
            p.write_bytes(str(i).encode())
            spec=dict(first_packet=2*i,overlap_packets=i,packets=3-i)
            self.index_data['ranges'].append(dict(part=p.name,bytes=1,sha256=x.sha(p),source_start=i*2,
                source_end=i*2+2,video=spec.copy(),audio=spec.copy()))
            self.probes[p.name]=([dict(t,duration=3-i) for t in self.stream],
                [[(a-2*i,b-2*i,*rest)for a,b,*rest in tr[2*i:2*i+3]]for tr in self.packets])
    def stage(self):
        self.index.write_text(json.dumps(self.index_data))
        with patch.object(ev,'probe',side_effect=lambda fp,p:self.probes[p.name]):
            return ev.stage(self.orig,x.sha(self.orig),self.index,self.folder,'probe',x.clone,x.sha)
    def test_all(self):
        m=self.stage()
        ev.recheck(self.folder,m,x.sha)
        (self.folder/m['parts'][1]['part']).write_bytes(b'altered')
        with self.assertRaisesRegex(ValueError,'changed review copy'):ev.recheck(self.folder,m,x.sha)
    def test_wrong_track_payload(self):
        self.probes['view-0001.mp4'][1][1][1]=(1,1,30,'SHA256:other',True)
        with self.assertRaisesRegex(ValueError,'changed payload'):self.stage()
    def test_unaligned(self):
        t=self.probes['view-0001.mp4'][1][1]
        t[:]=[(a+.015,b+.015,*rest)for a,b,*rest in t]
        with self.assertRaises(ValueError):self.stage()
    def test_missing_tail(self):
        self.index_data['ranges'].pop()
        with self.assertRaisesRegex(ValueError,'final packets'):self.stage()
    def test_wrong_video(self):
        self.orig.write_bytes(b'different')
        with self.assertRaisesRegex(ValueError,'wrong original'):self.stage()
    def test_partial_coverage(self):
        self.index_data['ranges'][1]['source_start']=2.5
        with self.assertRaisesRegex(ValueError,'timeline gap'):self.stage()

class Subranges(unittest.TestCase):
    def setUp(self):
        self.folder = Path.cwd().resolve()
        self.name = 'view-0000.mp4'
        self.pages = ev.Pages(self.folder,{'parts':[dict(part=self.name,duration=13.25)]})
        self.meta('original')

    def meta(self,ref):
        self.pages.consume(dict(tool='video_understanding.get_metadata',
                            arguments={'path':str(self.folder/self.name)},
                            result={'structured_content':dict(duration_seconds=13.25,has_audio=True,source_ref=ref)}))

    def page(self,start,end,*,audio=True,count=12,terminal=True,ref='original',resolution=160,observed=None):
        args=dict(source_ref=ref,modalities=['frames','audio'],fps=2,resolution=resolution,start=start)
        if end is not None:
            args['end']=end
        h=dict(window_seconds=observed or [start,end or 13.25],frame_count=count,has_audio=True,
               next_cursor=None if terminal else 'next',audio_status='present')
        items=[dict(type='text',text=json.dumps(h))]+[dict(type='image')]*count
        if audio:
            items.append(dict(type='audio'))
        self.pages.consume(dict(tool='video_understanding.video_view',arguments=args,result=dict(content=items)))

    def middle(self,**kwargs):
        self.page(0,6)
        self.page(5,11,**kwargs)
        self.page(10,None,count=7)

    def reject(self):
        with self.assertRaisesRegex(ValueError,'incomplete'):
            self.pages.finish()


    def small_ranges(self):
        self.pages = ev.Pages(self.folder,{'parts':[dict(part=self.name,duration=13.25)]},small=True)
        self.meta('original')
        return list(ev.playback_ranges(13.25,True))

    def test_short_pages(self):
        ranges = self.small_ranges()
        self.assertEqual(ranges, [(0,2.5),(2,4.5),(4,6.5),(6,8.5),(8,10.5),(10,12.5),(12,13.25)])
        self.assertIn('2.5-second',ev.instruction('astra',1,True))
        self.assertNotIn('2.5-second',ev.instruction('astra',1))
        for start,end in ranges:
            self.page(start,end if end!=13.25 else None,count=5 if end!=13.25 else 3)
        self.assertEqual(len(self.pages.finish()[self.name]['ranges']),7)

    def test_short_page_too_few_images(self):
        for start,end in self.small_ranges():
            self.page(start,end,count=4 if start==6 else 5)
        self.reject()

    def test_short_page_missing_audio(self):
        for start,end in self.small_ranges():
            self.page(start,end,count=5,audio=start!=2)
        self.reject()

    def test_no_mixing_page_sizes(self):
        for start,end in self.small_ranges()[:-1]:
            self.page(start,end,count=5)
        self.page(10,None,count=7)
        self.reject()

    def test_complete(self):
        self.middle()
        result=self.pages.finish()[self.name]
        self.assertEqual((result['audio'],result['images'],result['pages']),(3,31,3))
        self.assertEqual(result['ranges'][-1]['end'],13.25)

    def test_missing_window(self):
        self.page(0,6)
        self.page(10,None)
        self.reject()

    def test_wrong_window(self):
        self.middle(observed=[6,11])
        self.reject()

    def test_mixed_sources(self):
        self.meta('alternate')
        self.middle(ref='alternate')
        self.reject()

    def test_changed_settings(self):
        self.middle(resolution=180)
        self.reject()

    def test_missing_cursor(self):
        self.middle(terminal=False)
        self.reject()

    def test_missing_sound(self):
        self.middle(audio=False)
        self.reject()

    def test_missing_picture(self):
        self.middle(count=11)
        self.reject()

    def test_no_tail(self):
        self.page(0,6)
        self.page(5,11)
        self.page(10,13)
        self.reject()

    def test_alignment(self):
        self.assertEqual(list(ev.playback_ranges(6)),[(0,6)])
        self.assertEqual(list(ev.playback_ranges(11.01)),[(0,6),(5,11),(10,11.01)])
        self.assertEqual(list(ev.playback_ranges(11)),[(0,6),(5,11)])
