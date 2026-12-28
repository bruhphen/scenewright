import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import scenewright


class TestBuildScript(unittest.TestCase):
    def test_durations_add_up_to_runtime(self):
        script = scenewright.build_script("Titanic", "documentary", 3, 8, [])
        total = sum(s["duration_seconds"] for s in script["scenes"])
        self.assertEqual(total, 180)
        self.assertEqual(script["runtime_seconds"], 180)

    def test_scene_starts_are_contiguous(self):
        script = scenewright.build_script("Titanic", "documentary", 1, 6, [])
        expected = 0
        for scene in script["scenes"]:
            self.assertEqual(scene["start_seconds"], expected)
            expected += scene["duration_seconds"]
        self.assertEqual(expected, 60)

    def test_first_scene_is_hook_last_is_resolution(self):
        script = scenewright.build_script("Anything", "drama", 2, 8, [])
        self.assertEqual(script["scenes"][0]["beat"], "Hook")
        self.assertEqual(script["scenes"][-1]["beat"], "Resolution")

    def test_too_few_scenes_rejected(self):
        with self.assertRaises(ValueError):
            scenewright.build_script("X", "drama", 1, 2, [])

    def test_slugify(self):
        self.assertEqual(scenewright.slugify("The Sinking of the Titanic!"),
                         "the-sinking-of-the-titanic")

    def test_markdown_mentions_every_scene(self):
        script = scenewright.build_script("Titanic", "history", 3, 8,
                                          ["Captain Smith"])
        md = scenewright.to_markdown(script)
        for scene in script["scenes"]:
            self.assertIn("Scene %d" % scene["scene"], md)
        self.assertIn("Captain Smith", md)

    def test_cli_writes_both_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            code = scenewright.main(
                ["The sinking of the Titanic", "--minutes", "1",
                 "--scenes", "6", "--out", tmp])
            self.assertEqual(code, 0)
            with open(os.path.join(tmp, "script.json"),
                      encoding="utf-8") as fh:
                data = json.load(fh)
            self.assertEqual(len(data["scenes"]), 6)
            self.assertTrue(os.path.exists(os.path.join(tmp, "script.md")))


if __name__ == "__main__":
    unittest.main()
