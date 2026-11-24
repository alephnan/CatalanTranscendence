// The Python driver supplies certified floor approximations to scaled powers.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <map>
#include <stdexcept>
#include <string>
#include <vector>

using Integer = __int128_t;

Integer read_integer() {
    std::string token;
    if (!(std::cin >> token) || token.empty()) throw std::runtime_error("missing integer");
    Integer value = 0;
    for (char c : token) {
        if (c < '0' || c > '9') throw std::runtime_error("invalid nonnegative integer");
        if (value > (Integer{1} << 114)) throw std::overflow_error("input too large");
        value = 10 * value + (c - '0');
    }
    return value;
}

struct Term { int exponent, sign; };
struct Pair { Term first, second; };

class Search {
    // Powers are within one scale unit of the integer supplied for each exponent.
    int length, cap, bucket_bits;
    Integer bound;
    std::vector<Integer> power;
    std::array<Term, 16> prefix;
    std::map<Integer, std::vector<Pair>> pairs;
    // A small hashed bit table rules out empty pair buckets before the tree lookup.
    static constexpr unsigned filter_mask = (1u << 23) - 1;
    std::vector<uint64_t> occupied;
    uint64_t visited = 0, probes = 0, hits = 0;
    // For each hashed absolute three-term bucket retain the largest first
    // exponent. Hash collisions only enlarge the available set.
    static constexpr unsigned triple_mask = (1u << 26) - 1;
    std::vector<uint16_t> triple_last;
    static constexpr unsigned bloom_mask = (1u << 29) - 1;
    std::vector<uint64_t> bloom;
    static uint64_t mixed(Integer bucket) {
        auto u=static_cast<__uint128_t>(bucket);
        uint64_t v=static_cast<uint64_t>(u) ^ (static_cast<uint64_t>(u>>64)*UINT64_C(0x9e3779b97f4a7c15));
        v ^= v>>30; v *= UINT64_C(0xbf58476d1ce4e5b9);
        v ^= v>>27; v *= UINT64_C(0x94d049bb133111eb);
        return v ^ (v>>31);
    }
    static unsigned short_hash(Integer bucket) {
        auto u = static_cast<__uint128_t>(bucket);
        uint64_t folded = static_cast<uint64_t>(u) ^ static_cast<uint64_t>(u >> 64);
        folded ^= folded >> 30;
        folded *= UINT64_C(0xbf58476d1ce4e5b9);
        folded ^= folded >> 27;
        return static_cast<unsigned>(folded);
    }

    void build_triples() {
        for (int e=0; e<=cap; ++e)
            for (int f=e; f<=cap; ++f)
                for (int g=f; g<=cap; ++g)
                    for (int s : {-1,1})
                        for (int t : {-1,1}) {
                            if ((f==e && s!=1) || (f==g && s!=t)) continue;
                            Integer value=power[e]+s*power[f]+t*power[g];
                            Integer mag=value>=0 ? value : -value;
                            // e increases, so this assignment computes a maximum.
                            Integer bucket=mag>>bucket_bits;
                            triple_last[short_hash(bucket) & triple_mask] = e+1;
                            const uint64_t h=mixed(bucket);
                            for (unsigned b : {unsigned(h) & bloom_mask,unsigned(h>>33) & bloom_mask})
                                bloom[b>>6] |= uint64_t{1}<<(b&63);
                        }
    }

    bool possible_triple(Integer distance, int first) const {
        Integer low = std::max<Integer>(0,distance-bound) >> bucket_bits;
        Integer high = (distance+bound) >> bucket_bits;
        for (Integer bucket=low; bucket<=high; ++bucket) {
                const uint64_t h=mixed(bucket);
                unsigned a=unsigned(h)&bloom_mask, b=unsigned(h>>33)&bloom_mask;
                if ((bloom[a>>6] & (uint64_t{1}<<(a&63))) &&
                    (bloom[b>>6] & (uint64_t{1}<<(b&63))) &&
                    triple_last[short_hash(bucket) & triple_mask]>first) return true;
            }
        return false;
    }

    void build_pairs() {
        for (int e = 0; e <= cap; ++e)
            for (int f = e; f <= cap; ++f)
                for (int s : {-1, 1})
                    for (int t : {-1, 1}) {
                        if (e == f && s != t) continue;
                        Integer bucket = (s * power[e] + t * power[f]) >> bucket_bits;
                        pairs[bucket].push_back({{e,s},{f,t}});
                        unsigned bit = short_hash(bucket) & filter_mask;
                        occupied[bit >> 6] |= uint64_t{1} << (bit & 63);
                    }
    }

    void match(int used, Integer sum) {
        ++probes;
        auto [last, sign] = prefix[used-1];
        Integer low = (-sum-bound) >> bucket_bits;
        Integer high = (-sum+bound) >> bucket_bits;
        for (Integer bucket=low; bucket<=high; ++bucket) {
            unsigned bit = short_hash(bucket) & filter_mask;
            if (!(occupied[bit >> 6] & (uint64_t{1} << (bit & 63)))) continue;
            auto it = pairs.find(bucket);
            if (it == pairs.end()) continue;
            for (auto [a,b] : it->second) {
                if (a.exponent < last || (a.exponent == last && a.sign != sign)) continue;
                Integer value = sum + a.sign*power[a.exponent] + b.sign*power[b.exponent];
                if (value < -bound || value > bound) continue;
                prefix[used] = a;
                prefix[used+1] = b;
                ++hits;
                std::cout << "candidate";
                for (int j=0; j<length; ++j)
                    std::cout << ' ' << prefix[j].sign*(prefix[j].exponent+1);
                std::cout << '\n';
            }
        }
    }

    void visit(int used, Integer sum) {
        ++visited;
        auto [last, last_sign] = prefix[used-1];
        int remaining = length-used;
        Integer distance = sum >= 0 ? sum : -sum;
        if (distance > bound + remaining*power[last]) return;
        if (remaining == 2) { match(used,sum); return; }
        if (remaining == 3 && !possible_triple(distance,last)) return;
        for (int e=last; e<=cap && distance<=bound+remaining*power[e]; ++e) {
            for (int s : {-1,1}) {
                if (e==last && s!=last_sign) continue;
                prefix[used] = {e,s};
                visit(used+1, sum+s*power[e]);
            }
        }
    }

public:
    Search(int l, int d, int bits, Integer b, std::vector<Integer> p)
        : length(l), cap(d), bucket_bits(bits), bound(b), power(std::move(p)),
          occupied((filter_mask+1)/64), triple_last(triple_mask+1), bloom((bloom_mask+1)/64) {}
    void run() {
        build_pairs();
        build_triples();
        prefix[0]={0,1};
        visit(1, power[0]);
        std::cout << "visited " << visited << " probes " << probes << " candidates " << hits << '\n';
    }
};

int main() {
    int length, cap, bucket_bits;
    if (!(std::cin >> length >> cap >> bucket_bits) || length<3 || length>15 ||
        cap<0 || cap>2048 || bucket_bits<0 || bucket_bits>120) return 1;
    Integer bound=read_integer();
    std::vector<Integer> powers;
    for (int i=0; i<=cap; ++i) powers.push_back(read_integer());
    Search(length,cap,bucket_bits,bound,std::move(powers)).run();
}
