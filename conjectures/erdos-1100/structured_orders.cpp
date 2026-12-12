#include <bit>
#include <charconv>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <span>
#include <string_view>
#include <vector>

using Integer = std::uint64_t;

Integer count_disjoint_pairs(int n, std::span<const int> multiples) {
    const int m = n - static_cast<int>(multiples.size());
    const int max_digit = std::accumulate(multiples.begin(), multiples.end(), 0);
    std::vector<int> digit_mask(max_digit + 1, -1);
    for (unsigned tail = 0; tail < (1U << multiples.size()); ++tail) {
        int digit = 0;
        for (unsigned i = 0; i < multiples.size(); ++i) {
            digit += ((tail >> i) & 1U) * multiples[i];
        }
        if (digit_mask[digit] >= 0) {
            return 0;
        }
        digit_mask[digit] = static_cast<int>(tail);
    }

    const Integer radix = Integer{1} << m;
    const Integer mask = radix - 1;
    const Integer inverse = (radix * (3 - radix % 3) + 1) / 3;
    const Integer stride = radix - inverse;
    const Integer total = radix * (2 * m + max_digit) - 3 * mask;

    Integer count = 0;
    Integer previous = 0;
    bool have_previous = false;
    for (int block = 0; block <= 2 * m + max_digit; ++block) {
        Integer a = 0;
        for (Integer residue = 0; residue < radix; ++residue, a = (a + stride) & mask) {
            // The middle edge adds one. No edge entirely above it contributes.
            if (2 * (block * radix + residue) >= total) {
                return count + 1;
            }

            const int carry = static_cast<int>((3 * a + mask) >> m);
            const int digit = block - 2 * std::popcount(a) + carry;
            if (digit < 0 || digit > max_digit || digit_mask[digit] < 0) {
                continue;
            }
            const Integer current = a | (static_cast<Integer>(digit_mask[digit]) << m);
            count += have_previous && (current & previous) == 0;
            have_previous = true;
            previous = current;
        }
    }
    return 0;
}

bool check_series(std::span<const int> multiples, std::span<const Integer> expected,
                  int max_weights) {
    const int first = static_cast<int>(multiples.size()) + 1;
    std::cout << "Multiples of R:";
    for (int multiple : multiples) {
        std::cout << ' ' << multiple;
    }
    std::cout << '\n';

    for (int n = first; n <= max_weights && n - first < static_cast<int>(expected.size()); ++n) {
        const Integer actual = count_disjoint_pairs(n, multiples);
        if (actual != expected[n - first]) {
            std::cerr << n << " weights gave " << actual << ", expected "
                      << expected[n - first] << '\n';
            return false;
        }
        std::cout << n << ' ' << actual << '\n';
    }
    return true;
}

int main(int argc, char** argv) {
    constexpr int three_multiples[] = {1, 2, 4};
    constexpr Integer three_expected[] = {
        4, 10, 18, 31, 56, 96, 154, 244, 382, 598, 938, 1470, 2304,
        3633, 5726, 9036, 14297, 22654, 35916, 57002, 90581,
        144024, 229174, 364869, 581353,
    };
    constexpr int four_multiples[] = {1, 4, 6, 8};
    constexpr Integer four_expected[] = {
        6, 14, 24, 43, 76, 126, 201, 339, 551, 909, 1469, 2366, 3825,
        6230, 10121, 16355, 26283, 42205, 67657, 108440, 173934, 279275,
        448110, 719258, 1154844, 1855156, 2979618, 4786838, 7691307,
    };
    int max_weights = 24;
    if (argc == 2) {
        const std::string_view input(argv[1]);
        const char* end = input.data() + input.size();
        const auto parsed = std::from_chars(input.data(), end, max_weights);
        if (parsed.ec != std::errc{} || parsed.ptr != end) {
            max_weights = 0;
        }
    }
    if (argc > 2 || max_weights < 4 || max_weights > 33) {
        std::cerr << "Usage: structured-orders [max_weights from 4 to 33]\n";
        return 2;
    }

    return check_series(three_multiples, three_expected, max_weights)
        && check_series(four_multiples, four_expected, max_weights) ? 0 : 1;
}
