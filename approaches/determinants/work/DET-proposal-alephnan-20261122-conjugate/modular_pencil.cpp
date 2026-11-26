// Optional C++17 accelerator. Input: dimension, A and B (signed hex),
// then odd primes below 2^30. Output: ascending det(A+xB) mod each prime.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <string>
#include <utility>
#include <vector>

using Residue = std::uint32_t;
using Wide = std::uint64_t;
using Row = std::vector<Residue>;
using Matrix = std::vector<Row>;

struct Field {
    Residue p;
    explicit Field(Residue prime) : p(prime) {}

    Residue reduce(Wide x) const {
        return static_cast<Residue>(x % p);
    }
    Residue mul(Residue a, Residue b) const { return reduce(Wide(a)*b); }
    Residue plus(Residue a, Residue b) const { return a+b >= p ? a+b-p : a+b; }
    Residue minus(Residue a, Residue b) const { return a >= b ? a-b : a+p-b; }
    Residue inverse(Residue a) const {
        Residue result = 1;
        for (auto power = p-2; power; power >>= 1) {
            if (power & 1) result = mul(result, a);
            a = mul(a, a);
        }
        return result;
    }
    Residue parse(const std::string& word) const {
        bool negative = word[0] == '-';
        Residue result = 0;
        for (std::size_t i = negative; i < word.size();) {
            auto count = std::min<std::size_t>(7, word.size()-i);
            Residue limb = 0;
            for (std::size_t j = 0; j < count; ++j) {
                char c = word[i++];
                limb = 16*limb + (c <= '9' ? c-'0' : c-'a'+10);
            }
            result = reduce((Wide(result) << (4*count)) + limb);
        }
        return negative ? minus(0, result) : result;
    }
};

// Gauss-Jordan on [A | B]. Keep det A and return A^{-1}B in H.
Residue solve(Matrix& augmented, Matrix& h, const Field& f) {
    int n = static_cast<int>(augmented.size());
    Residue det = 1;
    for (int j=0; j<n; ++j) {
        int i=j;
        while (i<n && !augmented[i][j]) ++i;
        if (i==n) return 0;
        if (i!=j) {
            std::swap(augmented[i], augmented[j]);
            det = f.minus(0,det);
        }
        Row& pivot = augmented[j];
        det = f.mul(det,pivot[j]);
        Residue inverse = f.inverse(pivot[j]);
        for (int k=j+1; k<2*n; ++k) pivot[k] = f.mul(pivot[k],inverse);
        for (int r=0; r<n; ++r) if (r!=j && augmented[r][j]) {
            Row& row = augmented[r];
            Residue factor = row[j];
            for (int k=j+1; k<2*n; ++k) row[k]=f.minus(row[k],f.mul(factor,pivot[k]));
        }
    }
    for (const auto& row: augmented) h.emplace_back(row.begin()+n, row.end());
    return det;
}

Row characteristic(Matrix& h, const Field& f) {
    int n = static_cast<int>(h.size());
    for (int j=0; j+2<n; ++j) {
        int s=j+1;
        while (s<n && !h[s][j]) ++s;
        if (s==n) continue;
        if (s!=j+1) {
            std::swap(h[s],h[j+1]);
            for (auto& row:h) std::swap(row[s],row[j+1]);
        }
        Residue inverse = f.inverse(h[j+1][j]);
        for (int i=j+2; i<n; ++i) if (h[i][j]) {
            Residue t = f.mul(h[i][j],inverse);
            for (int k=j; k<n; ++k) h[i][k]=f.minus(h[i][k],f.mul(t,h[j+1][k]));
            for (auto& row:h) row[j+1]=f.plus(row[j+1],f.mul(t,row[i]));
        }
    }
    Matrix polynomials{{1}};
    for (int k=0; k<n; ++k) {
        Row next(k+2);
        std::copy(polynomials[k].begin(), polynomials[k].end(), next.begin()+1);
        Residue product = 1;
        for (int j=k; j>=0; --j) {
            Residue weight = f.mul(product,h[j][k]);
            for (int i=0; i<=j; ++i)
                next[i]=f.minus(next[i],f.mul(weight,polynomials[j][i]));
            if (j) product=f.mul(product,h[j][j-1]);
            if (!product) break;
        }
        polynomials.push_back(std::move(next));
    }
    return polynomials.back();
}

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    int n;
    if (!(std::cin>>n) || n<1) return 1;
    std::vector<std::vector<std::string>> input(n,std::vector<std::string>(2*n));
    for (auto& row:input) for (auto& x:row) if (!(std::cin>>x)) return 1;
    for (Residue p; std::cin>>p;) {
        if (p<3 || p >= (1U<<30)) return 1;
        Field field(p);
        Matrix augmented(n,Row(2*n)), h;
        for (int i=0; i<n; ++i) for (int j=0; j<2*n; ++j)
            augmented[i][j]=field.parse(input[i][j]);
        auto det=solve(augmented,h,field);
        std::cout<<p;
        if(det) {
            auto coefficients=characteristic(h,field);
            for(int j=0; j<=n; ++j) {
                auto v=field.mul(det,coefficients[n-j]);
                std::cout<<' '<<(j%2 ? field.minus(0,v) : v);
            }
        }
        std::cout<<'\n';
    }
}
