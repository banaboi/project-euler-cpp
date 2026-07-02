#include "problem005.hpp"

int Problem005::solve() {
    int number = 20 * 20;

    int i = 2;
    while (i <= 20)
    {
        if (number % i != 0)
        {
            number++;
            i = 2;
        }
        else
        {
            i++;
        }
    }
    return number;
}
