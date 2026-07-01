#include "problem002.hpp"

#include <iostream>

// Problem 002: Even Fibonacci Numbers
// https://projecteuler.net/problem=2

int main() {
    std::cout << Problem002{}.solve(4'000'000) << '\n';
    return 0;
}
