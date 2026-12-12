"""Read-only public preview check. No remote session or plugin discovery."""
import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = ("install.cmd", "docs/click-target.html", "docs/SETUP.md", "LICENSE")


def inspect(root, platform):
    missing = [name for name in REQUIRED if not (root / name).is_file()]
    return {
        "preview_files": "INCOMPLETE" if missing else "OK",
        "missing": missing,
        "host": platform,
        "windows_host": platform == "win32",
        "python": ".".join(map(str, sys.version_info[:3])),
        "plugin_payload": "NOT_SHIPPED",
        "installation": "BLOCKED",
        "uu_session": "NOT_CHECKED",
        "graphics_adapter": "NOT_CHECKED",
        "codex_tools": "NOT_CHECKED",
        "exit_code": 1 if missing else 2,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="emit one JSON object")
    args = parser.parse_args()
    report = inspect(ROOT, sys.platform)
    if args.json:
        print(json.dumps(report, sort_keys=True))
    else:
        for key, value in sorted(report.items()):
            print("{} = {}".format(key, value))
        print("Stopped. This preview ships no plugin. See docs/SETUP.md.")
    return report["exit_code"]


if __name__ == "__main__":
    sys.exit(main())
