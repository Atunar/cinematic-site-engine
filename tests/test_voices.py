"""Markup checks for engine.voices() (the review slider).

Run from the repo root:  python3 -m unittest discover -s tests -v
Set ENGINE_DIR to test a different copy of engine/ (e.g. an older release).
"""
import os
import re
import sys
import unittest
from html import unescape

ENGINE_DIR = os.environ.get('ENGINE_DIR', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine'))
sys.path.insert(0, os.path.abspath(ENGINE_DIR))
import engine  # noqa: E402

REVIEWS = [
    ('Fixed our leak the same afternoon.', 'A. Example', 'Google'),
    ('Clear quote, no surprises.', 'B. Example', 'Google'),
    ('Friendly and on time.', 'C. Example', 'Facebook'),
]


def render(lang, items=REVIEWS):
    engine.S.clear()
    engine.S.update(lang=lang)
    return engine.voices(items, 'Reviews')


def dots(html):
    return re.findall(r'<button\b[^>]*>', html.split('class="v-dots"', 1)[1])


def attr(tag, name):
    m = re.search(r'\b' + name + r'="([^"]*)"', tag)
    return unescape(m.group(1)) if m else None


class VoicesDots(unittest.TestCase):
    def test_labels_are_descriptive_not_bare_numbers(self):
        labels = [attr(b, 'aria-label') for b in dots(render('en'))]
        self.assertEqual(labels, ['Show review 1 of 3', 'Show review 2 of 3', 'Show review 3 of 3'])

    def test_labels_follow_site_language(self):
        self.assertEqual(attr(dots(render('fr'))[1], 'aria-label'), "Afficher l'avis 2 sur 3")
        self.assertEqual(attr(dots(render('es'))[2], 'aria-label'), 'Mostrar reseña 3 de 3')

    def test_dots_are_plain_buttons(self):
        # without type="button" a slider placed inside a <form> would submit it
        for b in dots(render('en')):
            self.assertEqual(attr(b, 'type'), 'button')

    def test_first_dot_is_current_before_js_runs(self):
        current = [attr(b, 'aria-current') for b in dots(render('en'))]
        self.assertEqual(current, ['true', 'false', 'false'])

    def test_dot_group_is_named(self):
        html = render('fr')
        m = re.search(r'<div class="v-dots"([^>]*)>', html)
        self.assertEqual(attr(m.group(1), 'role'), 'group')
        self.assertEqual(attr(m.group(1), 'aria-label'), 'Avis')

    def test_single_review_has_no_dots_or_empty_group(self):
        html = render('en', REVIEWS[:1])
        self.assertNotIn('<button', html)
        self.assertNotIn('role="group"', html)

    def test_every_language_has_the_new_strings(self):
        for lang, strings in engine.T.items():
            self.assertIn('{n}', strings.get('show_review', ''), lang)
            self.assertIn('{total}', strings.get('show_review', ''), lang)
            self.assertTrue(strings.get('reviews'), lang)


if __name__ == '__main__':
    unittest.main()
