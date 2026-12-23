"""Regression cases: an empty burned layer must not hide an overflowing sidecar;
known graphic glyphs must not hide unrelated subtitles or trust stale source assets.
"""
import hashlib,json,pathlib,subprocess,sys,tempfile,unittest
import numpy as np
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[3]))
from _shared.deliver.checks import captions as C
from _shared.deliver.formats import CAPTION_GRAPHIC_INK

class CaptionLayers(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.d=pathlib.Path(self.tmp.name)
        self.ass=self.d/'empty.ass';self.ass.write_text('[Script Info]\nScriptType: v4.00+\n[Events]\n')
        self.srt=self.d/'captions.srt'
    def tearDown(self):self.tmp.cleanup()
    def runtime(self,end):
        self.srt.write_text('1\n00:00:00,000 --> '+end+'\nComplete words.\n')
        return C.within_runtime('captions:within_runtime',dict(vdur=5),dict(tolerance_s=.1),dict(captions_ass=str(self.ass),srt=str(self.srt)),'','')
    def test_empty_burned_layer_does_not_hide_overflowing_sidecar(self):
        self.assertIs(self.runtime('00:00:07,000').ok,False)
    def test_empty_burned_layer_and_valid_sidecar_pass(self):
        row=self.runtime('00:00:04,900');self.assertIs(row.ok,True);self.assertEqual(row.value['cues'],1)
    def test_both_files_empty_fail_instead_of_crash(self):
        self.srt.write_text('');row=C.within_runtime('x',dict(vdur=5),{},dict(captions_ass=str(self.ass),srt=str(self.srt)),'','');self.assertIs(row.ok,False)
    def reference(self):
        mov=self.d/'graphic.mov';rgba=np.zeros((64,128,4),np.uint8)
        rgba[8:15,12:70,:]=255
        subprocess.run([C.C.FF,'-v','error','-y','-f','rawvideo','-pix_fmt','rgba','-s','128x64','-r','1','-i','-','-c:v','qtrle',str(mov)],input=rgba.tobytes()*2,check=True)
        return mov,hashlib.sha256(mov.read_bytes()).hexdigest()
    def test_verified_graphic_ink_cannot_hide_unrelated_white_subtitle(self):
        mov,fingerprint=self.reference();actual=np.zeros((64,128),np.uint8)
        actual[8:15,12:70]=255;actual[44:51,20:110]=255
        plan=dict(graphic_regions=[dict(caption_role='instructional_graphic',beat=[0,2],mov=str(mov),mov_sha256=fingerprint)])
        ink=C._graphic_white_ink(plan,.5,(0,0,128,64),actual,{},cfg=CAPTION_GRAPHIC_INK)
        self.assertTrue(ink[10,30]);self.assertFalse(ink[46,30]);self.assertEqual(int(((actual>225)&~ink).sum()),7*90)
    def test_changed_source_fingerprint_refuses_exclusion(self):
        mov,_=self.reference();plan=dict(graphic_regions=[dict(caption_role='instructional_graphic',beat=[0,2],mov=str(mov),mov_sha256='stale')])
        with self.assertRaisesRegex(ValueError,'fingerprint changed'):C._graphic_white_ink(plan,.5,(0,0,128,64),np.zeros((64,128),np.uint8),{},cfg=CAPTION_GRAPHIC_INK)

if __name__=='__main__':unittest.main()
