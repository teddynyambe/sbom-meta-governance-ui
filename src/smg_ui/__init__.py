"""Graph viewer plug-in. The daemon calls register() at start-up and serves the page at /ui/."""
from pathlib import Path

__version__ = "0.1.0"


def register(app):
    app.add_static("/ui", Path(__file__).parent / "static")
