"""Regression for the language-aware localization loader introduced in 2.1400."""
import sys
import unittest
from pathlib import Path
import xml.etree.ElementTree as ET

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from native import MOD, build_outputs, records


class LanguageUpdateTests(unittest.TestCase):
    path = 'Thea2_Data/StreamingAssets/DataBase/DATABASE_UI_LOCALIZATION.xml'

    def build(self, library):
        data = ('<DATABASE_UI_LOCALIZATION-NO_HSH>' + library +
                '<Entry Key="UI_TEST" Val="Settings"/></' + library.split()[0].strip('<>') +
                '></DATABASE_UI_LOCALIZATION-NO_HSH>').encode()
        return build_outputs({self.path: data}, {records(self.path, data)[0]['id']: 'Opcoes'})

    def test_translation_keeps_the_library_selected_by_the_game(self):
        output = self.build('<LOC_LIBRARY-UI_EN Language="English">')
        library = list(ET.fromstring(output[MOD + 'DATABASE_UI_LOCALIZATION.xml']))[0]
        self.assertEqual((library.tag, library.get('Language')), ('LOC_LIBRARY-UI_EN', 'English'))
        self.assertEqual(library.find('Entry').get('Val'), 'Opcoes')

    def test_old_library_cannot_produce_a_silently_ignored_release(self):
        with self.assertRaisesRegex(ValueError, 'current English library'):
            self.build('<LOC_LIBRARY-UI>')


if __name__ == '__main__':
    unittest.main()
