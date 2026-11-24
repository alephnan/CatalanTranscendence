#include <gmpxx.h>
#include <algorithm>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <vector>

using Integer = mpz_class;

struct Filter {
    Integer bound;
    std::vector<Integer> v;
};

Integer read_hex(std::istream& in) {
    std::string token;
    if (!(in >> token)) throw std::runtime_error("incomplete input");
    return Integer(token, 16);
}

int main(int argc, char** argv) try {
    if (argc != 2 && argc != 4)
        throw std::runtime_error("usage: outlier_scan config [signature_file maximum_degree]");
    std::ofstream signatures;
    int maximum_degree = 0;
    if (argc == 4) {
        signatures.open(argv[2], std::ios::binary);
        if (!signatures) throw std::runtime_error("failed to open signature output");
        maximum_degree = std::stoi(argv[3]);
    }
    std::ifstream in(argv[1]);
    int d, b, m, guard, filters;
    if (!(in >> d >> b >> m >> guard >> filters))
        throw std::runtime_error("missing dimensions");
    if (b <= 0 || m <= 0 || guard <= 0 || d <= 0 ||
        b % GMP_NUMB_BITS || guard % GMP_NUMB_BITS || GMP_NAIL_BITS)
        throw std::runtime_error("block width and guard must be positive limb multiples");
    if (static_cast<long long>(b)*m+guard > std::numeric_limits<int>::max())
        throw std::runtime_error("fixed precision exceeds the indexing range");
    static_assert(std::numeric_limits<unsigned long>::digits >= 56,
                  "signature extraction requires a 56-bit unsigned long");
    const int bits = b*m+guard;
    const Integer scale = Integer(1)<<bits;
    const Integer q = Integer(1)<<b;
    const Integer half = q/2;
    const Integer low_g = read_hex(in), high_g = read_hex(in);
    const Integer tail_bound = read_hex(in);
    if (!(low_g > 0 && low_g < high_g && high_g*16 < scale*15))
        throw std::runtime_error("invalid input interval");
    // After multiplication the width increases by at most
    // (high_g/scale)*old_width + (high_g-low_g)+2.
    if ((high_g-low_g+2)*16 >= (Integer(1)<<(guard-1)))
        throw std::runtime_error("uncertified guard width");
    std::vector<Filter> rows(filters);
    for (auto& row : rows) {
        row.bound = read_hex(in);
        for (int j=0; j<m; ++j) row.v.push_back(read_hex(in));
    }
    const Integer tail_threshold = (2*tail_bound+1)<<(guard-1);
    std::vector<Integer> digits(m);
    std::vector<long> rejected(filters, 0);
    Integer low=scale, high=scale, product, nearest;
    long survivors = 0;
    for (int degree=1;; ++degree) {
        mpz_mul(product.get_mpz_t(), low.get_mpz_t(), low_g.get_mpz_t());
        mpz_fdiv_q_2exp(low.get_mpz_t(), product.get_mpz_t(), bits);
        mpz_mul(product.get_mpz_t(), high.get_mpz_t(), high_g.get_mpz_t());
        mpz_cdiv_q_2exp(high.get_mpz_t(), product.get_mpz_t(), bits);
        if (degree <= d) continue;
        if (maximum_degree > 0 && degree > maximum_degree) {
            std::cout << "CAP " << degree << std::endl;
            return 0;
        }
        if (high < tail_threshold) {
            std::cout << "TAIL " << degree << " SURVIVORS " << survivors << " REJECTIONS";
            for (auto count : rejected) std::cout << ' ' << count;
            std::cout << std::endl;
            return 0;
        }
        const auto limbs = mpz_limbs_read(low.get_mpz_t());
        const int limb_count = mpz_size(low.get_mpz_t());
        for (int j=0; j<m; ++j) {
            const int shift = bits-(j+1)*b;
            const bool round = mpz_tstbit(low.get_mpz_t(), shift-1);
            // Width is less than half of every rounding step. The decision
            // changes only on a lower-0 to upper-1 halfway-bit transition.
            if (!round && mpz_tstbit(high.get_mpz_t(), shift-1))
                throw std::runtime_error("ambiguous digit at d="+std::to_string(degree)+
                                         ", block="+std::to_string(j+1));
            const int start=shift/GMP_NUMB_BITS;
            const int length=std::min(b/GMP_NUMB_BITS, limb_count-start);
            if (length > 0)
                mpz_import(digits[j].get_mpz_t(), length, -1, sizeof(mp_limb_t), 0, 0,
                           limbs+start);
            else digits[j]=0;
            if (round) ++digits[j]; // q represents zero, equally valid modulo q.
        }
        bool pass = true;
        for (int i=0; i<filters; ++i) {
            nearest = 0;
            for (int j=0; j<m; ++j)
                mpz_addmul(nearest.get_mpz_t(), rows[i].v[j].get_mpz_t(), digits[j].get_mpz_t());
            mpz_fdiv_r_2exp(nearest.get_mpz_t(), nearest.get_mpz_t(), b);
            if (signatures.is_open()) {
                // Store only the first 56 bits. The Python comparison widens
                // each modular interval by the number of signed summands.
                if (b < 56) throw std::runtime_error("signature needs b >= 56");
                mpz_fdiv_q_2exp(nearest.get_mpz_t(), nearest.get_mpz_t(), b-56);
                std::uint64_t value = mpz_get_ui(nearest.get_mpz_t());
                unsigned char bytes[7];
                for (int k=0;k<7;++k) {
                    bytes[k] = static_cast<unsigned char>(value & 255);
                    value >>= 8;
                }
                signatures.write(reinterpret_cast<char*>(bytes), 7);
                continue;
            }
            if (nearest > half) nearest -= q;
            if (abs(nearest) > rows[i].bound) {
                ++rejected[i];
                pass = false;
                break;
            }
        }
        if (signatures.is_open()) {
            if (!signatures) throw std::runtime_error("signature output interrupted");
            continue;
        }
        if (pass) {
            ++survivors;
            std::cout << "CANDIDATE " << degree << std::hex;
            for (const auto& digit : digits) std::cout << ' ' << digit;
            std::cout << std::dec << '\n';
        }
    }
} catch (const std::exception& error) {
    std::cerr << error.what() << '\n';
    return 1;
}
