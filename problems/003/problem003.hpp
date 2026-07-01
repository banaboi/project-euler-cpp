#pragma once

class Problem003 {
public:
    // TODO: adjust return type and parameters for this problem
    [[nodiscard]] int solve() const;

    bool isDivisibleBy(int num, int divisor)
    {
        return num % divisor == 0;
    }
};
