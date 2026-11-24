// Enumerate invertible sizes for the compressed moments, modulo each prime.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>

using Residues = std::vector<int>;
using Wide = std::int64_t;

Residues squared_moments(int prime, int last_index, const Residues& inverses) {
    Residues factorial(prime, 1), inverse_factorial(prime, 1);
    for (int i = 1; i < prime; ++i) {
        factorial[i] = Wide(i) * factorial[i - 1] % prime;
        inverse_factorial[i] = Wide(inverses[i]) * inverse_factorial[i - 1] % prime;
    }
    // The upper argument is below 2p. Its leading base-p digit is 0 or 1.
    auto choose = [&](int top, int bottom) -> int {
        if (bottom < 0 || bottom > top || bottom % prime > top % prime) return 0;
        return Wide(factorial[top % prime]) * inverse_factorial[bottom % prime]
               % prime * inverse_factorial[(top - bottom) % prime] % prime;
    };

    Residues moments(last_index + 1);
    for (int odd : {1, 3, 5, 7}) {
        int cutoff = (odd * prime - 1) / 2;
        int weight = Wide(inverses[odd]) * inverses[odd] % prime;
        if (odd % 4 == 3) weight = prime - weight;
        int tail = 0, inverse_power = 1;
        for (int j = 0; j < last_index; ++j) {
            inverse_power = Wide(inverse_power) * inverses[2] % prime;
            int increment = 2 * choose(j, cutoff - j) + choose(j, cutoff - j - 1);
            tail = (tail + Wide(inverse_power) * increment) % prime;
            moments[j + 1] = (moments[j + 1] + Wide(weight) * tail) % prime;
        }
    }
    for (auto& entry : moments) entry = Wide(entry) * entry % prime;
    return moments;
}

std::vector<bool> regular_sizes(const Residues& moments, int shift, int maximum,
                                int prime, const Residues& inverses) {
    // Berlekamp-Massey. Each strict increase in order gives a regular size.
    const int length = 2 * maximum - 1;
    Residues current(length + 1), previous(length + 1);
    current[0] = previous[0] = 1;
    int order = 0, delay = 1, previous_inverse = 1;
    int current_degree = 0, previous_degree = 0;
    std::vector<bool> regular(maximum + 1, false);
    for (int k = 0; k < length; ++k) {
        Wide sum = moments[shift + k];
        for (int i = 1; i <= std::min(k, current_degree); ++i) {
            sum += Wide(current[i]) * moments[shift + k - i];
        }
        int discrepancy = sum % prime;
        if (discrepancy == 0) {
            ++delay;
            continue;
        }
        bool increases_order = 2 * order <= k;
        Residues saved;
        if (increases_order) saved.assign(current.begin(), current.begin() + current_degree + 1);
        int multiplier = Wide(prime - discrepancy) * previous_inverse % prime;
        for (int i = 0; i <= previous_degree; ++i) {
            int& coefficient = current[delay + i];
            coefficient = (coefficient + Wide(multiplier) * previous[i]) % prime;
        }
        current_degree = std::max(current_degree, delay + previous_degree);
        if (increases_order) {
            order = k + 1 - order;
            if (order <= maximum) regular[order] = true;
            std::copy(saved.begin(), saved.end(), previous.begin());
            previous_degree = static_cast<int>(saved.size()) - 1;
            previous_inverse = inverses[discrepancy];
            delay = 1;
        } else {
            ++delay;
        }
    }
    return regular;
}

int main(int argc, char** argv) {
    // This bound also keeps every unreduced dot product below 2^63.
    if (argc != 2) return 1;
    const int maximum = std::stoi(argv[1]);
    if (maximum < 1 || maximum > 5000) return 1;
    const int upper = 4 * maximum;
    std::vector<bool> is_prime(upper + 1, true);
    for (int i = 2; i * i <= upper; ++i) {
        if (is_prime[i]) {
            for (int multiple = i * i; multiple <= upper; multiple += i) is_prime[multiple] = false;
        }
    }
    for (int prime = 11; prime <= upper; prime += 2) {
        if (!is_prime[prime]) continue;
        int last = std::min(maximum, prime - 1);
        Residues inverses(prime);
        inverses[1] = 1;
        for (int i = 2; i < prime; ++i) {
            inverses[i] = prime - Wide(prime / i) * inverses[prime % i] % prime;
        }
        auto moments = squared_moments(prime, 2 * last - 1, inverses);
        for (int shift : {0, 1}) {
            int first = (prime + 4) / 4 + 1 - shift;
            auto regular = regular_sizes(moments, shift, last, prime, inverses);
            // Report the entire interval using its (typically few) missing sizes.
            std::cout << prime << ' ' << shift << ' ' << first << ' ' << last;
            for (int n = first; n <= last; ++n) {
                if (!regular[n]) std::cout << ' ' << n;
            }
            std::cout << '\n';
        }
    }
}
