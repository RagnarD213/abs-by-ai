"""Regression checks for full-screen portrayals, mixed shots and Joint Vigor fine print."""
import itertools
import unittest
from scene_disclosure import for_scene, filter_for_scene, font_size, scene_text, TEXT


class SceneDisclosure(unittest.TestCase):
    def test_finished_composition(self):
        for person, risk, full, generated, live in itertools.product((False, True), repeat=5):
            assessment = dict(generated_person=person, could_be_mistaken_for_real=risk,
                              full_screen=full, entirely_ai_generated=generated,
                              live_presenter=live, motion=True)
            expected = person and risk and full and generated and not live
            with self.subTest(**assessment):
                self.assertEqual(for_scene(**assessment), TEXT if expected else None)
                self.assertEqual(filter_for_scene(**assessment) == 'null', not expected)

    def test_comparisons_and_insets(self):
        self.assertIsNone(scene_text(live_presenter=True, motion=True))
        self.assertIsNone(scene_text(image_count=2))
        risk = dict(generated_person=True, could_be_mistaken_for_real=True)
        self.assertIsNone(for_scene(**risk))
        self.assertIsNone(for_scene(**risk, full_screen=False, entirely_ai_generated=True))
        self.assertIsNone(for_scene(**risk, full_screen=True, entirely_ai_generated=False))

    def test_full_screen(self):
        args = dict(generated_person=True, could_be_mistaken_for_real=True,
                    full_screen=True, entirely_ai_generated=True)
        self.assertEqual(for_scene(**args), 'Dramatization - AI-generated image')
        self.assertEqual(for_scene(motion=True, **args), 'Dramatization - AI-generated animation')
        self.assertEqual(font_size(1920, 1080), 21)
        self.assertEqual(font_size(1080, 1920), 32)
        filt = filter_for_scene(**args)
        for part in ('Montserrat-SemiBold.ttf', '0xC8CDD1', '(w-text_w)/2', 'shadowy=1'):
            self.assertIn(part, filt)


if __name__ == '__main__':
    unittest.main()
