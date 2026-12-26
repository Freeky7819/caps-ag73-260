// Vse 40-kape do pokritja iz seznama REZ40. Glej MODELI40.md.
// Iz presek.cpp in stik40.cpp Senc, 5a04310bf8a88be7e90f310208afb6f7504d41bf.
// Uporabljamo M, Axis, first, strige in razvejanje po točkah obeh dopolnitev.
// Razlike parov, izločanje s premicami in izvoz vseh preostalih slik so tu novi.
#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
#include <iostream>
#include <string>
#include <vector>
#ifdef _MSC_VER
#include <intrin.h>
int pc(unsigned long long n) { return (int)__popcnt64(n); }
int bit(unsigned long long n) {
  unsigned long k;
  _BitScanForward64(&k, n);
  return (int)k;
}
#else
int pc(unsigned long long n) { return __builtin_popcountll(n); }
int bit(unsigned long long n) { return __builtin_ctzll(n); }
#endif
using namespace std;
using U = unsigned long long;
struct M {
  U a = 0, b = 0;
  int size() const { return pc(a) + pc(b); }
  int first() const { return a ? bit(a) : 64 + bit(b); }
  bool empty() const { return !(a | b); }
  void add(int i) {
    if (i < 64)
      a |= 1ull << i;
    else
      b |= 1ull << (i - 64);
  }
  void drop(int i) {
    if (i < 64)
      a &= ~(1ull << i);
    else
      b &= ~(1ull << (i - 64));
  }
  bool has(int i) const { return i < 64 ? (a >> i) & 1 : (b >> (i - 64)) & 1; }
  M operator&(M y) const { return {a & y.a, b & y.b}; }
  M operator-(M y) const { return {a & ~y.a, b & ~y.b}; }
  M operator|(M y) const { return {a | y.a, b | y.b}; }
};

int third[81][81];
M all;

struct Axis {
  int n = 0;
  M ban[81];
  int el[20];
  void read() {
    if (!(cin >> n) || n < 1 || n > 20)
      abort();
    M unique;
    for (int j = 0; j < n; j++) {
      int u;
      if (!(cin >> u) || u < 0 || u >= 81 || unique.has(u))
        abort();
      unique.add(u);
      el[j] = u;
      for (int i = 0; i < 81; i++)
        ban[i].add(third[i][u]);
    }
  }
};

using Perm = array<int, 81>;
int delta40[81][81];
int pop40(M &m) {
  int i = m.first();
  m.drop(i);
  return i;
}

struct Axes40 {
  Axis x;
  vector<Perm> group;
  int small[21]{}, big[21]{};
  int last = 0;

  // Premik po strigu. Prva točka manjše celice je 0.
  bool first(int n) const {
    for (int i = 0; i < n; ++i)
      for (const auto &g : group) {
        int seq[5]{};
        bool tied = false;
        for (int j = 0; j < n; ++j)
          if (i != j) {
            int v = seq[j] = delta40[g[small[j]]][g[small[i]]];
            if (v < small[1])
              return false;
            if (v == small[1])
              tied = true;
          }
        if (n > 2 && tied) {
          sort(seq, seq + n);
          if (lexicographical_compare(seq, seq + n, small, small + n))
            return false;
        }
      }
    return true;
  }
  int req=0;
  M gap[81][81]{};
  int low[81]{};
  unsigned long long hits=0;
  void collect(int n, int b) {
    ++hits;
    for(int j=0;j<b;++j)cout << 81+big[j] << ' ';
    for(int j=0;j<n;++j)cout << 162+small[j] << (j+1==n?'\n':' ');
  }
  // Če najdemo več disjunktnih premic kot dovoljenih izpustov, veja odpade.
  inline bool can(M p, int r)const{
    int k=p.size()-r;
    if(k<0)return false;
    if(k>6 || r<=3)return true;
    while(p.size()>=3 && k>=0){
      int a=pop40(p);
      for(M t=p;!t.empty();){
        int b=pop40(t),c=third[a][b];
        if(t.has(c)){p.drop(b);p.drop(c);--k;break;}
      }
    }
    return k>=0;
  }
  void choose(int b, int r, M pool, int n) {
    if (!r) {
      collect(n, b);
      return;
    }
    if(!can(pool,r))return;
    while (pool.size() >= r) {
      int y = pop40(pool);
      M c = pool;
      for (int j = 0; j < b; ++j)
        c.drop(third[y][big[j]]);
      if (c.size() + 1 < r)
        continue;
      big[b] = y;
      choose(b + 1, r - 1, c, n);
    }
  }
  void extend(int n, M C, M B) {
    if (n >= 2 && n <= 5 && !first(n))return;
    if (n==2) C=(C-gap[small[1]][0])-gap[small[1]][small[1]];
    int need = 40 - x.n - n;
    if (n==last && B.size() >= need)
      choose(0, need, B, n);
    if (n >= last || C.size() < last-n)return;
    while (C.size() >= last-n) {
      int y = pop40(C);
      M b = B - x.ban[y];
      if (b.size() < req) continue;
      M c = n<2 ? C : (C-gap[small[1]][y]);
      for (int j = 0; j < n; ++j)c.drop(third[y][small[j]]);
      small[n] = y;
      extend(n + 1, c, b);
    }
  }
  void run(int n){
    if(n<2 || n>7)abort();
    x.read();
    if(x.n<17 || x.n>20 || 40-x.n-n>20 || n+x.n>40)abort();
    int len;
    if(!(cin>>len) || len<1)abort();
    group.resize(len);
    for(auto &g:group)for(int &v:g)
      if(!(cin>>v)||v<0||v>=81)abort();
    // Leksikografsko najmanjši S. Pri paru lahko oba vrstna reda
    // normaliziramo s strigom in nato primerjamo drugo točko.
    for(int v=0;v<81;++v){
      low[v]=81;
      for(auto &g:group)low[v]=min(low[v],min(delta40[g[v]][g[0]],delta40[g[0]][g[v]]));
    }
    for(int p=0;p<81;++p)for(int y=0;y<81;++y)for(int w=0;w<81;w++)if(low[delta40[y][w]]<p)gap[p][y].add(w);
    last=n;
    req=40-x.n-n;
    M c=all;c.drop(0);
    extend(1,c,all-x.ban[0]);
    cout << "skupaj " << hits << '\n';
  }
};
void init40() {
  ios::sync_with_stdio(false);
  cin.tie(nullptr);
  for (int i = 0; i < 81; ++i) {
    all.add(i);
    for (int j = 0; j < 81; ++j)
      for (int p = 1; p < 81; p *= 3) {
        third[i][j] += p * ((6 - i / p % 3 - j / p % 3) % 3);
        delta40[i][j] += p * ((3 + i / p % 3 - j / p % 3) % 3);
      }
  }
}
int main(int argc, char **argv) {
  if(argc!=2)return 1;
  init40();
  Axes40 work;
  work.run(atoi(argv[1]));
  return 0;
}
