/* Claude: izbrisi 6 tock iz 112-kape; ena tocka fiksna (Aut(M) deluje tranzitivno na tockah, preverjeno posebej). Brez kode paketa. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
static int sp[364],cell[364][112]; static uint8_t add[112][384] __attribute__((aligned(64))); static uint64_t kod[128][5];
#define HS (1<<22)
static uint64_t (*T)[5]; static char*U; static long uniq=0,tot=0; static int lab[128][4];
int main(){ FILE*f=fopen("hill_cells.txt","r"); for(int u=0;u<364;u++){if(fscanf(f,"%d",&sp[u])!=1)return 1;for(int i=0;i<112;i++)if(fscanf(f,"%d",&cell[u][i])!=1)return 1;}
 static uint8_t base[384]; for(int u=0;u<364;u++){base[u]=64*sp[u];for(int i=0;i<112;i++)add[i][u]=cell[u][i]==0?7:cell[u][i]==1?1:0;}
 int nk=0;for(int s=0;s<2;s++)for(int i=0;i<7;i++)for(int j=0;j<7-i;j++){int k=6-i-j,lo=j<k?j:k,hi=j<k?k:j,c0=s?22:40,cs=s?45:36,q;int L[4]={s,c0-i,cs-lo,cs-hi};
  for(q=0;q<nk;q++)if(!memcmp(lab[q],L,16))break; if(q==nk)memcpy(lab[nk++],L,16); kod[64*s+7*i+j][q/7]=1ULL<<(9*(q%7));}
 T=calloc(HS,40);U=calloc(HS,1); uint8_t w[6][384] __attribute__((aligned(64))); for(int u=0;u<384;u++)w[0][u]=base[u]+add[0][u];
#define S(n,v) for(int u=0;u<384;u++)w[n][u]=w[n-1][u]+add[v][u];
 for(int b=1;b<112;b++){S(1,b) for(int c=b+1;c<112;c++){S(2,c) for(int d=c+1;d<112;d++){S(3,d) for(int e=d+1;e<112;e++){S(4,e) for(int g=e+1;g<112;g++){
  int cnt[128]={0}; for(int u=0;u<364;u++)cnt[(uint8_t)(w[4][u]+add[g][u])]++;
  uint64_t h[5]={0}; for(int k=0;k<128;k++)if(cnt[k])for(int i=0;i<5;i++)h[i]+=kod[k][i]*cnt[k];
  uint64_t z=1469598103934665603ULL;for(int i=0;i<5;i++){z^=h[i];z*=1099511628211ULL;z^=z>>29;} size_t p=z&(HS-1);
  while(U[p]&&memcmp(T[p],h,40))p=(p+1)&(HS-1); if(!U[p]){U[p]=1;memcpy(T[p],h,40);uniq++;} tot++;}}}}}
 fprintf(stderr,"mnozic s fiksno tocko %ld, histogramov %ld, oznak %d\n",tot,uniq,nk);
 for(size_t p=0;p<HS;p++)if(U[p]){for(int q=0;q<nk;q++){int c=T[p][q/7]>>(9*(q%7))&511;if(c)printf("%d,%d,%d,%d:%d ",lab[q][0],lab[q][1],lab[q][2],lab[q][3],c);}puts("");}}
