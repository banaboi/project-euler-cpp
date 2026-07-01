# Project Euler (C++23)

A CMake workspace for solving [Project Euler](https://projecteuler.net/) problems in modern C++.

Each problem is a class (the item under test) with one public `solve()` function, a small `main` runner, and a Google Test file.

## Requirements

- CMake 3.20+
- A C++23 compiler (Clang 17+, GCC 13+, or MSVC 19.34+)
- Python 3 (for scaffolding new problems)

## Build

```bash
python3 scripts/cbuild.py build
```

Or manually:

```bash
cmake -S . -B build
cmake --build build
```

## Run a problem

```bash
python3 scripts/cbuild.py run 1
```

## Run tests

All tests:

```bash
python3 scripts/cbuild.py test
```

One problem:

```bash
python3 scripts/cbuild.py test 1
```

Skip rebuilding with `--no-build`:

```bash
python3 scripts/cbuild.py run 1 --no-build
python3 scripts/cbuild.py test --no-build
```

Manual equivalents:

```bash
./build/bin/problem_001
ctest --test-dir build
ctest --test-dir build -L problem_001
```

## Add a new problem

Use the scaffold script:

```bash
python3 scripts/new_problem.py 2
```

This creates:

- `problems/002/problem002.hpp` — class declaration
- `problems/002/problem002.cpp` — class implementation (IUT)
- `problems/002/main.cpp` — prints the final answer
- `tests/test_002.cpp` — unit tests
- `add_euler_problem(002)` in `problems/CMakeLists.txt`

Then rebuild:

```bash
python3 scripts/cbuild.py build
python3 scripts/cbuild.py run 2
python3 scripts/cbuild.py test 2
```

## Project layout

```
problems/NNN/
  problemNNN.hpp    # class with public solve()
  problemNNN.cpp    # implementation
  main.cpp          # runner
tests/
  test_NNN.cpp      # Google Test cases
scripts/
  new_problem.py    # scaffold helper
  cbuild.py         # configure, build, run, test
```

## Shared utilities

Common helpers live in `include/euler/`. Example timing wrapper:

```cpp
#include <euler/common.hpp>

int main() {
    euler::run("Problem 1", [] {
        return Problem001{}.solve(1000);
    });
}
```
