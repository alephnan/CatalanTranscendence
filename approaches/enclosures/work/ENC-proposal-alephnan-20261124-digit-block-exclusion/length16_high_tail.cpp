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
    std::function<void(const Word&)> found;

    void search(Wide sum, int r, int first, int used, Wide bound) {
        if (!r) {
            if (absolute(sum) <= bound) found(word);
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
                    found(word);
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
                found(word);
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
    void run(bool head,int count,Wide center,Wide bound,const std::function<void(const Word&)>& callback) {
        found=callback;
        if (head) {
            for (int c=1;c<=count;++c) {
                std::fill_n(word.begin(),c,1);
                search(c*scale,count-c,1,c,bound);
            }
        } else search(center,count,0,0,bound);

    }
};



int main(int argc,char** argv) {
    if(argc!=4) return 1;
    const int cap=std::stoi(argv[1]),split=std::stoi(argv[2]),five=std::stoi(argv[3]);
    if(cap<1 || split<1 || std::max(cap,split)>=max_exponent) return 2;
    Powers p; p.read();
    for(int e=0;e<=std::max(cap,split);++e) if(p[e]<=p[e+1]) return 3;
    std::vector<Wide> large(split),small(split);
    for (int e=0;e<split;++e) {
        std::string a,b;
        if (!(std::cin>>a>>b)) return 4;
        large[e]=nonnegative(a); small[e]=nonnegative(b);
        if(large[e] >= (Wide{1}<<115) || small[e] >= (Wide{1}<<64)) return 5;
    }
    UpperTail heads(p,split-1,false),tails(p,cap,five);
    std::cerr<<"tables ready"<<std::endl;
    int h,r;
    std::string text;
    while(std::cin>>h>>r>>text) {
        if(h<1 || r<1 || h>14 || r>14) return 6;
        Wide head_bound=nonnegative(text);
        std::vector<Wide> tail_bound(r+1);
        for(Wide& b:tail_bound) {
            if(!(std::cin>>text)) return 7;
            b=nonnegative(text);
        }
        std::uint64_t count=0,found=0;
        heads.run(true,h,0,head_bound,[&](const Word& head){
            ++count;
            Wide x=0,y=0;
            for(int i=0;i<h;++i) {
                int e=std::abs(head[i])-1;
                if(head[i]>0){x+=large[e];y+=small[e];}
                else{x-=large[e];y-=small[e];}
            }
            if(absolute(x)>=(Wide{1}<<57)) throw std::overflow_error("shifted center");
            Wide center=x*(Wide{1}<<64)+y;
            for(int retained=0;retained<=r;++retained) {
                tails.run(false,retained,center,tail_bound[retained],[&](const Word& tail) {
                    ++found;
                    std::cout<<"candidate "<<retained;
                    for(int i=0;i<h;++i) std::cout<<' '<<head[i];
                    for(int i=0;i<retained;++i) std::cout<<' '<<tail[i];
                    std::cout<<'\n';
                });
            }
        });
        std::cout<<"DONE "<<h<<' '<<r<<' '<<count<<' '<<found<<std::endl;
    }
}
