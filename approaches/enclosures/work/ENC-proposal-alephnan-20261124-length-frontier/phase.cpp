// Exact search for short integer polynomials at a fixed x in (0,1).
// The driver certifies p[j] <= S*x^j <= p[j]+1, including negative j.
#include <algorithm>
#include <array>
#include <atomic>
#include <bit>
#include <cstdint>
#include <cstdlib>
#include <functional>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <syncstream>
#include <thread>
#include <vector>

using Wide = __int128_t;
using u64 = std::uint64_t;
constexpr Wide scale = Wide{1} << 104;
constexpr int min_exponent = -32, max_exponent = 1024;
constexpr int max_length = 15;
using Word = std::array<int, max_length>;

Wide absolute(Wide v) { return v < 0 ? -v : v; }

Wide nonnegative(const std::string& s) {
    if (s.empty()) throw std::invalid_argument("missing number");
    Wide n = 0;
    for (char c : s) {
        if (c < '0' || c > '9' || n > (Wide{1} << 125) / 10)
            throw std::invalid_argument("out-of-range input");
        n = 10 * n + c - '0';
    }
    return n;
}

int bit_length(Wide n) {
    u64 high = static_cast<u64>(n >> 64);
    return high ? 64 + std::bit_width(high) : std::bit_width(static_cast<u64>(n));
}

struct Ratio {
    // Normalize the denominator to about 50 bits, rounding its two ends
    // outward. Two precomputed reciprocals bound every subsequent division.
    int shift = 0;
    u64 lower_reciprocal = 0, upper_reciprocal = 0;
    Wide down(Wide a) const { return shift >= 0 ? a >> shift : a << -shift; }
    Wide up(Wide a) const {
        if (shift <= 0) return a << -shift;
        return (a + (Wide{1} << shift) - 1) >> shift;
    }
    void initialize(Wide p) {
        if (!p) return;
        shift = bit_length(p) - 50;
        Wide divisor_lo = down(p), divisor_hi = up(p + 1);
        Wide numerator = Wide{1} << 96;
        lower_reciprocal = numerator / divisor_hi;
        upper_reciprocal = (numerator + divisor_lo - 1) / divisor_lo;
    }
    u64 lower(Wide a, int fraction_bits) const {
        Wide value=down(a);
        if (value > std::numeric_limits<u64>::max()) throw std::overflow_error("ratio numerator");
        return (__uint128_t(u64(value)) * lower_reciprocal) >> (96 - fraction_bits);
    }
    u64 upper(Wide a, int fraction_bits) const {
        Wide value=up(a);
        if (value > std::numeric_limits<u64>::max()) throw std::overflow_error("ratio numerator");
        return (__uint128_t(u64(value)) * upper_reciprocal) >> (96 - fraction_bits);
    }
};

class Powers {
    std::array<Wide, max_exponent - min_exponent + 1> table{};
    std::array<Ratio, max_exponent - min_exponent + 1> ratios{};
    std::array<std::array<short,256>,126> guesses{};
public:
    Wide operator[](int n) const { return table.at(n - min_exponent); }
    const Ratio& ratio(int n) const { return ratios.at(n - min_exponent); }
    void read() {
        for (std::size_t i = 0; i < table.size(); ++i) {
            std::string s;
            if (!(std::cin >> s)) throw std::invalid_argument("incomplete power table");
            table[i] = nonnegative(s);
            if (i && table[i] > table[i-1]) throw std::invalid_argument("power order");
            ratios[i].initialize(table[i]);
        }
        // The phase window/checks below are chosen for the actual Catalan
        // input. Radius-checked phase insertions also verify its support.
        if ((*this)[0] != scale || (*this)[min_exponent] <= 8*scale ||
            (*this)[max_exponent] != 0) throw std::invalid_argument("power range");
        for (int bits=1; bits<126; ++bits) {
            int shift=std::max(0,bits-8);
            for (int top=1; top<256; ++top) {
                Wide value=Wide{top} << shift;
                auto it=std::upper_bound(table.begin(),table.end(),value,std::greater<Wide>());
                guesses[bits][top]=static_cast<short>(std::max<int>(min_exponent,
                    int(it-table.begin())+min_exponent-1));
            }
        }
    }
    int center(Wide v) const {
        // Index by the leading eight bits. The lower end of this bin
        // gives an exponent at least as large as the exact centered one.
        int bits=bit_length(v), top=int(v >> std::max(0,bits-8));
        int n=guesses[bits][top];
        while (v > (*this)[n]) --n;
        return n;
    }
};

class TailPhases {
    const Powers& powers;
    int amount, cutoff, precision;
    u64 first_bin, last_bin;
    bool larger_offsets;
    bool unrestricted = false;
    // Prefix counts over groups of 64 words accelerate interval queries.
    std::vector<u64> words;
    std::vector<unsigned> groups;
    void insert(u64 low, u64 high) {
        if (high < first_bin || low > last_bin) return;
        low = std::max(low, first_bin) - first_bin;
        high = std::min(high, last_bin) - first_bin;
        std::size_t i = low / 64, j = high / 64;
        const u64 bottom = ~u64{0} << (low % 64);
        const u64 top = ~u64{0} >> (63 - high % 64);
        if (i == j) { words[i] |= bottom & top; return; }
        words[i] |= bottom;
        words[j] |= top;
        std::fill(words.begin()+i+1, words.begin()+j, ~u64{0});
    }
    void add_shape(Wide v, int missing) {
        v = absolute(v);
        // All missing powers have exponent above the cutoff. Each kept
        // power differs from its integer approximation by at most one.
        Wide error = amount + missing * (powers[cutoff] + 1);
        if (v <= 2*error) { unrestricted = true; return; }
        int n = powers.center(v);
        if (n-2 < min_exponent || n+2 >= max_exponent || !powers[n+2]) {
            unrestricted = true; return;
        }
        if (powers.ratio(n-2).upper(v+error,precision) >= first_bin ||
            powers.ratio(n+2).lower(v-error,precision) <= last_bin) {
            unrestricted = true; return;
        }
        for (int k = n-1; k <= n+1; ++k)
            insert(powers.ratio(k).lower(v-error,precision), powers.ratio(k).upper(v+error,precision));
    }
    void generate(Wide v, int count, int last, int sign) {
        if (unrestricted) return;
        if (larger_offsets || count == amount) add_shape(v, amount-count);
        if (count == amount) return;
        for (int j = last; j <= cutoff; ++j) {
            if (j != last || sign < 0) generate(v-powers[j], count+1, j, -1);
            if (j != last || sign > 0) generate(v+powers[j], count+1, j, 1);
        }
    }
    bool intersects(u64 low, u64 high) const {
        low -= first_bin;
        high -= first_bin;
        std::size_t i = low/64, j = high/64;
        u64 bottom = ~u64{0} << (low%64);
        u64 top = ~u64{0} >> (63-high%64);
        if (i == j) return words[i] & bottom & top;
        if ((words[i]&bottom) || (words[j]&top)) return true;
        ++i;
        while (i < j && i%64) if (words[i++]) return true;
        while (i < j && j%64) if (words[--j]) return true;
        return i < j && groups[j/64] != groups[i/64];
    }
public:
    TailPhases(const Powers& p, int r, int limit, int bits)
        : powers(p), amount(r), cutoff(std::min(r==5 ? 290 : 300,limit)), precision(bits),
          first_bin(117*(u64{1}<<bits)/128), last_bin(257*(u64{1}<<bits)/256),
          larger_offsets(limit > cutoff),
          words((last_bin-first_bin)/64+1) {
        generate(scale, 1, 0, 1);
        groups.resize((words.size()+63)/64+1);
        for (std::size_t j=0; j<words.size(); ++j)
            if (words[j]) ++groups[j/64+1];
        for (std::size_t j=1; j<groups.size(); ++j) groups[j] += groups[j-1];
    }
    bool possible(Wide distance, Wide bound) const {
        Wide error = bound + amount;
        if (unrestricted || distance <= (error << 12)) return true;
        int n = powers.center(distance);
        u64 low = powers.ratio(n).lower(distance-error,precision);
        u64 high = powers.ratio(n).upper(distance+error,precision);
        if (low < first_bin || high > last_bin) return true;
        return intersects(low, high);
    }
};

struct Pair { Wide sum; int first, second; };
struct Prefix { Word terms{}; int remaining, next; Wide sum; };

class Search {
    const Powers& p;
    int length, limit;
    Wide bound;
    std::vector<TailPhases> phases;
    std::vector<Pair> pairs;
    std::vector<Prefix> jobs;
    void generate(Prefix& prefix, std::vector<Word>& matches, bool partition) {
        int r = prefix.remaining, first = prefix.next;
        int used = length-r;
        Wide sum = prefix.sum, distance = absolute(sum);
        if (!r) { if (distance <= bound) matches.push_back(prefix.terms); return; }
        if (first > limit || distance > bound+r*p[first]) return;
        if (partition && used >= (length >= 13 ? 4 : 3)) { jobs.push_back(prefix); return; }
        if (r >= 2 && std::size_t(r-2) < phases.size() &&
            !phases[r-2].possible(distance,bound)) return;
        if (r == 1) {
            // Include equality at both ends of the sorted power range.
            int j = first;
            if (distance > bound) {
                j = std::max(j,p.center(distance+bound));
                while (j<=limit && p[j]>distance+bound) ++j;
            }
            for (; j<=limit && p[j]>=distance-bound; ++j)
                for (int sign : {-1,1})
                    if (absolute(sum+sign*p[j])<=bound) {
                        prefix.terms[used]=sign*(j+1);
                        matches.push_back(prefix.terms);
                    }
            return;
        }
        if (r == 2) {
            auto it = std::lower_bound(pairs.begin(),pairs.end(),-sum-bound,
                [](const Pair& a, Wide v){return a.sum<v;});
            for (; it!=pairs.end() && it->sum<=-sum+bound; ++it) {
                if (std::abs(it->first)-1<first) continue;
                prefix.terms[used]=it->first;
                prefix.terms[used+1]=it->second;
                matches.push_back(prefix.terms);
            }
            return;
        }
        // At one exponent choose a whole nonzero coefficient, hence all
        // equal exponents have one sign and the next exponent is larger.
        for (int j = first; j<=limit && distance<=bound+r*p[j]; ++j) {
            for (int sign : {-1,1}) {
                Wide w = sum;
                for (int copies=1; copies<=r; ++copies) {
                    w += sign*p[j];
                    prefix.terms[used+copies-1] = sign*(j+1);
                    Wide capacity=bound+(r-copies)*p[j+1];
                    // Increasing this multiplicity moves further in the
                    // chosen sign, while the remaining capacity decreases.
                    if (sign*w > capacity) break;
                    if (-sign*w > capacity) continue;
                    prefix.remaining = r-copies;
                    prefix.next = j+1;
                    prefix.sum = w;
                    generate(prefix,matches,partition);
                }
            }
        }
        prefix.remaining=r;
        prefix.next=first;
        prefix.sum=sum;
    }
public:
    Search(const Powers& powers, int n, int d, Wide b)
      : p(powers), length(n), limit(d), bound(b) {
        phases.reserve(4);
        phases.emplace_back(p,2,limit,30);
        phases.emplace_back(p,3,limit,32);
        phases.emplace_back(p,4,limit,length >= 12 ? 34 : 32);
        if (length >= 13) phases.emplace_back(p,5,limit,35);
        for (int e=0; e<=limit; ++e)
            for (int f=e; f<=limit; ++f)
                for (int s : {-1,1}) for (int t : {-1,1}) {
                    if (e==f && s!=t) continue;
                    pairs.push_back({s*p[e]+t*p[f],s*(e+1),t*(f+1)});
                }
        std::sort(pairs.begin(), pairs.end(),
            [](const Pair& a,const Pair& b){return a.sum<b.sum;});
    }
    std::vector<Word> run(unsigned workers, bool journal) {
        std::vector<Word> result;
        for (int a=1; a<=length; ++a) {
            Prefix prefix{{},length-a,1,a*scale};
            std::fill_n(prefix.terms.begin(),a,1);
            generate(prefix,result,true);
        }
        // Journal record 0 covers any matches finished during partitioning.
        // Remaining records correspond in deterministic order to disjoint jobs.
        std::vector<bool> done(journal ? jobs.size()+1 : 0);
        auto record = [&](std::size_t job, const std::vector<Word>& words, std::size_t from) {
            std::osyncstream out(std::cout);
            out << "job " << job << ' ' << words.size()-from;
            for (std::size_t i=from; i<words.size(); ++i)
                for (int k=0; k<length; ++k) out << ' ' << words[i][k];
            out << std::endl;
        };
        if (journal) {
            std::size_t count, job;
            if (!(std::cin>>count) || count>done.size()) throw std::invalid_argument("job count");
            for (std::size_t i=0; i<count; ++i) {
                if (!(std::cin>>job) || job>=done.size() || done[job])
                    throw std::invalid_argument("job identifier");
                done[job]=true;
            }
            std::cout << "jobs " << done.size() << std::endl;
            if (!done[0]) record(0,result,0);
        }
        // Each job owns disjoint prefixes. All tables are read-only here.
        std::vector<std::thread> threads;
        std::vector<std::vector<Word>> found(workers);
        std::atomic<std::size_t> next{}, completed{journal ? std::size_t(std::count(done.begin()+1,done.end(),true)) : 0};
        const bool report = length >= 13;
        const auto interval = std::max<std::size_t>(1,jobs.size()/20);
        if (report) std::cerr << "phase tables ready, " << jobs.size() << " prefixes\n";
        for (unsigned id=0; id<workers; ++id) threads.emplace_back([&,id] {
            for (;;) {
                size_t k=next.fetch_add(1);
                if (k>=jobs.size()) break;
                if (journal && done[k+1]) continue;
                auto before=found[id].size();
                generate(jobs[k],found[id],false);
                if (journal) record(k+1,found[id],before);
                if (report) {
                    auto count=completed.fetch_add(1)+1;
                    if (count%interval==0 || count==jobs.size())
                        std::osyncstream(std::cerr) << "completed " << count << "/" << jobs.size() << "\n";
                }
            }
        });
        for (auto& thread:threads) thread.join();
        for (auto& batch:found) result.insert(result.end(),batch.begin(),batch.end());
        std::sort(result.begin(),result.end());
        return result;
    }
};
int main(int argc, char** argv) {
    bool journal=argc==2 && std::string(argv[1])=="--journal";
    if (argc!=1 && !journal) return 1;
    int length, limit, threads;
    std::string value;
    if (!(std::cin>>length>>limit>>threads>>value) || length<3 || length>max_length ||
        limit<0 || limit>=max_exponent-1 || threads<1 || threads>32) return 1;
    Wide bound=nonnegative(value);
    if (bound>scale/4) return 1;
    Powers p;
    p.read();
    Search search(p,length,limit,bound);
    auto result=search.run(threads,journal);
    if (journal) return 0;
    for (const auto& word : result) {
        std::cout << "candidate";
        for (int k=0;k<length;++k) std::cout << ' ' << word[k];
        std::cout << '\n';
    }
}
