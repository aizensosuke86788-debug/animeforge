import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.animegen.pipeline import STAGES, shot_plan


def test_four_fused_stages():
    assert [s[0] for s in STAGES] == ["generate", "restore", "clean", "smooth"]


def test_shot_plan():
    plan = shot_plan("Hashirama vs Naruto", 8)
    assert "8 shots" in plan
    assert "Shot 8" in plan
