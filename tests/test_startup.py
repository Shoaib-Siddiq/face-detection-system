import runpy
import unittest
from pathlib import Path
from unittest.mock import patch

from flask import Flask


class StartupTest(unittest.TestCase):
    def test_camera_stream_is_served_on_loopback_without_debug_mode(self):
        # Avoid opening a camera or a network port during the startup check.
        with patch("cv2.VideoCapture"), patch.object(Flask, "run") as serve:
            runpy.run_path(str(Path(__file__).resolve().parents[1] / "app.py"), run_name="__main__")
        serve.assert_called_once_with(host="127.0.0.1", port=5001, debug=False)
