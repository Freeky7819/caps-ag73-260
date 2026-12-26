#pragma once
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <set>
#include <map>
#include <sstream>
#include <string>
#include <utility>
#include <vector>
#include <unordered_map>
#include <functional>
#include <fstream>
#include <chrono>
#include <stdexcept>
#include <omp.h>
using namespace std;

using U64 = uint64_t;
using Bits = __uint128_t;
using Byte = uint8_t;
using Points = vector<int>;
using Matrix = array<int,9>;
using Four = array<int,4>;

void require(bool ok, const string& msg) {
    if (!ok) throw runtime_error(msg);
}
template<class T> void read(istream& f, T& x) {
    if (!(f >> x)) throw runtime_error("Neveljaven ali nepopoln vhod");
}
string decimal(Bits n) {
    if (!n) return "0";
    string s;
    do { s += char('0' + n % 10); } while (n /= 10);
    reverse(s.begin(),s.end());
    return s;
}
constexpr Bits bit(int p) { return Bits(1) << p; }
constexpr Bits ALL = bit(81)-1;
inline int pop(Bits x) {
    return __builtin_popcountll(U64(x)) + __builtin_popcountll(U64(x>>64));
}
inline int first(Bits x) {
    return U64(x) ? __builtin_ctzll(U64(x)) : 64 + __builtin_ctzll(U64(x>>64));
}
inline int take(Bits& x) {
    int i=first(x);
    x &= x-1;
    return i;
}
Points elements(Bits x) {
    Points v;
    while (x) v.push_back(take(x));
    return v;
}
Bits mask(const Points& v) {
    Bits a=0;
    for (int x:v) {
        require(0<=x && x<81 && !(a & bit(x)), "Točka celice");
        a |= bit(x);
    }
    return a;
}
void write_set(ostream& f, Bits x) {
    f<<' '<<pop(x);
    while(x) f<<' '<<take(x);
}
Bits read_set(istream& f) {
    int n; read(f,n); require(0<=n && n<=81,"Velikost celice");
    Points v(n);
    for (int& x:v) read(f,x);
    return mask(v);
}
int add3(int x, int y) {
    int z=0;
    for (int p=1; x || y; p*=3,x/=3,y/=3) z+=((x+y)%3)*p;
    return z;
}
int neg(int x) { return add3(x,x); }
int dot(int x,int y) {
    int z=0;
    for (;x && y;x/=3,y/=3) z+=(x%3)*(y%3);
    return z%3;
}
int third6[729][729];
Byte plus4[81][81], minus4[81][81], third[81][81];
Bits ban[81][81];
void init_field() {
    for (int i=0;i<729;i++) for (int j=0;j<729;j++)
        third6[i][j]=neg(add3(i,j));
    for (int i=0;i<81;i++) for (int j=0;j<81;j++) {
        plus4[i][j]=add3(i,j);
        minus4[i][j]=add3(i,neg(j));
        third[i][j]=third6[i][j];
        ban[i][j]=bit(third[i][j]);
    }
}
bool cap(const Points& v) {
    array<bool,729> in{};
    for (int x:v) {
        if (x<0 || x>=729 || in[x]) return false;
        in[x]=true;
    }
    for (int x:v) for (int y:v)
        if (x<y && in[third6[x][y]]) return false;
    return true;
}
bool cap4(Bits a) {
    for (Bits x=a;x;) {
        int p=take(x);
        for (Bits y=x;y;) if (ban[p][take(y)] & a) return false;
    }
    return true;
}
struct Axis {
    Bits y=0,z=0;
    bool operator<(const Axis& b) const { return y==b.y ? z<b.z : y<b.y; }
    bool operator==(const Axis& b) const { return y==b.y && z==b.z; }
};
using Map4 = array<Byte,81>;
Map4 identity4() {
    Map4 f;
    iota(f.begin(),f.end(),0);
    return f;
}
Bits image(Bits x, const Map4& f) {
    Bits y=0;
    while(x) y |= bit(f[take(x)]);
    return y;
}
Axis image(Axis a, const Map4& f) { return {image(a.y,f),image(a.z,f)}; }
Bits shift(Bits x, int v) {
    Bits y=0;
    while(x) y |= bit(plus4[v][take(x)]);
    return y;
}
int sum4(Bits x) {
    int s=0;
    while(x) s=plus4[s][take(x)];
    return s;
}
// Če velikost ni deljiva s 3, za izhodišče vzamemo težišče.
// Sicer v ničlo prenesemo zaporedoma vse točke ene plasti.
Axis shear(Axis a) {
    int m=pop(a.y)%3, n=pop(a.z)%3;
    if (m || n) {
        int v=m ? sum4(a.y) : sum4(a.z);
        if (m==1 || (!m && n==2)) v=minus4[0][v];
        return {shift(a.y,v),shift(a.z,minus4[0][v])};
    }
    if (!a.y && !a.z) return a;
    Axis best{ALL,ALL};
    for (Bits p=a.y ? a.y : a.z;p;) {
        int v=take(p);
        if (a.y) v=minus4[0][v];
        Bits y=shift(a.y,v);
        if (y<=best.y) best=min(best,Axis{y,shift(a.z,minus4[0][v])});
    }
    return best;
}
struct Rep {
    Axis a;
    int count=0, stab=0;
};
struct Class {
    Bits x=0;
    vector<Map4> group;
    map<int,vector<Rep>> profiles; // velikost celice pri t=1
    map<int,int> raw;
};
using Catalog = vector<Class>;
using Tables = vector<Matrix>;
Tables read_tables(istream& in) {
    int n; read(in,n); require(n==361,"Število tabel");
    Tables t(n);
    for (Matrix& m:t) {
        for (int& i:m) {read(in,i); require(i>=0 && i<=81,"Podatek tabele");}
        require(m[0]>=15 && m[0]<=20 && m[0]+m[1]+m[2]==40 &&
                m[0]+m[3]+m[6]==40 && accumulate(m.begin(),m.end(),0)==101,"Tabela");
    }
    return t;
}
Four quotas(const Matrix& m) {return {m[4],m[5],m[7],m[8]};}
