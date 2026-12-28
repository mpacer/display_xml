import unittest

from lxml.etree import XMLSyntaxError

from display_xml import XML


class TestXML(unittest.TestCase):
    def test_blank_input(self):
        for value in ('', b'', '  \n', b'\t'):
            with self.subTest(value=value):
                view = XML(value)
                self.assertIsNone(view.xml)
                self.assertEqual(view.text, b'')
                self.assertEqual(view._repr_html_(), '')

    def test_nonempty_document(self):
        view = XML('<root>example</root>')
        self.assertEqual(view.xml.tag, 'root')
        self.assertIn('example', view._repr_html_())

    def test_malformed_document(self):
        with self.assertRaises(XMLSyntaxError):
            XML('<root>')
