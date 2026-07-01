#!/usr/bin/env python3
"""Scaffold a new Project Euler problem with class, main, test, and CMake entry."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROBLEMS_DIR = ROOT / "problems"
TESTS_DIR = ROOT / "tests"
CMAKE_LISTS = PROBLEMS_DIR / "CMakeLists.txt"


def normalize_number(raw: str) -> str:
    if not raw.isdigit():
        raise ValueError(f"Problem number must be digits only, got {raw!r}")

    number = raw.lstrip("0") or "0"
    if number == "0":
        raise ValueError("Problem number must be greater than zero")

    return number.zfill(3)


def class_name(number: str) -> str:
    return f"Problem{number}"


def file_stem(number: str) -> str:
    return f"problem{number}"


def cmake_entry(number: str) -> str:
    return f"add_euler_problem({number})"


def header_template(number: str, cls: str, stem: str) -> str:
    return f"""#pragma once

class {cls} {{
public:
    // TODO: adjust return type and parameters for this problem
    [[nodiscard]] int solve() const;
}};
"""


def source_template(number: str, cls: str, stem: str) -> str:
    return f"""#include "{stem}.hpp"

int {cls}::solve() const {{
    // TODO: implement
    return 0;
}}
"""


def main_template(number: str, cls: str, stem: str) -> str:
    return f"""#include "{stem}.hpp"

#include <iostream>

// Problem {number}: TODO title
// https://projecteuler.net/problem={int(number)}

int main() {{
    std::cout << {cls}{{}}.solve() << '\\n';
    return 0;
}}
"""


def test_template(number: str, cls: str, stem: str) -> str:
    return f"""#include "{stem}.hpp"

#include <gtest/gtest.h>

TEST({cls}, Example) {{
    // TODO: replace with known inputs and expected outputs
    EXPECT_EQ({cls}{{}}.solve(), 0);
}}
"""


def update_cmake(number: str) -> None:
    entry = cmake_entry(number)
    content = CMAKE_LISTS.read_text(encoding="utf-8") if CMAKE_LISTS.exists() else ""

    if entry in content:
        return

    if content and not content.endswith("\n"):
        content += "\n"

    content += entry + "\n"
    CMAKE_LISTS.write_text(content, encoding="utf-8")


def write_if_missing(path: Path, content: str) -> bool:
    if path.exists():
        return False

    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return True


def scaffold(number: str, force: bool = False) -> list[Path]:
    cls = class_name(number)
    stem = file_stem(number)
    problem_dir = PROBLEMS_DIR / number

    files = {
        problem_dir / f"{stem}.hpp": header_template(number, cls, stem),
        problem_dir / f"{stem}.cpp": source_template(number, cls, stem),
        problem_dir / "main.cpp": main_template(number, cls, stem),
        TESTS_DIR / f"test_{number}.cpp": test_template(number, cls, stem),
    }

    created: list[Path] = []

    for path, content in files.items():
        if path.exists():
            if force:
                path.write_text(content, encoding="utf-8")
                created.append(path)
            continue

        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        created.append(path)

    update_cmake(number)
    return created


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Create problem class, main, test, and CMake entry."
    )
    parser.add_argument(
        "number",
        help="Problem number (e.g. 2, 02, 002)",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite existing scaffold files",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()

    try:
        number = normalize_number(args.number)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    if PROBLEMS_DIR.joinpath(number).exists() and not args.force:
        existing = list((PROBLEMS_DIR / number).glob("*"))
        if existing:
            print(
                f"error: problems/{number}/ already exists (use --force to overwrite)",
                file=sys.stderr,
            )
            return 1

    created = scaffold(number, force=args.force)

    print(f"Scaffolded problem {number} ({class_name(number)})")
    for path in created:
        print(f"  created {path.relative_to(ROOT)}")

    entry = cmake_entry(number)
    cmake_text = CMAKE_LISTS.read_text(encoding="utf-8")
    if entry in cmake_text:
        print(f"  cmake entry present: {entry}")

    print("\nNext steps:")
    print("  cmake -S . -B build")
    print("  cmake --build build")
    print(f"  ./build/bin/problem_{number}")
    print(f"  ctest --test-dir build -L problem_{number}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
