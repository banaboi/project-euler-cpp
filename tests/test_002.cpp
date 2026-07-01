#include "problem002.hpp"

#include <gtest/gtest.h>

TEST(Problem002, NoEvenTermsBelow2) {
    EXPECT_EQ(Problem002{}.solve(2), 0);
}

TEST(Problem002, SingleEvenTermBelow3) {
    EXPECT_EQ(Problem002{}.solve(3), 2);
}

TEST(Problem002, SumBelow10) {
    // 2 + 8 = 10 (Project Euler example)
    EXPECT_EQ(Problem002{}.solve(10), 10);
}

TEST(Problem002, SumBelow1000) {
    // 2 + 8 + 34 + 144 + 610 = 798
    EXPECT_EQ(Problem002{}.solve(1000), 798);
}

TEST(Problem002, SumBelow4000000) {
    EXPECT_EQ(Problem002{}.solve(4'000'000), 4'613'732);
}
