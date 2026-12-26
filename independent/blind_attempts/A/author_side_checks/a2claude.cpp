// Claude, lasten program za A2: ali obstaja a-mnozica A zunaj M s pokritjem <= L?
// Drugace od okna: odlocitveno pokritje s proracunom, vrstni red tipov parov z izlocanjem ze obdelanih,
// orbite tretje tocke pod stabilizatorjem neurejenega para. Rabi M112.txt, group.bin.
#include <bits/stdc++.h>
#include <atomic>
#include <thread>
#include <mutex>
using namespace std; typedef unsigned __int128 u; typedef unsigned long long ull;
static inline int pc(u x){return __builtin_popcountll((ull)x)+__builtin_popcountll((ull)(x>>64));}
static inline int lo(u x){return (ull)x?__builtin_ctzll((ull)x):64+__builtin_ctzll((ull)(x>>64));}
const u ONE=1; int NO; vector<int> out; int mi[729],oi[729]; int ea[616][10],eb[616][10]; short th[616][616]; int typ[616][616],ntyp; u inc[616];
int tri(int a,int b){int r=0,p=1;for(int i=0;i<6;i++){int d=(6-a%3-b%3)%3;r+=d*p;p*=3;a/=3;b/=3;}return r;} // -a-b
struct Gr{u a[112];u al;};
// ali je pokritje <=k ; ob uspehu vrne sol
bool vc(Gr g,int k,u&sol){
  for(;;){ u nz=0;int md=0,mv=-1,sum=0;u w=g.al;int one=-1;int cnt[16]={0};
    while(w){int v=lo(w);w&=w-1;int d=pc(g.a[v]);if(!d)continue;nz|=ONE<<v;sum+=d;cnt[min(d,15)]++;if(d>md){md=d;mv=v;}if(d==1&&one<0)one=v;}
    g.al=nz; if(!nz)return true; if(k<=0)return false; int E=sum/2,c=k; // k najvisjih stopenj mora pokriti E
    if(md<15){int s=0;for(int d=15;d>0&&c>0;d--){int t=min(c,cnt[d]);s+=t*d;c-=t;}if(s<E)return false;} else if((long)md*k<E)return false;
    int f=-1; if(one>=0)f=lo(g.a[one]); else if(md>k)f=mv;
    if(f>=0){u nb=g.a[f];while(nb){int x=lo(nb);nb&=nb-1;g.a[x]&=~(ONE<<f);}g.a[f]=0;sol|=ONE<<f;k--;continue;}
    // prirejanje
    u us=0;int m=0;w=nz;while(w){int v=lo(w);w&=w-1;if(us>>v&1)continue;u nb=g.a[v]&~us;if(nb){us|=(ONE<<v)|(ONE<<lo(nb));m++;}} if(m>k)return false;
    u n=g.a[mv]; {Gr h=g;u t=n;while(t){int x=lo(t);t&=t-1;h.a[x]&=~(ONE<<mv);}h.a[mv]=0;u s=sol|(ONE<<mv);if(vc(h,k-1,s)){sol=s;return true;}}
    if(md>k)return false; u t=n;while(t){int x=lo(t);t&=t-1;u q=g.a[x];while(q){int y=lo(q);q&=q-1;g.a[y]&=~(ONE<<x);}g.a[x]=0;}sol|=n;k-=md;
  }}
struct Nd{u ad[112];u F;int c[20];int n;u sol;};
int L,AT;
bool ext(const Nd&b,int j,Nd&r){ // r=b+j, dopustno?
  u F=b.F;for(int i=0;i<b.n;i++){int t=th[b.c[i]][j];if(t>=0)F|=ONE<<t;else if(t>-1000)for(int k=0;k<b.n;k++)if(b.c[k]==-1-t)return false;}
  memcpy(&r,&b,sizeof r);r.F=F;r.c[r.n++]=j;for(int e=0;e<10;e++){int x=ea[j][e],y=eb[j][e];r.ad[x]|=ONE<<y;r.ad[y]|=ONE<<x;}
  u s=b.sol|F;int q=pc(s);if(q<=L){for(int e=0;e<10;e++)if(!((s>>ea[j][e])&1)&&!((s>>eb[j][e])&1)){s|=ONE<<ea[j][e];q++;}if(q<=L){r.sol=s;return true;}}
  int k=L-pc(F);if(k<0)return false;Gr g;g.al=~F&((ONE<<112)-1);for(int v=0;v<112;v++)g.a[v]=(F>>v&1)?0:(r.ad[v]&~F);
  s=F;if(!vc(g,k,s))return false;r.sol=s;return true;}
struct Job{int i,j,k,t;vector<int>cand;}; vector<Job>jobs; atomic<size_t>nx{0}; mutex mu; atomic<long long>found{0},nodes{0}; vector<vector<int>> sets_; bool keep;
void dfs(const Nd&b,const vector<int>&cd){nodes++;int need=AT-b.n;if(need==0){found++;lock_guard<mutex>l(mu);if(sets_.size()<200000)sets_.push_back(vector<int>(b.c,b.c+b.n));return;}
  if((int)cd.size()<need)return; vector<Nd> ch;vector<int> ok;ch.reserve(cd.size());Nd r;
  for(int j:cd)if(ext(b,j,r)){ch.push_back(r);ok.push_back(j);}
  for(size_t a=0;a+need<=ok.size();a++)dfs(ch[a],vector<int>(ok.begin()+a+1,ok.end()));}
int main(int ac,char**av){AT=atoi(av[1]);L=atoi(av[2]);int nt=ac>3?atoi(av[3]):2;
  memset(mi,-1,sizeof mi);memset(oi,-1,sizeof oi);ifstream f("M112.txt");string s;int nm=0;while(f>>s){int r=0;for(char c:s)r=r*3+c-'0';mi[r]=nm++;}
  for(int x=1;x<729;x++)if(mi[x]<0){oi[x]=out.size();out.push_back(x);}NO=out.size();
  for(int i=0;i<NO;i++){int c=0;for(int a=0;a<729;a++)if(mi[a]>=0){int b=tri(a,out[i]);if(mi[b]>=0&&a<b){ea[i][c]=mi[a];eb[i][c++]=mi[b];}}if(c!=10)return puts("napaka"),1;}
  for(int i=0;i<NO;i++)for(int j=0;j<NO;j++){int t=tri(out[i],out[j]);th[i][j]=t==0?-1000:mi[t]>=0?mi[t]:-1-oi[t];}
  Nd z;memset(&z,0,sizeof z);
  if(nt==0){ // brez simetrije
    vector<int>all(NO);iota(all.begin(),all.end(),0);long long c=0;if(AT==3){vector<thread>T;atomic<int>q{0};atomic<long long>C{0};for(int t=0;t<2;t++)T.emplace_back([&]{int i;while((i=q++)<NO){Nd a,b,d;if(!ext(z,i,a))continue;for(int j=i+1;j<NO;j++)if(ext(a,j,b))for(int k=j+1;k<NO;k++)if(ext(b,k,d))C++;}});for(auto&t:T)t.join();c=C;}printf("polno a=%d L=%d: %lld\n",AT,L,c);return 0;}
  vector<vector<short>>G;{FILE*h=fopen("group.bin","rb");vector<uint16_t>g(729);while(fread(g.data(),2,729,h)==729){vector<short>p(NO);for(int i=0;i<NO;i++){p[i]=oi[g[out[i]]];if(p[i]<0)return puts("G!"),1;}G.push_back(p);}}
  memset(typ,-1,sizeof typ);vector<array<int,3>>rep; // i,j,velikost
  for(int i=0;i<NO;i++)for(int j=i+1;j<NO;j++)if(typ[i][j]<0){int c=0;for(auto&g:G){int x=g[i],y=g[j];if(typ[x][y]<0){typ[x][y]=typ[y][x]=ntyp;c++;}}rep.push_back({i,j,c});ntyp++;}
  vector<array<int,4>>ord;int keepL=L;for(int t=0;t<ntyp;t++){int tau=99;for(L=10;L<=20;L++){Nd a,b;if(ext(z,rep[t][0],a)&&ext(a,rep[t][1],b)){tau=L;break;}}ord.push_back({tau,rep[t][2],t,0});}L=keepL;sort(ord.begin(),ord.end());vector<int>rk(ntyp);for(int q=0;q<ntyp;q++)rk[ord[q][2]]=q;
  printf("|G|=%zu tipov neurejenih parov %d\n",G.size(),ntyp);
  for(int q=0;q<ntyp;q++){int t=ord[q][2],i=rep[t][0],j=rep[t][1];vector<const vector<short>*>S;for(auto&g:G)if((g[i]==i&&g[j]==j)||(g[i]==j&&g[j]==i))S.push_back(&g);
    vector<int>al;for(int k=0;k<NO;k++)if(k!=i&&k!=j&&rk[typ[i][k]]>=q&&rk[typ[j][k]]>=q)al.push_back(k);
    vector<int>o(NO,-1);vector<vector<int>>orb;for(int k:al)if(o[k]<0){vector<int>v;for(auto g:S){int x=(*g)[k];if(o[x]<0){o[x]=orb.size();v.push_back(x);}}orb.push_back(v);}
    for(size_t a=0;a<orb.size();a++){int k=orb[a][0];vector<int>c;for(int x:al)if(x!=k&&o[x]>=(int)a&&rk[typ[k][x]]>=q)c.push_back(x);jobs.push_back({i,j,k,q,c});}}
  vector<atomic<long long>>tn(ntyp);vector<atomic<int>>left(ntyp);for(auto&x:left)x=0;for(auto&J:jobs)left[J.t]++;auto t0=chrono::steady_clock::now();
  vector<thread>T;for(int t=0;t<nt;t++)T.emplace_back([&]{size_t q;while((q=nx++)<jobs.size()){Job&J=jobs[q];Nd a,b,d;
     // kandidati morajo biti tudi medsebojno dovoljenega tipa: preverjeno ob vejanju
     if(ext(z,J.i,a)&&ext(a,J.j,b)&&(AT==2||ext(b,J.k,d))){
       function<void(const Nd&,const vector<int>&)>rec=[&](const Nd&B,const vector<int>&cd){nodes++;int need=AT-B.n;if(!need){found++;lock_guard<mutex>l(mu);if(sets_.size()<500000)sets_.push_back(vector<int>(B.c,B.c+B.n));return;}
         if((int)cd.size()<need)return;vector<Nd>ch;vector<int>ok;Nd r;int rem=cd.size();for(int x:cd){if(ext(B,x,r)){ch.push_back(r);ok.push_back(x);}else if(--rem<need)return;}
         for(size_t y=0;y+need<=ok.size();y++){vector<int>n2;for(size_t w=y+1;w<ok.size();w++)if(rk[typ[ok[y]][ok[w]]]>=J.t)n2.push_back(ok[w]);rec(ch[y],n2);}};
       rec(d,J.cand);}
     if(--left[J.t]==0){printf("tip %d (tau %d, velikost %d) koncan, %.0f s, vozlisc %lld, najdenih %lld\n",J.t,ord[J.t][0],ord[J.t][1],chrono::duration<double>(chrono::steady_clock::now()-t0).count(),(long long)nodes,(long long)found);fflush(stdout);}}});
  for(auto&t:T)t.join();
  printf("KONEC a=%d L=%d: najdenih predstavnikov %lld, vozlisc %lld, %.1f s\n",AT,L,(long long)found,(long long)nodes,chrono::duration<double>(chrono::steady_clock::now()-t0).count());
  if(found&&AT<=8&&found<20000){set<vector<int>>cl;for(auto v:sets_){sort(v.begin(),v.end());if(cl.count(v))continue;for(auto&g:G){vector<int>w;for(int x:v)w.push_back(g[x]);sort(w.begin(),w.end());cl.insert(w);}}
    ifstream ff("fix.txt");int i,j;vector<pair<int,int>>P;while(ff>>i>>j)P.push_back({i,j});long long c=0;for(auto&v:cl)for(auto&p:P)c+=binary_search(v.begin(),v.end(),p.first)&&binary_search(v.begin(),v.end(),p.second);printf("vseh mnozic %zu; stetje na 28 parih okna: %lld\n",cl.size(),c);}
}
