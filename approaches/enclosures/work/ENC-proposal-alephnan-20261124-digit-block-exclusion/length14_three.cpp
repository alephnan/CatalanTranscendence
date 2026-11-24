// Reuse the finite-precision phase tests and outward reciprocal arithmetic
// from the pinned length-frontier package. Its normal entry point is separate.
#define main length_frontier_main
#include "phase.cpp"
#undef main
#include <chrono>
#include <string>

class UpperTail {
    const Powers& powers;
    int cap;
    std::vector<Pair> pairs;
    std::vector<TailPhases> phases;
    Word word{};
    std::function<void(const Word&,Wide)> found;
    int shard=0, shard_count=1;
    bool search_head=false;
    bool assigned(int used) const {
        unsigned tag=2166136261u;
        for(int k=0;k<std::min(used,4);++k) {
            tag^=unsigned(word[k]);tag*=16777619u;
        }
        tag^=tag>>16;tag*=0x85ebca6bu;tag^=tag>>13;
        return tag%unsigned(shard_count)==unsigned(shard);
    }

    void search(Wide sum, int r, int first, int used, Wide bound) {
        if (search_head && shard_count>1 && used>=4 && !assigned(used)) return;
        if (!r) {
            if (absolute(sum) <= bound) found(word,sum);
            return;
        }
        if (first > cap || absolute(sum) > bound + r*powers[first]) return;
        if (r >= 2 && r <= int(phases.size())+1 && !phases[r-2].possible(absolute(sum),bound)) return;
        if (r == 1) {
            for (int sign : {-1,1}) {
                const Wide goal = -sign*sum;
                int lo=first, hi=cap+1;
                while (lo<hi) {
                    int m=(lo+hi)/2;
                    if (powers[m]>goal+bound) lo=m+1; else hi=m;
                }
                for (int e=lo; e<=cap && powers[e]>=goal-bound; ++e) {
                    word[used]=sign*(e+1);
                    found(word,sum+sign*powers[e]);
                }
            }
            return;
        }
        if (r == 2) {
            auto it=std::lower_bound(pairs.begin(),pairs.end(),-sum-bound,
                [](const Pair& entry, Wide value) {return entry.sum < value;});
            for (;it!=pairs.end() && it->sum<=-sum+bound;++it) {
                if (std::abs(it->first)-1<first) continue;
                word[used]=it->first; word[used+1]=it->second;
                found(word,sum+it->sum);
            }
            return;
        }
        for (int e=first;e<=cap && absolute(sum)<=bound+r*powers[e];++e) {
            for (int sign : {-1,1}) {
                Wide value=sum;
                for (int count=1;count<=r;++count) {
                    value+=sign*powers[e];
                    word[used+count-1]=sign*(e+1);
                    Wide room=bound+(r-count)*powers[e+1];
                    if (sign*value>room) break;
                    if (-sign*value>room) continue;
                    search(value,r-count,e+1,used+count,bound);
                }
            }
        }
    }

public:
    void set_shard(int target,int total) {
        if(total<1 || target<0 || target>=total) throw std::invalid_argument("shard");
        shard=target;shard_count=total;
    }
    UpperTail(const Powers& p,int limit,bool five): powers(p),cap(limit) {
        phases.reserve(4);
        phases.emplace_back(p,2,cap,30);
        phases.emplace_back(p,3,cap,32);
        phases.emplace_back(p,4,cap,34);
        if (five) phases.emplace_back(p,5,cap,35);
        for (int i=0;i<=cap;++i)
            for (int j=i;j<=cap;++j)
                for (int s:{-1,1}) for (int t:{-1,1}) {
                    if (i==j && s!=t) continue;
                    pairs.push_back({s*p[i]+t*p[j],s*(i+1),t*(j+1)});
                }
        std::sort(pairs.begin(),pairs.end(),
                  [](const Pair& a,const Pair& b){return a.sum<b.sum;});
    }
    void run(bool head,int count,Wide center,Wide bound,const std::function<void(const Word&,Wide)>& callback) {
        search_head=head;
        found=[&,count](const Word& w,Wide sum) {
            if(!head || shard_count==1 || count>=6 || assigned(count)) callback(w,sum);
        };
        if (head) {
            for (int c=1;c<=count;++c) {
                std::fill_n(word.begin(),c,1);
                search(c*scale,count-c,1,c,bound);
            }
        } else search(center,count,0,0,bound);

    }
};


class TripleTail {
    const Powers& powers;
    int start,cap,shift,index_bits;
    Wide radius;
    u64 mask;
    std::vector<u64> occupied;
    std::vector<Pair> pairs;
    TailPhases phases;
    u64 index(Wide value) const { return u64(value>>shift)&mask; }
    void mark(Wide sum) {
        u64 k=index(absolute(sum));
        occupied[k>>6]|=u64{1}<<(k&63);
    }
    bool present(u64 k) const { return (occupied[k>>6]>>(k&63)) & 1; }

public:
    TripleTail(const Powers& p,int first,int last,Wide bound,int bits=30,int discard=8)
        :powers(p),start(first),cap(last),shift(discard),index_bits(bits),radius(bound),
         mask((u64{1}<<bits)-1),occupied((mask+1)/64),phases(p,3,last,32) {
        if(radius*2>=(Wide{1}<<shift)) throw std::invalid_argument("radius spans three bins");
        for(int i=start;i<=cap;++i)
            for(int j=i;j<=cap;++j) for(int s:{-1,1}) for(int t:{-1,1}) {
                if(i==j && s!=t)continue;
                pairs.push_back({s*p[i]+t*p[j],s*(i+1),t*(j+1)});
            }
        std::sort(pairs.begin(),pairs.end(),[](const Pair& a,const Pair& b){return a.sum<b.sum;});
        for(int e=start;e<=cap;++e) for(int f=e;f<=cap;++f) for(int sign:{-1,1}) {
            if(e==f && sign<0)continue;
            Wide x=p[e]+sign*p[f];
            for(int g=f;g<=cap;++g){
                if(g!=f || sign>0)mark(x+p[g]);
                if(g!=f || sign<0)mark(x-p[g]);
            }
        }
    }
    bool possible(Wide sum) const {
        Wide d=absolute(sum);
        u64 left=index(std::max<Wide>(0,d-radius));
        u64 right=index(d+radius);
        return present(left) || (right!=left && present(right));
    }
    template<class Fn> void exact(Wide sum,Fn hit) const {
        if(!phases.possible(absolute(sum),radius))return;
        for(int e=start;e<=cap && absolute(sum)<=radius+3*powers[e];++e) for(int s:{-1,1}) {
            Wide goal=-sum-s*powers[e];
            auto it=std::lower_bound(pairs.begin(),pairs.end(),goal-radius,
                [](const Pair& p,Wide x){return p.sum<x;});
            for(;it!=pairs.end() && it->sum<=goal+radius;++it){
                int f=std::abs(it->first)-1;
                if(f<e || (f==e && (it->first<0)!=(s<0)))continue;
                hit(s*(e+1),it->first,it->second);
            }
        }
    }
};

int main(int argc,char** argv) {
    if(argc!=5)return 1;
    const int cap=std::stoi(argv[1]),first=std::stoi(argv[2]),head=std::stoi(argv[3]);
    Wide radius=nonnegative(argv[4]);
    if(cap>=max_exponent || first<1 || first>cap || head<1 || head>max_length)return 2;
    Powers powers;powers.read();
    for(int e=0;e<=cap;++e)if(powers[e]<=powers[e+1])return 3;
    UpperTail heads(powers,first-1,false);
    TripleTail tails(powers,first,cap,radius);
    Wide envelope=radius+3*powers[first];
    std::cerr<<"tables ready"<<std::endl;
    int shard,total;
    while(std::cin>>shard>>total){
        heads.set_shard(shard,total);
        u64 n=0,m=0,raw=0;
        heads.run(true,head,0,envelope,[&](const Word& w,Wide sum){
            ++n;
            if(!tails.possible(sum))return;
            ++m;
            tails.exact(sum,[&](int a,int b,int c){
                ++raw;std::cout<<"candidate";
                for(int k=0;k<head;++k)std::cout<<' '<<w[k];
                std::cout<<' '<<a<<' '<<b<<' '<<c<<'\n';
            });
        });
        std::cout<<"DONE "<<shard<<' '<<total<<' '<<n<<' '<<m<<' '<<raw<<std::endl;
    }
}
