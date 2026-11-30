"""Regenerate every pixel-art asset in ../assets.

    pip install fonttools brotli
    python tools/build.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hero  # noqa: E402
import ui  # noqa: E402

if __name__ == "__main__":
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")
    print("hero.svg:", hero.build(os.path.join(out, "hero.svg")), "bytes")
    ui.build_all()
    print("icons, headers, buttons, inventory and footer rebuilt")
