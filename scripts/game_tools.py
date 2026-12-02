"""Read local project evidence and check declared budgets without launching a game."""

import argparse
import hashlib
import json
import math
import os
from pathlib import Path
import re
import shutil
import struct
import sys
import tempfile
from urllib.parse import urlsplit

from validate_skills import DIRECTOR, read_json, require

SKIP = {".git", ".godot", ".venv", "node_modules", "target", "dist", "Library",
        "Intermediate", "Saved", "Temp", "build", "__pycache__"}
ASSETS = set(".blend .dae .fbx .obj .glb .gltf .png .jpeg .jpg .webp .ktx2 .dds .hdr "
             ".exr .tga .psd .wav .ogg .mp3 .flac .opus .ttf .otf .woff2".split())
NODE_ENGINES = {"three": "threejs", "playcanvas": "playcanvas", "phaser": "phaser"}
MANIFESTS = {"package.json", "package-lock.json", "pnpm-lock.yaml", "yarn.lock", "bun.lock",
             "bun.lockb", "Cargo.toml", "Cargo.lock", "rust-toolchain.toml", "project.godot",
             "ProjectVersion.txt", "packages-lock.json", "export_presets.cfg"}


def project_files(root):
    require(root.is_dir(), f"Not a project directory: {root}")

    def fail(error):
        raise error

    for current, directories, files in os.walk(root, onerror=fail):
        directories[:] = sorted(
            name for name in directories
            if name not in SKIP and not (Path(current) / name).is_symlink()
        )
        for name in sorted(files):
            path = Path(current) / name
            if not path.is_symlink() and path.is_file():
                yield path


def root_from(args):
    return Path(args.project).resolve()


def dependencies(args):
    root = root_from(args)
    result = []
    for path in project_files(root):
        if path.name not in MANIFESTS and path.suffix != ".uproject":
            continue
        entry = {"path": path.relative_to(root).as_posix()}
        if path.name == "package.json":
            package = read_json(path)
            for field in ("packageManager", "engines", "dependencies", "devDependencies", "peerDependencies"):
                if field in package:
                    entry[field] = package[field]
        result.append(entry)
    return {"manifests": result}


def detect(args):
    root = root_from(args)
    result = []
    for entry in dependencies(args)["manifests"]:
        path = root / entry["path"]
        candidates = {}
        if path.name == "package.json":
            for section in ("peerDependencies", "devDependencies", "dependencies"):
                declared = entry.get(section, {})
                for package, engine in NODE_ENGINES.items():
                    if package in declared:
                        candidates[engine] = declared[package]
        elif path.name == "Cargo.lock":
            versions = re.findall(r'(?m)^name = "bevy"\s*\nversion = "([^"]+)"', path.read_text(encoding="utf-8"))
            if versions:
                candidates["bevy"] = versions
        elif path.name == "project.godot":
            candidates["godot"] = None
        elif path.name == "ProjectVersion.txt" and path.parent.name == "ProjectSettings":
            match = re.search(r"(?m)^m_EditorVersion:\s*(\S+)", path.read_text(encoding="utf-8"))
            candidates["unity"] = match[1] if match else None
        elif path.suffix == ".uproject":
            candidates["unreal"] = read_json(path).get("EngineAssociation")
        for engine, version in candidates.items():
            result.append({"engine": engine, "version_signal": version, "path": entry["path"]})
    return {"candidates": result, "note": "Signals only; verify installed versions and actual shipping target."}


def inventory(args):
    root = root_from(args)
    assets = [
        {"path": path.relative_to(root).as_posix(), "bytes": path.stat().st_size, "format": path.suffix.lower()}
        for path in project_files(root) if path.suffix.lower() in ASSETS
    ]
    return {"assets": assets}


def present(value):
    return isinstance(value, str) and bool(value.strip())


def valid_url(value):
    if not present(value):
        return False
    url = urlsplit(value)
    return url.scheme in {"http", "https"} and bool(url.hostname) and not url.username and not url.password


def relative_asset_path(value):
    return (present(value) and "\\" not in value and ":" not in value and
            all(part not in {"", ".", ".."} for part in value.split("/")))


def licenses(args):
    entries = read_json(Path(args.manifest))["assets"]
    require(isinstance(entries, list), "assets must be a list")
    require(entries or not args.commercial, "An empty manifest does not establish commercial clearance")
    ids = set()
    for index, entry in enumerate(entries, 1):
        label = f"Asset #{index}"
        for field in ("id", "author", "license", "attribution"):
            require(present(entry.get(field)), f"{label}: missing {field}")
        require(not re.search(r"\b(unknown|unclear|pending|tbd|unverified|replace with)\b",
                              entry["license"], re.IGNORECASE), f"{label}: unresolved license")
        require(entry["id"] not in ids, f"{label}: duplicate id")
        ids.add(entry["id"])
        require(entry["original_url"] == "project-original" or valid_url(entry["original_url"]),
                f"{label}: expected HTTP(S) source URL or project-original")
        for field in ("source_file", "optimized_file"):
            require(relative_asset_path(entry[field]), f"{label}: invalid project-relative {field}")
        for field in ("commercial_use", "modification_allowed"):
            require(type(entry[field]) is bool, f"{label}: expected boolean {field}")
        modifications = entry["modifications"]
        require(isinstance(modifications, list) and all(map(present, modifications)),
                f"{label}: expected a list of modification descriptions")
        require(not modifications or entry["modification_allowed"], f"{label}: modifications not permitted")
        require(not args.commercial or entry["commercial_use"], f"{label}: commercial use not permitted")
    return {"records_checked": len(entries), "note": "Manifest consistency only; compare rights to source terms."}


def gltf_json(path):
    if path.suffix.lower() == ".gltf":
        return read_json(path)
    with path.open("rb") as source:
        magic, version, total = struct.unpack("<4sII", source.read(12))
        length, kind = struct.unpack("<I4s", source.read(8))
        require(magic == b"glTF" and version == 2 and total == path.stat().st_size
                and kind == b"JSON" and length <= min(total - 20, 32 * 1024**2),
                f"{path}: invalid or oversized GLB JSON chunk")
        return json.loads(source.read(length).decode("utf-8"))


def model_triangles(gltf):
    require(gltf.get("asset", {}).get("version") == "2.0", "Expected a glTF 2.0 asset")
    accessors = gltf.get("accessors", [])
    total = 0
    for mesh in gltf.get("meshes", []):
        for primitive in mesh["primitives"]:
            mode = primitive.get("mode", 4)
            if mode not in (4, 5, 6):
                continue
            index = primitive.get("indices", primitive["attributes"]["POSITION"])
            require(type(index) is int and 0 <= index < len(accessors), "Invalid glTF accessor")
            count = accessors[index]["count"]
            require(type(count) is int and count >= 0, "Invalid glTF accessor count")
            if mode == 4:
                require(count % 3 == 0, "Triangle accessor count is not a multiple of three")
                total += count // 3
            else:
                total += max(0, count - 2)
    return total


def texture_edge(path):
    with path.open("rb") as source:
        header = source.read(48)
    if path.suffix.lower() == ".png":
        require(len(header) >= 24 and header[:16] == b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR",
                f"{path}: invalid PNG header")
        width, height = struct.unpack_from(">II", header, 16)
        require(width > 0 and height > 0, f"{path}: invalid PNG dimensions")
        return max(width, height)

    require(len(header) == 48 and header[:12] == b"\xabKTX 20\xbb\r\n\x1a\n",
            f"{path}: invalid KTX2 header")
    width, height, depth = struct.unpack_from("<III", header, 20)
    require(width > 0, f"{path}: invalid KTX2 dimensions")
    return max(width, height, depth)


def asset_budgets(args):
    root = root_from(args)
    require(args.max_texture_edge > 0 and args.max_triangles > 0, "Asset limits must be positive")
    results = []
    for item in inventory(args)["assets"]:
        path = root / item["path"]
        suffix = item["format"]
        if suffix in {".png", ".ktx2"}:
            item.update(metric="texture_edge_px", observed=texture_edge(path), limit=args.max_texture_edge)
        elif suffix in {".glb", ".gltf"}:
            item.update(metric="mesh_definition_triangles", observed=model_triangles(gltf_json(path)),
                        limit=args.max_triangles)
        elif suffix in ASSETS - {".wav", ".ogg", ".mp3", ".flac", ".opus", ".ttf", ".otf", ".woff2"}:
            item["status"] = "not tested"
            results.append(item)
            continue
        else:
            continue
        item["status"] = "verified pass" if item["observed"] <= item["limit"] else "verified failure"
        results.append(item)
    return {"results": results, "note": "PNG/KTX2 headers and glTF mesh definitions only; no scene instances or GPU cost."}


def screenshot(args):
    source = Path(args.source).resolve()
    require(source.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"}, "Unsupported image file extension")
    for segment in (args.run, args.label):
        require(re.fullmatch("[a-z0-9][a-z0-9_-]{0,63}", segment), "Use safe lowercase run and label IDs")
    with source.open("rb") as image:
        digest = hashlib.file_digest(image, "sha256").hexdigest()
    root = Path(args.artifacts).resolve()
    directory = root / args.run
    require(not directory.is_symlink(), "Artifact run directory must not be a symlink")
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / f"{args.label}-{digest}{source.suffix.lower()}"
    if target.exists():
        require(not target.is_symlink() and target.is_file(), "Artifact path is not a regular file")
        with target.open("rb") as image:
            require(hashlib.file_digest(image, "sha256").hexdigest() == digest, "Existing artifact hash mismatch")
    else:
        with tempfile.TemporaryDirectory(dir=directory) as scratch:
            staged = Path(scratch) / "artifact"
            shutil.copyfile(source, staged)
            with staged.open("rb") as image:
                require(hashlib.file_digest(image, "sha256").hexdigest() == digest, "Source changed during copy")
            # Atomically create the artifact without overwriting a concurrent writer.
            try:
                os.link(staged, target)
            except FileExistsError:
                require(not target.is_symlink() and target.is_file(), "Artifact path is not a regular file")
                with target.open("rb") as image:
                    require(hashlib.file_digest(image, "sha256").hexdigest() == digest, "Concurrent artifact hash mismatch")
    return {"image": str(target), "sha256": digest, "note": "Archived only; capture and inspect in the game."}


def matching_key(row):
    keys = tuple(row[field] for field in ("tier", "scenario", "metric", "statistic", "unit"))
    require(all(map(present, keys)), "Empty measurement identity")
    return keys


def finite_number(value):
    return type(value) in (int, float) and math.isfinite(value) and value >= 0


def performance(args):
    budgets = read_json(Path(args.budgets))
    run = read_json(Path(args.measurements))
    require(present(run["build"]) and present(run["evidence"]), "Measurements need a build and evidence")
    observed = {}
    for row in run["measurements"]:
        key = matching_key(row)
        require(key not in observed and finite_number(row["value"]), f"Invalid/duplicate measurement: {key}")
        observed[key] = row["value"]
    results = []
    keys = set()
    require(bool(budgets), "Declare at least one budget")
    for row in budgets:
        key = matching_key(row)
        require(key not in keys and finite_number(row["max"]), f"Invalid/duplicate budget: {key}")
        keys.add(key)
        value = observed.get(key)
        if value is None:
            status = "not tested"
        elif value <= row["max"]:
            status = "verified pass"
        else:
            status = "verified failure"
        results.append({**row, "observed": value, "status": status})
    return {"build": run["build"], "evidence": run["evidence"], "results": results}


def report(args):
    source = read_json(Path(args.results))
    contract = read_json(DIRECTOR / "references/quality-gates.json")
    require(present(source["build"]) and present(source["context"]), "Report needs build and target context")
    lines = ["# Game quality report", "", f"Build: {source['build']}", f"Context: {source['context']}"]
    gates = set()
    for row in source["results"]:
        gate = row["gate"]
        require(gate in contract["gates"] and gate not in gates, f"Unknown or duplicate gate: {gate}")
        gates.add(gate)
        status = row["status"]
        require(status in contract["statuses"], f"Invalid gate status: {status}")
        require(type(row.get("required")) is bool, f"{gate}: required must be a boolean")
        lines.extend(["", f"## {gate}", "", f"Status: {status}; required: {row['required']}"])
        required_fields = ("expected", "observed", "repro", "evidence") if status.startswith("verified") else ("reason",)
        for field in required_fields:
            require(present(row.get(field)), f"{gate}: missing {field}")
            lines.append(f"- {field}: {row[field]}")
    for gate in contract["gates"]:
        if gate not in gates:
            lines.extend(["", f"## {gate}", "", "Status: not tested; no result supplied."])
    return "\n".join(lines)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    commands = cli.add_subparsers(dest="command", required=True)
    for command, function in (("detect", detect), ("dependencies", dependencies), ("inventory", inventory),
                              ("asset-budgets", asset_budgets)):
        parser = commands.add_parser(command)
        parser.add_argument("project")
        parser.set_defaults(function=function)
        if command == "asset-budgets":
            parser.add_argument("--max-texture-edge", type=int, required=True)
            parser.add_argument("--max-triangles", type=int, required=True)
    parser = commands.add_parser("licenses")
    parser.add_argument("manifest")
    parser.add_argument("--commercial", action="store_true")
    parser.set_defaults(function=licenses)
    parser = commands.add_parser("screenshot")
    for field in ("source", "artifacts", "run", "label"):
        parser.add_argument(field)
    parser.set_defaults(function=screenshot)
    parser = commands.add_parser("performance")
    parser.add_argument("budgets")
    parser.add_argument("measurements")
    parser.set_defaults(function=performance)
    parser = commands.add_parser("report")
    parser.add_argument("results")
    parser.set_defaults(function=report)

    args = cli.parse_args()
    try:
        result = args.function(args)
        print(result if isinstance(result, str) else json.dumps(result, indent=2))
        if args.command in {"performance", "asset-budgets"}:
            if any(row["status"] == "verified failure" for row in result["results"]):
                return 1
            if not result["results"] or any(row["status"] == "not tested" for row in result["results"]):
                return 3
        return 0
    except (OSError, ValueError, KeyError, TypeError, IndexError, AttributeError, OverflowError, struct.error) as error:
        print(f"{args.command}: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
