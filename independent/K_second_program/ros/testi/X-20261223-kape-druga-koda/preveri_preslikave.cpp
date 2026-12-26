// Ločena kontrola izčrpne poti. Brez predhodnega pohlepnega dopolnjevanja.
#include "razdalja.hpp"
int main() {
    init_field();
    check_hill();
    // Po vseh stopnjah primerjamo tabelo razširitve s koordinatnim računom.
    Embedding span;
    span.a[0]=0;
    span.b[0]=42;
    span.pos[0]=span.rev[42]=0;
    for (int n=1;n<729;n*=3) {
        span.append(n,n,span.a,span.pos);
        span.append(n,add3(42,neg(n)),span.b,span.rev);
        for (int i=0;i<3*n;i++) {
            require(span.b[i]==add3(42,neg(span.a[i])),"Slika ovojnice");
            require(span.pos[span.a[i]]==i && span.rev[span.b[i]]==i,"Inverz");
        }
    }
    for (int n=243;n;n/=3) {
        span.undo(n,span.a,span.pos);
        span.undo(n,span.b,span.rev);
        for (int x=0;x<729;x++) {
            require((span.pos[x]>=0)==(x<n),"Povrnitev izvora");
            require((span.rev[x]>=0)==(add3(42,neg(x))<n),"Povrnitev cilja");
        }
    }
    cout<<"Šest razširitev in povrnitev ovojnice OK"<<endl;
    // Dejanska 112-kapa iz pozitivne kontrole, s premaknjenim središčem.
    Points v;
    for (int x:H) v.push_back(add3(42,neg(x)));
    Embedding search;
    require(search.start(42,0,v,112),"Izčrpna pot mora najti H");
    cout<<"Izčrpna pot s središčem | 112/112 | vozlišča "<<search.nodes<<endl;
    Embedding affine;
    int x=v.front();
    v.erase(v.begin());
    require(affine.start(x,H.front(),v,111),"Afina pot mora najti H");
    cout<<"Izčrpna pot s prvim zadetkom | 112/112 | vozlišča "<<affine.nodes<<endl;
}
