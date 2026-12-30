import json
import sys
import unittest
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from strength_recommendations import analyse_strengths


class StrengthTest(unittest.TestCase):
    def test_summary_serializes_at_and_below_threshold(self):
        for count, expected in [(2, False), (3, True)]:
            reviews = pd.DataFrame({
                "theme": ["Service"] * 4,
                "sentiment": ["positive"] * count + ["negative"] * (4 - count),
            })
            _, summary = analyse_strengths(reviews)
            self.assertIs(json.loads(json.dumps(summary))["strength_mode_triggered"], expected)
