# Recenzija VERIGA260 – tretji del

Delo je potekalo samo v oblaku, v delovni mapi pogovora. Uporabnikovega računalnika nisem uporabljal, `dalje.py` nisem več poganjal.
Model: v tem delu je tekel Opus 5.5, preklopa nisem opazil.

## 1. Neodvisna kataloga

| Katalog | Moja metoda | Izid | Skripte / izpisi |
|---|---|---|---|
| 36.253 označenih histogramov za vrsto B pri 101 (`sredina101`) | Grupa linearnih avtomorfizmov M z lastnim sestopanjem v C: 80.640 elementov, vse preverjene M→M. Zunanje točke tvorijo dve orbiti (504 in 112, predstavnika 1 in 13). Za vsakega predstavnika vse D z 12 izbrisi, ki zadenejo vseh 10 sekant y (4.769.024 na predstavnika), s 364 smermi. | 36.253 = 36.253 in 71 vrst vrstic. Množici sta enaki, enaki so tudi orbite in red grupe (504·160 = 80.640). Afini avtomorfizem M fiksira njeno središče (edina točka s 56 sekantami), zato zadoščajo linearni. | `aut.c`, `orbite_y.txt`, `katalog101.c`, `katalog101.txt` |
| 150 označenih histogramov (`rang261.marked`) | Vseh 6.210.820 izbrisov 4 točk, brez predpostavke o simetriji. Najdem vseh 27.720 s histogramom #32, paket uporabi 8 predstavnikov orbit. Za vsakega vseh 726 vektorjev V z natanko 40 skupnimi ničlami z U, 54-mestni histogram po definiciji. | 150 = 150, množici sta enaki. Vsak izbris ima natanko 726 vektorjev. | `izberi32.c`, `izbrisi32.txt`, `marked32.c`, `marked32.txt` |

## 2. Podkoraki 20–24: vsaka utež

Okrajšave:
- **E** = enakost (povprečje 0, predznak prost);
- **N** = neenakost (povprečje ≥ 0, utež mora biti ≥ 0);
- »koda« = program predznak preveri sam;
- »ročno« = utež je konstanta v kodi in sem njen predznak preveril z branjem.

### skupaj_kj.py (podkorak 20)

| Utež | Cena | E/N | Predznak | Utemeljitev |
|---|---|---|---|---|
| PRICES core[0..5] | V, H vsake vrstice (normalizirana `rowinfo`, overi_i.py:133) | E | prost | drugi in tretji moment |
| core[6] | mešani 364Σx_iy_jz_k−121abc (kratek_rob.py:155) | E | prost | indeksi i+j+k≡0 preverjeni |
| u/v pri N: w0 | 364[c≤22]−56 | N | koda (:127) | 56 posebnih smeri; navadna smer ima min ≥ 23 tudi z izjemo |
| w1 | 364·max(0,22−c)−11(112−n)+9 | N | koda | Σ(22−x₀) = 11d, z izjemo 11d−20; +9 natanko pokrije izjemo |
| w2 | 364·(c ali r)−121n | N | koda | središče ni v kapi; r precenjuje središčno celico |
| `contained` | omejitev vrstic N | — | — | meji c ≥ n−90 in c ≥ n−76 držita tudi z izjemo (popolnost slojev) |
| D: w0 | 1−364[r≥42] | N | koda | V3 |
| D, 99: w1 | 1−364[dve 41] | N | koda | V5 |
| D, 100: w1 | 3−364·#41 | N | koda | V4 (41-hiperravnine vzporedne, ≤ 2) |
| KERNEL w | L−121 | N | koda | T=0 da 243, sicer 0 |
| KERNEL ker(X/Y/Z,T) | L(V−n)+121n−n(243−n)/2 | N | koda | 243·#dvojnih vlaken |
| SITES F, T, G | 364h−121n; sekante R; pari z vsoto −P | N | koda | pripadnost, sekante, pari (preverjeno tudi numerično prek `sidro.marks`) |
| A, B, C | Gramova vsota 364·261(A‖U‖²+2B⟨U,V⟩+C‖V‖²) | N | koda (:108: A>0, AC>B²) | pozitivno definitna |

### prvi_i261.py (podkorak 21)

Koda vrstica `predznaki`: vse uteži razen CORE morajo biti ≥ 0.

| Utež | Cena | E/N | Predznak | Utemeljitev |
|---|---|---|---|---|
| Vx…Hz, M | momenti, mešani | E | prost | kot zgoraj |
| xN/xF/xO, yN/yF/yO | tri cene N | N | koda | kot skupaj_kj |
| xD, yD | 1−364[max≥42] | N | koda | V3 |
| xL | 3−364·#41 | N | koda | V4 |
| both | 3−364([h≥1]+2[h=2]) | N | koda | V4: le ena smer s 41, največ (41,41,18) |
| single | 1−364[h≥1] | N | koda | V4 |
| yd | 1−364[h=2] | N | koda | V5 |
| Kx/Ky/Kz | ker po T=ΣY | N | koda | dvojna vlakna |
| Ux, Uy | (364−L)·39−ker | N | koda | V7: ≤ 37 ≤ 39 |
| F/R/r xyz012 | točke p+kT | N | koda | pripadnost, sekante, ⌊n/2⌋ |
| G | pari | N | koda | pari z vsoto −P |
| L | 364[d=0]−121 | N | koda | T=0 da 243 |
| extra | b−(1+364u), b−364·#41, b−364[(41,40,18)] | N pod predpostavko »količina ≤ b« | koda (>0) | povprečje 1+364u je h |

NN in DN sta brez predpostavke, zato je Y vedno oddaljen. ND0/ND1/ND2/DD0/DDw so pogojni: ND ⇒ h ≥ 91, ≥ 35 hiperravnin 41, ≥ 5 smeri (41,40,18).

### sredisce_i.py (podkorak 22)

Uteži so konstante v kodi, preverjene ročno. Skrb, da je sklep odvisen od h ≤ 90, se ne potrdi: potrebna je le neničelnost T = S_Y, ki jo brezpogojno da ND2.

| Utež | Cena | E/N | Predznak |
|---|---|---|---|
| −855942, −4169; −398821, −5028; −628444, −7723; −140507 | V, H vrstic in mešani | E | negativne, dovoljeno |
| 194403555 | 364[min≤22]−56 | N | + |
| 32925747 | 364·max(0,22−min)−123 (123 = 11·12−9) | N | + |
| 54311498 | 1−364[max y≥42] (V3) | N | + |
| 13248190 | 1−364[dve 41] (V5) | N | + |
| 1531 | ker(y,t) | N | + |
| 750363 | 121−L(t) | E ob T≠0 | + |
| 319172, 106567 | F(z,r), F(z,r+t) | N | + |
| 89703, 39856, 66650 | F | N | + |
| 2846, 5710 | G | N | + |
| 1177130, 221166 | L(v)−121, L(v+t)−121 (vektor je lahko 0) | N | + |
| 6347686, 60762, 189747 | F v X | N | + |
| 2274, 6680 | ker(y,v), ker(z,v+2t) | N | + |
| 75719, 25863, 31415 | F | N | + |

Lega središča O (`centers`) je pravilna tudi z izjemo, zaradi popolnosti slojev.

### prvi_i.py (podkorak 23)

Konstante, preverjene ročno, razen form.
- **E (negativne):** v, h vseh treh vrstic in mešani (−56305933).
- **N (vse pozitivne):**
  - X: big, ker, F(p), F(p+t), r = 50(243−F)−R, both, single;
  - Y: big, ker, dve 41 (V5), F×2;
  - Z: sec = 31(243−F)−R, F;
  - G×4 in `gram`×2 (centrirana Gramova vsota, nenicelni.py:88).
- **FORMS:** a in b sta prosta; w ≥ 0 preveri koda; m je minimum po 13 tipih, preveri ga koda. Meje energij (izotropne.py:89) so ista družina kot v `forme261`, za rang 4 s šibkejšim dodatkom 36[k=9] (e ≥ 2, veljavno).
- Na premici so največ 3 smeri I, ker ima ena od štirih odčitek S = 0 in torej ni I.

### obe_sredisci.py (podkorak 24)

Konstante, preverjene ročno.
- **E:** V, H in M.
- **N (vse pozitivne):**
  - xnd: L(d)−121, special = 27(20−L·B)+4(L−121), F, near a in b;
  - ynd: F, big (V3), single (V4);
  - znd: F×2; nd: G×4;
  - xnn: L(d)−121, F×2, a, b; ynn: F×2;
  - znn: upper = 30(243−F)−R, F, 2·61²+54·61−364·s·V;
  - nn: G×4.
- Veja NN je vsota dveh cen z zamenjanima vlogama na isti mreži.

## 3. Nova tabela točk 1–8

| Točka | Izid | Opomba |
|---|---|---|
| 1 momenta, C, prvi profil | POTRJENO | |
| 2 vrstni red 6–26 | POTRJENO | |
| 3 205 prepovedi, ostanek H,I,J,K | POTRJENO | |
| 4 podkoraki 20–24 | POTRJENO | koda prebrana do zadnje uteži; vrzeli pri h ≤ 90 ni |
| 5 §5 in 27–29 | POTRJENO | |
| 6 lokalne leme | glej spodaj | |
| 7 programi, potrdila | POTRJENO | |
| 8 predpostavke zunaj V1–V9 | ni novih | lokalne leme in katalogi; vse razen spodaj naštetih je preverjeno |

Točka 6:

| Del | Izid | Odvisno samo od `dalje.py`? |
|---|---|---|
| PARI (razcep po legah, formula mase, `possible`) | POTRJENO; Fourierjeva formula za m(z) neodvisno NEPREGLEDANO | ne |
| BLIZU (bloki, graf, dve orbiti) | POTRJENO (orbite zdaj neodvisno) | ne |
| PRESEK | POTRJENO | ne |
| RAZMIK – lema o treh premikih, `expensive` | POTRJENO | ne |
| RAZMIK – največ 22 poceni lukenj pri 17–21 izbrisih, največ 27 pri ≤16 | NEPREGLEDANO | **da** |
| ODBOJ (1), (2), filtri | POTRJENO ((1) vzorčno) | ne |
| ODBOJ (3) meja 33 | NEPREGLEDANO neodvisno (le ponovitev `odboj.py`) | ne |
| ISTI_OBJEKT (katalog 36.253) | POTRJENO, neodvisno | ne |
| SIDRO | POTRJENO | ne |
| katalogi 4 in 5 izbrisov, 150 označenih | POTRJENO, neodvisno | ne |
| katalog 6 izbrisov (10.968, `legasest`) | samo ponovljen, neodvisno NEPREGLEDANO | ne |

Od `dalje.py` (prek `gap` / `expensive`) so neposredno odvisni podkoraki 6 (prvih 73 prepovedi in `gap` pri vrsti D), 7, 8 (`expensive` v `dvojni261`), 9, 10 in 11 (razmik v `obe261.need`). Prek njihovih prepovedi so posredno odvisni tudi vsi poznejši podkoraki.

**Sodba o R:** napake nisem našel. Če `dalje.py` potrdi svoj izpis, ostaneta nepregledana samo meja 33 v ODBOJ (3) in katalog 10.968 za 6 izbrisov. Fourierjevo formulo za m(z) v PARI uporabljata `overi.py` (ponovljen brez napake, pri d ≤ 10 izbrisih v podkoraku 6) in `dalje.py`.
