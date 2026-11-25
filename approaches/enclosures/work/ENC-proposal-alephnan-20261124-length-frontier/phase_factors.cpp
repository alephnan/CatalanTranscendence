// Distinct-degree factorization over a prime field; coefficients ascend.
#include <algorithm>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <utility>
#include <vector>

using Polynomial = std::vector<int>;

class PrimeField {
    int p;
    int reduce(int a) const {
        int r=a%p;
        return r<0 ? r+p : r;
    }
    int inverse(int a) const {
        for (int b=1; b<p; ++b) if (a*b%p==1) return b;
        throw std::invalid_argument("noninvertible field element");
    }
    static void trim(Polynomial& a) {
        while (!a.empty() && a.back()==0) a.pop_back();
    }
    void monic(Polynomial& a) const {
        if (a.empty()) return;
        int unit=inverse(a.back());
        for (int& c:a) c=c*unit%p;
    }
    // Every reduced coefficient is below 127. A product coefficient sums
    // at most 1,025 such products. Lazy long division subtracts at most
    // 1,025 further products per coefficient, within signed 32-bit range.
    Polynomial divide(Polynomial a, const Polynomial& b, bool want_quotient) const {
        if (b.empty()) throw std::invalid_argument("zero divisor");
        Polynomial quotient(a.size());
        int unit=inverse(b.back());
        for (int i=int(a.size())-int(b.size()); i>=0; --i) {
            int factor=reduce(a[i+b.size()-1])*unit%p;
            quotient[i]=factor;
            if (!factor) continue;
            for (std::size_t j=0; j<b.size(); ++j) a[i+j]-=factor*b[j];
        }
        for (int& c:a) c=reduce(c);
        trim(a);
        if (!want_quotient) return a;
        if (!a.empty()) throw std::logic_error("inexact factor division");
        trim(quotient);
        return quotient;
    }
    Polynomial gcd(Polynomial a, Polynomial b) const {
        trim(b);
        while (!b.empty()) {
            auto r=divide(a,b,false);
            a=std::move(b);
            b=std::move(r);
        }
        monic(a);
        return a;
    }
    Polynomial product(const Polynomial& a, const Polynomial& b, const Polynomial& g) const {
        if (a.empty() || b.empty()) return {};
        Polynomial c(a.size()+b.size()-1);
        for (std::size_t i=0; i<a.size(); ++i)
            if (a[i]) for (std::size_t j=0; j<b.size(); ++j) c[i+j]+=a[i]*b[j];
        return divide(std::move(c),g,false);
    }
    Polynomial frobenius(Polynomial a, const Polynomial& g) const {
        int exponent=p;
        Polynomial result{1};
        while (exponent) {
            if (exponent%2) result=product(result,a,g);
            exponent/=2;
            if (exponent) a=product(a,a,g);
        }
        return result;
    }
public:
    explicit PrimeField(int prime):p(prime) {
        if (p<2 || p>127) throw std::invalid_argument("prime out of range");
        for (int d=2; d*d<=p; ++d)
            if (p%d==0) throw std::invalid_argument("composite modulus");
    }
    std::vector<int> degrees(Polynomial g) const {
        for (int& a:g) a=reduce(a);
        if (g.empty() || !g.back() || g.size()>1025)
            throw std::invalid_argument("degree loss or excessive degree");
        int total=int(g.size())-1;
        Polynomial derivative(total);
        for (int i=1; i<=total; ++i) derivative[i-1]=i*g[i]%p;
        if (gcd(g,derivative).size()!=1) return {}; // repeated factor
        monic(g);
        Polynomial h{0,1};
        std::vector<int> result;
        for (int k=1; 2*k<=int(g.size())-1; ++k) {
            h=frobenius(h,g);
            Polynomial difference=h;
            if (difference.size()<2) difference.resize(2);
            difference[1]=reduce(difference[1]-1);
            auto factor=gcd(g,difference);
            int deg=int(factor.size())-1;
            if (deg==0) continue;
            if (deg%k) throw std::logic_error("distinct-degree multiplicity");
            result.insert(result.end(),deg/k,k);
            g=divide(std::move(g),factor,true);
            h=divide(std::move(h),g,false);
        }
        if (g.size()>1) result.push_back(int(g.size())-1);
        if (std::accumulate(result.begin(),result.end(),0)!=total)
            throw std::logic_error("factor degrees do not sum to input degree");
        return result;
    }
};
int main() {
    int prime,degree;
    while (std::cin>>prime>>degree) {
        if (degree<1 || degree>1024) return 1;
        Polynomial f(degree+1);
        for (int& c:f) if (!(std::cin>>c) || c < -256 || c > 256) return 1;
        auto degrees=PrimeField(prime).degrees(f);
        std::cout<<prime;
        for (int d:degrees) std::cout<<' '<<d;
        std::cout<<'\n';
    }
}
