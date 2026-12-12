#include <bit>
#include <charconv>
#include <cstdint>
#include <iostream>
#include <string_view>

using Integer = std::uint64_t;

Integer count_disjoint_pairs(int m) {
    const Integer radix = Integer{1} << m;
    const Integer mask = radix - 1;
    const Integer inverse = (radix * (3 - radix % 3) + 1) / 3;
    const Integer stride = radix - inverse;
    const Integer total = radix * (2 * m + 7) - 3 * mask;

    Integer count = 0;
    Integer previous = 0;
    bool have_previous = false;
    for (int block = 0; block <= 2 * m + 7; ++block) {
        Integer a = 0;
        for (Integer residue = 0; residue < radix; ++residue, a = (a + stride) & mask) {
            // The middle edge adds one. No edge entirely above it contributes.
            if (2 * (block * radix + residue) >= total) {
                return count + 1;
            }

            const int carry = static_cast<int>((3 * a + mask) >> m);
            const int digit = block - 2 * std::popcount(a) + carry;
            if (digit < 0 || digit > 7) {
                continue;
            }
            const Integer current = a | (static_cast<Integer>(digit) << m);
            count += have_previous && (current & previous) == 0;
            have_previous = true;
            previous = current;
        }
    }
    return 0;
}

int main(int argc, char** argv) {
    constexpr Integer expected[] = {
        4, 10, 18, 31, 56, 96, 154, 244, 382, 598, 938, 1470, 2304,
        3633, 5726, 9036, 14297, 22654, 35916, 57002, 90581,
        144024, 229174, 364869, 581353,
    };
    int max_weights = 22;
    if (argc == 2) {
        const std::string_view input(argv[1]);
        const char* end = input.data() + input.size();
        const auto parsed = std::from_chars(input.data(), end, max_weights);
        if (parsed.ec != std::errc{} || parsed.ptr != end) {
            max_weights = 0;
        }
    }
    if (argc > 2 || max_weights < 4 || max_weights > 28) {
        std::cerr << "Usage: structured-orders [max_weights from 4 to 28]\n";
        return 2;
    }

    for (int n = 4; n <= max_weights; ++n) {
        const Integer actual = count_disjoint_pairs(n - 3);
        if (actual != expected[n - 4]) {
            std::cerr << n << " weights gave " << actual << ", expected "
                      << expected[n - 4] << '\n';
            return 1;
        }
        std::cout << n << ' ' << actual << '\n';
    }
}
