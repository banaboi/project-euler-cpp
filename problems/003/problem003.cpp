#include "problem003.hpp"
#include <algorithm>

void Problem003::getFactors(std::vector<long long>& factors, long long number)
{
    while (isDivisibleBy(number, 2))
    {
        factors.push_back(2);
        number /= 2;
    }

    for (int i = 3; i * i <= number; i += 2)
    {
        while (isDivisibleBy(number, i))
        {
            factors.push_back(i);
            number /= i;
        }
    }

    if (number > 1)
    {
        factors.push_back(number);
    }
}

int Problem003::getLargestPrimeFactor(long long number)
{
    std::vector<long long> factors;
    getFactors(factors, number);
    std::sort(factors.begin(), factors.end());
    return factors.back();
}

int Problem003::solve(long long number) {
    if (number == 1)
    {
        return 1;
    }
    return getLargestPrimeFactor(number);
}
