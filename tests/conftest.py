import importlib.util
from pathlib import Path

import pytest

SOLUTIONS_DIR = Path(__file__).resolve().parent.parent / "solutions"


@pytest.fixture
def load_solution():
    """Load `Solution` from a file like `intervals/0056_merge_intervals.py`.

    Solution files start with a digit, so they can't be imported normally.
    """

    def _load(relative_path: str):
        path = SOLUTIONS_DIR / relative_path
        spec = importlib.util.spec_from_file_location(path.stem, path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module.Solution()

    return _load
