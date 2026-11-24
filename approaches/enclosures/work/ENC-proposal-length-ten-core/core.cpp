// Sharded outer-prefix / final signed-pair join. Input powers bound S*x^e.
// Uses only standard C++17 integer arithmetic; no floating point or 128-bit type.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <vector>

using I = std::int64_t;
using U = std::uint64_t;
constexpr I S = I{1} << 59;
constexpr int MAX_L = 10, MAX_D = 442;
static_assert(std::numeric_limits<I>::digits == 63 && std::numeric_limits<U>::digits == 64);
// Bounds checked on input: |prefix| <= 10*S, |pair| <= 2*S,
// band <= S + 10*S/16. This dominates every signed sum/difference,
// abs argument, and doubled band below. Count overflow aborts the job.
static_assert(MAX_L*S + 2*S + (S + MAX_L*(S/16)) < std::numeric_limits<I>::max());
void inc(U& n) {
    if (n==std::numeric_limits<U>::max()) throw std::overflow_error("counter overflow");
    ++n;
}
I mag(I a) { return a < 0 ? -a : a; }
void need(bool yes, const char* what) { if (!yes) throw std::runtime_error(what); }

struct Pair { I value; int next; std::int16_t a, b; }; // Signed exponent (1..D).
struct Engine {
    int L, D, c, first, final, shift = 0, mask;
    I band;
    std::array<I, MAX_D+1> low{}, high{};
    std::array<int, MAX_L> path{};
    std::array<U, MAX_L> visits{};
    U probes = 0, hits = 0;
    std::vector<int> heads;
    std::vector<Pair> pairs;

    // A monotone map from signed values to unsigned bins, including negative
    // boundaries. The unsigned sign-bit offset cannot overflow signed arithmetic.
    U key(I x) const { return (static_cast<U>(x) ^ (U{1} << 63)) >> shift; }
    int slot(U x) const {
        x ^= x >> 33; x *= UINT64_C(0xff51afd7ed558ccd);
        x ^= x >> 33; x *= UINT64_C(0xc4ceb9fe1a85ec53);
        return int((x ^ (x >> 33)) & U(mask));
    }

    void index() {
        int n = 4;
        while (n < 4*D*D) n *= 2;
        heads.assign(n, -1);
        mask = n-1;
        for (int a=1; a<=D; ++a) for (int b=a; b<=D; ++b)
            for (int s : {-1, 1}) for (int t : {-1, 1}) {
                if (a==b && s!=t) continue;
                I value = s*low[a] + t*low[b];
                int h = slot(key(value));
                pairs.push_back({value, heads[h], std::int16_t(s*a), std::int16_t(t*b)});
                heads[h] = int(pairs.size())-1;
            }
        need(pairs.size()==std::size_t(2*D*D),"incomplete pair table");
    }
    void match() {
        inc(hits);
        std::cout << "H";
        for (int k=0; k<L-c; ++k) std::cout << ' ' << path[k];
        std::cout << '\n';
    }
    void join(I p, int n, int last) {
        inc(probes);
        U begin = key(-p-band), end = key(-p+band);
        // bin width >= 2*band+1. At most two bins meet the CLOSED interval.
        for (U b=begin;; ++b) {
            for (int i=heads[slot(b)]; i>=0; i=pairs[i].next) {
                const auto &q=pairs[i];
                int a=q.a;
                if (std::abs(a)<std::abs(last) ||
                    (std::abs(a)==std::abs(last) && a!=last)) continue;
                // Test the key, too: two neighboring bins may hash to one slot.
                if (key(q.value)!=b || mag(p+q.value)>band) continue;
                path[n]=a; path[n+1]=q.b; match();
            }
            if (b==end) break;
        }
    }
    void visit(I p, int n, int last, int r) {
        inc(visits[r]);
        I distance=mag(p);
        if (distance>band+r*high[std::abs(last)]) return;
        if (!r) { match(); return; }
        if (r==2) { join(p,n,last); return; }
        for (int e=std::abs(last); e<=D && distance<=band+r*high[e]; ++e) {
            if (e!=std::abs(last) || last<0) {
                path[n]=-e; visit(p-low[e],n+1,-e,r-1);
            }
            if (e!=std::abs(last) || last>0) {
                path[n]=e; visit(p+low[e],n+1,e,r-1);
            }
        }
    }
    void run() {
        I tolerance;
        need(bool(std::cin >> L >> D >> c >> first >> final >> tolerance),"header");
        need(L>=2 && L<=MAX_L && D>=1 && D<=MAX_D && c>=1 && c<L &&
             first>=1 && first<=final && final<=D && tolerance>=0 && tolerance<=S,
             "out-of-range header");
        I width=0;
        for (int e=0; e<=D; ++e) {
            need(bool(std::cin >> low[e] >> high[e]),"short power table");
            need(0<=low[e] && low[e]<=high[e] && high[e]<=S,"power range");
            if (e==0) need(low[e]==S && high[e]==S,"power zero");
            else need(low[e]<=low[e-1] && high[e]<=high[e-1],"nonmonotone powers");
            width=std::max(width,high[e]-low[e]);
        }
        need(width<=S/16,"coarse table too wide");
        band=tolerance+L*width;
        while ((U{1} << shift) < U(2*band+1)) ++shift;
        if (L-c>=3 && c*S<=band+(L-c)*high[first]) index(); // join may be called only after a first exponent.
        for (int e=first; e<=final; ++e) {
            if (c*S>band+(L-c)*high[e]) break;
            path[0]=-e; visit(c*S-low[e],1,-e,L-c-1);
            path[0]=e;  visit(c*S+low[e],1,e,L-c-1);
        }
        std::cout << "END " << L << ' ' << D << ' ' << c << ' ' << first << ' '
                  << final << ' ' << tolerance << ' ' << width << ' ' << probes << ' ' << hits;
        for (int r=0; r<L; ++r) std::cout << ' ' << visits[r];
        std::cout << '\n';
    }
};

int main() {
    std::ios::sync_with_stdio(false);
    try { Engine e; e.run(); }
    catch (const std::exception& e) { std::cerr << e.what() << '\n'; return 1; }
    return 0;
}
