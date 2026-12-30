"""Unit tests for scripts/reading_level.py."""

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import reading_level as rl  # noqa: E402


SAMPLE_DAY = """---
day: 1
course: math-grade-4
unit: 1.1
version: 1
materials: paper
print: student page
credit: Ours
leans_on: nothing
---

# Sample day

## Teacher page

### Before class
Incomprehensible pedagogical nomenclature and administrative prerequisites should never be measured.

### The day
#### 10 min. Launch
Teacher-only explanation with polysyllabic terminology.

### At home
Parent-only explanation and answer key notes.

## Student page

### Side 1
**I can add two numbers.**

<!-- hidden comment with extraordinary polysyllabic vocabulary -->
<style>.box { font-family: sans-serif; }</style>

1. [[s01-P1-1]] {sketch}

2. Find the sum of 4 and 5. ___
"""


class ReadingLevelTests(unittest.TestCase):
    def test_count_syllables(self):
        self.assertEqual(rl.count_syllables('cat'), 1)
        self.assertEqual(rl.count_syllables('table'), 2)
        self.assertEqual(rl.count_syllables('jumped'), 1)
        self.assertEqual(rl.count_syllables('wanted'), 2)
        self.assertEqual(rl.count_syllables('boxes'), 2)
        self.assertGreaterEqual(rl.count_syllables('centimeter'), 4)
        self.assertGreaterEqual(rl.count_syllables('radio'), 3)

    def test_extract_student_text_excludes_teacher_and_answers(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / 'd001.md'
            p.write_text(SAMPLE_DAY, encoding='utf-8')
            byid = {
                's01-P1-1': {
                    'item_id': 's01-P1-1',
                    'stem': 'Count five red dots.',
                    'answer': 'IncomprehensibleAnswerKeyText',
                    'steps': '',
                    'figure': '',
                }
            }
            txt = rl.extract_student_text(p, byid)
            self.assertIn('I can add two numbers.', txt)
            self.assertIn('Count five red dots.', txt)
            self.assertIn('Find the sum of 4 and 5.', txt)
            self.assertNotIn('pedagogical', txt)
            self.assertNotIn('Parent-only', txt)
            self.assertNotIn('IncomprehensibleAnswerKeyText', txt)
            self.assertNotIn('font-family', txt)
            self.assertNotIn('hidden comment', txt)
            self.assertNotIn('{sketch}', txt)

    def test_analyze_text_simple_vs_complex(self):
        simple = rl.analyze_text('The cat sat on the mat. The dog ran fast. I see a red bug.')
        complex_txt = rl.analyze_text(
            'Constitutional interpretation requires systematic examination of historical precedents '
            'and institutional accountability across representative assemblies.'
        )
        self.assertIsNotNone(simple['fk_grade'])
        self.assertIsNotNone(complex_txt['fk_grade'])
        self.assertLess(simple['fk_grade'], 3.0)
        self.assertGreater(complex_txt['fk_grade'], 12.0)

    def test_course_band(self):
        self.assertEqual(rl.course_band('math-kindergarten')[1:], ('K-2', 2.0))
        self.assertEqual(rl.course_band('math-4')[1:], ('3-5', 5.0))
        self.assertEqual(rl.course_band('science-grade-5')[1:], ('3-5', 5.0))
        self.assertEqual(rl.course_band('science-grade-7')[1:], ('6-8', 8.0))
        self.assertEqual(rl.course_band('us-history-i')[1:], ('9-12', 12.0))
        self.assertEqual(rl.course_band('drama-and-dance-grades-k-to-2')[1:], ('K-2', 2.0))

    def test_cli_exits_zero(self):
        self.assertEqual(rl.main(['--course', 'us-history-i']), 0)
        self.assertEqual(rl.main(['--course', 'nonexistent-course']), 0)


if __name__ == '__main__':
    unittest.main()
