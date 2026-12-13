import unittest
from field_capture_sequence_wrap import run
fixture = {'sequence': [254, 255, 0, 2, 2], 'modulus': 256}
class DomainTests(unittest.TestCase):
    def test_domain_result(self):
        self.assertEqual(run(fixture), {'non_unit_steps': [{'position': 3, 'delta': 2, 'duplicate': False}, {'position': 4, 'delta': 0, 'duplicate': True}]})
    def test_boundary(self):
        self.assertEqual(run({'sequence': [], 'modulus': 4}), {'non_unit_steps': []})
