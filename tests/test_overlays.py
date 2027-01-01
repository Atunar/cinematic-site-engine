"""Markup checks for the overlays engine.page() renders (mobile menu, quote dialog, lightbox).

The keyboard behaviour itself is tested in tests/overlays.html; this checks the
attributes that behaviour relies on, in every language.
Run from the repo root:  python3 -m unittest discover -s tests -v
Set ENGINE_DIR to test a different copy of engine/ (e.g. an older release).
"""
import os
import re
import sys
import tempfile
import unittest
from html import unescape

ENGINE_DIR = os.environ.get('ENGINE_DIR', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'engine'))
sys.path.insert(0, os.path.abspath(ENGINE_DIR))
import engine  # noqa: E402

SITE = dict(
    name='Example Plumbing Co', brand_b='Example Plumbing', brand_small='Springfield', mono='EP', logo=None,
    phone='(212) 555-0199', tel='+12125550199', email='hello@example.com',
    nav=[('index.html', 'Home'), ('contact.html', 'Contact')], cta_label='Book a Plumber', drawer_label='Call us',
    footer_blurb='A fictional company.', footer_links_title='Services', footer_links=[('index.html', 'Leaks')],
    footer_big='EXAMPLE', modal_h='Book a plumber', modal_sub='Tell us what is going on.',
    form_fields=[('text', 'n', 'Name')],
)


def render(lang):
    out = tempfile.mkdtemp(prefix='cse-test-')
    engine.S.clear()
    engine.S.update(SITE, lang=lang)
    engine.OUT = out
    engine.page('index.html', 'Home', 'desc', '<p>body</p>')
    with open(os.path.join(out, 'index.html')) as f:
        return f.read()


def tag(html, pattern):
    m = re.search(pattern, html)
    return m.group(0) if m else ''


def attr(t, name):
    m = re.search(r'\b' + name + r'="([^"]*)"', t)
    return unescape(m.group(1)) if m else None


class Overlays(unittest.TestCase):
    def test_burger_controls_the_drawer(self):
        html = render('en')
        burger = tag(html, r'<button\b[^>]*class="burger"[^>]*>')
        drawer = tag(html, r'<nav\b[^>]*class="drawer"[^>]*>')
        self.assertEqual(attr(burger, 'aria-expanded'), 'false')
        self.assertEqual(attr(burger, 'type'), 'button')
        self.assertTrue(attr(drawer, 'id'), 'drawer has no id')
        self.assertEqual(attr(burger, 'aria-controls'), attr(drawer, 'id'))
        self.assertEqual(attr(drawer, 'aria-label'), 'Menu')

    def test_lightbox_is_a_named_modal_dialog(self):
        for lang, name in (('en', 'Photo'), ('fr', 'Photo'), ('es', 'Foto')):
            lb = tag(render(lang), r'<div\b[^>]*class="lightbox"[^>]*>')
            self.assertEqual(attr(lb, 'role'), 'dialog', lang)
            self.assertEqual(attr(lb, 'aria-modal'), 'true', lang)
            self.assertEqual(attr(lb, 'aria-label'), name, lang)

    def test_close_buttons_never_submit(self):
        html = render('en')
        x = tag(html, r'<button\b[^>]*class="x"[^>]*>')
        lbx = tag(html.split('class="lightbox"', 1)[1], r'<button\b[^>]*>')
        self.assertEqual(attr(x, 'type'), 'button')
        self.assertEqual(attr(lbx, 'type'), 'button')
        self.assertEqual(attr(lbx, 'aria-label'), 'Close')


if __name__ == '__main__':
    unittest.main()
