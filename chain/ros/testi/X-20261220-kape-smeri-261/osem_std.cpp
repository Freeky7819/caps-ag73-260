// Pari polnih 45-kap do osmih izbrisov. Preizkus iz DVA_PARA §1.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>

using Mask = std::uint64_t;
using Points = std::array<int, 45>;

void require(bool ok, const char* text) {
    if (!ok) throw std::runtime_error(text);
}

int read(int bound) {
    int a;
    require(bool(std::cin >> a) && 0 <= a && a < bound, "vhod");
    return a;
}

constexpr int budget = 8;
int third[243][243];
struct Edge { Mask x, y; };
struct List {
    int size;
    Edge edges[budget];
};
using Layer = std::array<List, 243>;
Layer data[budget + 1], buckets;
std::uint64_t nodes[budget + 1] = {};

bool possible(int level, int n, int left, int need) {
    ++nodes[level];
    if (need <= 0) return true;
    if (n < need || !left) return false;
    const auto& row = data[level];
    Mask X = 0, Y = 0;
    int missing = 0;
    for (int j = 0; j < n && missing < need; ++j) {
        const auto& item = row[j];
        int i = 0;
        for (; i < item.size; ++i) {
            Edge e = item.edges[i];
            if ((X & e.x) || (Y & e.y)) continue;
            X |= e.x;
            Y |= e.y;
            break;
        }
        missing += i == item.size;
    }
    if (missing < need) return false;

    // Pri najzgodnejšem izpraznjenem seznamu odpišemo obe krajišči
    // njegovih robov v vseh poznejših seznamih. Plačamo le eno na rob.
    auto& next = data[level + 1];
    for (int first = 0; first + need <= n; ++first) {
        const auto& item = row[first];
        int rest = left - item.size;
        if (rest < 0) continue;
        Mask x = 0, y = 0;
        for (int k = 0; k < item.size; ++k) {
            x |= item.edges[k].x;
            y |= item.edges[k].y;
        }
        int want = need + item.size - 1;
        int m = 0;
        for (int j = first+1; j < n; ++j) {
            auto& out = next[m];
            int d = 0;
            for (int k = 0; k < row[j].size; ++k) {
                Edge e = row[j].edges[k];
                if (!(x & e.x) && !(y & e.y)) out.edges[d++] = e;
            }
            if (!d) --want;
            else if (d <= rest) {
                out.size = d;
                ++m;
            }
        }
        if (possible(level+1, m, rest, want)) return true;
    }
    return false;
}

bool mirror(const Points& x, const Points& y) {
    bool found[243] = {};
    for (int p : y) found[p] = true;
    for (int q : y) {
        int a = third[x[0]][q];
        if (std::all_of(x.begin(), x.end(), [&](int p){return found[third[a][p]];}))
            return true;
    }
    return false;
}

bool check_pair(const Points& x, const Points& y) {
    for (auto& b : buckets) b.size = 0;
    for (int a = 0; a < 45; ++a) {
        for (int b = 0; b < 45; ++b) {
            auto& s = buckets[third[x[a]][y[b]]];
            if (s.size < budget)
                s.edges[s.size] = {Mask(1)<<a, Mask(1)<<b};
            ++s.size;
        }
    }
    int counts[budget+1] = {};
    for (const auto& s : buckets) if (s.size <= budget) ++counts[s.size];
    if (counts[0] == 22 && mirror(x,y)) {
        for (int p = 0; p < 243; ++p) {
            if (buckets[p].size) {
                require(buckets[p].size > budget, "zasedeno mesto");
                continue;
            }
            for (int q=0; q<p; ++q)
                require(buckets[q].size || buckets[third[p][q]].size, "prosti del");
        }
        return true;
    }
    int offset[budget+1] = {};
    for (int j=2; j<=budget; ++j) offset[j] = offset[j-1]+counts[j-1];
    for (const auto& s : buckets) {
        if (s.size && s.size <= budget) {
            auto& out = data[0][offset[s.size]++];
            out.size = s.size;
            std::copy_n(s.edges, s.size, out.edges);
        }
    }
    require(!possible(0,offset[budget],budget,9-counts[0]), "odprta veja");
    return false;
}

int main() {
    try {
        for (int p=0; p<243; ++p)
            for (int q=0; q<243; ++q)
                for (int u=1; u<243; u*=3)
                    third[p][q] += u*((6 - p/u%3 - q/u%3)%3);
        Points choices[22];
        for (auto& a : choices) for (int& p : a) p=read(243);
        int refl=0;
        for (int f=0; f<3936; ++f) {
            int frame[243];
            for (int& p : frame) p=read(243);
            for (const auto& x : choices)
                for (const auto& raw : choices) {
                    Points y;
                    for (int i=0; i<45; ++i) y[i]=frame[raw[i]];
                    refl+=check_pair(x,y);
                }
        }
        std::string extra;
        require(!(std::cin>>extra), "presezek");
        require(refl==22 && nodes[0]+refl==3936*22*22, "pari");
        std::cout << refl;
        for (auto n : nodes) std::cout << " " << n;
        std::cout << "\n";
    } catch (const std::exception& e) {
        std::cerr << e.what() << "\n";
        return 1;
    }
}
