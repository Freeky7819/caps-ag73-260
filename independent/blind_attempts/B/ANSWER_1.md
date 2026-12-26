Pred začetkom o tem problemu nisem videl ničesar razen besedila naloge. Spomin je izklopljen, v seznamu orodij sta vidna le ime in kratek opis skilla »belina-ledger«, brez vsebine o kapah, in ne bom ga odprl. Začnem z dovoljenim iskanjem obeh razvrstitev in pregledom okolja.

Opomba: pogovor je med delom preklopil z modela Opus 5.6 na Opus 5.5. To bo zapisano tudi v poročilu.

Unija dveh koset podgrupe reda 28 ne da kape. Poskusim z vračanjem po kosetah podgrupe reda 7.

Dokler SAT teče, za kontrolo naključno preiščem pare (Δ686, φ(K)) in (Δ686, φ(Δ686)) in pogledam največji prosti niz.

A = Δ686, B = −Δ686 + s dá prosti niz s 14 točkami in največjo kapo z 12 točkami. To je kapa s 42+42+12 = 96 točkami, ki ni v nobeni 112-kapi, a je pod mejo 98. Preverim SAT.

SAT za |X| ≥ 98 v 20 minutah ni končal. Za umeritev poženem SAT še za meji 96 in 97 in sočasno preverim 96-kapo z razširitvenim iskanjem.

Momentne enačbe dajo le šibko delno posledico, B4 pa ne ovržejo. Vso kodo in izpise zberem v arhiv.

**Pred začetkom nisem videl ničesar o tem problemu**, razen besedila naloge. Spomin je bil izklopljen. V seznamu orodij sem videl le ime in enovrstični opis skilla »belina-ledger«, ki ga nisem odprl. Iz spomina o tem problemu ne vem ničesar.

**Menjava modela:** pogovor je med delom preklopil z modela Opus 5.6 na Opus 5.5 (pri gradnji Hillove kape).

**Na kratko:** nobene od štirih trditev mi ni uspelo zapreti, vse štiri so NEODLOČENE. Ob tem sem dobil dva preverjena stranska rezultata: kompletno 96-kapo z dvema slojema po 42 točk (izven vseh 112-kap) in spodnjo mejo 39 za največji sloj vsake 101-kape.

## Orodja
Ukazna lupina (C++17, g++ 13, Python 3.13), knjižnici `python-sat` (CaDiCaL) in `scipy` (HiGHS) ter nameščen, a neuporabljen `pulp`. Trikrat WebFetch na arXiv:2206.09719 in eno spletno iskanje za Edel–Ferret–Landjev–Storme. Drugih virov, repozitorijev ali podagentov nisem uporabil.

## Osnovna konstrukcija (preverjeno z računom)
- **Kontrola v F₃⁴:** razvrstitev kap iz nič se ujema s Pellegrinom. 20-kapa je enolična, kopij je 682344.
- **Hillova 112-kapa M:** 56-kapo K v PG(5,3) sem dobil kot unijo 8 koset podgrupe reda 7 v GF(3⁶)*/F₃*. Potem je M = {±v : v ∈ K}. Da je to kapa, sledi neposredno iz tega, da je K kapa.
- **Lastnosti M:** |Aut(M)| = 80640. Profili so (45,45,22) v 56 smereh in (40,36,36) v 308 smereh. Vsaka točka izven M razen 0 je tretja točka natanko 10 disjunktnih parov iz M (616 točk), točka 0 pa 56 parov.
- **Kompletna 42-kapa D v F₃⁵:** dobil sem jo s SAT. |Aut(D)| = 288, prostih točk je 0. Ker je kompletna, ni »45-kapa minus 3«, zato je po Thackerayju (izrek 6.3) Δ686. Ta vir uporabim samo tukaj.

## B1: NEODLOČENO
Pomemben pomislek: če je eden od velikih slojev kopija D, X ne leži v nobeni 112-kapi, saj noben sloj 112-kape ne vsebuje kopije D. Protiprimer bi torej bila katera koli kapa z vsaj 98 točkami in takim slojem.

**Kaj je izčrpno preverjeno:**
- X = (M brez R) z eno dodano zunanjo točko: 616 točk × 1024 izbir R × 364 smeri, brez zadetka.
- X z dvema zunanjima točkama, obe v slojih ≥42 smeri (45,45,22): brez zadetka.
- V smeri (45,45,22) zunanja točka v ničelnem sloju zahteva 9 odstranitev iz A∪B. Dovoljenih je le 6, zato tam ni protiprimera.

**Kaj sem našel:**
- Par A = D, B = −D + s ima 14 prostih točk, največja kapa med njimi pa ima 12 točk.
- To da **kompletno 96-kapo** v F₃⁶ z dvema slojema po 42 točk, ki ni v nobeni 112-kapi. Preveril sem, da v F₃⁶ ni nobene proste točke. Ima pa le 96 < 98 točk.
- Naključno plezanje po drugih parih je dalo največ 2 do 6 prostih točk.

**Kaj ostaja odprto:**
- Izčrpen pregled vseh parov (A,B) do ekvivalence. Zadošča linearni del L ∈ GL(5,3) modulo Aut na obeh straneh, kar je okoli 10⁶ dvojnih odsekov, z odstranitvami do 3 točk na sloj.
- SAT za mejo 98 se v 20 minutah ni končal. Isti SAT ni našel niti 96-kape (ki obstaja) v 400 s, zato ta neuspeh ničesar ne dokazuje.
- Kode za ta izčrpen pregled ne prilagam, ker še ni napisana.

## B2, B3, B4: NEODLOČENO
- **Momentni identiteti** sem preveril na M (ujemata se). Veljata za vsako N-kapo: Σ|A_u|² = 1,5·(364N + 121N(N−1) − 364N²/3) in Σ Re(A_u³) = (729N − N³)/2.
- **Celoštevilski program** (HiGHS) za N = 101 pokaže: vsaka 101-kapa v F₃⁶ ima hiperravnino z vsaj 39 točkami. Pri meji 38 je program nerešljiv. To je **dokazano z računom**; zanaša se na HiGHS-ov certifikat.
- Program pa ostane rešljiv, ko so vsi sloji ≤41, in tudi s P2 in P3. Štetje torej B4 ne ovrže.
- Za B2 in B3 ne poznam oddaljene kape z 99 ali 100 točkami, iz same nastavitve pa ju ne znam izpeljati. P4 velja le za 101-kape.
- P1–P4 nisem nikjer uporabil v dokazu.

## Tabela
| Trditev | Izid | Kako preverjeno | Čas |
|---|---|---|---|
| B1 | NEODLOČENO | izčrpno za X blizu M (1–2 zunanji točki); Δ686 + zrcaljenje da le 96; SAT pri 98 brez odgovora | ~45 min |
| B2 | NEODLOČENO | le momentne enačbe (ne zadoščajo) | ~5 min |
| B3 | NEODLOČENO | kot B2 | – |
| B4 | NEODLOČENO | ILP: obstaja sloj ≥39 (dokazano z računom); B4 ostaja odprt | ~10 min |

Datoteke:
- `kape_B1-B4.tar.gz`: vsa koda (C++17/Python), datoteke M112, K45, D42 in README s seznamom programov in ukazi za prevajanje.
- `izpisi.txt`: zbrani surovi izpisi.