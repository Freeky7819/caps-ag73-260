# Osi dveh 40-kap nad istim presekom

**Vhod.** [MODELI40](MODELI40.md) in [PORAVNAVE40](PORAVNAVE40.md). Za vsako predlogo X preberemo vse poravnane trojice (X,B,C), kjer |B| ≥ |C| in |X|+|B|+|C|=40. Pri izenačenju sta v podatkih oba vrstna reda. Vsaka taka trojica je slika dejanske 40-kape. Glavni [overitelj](osi40.py) v standardnem Pythonu ponovno izračuna vseh 913 tabel v [certifikatu](osi40.json), vključno s praznimi. Iz imenika astra zadošča

    python -I -S -B -X utf8 osi40.py

## Zakaj zadoščata dva seznama

Uporabimo koordinate (w,r,s) v F₃⁴ × F₃ × F₃. Presečni prostor ima r=s=0. Lega X v njem je določena do njegove afine grupe G. Za vsak g∈G in poljubna u,v∈F₃⁴ lahko hkrati uporabimo

    (w,r,s) ↦ (g(w) + ru + sv, r, s).

Na prvi osi deluje en strig, na drugi pa neodvisno drugi. Na obeh deluje **isti g**. Pri vsaki osi se poleg poravnave preseka s tem zajame vsaka izbira prenosa sosednjih nivojev. Afina preslikava, ki ohranja presek in oznake nivojev, je namreč na skupnem prostoru oblike g, vrednost na enem izbranem prečnem vektorju pa določi strig.

Pri p=|C|>0 razred osi po strigih zapišemo kot leksikografsko najmanjšo združitev urejenih seznamov C−c in B+c po c∈C. Najmanjša slika mora imeti 0 v prvem nepraznem delu. Pri p=0 uporabimo samo B−b po b∈B. Tako dobimo enoličen zapis vsakega razreda po strigih. Za vsako velikost p so zapisi v dveh seznamih.

* **L** vsebuje po enega predstavnika do delovanja G in strigov. Ob prvem zapisu iz nove orbite ga dodamo v L.
* **R** vsebuje vse slike teh predstavnikov pod G, ponovno normirane po strigih. Uporablja se tudi za prepoznavanje že videnih orbit.

Za vsak par osi lahko izberemo skupni g, ki prvo os spravi v L. Druga ostane v R. Zato za velikosti p,q zadošča L[p] × R[q]. Enako dobro pokrije pare L[q] × R[p] z zamenjavo koordinat r in s in s transpozicijo preostalih štirih celic. Morebitne ponovitve zaradi stabilizatorja prve osi nimajo vpliva na pokritje.

## Kontrolne vsote

| Velikost X | L | R |
|---:|---:|---:|
| 16 | 342.905 | 2.634.857 |
| 17 | 103.044 | 399.407 |
| 18 | 87.122 | 1.175.135 |
| 19 | 2.533 | 283.000 |
| 20 | 695 | 1.027.248 |
| **Skupaj** | **536.299** | **5.519.647** |

V [izpisu](rezultati/osi40.txt) je najprej ponovitev poravnav. Program primerja vsak posamezni par števil v vsaki tabeli ter SHA-256 celotnega zaporedja vhodov. Podatki za nadaljnjo geometrijo se generirajo iz točk, same velikosti L,R ne zadoščajo za sklep o dopolnitvah.
