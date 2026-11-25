// Exact circular bucket join of two upper units and two or three lower units.
// The input stores 56-bit compressed, nonnegative residues as little-endian u64.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <vector>

using U64 = std::uint64_t;
using U32 = std::uint32_t;
constexpr U64 MOD = U64(1)<<56;
constexpr U64 MASK = MOD-1;
constexpr U64 TERM_MASK = (U64(1)<<17)-1;

struct Term { unsigned e; bool negative; };
U64 encode(Term t) { return (U64(t.e)<<1) | t.negative; }
Term decode(U64 word) {
    word &= TERM_MASK;
    return {unsigned(word>>1), bool(word&1)};
}
U64 signed_value(U64 value, bool neg) { return neg ? -value : value; }

struct Join {
    unsigned d, n, rows, count, cap2, cap3, cap4, cap5, cap6;
    std::vector<U64> signatures, limits;
    unsigned bits0=0, bits1=0;
    std::vector<U32> offsets;
    std::vector<U64> codes;

    U64 sig(Term t, unsigned i) const {
        return signed_value(signatures[(t.e-d-1)*rows+i],t.negative);
    }
    template<class Fn> void lower_cases(Fn visit) const {
        const unsigned first_cap=count==6?cap4:cap3;
        const unsigned second_cap=count==6?cap5:cap4;
        const unsigned third_cap=count==6?cap6:cap5;
        for (unsigned e=d+1;e<=first_cap;++e)
        for (unsigned f=d+1;f<=std::min(e,second_cap);++f)
        for (unsigned s=0;s<2;++s)
        for (unsigned t=0;t<2;++t) {
            if (e==f && s!=t) continue;
            Term a{e,bool(s)}, b{f,bool(t)};
            if (count==4) { visit(a,b,Term{0,false}); continue; }
            for (unsigned g=d+1;g<=std::min(f,third_cap);++g)
            for (unsigned u=0;u<2;++u) {
                if (f!=g || t==u) visit(a,b,Term{g,bool(u)});
            }
        }
    }
    U64 lower_sum(Term a,Term b,Term c,unsigned j) const {
        return (sig(a,j)+sig(b,j)+(count>=5?sig(c,j):0)) & MASK;
    }
    U32 key(U64 x,U64 y) const {
        return U32((x>>(56-bits0)) | ((y>>(56-bits1))<<bits0));
    }
    static unsigned available_bits(U64 radius) {
        unsigned b=0;
        while (b<24 && (2*radius+1) <= (MOD>>(b+1))) ++b;
        return b;
    }
    void build() {
        U64 cases=0;
        lower_cases([&](Term,Term,Term) { ++cases; });
        if (!cases || cases>=std::numeric_limits<U32>::max())
            throw std::runtime_error("unsupported lower list size");
        unsigned goal=0;
        while ((U64(1)<<goal)<4*cases && goal<24) ++goal;
        bits0=std::min((goal+1)/2,available_bits(limits[0]));
        bits1=std::min(goal-bits0,available_bits(limits[1]));
        bits0=std::min(goal-bits1,available_bits(limits[0]));
        const U32 bins=U32(1)<<(bits0+bits1);
        offsets.assign(bins+1,0);
        auto group=[&](Term a,Term b,Term c) {
            return key(lower_sum(a,b,c,0),lower_sum(a,b,c,1));
        };
        lower_cases([&](Term a,Term b,Term c) { ++offsets[1+group(a,b,c)]; });
        for (U32 i=0;i<bins;++i) offsets[i+1]+=offsets[i];
        codes.resize(cases);
        std::vector<U32> next(offsets.begin(),offsets.end()-1);
        lower_cases([&](Term a,Term b,Term c) {
            codes[next[group(a,b,c)]++] = encode(a)|(encode(b)<<17)|(encode(c)<<34);
        });
        std::cerr<<"lower placements "<<cases<<", bucket bits "<<bits0<<'+'<<bits1<<'\n';
    }
    static unsigned neighboring(U64 target,U64 radius,unsigned bits,std::array<U32,2>& bins) {
        bins[0]=U32(((target-radius)&MASK)>>(56-bits));
        bins[1]=U32(((target+radius)&MASK)>>(56-bits));
        return bins[0]==bins[1] ? 1 : 2;
    }
    void search() const {
        std::vector<U64> upper(rows);
        U64 queries=0, scanned=0, hits=0;
        auto query = [&](Term top,Term second,Term third) {
            ++queries;
            Term last = count==6?third:second;
            for (unsigned j=0;j<rows;++j)
                upper[j]=(sig(top,j)+sig(second,j)+(count==6?sig(third,j):0))&MASK;
            std::array<U32,2> b0,b1;
            unsigned n0=neighboring(-upper[0],limits[0],bits0,b0);
            unsigned n1=neighboring(-upper[1],limits[1],bits1,b1);
            for (unsigned k=0;k<n0;++k)
            for (unsigned l=0;l<n1;++l) {
                U32 slot=b0[k]|(b1[l]<<bits0);
                for (U32 i=offsets[slot];i<offsets[slot+1];++i) {
                    ++scanned;
                    U64 code=codes[i];
                    Term a=decode(code), b=decode(code>>17), c=decode(code>>34);
                    if (a.e>last.e || (a.e==last.e && a.negative!=last.negative)) continue;
                    bool ok=true;
                    for (unsigned j=0;j<rows;++j) {
                        U64 x=(upper[j]+lower_sum(a,b,c,j))&MASK;
                        if (std::min(x,MOD-x)>limits[j]) { ok=false; break; }
                    }
                    if (ok) {
                        ++hits;
                        auto emit=[](Term x) { std::cout<<' '<<x.e<<' '<<(x.negative?-1:1); };
                        std::cout<<"HIT";emit(top);emit(second);if (count==6) emit(third);
                        emit(a);emit(b);if (count>=5) emit(c);
                        std::cout<<'\n';
                    }
                }
            }
        };
        for (unsigned D=d+1;D<=d+n;++D)
        for (unsigned e=d+1;e<=std::min(D,cap2);++e)
        for (unsigned sign=0;sign<(e==D?1u:2u);++sign) {
            Term top{D,false},second{e,bool(sign)};
            if (count!=6) { query(top,second,Term{0,false}); continue; }
            for (unsigned f=d+1;f<=std::min(e,cap3);++f)
            for (unsigned t=0;t<2;++t)
                if (e!=f || sign==t) query(top,second,Term{f,bool(t)});
        }
        std::cerr<<"upper placements "<<queries<<", bucket visits "<<scanned
                 <<", surviving tuples "<<hits<<'\n';
    }
};

int main(int argc,char** argv) try {
    if (argc<13) throw std::runtime_error("usage: wide_join file d n rows r cap2 cap3 cap4 cap5 cap6 radius...");
    Join j{};
    const char* path=argv[1];
    j.d=std::stoul(argv[2]);j.n=std::stoul(argv[3]);j.rows=std::stoul(argv[4]);
    j.count=std::stoul(argv[5]);j.cap2=std::stoul(argv[6]);j.cap3=std::stoul(argv[7]);
    j.cap4=std::stoul(argv[8]);j.cap5=std::stoul(argv[9]);j.cap6=std::stoul(argv[10]);
    if (j.rows<2 || argc!=int(j.rows)+11 || (j.count<4||j.count>6) ||
        j.d+j.n<j.cap2 || j.cap2<j.cap3 || j.cap3<j.cap4 ||
        j.cap3>=65536 || j.cap4<=j.d ||
        (j.count>=5 && (j.cap4<j.cap5 || j.cap5<=j.d)) ||
        (j.count==6 && (j.cap5<j.cap6 || j.cap6<=j.d)))
        throw std::runtime_error("invalid dimensions");
    for (unsigned k=0;k<j.rows;++k) {
        U64 x=std::stoull(argv[11+k]);
        if (x>=MOD/2) throw std::runtime_error("filter inconclusive");
        j.limits.push_back(x);
    }
    std::ifstream in(path,std::ios::binary);
    j.signatures.resize(std::size_t(j.n)*j.rows);
    for (auto& entry:j.signatures) {
        unsigned char data[8];
        if (!in.read(reinterpret_cast<char*>(data),8)) throw std::runtime_error("short signatures");
        entry=0;
        for (int i=7;i>=0;--i) entry=(entry<<8)|data[i];
        if (entry>=MOD) throw std::runtime_error("out-of-range signature");
    }
    if (in.peek()!=std::char_traits<char>::eof()) throw std::runtime_error("extra signatures");
    j.build();j.search();
} catch (const std::exception& error) {
    std::cerr<<error.what()<<'\n'; return 1;
}
