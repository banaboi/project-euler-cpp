#include "problem004.hpp"

#include <vector>
#include <iostream>

bool Problem004::isPalindrome(long long number)
{
    std::vector<int> digits;
    int tens = 100000;
    int i = 0;
    while (i < 6)
    {
        int digit = number / tens;
        digits.push_back(digit);
        number -= (digit * tens);
        tens /= 10;
        i++;
    }

    int left = 0;
    int right = digits.size() - 1;
    while (left < right)
    {
        if (digits[left] != digits[right])
        {
            return false;
        }
        left++;
        right--;
    }
    return true;
}

int Problem004::solve() {
    int max = 0;
    int maxI = -1;
    int maxJ = -1;
    for (int i = 900; i < 1000; i++)
    {
        for (int j = 900; j < 1000; j++)
        {
            int thisNumber = i * j;
            if (isPalindrome(thisNumber))
            {
                if (max < thisNumber)
                {
                    max = thisNumber;
                    maxI = i;
                    maxJ = j;
                }
            }
        }
    }
    std::cout << maxI << " " << maxJ << '\n';
    return max;
}
