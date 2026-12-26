#pragma once
#include "polje.hpp"

// Barva je število sekant zunaj X. Na X kodira multiset števil
// sekant v dopolnilih parov s to točko. Trk kod le oslabi filter.
struct Colored {
    Bits x;
    array<U64,81> c{};
    U64 key=0;
    explicit Colored(Bits xx):x(xx) {
        for (Bits i=x;i;) {
            int p=take(i);
            for (Bits j=i;j;) c[third[p][take(j)]]++;
        }
        for (Bits i=x;i;) {
            int p=take(i);
            U64 h=1ULL<<62;
            for (Bits j=x^bit(p);j;) h+=1ULL << (5*c[third[p][take(j)]]);
            c[p]=h;
            key+=h*(h ^ (h>>23))*0x9e3779b97f4a7c15ULL;
        }
    }
};

// Fiksna afina baza predstavnika. Na ravni d hkrati dopolnimo
// obe ovojnici z vzporednima kopijama stare ovojnice.
struct Frame {
    Colored src;
    Map4 order{};
    explicit Frame(Bits x):src(x) {
        Bits left=x;
        int n=0;
        for (int d=0;d<5;d++) {
            int best=-1, k=82;
            for (Bits a=left;a;) {
                int p=take(a), t=0;
                for (Bits b=x;b;) t+=src.c[p]==src.c[take(b)];
                if (t<k) k=t,best=p;
            }
            require(best>=0,"Afina razsežnost preseka");
            if (!n) order[n++]=best;
            else {
                int delta=minus4[best][order[0]];
                for (int i=0;i<n;i++) {
                    order[n+i]=plus4[order[i]][delta];
                    order[2*n+i]=minus4[order[i]][delta];
                }
                n*=3;
            }
            for (int i=0;i<n;i++) left &= ~bit(order[i]);
        }
    }
    template<class Callback>
    bool maps(const Colored& t,Callback save) const {
        if (t.key!=src.key || pop(t.x)!=pop(src.x)) return false;
        Map4 path;
        auto extend=[&](auto& rec,int n,Bits left)->bool {
            if (n==81) {
                Map4 inverse;
                for (int i=0;i<81;i++) inverse[path[i]]=order[i];
                return save(inverse);
            }
            for (Bits z=left;z;) {
                int p=take(z);
                if (t.c[p]!=src.c[order[n]]) continue;
                if (!n) {
                    path[0]=p;
                    if (rec(rec,1,left^bit(p))) return true;
                    continue;
                }
                int delta=minus4[p][path[0]];
                int i=0;
                for (;i<n;i++) {
                    int q=path[n+i]=plus4[path[i]][delta];
                    int r=path[2*n+i]=minus4[path[i]][delta];
                    if (t.c[q]!=src.c[order[n+i]] || t.c[r]!=src.c[order[2*n+i]]) break;
                }
                if (i<n) continue;
                Bits rest=left;
                for (i=n;i<3*n;i++) rest &= ~bit(path[i]);
                if (rec(rec,3*n,rest)) return true;
            }
            return false;
        };
        return extend(extend,0,t.x);
    }
};
struct Raw {
    Bits x;
    Axis a;
};

using Counts = array<array<int,41>,41>;
vector<Raw> occurrences(const vector<Points>& models,const Tables& tables) {
    Counts wanted{}, direct{}, found{};
    for (auto m:tables) wanted[m[0]][m[1]]=wanted[m[0]][m[3]]=1;
    vector<Raw> occurrences;
    // Druga pot šteje neposredno po 242 funkcijah in treh odmikih.
    for (int l=1;l<243;l++) {
        int p=1;
        while (l/p%3==0) p*=3;
        Byte level[243], w[243];
        for (int x=0;x<243;x++) {
            level[x]=dot(x,l);
            w[x]=x%p+(x/(3*p))*p;
        }
        for (const auto& model:models) {
            int h[3]={};
            for (int x:model) h[level[x]]++;
            for (int b=0;b<3;b++)
                if (wanted[h[b]][h[(b+1)%3]]) direct[h[b]][h[(b+1)%3]]++;
            if (l/p%3!=1 || max({h[0],h[1],h[2]})<15) continue;
            Bits parts[3]={};
            for (int x:model) parts[level[x]] |= bit(w[x]);
            for (int b=0;b<3;b++) for (int sign:{1,2}) {
                int y=(b+sign)%3,z=(b+2*sign)%3;
                if (wanted[h[b]][h[y]]) {
                    occurrences.push_back({parts[b],{parts[y],parts[z]}});
                    found[h[b]][h[y]]++;
                }
            }
        }
    }
    require(direct==found,"Razrez 242 × 3 se ne ujema");
    cerr<<"Označene pojavitve "<<occurrences.size()<<" (ujemanje 242 × 3)\n";
    return occurrences;
}
void verify_map(Bits x,const Map4& f) {
    require(image(x,f)==x && image(ALL,f)==ALL,"Slika preseka");
    for (int p=0;p<81;p++) for (int q:{1,3,9,27})
        require(f[plus4[p][q]]==plus4[f[p]][minus4[f[q]][f[0]]],"Afina preslikava");
}
// Drugo štetje avtomorfizmov ne uporablja barv sekant niti Frame::maps.
// Izberemo bazo razlik, nato slike omejimo z večkratnostjo smeri
// razlik med pari X. Na koncu neposredno primerjamo vse točke.
int count_again(Bits x) {
    auto pts=elements(x);
    int diff[81]={};
    for (int p:pts) for (int q:pts) diff[minus4[p][q]]++;
    array<int,5> base{};
    array<int,81> coordinates{};
    auto span=[](int* table,int n,int v) {
        for (int i=0;i<n;i++) {
            table[i+n]=plus4[table[i]][v];
            table[i+2*n]=minus4[table[i]][v];
        }
    };
    base[0]=pts[0];
    int size=1;
    for (int j=1;j<=4;j++) {
        int least=100;
        for (int p:pts) {
            int v=minus4[p][base[0]];
            if (find(coordinates.begin(),coordinates.begin()+size,v)!=coordinates.begin()+size)
                continue;
            int k=0;
            for (int q:pts) k+=diff[v]==diff[minus4[q][base[0]]];
            if (k<least) base[j]=p,least=k;
        }
        require(least<100,"Druga baza");
        span(coordinates.data(),size,minus4[base[j]][base[0]]);
        size*=3;
    }
    int at[81], images[81], b[5]={};
    for (int i=0;i<81;i++) at[coordinates[i]]=i;
    for (int& p:pts) p=at[minus4[p][base[0]]];
    auto all=elements(x);
    auto rec=[&](auto& call,int j,int n)->int {
        if (j==5) {
            for (int i:pts) if (!(x&bit(images[i]))) return 0;
            return 1;
        }
        int count=0;
        for (int p:all) {
            int i=0;
            for (;i<j;i++)
                if (diff[minus4[p][b[i]]]!=diff[minus4[base[j]][base[i]]]) break;
            if (i<j || find(images,images+n,p)!=images+n) continue;
            b[j]=p;
            span(images,n,minus4[p][b[0]]);
            count+=call(call,j+1,3*n);
        }
        return count;
    };
    int total=0;
    for (int p:all) {
        b[0]=images[0]=p;
        total+=rec(rec,1,1);
    }
    return total;
}
void reduce_axes(Class& c,const map<Axis,int>& counts) {
    // Množico že obiskanih slik hranimo le za dejansko prisotne pare.
    set<Axis> visited;
    for (const auto& [a,unused]:counts) {
        if (visited.count(a)) continue;
        int total=0, stab=0;
        set<Axis> orbit;
        for (const Map4& g:c.group) {
            Axis u=shear(image(a,g));
            stab+=u==a;
            if (orbit.insert(u).second) {
                auto k=counts.find(u);
                if (k!=counts.end()) {
                    require(visited.insert(u).second,"Preplet orbit");
                    total+=k->second;
                }
            }
        }
        require(stab>0 && stab*orbit.size()==c.group.size(),"Orbita × stabilizator");
        c.profiles[pop(a.y)].push_back({a,total,stab});
    }
    require(visited.size()==counts.size(),"Izgubljena os");
    for (auto [y,n]:c.raw) {
        int sum=0;
        for (const auto& r:c.profiles.at(y)) sum+=r.count;
        require(n==sum, "Večkratnosti profilov");
    }
}
Catalog classify(const vector<Raw>& raw) {
    Catalog classes;
    vector<Frame> frames;
    vector<map<Axis,int>> counts;
    unordered_map<U64,vector<int>> by_key;
    for (const auto& r:raw) {
        Colored t(r.x);
        int k=-1;
        Map4 f;
        auto& possible=by_key[t.key];
        for (int j:possible)
            if (frames[j].maps(t,[&](const Map4& g){f=g;return true;})) {k=j;break;}
        if (k<0) {
            k=int(classes.size());
            possible.push_back(k);
            frames.emplace_back(r.x);
            classes.emplace_back();
            counts.emplace_back();
            Class& c=classes.back();
            c.x=r.x;
            frames.back().maps(t,[&](const Map4& g){c.group.push_back(g);return false;});
            for (const auto& g:c.group) verify_map(c.x,g);
            require(!c.group.empty() && set<Map4>(c.group.begin(),c.group.end()).size()==c.group.size(),
                    "Podvojena ali prazna skupina");
            f=identity4();
        }
        require(image(r.x,f)==classes[k].x,"Napačna identifikacija");
        Axis a=shear(image(r.a,f));
        classes[k].raw[pop(r.a.y)]++;
        counts[k][a]++;
    }
    cerr<<"Razredi presekov "<<classes.size()<<"\n";
    U64 aut=0;
    for (int i=0;i<int(classes.size());i++) {
        auto& c=classes[i];
        require(count_again(c.x)==int(c.group.size()),"Drugo štetje avtomorfizmov");
        aut+=c.group.size();
        reduce_axes(c,counts[i]);
    }
    cerr<<"Dvojno štetje avtomorfizmov OK | vsota redov "<<aut<<"\n";
    return classes;
}

void prepare(istream& in,ostream& out) {
    Tables tables=read_tables(in);
    int n; read(in,n); require(n==6326,"Število modelov");
    vector<Points> models(n,Points(40));
    for (auto& m:models) {
        for (int& x:m) {read(in,x); require(0<=x && x<243,"Točka modela");}
        require(cap(m),"Model ni kapa");
    }
    Catalog cat=classify(occurrences(models,tables));
    out<<cat.size()<<'\n';
    U64 reps=0, expanded=0;
    Bits jobs=0, weight=0;
    map<int,Bits> subtotals;
    for (const auto& c:cat) {
        write_set(out,c.x);
        out<<' '<<c.group.size()<<' '<<c.profiles.size()<<'\n';
        for (const auto& [v,list]:c.profiles) {
            out<<v<<' '<<c.raw.at(v)<<' '<<list.size()<<'\n';
            reps+=list.size();
            for (auto r:list) {
                out<<r.count<<' '<<r.stab;
                write_set(out,r.a.y);
                write_set(out,r.a.z);
                out<<'\n';
                expanded+=c.group.size()/r.stab;
            }
        }
        for (auto m:tables) if (m[0]==pop(c.x) && c.raw.count(m[1]) && c.raw.count(m[3])) {
            weight+=Bits(c.raw.at(m[1]))*c.raw.at(m[3])*c.group.size();
            U64 a=0,b=0;
            for (auto r:c.profiles.at(m[1])) a+=c.group.size()/r.stab;
            for (auto r:c.profiles.at(m[3])) b+=c.group.size()/r.stab;
            Bits j=min(Bits(a)*c.profiles.at(m[3]).size(),Bits(b)*c.profiles.at(m[1]).size());
            jobs+=j;
            subtotals[m[0]]+=j;
        }
    }
    require(out.good(),"Zapis kataloga");
    cerr<<"Predstavniki osi "<<reps<<", razširjeno "<<expanded<<"\n";
    for (auto [x,nx]:subtotals) cerr<<"|X|="<<x<<" primeri "<<decimal(nx)<<"\n";
    cerr<<"Primeri po tabelah "<<decimal(jobs)<<", pred kvocientom "<<decimal(weight)<<"\n";
}
