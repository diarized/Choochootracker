import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


LAUNCHER = Path(__file__).resolve().parents[1] / "packaging" / "nextui" / "launch.sh"
PADS = {
    "TrimUI": "030003f05e0400008e02000014010000",
    "H700": "19000000010000000100000000016e01",
}


class NextUILauncherTest(unittest.TestCase):
    def mappings(self, inherited=None):
        with tempfile.TemporaryDirectory() as tmp:
            shutil.copy(LAUNCHER, tmp)
            app = Path(tmp) / "choochootracker.aarch64"
            app.write_text('#!/bin/sh\nprintf "%s" "$SDL_GAMECONTROLLERCONFIG" > mappings\n')
            app.chmod(0o755)
            env = {k: v for k, v in os.environ.items()
                   if k not in ("SDL_GAMECONTROLLERCONFIG", "LOGS_PATH")}
            if inherited:
                env["SDL_GAMECONTROLLERCONFIG"] = inherited
            subprocess.run(["sh", str(Path(tmp) / "launch.sh")], env=env, check=True)
            return (Path(tmp) / "mappings").read_text().splitlines()

    def test_printed_a_and_b_match_sdl_names(self):
        # Both pads report printed B as raw button 0 and printed A as button 1.
        lines = {line.split(",")[0]: line.split(",") for line in self.mappings()}
        for pad, guid in PADS.items():
            with self.subTest(pad=pad):
                self.assertIn(guid, lines)
                for field in ("a:b1", "b:b0", "x:b3", "y:b2", "platform:Linux"):
                    self.assertIn(field, lines[guid])

    def test_inherited_mappings_are_kept(self):
        self.assertEqual(self.mappings("other,Pad,a:b0,"), ["other,Pad,a:b0,"] + self.mappings())


if __name__ == "__main__":
    unittest.main()
