#include "problem006.hpp"
#include <cmath>

long long sumOfSquaresFrom(int start, int end)
{
    long long result = 0;
    for (int i = start; i <= end; i++)
    {
        result += i * i;
    }
    return result;
}

long long squareOfTheSum(int start, int end)
{
    long long result = 0;
    for (int i = start; i <= end; i++)
    {
        result += i;
    }
    return result * result;
}
int Problem006::solve() const {
    
    return std::abs(sumOfSquaresFrom(1, 100) - squareOfTheSum(1, 100));
}
