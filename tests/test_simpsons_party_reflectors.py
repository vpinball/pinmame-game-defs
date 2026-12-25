import copy
import hashlib
import json
import os
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
import curate_simpsons_party as curator
import simpsons_party_reflectors as reflectors


class ReflectorTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(curator.REFLECTORS_PATH.read_text(encoding='utf-8'))
        self.records = {record['placement']: record for record in self.data['records']}

    def test_photographs_do_not_hold_the_recorded_places(self):
        reflectors.verify(self.data)
        measured = {name: record['measured']['offset'] for name, record in self.records.items() if 'measured' in record}
        self.assertEqual({'spot-primitive24', 'spot-primitive98', 'spot-primitive108', 'spot-primitive116'}, set(measured))
        for name in ('spot-primitive24', 'spot-primitive98'):
            self.assertGreater(min(measured[name]), .035)
        for name in ('spot-primitive108', 'spot-primitive116'):
            self.assertLess(max(measured[name]), .02)
        necks = [view['xy'][1][0] for view in self.records['spot-primitive24']['single_views']]
        self.assertEqual((.76, .806), (min(necks), max(necks)))
        by_name = {view['point']: view['xy'][1] for view in self.records['spot-primitive98']['single_views']}
        bounds = self.data['table_bounds']
        for name, xy in by_name.items():
            point = self.records['spot-primitive98']['measured']['points'][name]
            self.assertLess(max(abs(point[i] / bounds[i] - xy[i]) for i in (0, 1)), .0055)

    def test_every_reflector_is_observed_where_it_was_recorded(self):
        placed = {p['id'].removeprefix('gi.string-1.emitter.'): p for p in curator.gi_outputs()[0]['spatial']['placements']}
        self.assertEqual(5, len(self.records))
        for name, record in self.records.items():
            self.assertEqual('observed', placed[name]['provenance']['status'])
            self.assertIn(curator.REFLECTORS_SOURCE, placed[name]['provenance']['source_refs'])
            self.assertEqual(record['recorded_xy'], [placed[name]['x'], placed[name]['y']])
            self.assertTrue(record['finding'] and record['resolution_path'])

    def test_changed_readings_are_rejected(self):
        for change in ('reading', 'single_view', 'camera', 'format'):
            with self.subTest(change=change):
                data = copy.deepcopy(self.data)
                record = data['records'][0]
                if change == 'reading':
                    record['readings']['bulb'][0]['pixel'][0] += 20
                elif change == 'single_view':
                    record['single_views'][0]['pixel'][0] += 20
                elif change == 'camera':
                    data['cameras']['15408-5']['world_to_image_matrix'][0][3] += 5000
                else:
                    data['format'] = 'other'
                with self.assertRaises(ValueError):
                    reflectors.verify(data)

    @unittest.skipUnless(os.environ.get('PINMAME_REVIEW_ARTIFACTS_ROOT'), 'optional retained photos not configured')
    def test_exact_photographs(self):
        root = Path(os.environ['PINMAME_REVIEW_ARTIFACTS_ROOT'])
        self.assertEqual(set(self.data['cameras']), {item['photo'] for item in self.data['photo_sources']})
        for item in self.data['photo_sources']:
            self.assertEqual(item['sha256'], hashlib.sha256((root / item['path']).read_bytes()).hexdigest(), item['path'])


if __name__ == '__main__':
    unittest.main()
