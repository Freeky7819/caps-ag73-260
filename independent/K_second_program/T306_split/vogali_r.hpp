#pragma once
#include "razdalja.hpp"

// Vrstni red X,Y,Z,U,V. Številka celice je r+3s.
constexpr int AX[5]={0,3,6,1,2};
constexpr int CORNER[4]={4,7,5,8};
constexpr int BETWEEN[4][4]={
    {-1,3,1,0},{3,-1,0,2},{1,0,-1,4},{0,2,4,-1}
};
using Cells=array<Bits,4>;
using Fixed=array<Bits,5>;
constexpr int NO_DISTANCE=729;

Points collect(const Fixed& f,const Cells& s) {
    Points t;
    for (int i=0;i<5;i++)
        for (Bits x=f[i];x;) t.push_back(81*AX[i]+take(x));
    for (int i=0;i<4;i++)
        for (Bits x=s[i];x;) t.push_back(81*CORNER[i]+take(x));
    sort(t.begin(),t.end());
    return t;
}
struct Forbid {
    Bits a[81];
    void make(Bits fixed) {
        for (int i=0;i<81;i++) {
            Bits s=0;
            for (Bits x=fixed;x;) s |= ban[i][take(x)];
            a[i]=s;
        }
    }
    Bits domain(Bits b) const {
        Bits blocked=0;
        while(b) blocked |= a[take(b)];
        return ALL^blocked;
    }
};
Cells initial(const Fixed& f) {
    Forbid y,z;
    y.make(f[1]); z.make(f[2]);
    return {z.domain(f[4]),y.domain(f[4]),z.domain(f[3]),y.domain(f[3])};
}
struct Counters {
    U64 domains=0,nodes=0,leaves=0;
};
struct State {
    Cells free, chosen;
    Four need;
};
struct Solver {
    Fixed f;
    int d;
    Distance& distance;
    Counters& cnt;
    Cells answer{};
    Bits preferred=0;
    const Forbid* pre[5]={};
    // Za spremenljivo os gradimo le vrstice, ki smo jih potrebovali.
    Bits cache[5][81];
    Bits ready[5]={};
    Solver(Fixed given,int limit,Distance& dd,Counters& stats):
        f(given),d(limit),distance(dd),cnt(stats) {}
    inline Bits blocked(int k,int p) {
        if (pre[k]) return pre[k]->a[p];
        if (!(ready[k]&bit(p))) {
            Bits m=0;
            for (Bits x=f[k];x;) m |= ban[p][take(x)];
            cache[k][p]=m;
            ready[k]|=bit(p);
        }
        return cache[k][p];
    }
    bool insert(State& s,int i,int p) {
        s.need[i]--;
        s.free[i]&=~bit(p);
        for (Bits a=s.chosen[i];a;) s.free[i]&=~ban[p][take(a)];
        s.chosen[i]|=bit(p);
        if (!s.need[i]) s.free[i]=0;
        if (pop(s.free[i])<s.need[i]) return false;
        for (int j=0;j<4;j++) if (i!=j && s.need[j]) {
            s.free[j] &= ~blocked(BETWEEN[i][j],p);
            if (pop(s.free[j])<s.need[j]) return false;
        }
        return true;
    }
    // Če je izbrani kandidat nezdružljiv z več kot toliko točkami,
    // kolikor jih smemo izpustiti, ga odstranimo. Pri vsakem
    // disjunktnem paru konflikta moramo izpustiti vsaj eno krajišče.
    int revision=0, inside=0;
    Cells outside{};
    bool inevitable(const State& s) {
        if (d>=112 || !distance.known) return false;
        if (distance.revision!=revision) {
            revision=distance.revision;
            inside=0;
            for (int p:collect(f,{})) inside+=distance.cached[p];
            for (int i=0;i<4;i++) {
                outside[i]=0;
                for (int p=0;p<81;p++)
                    if (!distance.cached[p+81*CORNER[i]]) outside[i]|=bit(p);
            }
        }
        int lo=inside;
        for (int i=0;i<4;i++) {
            lo+=pop(s.chosen[i]&~outside[i]);
            lo+=max(0,s.need[i]-pop(s.free[i]&outside[i]));
        }
        return lo>d;
    }
    bool visit(State& s) {
        cnt.nodes++;
        for (;;) {
            int pivot=-1,spare=82;
            Four slack;
            for (int i=0;i<4;i++) {
                slack[i]=pop(s.free[i])-s.need[i];
                if (slack[i]<0) return false;
                if (s.need[i] && slack[i]<spare) pivot=i,spare=slack[i];
            }
            if (inevitable(s)) return false;
            if (pivot<0) {
                cnt.leaves++;
                Points t=collect(f,s.chosen);
                require(cap(t),"Trojica v listu iskanja");
                if (distance.over(t,d)) return false;
                answer=s.chosen;
                return true;
            }
            if (spare==0) {
                if (!insert(s,pivot,first(s.free[pivot]))) return false;
                continue;
            }

            // Testiramo najprej kandidate, ki omejujejo najtesnejšo celico.
            bool changed=false;
            int bi=-1,bp=-1,best=-1;
            for (int step=0;step<4;step++) {
                int i=(pivot+step)%4;
                if (!s.need[i]) continue;
                Cells available=s.free;
                Four pairs{};
                for (Bits z=s.free[i];z;) {
                    int p=take(z), score=0;
                    bool ok=true;
                    for (int j=0;j<4;j++) if (j!=i && s.need[j]) {
                        Bits conflict=blocked(BETWEEN[i][j],p)&s.free[j];
                        int n=pop(conflict);
                        if (n>slack[j]) {ok=false;break;}
                        score+=n*128/(1+slack[j]);
                        Bits edge=conflict&available[j];
                        if (edge) {
                            available[j]^=edge&(-edge);
                            if (++pairs[j]>slack[i]+slack[j]) return false;
                        }
                    }
                    if (!ok) {
                        s.free[i]^=bit(p);
                        if (--slack[i]<0) return false;
                        changed=true;
                        break;
                    }
                    score=(score+1)*128/(1+slack[i]);
                    if (score>best || (score==best && (preferred&bit(p)) &&
                            !(preferred&bit(bp)))) best=score,bi=i,bp=p;
                }
                if (changed) break;
            }
            if (changed) continue;
            State include=s;
            if (insert(include,bi,bp) && visit(include)) return true;
            s.free[bi]^=bit(bp);
        }
    }
    vector<State> meja;
    bool razrez(State& s,int g) {
        if (g==0) {meja.push_back(s);return false;}
        cnt.nodes++;
        for (;;) {
            int pivot=-1,spare=82;
            Four slack;
            for (int i=0;i<4;i++) {
                slack[i]=pop(s.free[i])-s.need[i];
                if (slack[i]<0) return false;
                if (s.need[i] && slack[i]<spare) pivot=i,spare=slack[i];
            }
            if (inevitable(s)) return false;
            if (pivot<0) {
                cnt.leaves++;
                Points t=collect(f,s.chosen);
                require(cap(t),"Trojica v listu iskanja");
                if (distance.over(t,d)) return false;
                answer=s.chosen;
                return true;
            }
            if (spare==0) {
                if (!insert(s,pivot,first(s.free[pivot]))) return false;
                continue;
            }

            // Testiramo najprej kandidate, ki omejujejo najtesnejšo celico.
            bool changed=false;
            int bi=-1,bp=-1,best=-1;
            for (int step=0;step<4;step++) {
                int i=(pivot+step)%4;
                if (!s.need[i]) continue;
                Cells available=s.free;
                Four pairs{};
                for (Bits z=s.free[i];z;) {
                    int p=take(z), score=0;
                    bool ok=true;
                    for (int j=0;j<4;j++) if (j!=i && s.need[j]) {
                        Bits conflict=blocked(BETWEEN[i][j],p)&s.free[j];
                        int n=pop(conflict);
                        if (n>slack[j]) {ok=false;break;}
                        score+=n*128/(1+slack[j]);
                        Bits edge=conflict&available[j];
                        if (edge) {
                            available[j]^=edge&(-edge);
                            if (++pairs[j]>slack[i]+slack[j]) return false;
                        }
                    }
                    if (!ok) {
                        s.free[i]^=bit(p);
                        if (--slack[i]<0) return false;
                        changed=true;
                        break;
                    }
                    score=(score+1)*128/(1+slack[i]);
                    if (score>best || (score==best && (preferred&bit(p)) &&
                            !(preferred&bit(bp)))) best=score,bi=i,bp=p;
                }
                if (changed) break;
            }
            if (changed) continue;
            State include=s;
            if (insert(include,bi,bp) && razrez(include,g-1)) return true;
            s.free[bi]^=bit(bp);
        }
    }
    bool solve(Cells domains,const Four& k) {
        for (int i=0;i<4;i++) {
            if (k[i]<0 || k[i]>20 || pop(domains[i])<k[i]) return false;
            if (!k[i]) domains[i]=0;
        }
        cnt.domains++;
        State s{domains,{},k};
        return visit(s);
    }
};

void core(istream& in,ostream& out) {
    // Za enakovredne veje brez omejitev je koristen znan vrstni red
    // iz ene rezine dovoljenega vhoda. Nobene možnosti ne izločimo.
    Bits guide=mask({0,1,3,4,9,10,14,17,23,27,28,30,31,38,47,48,49,53,65,77});
    require(cap4(guide),"Usmeritev vrstnega reda");
    int d;
    while (in>>d) {
        Fixed f;
        Four k;
        for (Bits& a:f) a=read_set(in);
        for (int& v:k) read(in,v);
        Counters cnt;
        Distance distance;
        Solver solver(f,d,distance,cnt);
        solver.preferred=guide;
        Points fixed=collect(f,{});
        bool possible=cap(fixed) && *max_element(k.begin(),k.end())<=20;
        if (possible && accumulate(k.begin(),k.end(),0)>0 && distance.over(fixed,d)) possible=false;
        if (possible && solver.solve(initial(f),k)) {
            out<<"obstaja";
            for (Bits a:solver.answer) write_set(out,a);
        } else out<<"ne";
        out<<'\n'<<flush;
    }
    require(in.eof(),"Vhod jedra");
}
