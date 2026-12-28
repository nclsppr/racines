"""Contrôles de la copie de partage, sans écrire de fichiers."""
from datetime import date
import unittest

from partage import MASK, POINTER, SOURCE, blocks, filtered, old_enough, private


DAY = date(2026, 12, 28)
SAMPLE = """0 HEAD
1 SOUR privé
0 @I3@ INDI
1 RESN privacy
1 NAME Marc /Secret/
1 DEAT
2 DATE 12 MAY 2020
1 FAMS @F11@
0 @I7@ INDI
1 NAME Georges /Public/
1 BAPM
2 DATE 28 DEC 1911
2 SOUR @SA@
1 ASSO @I3@
2 RELA Secret
1 NOTE Secret
2 CONC secret@example.fr
1 FAMS @F11@
0 @I11@ INDI
1 NAME Paul /Secret/
1 BIRT
2 DATE 29 DEC 1911
1 FAMC @F11@
2 STAT challenged
0 @F11@ FAM
1 HUSB @I7@
1 WIFE @I3@
1 CHIL @I11@
1 MARR
2 DATE 1 MAR 1977
2 PLAC Secret
2 SOUR @SB@
0 @SA@ SOUR
1 TITL Secret
0 @SB@ SOUR
1 TITL Secret
0 TRLR""".splitlines()


class SharingTest(unittest.TestCase):
    def test_mask(self):
        lines, stats = filtered(SAMPLE, DAY)
        self.assertEqual(stats, (3, 2, 1, 1, 1))
        for word in ('Secret', 'secret', '1977', '2020', '@SB@', '@I11@'):
            self.assertNotIn(word, '\n'.join(lines))
        self.assertEqual(lines.count(MASK), 2)
        self.assertIn('2 STAT challenged', lines)

    def test_unknown_reference(self):
        for pointer in ('1 FAMS @F11@', '1 HUSB @I7@', '2 SOUR @SA@'):
            with self.subTest(pointer=pointer), self.assertRaises(ValueError):
                filtered([line.replace(pointer, pointer[:-1]+'99@') for line in SAMPLE], DAY)

    def test_dates(self):
        for value in ('ABT 1908', 'AFT 1651', 'BET 1900 AND 1913', '1911', '31 FEB 1790'):
            self.assertFalse(old_enough(value, DAY))
        self.assertTrue(old_enough('BEF 1800', DAY))
        self.assertTrue(private([['1 NAME Secret']], DAY))
        self.assertTrue(private([['1 RESN privacy'], ['1 BIRT', '2 DATE 1500']], DAY))
        self.assertFalse(private([['1 BURI', '2 DATE 2021']], DAY))

    def test_export(self):
        original = SOURCE.read_text(encoding='utf-8-sig').splitlines()
        shared, _ = filtered(original, DAY)
        def individuals(lines):
            return [b for b in blocks(lines, '0') if b[0].endswith(' INDI')]
        before, after = individuals(original), individuals(shared)
        self.assertEqual(len(before), len(after))
        for source, copy in zip(before, after):
            if '1 RESN privacy' in source:
                self.assertIn(MASK, copy)
            if MASK in copy:
                self.assertTrue(all(POINTER.fullmatch(s) or s in {MASK, '2 STAT challenged'}
                                    for s in copy[1:]))
            self.assertEqual('2 STAT challenged' in source, '2 STAT challenged' in copy)


if __name__ == '__main__':
    unittest.main()
