# Trinajst meritev za prvi H pri 262 točkah

Nadaljevanje [spodnjega roba](ROB262.md). Predpostavke so H=(100,100,62), odsotnost večjih kritičnih profilov s prilagojenega seznama, oddaljenost obeh velikih slojev in P103. Profil (108,96,58) je dovoljen. Za oddaljenost obeh velikih slojev v vsaki taki smeri glej tudi [BB262](https://github.com/Freeky7819/vmes-lab/blob/c3c9f6a6065bed6125fb1097ab4211b823fbe571/ros/testi/X-20261219-kape-kompas/astra/BB262.md) in [H262](https://github.com/Freeky7819/vmes-lab/blob/de0e57df5753e9757f56e39b19efe399531625f2/ros/testi/X-20261219-kape-kompas/astra/H262.md). Izrek spodaj je nujni pogoj. Vseh H ne izključuje.

## Trditev

V skupnih šestih koordinatah imajo vrstice X,Y,Z težišča p,q,r. Naj bo S=p+q+r. V vsaki vrstici vzamemo kvadratno formo na prostoru normal. Na primer

    Qx(u) = Σ_{x∈X} u(x−p)²   v F₃.

Za vsako projektivno smer c v F₃³ vzamemo prvo neničelno koordinato 1 in oblikujemo Qc=c₁Qx+c₂Qy+c₃Qz. Tako imamo 13 meritev. Štejemo jih po c tudi tedaj, ko dve merita isto formo. Ničelna forma ima rang nič.

**Če je S nič, je vsaj ena od 13 form ranga največ 3. Če je S neničeln, je vsaj ena ranga največ 4.** Natančneje veljajo v isti smeri vsi ustrezni sklepi iz tabele.

| S | Če so vse ranga vsaj | Potem jih mora biti vsaj | z rangom do vključno |
|---|---:|---:|---:|
| nič | 1 | 2 | 3 |
| nič | 2 | 3 | 3 |
| nič | 3 | 9 | 3 |
| neničeln | 3 | 2 | 4 |
| neničeln | 4 | 4 | 4 |

Tako je pri S=0 edina možnost z vsemi rangi nad 2 ta, da ima vsaj devet meritev rang 3. Trditev velja za **vsako** tako H posebej. Nikjer ne seštevamo cen po različnih H.

## Kaj je skupno vsem pogledom

[Izračun](rang_h.py) uporablja isto mrežo in prvih 59 cen kot pri J v [ROB262](ROB262.md). Dodatni koordinati 59–60 sta ceni za največ en sloj z vsaj 42 točkami po OD98. Mesto 61 je prazno. Mesti 62–63 sta omejitvi za dva sloja s po 41 točkami iz [DVA_PARA](DVA_PARA.md).

Odčitek p na mreži je |X|(x₁−x₂) po modulu tri. Ker imata neničelna elementa kvadrat 1, se Qx prebere kot |X|−xₚ po modulu tri. Enako ravnamo za drugi dve vrstici. Odčitek S je vsota odčitkov treh težišč. Strig ali premik velikosti slojev prevede izhodišča združljivo, zato ničelnost odčitka S in vrednosti form ostanejo enake.

Skupna oznaka v eni od 364 smeri je (d,u) z d=[odčitek S je 0], u=(Qx,Qy,Qz) v tej smeri. Obstaja 54 možnosti. Pri S=0 je vseh 364 v d=1. Pri S≠0 jih je tam 121, preostalih 243 ima d=0. Tedaj je cena na mestu 7 enakost s povprečjem nič. Pri S=0 jo smemo uporabiti le z nenegativno utežjo.

## Preverljiva spodnja meja za skupno tabelo

Za vsako vrstico izreka je v programu tabela z(d,u) in seznam celoštevilskih uteži za lokalne cene. Preveriti je treba, da je vsota tabele po vseh smereh nenegativna. Za vsako c posebej izračunamo

    F_c(d,i) = Σ_{w v F₃³, c·w=i} z(d,w).

Za u,w enaka je vseh 13 vrednosti c·u=c·w. Pri različnih vektorjih jih je štiri. Sledi identiteta

    9 z(d,u) = Σ_c F_c(d,c·u) − 4 Σ_w z(d,w).

Torej seštevek leve strani dobimo samo iz 13 histogramov (d,Qc) in znanih števil d=0 in d=1. Vsak histogram mora opisovati eno formo in **njeno zožitev** na jedro odčitka S. Prvi trije števci pripadajo d=0, drugi trije d=1.

V lihi karakteristiki lahko vsako kvadratno formo diagonaliziramo. Dve nastopajoči dvojki nadomestimo z enicama, saj (x+y)²+(x−y)²=2x²+2y². Za vsak rang ostaneta največ dve diagonali. Pregledamo vse lege neničelne linearne funkcije pri S≠0, pri S=0 je jedro ves prostor. To ustvari vse možne posamezne histograme.

Za vrstico tabele naj bo m minimalni zahtevani rang, t zgornja meja ranga iz zadnjega stolpca plus 1, b število iz tretjega stolpca minus 1. Predpostavimo kvečjemu b izjem ranga pod t. Pri vsakem c vzamemo najmanjšo možno vsoto F_c za rang vsaj t. Izračunamo tudi izgubo, če zanj namesto tega dovolimo vse range od m. Odštejemo b največjih izgub. Tako dovolimo vsako izbiro izjem in celo med seboj neodvisne histograme. Skupna vsota na desni kljub temu ostane pozitivna.

## Ponovitev

Iz tega imenika s standardno knjižnico Pythona 3.10+ po preverbi vhodov iz [ROB262](ROB262.md).

```sh
python -B -X utf8 rang_h.py
```

[Izpis](rezultati/rang_h.txt) podaja spodnje meje za devetkratno vsoto tabele in obenem zgornje meje za celotno ceno posamezne mreže.

| S | m | t | b | Spodnja meja 9 Σz | Mreže | Največ na mreži |
|---|---:|---:|---:|---:|---:|---:|
| nič | 1 | 4 | 1 | 3.123 | 1.243.787 | −13.839.569 |
| nič | 2 | 4 | 2 | 2.826 | 1.243.787 | −3.965.265 |
| nič | 3 | 4 | 8 | 45 | 1.243.787 | −5.917.493 |
| neničeln | 3 | 5 | 1 | 2.790 | 3.731.281 | −10.187.366 |
| neničeln | 4 | 5 | 3 | 3.186 | 3.731.281 | −1.336.979 |

Vsaka lokalna cena ima po vseh smereh nenegativno uteženo vsoto. Tabela ima po predhodnem računu enako lastnost. Vsota obeh je na vsaki posamezni dovoljeni mreži strogo negativna, zato je predpostavka o kvečjemu b izjemah nemogoča. Pri S≠0 obravnavamo tudi mreže z ničelnim odčitkom S.
