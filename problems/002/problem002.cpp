#include "problem002.hpp"

int Problem002::solve(int limit) const {
    long long sumOfEven = 0;

    int prev = 1;
    int current = 2;
    while (current < limit)
    {
        if (current % 2 == 0)
        {
            sumOfEven += current;
        }
        int next = current + prev;
        prev = current;
        current = next;
    }

    return sumOfEven;
}
