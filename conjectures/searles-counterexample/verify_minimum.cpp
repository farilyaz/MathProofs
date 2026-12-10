// Exhaustively score sorted, positive integer eight-weight vectors up to a cap.
#include <algorithm>
#include <array>
#include <bit>
#include <bitset>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <utility>

namespace {

constexpr int dimension = 8;
constexpr int subset_count = 1 << dimension;
constexpr int maximum_cap = 134;
using Weights = std::array<int, dimension>;
using Sums = std::bitset<dimension * maximum_cap + 1>;

int flippable_count(const Weights& weights) {
    // Sorting pairs also provides the mask of each adjacent subset.
    std::array<std::pair<int, int>, subset_count> order{};
    for (unsigned mask = 1; mask < subset_count; ++mask) {
        order[mask] = {
            order[mask & (mask - 1)].first + weights[std::countr_zero(mask)],
            static_cast<int>(mask)
        };
    }
    std::sort(order.begin(), order.end());

    // Each translated adjacency has the same pair after cancellation.
    std::array<int, subset_count - 1> classes{};
    for (int i = 1; i < subset_count; ++i) {
        const int a = order[i - 1].second;
        const int b = order[i].second;
        classes[i - 1] = ((a & ~b) << dimension) | (b & ~a);
    }
    std::sort(classes.begin(), classes.end());

    int count = 0;
    for (auto first = classes.begin(); first != classes.end();) {
        const auto last = std::upper_bound(first, classes.end(), *first);
        const unsigned support = (*first >> dimension) | (*first & (subset_count - 1));
        const int translates = 1 << (dimension - std::popcount(support));
        count += last - first == translates;
        first = last;
    }
    return count;
}

class Search {
public:
    explicit Search(int cap) : cap(cap) {}

    void run(int first, int last) {
        for (int weight = first; weight <= last; ++weight) {
            weights[0] = weight;
            Sums sums;
            sums.set(0).set(weight);
            visit(sums, weight, 1);
        }
        std::cout << "cap " << cap << " first " << first << '-' << last
                  << " vectors " << checked << " maximum " << max_score
                  << " counterexamples " << counterexamples << '\n';
    }

private:
    void visit(const Sums& sums, int total, int used) {
        const int remaining = dimension - used;
        // Distinct integer subset sums require room for 0 through 255.
        if (total + remaining * cap - remaining * (remaining - 1) / 2 < subset_count - 1)
            return;

        int lower = weights[used - 1] + 1;
        if (remaining == 1)
            lower = std::max(lower, subset_count - 1 - total);
        const int upper = cap - remaining + 1;
        for (int weight = lower; weight <= upper; ++weight) {
            const Sums translated = sums << weight;
            if ((sums & translated).any())
                continue;
            weights[used] = weight;
            if (remaining > 1) {
                visit(sums | translated, total + weight, used + 1);
                continue;
            }
            ++checked;
            const int score = flippable_count(weights);
            if (score > max_score || score > 34) {
                std::cout << "score " << score;
                for (int entry : weights)
                    std::cout << ' ' << entry;
                std::cout << std::endl;
            }
            max_score = std::max(max_score, score);
            counterexamples += score > 34;
        }
    }

    const int cap;
    Weights weights{};
    std::uint64_t checked = 0;
    int max_score = 0;
    std::uint64_t counterexamples = 0;
};

} // namespace

int main(int argc, char** argv) {
    if (argc != 2 && argc != 4) {
        std::cerr << "Usage: bounded-flips CAP [FIRST LAST]\n";
        return 1;
    }
    const int cap = std::atoi(argv[1]);
    const int first = argc == 4 ? std::atoi(argv[2]) : 1;
    const int last = argc == 4 ? std::atoi(argv[3]) : cap - dimension + 1;
    if (cap > maximum_cap || first < 1 || first > last || last > cap - dimension + 1) {
        std::cerr << "Require 1 <= FIRST <= LAST <= CAP - 7 and CAP <= 134\n";
        return 1;
    }
    Search(cap).run(first, last);
}
