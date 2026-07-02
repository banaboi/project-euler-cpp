#pragma once
#include <vector>

class Problem003 {
public:
    // TODO: adjust return type and parameters for this problem
    [[nodiscard]] int solve(long long number);

    bool isDivisibleBy(long long num, int divisor)
    {
        return num % divisor == 0;
    }

    int getLargestPrimeFactor(long long number);

    void getFactors(std::vector<long long>& factors, long long number);
};
