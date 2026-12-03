"""Archive a single Behave invocation with metadata and native reports."""
import argparse
from datetime import datetime
import hashlib
from importlib.metadata import version
import json
from pathlib import Path
import platform
import subprocess
import sys
import xml.etree.ElementTree as ET


def timestamp():
    return datetime.now().astimezone().isoformat()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("--scenario")
    args = parser.parse_args()
    args.archive.mkdir(parents=True, exist_ok=False)
    command = [
        sys.executable, "-m", "behave", "--tags=@offline", "--format=json",
        "--outfile", str(args.archive / "behave.json"), "--junit", "--junit-directory",
        str(args.archive / "junit"), "--no-color",
    ]
    if args.scenario:
        command.extend(["--name", args.scenario])
    paths = [Path("run.py")]
    for folder, pattern in (("automation", "*.py"), ("features", "*"), ("fixtures", "*.json")):
        paths.extend(path for path in Path(folder).rglob(pattern)
                     if path.is_file() and path.suffix != ".pyc")
    metadata = {
        "command": command,
        "git_head": subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip(),
        "source_sha256": {path.as_posix(): hashlib.sha256(path.read_bytes()).hexdigest()
                          for path in sorted(paths)},
        "environment": {"os": platform.platform(), "python": platform.python_version(),
                        "behave": version("behave"), "playwright": version("playwright")},
        "start": timestamp(),
    }
    with (args.archive / "console.log").open("wb") as console:
        result = subprocess.run(command, stdout=console, stderr=subprocess.STDOUT, check=False)
    metadata.update(end=timestamp(), exit_code=result.returncode)
    suites = [ET.parse(path).getroot() for path in (args.archive / "junit").glob("*.xml")]
    metadata["junit_totals"] = {
        key: sum(int(suite.get(key, "0")) for suite in suites)
        for key in ("tests", "failures", "errors", "skipped")
    }
    (args.archive / "run.json").write_text(json.dumps(metadata, indent=2), encoding="utf-8")
    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())
