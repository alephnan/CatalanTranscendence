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
    std::vector<Word> found;

    void search(Wide sum, int r, int first, int used, Wide bound) {
        if (!r) {
            if (absolute(sum) <= bound) found.push_back(word);
            return;
        }
        if (first > cap || absolute(sum) > bound + r*powers[first]) return;
        if (r >= 2 && r <= 4 && !phases[r-2].possible(absolute(sum),bound)) return;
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
                    found.push_back(word);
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
                found.push_back(word);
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
    UpperTail(const Powers& p,int limit): powers(p),cap(limit) {
        phases.reserve(3);
        phases.emplace_back(p,2,cap,30);
        phases.emplace_back(p,3,cap,32);
        phases.emplace_back(p,4,cap,34);
        for (int i=0;i<=cap;++i)
            for (int j=i;j<=cap;++j)
                for (int s:{-1,1}) for (int t:{-1,1}) {
                    if (i==j && s!=t) continue;
                    pairs.push_back({s*p[i]+t*p[j],s*(i+1),t*(j+1)});
                }
        std::sort(pairs.begin(),pairs.end(),
                  [](const Pair& a,const Pair& b){return a.sum<b.sum;});
    }
    const std::vector<Word>& run(bool head,int count,Wide center,Wide bound) {
        found.clear();
        if (head) {
            for (int c=1;c<=count;++c) {
                std::fill_n(word.begin(),c,1);
                search(c*scale,count-c,1,c,bound);
            }
        } else search(center,count,0,0,bound);
        return found;
    }
};

int main(int argc,char** argv) {
    if(argc!=3) return 1;
    const bool head=std::string(argv[1])=="head";
    int cap=std::stoi(argv[2]);
    if(cap<1||cap+1>=max_exponent)return 2;
    Powers p; p.read();
    for(int e=0;e<=cap;++e) if(p[e]<=p[e+1]) return 3;
    UpperTail solver(p,cap);
    std::cerr<<"phase tables ready, cap "<<cap<<std::endl;
    int id,count,sgn;std::string raw_center,raw_bound;
    int done=0;
    while(std::cin>>id>>count>>sgn>>raw_center>>raw_bound) {
        if(count<1||count>14||(sgn!=1 && sgn!=-1))return 4;
        auto& result=solver.run(head,count,sgn*nonnegative(raw_center),nonnegative(raw_bound));
        for(const auto& candidate:result) {
            std::cout<<id;
            for(int k=0;k<count;++k)std::cout<<' '<<candidate[k];
            std::cout<<'\n';
        }
        if(!head && ++done%100==0)std::cerr<<"checked "<<done<<" targets"<<std::endl;
    }
}
