#pragma once
#include "deli.hpp"

void geometry_check() {
    for (int i=0;i<4;i++) {
        for (int j=0;j<4;j++) if (i!=j) {
            require(third[CORNER[i]][CORNER[j]]==AX[BETWEEN[i][j]],"Povezava vogalov");
        }
        int a=2-(i&1), b=4-(i>>1);
        require(third[AX[a]][AX[b]]==CORNER[i],"Začetna domena");
    }
    for (int p=0;p<81;p++) for (int q=0;q<81;q++) {
        require(ban[p][q]==bit(neg(add3(p,q))),"Dopolnilo para");
        require(third[p][third[p][q]]==q,"Involucija");
    }
    for (int i=0;i<729;i++) for (int j=0;j<729;j++)
        require(add3(add3(i,j),third6[i][j])==0,"Vsota v F3^6");
}
Bits subset(Bits x,int k) {
    require(pop(x)>=k,"Premalo točk v H");
    Bits y=0;
    while (k--) y |= bit(take(x));
    return y;
}
// Koordinati sta dve neodvisni afini funkciji. Za preostale štiri
// vzamemo koordinatne funkcije zunaj obrnljivega minorja.
array<Bits,9> project(int r,int s,int i,int j) {
    int u=-1,v=-1;
    for (int a=1;a<729;a*=3) for (int b=3*a;b<729;b*=3)
        if ((dot(a,r)*dot(b,s)-dot(b,r)*dot(a,s))%3!=0) {u=a;v=b;}
    require(u>0,"Odvisni smeri");
    array<Bits,9> cells{};
    for (int x:H) {
        int w=0,t=1;
        for (int p=1;p<729;p*=3) if (p!=u && p!=v) w+=t*(x/p%3),t*=3;
        cells[(dot(r,x)+i)%3+3*((dot(s,x)+j)%3)] |= bit(w);
    }
    return cells;
}
// Poiščemo dejanski indeks kontrolnega križa v celotnem katalogu.
// Uporabimo en sam skupni g in po en neodvisen strig na vsaki osi.
void locate(const Batch& batch,const Fixed& f,int table) {
    Colored witness(f[0]);
    for (const auto& p:batch.plans) {
        if (find(p.tables.begin(),p.tables.end(),table)==p.tables.end()) continue;
        const Family& c=batch.families[p.family];
        Frame frame(c.x);
        const auto& a=c.profiles.at(p.flip?p.u:p.y).reps;
        const auto& b=c.profiles.at(p.flip?p.y:p.u).expanded;
        U64 at=0;
        bool found=frame.maps(witness,[&](const Map4& g) {
            Axis y=shear(image(Axis{f[1],f[2]},g));
            Axis u=shear(image(Axis{f[3],f[4]},g));
            if (p.flip) swap(y,u);
            auto it=find_if(a.begin(),a.end(),[&](const Rep& rep){return rep.a==y;});
            if (it==a.end()) return false;
            auto jt=find_if(b.begin(),b.end(),[&](const Orientation& o){return o.a==u;});
            if (jt==b.end()) return false;
            at=p.begin+U64(it-a.begin())*b.size()+(jt-b.begin());
            return true;
        });
        if (found) {
            auto result=run_range(batch,{0,at,at+1});
            require(result.cnt.leaves>0,"Katalog ni dosegel pozitivnega lista");
            for (const auto& [id,t]:result.witnesses) {
                cout<<"K "<<id;
                for (int x:t) cout<<' '<<x;
                cout<<'\n'<<flush;
            }
            require(result.witnesses.empty(),"Nujna neodvisna preverba K");
            cout<<"Kontrolni križ m="<<table<<" | par "<<at<<" | d=83 izločen\n";
            return;
        }
    }
    throw runtime_error("Kontrolni križ manjka v katalogu");
}
void positive(const Tables& tables,const Batch* batch) {
    geometry_check();
    cout<<"H "<<H.size()<<" | pari, simetrija, baza, premice OK\n";
    set<int> done;
    // Obravnavaj vse predznake in premike, dokler ne najdemo štirih tabel.
    vector<array<Byte,112>> dots(729);
    for (int r=1;r<729;r++) for (int k=0;k<112;k++) dots[r][k]=dot(r,H[k]);
    for (int r=1;r<729;r++) for (int s=1;s<729;s++) if (s!=r && s!=neg(r)) {
        int sizes[3][3]={};
        for (int k=0;k<112;k++) sizes[dots[r][k]][dots[s][k]]++;
        for (int i=0;i<3;i++) for (int j=0;j<3;j++) {
            if (sizes[i][j]<15) continue;
            for (int l=0;l<int(tables.size());l++) {
                const auto& m=tables[l];
                if (m[0]>sizes[i][j] || done.count(l)) continue;
                bool fits=true;
                for (int b=0;b<9;b++) if (m[b]>sizes[(i+b/3)%3][(j+b%3)%3]) fits=false;
                if (!fits) continue;
                auto h=project(r,s,(3-i)%3,(3-j)%3);
                Fixed f;
                for (int b=0;b<5;b++) {
                    int z=AX[b];
                    f[b]=subset(h[z],m[3*(z%3)+z/3]);
                }
                for (int b:{1,3}) {
                    Axis original{f[b],f[b+1]};
                    for (int v=0;v<81;v++) {
                        Axis moved{shift(original.y,v),shift(original.z,neg(v))};
                        require(shear(original)==shear(moved),"Invarianca striga");
                    }
                }
                Four k=quotas(m);
                Cells domains=initial(f);
                Counters cnt;
                Distance d;
                Solver solver(f,NO_DISTANCE,d,cnt);
                require(solver.solve(domains,k),"Manjkajoča pozitivna priča");
                bool inside=true;
                for (int b=0;b<4;b++) if (solver.answer[b]&~h[CORNER[b]]) inside=false;
                if (!inside) continue;
                auto t=collect(f,solver.answer);
                require(t.size()==101 && cap(t),"Pozitivna priča ni 101-kapa");
                require(d.over(t,83),"Filter oddaljenosti je sprejel podkapo H");
                require(d.known && (d.cached==hill || count(d.cached.begin(),d.cached.end(),true)==112),
                        "Manjka priča bližine");
                require(!d.over(t,101),"Meja pri enakosti");
                cout<<"m="<<l<<" r="<<r<<" s="<<s<<" odmika="<<(3-i)%3<<','<<(3-j)%3
                    <<" vozlišča="<<cnt.nodes<<" | d=null obstaja, priča pri d=83 izločena\n";
                cout<<"T";
                for (int p:t) cout<<' '<<p;
                cout<<'\n'<<flush;
                if (batch) locate(*batch,f,l);
                done.insert(l);
                if (done.size()>=4) return;
            }
        }
    }
    require(done.size()>=2,"Premalo pozitivnih kontrol");
}
