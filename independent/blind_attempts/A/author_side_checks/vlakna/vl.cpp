// Claude: neodvisna tabela f(D) za D = 41-kapa brez k tock (neposredno stetje sekant), + invariante za primerjavo s kapami okna A.
#include <bits/stdc++.h>
using namespace std; int T[243][243];
int main(int c,char**v){for(int a=0;a<243;a++)for(int b=0;b<243;b++){int r=0,p=1,x=a,y=b;for(int i=0;i<5;i++,p*=3,x/=3,y/=3)r+=(6-x%3-y%3)%3*p;T[a][b]=r;}
 ifstream f(v[1]);string l;map<int,map<int,long>>H;while(getline(f,l)){stringstream s(l);vector<int>X;int x;while(s>>x)X.push_back(x);assert(X.size()==41);
  int sec[243]={};bool in[243]={};for(int a:X)in[a]=1;for(int i=0;i<41;i++)for(int j=0;j<i;j++){int t=T[X[i]][X[j]];assert(!in[t]);sec[t]++;}
  auto del=[&](int i,int s){for(int j=0;j<41;j++)if(in[X[j]]&&j!=i)sec[T[X[i]][X[j]]]+=s;};
  auto cnt=[&]{int n=0;for(int z=0;z<243;z++)n+=!in[z]&&!sec[z];return n;};
  function<void(int,int,int)>go=[&](int from,int k,int K){if(!k){H[K][cnt()]++;return;}for(int i=from;i<41;i++){in[X[i]]=0;del(i,-1);go(i+1,k-1,K);del(i,1);in[X[i]]=1;}};
  for(int K=1;K<=3;K++)go(0,K,K);}
 for(auto&[k,m]:H){printf("%d max %d :",k,m.rbegin()->first);for(auto&[a,b]:m)printf(" (%d,%ld)",a,b);puts("");}}
