// Isto iskanje kot v jedru K (vogali.hpp), razdeljeno na podveje na globini D.
// Uporaba: razdeljen D zapis < vhod_jedra ; samo d=null. Ponovni zagon nadaljuje.
#include "vogali_r.hpp"
int main(int c,char**v) try {
 init_field();check_hill();require(c==3,"D zapis");int D=atoi(v[1]);
 Bits guide=mask({0,1,3,4,9,10,14,17,23,27,28,30,31,38,47,48,49,53,65,77});
 int d;read(cin,d);Fixed f;Four k;for(auto&a:f)a=read_set(cin);for(int&x:k)read(cin,x);
 require(d>=112,"samo d=null");require(cap(collect(f,{})),"fiksne celice niso kapa");
 U64 pod=1469598103934665603ULL;auto mes=[&](U64 x){pod=(pod^x)*1099511628211ULL;};
 for(auto a:f){mes(U64(a));mes(U64(a>>64));}for(int x:k)mes(x);mes(D);
 Counters cnt;Distance di;Solver S(f,d,di,cnt);S.preferred=guide;Cells dom=initial(f);
 for(int i=0;i<4;i++){if(k[i]>20||pop(dom[i])<k[i]){puts("ne");return 0;}if(!k[i])dom[i]=0;}
 State s{dom,{},k};
 if(S.razrez(s,D)){puts("obstaja (nad mejo)");return 0;}
 size_t N=S.meja.size(),B=N/20000+1,M=(N+B-1)/B;mes(N);
 vector<char> done(M);U64 vs=cnt.nodes;size_t kon=0;
 {ifstream z(v[2]);string l;while(getline(z,l)){istringstream q(l);U64 p,i,n;string e;if(q>>p>>i>>n>>e&&e=="."){require(p==pod&&i<M&&!done[i],"tuj ali podvojen zapis");done[i]=1;vs+=n;kon++;}}}
 fprintf(stderr,"podvej %zu | blokov %zu | ze koncanih %zu | niti %d\n",N,M,kon,omp_get_max_threads());
 FILE*w=fopen(v[2],"a");require(w,"zapis");fputc('\n',w);
 vector<size_t> r;for(size_t i=0;i<M;i++)if(!done[i])r.push_back((i));
 // premesano, da je napoved casa postena
 U64 g=260;for(size_t i=r.size();i>1;i--){g=g*6364136223846793005ULL+1442695040888963407ULL;swap(r[i-1],r[(g>>33)%i]);}
 bool naj=false;Cells pr{};double t0=omp_get_wtime(),zad=t0;size_t zdaj=0;
 #pragma omp parallel for schedule(dynamic,1)
 for(size_t q=0;q<r.size();q++){
  bool st;
  #pragma omp atomic read
  st=naj;
  if(st)continue;
  size_t b=r[q];Counters c2;Distance d2;Solver Z(f,d,d2,c2);Z.preferred=guide;bool z=false;
  for(size_t j=b*B;j<min(N,(b+1)*B)&&!z;j++){State a=S.meja[j];z=Z.visit(a);}
  #pragma omp critical
  {if(z){if(!naj){pr=Z.answer;
     #pragma omp atomic write
     naj=true;
   }}
   else{fprintf(w,"%llu %zu %llu .\n",(unsigned long long)pod,b,(unsigned long long)c2.nodes);fflush(w);vs+=c2.nodes;kon++;zdaj++;}
   double t=omp_get_wtime();if(t-zad>60){zad=t;fprintf(stderr,"%.1f %% | %zu/%zu | do konca se priblizno %.1f h\n",100.0*kon/M,kon,M,(t-t0)/max<size_t>(1,zdaj)*(M-kon)/3600);}}
 }
 fclose(w);
 if(naj){Points T=collect(f,pr);require(cap(T),"prica");printf("obstaja");for(int x:T)printf(" %d",x);puts("");}
 else {require(kon==M,"manjkajo bloki");printf("ne | blokov %zu/%zu | vozlisc %llu\n",kon,M,(unsigned long long)vs);}
} catch(const exception&e){fprintf(stderr,"NEODLOCENO | %s\n",e.what());return 2;}
