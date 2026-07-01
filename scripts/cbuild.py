#!/usr/bin/env python3
"""Configure, build, run, and test Project Euler problems."""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BUILD_DIR = ROOT / "build"
BIN_DIR = BUILD_DIR / "bin"


def normalize_number(raw: str) -> str:
    if not raw.isdigit():
        raise ValueError(f"Problem number must be digits only, got {raw!r}")

    number = raw.lstrip("0") or "0"
    if number == "0":
        raise ValueError("Problem number must be greater than zero")

    return number.zfill(3)


def run_command(cmd: list[str], *, cwd: Path = ROOT) -> None:
    print(f"+ {' '.join(cmd)}")
    subprocess.run(cmd, cwd=cwd, check=True)


def is_configured() -> bool:
    return (BUILD_DIR / "CMakeCache.txt").exists()


def configure() -> None:
    run_command(["cmake", "-S", ".", "-B", "build"])


def build(*, configure_if_needed: bool = True) -> None:
    if configure_if_needed and not is_configured():
        configure()
    run_command(["cmake", "--build", "build"])


def run_problem(number: str, *, build_first: bool = True) -> None:
    if build_first:
        build()

    executable = BIN_DIR / f"problem_{number}"
    if not executable.exists():
        raise FileNotFoundError(f"Missing executable: {executable.relative_to(ROOT)}")

    run_command([str(executable)])


def run_tests(number: str | None = None, *, build_first: bool = True) -> None:
    if build_first:
        build()

    cmd = ["ctest", "--test-dir", "build", "--output-on-failure"]
    if number is not None:
        cmd.extend(["-L", f"problem_{number}"])

    run_command(cmd)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Configure, build, run, and test Project Euler problems.",
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("configure", help="Run cmake configure")

    subparsers.add_parser("build", help="Build the project")

    run_parser = subparsers.add_parser("run", help="Run a problem executable")
    run_parser.add_argument("number", help="Problem number (e.g. 1, 01, 001)")
    run_parser.add_argument(
        "--no-build",
        action="store_true",
        help="Skip building before running",
    )

    test_parser = subparsers.add_parser("test", help="Run ctest")
    test_parser.add_argument(
        "number",
        nargs="?",
        help="Optional problem number; omit to run all tests",
    )
    test_parser.add_argument(
        "--no-build",
        action="store_true",
        help="Skip building before testing",
    )

    return parser.parse_args()


def main() -> int:
    args = parse_args()
    build_first = not getattr(args, "no_build", False)

    try:
        if args.command == "configure":
            configure()
        elif args.command == "build":
            build(configure_if_needed=True)
        elif args.command == "run":
            run_problem(normalize_number(args.number), build_first=build_first)
        elif args.command == "test":
            number = normalize_number(args.number) if args.number else None
            run_tests(number, build_first=build_first)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    except subprocess.CalledProcessError as exc:
        return exc.returncode
    except FileNotFoundError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
