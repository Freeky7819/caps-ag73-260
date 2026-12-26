// Dve smeri z 41 in 41. Celice A,B,C,D,G so dane, E,F,H,I iščemo.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>
#if defined(_MSC_VER)
#include <intrin.h>
#endif

using U = std::uint64_t;
using Points = std::vector<int>;
using Need = std::array<int,4>;

void require(bool ok, const char* msg) {
    if (!ok) throw std::runtime_error(msg);
}

int read(int bound) {
    int a;
    require(bool(std::cin >> a) && 0<=a && a<bound, "vhod");
    return a;
}

Points points() {
    Points v(read(21));
    bool used[81] = {};
    for (int& x : v) {
        x=read(81);
        require(!used[x], "podvojena tocka");
        used[x]=true;
    }
    return v;
}

int population(U x) {
#if defined(_MSC_VER)
    return int(__popcnt64(x));
#else
    return __builtin_popcountll(x);
#endif
}

int first(U x) {  // x ni nič
#if defined(_MSC_VER)
    unsigned long index;
    _BitScanForward64(&index,x);
    return int(index);
#else
    return __builtin_ctzll(x);
#endif
}

struct Mask {
    U lo=0, hi=0;
    int count() const { return population(lo)+population(hi); }
    int take() {
        int p=lo ? first(lo) : 64+first(hi);
        remove(p);
        return p;
    }
    void add(int p) { (p<64 ? lo : hi) |= U(1)<<(p%64); }
    void remove(int p) { (p<64 ? lo : hi) &= ~(U(1)<<(p%64)); }
    bool has(int p) const { return ((p<64 ? lo : hi)>>(p%64)) & 1; }
    Mask operator-(Mask b) const { return {lo & ~b.lo, hi & ~b.hi}; }
    Mask operator&(Mask b) const { return {lo & b.lo, hi & b.hi}; }
};

using Pools = std::array<Mask,4>;
int third[729][729];
int level[364][729];

void setup() {
    int n=0;
    for (int i=0; i<729; ++i) {
        for (int j=0; j<729; ++j) {
            for (int d=1; d<729; d*=3)
                third[i][j] += d*((6-i/d%3-j/d%3)%3);
        }
        if (i>=third[0][i]) continue;
        for (int j=0; j<729; ++j) {
            int v=0;
            for (int d=1; d<729; d*=3) v+=(i/d%3)*(j/d%3);
            level[n][j]=v%3;
        }
        ++n;
    }
    require(n==364, "normale");
}

Mask free_points(const Points& x, const Points& y) {
    Mask b{~U(0),(U(1)<<17)-1};
    for (int p : x) for (int q : y) b.remove(third[p][q]);
    return b;
}

void cap(const Points& C) {
    bool found[729] = {};
    for (int p : C) {
        require(!found[p], "ponovljena tocka");
        found[p]=true;
    }
    for (int p : C) for (int q : C)
        if (p<q) require(!found[third[p][q]], "tri na premici");
}

struct Stats {
    U pairs=0, roots=0, nodes=0, witnesses=0;
};
Stats stats;
constexpr int offset[4]={324,405,567,648};

struct Search {
    Mask forbid[4][4][81] = {};
    Pools outside{};
    int cell[81], item[81];

    void link(int a, int b, const Points& v) {
        for (int p=0; p<81; ++p) {
            Mask z;
            for (int x : v) z.add(third[p][x]);
            forbid[a][b][p]=forbid[b][a][p]=z;
        }
    }

    bool visit(Pools P, Need N, int depth, int left) {
        ++stats.nodes;
        if (left>0) {
            int can=0;
            for (int i=0; i<4; ++i)
                can+=std::min(N[i],(P[i]&outside[i]).count());
            if (can<left) return false;
        }
        int best=82, j=-1;
        for (int i=0; i<4; ++i) if (N[i]) {
            int d=P[i].count()-N[i];
            if (d<0) return false;
            if (d<best) { best=d; j=i; }
        }
        if (j<0) return left<=0;
        --N[j];
        // Prva izbrana točka je med prvimi best+1 v tej celici.
        for (int t=0; t<=best; ++t) {
            int x=P[j].take();
            Pools Q;
            for (int i=0; i<4; ++i) Q[i]=P[i]-forbid[j][i][x];
            for (int i=0; i<depth; ++i)
                if (cell[i]==j) Q[j].remove(third[x][item[i]]);
            cell[depth]=j;
            item[depth]=x;
            if (visit(Q,N,depth+1,left-int(outside[j].has(x)))) return true;
        }
        return false;
    }

    int witness(Points v, int n) {
        const int known=int(v.size());
        for (int i=0; i<n-known; ++i) v.push_back(offset[cell[i]]+item[i]);
        cap(v);
        int score[729] = {};
        for (const auto& a : level) {
            int count[3] = {};
            for (int x:v) ++count[a[x]];
            for (int x=0; x<729; ++x) score[x]+=(count[a[x]]<=22);
        }
        Points W;
        for (int p=0; p<729; ++p) if (score[p]==11) W.push_back(p);
        require(W.size()==112, "prica nima 112 tock");
        cap(W);
        ++stats.witnesses;
        int left=n-83;
        for (int i=0; i<known; ++i) left-=(score[v[i]]!=11);
        for (int i=0; i<4; ++i) for (int p=0; p<81; ++p)
            if (score[offset[i]+p]!=11) outside[i].add(p);
        return left;
    }
};

struct Axis { Points first, second; };
using Axes = std::vector<Axis>;

Axes axes(int count, int a) {
    Axes v(count);
    for (auto& f:v) {
        f.first=points();
        f.second=points();
        require(a+int(f.first.size()+f.second.size())==41, "os");
    }
    return v;
}

void add(Points& base, const Points& x, int d) {
    for (int p : x) base.push_back(p+d);
}

void run(int n) {
    stats={};
    std::vector<Need> shapes[21][21][21];
    int count=read(10000);
    for (int i=0; i<count; ++i) {
        int a=read(21), b=read(21), d=read(21);
        Need y;
        for (int& j:y) j=read(21);
        shapes[a][b][d].push_back(y);
    }
    int blocks=read(10000);
    for (int z=0; z<blocks; ++z) {
        Points A=points();
        int a=int(A.size());
        Axes L=axes(read(1000000),a);
        Axes R=axes(read(1000000),a);
        for (const auto& x:L) for (const auto& y:R) {
            const auto& B=x.first; const auto& C=x.second;
            const auto& D=y.first; const auto& G=y.second;
            const auto& list=shapes[a][B.size()][D.size()];
            if (list.empty()) continue;
            ++stats.pairs;
            Pools P={free_points(C,G),free_points(B,G),free_points(C,D),free_points(B,D)};
            Search s;
            s.link(0,1,D); s.link(0,2,B); s.link(0,3,A);
            s.link(1,2,A); s.link(1,3,C); s.link(2,3,G);
            for (const Need& H:list) {
                bool ok=true;
                int total=0;
                for (int i=0; i<4; ++i) {
                    if (P[i].count()<H[i]) ok=false;
                    total+=H[i];
                }
                require(total+82-a==n && total<=80,"velikosti");
                if (!ok) continue;
                s.outside={};
                ++stats.roots;
                if (!s.visit(P,H,0,0)) continue;
                Points v=A;
                add(v,B,81); add(v,C,162); add(v,D,243); add(v,G,486);
                int left=s.witness(v,n);
                ++stats.roots;
                require(!s.visit(P,H,0,left),"odprta postavitev");
            }
        }
    }
    std::cout << n << " " << count << " " << blocks << " " << stats.pairs << " "
              << stats.roots << " " << stats.nodes << " " << stats.witnesses << "\n";
}

int main() {
    try {
        setup();
        run(99); run(100);
        std::string extra;
        require(!(std::cin>>extra), "presezek");
    } catch (const std::exception& e) {
        std::cerr << e.what() << "\n";
        return 1;
    }
}
