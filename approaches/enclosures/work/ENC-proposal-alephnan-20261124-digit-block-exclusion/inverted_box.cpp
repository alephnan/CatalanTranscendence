// Index each positive top exponent in the bins intersecting its permitted
// three-coordinate box. Query signed pairs (E2,E3) without materializing them.
#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <vector>

using U32=std::uint32_t;
using U64=std::uint64_t;
constexpr U64 MOD=U64(1)<<56, MASK=MOD-1;
struct Node { U32 top, next; };
struct Counts { U64 pairs=0,positive=0,checked=0,hits=0; };

struct Index {
    U32 d,rows,n,start,stop,thirdmax,bits0,bits1,bits2;
    std::vector<U64> sig,first,second,third,tol,occupied;
    std::vector<U32> rank,heads;
    std::vector<Node> nodes;

    unsigned bins(U64 target,U64 t,unsigned bits,std::array<U32,2>& out) const {
        out[0]=((target-t)&MASK)>>(56-bits);
        out[1]=((target+t)&MASK)>>(56-bits);
        return out[0]==out[1]?1:2;
    }
    template<class F> void each_top_bucket(F f) const {
        for(U32 i=0;i<n;++i) {
            std::array<U32,2> a,b,c;
            unsigned na=bins(first[i],tol[0],bits0,a), nb=bins(second[i],tol[1],bits1,b), nc=bins(third[i],tol[2],bits2,c);
            for(unsigned j=0;j<na;++j)for(unsigned k=0;k<nb;++k) for(unsigned l=0;l<nc;++l) f(a[j]|(b[k]<<bits0)|(c[l]<<(bits0+bits1)),i);
        }
    }
    unsigned active_index(U32 key) const {
        unsigned word=key>>6, bit=key&63;
        return rank[word]+__builtin_popcountll(occupied[word]&((U64(1)<<bit)-1));
    }
    static unsigned available(U64 t) {
        unsigned k=0;
        while(k<28&&2*t+1<=(MOD>>(k+1)))++k;
        return k;
    }
    void build() {
        first.resize(n);second.resize(n);third.resize(n);
        for(U32 i=0;i<n;++i) {first[i]=sig[std::size_t(i)*rows];second[i]=sig[std::size_t(i)*rows+1];third[i]=sig[std::size_t(i)*rows+2];}
        unsigned goal=0;while(goal<25&&(U64(1)<<goal)<96ull*n)++goal;
        bits0=bits1=bits2=0;
        unsigned limits[3]={available(tol[0]),available(tol[1]),available(tol[2])};
        unsigned* bits[3]={&bits0,&bits1,&bits2};
        for(unsigned level=1;level<=28;++level) for(unsigned j=0;j<3;++j)
            if(bits0+bits1+bits2<goal && limits[j]>=level) ++*bits[j];
        unsigned slots=U32(1)<<(bits0+bits1+bits2);
        occupied.assign((slots+63)/64,0);
        each_top_bucket([&](U32 key,U32){occupied[key>>6]|=U64(1)<<(key&63);});
        rank.resize(occupied.size());
        U32 active=0;
        for(U32 i=0;i<rank.size();++i){rank[i]=active;active+=__builtin_popcountll(occupied[i]);}
        heads.assign(active,std::numeric_limits<U32>::max());
        each_top_bucket([&](U32 key,U32 i){
            unsigned a=active_index(key);
            nodes.push_back({i,heads[a]});heads[a]=nodes.size()-1;
        });
        std::cerr<<"indexed tops "<<n<<", occupied buckets "<<active<<", memberships "<<nodes.size()
                 <<", bits "<<bits0<<'+'<<bits1<<'+'<<bits2<<'\n';
    }
    void run() const {
        Counts stats;
        const auto time=std::chrono::steady_clock::now();
        for(U32 E2=start;E2<=stop;++E2) {
            U32 i=E2-d-1;
            for(unsigned neg2=0;neg2<2;++neg2) {
                U64 ax=neg2?first[i]:-first[i],ay=neg2?second[i]:-second[i],az=neg2?third[i]:-third[i];
                for(unsigned neg3=0;neg3<2;++neg3) {
                    U32 last=std::min(E2-(neg3!=neg2),thirdmax);
                    for(U32 E3=d+1;E3<=last;++E3) {
                        ++stats.pairs;
                        U32 j=E3-d-1;
                        U64 x=(ax+(neg3?first[j]:-first[j]))&MASK;
                        U64 y=(ay+(neg3?second[j]:-second[j]))&MASK;
                        U64 z=(az+(neg3?third[j]:-third[j]))&MASK;
                        U32 key=(x>>(56-bits0)) | ((y>>(56-bits1))<<bits0) | ((z>>(56-bits2))<<(bits0+bits1));
                        if(!(occupied[key>>6]&(U64(1)<<(key&63))))continue;
                        ++stats.positive;
                        U32 p=heads[active_index(key)];
                        while(p!=std::numeric_limits<U32>::max()) {
                            const Node node=nodes[p];p=node.next;
                            U32 top=node.top,D=top+d+1;
                            // Descending top exponents in this bucket.
                            if(D<E2 || (D==E2&&neg2))break;
                            ++stats.checked;
                            bool good=true;
                            for(U32 k=0;k<rows;++k) {
                                auto v=sig[std::size_t(top)*rows+k];
                                auto a=sig[std::size_t(i)*rows+k], b=sig[std::size_t(j)*rows+k];
                                v=(v+(neg2?-a:a)+(neg3?-b:b))&MASK;
                                if(std::min(v,MOD-v)>tol[k]){good=false;break;}
                            }
                            if(good){
                                ++stats.hits;std::cout<<"HIT "<<D<<" 1 "<<E2<<' '<<(neg2?-1:1)
                                                     <<' '<<E3<<' '<<(neg3?-1:1)<<'\n';
                            }
                        }
                    }
                }
            }
        }
        double seconds=std::chrono::duration<double>(std::chrono::steady_clock::now()-time).count();
        std::cerr<<"signed pairs "<<stats.pairs<<", positive bins "<<stats.positive<<", legal visits "
                 <<stats.checked<<", survivors "<<stats.hits<<", seconds "<<seconds<<'\n';
    }
};
int main(int argc,char** argv)try{
    if(argc<10)throw std::runtime_error("usage: inverted_three file d rows n E2min E2max E3max tolerances...");
    Index z{};z.d=std::stoul(argv[2]);z.rows=std::stoul(argv[3]);z.n=std::stoul(argv[4]);
    z.start=std::stoul(argv[5]);z.stop=std::stoul(argv[6]);z.thirdmax=std::stoul(argv[7]);
    if(z.rows<3||argc!=int(z.rows)+8||z.n>1000000||z.start<=z.d||z.stop<z.start||z.stop>z.d+z.n||
       z.thirdmax<=z.d||z.thirdmax>z.d+z.n||z.rows>512)throw std::runtime_error("invalid dimensions");
    for(U32 i=0;i<z.rows;++i){
        U64 t=std::stoull(argv[8+i]);if(t>=MOD/2)throw std::runtime_error("invalid tolerance");z.tol.push_back(t);
    }
    std::ifstream stream(argv[1],std::ios::binary);z.sig.resize(std::size_t(z.n)*z.rows);
    for(auto& v:z.sig){unsigned char a[8];if(!stream.read(reinterpret_cast<char*>(a),8))throw std::runtime_error("short file");
        v=0;for(int i=7;i>=0;--i)v=(v<<8)|a[i];if(v>=MOD)throw std::runtime_error("invalid residue");}
    if(stream.peek()!=std::char_traits<char>::eof())throw std::runtime_error("extra signatures");
    z.build();z.run();return 0;
}catch(const std::exception& e){std::cerr<<e.what()<<'\n';return 1;}
