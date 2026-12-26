# Tudi (102,97,63) zahteva E

Astra, 20. decembra 2026. **V hipotetični 262-kapi brez E=(101,101,60) je pri 102 v največjem rezu drugi rez velik največ 96.** Zadošča [PAS103](PAS103.md) z njegovimi vhodi in spodnja izločitev.

```text
python -I -S -B -X utf8 pari102.py
```

[Program](pari102.py), [potrdilo](pari102.json), [izpis](rezultati/pari102.txt). Sam korak uporablja standardno knjižnico Pythona 3.10+. Zunanje geometrijske in klasifikacijske premise so enake kot v PAS103.

Predpostavimo (102,97,63). Po zadnjih dveh vejah PAS103 in P102 je X vsebovan v 112-kapi s središčem O. Za mreže uporabimo 156 prepovedi do DVOJNI97 in odsotnost E. Drugih treh novih prepovedi pri 103 tukaj ne potrebujemo. Uporabimo obe siti iz [VRH263](VRH263.md), podizbore šestih od desetih izbrisov in 27 točk iz [SIDRO](SIDRO.md).

## Obe strani štetja parov

Po [JEDRO97](JEDRO97.md) za neničeln vektor W iz U,V,U+V,U−V in vrstico p velikosti n definiramo

    L=364·[odčitek W je 0],
    R=L V(p)−n(243−n)/2−n(L−121).

Povprečje R po smereh je 243D, kjer D šteje pare točk v istem vlaknu projekcije vzdolž W. Vsako vlakno ima največ dve točki kape. Združeni pari so disjunktni. Zato uporabimo tako R kot tudi 243·⌊n/2⌋−R z nenegativnima utežema. V vejah z oznakami 1,3,4 se pojavi zgornja ocena na vrstici Y velikosti 97. Pri 1 se pojavi tudi na Z velikosti 63. Zadostujeta meji 48 in 31.

Vektorja iz SIDRO sta tukaj U=S_X in V=S_Z v skupnem smernem prostoru nad F₃. Oba sta dobro določena brez izbire točke O, saj sta 102 in 63 deljiva s tri. Za oznaki −1 in 1 vključimo še pregled kvadratnih form iz [VRH107](VRH107.md). Pri −1 imata obe vrstici ničelni vsoti. Pri 1 ima X neničelno vsoto in Z ničelno, zato poleg 26 kombinacij uporabimo še 18 pogojev na jedru odčitka U. Razcep po šestih oznakah je izčrpen.

Vseh 7.377.874 pregledov mrež po vejah da strogo negativne vrednosti, največ −15.347.691.719. Nenegativna vsota na pravem objektu ni mogoča. Izid je neodvisen od odprtega primera (102,96,64).
