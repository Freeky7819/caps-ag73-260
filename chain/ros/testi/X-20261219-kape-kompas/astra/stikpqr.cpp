// Stik PQR v oddaljeni 101-kapi. Vhod pripravi stikpqr.py.
// Skupne operacije v F3^4, normiranje po strigih in preverjanje priče
// podedujemo iz rr101.cpp in presek.cpp Senc.
#define SKIP_MAIN40
#include "rr101.cpp"
struct Axes:Axes40{
  // Na vsaki osi sta oba sosednja nivoja urejena po velikosti.
  // Pri izenačenju pošlje Python oba vrstna reda.
  void read(){
    int k; x.read();if(!(cin>>k))abort();
    if(k<1 || x.n<16 || x.n>20)abort();
    group.resize(k);
    for(auto &g:group)for(int &v:g)if(!(cin>>v) || v<0 || v>=81)abort();
    if(!(cin>>k)||k<0)abort();
    while(k--){
      int n;if(!(cin>>n))abort();
      int b=40-x.n-n;
      if(n<0||b<n||b>20)abort();
      for(int j=0;j<b;++j)cin>>big[j];
      for(int j=0;j<n;++j)cin>>small[j];
      if(!cin)abort();
      for(int j=0;j<b;++j)if(big[j]<0 || big[j]>=81)abort();
      for(int j=0;j<n;++j)if(small[j]<0 || small[j]>=81)abort();
      if(n)collect(n,b);
      else {
        for(int j=0;j<b;++j)small[j]=big[j];
        Key first=norm(group[0],b,0);
        if(!right[0].count(first)){
          left[0].insert(first);
          for(auto &g:group)right[0].insert(norm(g,b,0));
        }
      }
    }
  }
  using K=array<int,4>;
  struct Exact:Search {
    Cells chosen{};
    // Vsaka od štirih celic mora prispevati še k[i] točk.
    // Pri omejitvi missing zahtevamo še toliko izbir zunaj ene 112-kape.
    bool search(Cells pool,K k,int missing) {
      ++nodes;
      int best=-1,slack=100,can=0;
      for(int i=0;i<4;i++)if(k[i]){
        int gap=pool[i].size()-k[i];
        if(gap<0)return false;
        if(best<0 || gap<slack || (gap==slack && k[i]>k[best])){slack=gap;best=i;}
        if(missing>0)can+=min(k[i],(outside[i]&pool[i]).size());
      }
      if(can<missing)return false;
      if(best<0){found=chosen;return true;}
      // Če bi točka v drugem delu pustila premalo sosedov, jo izpustimo.
      if(slack>0 && k[best]>1) {
        for(int i=0;i<4;i++)if(i!=best && k[i] && pool[i].size()<k[i]+edges[best][i]->n){
          int rest=pool[i].size()-k[i];
          M m=pool[best];
          while(!m.empty()) {
            int v=pop40(m);
            if((pool[i]&edges[best][i]->ban[v]).size()>rest) {
              pool[best].drop(v);
              if(--slack<0)return false;
            }
          }
        }
      }
      // Razvejamo po prvi izbrani točki v celici z najmanjšo rezervo.
      --k[best];
      for(int left=slack;left>=0;--left){
        int x=pop40(pool[best]);
        Cells q=pool;
        bool ok=true;
        for(int i=0;i<4;++i)if(i!=best && k[i]){
          q[i]=q[i]-edges[best][i]->ban[x];
          if(q[i].size()<k[i]){ok=false;break;}
        }
        if(!ok)continue;
        if(k[best]){
          for(M m=chosen[best];!m.empty();)q[best].drop(third[x][pop40(m)]);
          if(q[best].size()<k[best])continue;
        }
        chosen[best].add(x);
        if(search(q,k,missing-int(missing>0 && outside[best].has(x))))return true;
        chosen[best].drop(x);
      }
      return false;
    }
    bool fit(Cells pool,K k,int gap){
      chosen={};
      return search(pool,k,gap);
    }
  };
  struct Bounds {
    unsigned char need[21][21][21]; // po treh celicah še najmanj toliko v četrti
    explicit Bounds(const vector<K> &vec) {
      for(auto &a:need)for(auto &b:a)for(auto &v:b)v=21;
      for(auto k:vec) {
        auto &v=need[k[3]][k[1]][k[2]];
        if(v>k[0])v=(unsigned char)k[0];
      }
      for(int i=0;i<21;++i)for(int j=0;j<21;++j)for(int h=0;h<21;++h) {
        auto &v=need[i][j][h];
        if(i)v=min(v,need[i-1][j][h]);
        if(j)v=min(v,need[i][j-1][h]);
        if(h)v=min(v,need[i][j][h-1]);
      }
    }
  };
  static inline M holes(const unsigned char *p,int n,const Axis &b){
    M t=all;
    for(int i=0;i<n;++i)t=t-b.ban[p[i]];
    return t;
  }
  static void describe(const Axis &a) {
    cerr<<" [";
    for(int i=0;i<a.n;++i)cerr<<a.el[i]<<' ';
    cerr<<"]";
  }
  void run(int p,int q,vector<K> vec,int part=0,int parts=1) {
    int a=x.n;
    if(left[q].size()*right[p].size() < left[p].size()*right[q].size()) {
      swap(p,q);
      for(auto &k:vec)swap(k[1],k[2]);
    }
    vector<Key> L(left[p].begin(),left[p].end());
    vector<Pair> compact;
    compact.reserve(L.size());
    for(const Key &kl:L)compact.push_back(expand(kl,p,false));
    Exact s;
    s.need=21+a;
    long long pass0=0,grid=0,nr=0;
    int h=0;
    if(!L.empty() && !right[q].empty()) {
      Bounds low(vec);
      // Naloga je lahko razdeljena po ostankih indeksa desne osi.
      for(const auto &kr:right[q]) {
        if(h++%parts!=part)continue;
        ++nr;
        Pair r=expand(kr,q,false);
        const Axis &u=r.a,&v=r.b;
        for(size_t ii=0;ii<L.size();++ii) {
          const Key &kl=L[ii];
          Cells pool;
          pool[3]=holes(kl.data()+p,40-a-p,u);
          int m3=min(20,pool[3].size());
          if(low.need[m3][20][20]>20)continue;
          pool[1]=holes(kl.data()+p,40-a-p,v);
          int m1=min(20,pool[1].size());
          if(low.need[m3][m1][20]>20)continue;
          pool[2]=holes(kl.data(),p,u);
          int m2=min(20,pool[2].size());
          int m=low.need[m3][m1][m2];
          if(m>20)continue;
          pool[0]=holes(kl.data(),p,v);
          int m0=min(20,pool[0].size());
          if(m>m0)continue;
          const Pair &l=compact[ii];
          const Axis &y=l.a,&z=l.b;
          s.edge(0,1,u,45);
          s.edge(2,3,v,45);
          s.edge(0,2,y,45);
          s.edge(1,3,z,45);
          s.edge(0,3,x,45);
          s.edge(1,2,x,45);
          if(pool[0].size()<s.need && s.cover(pool,s.need)<s.need)continue;
          ++pass0;
          int cut=0;
          for(const auto &k:vec){
            if(k[0]>m0 || k[1]>m1 || k[2]>m2 || k[3]>m3)continue;
            ++grid;
            // Omejitev na točno iste osi velja tudi za naslednjo četverico.
            s.missing=0;
            if(s.fit(pool,k,cut)){
              if(s.witness(x,y,z,u,v)){
                // witness izrecno preveri vseh 112 točk. Drugi spust je popoln.
                ++s.near;
                cut=max(0,s.missing);
                if(!s.fit(pool,k,cut))continue;
              }
              ++s.open;
              if(s.open<=3){
                cerr<<"OPEN "<<a<<' '<<p<<' '<<q;
                for(int v:k)cerr<<' '<<v;
                describe(x);describe(y);describe(z);describe(u);describe(v);
                for(M mm:s.found){cerr<<" [";while(!mm.empty())cerr<<pop40(mm)<<' ';cerr<<"]";}
                cerr<<endl;
              }
            }
          }
        }
      }
    }
    cout<<a<<' '<<p<<' '<<q<<' '<<vec.size()<<' '<<L.size()<<' '<<right[q].size()<<' '
        <<nr<<' '<<pass0<<' '<<grid<<' '<<s.nodes<<' '<<s.near<<' '<<s.open<<endl;
  }
};
int main(int argc,char **argv){
  init40();
  target=101;
  for (int i=0;i<81;i++)for(int j=0;j<81;j++) {
    for(int t=1;t<81;t*=3)sc[i][j]+=i/t%3*(j/t%3);
    sc[i][j]%=3;
  }
  Axes s;
  s.read();
  int n;
  if(!(cin>>n)||n<0)return 1;
  while(n--){
    int p,q,r,part,parts;
    if(!(cin>>p>>q>>r>>part>>parts)||p<0||p>q||2*q>40-s.x.n||r<=0||part<0||part>=parts)return 2;
    vector<Axes::K> vec(r);
    for(auto &k:vec){
      int t=0;
      for(int &a:k){if(!(cin>>a)||a<0||a>20)return 3;t+=a;}
      if(t!=21+s.x.n)return 4;
    }
    s.run(p,q,vec,part,parts);
  }
  string z;
  return (cin>>z)?5:0;
}
