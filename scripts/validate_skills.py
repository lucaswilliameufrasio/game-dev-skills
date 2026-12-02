"""Validate this repository's Agent Skills and exercise its routing fixtures."""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
DIRECTOR = SKILLS / "game-director"


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_skill(path):
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    require(bool(lines) and lines[0] == "---", f"{path}: missing frontmatter")
    require("---" in lines[1:], f"{path}: unclosed frontmatter")
    closing = lines.index("---", 1)
    fields = {}
    # The collection deliberately uses plain, single-line YAML scalars.
    for line in lines[1:closing]:
        match = re.fullmatch(r"(name|description|license): ([A-Za-z0-9][^\n]*)", line)
        require(match, f"{path}: unsupported frontmatter line {line!r}")
        key, value = match.groups()
        require(key not in fields, f"{path}: duplicate {key}")
        require(": " not in value and " #" not in value and value == value.strip(),
                f"{path}: use an unambiguous YAML scalar for {key}")
        require(value.lower() not in {"null", "true", "false", "yes", "no", "on", "off"}
                and not re.fullmatch(r"[0-9][0-9.eE+_-]*", value),
                f"{path}: expected a YAML string for {key}")
        fields[key] = value

    name = fields.get("name", "")
    require(name == path.parent.name and len(name) <= 64
            and re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name),
            f"{path}: invalid name")
    require(0 < len(fields.get("description", "")) <= 1024, f"{path}: invalid description")
    require(closing + 1 < len(lines) <= 500 and any(line.strip() for line in lines[closing + 1:]),
            f"{path}: empty or oversized body")
    for target in re.findall(r"\[[^\]\n]+\]\(([^)\s]+)\)", text):
        if "://" not in target and not target.startswith("#"):
            resource = (path.parent / target.split("#", 1)[0]).resolve()
            require(resource.is_relative_to(path.parent) and resource.is_file(),
                    f"{path}: missing or escaping resource {target}")
    return name


def route(registry, project):
    """Executable interpretation of the director's declarative routing contract."""
    selected = {"game-director"}
    for rule in registry["routes"]:
        if all(project.get(key) == value for key, value in rule["match"].items()):
            selected.add(rule["skill"])
    for topic in project.get("topics", []):
        selected.update(registry["topics"][topic])

    engines = registry["engines"]
    packs = {engines[project["engine"]]} if project.get("engine") in engines else set()
    packs.update(registry["genres"][genre] for genre in project.get("genres", []))
    return selected, packs


def validate():
    paths = sorted(SKILLS.glob("*/SKILL.md"))
    require(bool(paths), "No skills found")
    names = {check_skill(path) for path in paths}
    require(names == {entry.name for entry in SKILLS.iterdir() if entry.is_dir()},
            "Every skill directory needs a SKILL.md")
    for path in paths:
        for directory in ("references", "scripts", "assets"):
            require((path.parent / directory).is_dir(), f"{path}: missing {directory}/")
    registry = read_json(DIRECTOR / "references/capabilities.json")
    declared = {"game-director"}
    declared.update(rule["skill"] for rule in registry["routes"])
    for choices in registry["topics"].values():
        declared.update(choices)
    require(declared == names, f"Registry/catalog mismatch: {declared ^ names}")
    for pack_type in ("engines", "genres"):
        for target in registry[pack_type].values():
            require((DIRECTOR / target).is_file(), f"Missing {pack_type} pack: {target}")
    for tool in registry["tools"]:
        require(set(tool["skills"]) <= names and tool["probe"] and tool["fallback"],
                f"Incomplete capability entry: {tool['integration']}")

    fixtures = read_json(ROOT / "tests/routing.json")
    require(bool(fixtures), "No routing fixtures")
    for fixture in fixtures:
        selected, packs = route(registry, fixture["project"])
        expected = set(fixture["skills"]) | {"game-director"}
        require(selected == expected, f"{fixture['case']}: skill diff {selected ^ expected}")
        require(packs == set(fixture["packs"]), f"{fixture['case']}: reference packs differ")
    print(f"Validated {len(names)} skills, {len(registry['engines'])} engine packs, "
          f"{len(registry['genres'])} genre packs and {len(fixtures)} routing fixtures")


if __name__ == "__main__":
    try:
        validate()
    except (OSError, ValueError, KeyError) as error:
        sys.exit(str(error))
