// Circular meet-in-the-middle for two long top exponent ranges. Prefix
// order is D >= E2 >= E3 >= E4. Index E2,E4 and stream D,E3.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <vector>

using U32=std::uint32_t;
using U64=std::uint64_t;
constexpr U64 MOD=U64(1)<<56;
constexpr U64 MASK=MOD-1;

struct Term { U32 e, negative; };
struct Record { U32 second, fourth; };
U32 pack(Term t) { return 2*t.e+t.negative; }
Term unpack(U32 v) { return {v/2,v%2}; }
bool follows(Term earlier,Term later) {
    return earlier.e>later.e || (earlier.e==later.e && earlier.negative==later.negative);
}

class MixedJoin {
public:
    U32 d,n,rows,r,cap2,cap3,cap4;
    std::vector<U64> data,tolerance;

    void run() {
        if (r<2 || r>4 || rows<3 || cap2<=d || cap2>d+n ||
            (r>=3 && (cap3<=d || cap3>cap2)) ||
            (r==4 && (cap4<=d || cap4>cap3)) || cap2>10000000 ||
            data.size()!=std::size_t(n)*rows)
            throw std::runtime_error("invalid mixed join dimensions");
        make_index();
        std::vector<U64> upper(rows);
        U64 queries=0,visits=0,hits=0;
        for (U32 D=d+1;D<=d+n;++D) {
            const Term top{D,0};
            auto query=[&](Term third) {
                ++queries;
                for (U32 j=0;j<rows;++j)
                    upper[j]=(value(top,j)+(r>=3?value(third,j):0))&MASK;
                std::array<U32,2> b0,b1,b2;
                auto n0=bins(-upper[0],tolerance[0],bits0,b0);
                auto n1=bins(-upper[1],tolerance[1],bits1,b1);
                auto n2=bins(-upper[2],tolerance[2],bits2,b2);
                for (U32 i=0;i<n0;++i) for(U32 j=0;j<n1;++j) for(U32 l=0;l<n2;++l) {
                    U32 key=b0[i]|(b1[j]<<bits0)|(b2[l]<<(bits0+bits1));
                    for (U32 k=offsets[key];k<offsets[key+1];++k) {
                        ++visits;
                        Term second=unpack(records[k].second);
                        Term fourth=unpack(records[k].fourth);
                        if (!follows(top,second) || (r>=3&&!follows(second,third)) ||
                            (r==4&&!follows(third,fourth))) continue;
                        bool pass=true;
                        for (U32 a=0;a<rows;++a) {
                            U64 z=(upper[a]+indexed_sum(second,fourth,a)) & MASK;
                            if (std::min(z,MOD-z)>tolerance[a]) {pass=false;break;}
                        }
                        if (pass) {
                            ++hits;
                            auto emit=[](Term x) { std::cout<<' '<<x.e<<' '<<(x.negative?-1:1); };
                            std::cout<<"HIT";emit(top);emit(second);
                            if(r>=3) emit(third);
                            if(r==4) emit(fourth);
                            std::cout<<'\n';
                        }
                    }
                }
            };
            if(r==2) { query({0,0});continue; }
            for(U32 e=d+1;e<=std::min(D,cap3);++e)
                for(U32 sign=0;sign<(e==D?1u:2u);++sign) query({e,sign});
        }
        std::cerr<<"streamed placements "<<queries<<", bucket visits "<<visits
                 <<", surviving tuples "<<hits<<'\n';
    }

private:
    U32 bits0=0,bits1=0,bits2=0;
    std::vector<U32> offsets;
    std::vector<Record> records;

    U64 value(Term t,U32 row) const {
        auto x=data[std::size_t(t.e-d-1)*rows+row];
        return t.negative ? -x : x;
    }
    U64 indexed_sum(Term second,Term fourth,U32 row) const {
        return (value(second,row)+(r==4?value(fourth,row):0)) & MASK;
    }
    template<class F> void indexed_cases(F visit) const {
        for (U32 e=d+1;e<=cap2;++e) for(U32 s=0;s<2;++s) {
            Term second{e,s};
            if(r<4) {visit(second,Term{0,0});continue;}
            for(U32 f=d+1;f<=std::min(e,cap4);++f)
                for(U32 t=0;t<2;++t) if(e!=f || s==t) visit(second,Term{f,t});
        }
    }
    U32 group(Term second,Term fourth) const {
        return U32((indexed_sum(second,fourth,0)>>(56-bits0)) |
                   ((indexed_sum(second,fourth,1)>>(56-bits1))<<bits0) |
                   ((indexed_sum(second,fourth,2)>>(56-bits2))<<(bits0+bits1)));
    }
    static U32 available(U64 t) {
        U32 k=0;
        while(k<25 && 2*t+1<=(MOD>>(k+1)))++k;
        return k;
    }
    static U32 bins(U64 target,U64 t,U32 k,std::array<U32,2>& out) {
        out[0]=U32(((target-t)&MASK)>>(56-k));
        out[1]=U32(((target+t)&MASK)>>(56-k));
        return out[0]==out[1]?1:2;
    }
    void make_index() {
        U64 count=0;
        indexed_cases([&](Term,Term){++count;});
        if(!count || count>=std::numeric_limits<U32>::max())
            throw std::runtime_error("unsupported index size");
        U32 wanted=0;
        while(wanted<25 && (U64(1)<<wanted)<4*count)++wanted;
        unsigned limits[]={available(tolerance[0]),available(tolerance[1]),available(tolerance[2])};
        unsigned* bits[]={&bits0,&bits1,&bits2};
        for(unsigned level=1;level<=25;++level) for(unsigned j=0;j<3;++j)
            if(bits0+bits1+bits2<wanted && limits[j]>=level) ++*bits[j];
        U32 slots=U32(1)<<(bits0+bits1+bits2);
        offsets.assign(slots+1,0);
        indexed_cases([&](Term a,Term b){++offsets[1+group(a,b)];});
        for(U32 i=0;i<slots;++i)offsets[i+1]+=offsets[i];
        records.resize(count);
        std::vector<U32> next(offsets.begin(),offsets.end()-1);
        indexed_cases([&](Term a,Term b){records[next[group(a,b)]++]={pack(a),pack(b)};});
        std::cerr<<"indexed placements "<<count<<", bucket bits "<<bits0<<'+'<<bits1<<'+'<<bits2<<'\n';
    }
};

int main(int argc,char** argv) try {
    if(argc<11)throw std::runtime_error("usage: mixed_join file d n rows r cap2 cap3 cap4 radii...");
    MixedJoin j{};
    j.d=std::stoul(argv[2]);j.n=std::stoul(argv[3]);j.rows=std::stoul(argv[4]);
    j.r=std::stoul(argv[5]);j.cap2=std::stoul(argv[6]);j.cap3=std::stoul(argv[7]);
    j.cap4=std::stoul(argv[8]);
    if(argc!=int(j.rows)+9 || j.d>1000000 || j.n>1000000 || j.rows>1000)
        throw std::runtime_error("invalid dimensions");
    for(U32 i=0;i<j.rows;++i) {
        U64 t=std::stoull(argv[9+i]);
        if(t>=MOD/2) throw std::runtime_error("radius exceeds usable range");
        j.tolerance.push_back(t);
    }
    std::ifstream input(argv[1],std::ios::binary);
    j.data.resize(std::size_t(j.n)*j.rows);
    for(auto& v:j.data) {
        unsigned char bytes[8];
        if(!input.read(reinterpret_cast<char*>(bytes),8))throw std::runtime_error("short signatures");
        v=0;
        for(int i=7;i>=0;--i)v=(v<<8)|bytes[i];
        if(v>=MOD)throw std::runtime_error("signature outside range");
    }
    if(input.peek()!=std::char_traits<char>::eof())throw std::runtime_error("extra signatures");
    j.run();
} catch(const std::exception& e) {
    std::cerr<<e.what()<<'\n';return 1;
}
