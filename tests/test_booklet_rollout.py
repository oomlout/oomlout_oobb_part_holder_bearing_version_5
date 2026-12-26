"""Catalogue-wide checks for published books and editable print projects."""
from collections import Counter
import csv
import fitz
import hashlib
import json
from pathlib import Path
import unittest
import yaml
import catalogue

ROOT = Path(__file__).resolve().parents[1]


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class RolloutTests(unittest.TestCase):
    def test_every_book_reconciles_the_existing_physical_bom_and_steps(self):
        for folder, part in catalogue.records():
            with self.subTest(part=folder.name):
                book = folder / 'assembly'
                data = json.loads((book/'assembly_manifest.json').read_bytes())
                source = json.loads((folder/'assembly.json').read_bytes())
                expected = {r['key']: r['quantity'] for r in source['bom'] if r['kind'] in ('Print', 'Hardware') or r['key'] == 'coupler'}
                self.assertEqual({key: item['quantity'] for key, item in data['parts'].items()}, expected)
                introduced = Counter()
                for step in data['steps']:
                    self.assertLessEqual(len(step['loose_parts']), 4)
                    introduced.update(step['loose_parts'])
                self.assertEqual(introduced, Counter(expected))
                self.assertEqual(data['physical_item_count'], sum(expected.values()))
                self.assertEqual(data['source_sha256'], digest(folder/'3dpr.stl'))
                for name, expected_hash in data['source_hashes'].items():
                    self.assertEqual(digest(ROOT/name), expected_hash, name)
                self.assertEqual(data['book']['viewer_start'], 'page-01')
                self.assertEqual([p['kind'] for p in data['book_pages'][:4]], ['cover','details','parts','instructions'])
                self.assertEqual(len(data['book_pages']) % 4, 0)
                self.assertEqual(data['book_pages'][-1]['kind'], 'back')
                for key, item in data['parts'].items():
                    if key in data['printed_keys']:
                        self.assertNotIn('short_url', item)
                        self.assertNotIn('md5_6_alpha', item)
                    else:
                        self.assertEqual(item['md5'], hashlib.md5(item['id'].encode()).hexdigest())
                        self.assertEqual(item['short_url'], 'https://oom.lt/a/' + item['md5_6_alpha'])
                result = json.loads((book/'validation.json').read_bytes())
                self.assertEqual(result['pdf_sha256'], digest(book/'assembly_instructions.pdf'))
                self.assertEqual(result['html_sha256'], digest(book/'assembly_instructions.html'))
                for n in range(1, len(data['steps'])+1):
                    self.assertTrue((book/'cards'/f'step_{n:02d}.png').is_file())
                    self.assertTrue((book/'thumbnails'/f'step_{n:02d}.png').is_file())

    def test_numbered_pieces_match_steps_files_and_links(self):
        for folder, _ in catalogue.records():
            with self.subTest(part=folder.name):
                book = folder / 'assembly'
                data = json.loads((book / 'assembly_manifest.json').read_bytes())
                refs = []
                for key in data['printed_keys']:
                    item = data['parts'][key]
                    self.assertEqual(len(item['pieces']), item['quantity'])
                    consumed = []
                    for step in data['steps']:
                        selected = step['pieces'].get(key, [])
                        self.assertEqual(len(selected), step['loose_parts'].get(key, 0))
                        consumed.extend(selected)
                    self.assertEqual(consumed, item['pieces'])
                    refs.extend(consumed)
                self.assertEqual(sorted(r['index'] for r in refs), list(range(1, len(refs)+1)))
                with (book / 'parts.csv').open(encoding='utf-8', newline='') as stream:
                    ids = {row['identity']: row['identity_source'] for row in csv.DictReader(stream)}
                with fitz.open(book / 'assembly_instructions.pdf') as pdf:
                    links = [{link.get('uri') for link in page.get_links()} for page in pdf]
                for ref in refs:
                    leaf = ROOT / 'parts' / ref['id']
                    self.assertEqual(ids[ref['id']], ref['url'])
                    self.assertIn(ref['url'], links[2])
                    self.assertIn(ref['url'], set.union(*links[3:]))
                    self.assertTrue((leaf / 'README.md').is_file())
                    if leaf != folder:
                        row = yaml.safe_load((leaf / 'piece.yaml').read_bytes())
                        self.assertEqual(row['source_sha256'], digest(ROOT / row['source']))
                        self.assertEqual(row['stl_sha256'], digest(leaf / '3dpr.stl'))

    def test_print_projects_cover_all_parts_and_each_plate_was_sliced(self):
        parts = {folder.name for folder,_ in catalogue.records()}
        indexes = [ROOT/'output/main/plates.yaml', *(ROOT/'parts'/part/'plates.yaml' for part in sorted(parts))]
        main = yaml.safe_load(indexes[0].read_bytes())
        self.assertEqual({p['part_id'] for f in main['files'] for p in f['plates']}, parts)
        for index in indexes:
            with self.subTest(index=index):
                data = yaml.safe_load(index.read_bytes())
                self.assertEqual(len(data['files']), len(data['slice_validation']))
                for volume, report in zip(data['files'], data['slice_validation'], strict=True):
                    self.assertLessEqual(len(volume['plates']), 9)
                    self.assertEqual(volume['sha256'], digest(index.parent/volume['file']))
                    self.assertEqual(volume['sha256'], report['sha256'])
                    self.assertEqual(len(volume['plates']), len(report['plates']))
                    for plate in report['plates']:
                        self.assertFalse(plate['warnings'])
                        self.assertGreater(plate['gcode_bytes'], 0)


if __name__ == '__main__': unittest.main()
