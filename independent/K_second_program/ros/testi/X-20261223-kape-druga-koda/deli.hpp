#pragma once
#include "razredi.hpp"
#include "vogali.hpp"
#include <ctime>
#include <iomanip>

// En profil vsebuje predstavnike modulo G in striga. Člen razvite
// orbite ima utež večkratnost × velikost stabilizatorja.
struct Orientation {
    Axis a;
    U64 weight;
};
struct Profile {
    vector<Rep> reps;
    vector<Orientation> expanded;
    U64 raw=0, size=0;
    bool used=false;
};
struct Family {
    Bits x;
    int order;
    map<int,Profile> profiles;
};
struct Plan {
    int family, y, u;
    bool flip;
    Points tables;
    Four least;
    U64 begin,end;
    Bits mass;
};
struct Batch {
    Tables tables;
    vector<Family> families;
    vector<Plan> plans;
    U64 total=0, cases=0;
    Bits mass=0;

    void load(istream& file) {
        int n; read(file,n);
        require(n>0,"Prazen katalog");
        families.resize(n);
        for (auto& c:families) {
            c.x=read_set(file);
            int k;
            read(file,c.order); read(file,k);
            require(c.order>0 && k>0 && cap4(c.x),"Presek v katalogu");
            while (k--) {
                int y,r;
                U64 count;
                read(file,y); read(file,count); read(file,r);
                require(r>0 && y>=0 && y<=40 && !c.profiles.count(y),"Profil osi");
                Profile& p=c.profiles[y];
                p.raw=count;
                U64 sum=0;
                for (int j=0;j<r;j++) {
                    Rep a;
                    read(file,a.count); read(file,a.stab);
                    a.a={read_set(file),read_set(file)};
                    require(a.count>0 && a.stab>0 && c.order%a.stab==0 && pop(a.a.y)==y &&
                         pop(a.a.z)+y+pop(c.x)==40,"Predstavnik osi");
                    sum+=a.count;
                    p.size+=c.order/a.stab;
                    p.reps.push_back(a);
                }
                require(sum==p.raw,"Večkratnosti ob branju");
            }
        }
        string extra;
        require(!(file>>extra),"Presežek kataloga");
        make_plan();
    }
    void make_plan() {
        map<array<int,3>,Points> groups;
        for (int i=0;i<int(tables.size());i++) {
            auto m=tables[i];
            groups[{m[0],m[1],m[3]}].push_back(i);
        }
        for (int j=0;j<int(families.size());j++) {
            auto& c=families[j];
            for (const auto& [key,ids]:groups) {
                auto [x,y,u]=key;
                if (pop(c.x)!=x || !c.profiles.count(y) || !c.profiles.count(u)) continue;
                auto& row=c.profiles.at(y);
                auto& col=c.profiles.at(u);
                U64 normal=row.reps.size()*col.size;
                U64 swapped=col.reps.size()*row.size;
                bool flip=swapped<normal;
                (flip?row:col).used=true;
                U64 len=min(normal,swapped);
                Four least{81,81,81,81};
                for (int id:ids) {
                    Four k=quotas(tables[id]);
                    for (int i=0;i<4;i++) least[i]=min(least[i],k[i]);
                }
                Bits w=Bits(row.raw)*col.raw*c.order*ids.size();
                plans.push_back({j,y,u,flip,ids,least,total,total+len,w});
                total+=len; cases+=len*ids.size(); mass+=w;
            }
        }
    }
    void expand() {
        for (auto& c:families) {
            Frame frame(c.x);
            vector<Map4> g;
            frame.maps(frame.src,[&](const Map4& f){g.push_back(f);return false;});
            require(int(g.size())==c.order,"Spremenjena skupina");
            for (auto& [y,p]:c.profiles) if (p.used) {
                p.expanded.reserve(p.size);
                U64 sum=0;
                vector<Axis> v;
                for (const Rep& rep:p.reps) {
                    v.clear();
                    for (auto& f:g) v.push_back(shear(image(rep.a,f)));
                    sort(v.begin(),v.end());
                    for (size_t z=0;z<v.size();) {
                        size_t e=z+1;
                        while (e<v.size() && v[e]==v[z]) e++;
                        require(int(e-z)==rep.stab,"Neenaka vlakna orbite");
                        U64 w=(e-z)*rep.count;
                        p.expanded.push_back({v[z],w});
                        sum+=w;
                        z=e;
                    }
                }
                require(sum==p.raw*c.order && p.expanded.size()==p.size,"Razvita masa");
            }
        }
    }
    void check_mass() {
        expand();
        Bits sum=0;
        U64 pairs=0;
        for (auto& p:plans) {
            const auto& c=families[p.family];
            const auto& a=c.profiles.at(p.flip?p.u:p.y).reps;
            const auto& b=c.profiles.at(p.flip?p.y:p.u).expanded;
            U64 left=0,right=0;
            for (auto& rep:a) left+=rep.count;
            for (auto& item:b) right+=item.weight;
            Bits w=Bits(left)*right*p.tables.size();
            require(w==p.mass && a.size()*b.size()==p.end-p.begin,"Masa načrta");
            sum+=w;
            pairs+=a.size()*b.size();
        }
        require(mass==sum && total==pairs,"Vsota načrta");
        cerr<<"Po razvitju orbit "<<decimal(sum)<<" | pari "<<pairs<<"\n";
    }
    void emit(ostream& out) const {
        for (const Plan& p:plans) {
            out<<p.begin<<' '<<p.end<<' '<<decimal(p.mass)<<' '<<p.family
               <<' '<<p.y<<' '<<p.u<<' '<<p.flip;
            for (int i:p.tables) out<<' '<<i;
            out<<'\n';
        }
        cerr<<"Skupine "<<plans.size()<<" | pari "<<total<<" | primeri "<<cases
            <<" | masa "<<decimal(mass)<<"\n";
    }
};
struct Range {
    U64 id,begin,end;
};
struct Result {
    U64 cases=0;
    Bits mass=0;
    Counters cnt;
    Distance distance;
    vector<pair<int,Points>> witnesses;
    void print(ostream& out,const Range& r) const {
        out<<r.id<<' '<<r.begin<<' '<<r.end<<' '<<cases<<' '<<decimal(mass)
           <<' '<<cnt.domains<<' '<<cnt.nodes<<' '<<cnt.leaves<<' '<<distance.checks
           <<' '<<distance.exact<<' '<<witnesses.size();
        for (const auto& [i,t]:witnesses) {
            out<<' '<<i;
            for (int x:t) out<<' '<<x;
        }
        out<<'\n'<<flush;
    }
};
void run_segment(const Batch& b,const Plan& plan,U64 start,U64 end,Result& result) {
    const auto& c=b.families[plan.family];
    const auto& fixed=c.profiles.at(plan.flip?plan.u:plan.y).reps;
    const auto& varied=c.profiles.at(plan.flip?plan.y:plan.u).expanded;
    const auto& low=plan.least;
    Forbid x,y,z;
    x.make(c.x);
    U64 n=varied.size();
    while (start<end) {
        const auto& a=fixed[start/n];
        y.make(a.a.y); z.make(a.a.z);
        U64 i=start%n, stop=min(n,i+end-start);
        start+=stop-i;
        for (;i<stop;i++) {
            const auto& e=varied[i];
            const auto& v=e.a;
            result.mass+=Bits(a.count)*e.weight*plan.tables.size();
            result.cases+=plan.tables.size();
            Cells dom;
            // Ko fiksiramo stolpec, srednji domeni zamenjata mesti.
            dom[1+plan.flip]=y.domain(v.z);
            if (pop(dom[1+plan.flip])<low[1+plan.flip]) continue;
            dom[2-plan.flip]=z.domain(v.y);
            if (pop(dom[2-plan.flip])<low[2-plan.flip]) continue;
            dom[3]=y.domain(v.y);
            if (pop(dom[3])<low[3]) continue;
            dom[0]=z.domain(v.z);
            if (pop(dom[0])<low[0]) continue;
            Axis row=plan.flip?v:a.a,col=plan.flip?a.a:v;
            Fixed f={c.x,row.y,row.z,col.y,col.z};
            Solver query(f,83,result.distance,result.cnt);
            query.pre[0]=&x;
            query.pre[1+2*plan.flip]=&y;
            query.pre[2+2*plan.flip]=&z;
            for (int t:plan.tables) if (query.solve(dom,quotas(b.tables[t]))) {
                Points witness=collect(f,query.answer);
                require(witness.size()==101 && cap(witness),"Neveljavna priča K");
                result.witnesses.emplace_back(t,move(witness));
            }
        }
    }
}
Result run_range(const Batch& b,Range r) {
    Result out;
    auto it=lower_bound(b.plans.begin(),b.plans.end(),r.begin,
                        [](const Plan& p,U64 x){return p.end<=x;});
    U64 here=r.begin;
    while (here<r.end) {
        require(it!=b.plans.end() && it->begin<=here && here<it->end,"Luknja načrta");
        U64 end=min(r.end,it->end);
        run_segment(b,*it,here-it->begin,end-it->begin,out);
        here=end;
        ++it;
    }
    return out;
}
void parallel(Batch& b,istream& in,ostream& out) {
    vector<Range> ranges;
    Range r;
    while (in>>r.id) {
        read(in,r.begin); read(in,r.end);
        require(r.begin<r.end && r.end<=b.total,"Neveljaven interval");
        ranges.push_back(r);
    }
    require(in.eof(),"Neveljaven seznam intervalov");
    if (ranges.empty()) return;
    double start=omp_get_wtime();
    b.expand();
    double work=omp_get_wtime();
    clock_t cpu=clock();
    #pragma omp parallel for schedule(dynamic,1)
    for (size_t i=0;i<ranges.size();i++) {
        Result value=run_range(b,ranges[i]);
        #pragma omp critical
        value.print(out,ranges[i]);
    }
    cerr<<fixed<<setprecision(6)<<"niti="<<omp_get_max_threads()
        <<" razvoj_s="<<work-start<<" iskanje_s="<<omp_get_wtime()-work
        <<" cpu_s="<<double(clock()-cpu)/CLOCKS_PER_SEC<<"\n";
}
