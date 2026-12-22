import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

ROOT = Path(__file__).resolve().parent


class TestStops(unittest.TestCase):
    def test_example_and_invalid_latitude(self):
        source = json.loads((ROOT/"data/stops.geojson").read_text())
        with TemporaryDirectory() as directory:
            path = Path(directory)/"data/stops.geojson"
            path.parent.mkdir()
            for latitude, expected in [(40.62,0),(140.62,1)]:
                source["features"][1]["geometry"]["coordinates"][1] = latitude
                path.write_text(json.dumps(source))
                result = subprocess.run([sys.executable,str(ROOT/"check_stops.py")],
                                        cwd=directory,capture_output=True)
                self.assertEqual(result.returncode,expected)
