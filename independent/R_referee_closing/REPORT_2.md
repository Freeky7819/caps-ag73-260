# Recenzija VERIGA260 – drugi del (točka 6 in tabela cen)

Delo je potekalo samo v oblaku, v delovni mapi pogovora. Uporabnikovega računalnika (seja se je med delom povezala z njim) nisem uporabljal.
Model: med delom je sistem javil Opus 5.5.

Poti so relativne na `ros/testi/`, `A` = `X-20261219-kape-kompas/astra`.

## A. Skupna dejstva o 112-kapi M, preverjena z lastno kodo

| Dejstvo | Skripta | Izid |
|---|---|---|
| 56 posebnih (22,45,45) in 308 navadnih (40,36,36) smeri; središče O=0 leži na 22 oz. 40 | `hill_smeri.py` | drži |
| neničelni vektor ima ničlo na 11 posebnih smereh (natanko 112 vektorjev, to so točke M) ali na 20 (616 vektorjev) | `hill_smeri.py`, `hill_razredi.py` (i) | drži |
| p−q za neantipodna p,q∈M: 20 ničel (6.160 parov); za antipodna: 11 (56 parov) | `hill_razredi.py` (ii) | drži |
| neantipodna p,q: natanko 2 posebni smeri izničita oba; antipodna: 11 | `hill_razredi.py` (iii) | drži |
| trojke iz M brez antipodnega para so linearno neodvisne (221.760 trojk) | `hill_razredi.py` (iv) | drži |
| 2-razsežni podprostori (11.011): na posebnih smereh 2, 5 ali 8 ničel | `podprostori2.py` | drži (meji 2 in 8 za `lol`, `hil`) |
| trije premiki M: presek ≤ 5 (porazdelitev 85.372/18.480/138.600/22.176) | `hill_trojni.py` | drži |
| bloki sekant: 56 skozi središče, 10 skozi ostale; \|B_y∩B_z\| ≤ 5, pri 5 velja pogoj | `blizu_bloki.py` | drži |
| popolnost slojev: najmanj 1,1,1,5 sekant pri velikostih 22,36,40,45 | `popolnost.py` | drži |

## B. Točka 6 – lokalne leme

| Lema | Razcep / trditev | Kaj sem preveril | Izid |
|---|---|---|---|
| PARI | Vse lege dveh 112-kap: premiki ne vplivajo; N=M t⁻¹, D=ttᵀ do kongruence s H in ±; 648 ortogonalnih slik M. | Formula mase: \|GL(6,3)\|/\|O(6,3)\| = 84.129.611.558.952.960/26.127.360 = 3.219.981.336, enako izpisu `overi.py`; orbita M ≤ 26.127.360/40.320 = 648. Ročno: relaksacija v `possible` (rezervacija enega izbrisa na rob in odstranitev robov ob obeh krajiščih) je veljavna zgornja meja. `overi.py` ponovljen (386 s, brez napake; referenčnega izpisa v paketu ni). | Razcep POTRJEN. Fourierjeve formule za m(z) neodvisno NEPREGLEDANO. |
| BLIZU | Štetje izbranih desetk, graf robov s petimi skupnimi točkami, dve orbiti zunanjih točk. | Dejstva o blokih (tabela A). Neenakost d·C(s,2)+ts ≤ 4·C(k,2)+E sledi iz konveksnosti in iz \|T_y∩T_z\| ≤ 4, če ni roba. `blizu.py` se ujema z referenco. | Logika POTRJENA. Delitev na dve orbiti sprejeta iz kode. |
| PRESEK | Za 19≤d≤28 obdržimo k=d−13 zunanjih točk; po pigeonhole obstaja x s ⌈2B/k⌉; 18 predstavnikov (x,T_x) iz klasifikacije 103. | Tabela h preračunana: 7,8,8,8,7,7,6,4,4,2 (enako besedilu). Sklep w(y) ≥ \|T_x∩T_y\|−3 izpeljan. `presek.py` ponovljen (515 s), izpis enak referenci. | POTRJENO (iskanje v `solve`/`zeros` sem le reproduciral). |
| RAZMIK | Za d=17..21 izbrisov največ 22 poceni lukenj, dražje omejuje `expensive`; za d≤16 največ 27. | Lema o treh premikih (tabela A). Formula `expensive` izpeljana (trojica izbrisov na isti strani največ v 5 luknjah) in se ujema z uporabo v `vrh261.gap`. Primer (11,11)/(12,10) pri 22 izbrisih veriga ne potrebuje (povsod je d≤21). Števili 22 in 27 da `dalje.py`. | Logika POTRJENA. Izid za `dalje.py`: glej razdelek D. |
| ODBOJ | (1) 45-kapi s ≥37 skupnimi točkami sta enaki; (2) \|Q∩(v−Q)\| ≤ 10; (3) navadni 36-sloj ima s 45-kapo ≤ 33 skupnih; filtri central/side/mirror/axis2. | (2) izčrpno: največ 10. (1) na 2.000 naključnih 37-podmnožicah ni druge 45-kape (prvi poskus je imel napako v moji kodi, popravljeno). l ≤ 25 sledi iz (2). Sklep mirror (srečanje Q in −Q v celici z ≥24 točkami: vsaj 22 skupnih proti največ 10) preverjen ročno. `odboj.py` enak referenci. | (1) vzorčno, (2) POTRJENO, (3) neodvisno NEPREGLEDANO. |
| ISTI_OBJEKT | Veriga uporablja le katalog 36.253 označenih histogramov za vrsto B pri 101 (`sredina101`). §1 in §3 sta opozorilna poskusa. | Pokritje: 12 izbrisov = 10 obveznih + 2; enega lahko vrnemo (kapa ostane), torej 102-kapa iz klasifikacije 853 v BLIZU. Opozorilo o zamenjavi priče verige ne zadene: vse cene so globalne identitete na isti kapi, sito pa zahteva le nujne pogoje na vsaki mreži. Neodvisno sem sestavil katalog za 4 izbrise (6.210.820 množic, 36 histogramov) in za 5 izbrisov (134.153.712 množic, 486 histogramov); oba sta enaka `lega.options`. | Logika POTRJENA. Katalog 36.253 in katalog za 6 izbrisov (10.968) sta samo reproducirana. |
| SIDRO | 27 označenih točk P = gS_X+lS_Y+fS_Z+w₀O; cene pripadnosti, sekant, mešanih parov in repne cene za M. | Vsak od 13 tipov člena izpeljan ročno. Celoten `sidro.marks` (brez repnih) numerično na naključni kapi v F₃⁷: vsota po 364 premicah = 364·243·Σw·(neposredno preštete količine), 3 poskusi enaki (`test_sidro.py`). Razcep »šest možnosti za dve razliki« je popoln. | POTRJENO. |

## C. Točka 3 – cene v podkorakih 6–26 in vejah 20–24

Vsaka cena je per-mreža izraz. Trditev je, da je njena vsota po 364 premicah skozi osnovno smer na pravi kapi nenegativna (oziroma pri §5 vsota še po vseh e∈E).
- **Enakost**: povprečje je točno 0, predznak uteži je prost.
- **Neenakost**: povprečje je ≥ 0, utež mora biti ≥ 0. Za vsako družino sem pogledal, ali koda to preverja.

Okrajšave: »izp.« = ročna izpeljava; »num.« = numerični preizkus na pravi ali naključni kapi.

| Podkoraki | Cena | Utemeljitev | Datoteka:vrstica | Izid |
|---|---|---|---|---|
| vsi (6–19, 25–26) | `=v` 364V−n(729−n)/2 | identiteta drugega momenta v 6D (par na istem nivoju v 121 od 364 smereh) | A/trije263.py:129 | enakost; izp. + num. (`test_params.py`) |
| vsi | `=h` 364H−n(729−n²) | tretji moment; kapa nima premic | A/trije263.py:129 | enakost; izp. (7D) + num. 6D |
| vsi | mešani 1092Σx_iy_jz_k − 363abc | trojica iz treh slojev nikoli ni premica, zato 121 od 364 | A/trije263.py:131,159 | enakost; izp. + num. |
| M, B | `special` 364s_x−56 in 364s_x(22−x₀)−11d+20ε | 56 posebnih smeri; izbrisana točka M: 11, zunanja: 20 | A/trije263.py:135 | enakost; izp. + num. + dejstvo (i) |
| M | `deleted` (6 členov) | pari 121, trojke 40 (M je kapa), središče ni v M; antipodni pari s (ii)–(iv) se natanko izničijo z g | A/trije263.py:143 | enakost; izp. + num. (obe preizkusni konfiguraciji: vsota 0) |
| M | `pair` g in 81⌊d/2⌋−g | povprečje g = 81·#antipodnih izbrisanih parov ∈ [0, ⌊d/2⌋] | A/trije263.py:147 | neenakost, utež ≥0 preverjena (:96); izp. + num. |
| M, B | `lo`,`hi`,`p`,`q` | pari (y,z) s −y−z=O: m ≤ c; z −y−z ∈ M: le izbrisane točke, ≤ d·c | A/trije263.py:148,159 | neenakost ≥0 (:96); izp. + num. |
| M, B, sy | `ey`,`ez`,`fx`,`fz` 2n²+54n−364s·V | na 56 posebnih smereh doda vsak par ≤ 3·20−56 = 4 | A/trije263.py:153–154 | neenakost ≥0 (:96); izp. + num. |
| sy (Y≥99 M, ≥101 B) | `special_y` | kot `special` za M_Y; min(y) zazna posebno smer, ker je navadni min ≥ 23 | A/trije263.py:152 | enakost; izp. |
| D | `oddcost` 1−364[max≥42], (2 oz. 1)−364·#41 | V3; pri 101/102 vrsta D sploh ne obstaja (V2) | A/trije263.py:120 | neenakost ≥0 (:96); izp. |
| B | histogram X (`lookup`) | f·H ≥ 0 na vseh histogramih kataloga | A/trije263.py:114 | veljavno, če je katalog popoln (glej B: ISTI_OBJEKT) |
| vsi s sidrom | `sidro.marks` H, 243−H, T, ⌊n/2⌋(243−H)−T, J, m(243−H)−J | pripadnost, sekante skozi P (disjunktne; 0 če P∈vrstici), pari z vsoto −P | A/sidro.py:43 | neenakost, uteži ≥0 (:31); izp. + num. (`test_sidro.py`) |
| M | sidro, rep: z, 243−z, u−H, 243−u−z, full−T, 243(112−a)−full+T, (112−a)(243−u)−full+T | P=O ali ne; 11/20/56 ničel; sekante M skozi P potrebujejo izbris | A/sidro.py:51 | neenakost ≥0; izp. (za B so repi ničelni, `no_tail` A/snop261.py:76) |
| 6, 7, 9, 10, 12, 13, 16, 17, 18, 25, 26 | `kl`/`ker` 364[T=0](V−n)+121n−n(243−n)/2 | povprečje 243·#dvojnih vlaken (T≠0) ali 0 (T=0) | A/vrh261.py:87, A/vrh2_261.py:18, A/prag105.py:19 | neenakost ≥0; izp. (vlakna velikosti ≤ 2) |
| 17, 25, 26 | `ku1.k` 243·min(45,⌊b/2⌋)−ker, 45·243−L | dvojna vlakna: ≤ ⌊b/2⌋; njihove projekcije so kapa v F₃⁵ (≤45) | A/obrobje261.py:48, A/forme261.py:126 | neenakost ≥0; izp. |
| 9, 13, 16 | `med` 3−364·#41(y), le b=100 | V4 za oddaljeno 100 (vsi zapisi imajo vrsto Y = D) | A/vrh2_261.py:39 | neenakost; izp. + pregled vseh 10 zapisov |
| 10, 16, 17 | `ma` 1−364[max y≥42], `smal` 364[min y≤23]−56 | oddaljena 98: V3; bližnja nevsebovana: 56 posebnih smeri ima min ≤ 22 | A/vrh3_261.py:36 | neenakost ≥0; izp. |
| 6–26 | vrsta Y = D pri b = 98–100 | bližnjo Y izključijo `gap` (A/vrh261.py:18), OBE261 ali OBE98_261 + OD98; preveril sem vseh 30 zapisov | — | izp. + pregled; pogojni (101,99,61)/M le kot prvi (skladno z vrstnim redom) |
| 7, 17 | `=n` 364[odčitek=0]−121, `=nn` 364[oba]−40, razcep v 6 vej | neničelni vektor: 121 ničel, neodvisna: 40 skupnih; 6 vej pokrije vse primere (U,V) | A/rang261.py:67, A/forme261.py:94 | enakost; izp. |
| 7 | `lo`,`hi`,`lol`,`hil` | 11/20 ničel; 2-razsežni podprostori: 2–8 | A/rang261.py:67 | neenakost ≥0; izp. + `podprostori2.py` |
| 12, 13, 16, 17 | forme na ničlah (`fields`): a[Q=0]+b[Q=1]+w+Σw_jV_j | odčitek a−x₀ = Σf(v)² (kvadratna forma pri fiksnem izhodišču); 13 tipov je popolna klasifikacija; preverjen minimum ≥0 na vseh tipih | A/forme261.py:28,46 | izp. |
| 12, 13, 16, 17, 27–29 | spodnje meje energij L(r,d,n) | r=0 identiteta; r=1 vlakna ≤2; (2,0) nerazcepljena: k(81−k)/2; (2,1) razcepljena: dve neodvisni ničli, k=3 zazna vsota (M ≥ 4k); r=3: ≥2 od 4 ničel zazna vsoto (M ≥ 6k); (4,0): M=36k−3k²+18e (izp.) in DEVET; ostalo V ≡ n² (mod 3) | A/energija261.py:21, A/devet261.py:104 | izp.; DEVET261 izčrpno (`devet.c`). Koda `lower4` (minimizacija) le prebrana. |
| 6, 7, 9, 10, 13, 16, 25 | cene na histogramih X (4, 5, 6 izbrisov; prenos 7–11 s povprečenjem po 6-podmnožicah) | f·H ≥ 0 na vsakem histogramu; prenos: vsota po E⊂D, štetje C(d,g)C(e,j)C(f,k) | A/vrh261.py:96, A/vrh3_261.py:14, A/vrh265.py:12, A/rang261.py:47 | logika POTRJENA; katalogi 4 in 5 neodvisno enaki; katalog 6 (10.968) in 150 označenih (rang261) samo reproducirana |
| 8, 11, 14 | zamenjava vlog (`mirror`, `flips`): druga cena na isti mreži | vsota dveh veljavnih cen | A/obe261.py:16, A/dvojni261.py:13 | izp. (`B*`: urejene vrstice kot pri M zaradi popolnosti) |
| 20 | Gramova forma K,J: matrika (15162, 5264; 5264, 2184) | determinanta 5.404.112 > 0, pozitivno definitna; vsota 364·261·(…) ≥ 0 | X-20261220-kape-skupna-forma/skupaj_kj.py:108 | izp. |
| 20–24 | momenti, `ker`, F/R/G, D-cene (`big`, 41) | iste družine kot zgoraj (F,R,G = H,T,J iz SIDRO); uteži ≥0 preverjene | skupaj_kj.py:127 | izp. (posamezne uteži v kodi Senc nisem preverjal vrstico za vrstico) |
| 24 | `special` 27(20−L·B)+4(L−121); 30(243−F)−R; ΣBV ≤ 2n²+54n | D=0 da natanko 0, sicer 27(20−s) ≥ 0; sekante disjunktne | X-20261220-kape-smeri-261/obe_sredisci.py:31 | izp. |
| 23 | pet form (L za rang 4: 36[k=9]) in dve Gramovi vsoti; ≤ 3 I na premici | meja z e ≥ 2 je šibkejša, a veljavna; na premici ima vsaj ena smer odčitek S = 0, zato ni I | X-20261220-kape-smeri-261/PRVI_I.md §2–3 | izp. (kode `prvi_i.py` nisem prebral v celoti) |
| 27–29 | `big`, `single`, `dupl`, `ker`, `ku` (37/30), `=d`, `gramz`, `price`, `hlo`, `hhi`, U/u/R/r/J/j | V3, V4, V7; S≠0 je v prostoru razlik (121 ničel); Parseval; Σ_e povp. n = h² | A/razprsenost261.py:138,152,160,177,99 | izp. + num. (identitete, 4/7 vrstic, invarianca – prvi del) |

**Pokritost:** po družinah so zajete vse cene iz certifikatov podkorakov 6–29. Seznam ključev iz JSON je v razdelku E. Za vsako družino sem preveril tudi predznake uteži v kodi. Prosti predznaki se pojavijo samo pri enakostih (A/trije263.py:96 – prvih 17 mest, A/razprsenost261.py:138 – imena z »=«, rang/forme – `=n`, `=nn`).

**Ni pregledano posamič:** posameznih celih števil v zapisih nisem preverjal; to opravijo overitelji. Kode Senc za 20–24 nisem prebral do zadnje uteži.

## D. `dalje.py`

Glej končno sporočilo.

## E. Ključi cen v certifikatih

6 vrh261: kl · 7 rang261: =n, =nn, kl, lol, vector · 8 dvojni261: cases, reverse · 9 vrh2_261: kl, med (one in two sta le dve stopnji zapisov, ne ceni; vrh2_261.py:88,99 sam preverja gap pri vrsti D) · 10 vrh3_261: kl, ma, smal · 11, 14, 19: samo pozicijske uteži · 12 energija261: kl · 13 vrh4_261: kl, med · 16 vrh5_261: kl, ma, med, smal · 17 vrh6_261: =n, =nn, kl, ku, ma, smal · 18 prag105: kl · 25, 26 obrobje: kl, ku · 27–29: =cross, =d, =h, =v, J, U, big, dupl, gramz, hhi, ker, ku, price, r, single.

### D (dopolnjeno). `dalje.py` – NEDOKONČANO

Pognal sem ga trikrat, nobenkrat do konca:
1. z enim procesom približno 10 minut (prva seja);
2. z enim procesom 25 minut, do 2.053.512 parov;
3. z dvema delavcema 9 minut, spet do 2.053.512 parov.

Vsi trije zagoni so se ujemali z začetkom referenčnega izpisa in nobeden ni javil odprte veje. Celota obsega 27.314.496 parov, ocenjen čas na tem stroju je 1–2 uri. Sklepa »največ 22 poceni lukenj pri 21 izbrisih« in »največ 27 pri 16« zato ostajata NEPREGLEDANO.
Od njiju je odvisnih prvih 73 prepovedi v podkoraku 6 (A/vrh261.py:30, `gap`) in razmik v podkorakih 11 in 14 (A/obe261.py:39).
Delni izpis je v `lok_dalje_delno.txt`.
