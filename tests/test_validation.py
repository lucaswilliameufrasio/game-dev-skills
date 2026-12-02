import json
import os
from pathlib import Path
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from validate_skills import check_skill, validate


class SkillTests(unittest.TestCase):
    def test_repository_and_exact_routing(self):
        validate()

    def test_rejects_missing_link_and_duplicate_field(self):
        with TemporaryDirectory() as directory:
            skill = Path(directory) / "game-example"
            skill.mkdir()
            path = skill / "SKILL.md"
            head = "---\nname: game-example\ndescription: Handy tool\n"
            path.write_text(head + "---\n[Guide](references/missing.md)\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "missing or escaping resource"):
                check_skill(path)
            path.write_text(head + "description: Duplicate\n---\nBody\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "duplicate description"):
                check_skill(path)


class ToolTests(unittest.TestCase):
    def setUp(self):
        scratch = TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.root = Path(scratch.name)

    def json_file(self, name, content):
        path = self.root / name
        path.write_text(json.dumps(content), encoding="utf-8")
        return path

    def run_tool(self, *args, status=0):
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts/game_tools.py"), *map(str, args)],
            capture_output=True, text=True, check=False, timeout=10,
        )
        self.assertEqual(result.returncode, status, result.stderr or result.stdout)
        return result.stdout if status != 2 else result.stderr

    def test_inventory_dependencies_and_mixed_engine_candidates(self):
        self.json_file("package.json", {"dependencies": {"three": "0.180.0"}})
        (self.root / "project.godot").touch()
        (self.root / "body.glb").write_bytes(b"example")
        (self.root / "node_modules").mkdir()
        (self.root / "node_modules/ignored.glb").touch()
        result = json.loads(self.run_tool("detect", self.root))
        self.assertEqual({row["engine"] for row in result["candidates"]}, {"threejs", "godot"})
        result = json.loads(self.run_tool("dependencies", self.root))
        self.assertEqual(result["manifests"][0]["dependencies"]["three"], "0.180.0")
        result = json.loads(self.run_tool("inventory", self.root))
        self.assertEqual([row["path"] for row in result["assets"]], ["body.glb"])

    def test_license_permissions_and_path_checks(self):
        row = {
            "id": "art", "original_url": "project-original", "author": "Example", "license": "MIT",
            "attribution": "Example, MIT", "commercial_use": True, "modification_allowed": True,
            "source_file": "art/raw.blend", "optimized_file": "art/final.glb", "modifications": ["optimized"],
        }
        path = self.json_file("license.json", {"assets": [row]})
        self.run_tool("licenses", path, "--commercial")
        row["commercial_use"] = False
        self.json_file("license.json", {"assets": [row]})
        self.assertIn("commercial use not permitted", self.run_tool("licenses", path, "--commercial", status=2))
        row["optimized_file"] = "../wrong.glb"
        self.json_file("license.json", {"assets": [row]})
        self.assertIn("project-relative", self.run_tool("licenses", path, status=2))

    def test_asset_budgets_and_unsupported_formats(self):
        png = b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR" + struct.pack(">II", 2048, 1024)
        (self.root / "texture.png").write_bytes(png)
        mesh = {"asset": {"version": "2.0"}, "accessors": [{"count": 8}, {"count": 6}], "meshes": [{"primitives": [
            {"attributes": {"POSITION": 0}, "indices": 1}, {"mode": 5, "attributes": {"POSITION": 0}},
        ]}]}
        data = json.dumps(mesh).encode()
        data += b" " * (-len(data) % 4)
        glb = struct.pack("<4sIII4s", b"glTF", 2, len(data) + 20, len(data), b"JSON") + data
        (self.root / "model.glb").write_bytes(glb)
        ktx_header = b"\xabKTX 20\xbb\r\n\x1a\n" + struct.pack("<9I", 0, 1, 1024, 256, 0, 0, 1, 1, 1)
        (self.root / "encoded.ktx2").write_bytes(ktx_header)
        output = self.run_tool("asset-budgets", self.root, "--max-texture-edge", 2048, "--max-triangles", 7, status=1)
        self.assertEqual([row["observed"] for row in json.loads(output)["results"]], [1024, 8, 2048])
        (self.root / "unsupported.fbx").touch()
        self.run_tool("asset-budgets", self.root, "--max-texture-edge", 2048, "--max-triangles", 8, status=3)

    def test_screenshot_archive_is_idempotent(self):
        source = self.root / "capture.png"
        source.write_bytes(b"test screenshot artifact contents")
        result = json.loads(self.run_tool("screenshot", source, self.root / "out", "test", "frame"))
        archived = Path(result["image"])
        timestamp = archived.stat().st_mtime_ns
        self.assertEqual(archived.read_bytes(), source.read_bytes())
        self.assertEqual(result, json.loads(self.run_tool("screenshot", source, self.root / "out", "test", "frame")))
        self.assertEqual(archived.stat().st_mtime_ns, timestamp)
        self.assertIn("safe lowercase", self.run_tool("screenshot", source, self.root / "out", "..", "frame", status=2))
        if os.name != "nt":
            (self.root / "out/escape").symlink_to(self.root, target_is_directory=True)
            self.assertIn("symlink", self.run_tool("screenshot", source, self.root / "out", "escape", "frame", status=2))

    def test_performance_units_and_absent_coverage(self):
        identity = {"tier": "low", "scenario": "wave", "metric": "frame", "statistic": "p95", "unit": "ms"}
        budgets = self.json_file("budgets.json", [{**identity, "max": 10}])
        run = {"build": "local", "evidence": "trace.json", "measurements": [{**identity, "value": 10}]}
        path = self.json_file("measurements.json", run)
        self.run_tool("performance", budgets, path)
        run["measurements"][0]["value"] = 15
        self.json_file("measurements.json", run)
        self.run_tool("performance", budgets, path, status=1)
        run["measurements"][0]["unit"] = "s"
        self.json_file("measurements.json", run)
        self.assertIn("not tested", self.run_tool("performance", budgets, path, status=3))

    def test_report_rejects_evidenceless_claims(self):
        row = {"gate": "visual-consistency", "status": "verified pass", "required": True}
        report = {"build": "local", "context": "synthetic validation input", "results": [row]}
        path = self.json_file("report.json", report)
        self.assertIn("missing expected", self.run_tool("report", path, status=2))
        row.update(expected="sample", observed="sample", repro="sample", evidence="sample.png")
        self.json_file("report.json", report)
        output = self.run_tool("report", path)
        self.assertIn("evidence: sample.png", output)
        self.assertIn("Status: not tested; no result supplied.", output)
