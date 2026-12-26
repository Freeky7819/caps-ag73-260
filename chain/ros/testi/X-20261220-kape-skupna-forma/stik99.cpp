// Stik dveh smeri (41,40,18) v oddaljeni 99-kapi.
#include "stik99_izvoz.cpp"
using K99=Axes::K;
vector<K99> labels99[21][21][21];
void prepare99(){
  for(int a=15;a<=20;++a)
    for(int y=1;y<=20;++y)for(int u=1;u<=20;++u){
      int z=41-a-y,v=41-a-u;
      if(z<1||z>20||v<1||v>20)continue;
      auto &bank=labels99[a][y][u];
      for(int flip=0;flip<4;++flip){
        int l=(flip&1)?18:40, m=(flip&2)?18:40;
        for(int e=0;e<=20;++e){
          int f=l-u-e,h=m-y-e,i=17+a-e-f-h;
          if(min({f,h,i})<0||max({f,h,i})>20)continue;
          int large=0;
          for(int q:{a+e+i,y+f+v,z+u+h,a+f+h,y+u+i,z+e+v}){
            if(q>45)large+=2;
            if(q>=42)++large;
          }
          if(large>1)continue;
          bank.push_back({e,f,h,i});
        }
      }
    }
}
struct Check99:Axes::Exact{
  long long tried=0;
  bool test(const Axis &x, const Axis &y, const Axis &z, const Axis &u,
            const Axis &v, int d) {
    auto &bank=labels99[x.n][y.n][u.n];
    if(bank.empty())return false;
    need=17+x.n;
    Cells pool={freecell(z,v),freecell(y,v),freecell(z,u),freecell(y,u)};
    int cap[4];
    for(int i=0;i<4;i++)cap[i]=pool[i].size();
    bool first=true;
    int cut=0;
    for(const auto &q:bank){
      if(q[0]>cap[0]||q[1]>cap[1]||q[2]>cap[2]||q[3]>cap[3])continue;
      if(first){
        first=false;
        ++passed;
        edge(0,1,u,45);edge(2,3,v,45);edge(0,2,y,45);
        edge(1,3,z,45);edge(0,3,x,45);edge(1,2,x,45);
        if(!cache.empty()){
          Space T{};
          fill(T[0],x);fill(T[1],y);fill(T[2],z);
          fill(T[3],u);fill(T[6],v);
          for(auto it=cache.rbegin();it!=cache.rend();++it){
            if((T[3]-(*it)[3]).size()+(T[6]-(*it)[6]).size()>1)continue;
            if((T[0]-(*it)[0]).size()+(T[1]-(*it)[1]).size()+(T[2]-(*it)[2]).size()>1)continue;
            outside_of(T,*it);
            cut=max(0,missing);break;
          }
        }
      }
      ++tried;
      if(!fit(pool,q,cut))continue;
      if(!witness(x,y,z,u,v))return true;
      ++near;
      cut=max(0,missing);
      if(fit(pool,q,cut))return true;
    }
    return false;
  }
};
int main(int argc,char **argv){
  if(argc!=2||string(argv[1])!="99")return 1;
  target=99;
  prepare99();
  ios::sync_with_stdio(false);
  cin.tie(nullptr);
  for (int i = 0; i < 81; i++) {
    all.add(i);
    for (int j = 0; j < 81; j++) {
      int s = 0;
      for (int t = 1; t < 81; t *= 3)
        s += t * ((6 - i / t % 3 - j / t % 3) % 3);
      third[i][j] = s;
      for (int t = 1; t < 81; t *= 3)
        sc[i][j] += i / t % 3 * (j / t % 3);
      sc[i][j] %= 3;
    }
  }
  int idx, d, l, r;
  while (cin >> idx >> d >> l >> r) {
    if (l < 1 || r < 1)
      abort();
    if (target == 103) {
      if (d != 0 && d != 2 && d != 4242 && d != 4241 && d != 4141)
        abort();
    } else if (d / 100 < 41 || d / 100 > 45 || d % 100 < 41 || d % 100 > 45)
      abort();
    Axis x;
    x.read();
    vector<Pair> L(l), R(r);
    for (auto &q : L) {
      q.a.read();
      q.b.read();
      if (q.a.n + q.b.n + x.n != (d <= 2 ? 45 - d : d / 100))
        abort();
    }
    for (auto &q : R) {
      q.a.read();
      q.b.read();
      if (q.a.n + q.b.n + x.n != (d <= 2 ? 41 : d % 100))
        abort();
    }
    Check99 work;
    if(x.n<15||x.n>20||d!=4141)return 3;
    for (int i = 0; i < l; i++)
      for (int j = 0; j < r; j++)
        if (work.test(x, L[i].a, L[i].b, R[j].a, R[j].b, d)) {
          work.open++;
          if (work.open <= 2) {
            cerr << "OSTANE " << idx << " " << d << " " << i << " " << j;
            for (M z : work.found)
              cerr << " " << z.a << " " << z.b;
            cerr << endl;
          }
          if (work.open >= 5)
            return 4;
        }
    cout << idx << " " << d << " " << l << " " << r << " " << (long long)l * r
         << " " << work.passed << " " << work.nodes << " " << work.tried << " " << work.near << " "
         << work.open << endl;
  }
  return 0;
}
