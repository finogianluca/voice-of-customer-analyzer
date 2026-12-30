import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import prioritize_roadmap as roadmap


class PriorityTest(unittest.TestCase):
    def test_only_successful_scores_contribute_to_reach(self):
        valid = {"severity": "High", "roadmap_relevance": "High"}
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder) / "feedback.json"
            target = Path(folder) / "ranking.csv"
            with patch.multiple(roadmap, INPUT_PATH=source, OUTPUT_PATH=target):
                def score(analyses):
                    source.write_text(json.dumps([
                        {"product_area": "Dashboard", "analysis": a} for a in analyses
                    ]))
                    roadmap.main()
                    return target.read_text()

                self.assertEqual(score([valid]), score([valid, {"error": "timeout"}, {}]))
                with self.assertRaisesRegex(ValueError, "No valid"):
                    score([{"error": "timeout"}])
