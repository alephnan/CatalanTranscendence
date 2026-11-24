#include <gmpxx.h>
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>

using Z = mpz_class;

struct Enclosure {
    unsigned bits;
    Z S,lo,hi;
};

Enclosure load(const char* path) {
    std::ifstream in(path);
    unsigned k;
    std::string a,b;
    if (!(in>>k>>a>>b) || !k || k>1000000)
        throw std::runtime_error("invalid dyadic input");
    Z S=Z(1)<<k,lo(a,16),hi(b,16);
    if (!(0<lo && lo<hi && hi<S)) throw std::runtime_error("invalid enclosure");
    return {k,S,lo,hi};
}

struct Interval {
    Z lo;
    Z hi;
};
Interval step(const Interval& p,const Enclosure& g) {
    Interval a{p.lo*g.lo,p.hi*g.hi};
    mpz_fdiv_q_2exp(a.lo.get_mpz_t(),a.lo.get_mpz_t(),g.bits);
    mpz_cdiv_q_2exp(a.hi.get_mpz_t(),a.hi.get_mpz_t(),g.bits);
    return a;
}

// Minimum of |b*A - a*S| over 1<=b<=H and a integral.
Z second_kind(const Z& A,const Z& S,const Z& H,Z* best_q=nullptr) {
    Z rprev=S, rcur=A, qprev=0, qcur=1, quotient,rnext,qnext;
    while (rcur!=0) {
        mpz_fdiv_qr(quotient.get_mpz_t(),rnext.get_mpz_t(),rprev.get_mpz_t(),rcur.get_mpz_t());
        mpz_mul(qnext.get_mpz_t(),quotient.get_mpz_t(),qcur.get_mpz_t());
        qnext+=qprev;
        if (qnext>H) break;
        swap(rcur, rprev);
        swap(rcur, rnext);
        swap(qcur, qprev);
        swap(qcur, qnext);
    }
    if(best_q) *best_q=qcur;
    return rcur;
}

long exact_dyadic_exponent(const Z& min,unsigned bits) {
    if(min<=0) throw std::runtime_error("nonpositive separation");
    long floor_log=(long)mpz_sizeinbase(min.get_mpz_t(),2)-1;
    return (long)bits-floor_log;
}

void control() {
    for (int D=2;D<=91;++D) for(int x=1;x<D;++x) for(int H=1;H<=33;++H) {
        int best=D;
        for(int b=1;b<=H;++b) {
            int r=(b*x)%D;
            best=std::min({best,r,D-r});
        }
        if (second_kind(Z(x),Z(D),Z(H))!=best) throw std::runtime_error("CF control failed");
    }
    std::cout<<"continued_fraction_control=all S=2..91, 1<=A<S, H=1..33\n";
}

struct BinResult {
    Z lower;
    size_t last, argmin;
};
BinResult binomial(const Enclosure& g,unsigned h,bool witness=false) {
    Z H=Z(1)<<h, smallest=g.S/2, second=g.S/2, winning_p,winning_q,winning_upper;
    Interval p{g.S,g.S};
    size_t n=0, arg=0;
    while (true) {
        ++n;
        const Z previous_high=p.hi;
        p=step(p,g);
        if ((2*H*p.hi)<=g.S) break;
        if (p.hi>=previous_high) throw std::runtime_error("input precision cannot certify binomial tail");
        Z q;
        Z residual=second_kind(p.lo,g.S,H,&q);
        Z lower=residual-H*(p.hi-p.lo);
        if (lower<=0) throw std::runtime_error("unresolved n="+std::to_string(n));
        if (lower<smallest) {
            second = smallest;
            smallest = lower;
            arg = n;
            winning_q=q;
            winning_p=(q*p.lo+g.S/2)/g.S;
            Z left=abs(q*p.lo-winning_p*g.S), right=abs(q*p.hi-winning_p*g.S);
            winning_upper=std::max(left,right);
        } else if(lower<second) second=lower;
    }
    std::cout<<"height_bits="<<h<<" first_half_tail="<<n<<" worst_certified_index="<<arg
             <<" uniform_lower=2^-"<<exact_dyadic_exponent(smallest,g.bits)<<"\n";
    if(witness) {
        if (winning_p<=0 || second<=winning_upper || 2*H*winning_upper>=g.S)
            throw std::runtime_error("failed uniqueness check");
        Z gcd;
        mpz_gcd(gcd.get_mpz_t(),winning_p.get_mpz_t(),winning_q.get_mpz_t());
        if(gcd!=1) throw std::runtime_error("nonprimitive winning convergent");
        std::cout<<"unique_minimizer_exponent="<<arg<<" coefficients of q*X^n-p (hex):\n"
                 <<"p="<<winning_p.get_str(16)<<"\nq="<<winning_q.get_str(16)<<"\n";
        // Print a short outward interval for |q G^n-p| relative to 2^-k.
        long k=exact_dyadic_exponent(smallest,g.bits);
        long shift=std::max(0L,(long)g.bits-k-32);
        Z lower=smallest>>shift, upper;
        mpz_cdiv_q_2exp(upper.get_mpz_t(),winning_upper.get_mpz_t(),shift);
        std::cout<<"minimum_interval=["<<lower<<","<<upper<<"]*2^-"<<(g.bits-shift)<<"\n";
    }
    return {smallest,n,arg};
}

using Vec=std::array<Z,3>;
using Basis=std::array<Vec,3>;
Z dot(const Vec& a,const Vec& b) {return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];}

Z nearest_quot(const Z& a,const Z& b) {
    Z top=2*a+b,den=2*b,result;
    mpz_fdiv_q(result.get_mpz_t(),top.get_mpz_t(),den.get_mpz_t());
    return result;
}
void reduce(Vec& x,const Vec& y,const Z& q) {
    if (q == 0) return;
    for (int i = 0; i < 3; ++i)
        mpz_submul(x[i].get_mpz_t(), q.get_mpz_t(), y[i].get_mpz_t());
}
void plane(Vec& x,Vec& y) {
    for(;;) {
        Z a=dot(x,x);
        reduce(y,x,nearest_quot(dot(x,y),a));
        if(4*dot(y,y)>=3*a) return;
        std::swap(x,y);
    }
}
void lll(Basis& b) {
    // The first two input rows are already plane-reduced.
    int k=2;
    while(k<3) {
        auto& x = b[0];
        auto& y = b[1];
        auto& z = b[2];
        if(k==1) {
            plane(x,y);
            k = 2;
            continue;
        }
        Z a=dot(x,x), c=dot(x,y), det=a*dot(y,y)-c*c;
        if(det<=0) throw std::runtime_error("dependent lattice vectors");
        reduce(z,y,nearest_quot(a*dot(z,y)-dot(z,x)*c,det));
        reduce(z,x,nearest_quot(dot(z,x),a));
        Z xz=dot(x,z);
        if(4*(a*dot(z,z)-xz*xz)>=3*det) ++k;
        else {
            std::swap(y, z);
            k = 1;
        }
    }
}
Z det3(const Basis& b) {
    return b[0][0]*(b[1][1]*b[2][2]-b[1][2]*b[2][1])
        -b[0][1]*(b[1][0]*b[2][2]-b[1][2]*b[2][0])
        +b[0][2]*(b[1][0]*b[2][1]-b[1][1]*b[2][0]);
}
Z lower_norm_sq(const Basis& b,const Z& V) {
    Z a=dot(b[0],b[0]), cross=dot(b[0],b[1]);
    Z d=a*dot(b[1],b[1])-cross*cross;
    if(abs(det3(b))!=V || a<=0 || d<=0) throw std::runtime_error("lattice determinant check failed");
    Z result=a,q=d/a;
    if(q<result) result=q;
    q = (V*V)/d;
    if(q<result) result=q;
    return result;
}

long trinomial(const Enclosure& g,unsigned h,unsigned extra) {
    const Z H=Z(1)<<h;
    const unsigned e=3*h+extra;
    if(e+32>g.bits) throw std::runtime_error("not enough working bits");
    const Z V=Z(1)<<e;
    auto bin=binomial(g,h);
    const long k2=exact_dyadic_exponent(bin.lower,g.bits);
    std::vector<Z> digits(1,0);
    size_t i_stop=0;
    Interval p{g.S,g.S};
    for(size_t i=1;;++i) {
        const Z previous_high=p.hi;
        p=step(p,g);
        if(!i_stop && 4*H*p.hi<=g.S) i_stop=i;
        if((H*p.hi << (k2+1))<=g.S) break;
        if(p.hi>=previous_high) throw std::runtime_error("input precision cannot certify trinomial tail");
        Z R=((V*p.lo)+(g.S/2))/g.S;
        if(abs(R*g.S-V*p.lo)>g.S || abs(R*g.S-V*p.hi)>g.S)
            throw std::runtime_error("rounded digit exceeds unit error");
        digits.emplace_back(R);
    }
    if(!i_stop) throw std::runtime_error("first exponent cutoff missing");
    const size_t j_stop=digits.size();
    // If U is the least verified squared Gram-Schmidt lower bound, any
    // putative relation vector (b,c,z) satisfies |z| >= sqrt(U-2H^2).
    Z worst;
    size_t iw=0,jw=0;
    std::uint64_t total=0;
    for(size_t i=1;i<i_stop;++i) {
        Vec x{1, 0, digits[i]}, y{0, 0, V};
        plane(x, y);
        for(size_t j=i+1;j<j_stop;++j) {
            Basis basis{x,y,Vec{0,1,digits[j]}};
            lll(basis);
            Z bound=lower_norm_sq(basis,V);
            if (!total || bound < worst) {
                worst = bound;
                iw = i;
                jw = j;
            }
            ++total;
        }
    }
    if(worst<=6*H*H) throw std::runtime_error("trinomial norm gap failed");
    Z gap=worst-2*H*H;
    mpz_sqrt(gap.get_mpz_t(),gap.get_mpz_t());
    gap-=2*H;
    if(gap<=0) throw std::runtime_error("rounding absorbed norm gap");
    long k3=std::max(1+k2,exact_dyadic_exponent(gap,e));
    std::cout<<"trinomial_height_bits="<<h<<" embedding_bits="<<e
             <<" first_small_i="<<i_stop<<" first_small_j="<<j_stop<<" pairs="<<total
             <<" weakest_pair=("<<iw<<","<<jw<<") lower_squared_norm="<<worst
             <<" uniform_lower=2^-"<<k3<<"\n";
    return k3;
}

using Gram=std::array<std::array<Z,4>,4>;
Z leading2(const Gram& g) {return g[0][0]*g[1][1]-g[0][1]*g[0][1];}
Z mixed3(const Gram& g,int row,int col,const Z& D2) {
    return D2*g[row][col]+(g[0][1]*g[0][col]-g[0][0]*g[1][col])*g[row][1]
           +(g[0][1]*g[1][col]-g[1][1]*g[0][col])*g[row][0];
}
Z mixed2(const Gram& g,int row,int col) {
    return g[0][0]*g[row][col]-g[row][0]*g[0][col];
}
void subtract_gram(Gram& g,int k,int j,const Z& q) {
    if(q==0)return;
    Z diag=g[k][k]+q*(q*g[j][j]-2*g[k][j]);
    for(int i=0;i<4;++i) if(i!=k) {
        mpz_submul(g[k][i].get_mpz_t(),q.get_mpz_t(),g[j][i].get_mpz_t());
        g[i][k]=g[k][i];
    }
    g[k][k]=std::move(diag);
}
void exchange_gram(Gram& g,int k,int j) {
    std::swap(g[k], g[j]);
    for (auto& row : g) std::swap(row[k], row[j]);
}
// LLL needs only integer row subtractions and exchanges.  The projected
// length test is checked directly from the final Gram minors.
Z fourth_norm(Gram g,const Z& V2) {
    int k=3;
    while(k<4) {
        const Z a=g[0][0];
        Z D2;
        if(k>=2)D2=leading2(g);
        if(k==3)subtract_gram(g,k,2,nearest_quot(mixed3(g,k,2,D2),mixed3(g,2,2,D2)));
        if(k>=2)subtract_gram(g,k,1,nearest_quot(mixed2(g,k,1),D2));
        subtract_gram(g,k,0,nearest_quot(g[k][0],a));
        bool good=k==1 ? 4*g[1][1]>=3*a :
            (k==2 ? 4*mixed2(g,2,2)>=3*D2 : 4*mixed3(g,3,3,D2)>=3*mixed3(g,2,2,D2));
        if (good) {
            ++k;
            continue;
        }
        exchange_gram(g, k, k-1);
        k = std::max(1, k-1);
    }
    Z d1=g[0][0],d2=leading2(g),d3=mixed3(g,2,2,d2);
    Z l=mixed3(g,3,2,d2);
    if(d1<=0 || d2<=0 || d3<=0 ||
       d3*mixed3(g,3,3,d2)-l*l != V2*d2)throw std::runtime_error("4D Gram determinant failed");
    Z first = d2/d1, second = d3/d2, third = V2/d3;
    Z low = std::min({d1, first, second, third});
    return low;
}
Z rounded(const Interval& p,const Enclosure& g,const Z& V) {
    Z R=(V*p.lo+g.S/2)/g.S;
    if(abs(R*g.S-V*p.lo)>g.S || abs(R*g.S-V*p.hi)>g.S)
        throw std::runtime_error("unit rounding bound failed");
    return R;
}
void gram_control() {
    size_t checked=0;
    for(int V:{17,31,64,97,256}) for(int seed=0;seed<24;++seed) {
        int p=(3*seed*seed+1)%V,q=(7*seed+3)%V,r=(13*seed*seed+17)%V;
        if(!seed)p=q=r=0;
        Vec x{1,0,p},y{0,0,V};plane(x,y);
        Basis tri{x,y,Vec{0,1,q}};lll(tri);
        Gram gram{};
        for(int t=0;t<3;++t) {
            for(int u=0;u<3;++u)gram[t][u]=dot(tri[t],tri[u]);
            gram[t][3]=gram[3][t]=tri[t][2]*r;
        }
        gram[3][3]=1+r*r;
        Z lower=fourth_norm(gram,Z(V*V));
        // Search all vectors that could have norm squared below this bound.
        int bound=lower.get_si(),k=0;
        while(k*k<bound)++k;
        for(int b=-k;b<=k;++b)for(int c=-k;c<=k;++c)for(int d=-k;d<=k;++d) {
            if(!b&&!c&&!d)continue;
            int resid=std::abs((b*p+c*q+d*r)%V);
            resid=std::min(resid,V-resid);
            if(b*b+c*c+d*d+resid*resid<bound)
                throw std::runtime_error("false 4D lower bound in exhaustive check");
        }
        if(V*V<bound)throw std::runtime_error("missed constant vector");
        ++checked;
    }
    std::cout<<"four_dimensional_controls="<<checked<<" exhaustive projected lattices\n";
}

void four_terms(const Enclosure& g,unsigned h,unsigned extra) {
    const Z H=Z(1)<<h;
    auto bin=binomial(g,h);
    const long k2=exact_dyadic_exponent(bin.lower,g.bits);
    const long k3=trinomial(g,h,40);
    const unsigned E=4*h+extra;
    if(E+32>g.bits || E<=k3+1)throw std::runtime_error("inappropriate 4D precision");
    const Z V=Z(1)<<E, V2=V*V, delta=g.S/V,H2=H*H;
    const Z V3=Z(1)<<(3*h+30),lift3=g.S/V3;
    const Z level3=g.S>>k3, threshold=12*H2;
    std::vector<Interval> power(1,Interval{g.S,g.S});
    std::vector<Z> digits(1,0),prefix_digits(1,0);
    size_t istop=0,jstop=0;
    for(size_t n=1;;++n) {
        auto cur=step(power.back(),g);
        if(!istop && 6*H*cur.hi<=g.S)istop=n;
        if(!jstop && (2*H*cur.hi << (k2+1))<=g.S)jstop=n;
        if((H*cur.hi << (k3+1))<=g.S)break;
        if(cur.hi>=power.back().hi)throw std::runtime_error("input precision cannot certify four-term tail");
        power.push_back(cur);digits.push_back(rounded(cur,g,V));prefix_digits.push_back(rounded(cur,g,V3));
    }
    const size_t kstop=power.size();
    if(!istop || !jstop || istop>jstop || jstop>kstop)throw std::runtime_error("missing ordered cutoff");
    std::uint64_t inspected=0,removed=0;
    Z worst, other_lower = g.S >> std::max(k2+1,k3+1);
    std::array<size_t,3> indices{};
    for(size_t i=1;i<istop;++i) {
        Z local2=second_kind(power[i].lo,g.S,H)-H*(power[i].hi-power[i].lo);
        Vec b1{1,0,digits[i]},b2{0,0,V};plane(b1,b2);
        Vec t1{1,0,prefix_digits[i]},t2{0,0,V3};plane(t1,t2);
        for(size_t j=i+1;j<jstop;++j) {
            Basis tri{b1,b2,Vec{0,1,digits[j]}},small{t1,t2,Vec{0,1,prefix_digits[j]}};
            lll(small);
            Z n3=lower_norm_sq(small,V3)-2*H2, local3=level3;
            if(n3>0) {
                mpz_sqrt(n3.get_mpz_t(),n3.get_mpz_t());
                Z better=(n3-2*H)*lift3;
                if(better>local3)local3=better;
            }
            lll(tri);
            if(abs(det3(tri))!=V)throw std::runtime_error("4D prefix basis determinant failed");
            Gram gram{};
            for(int t=0;t<3;++t)for(int u=0;u<3;++u)gram[t][u]=dot(tri[t],tri[u]);
            for(size_t k=j+1;k<kstop;++k) {
                Z hi=H*power[k].hi;
                if(hi+delta<=local3 || H*power[j].hi+hi+delta<=local2 ||
                   H*(power[i].hi+power[j].hi)+hi+delta<=g.S) {
                    Z m3=local3-hi, m2=local2-H*power[j].hi-hi;
                    Z m1=g.S-H*(power[i].hi+power[j].hi)-hi;
                    Z margin=std::max({m1,m2,m3});
                    if(margin<other_lower)other_lower=margin;
                    removed += kstop-k;
                    break;
                }
                for(int t=0;t<3;++t)gram[t][3]=gram[3][t]=tri[t][2]*digits[k];
                gram[3][3]=1+digits[k]*digits[k];
                Z bound=fourth_norm(gram,V2);
                if (!inspected || bound < worst) {
                    worst = bound;
                    indices = {i,j,k};
                }
                ++inspected;
                if(bound<=threshold)throw std::runtime_error("4D core unresolved at "+
                    std::to_string(i)+","+std::to_string(j)+","+std::to_string(k));
            }
        }
    }
    Z verified=other_lower;
    if(inspected) {
        Z gap=worst-3*H2;
        mpz_sqrt(gap.get_mpz_t(),gap.get_mpz_t());
        gap-=3*H;
        Z core=gap*(g.S/V);
        if(core<verified)verified=core;
    }
    if(verified<delta)throw std::runtime_error("4D quantitative gap failed");
    std::cout<<"four_height_bits="<<h<<" embedding_bits="<<E<<" cutoffs="<<istop<<","<<jstop<<","<<kstop
             <<" exact_lattices="<<inspected<<" gap_pruned="<<removed<<" weakest_triple=("
             <<indices[0]<<","<<indices[1]<<","<<indices[2]<<") lower_squared_norm="<<worst
             <<" uniform_lower=2^-"<<exact_dyadic_exponent(verified,g.bits)<<"\n";
}

unsigned parse_count(const char* arg) {
    std::string s(arg);
    if(s.empty() || s.find_first_not_of("0123456789")!=std::string::npos)
        throw std::runtime_error("expected a nonnegative integer");
    unsigned long value=std::stoul(s);
    if(value>1000000)throw std::runtime_error("parameter exceeds supported precision");
    return static_cast<unsigned>(value);
}

int main(int argc,char** argv) try {
    if(argc==2 && std::string(argv[1])=="control") {
        control();
        gram_control();
        return 0;
    }
    const std::string usage="usage: sparse control | (binomial|binomial-witness) input h | (trinomial|four) input h extra";
    if(argc<4)throw std::runtime_error(usage);
    const std::string mode(argv[1]);
    auto g=load(argv[2]);
    const unsigned h=parse_count(argv[3]);
    if(h>=g.bits/2)throw std::runtime_error("insufficient precision for denominator bound");
    if(argc==4 && (mode=="binomial" || mode=="binomial-witness")) {
        binomial(g,h,mode=="binomial-witness");
    } else if(argc==5 && mode=="trinomial") {
        trinomial(g,h,parse_count(argv[4]));
    } else if(argc==5 && mode=="four") {
        four_terms(g,h,parse_count(argv[4]));
    } else {
        throw std::runtime_error(usage);
    }
    return 0;
} catch(const std::exception& e) {
    std::cerr<<e.what()<<"\n";
    return 1;
}
