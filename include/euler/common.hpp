#pragma once

#include <chrono>
#include <iostream>
#include <string_view>

namespace euler {

inline void run(std::string_view label, auto&& solve) {
    const auto start = std::chrono::steady_clock::now();
    const auto result = solve();
    const auto end = std::chrono::steady_clock::now();

    const auto ms = std::chrono::duration<double, std::milli>(end - start).count();
    std::cout << label << ": " << result << " (" << ms << " ms)\n";
}

}  // namespace euler
