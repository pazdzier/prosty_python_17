import os
from pathlib import Path
import pytest

from video_18 import show_pink_floyd_tabs

def test_show_pink_floyd_tabs(monkeypatch):

    p = "/Users/piotrwarczaks/Documents/Guitar Pro Tabs"

    monkeypatch.setattr(os.path, "exists", lambda p: p)
    monkeypatch.setattr(os, "listdir", lambda p: [
        "random.txt",
        "Pink Floyd - Another Brick In The Wall Part 2 (guitar pro).gp5",
        "Pink Floyd - Wish You Were Here (guitar pro).gp5",
        "Red Hot Chili Peppers - Road Trippin (guitar pro).gp5",
    ])

    instance = show_pink_floyd_tabs()
    assert len(instance) == 2
    assert Path(instance[0]).stem == "Pink Floyd - Another Brick In The Wall Part 2 (guitar pro)"
