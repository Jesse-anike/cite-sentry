import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from main import check
class CiteSentryTests(unittest.TestCase):
 def test_valid_reference(self): self.assertEqual(check("Fact [S1].",{"S1":"https://example.com"})["unknown_source_ids"],[])
 def test_unknown_reference(self): self.assertEqual(check("Fact [S9].",{})["unknown_source_ids"],["S9"])
 def test_uncited_sentence(self): self.assertEqual(len(check("Fact. Other [S1].",{"S1":"https://example.com"})["uncited_sentences"]),1)
