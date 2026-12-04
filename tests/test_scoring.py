import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'src'))
from saad.scoring import cosine, audio_score, text_margin, standardize, fuse

class TestScoring(unittest.TestCase):
    def test_cosine(self):
        self.assertAlmostEqual(cosine([1,0],[1,0]),1)
        self.assertAlmostEqual(cosine([1,0],[0,1]),0)
    def test_anomaly_orientation(self):
        self.assertLess(audio_score([1,0],[[1,0]]),audio_score([0,1],[[1,0]]))
        self.assertLess(text_margin([1,0],[1,0],[0,1]),text_margin([0,1],[1,0],[0,1]))
    def test_bad_inputs(self):
        for a,b in [([],[]),([1],[1,2]),([0,0],[1,0]),([float('nan')],[1])]:
            with self.assertRaises(ValueError): cosine(a,b)
        with self.assertRaises(ValueError): audio_score([1],[])
        with self.assertRaises(ValueError): standardize(1,0,0)
        with self.assertRaises(ValueError): fuse(1,2,2)
    def test_fusion(self):
        self.assertAlmostEqual(fuse(standardize(3,1,2),3,.25),1.5)
