#include <boost/multiprecision/cpp_int.hpp>

#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
#include <unordered_map>

namespace {

using Integer = boost::multiprecision::cpp_int;
using Key = std::uint64_t;
using Frontier = std::unordered_map<Key, Integer>;
constexpr int max_columns = 12;

class StateLimit : public std::runtime_error {
public:
    using std::runtime_error::runtime_error;
};

struct Group {
    int load;
    int size;
    int start;
};

class Counter {
public:
    Counter(int columns, int row_limit, int last_row, std::size_t max_states, bool prune)
        : columns_(columns), row_limit_(row_limit), last_row_(last_row), max_states_(max_states), prune_(prune) {
        if (columns < 1 || columns > max_columns || row_limit < 1 || row_limit > columns ||
            last_row < 1) {
            throw std::invalid_argument("require 1 <= row limit <= columns <= 12 and rows >= 1");
        }
        bits_ = std::bit_width(static_cast<unsigned>(last_row));
        if (bits_ * columns > 64) {
            throw std::invalid_argument("the requested column loads do not fit in 64 bits");
        }
        mask_ = (Key{1} << bits_) - 1;
        for (int n = 0; n <= columns_; ++n) {
            binomial_[n][0] = binomial_[n][n] = 1;
            for (int k = 1; k < n; ++k) {
                binomial_[n][k] = binomial_[n - 1][k - 1] + binomial_[n - 1][k];
            }
        }
    }

    void run() const {
        Frontier frontier{{0, 1}};
        Integer expected = 1;
        unsigned row_choices = 0;
        for (int k = 0; k <= row_limit_; ++k) {
            row_choices += binomial_[columns_][k];
        }
        for (int row = 1; row <= last_row_; ++row) {
            Frontier next;
            next.reserve(frontier.size() + frontier.size() / 2);
            for (const auto& [key, count] : frontier) {
                std::array<Group, max_columns> groups;
                int used = 0;
                std::int64_t load_sum = 0;
                for (int i = 0; i < columns_; ++i) {
                    int load = static_cast<int>((key >> (bits_ * i)) & mask_);
                    load_sum += load;
                    if (used && groups[used - 1].load == load) {
                        ++groups[used - 1].size;
                    } else {
                        groups[used++] = {load, 1, i};
                    }
                }
                add_rows(groups.data(), groups.data() + used, row_limit_, key, 1, count, next,
                         load_sum, last_row_ - row);
                if (max_states_ && next.size() > max_states_) {
                    throw StateLimit("frontier state limit reached while building row " + std::to_string(row));
                }
            }
            frontier.swap(next);
            if (!prune_) {
                expected *= row_choices;
                Integer total = 0;
                for (const auto& [key, count] : frontier) {
                    total += count;
                }
                if (total != expected) {
                    throw std::logic_error("row count failed mass conservation");
                }
            }
            std::cout << "{\"n\":" << row << ",\"states\":" << frontier.size() << ",\"coefficients\":[";
            for (int k = 0; k <= std::int64_t(row) * row_limit_ / columns_; ++k) {
                Key diagonal = 0;
                for (int i = 0; i < columns_; ++i) {
                    diagonal |= Key(k) << (bits_ * i);
                }
                if (k > 0) {
                    std::cout << ',';
                }
                auto found = frontier.find(diagonal);
                if (found == frontier.end()) {
                    throw std::logic_error("a feasible diagonal state was not counted");
                }
                std::cout << found->second;
            }
            std::cout << "]}" << std::endl;
        }
    }

private:
    void add_rows(const Group* group, const Group* end, int budget, Key key, unsigned ways,
                  const Integer& count, Frontier& next, std::int64_t load_sum, int remaining) const {
        if (group == end || budget == 0) {
            if (prune_) {
                auto maximum = static_cast<std::int64_t>((key >> (bits_ * (columns_ - 1))) & mask_);
                auto minimum = static_cast<std::int64_t>(key & mask_);
                if (maximum - minimum > remaining ||
                    columns_ * maximum - load_sum > std::int64_t(row_limit_) * remaining) {
                    return;
                }
            }
            next[key] += count * ways;
            return;
        }
        add_rows(group + 1, end, budget, key, ways, count, next, load_sum, remaining);
        // Increment the last chosen positions in this tied group to keep the packed loads sorted.
        for (int chosen = 1; chosen <= std::min(budget, group->size); ++chosen) {
            int i = group->start + group->size - chosen;
            key += Key{1} << (bits_ * i);
            add_rows(group + 1, end, budget - chosen, key,
                     ways * binomial_[group->size][chosen], count, next, load_sum + chosen, remaining);
        }
    }

    int columns_;
    int row_limit_;
    int last_row_;
    std::size_t max_states_;
    bool prune_;
    int bits_;
    Key mask_;
    unsigned binomial_[max_columns + 1][max_columns + 1]{};
};
}  // namespace

int main(int argc, char** argv) {
    try {
        const bool prune = argc == 6 && std::string(argv[5]) == "--prune";
        if (argc != 4 && argc != 5 && !prune) {
            throw std::invalid_argument("usage: count_arrays ROW_LIMIT COLUMNS MAX_ROWS [MAX_STATES [--prune]]");
        }
        std::size_t max_states = argc >= 5 ? std::stoull(argv[4]) : 0;
        Counter(std::stoi(argv[2]), std::stoi(argv[1]), std::stoi(argv[3]), max_states, prune).run();
    } catch (const StateLimit& limit) {
        std::cerr << limit.what() << '\n';
        return 2;
    } catch (const std::exception& error) {
        std::cerr << error.what() << '\n';
        return 1;
    }
}
