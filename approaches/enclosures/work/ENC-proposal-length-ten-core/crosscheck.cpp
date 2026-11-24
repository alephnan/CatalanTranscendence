// Alternative fixed core: whole coefficients, last two DISTINCT exponents,
// sorted exact suffix values; the residue bitset may cause false positives only.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <utility>
#include <vector>

using I=std::int64_t; using U=std::uint64_t;
#ifndef CC_DEGREE
#define CC_DEGREE 441
#endif
#ifndef CC_LENGTH
#define CC_LENGTH 10
#endif
#ifndef CC_BITS
#define CC_BITS 24
#endif
constexpr int D=CC_DEGREE, L=CC_LENGTH;
static_assert(D>=1 && D<=441 && L>=2 && L<=10);
constexpr I S=100000000000000000LL, BAND=10, OFFSET=12*S;
constexpr unsigned BITS=CC_BITS, MASK=(1u<<BITS)-1;
static_assert(BITS>=4 && BITS<=24);
static_assert(OFFSET+L*S+BAND<std::numeric_limits<I>::max());
using Term=std::pair<int,int>;
struct Record { I value; std::int16_t a,b; std::int8_t u,v; };
I ab(I n) { return n<0 ? -n : n; }
void fail(const char* s) { throw std::runtime_error(s); }
void inc(U& n) { if (n==std::numeric_limits<U>::max()) fail("counter overflow"); ++n; }

struct Index {
    std::vector<Record> sorted;
    std::vector<unsigned char> bits;
    static unsigned residue(I a) { return unsigned((U(a+OFFSET)>>5)&MASK); }
    bool maybe(I a) const {
        unsigned i=residue(a); return (bits[i/8] & (1u<<(i%8)))!=0;
    }
    void init(int weight, const std::array<I,D+1>& A) {
        bits.assign((1u<<BITS)/8,0);
        sorted.reserve(std::size_t(2*D*(D-1)*(weight-1)));
        for (int u=1; u<weight; ++u) for (int a=1; a<D; ++a)
            for (int b=a+1; b<=D; ++b) for (int sa : {-1,1}) for (int sb : {-1,1}) {
                int m=u*sa,n=(weight-u)*sb;
                I v=m*A[a]+n*A[b];
                sorted.push_back({v, std::int16_t(a),std::int16_t(b),std::int8_t(m),std::int8_t(n)});
                unsigned t=residue(v); bits[t/8] |= static_cast<unsigned char>(1u<<(t%8));
            }
        if (sorted.size()!=std::size_t(2*D*(D-1)*(weight-1))) fail("pair count");
        std::sort(sorted.begin(),sorted.end(),[](const Record& a,const Record& b){
            return a.value<b.value;
        });
    }
};

struct Check {
    std::array<I,D+1> A{};
    std::array<Index,L> idx;
    std::array<Term,L> tr{};
    U visited=0, looked=0, candidates=0;
    void emit(int n) {
        inc(candidates); std::cout<<"H";
        for (int i=0;i<n;++i) std::cout<<' '<<tr[i].first<<' '<<tr[i].second;
        std::cout<<'\n';
    }
    void visit(int n, I p, int last, int r) {
        inc(visited);
        if (r<2 || last+2>D || ab(p)>r*A[last+1]+BAND) return;
        const auto &ix=idx[r];
        I l=-p-BAND, h=-p+BAND;
        // [l,h] is 21 consecutive integers; it meets at most two width-32 bins.
        if (ix.maybe(l) || ix.maybe(h)) {
            inc(looked);
            auto it=std::lower_bound(ix.sorted.begin(),ix.sorted.end(),l,
                [](const Record& rec,I target){return rec.value<target;});
            for (;it!=ix.sorted.end() && it->value<=h;++it) if (it->a>last) {
                tr[n]={it->a,it->u}; tr[n+1]={it->b,it->v}; emit(n+2);
            }
        }
        // Use one WHOLE next coefficient; preserve two distinct later terms.
        if (r<3) return;
        for (int e=last+1;e<=D-2 && ab(p)<=r*A[e]+BAND;++e)
            for (int m=1;m<=r-2;++m) {
                tr[n]={e,m}; visit(n+1,p+m*A[e],e,r-m);
                tr[n]={e,-m}; visit(n+1,p-m*A[e],e,r-m);
            }
    }
    void run() {
        for (int i=0;i<=D;++i) {
            if (!(std::cin>>A[i]) || A[i]<0 || A[i]>S ||
                (i && A[i]>A[i-1])) fail("bad anchor");
        }
        if (A[0]!=S) fail("unit");
        for (int r=2;r<=L-1;++r) idx[r].init(r,A);
        for(int c=1;c<L;++c) {
            tr[0]={0,c}; int r=L-c;
            // Exactly one distinct positive exponent, excluded from the pair split.
            for (int e=1;e<=D;++e) for (int s : {-1,1}) if (ab(c*S+s*r*A[e])<=BAND) {
                tr[1]={e,s*r}; emit(2);
            }
            visit(1,c*S,0,r);
        }
        // Q=L is the only no-positive-exponent case; L*S>BAND.
        std::cout<<"END "<<visited<<' '<<looked<<' '<<candidates<<'\n';
    }
};

int main() {
    std::ios::sync_with_stdio(false);
    try { Check c; c.run(); }
    catch(const std::exception& e) { std::cerr<<e.what()<<'\n';return 1; }
}
