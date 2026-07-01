#include "problem001.hpp"

#include <gtest/gtest.h>

TEST(Problem001, SumBelow10) {
    EXPECT_EQ(Problem001{}.solve(10), 23);
}

TEST(Problem001, SumBelow1000) {
    EXPECT_EQ(Problem001{}.solve(1000), 233168);
}
