#!/usr/bin/env python3
"""List project checks without executing them."""

import argparse
import json
from pathlib import Path
import re
import sys

try:
    import tomllib
except ModuleNotFoundError:
    tomllib = None

CHECKS = ("test", "build", "lint")


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def package_checks(root):
    path = root / "package.json"
    package = read_json(path)
    manager = re.split(r"[@+]", package.get("packageManager", ""), maxsplit=1)[0]
    if manager not in {"npm", "pnpm", "yarn", "bun"}:
        lockfiles = {
            "pnpm": ("pnpm-lock.yaml",),
            "yarn": ("yarn.lock",),
            "bun": ("bun.lock", "bun.lockb"),
            "npm": ("package-lock.json", "npm-shrinkwrap.json"),
        }
        manager = next(
            (name for name, files in lockfiles.items() if any((root / f).is_file() for f in files)),
            "npm",
        )
    return {
        name: f"{manager} run {name}"
        for name in CHECKS
        if isinstance(package.get("scripts", {}).get(name), str)
    }


def python_checks(root):
    if tomllib is None:
        raise ValueError("读取 pyproject.toml 需要 Python 3.11 或更新版本")
    data = tomllib.loads((root / "pyproject.toml").read_text(encoding="utf-8"))
    tools = data.get("tool", {})
    commands = {}
    poe = tools.get("poe", {}).get("tasks", {})
    hatch = tools.get("hatch", {}).get("envs", {}).get("default", {}).get("scripts", {})
    for name in CHECKS:
        if name in poe:
            commands[name] = f"poe {name}"
        elif name in hatch:
            commands[name] = f"hatch run {name}"
    if "pytest" in tools:
        commands.setdefault("test", "python3 -m pytest")
    if "build-system" in data:
        commands.setdefault("build", "python3 -m build --no-isolation")
    if "ruff" in tools:
        commands.setdefault("lint", "python3 -m ruff check .")
    return commands


def make_checks(root):
    source = (root / "Makefile").read_text(encoding="utf-8")
    targets = {
        target
        for match in re.finditer(r"^([\w.-]+(?: +[\w.-]+)*) *:(?!=)", source, re.MULTILINE)
        for target in match[1].split()
    }
    return {name: f"make {name}" for name in CHECKS if name in targets}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path, nargs="?", default=Path.cwd())
    root = parser.parse_args().project.resolve()
    if not root.is_dir():
        parser.error(f"项目目录不存在：{root}")
    checks = []
    notes = []
    for filename, discover in (
        ("package.json", package_checks),
        ("pyproject.toml", python_checks),
        ("Makefile", make_checks),
    ):
        if not (root / filename).is_file():
            continue
        try:
            commands = discover(root)
        except (OSError, ValueError, AttributeError, TypeError) as error:
            notes.append(f"{filename}：{error}")
            continue
        checks.extend(
            {"kind": kind, "command": command, "source": filename}
            for kind, command in commands.items()
        )
    json.dump({"checks": checks, "notes": notes}, sys.stdout, ensure_ascii=False, indent=2)
    print()


if __name__ == "__main__":
    main()
