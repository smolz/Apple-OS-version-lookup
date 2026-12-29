#!/usr/bin/env python3
"""Build the static web front end (docs/index.html) from OS_DATA.

OS_DATA in apple_os_lookup_all.py stays the single source of truth. This script
flattens it to JSON and embeds it in web/template.html, so the generated page
needs no server and no network access to its data.

Usage:
    python3 export_web.py
"""

import datetime
import importlib.util
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
SOURCE = ROOT / "apple_os_lookup_all.py"
TEMPLATE = ROOT / "web" / "template.html"
OUTPUT = ROOT / "docs" / "index.html"
TOKENS = ("{{VERSION}}", "{{GENERATED}}", "{{OS_DATA}}")


def load_os_data():
    """Import apple_os_lookup_all.py by path and return its OS_DATA dict."""
    spec = importlib.util.spec_from_file_location("apple_os_lookup_all", SOURCE)
    if spec is None or spec.loader is None:
        raise ImportError(f"cannot load {SOURCE.name}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)  # main() is guarded by __name__, so nothing runs
    return module.OS_DATA


def flatten(os_data):
    """Turn OS_DATA into {"platforms": [...], "releases": [...]}.

    Integer keys become (year, 0); tuple keys (year, seq) keep their sequence,
    so years with several releases stay in order.
    """
    platforms, releases = [], []
    for name, data in os_data.items():
        platforms.append({"name": name, "start": data["start_year"]})
        for key, info in data["versions"].items():
            year, seq = key if isinstance(key, tuple) else (key, 0)
            releases.append({
                "p": name,
                "y": int(year),
                "s": int(seq),
                "v": info["version"],
                "c": info["codename"],
            })
    order = {p["name"]: i for i, p in enumerate(platforms)}
    releases.sort(key=lambda r: (r["y"], r["s"], order[r["p"]]))
    return {"platforms": platforms, "releases": releases}


def project_version():
    """Newest version heading in CHANGELOG.md, e.g. '2.2.0'; 'dev' if none."""
    try:
        text = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    except OSError:
        return "dev"
    match = re.search(r"^## \[(\d+\.\d+\.\d+)\]", text, re.MULTILINE)
    return match.group(1) if match else "dev"


def main():
    try:
        template = TEMPLATE.read_text(encoding="utf-8")
    except OSError as err:
        sys.exit(f"Error: cannot read template {TEMPLATE}: {err}")

    missing = [t for t in TOKENS if t not in template]
    if missing:
        sys.exit(f"Error: template is missing placeholder(s): {', '.join(missing)}")

    try:
        payload = flatten(load_os_data())
    except (ImportError, OSError, SyntaxError, AttributeError,
            KeyError, TypeError, ValueError) as err:
        sys.exit(f"Error: cannot read OS_DATA from {SOURCE.name}: {err}")

    # "</" inside a <script> block would end it early; escape it for safety.
    data_json = json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
    data_json = data_json.replace("</", "<\\/")

    # Fill VERSION and GENERATED before the data, so data text is never rescanned.
    html = (template
            .replace("{{VERSION}}", project_version())
            .replace("{{GENERATED}}", datetime.date.today().isoformat())
            .replace("{{OS_DATA}}", data_json))

    try:
        OUTPUT.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT.write_text(html, encoding="utf-8")
    except OSError as err:
        sys.exit(f"Error: cannot write {OUTPUT}: {err}")

    print(f"Wrote {OUTPUT.relative_to(ROOT)}: {len(payload['releases'])} releases "
          f"across {len(payload['platforms'])} platforms")


if __name__ == "__main__":
    main()
