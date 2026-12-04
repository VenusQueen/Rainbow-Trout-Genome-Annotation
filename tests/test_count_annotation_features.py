import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from count_annotation_features import count_features

class FeatureTests(unittest.TestCase):
    def test_exact_labels_and_fasta_stop(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "toy.gff3"
            path.write_text("##gff-version 3\nchr1\tsrc\tgene\t1\t5\t.\t+\t.\tID=g1\nchr1\tsrc\texon\t1\t5\t.\t+\t.\tParent=g1\n##FASTA\n>chr1\nACGTA\n")
            self.assertEqual(count_features(path), {"gene": 1, "exon": 1})

    def test_invalid_row(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "bad.gff"
            path.write_text("not a GFF row\n")
            with self.assertRaises(ValueError):
                count_features(path)

if __name__ == "__main__":
    unittest.main()
