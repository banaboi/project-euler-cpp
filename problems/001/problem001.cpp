#include "problem001.hpp"

int Problem001::solve(int limit) const
{
    int sum = 0;

    for (int i = 1; i < limit; ++i)
    {
        if (i % 3 == 0 || i % 5 == 0)
        {
            sum += i;
        }
    }
    return sum;
}
