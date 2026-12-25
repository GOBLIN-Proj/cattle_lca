"""The dependency ranges are those of the other upgraded GOBLIN packages, and requirements.txt agrees with them.

Same ranges as landcover_lca 0.3.0, landcover_assignment 0.5.0 and catchment_data_api 0.1.4. The packages are installed
together, so one narrow range would hold back all the others.
"""
import os
import re
import unittest

REPO = os.environ.get("CATTLE_LCA_REPO", os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RANGES = {"pandas": ">=2.1.4,<4", "numpy": ">=1.25,<3", "sqlalchemy": ">=1.4,<3"}


def _read(name):
    with open(os.path.join(REPO, name), encoding="utf-8") as fh:
        return fh.read()


class DependenciesTestCase(unittest.TestCase):
    def test_pyproject(self):
        section = _read("pyproject.toml").split("[tool.poetry.dependencies]")[1].split("\n[")[0]
        found = dict(re.findall(r'^(\w+) = "(.+)"$', section, re.MULTILINE))
        self.assertEqual(found, dict(RANGES, python=">=3.9,<4"))

    def test_requirements_agree(self):
        lines = [line for line in _read("requirements.txt").splitlines() if line and not line.startswith("#")]
        self.assertEqual(sorted(lines), sorted(name + limits for name, limits in RANGES.items()))


if __name__ == "__main__":
    unittest.main()
