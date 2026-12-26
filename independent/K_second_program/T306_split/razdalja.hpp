#pragma once
#include "polje.hpp"

// Predloga je rezultat zgradi.py. Edino kar potrebujemo, so neposredne
// kontrole velikosti, kape, simetrije in polne afine razsežnosti ter H2.
const Points H = {
1,2,3,6,9,14,18,25,27,32,37,42,54,61,74,75,81,89,94,96,110,111,126,130,
149,151,154,161,162,166,183,188,200,202,212,214,217,222,225,233,243,247,
260,267,278,282,288,295,302,308,310,316,330,333,344,349,352,364,368,374,
378,386,390,400,406,416,421,428,437,439,447,453,462,469,479,483,486,494,
498,508,520,524,532,539,544,549,554,564,569,583,586,590,600,604,606,614,
626,628,636,642,651,658,662,666,675,679,692,699,704,718,724,728
};
using Flags = array<bool,729>;
Flags hill{};
void check_hill() {
    require(H.size()==112 && cap(H),"Velikost ali trojica v H");
    for (int p:H) hill[p]=true;
    for (int p:H) require(hill[neg(p)],"Simetrija H");
    for (int p:{1,3,9,27,81,243}) require(hill[p],"Razsežnost H");
}

// Pospešitev. Če lahko celo T takoj dopolnimo do 112, je po H2
// ta konkretna dopolnitev dovolj za zavrnitev. Neuspeh tu ničesar ne odreže.
bool complete_greedily(const Points& t, Flags& found) {
    if (t.size()>112) return false;
    Flags forbidden{};
    Points v;
    auto insert=[&](int p) {
        forbidden[p]=true;
        for (int q:v) forbidden[third6[p][q]]=true;
        v.push_back(p);
    };
    for (int p:t) insert(p);
    for (int p=0;p<729 && v.size()<112;p++) if (!forbidden[p]) insert(p);
    if (v.size()!=112 || !cap(v)) return false;
    found.fill(false);
    for (int p:v) found[p]=true;
    return true;
}

// Pri skoraj polni podkapi lahko pohlepni vrstni red izbere napačno
// točko. Poskusimo še 112 točk z najmanj sekantami simetrizacije.
// Zavrne nas samo dejanska preverjena 112-kapa z dovolj zadetki.
bool by_center(const Points& t,int c,int d,Flags& found) {
    Flags seen{};
    Points symmetric;
    for (int p:t) for (int x:{p,third6[p][c]}) if (x!=c && !seen[x]) {
        seen[x]=true;
        symmetric.push_back(x);
    }
    array<int,729> score{};
    for (int x:symmetric) for (int y:symmetric) if (x<y) score[third6[x][y]]++;
    Points v(729);
    iota(v.begin(),v.end(),0);
    nth_element(v.begin(),v.begin()+112,v.end(),[&](int x,int y) {
        return score[x]<score[y] || (score[x]==score[y] && x<y);
    });
    v.resize(112);
    if (!cap(v)) return false;
    Flags candidate{};
    for (int x:v) candidate[x]=true;
    int hits=0;
    for (int x:t) hits+=candidate[x];
    if (hits<=d) return false;
    found=candidate;
    return true;
}

// Izčrpna razširitev afine preslikave z izbirami zadetkov.
// a[0..n), b[0..n) sta pripadajoči afini ovojnici. Za novo
// točko p dodamo -a-p in -a-(-a[0]-p). To sta oba nova odseka.
struct Embedding {
    int a[729],b[729],pos[729],rev[729];
    U64 nodes=0;
    Embedding() {
        fill_n(pos,729,-1);
        fill_n(rev,729,-1);
    }
    void append(int n,int p,int* span,int* index) {
        int z=third6[span[0]][p];
        for (int j=0;j<n;j++) {
            int u=third6[span[j]][p], v=third6[span[j]][z];
            span[n+j]=u; span[2*n+j]=v;
            index[u]=n+j; index[v]=2*n+j;
        }
    }
    void undo(int n,int* span,int* index) {
        for (int j=n;j<3*n;j++) index[span[j]]=-1;
    }
    bool visit(int n,Points left,int need) {
        nodes++;
        if (need<=0) return true;
        if (int(left.size())<need || n==729) return false;
        // Izberi odsek, ki določi največ dodatnih slik.
        while (int(left.size())>=need) {
            int best=-1,score=-1;
            for (int p:left) {
                int s=0,z=third6[p][a[0]];
                for (int q:left)
                    s+=pos[third6[q][p]]>=0 || pos[third6[q][z]]>=0;
                if (s>score) best=p,score=s;
            }
            append(n,best,a,pos);
            Points rest,check;
            for (int x:left) {
                if (pos[x]<0) rest.push_back(x);
                else check.push_back(pos[x]);
            }
            for (int h:H) if (rev[h]<0) {
                append(n,h,b,rev);
                int hits=0;
                for (int i:check) hits+=hill[b[i]];
                if (hits>=need || (hits+int(rest.size())>=need &&
                        visit(3*n,rest,need-hits))) return true;
                undo(n,b,rev);
            }
            undo(n,a,pos);
            // Veja brez zahteve, da je best zadetek. Točke pri
            // poznejšem štetju te veje več ne štejemo.
            left.erase(find(left.begin(),left.end(),best));
        }
        return false;
    }
    bool start(int x,int y,const Points& left,int need) {
        a[0]=x; b[0]=y; pos[x]=rev[y]=0;
        bool success=visit(1,left,need);
        pos[x]=rev[y]=-1;
        return success;
    }
};

struct Distance {
    Flags cached{};
    bool known=false;
    int revision=0;
    U64 checks=0, exact=0;
    bool over(const Points& t,int d) {
        if (d>=112 || d>=int(t.size())) return false;
        if (d<0 || t.size()>=112) return true;
        checks++;
        if (known) {
            int hits=0;
            for (int x:t) hits+=cached[x];
            if (hits>d) return true;
        }
        array<int,729> pairs{};
        if (d>=56) {
            for (int x:t) for (int y:t) if (x<y) pairs[third6[x][y]]++;
            if (56+*max_element(pairs.begin(),pairs.end())<=d) return false;
        }
        if (complete_greedily(t,cached)) {
            known=true;
            revision++;
            return true;
        }
        if (d>=56) {
            for (int c=0;c<729;c++) if (56+pairs[c]>d && by_center(t,c,d,cached)) {
                known=true;
                revision++;
                return true;
            }
        }
        exact++;
        Embedding e;
        if (d>=56) {
            // H nima središča med svojimi točkami.
            for (int c=0;c<729;c++) if (56+pairs[c]>d) {
                Points v;
                for (int x:t) if (x!=c) v.push_back(x);
                if (e.start(c,0,v,d+1)) return true;
            }
        } else {
            // Ni središčnega pogoja. Prvi zadetek zadošča preslikati
            // na enega od ±h, ker negacija ohrani H.
            Points v=t;
            while (int(v.size())>d) {
                int x=v.back(); v.pop_back();
                for (int h:H) if (h<neg(h) && e.start(x,h,v,d)) return true;
            }
        }
        return false;
    }
};
