// Druga pot od podprofilov do vseh K, J, I in H.
// Vse urejene vrstice, brez redukcij po simetrijah in brez uvoza iz Pythona.
#include <algorithm>
#include <array>
#include <cstdint>
#include <functional>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
using Z = int64_t;
using Row = array<int, 3>;
using Grid = array<Row, 3>;
using Weights = array<Z, 17>;

void require(bool ok) {
    if (!ok) throw runtime_error("pregled ni uspel");
}
struct Rule {
    string mode;
    // 7 momentov, 3 na X, 3 na Y, 3 tezisca, W
    Weights w;
    Z maximum = numeric_limits<Z>::min(), count = 0;
    void record(Z score) {
        require(score < 0);
        ++count;
        maximum = max(maximum, score);
    }
};
struct Case {
    char name;
    Row t;
    vector<Rule> rules;
};

vector<Case> tests = {
    {'H', {100,100,62}, {
        {"NN", {-15682,-158,-12777,-156,-5799,-61,-2261,
                2686496,333472,109414,1564489,111722,72684,0,0,0,0}},
        {"ND", {-6700,-38,-2754,-38,-2835,-33,-871,
                1396164,272068,40008,481334,175178,0,0,0,0,0}},
        {"DD", {-595961,-11939,-595961,-11939,-212860,-2543,-93492,
                76556587,16732163,0,76556587,16732163,0,31568,31568,0,23501}}}},
    {'I', {100,99,63}, {
        {"NN", {-6336,-81,-6651,-72,-4656,-58,-1295,
                814568,29832,39481,786203,103893,31865,0,0,0,0}},
        {"DN", {-1789,-27,-1734,-13,-1583,-21,-405,
                110698,33271,0,272878,57792,10584,0,0,0,0}},
        {"ND", {-10534,-45,-7359,-81,-10986,-131,-2494,
                2020803,315509,64015,1715125,0,0,0,0,0,0}},
        {"DD", {-8342,-162,-6480,-106,-4595,-70,-1482,
                811886,370042,0,363977,0,0,2217,0,0,211}}}},
    {'J', {100,98,64}, {
        {"AA", {-602138,-8669,-565819,-8061,-527501,-7435,-145702,
                0,0,0,0,0,0,119427,0,17659,0}}}},
    {'K', {99,99,64}, {
        {"DD", {-5381,-86,-5381,-86,-4134,-62,-1219,
                0,0,0,0,0,0,0,0,0,0}},
        {"NA", {-23563,-341,-25886,-373,-27247,-391,-6652,
                0,0,0,0,0,0,0,0,0,0}}}}
};

bool sub[46][46][46];
uint64_t mask3[46][46];

void parents() {
    for (Row q : {Row{22,45,45}, Row{36,36,40}}) {
        do {
            for (int a=0; a<=q[0]; ++a)
                for (int b=0; b<=q[1]; ++b)
                    for (int c=0; c<=q[2]; ++c) sub[a][b][c] = true;
        } while (next_permutation(q.begin(),q.end()));
    }
    for (int i=0; i<=45; ++i)
        for (int j=0; j<=45; ++j)
            for (int k=0; k<=45; ++k)
                if (i+j+k<=100 || sub[i][j][k]) mask3[i][j] |= uint64_t(1)<<k;
}

Row sorted(Row a) {
    sort(a.begin(), a.end(), greater<int>());
    return a;
}
bool banned(Row t) {
    constexpr int thresholds[] = {98,97,95,95,94,93,92,92,92,92,92};
    if (t[0]>112) return true;
    return t[0]>=102 && t[1]>=thresholds[t[0]-102];
}
bool critical(Row t) {
    Z v = 0, h = 1;
    for (int j=0; j<3; ++j) {
        Z x=3*t[j]-262;
        v+=x*x;
        h*=x;
    }
    // Navadni kriterij. Izpusceni profil (108,96,58) je ze v banned.
    Z dv=v/6-1, dh=h-2;
    return dv>0 && 251082*dh<=-17413920*dv;
}
vector<Row> rows(int n) {
    vector<Row> v;
    for (int a=0; a<=45; ++a)
        for (int b=0; b<=45; ++b)
            if (n-a-b>=0 && n-a-b<=45) v.push_back({a,b,n-a-b});
    return v;
}

struct Pencil {
    Grid cells;
    array<Row,4> levels{};
    static int line(int i,int j,int k) {
        return k==0 ? i : (j+(k-1)*i)%3;
    }
    void form(Row target) {
        levels[0]=target;
        for (int k=1; k<4; ++k)
            for (int i=0; i<3; ++i)
                for (int j=0; j<3; ++j)
                    levels[k][line(i,j,k)]+=cells[i][j];
    }
    Grid at(int k,Row t) const {
        Row order={0,1,2};
        while (Row{levels[k][order[0]],levels[k][order[1]],levels[k][order[2]]}!=t)
            require(next_permutation(order.begin(),order.end()));
        Grid h{};
        for (int i=0; i<3; ++i)
            for (int j=0; j<3; ++j)
                h[line(i,j,k)][i]=cells[i][j];
        return {h[order[0]],h[order[1]],h[order[2]]};
    }
    int intersection(int e,int f,int c) const {
        for (int i=0; i<3; ++i)
            for (int j=0; j<3; ++j)
                if (levels[e][line(i,j,e)]==c && levels[f][line(i,j,f)]==c)
                    return cells[i][j];
        throw logic_error("presek");
    }
};

bool domain(const Grid& g,const string& m) {
    for (int i=0; i<2; ++i) {
        const auto& q = g[i];
        if (m[i]=='N' && !sub[q[0]][q[1]][q[2]]) return false;
        if (m[i]=='D' && (q[0]>=42)+(q[1]>=42)+(q[2]>=42)>1) return false;
    }
    return true;
}
Z cost(const Grid& g,const Rule& rule,const Row& t) {
    const auto& w=rule.w;
    Z ans=0;
    for (int i=0; i<3; ++i) {
        const auto& q=g[i];
        Z n=t[i], v=0, h=1;
        for (int x : q) { Z d=3*x-n; v+=d*d; h*=d; }
        ans+=w[2*i]*(364*(v/6)-n*(729-n)/2);
        ans+=w[2*i+1]*(364*h-n*(729-n*n));
        const int center=int((n*(q[1]+2*q[2]))%3);
        ans+=w[13+i]*(364*q[center]-121*n);
        if (i==2) break;
        Row s=sorted(q);
        int p=7+3*i;
        if (rule.mode[i]=='D') {
            ans+=w[p]*(1-364*(s[0]>=42));
            ans+=w[p+1]*(3-364*count(q.begin(),q.end(),41));
        }
        if (rule.mode[i]=='N') {
            ans+=w[p]*(364*(s[2]<=22)-56);
            ans+=w[p+1]*(364*max(0,22-s[2])+11*n-1223);
            ans+=w[p+2]*(364*(s[2]<23?s[2]:s[0])-121*n);
        }
    }
    Z mix=0;
    for (int i=0; i<3; ++i)
        for (int j=0; j<3; ++j)
            mix+=g[0][i]*g[1][j]*g[2][(6-i-j)%3];
    return ans+w[6]*(364*mix-121*t[0]*t[1]*t[2]);
}

void check_case(Case test) {
    Row t=test.t;
    bool ok[113][113]={};
    int nb=0;
    for (int a=0; a<=112; ++a)
        for (int b=0; b<=112; ++b) {
            Row z={a,b,262-a-b};
            Row q=sorted(z);
            if (q[0]>112) continue;
            nb+=banned(q) && q==z;
            ok[a][b]=!banned(q) && !(q>t && critical(q));
        }
    require(nb==156);
    auto X=rows(t[0]),Y=rows(t[1]),Zs=rows(t[2]);
    Z used=0;
    for (auto x:X) for (auto y:Y) {
        uint64_t m[3]={~uint64_t(0),~uint64_t(0),~uint64_t(0)};
        for (int i=0; i<3; ++i)
            for (int j=0; j<3; ++j)
                m[(6-i-j)%3]&=mask3[x[i]][y[j]];
        for (auto z:Zs) {
            if (!(m[0]>>z[0]&1) || !(m[1]>>z[1]&1) || !(m[2]>>z[2]&1)) continue;
            Pencil p{{x,y,z}};
            p.form(t);
            bool pass=true;
            for (int j=1; j<=3; ++j) {
                Row q=p.levels[j];
                if (!ok[q[0]][q[1]]) { pass=false; break; }
            }
            if (!pass) continue;
            ++used;
            for (auto& r:test.rules) {
                if (!domain(p.cells,r.mode)) continue;
                Z u=cost(p.cells,r,t);
                if (r.w[16]) {
                    array<int,4> views{};
                    int k=0;
                    for (int j=0; j<=3; ++j)
                        if (sorted(p.levels[j])==t) views[k++]=j;
                    bool good=true;
                    for (int j=1; j<k; ++j) {
                        auto h=p.at(views[j],t);
                        if (!domain(h,r.mode)) { good=false; break; }
                        u+=cost(h,r,t);
                    }
                    if (!good) continue;
                    Z c=t[2];
                    Z w=k*c*(262-c);
                    for (int a=0; a<k; ++a)
                        for (int b=a+1; b<k; ++b)
                            w+=728*(262*p.intersection(views[a],views[b],int(c))-c*c);
                    u+=r.w[16]*w;
                }
                r.record(u);
            }
        }
    }
    cout<<test.name<<" vse "<<X.size()*Y.size()*Zs.size()<<" dopustne "<<used<<endl;
    for (const auto& r:test.rules) {
        require(r.count>0);
        cout<<r.mode<<" "<<r.count<<" "<<r.maximum<<endl;
    }
}
int main() {
    parents();
    for (auto t:tests) check_case(t);
    cout<<"OK"<<endl;
}
