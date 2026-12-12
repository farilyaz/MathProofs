// Exact Sturm replay for the coefficient stream from verify_root_counts.py.
#include <iostream>
#include <utility>
#include <vector>

#include <gmpxx.h>

using Polynomial = std::vector<mpz_class>;

Polynomial signed_remainder(Polynomial remainder, const Polynomial& divisor) {
    const mpz_class lead = abs(divisor.back());
    const int sign = sgn(divisor.back());
    while (remainder.size() >= divisor.size()) {
        const auto offset = remainder.size() - divisor.size();
        const mpz_class factor = sign * remainder.back();
        for (auto& coefficient : remainder) {
            coefficient *= lead;
        }
        for (std::size_t i = 0; i < divisor.size(); ++i) {
            mpz_submul(remainder[i + offset].get_mpz_t(), factor.get_mpz_t(),
                       divisor[i].get_mpz_t());
        }
        while (!remainder.empty() && remainder.back() == 0) {
            remainder.pop_back();
        }
        mpz_class content = 0;
        for (const auto& coefficient : remainder) {
            mpz_gcd(content.get_mpz_t(), content.get_mpz_t(), coefficient.get_mpz_t());
            if (content == 1) {
                break;
            }
        }
        if (content > 1) {
            for (auto& coefficient : remainder) {
                mpz_divexact(coefficient.get_mpz_t(), coefficient.get_mpz_t(), content.get_mpz_t());
            }
        }
    }
    for (auto& coefficient : remainder) {
        coefficient = -coefficient;
    }
    return remainder;
}

int main() {
    int length;
    int expected_length = 1;
    while (std::cin >> length) {
        if (length != expected_length++) {
            std::cerr << "Unexpected parking-function length " << length << '\n';
            return 1;
        }
        Polynomial polynomial(length), derivative(length - 1);
        for (int i = 0; i < length; ++i) {
            if (!(std::cin >> polynomial[i])) {
                std::cerr << "Incomplete coefficient row at length " << length << '\n';
                return 1;
            }
            if (i) {
                derivative[i - 1] = i * polynomial[i];
            }
        }
        if (polynomial.back() != 1) {
            std::cerr << "The row is not monic at length " << length << '\n';
            return 1;
        }

        int previous_plus = 1;
        int previous_minus = length % 2 ? 1 : -1;
        int real_count = 0;
        while (!derivative.empty()) {
            const int plus = sgn(derivative.back());
            const int minus = derivative.size() % 2 ? plus : -plus;
            real_count += (minus != previous_minus) - (plus != previous_plus);
            previous_plus = plus;
            previous_minus = minus;
            Polynomial next = signed_remainder(polynomial, derivative);
            polynomial = std::move(derivative);
            derivative = std::move(next);
        }

        if (polynomial.size() != 1) {
            std::cerr << "The row has repeated roots at length " << length << '\n';
            return 1;
        }
        std::cout << length << ' ' << length - 1 - real_count << std::endl;
    }
    return std::cin.eof() && expected_length > 1 ? 0 : 1;
}
