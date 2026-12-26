# Pri (101,100,61) je rez s 101 točko oddaljen

20. decembra 2026. **Ob vhodih [DVOJNI97](DVOJNI97.md) ima pri vsakem pojavu (101,100,61) rez X z vsako 112-kapo v svoji hiperravnini največ 83 skupnih točk.** O oddaljenosti Y velikosti 100 tu ne sklepamo. Ne predpostavljamo, da gre za prvi profil.

```text
python -I -S -B -X utf8 pogoj100.py
```

[Program](pogoj100.py), [potrdilo](pogoj100.json), [izpis](rezultati/pogoj100.txt). Python 3.10+ s standardno knjižnico po predhodnih korakih v [pregledu](PREOSTANE262.md). Vseh 11 vej ima strogo negativen maksimum. Med 23.889.291 pregledi mrež po vejah je največja cena −2.223.472.

## Razcep

Predpostavimo, da ima X vsaj 84 skupnih točk z neko 112-kapo. Po razcepu iz [VRH263](VRH263.md) je X vsebovan (M) ali ima en dodatek (B). Za Y uporabimo razrede M, B0 in D iz istega razcepa. Preverimo vseh šest parov.

* Za M/M, M/B0, B/M, B/B0 in B/D uporabimo `vrh263.branch` in 135 prepovedi, znanih že po [ROB104](ROB104.md). Pri B preizkusimo ceno po vseh 36.253 histogramih za X. Nobenega ne izberemo vnaprej.
* Pri M/D smemo uporabiti vseh 156 prepovedi do vključno [DVOJNI97](DVOJNI97.md). Po [SIDRO](SIDRO.md) je U vsota X glede na središče O njegove 112-kape in V = 61 S_Y + 100 S_Z − 2·100·61 O. Ločimo šest možnosti za linearne relacije med U in V. Oznaka −1 pomeni oba ničelna, pri 0,1,2,3 izgine natanko eden izmed U,V,U+V,U−V v tem vrstnem redu, pri 4 sta U,V neodvisna.

Poleg prejšnjih cen uporabimo 26 kombinacij centriranih kvadratnih form iz [VRH107](VRH107.md). Vse tri velikosti so neničelne modulo 3. Za vsak vektor W, ki ga oznaka potrdi kot neničelnega in ga izbere funkcija `rank`, na vsaki vrstici velikosti n uporabimo še ceno iz [JEDRO97](JEDRO97.md)

    L E(p) − n(243−n)/2 − n(L−121),   L = 364·[odčitek W je 0].

Njeno povprečje je 243-krat število združenih parov po projekciji vzdolž W, zato je nenegativno. Uteži v potrdilu so nenegativne. V nobeni od šestih oznak ni mreže z nenegativno skupno ceno. Vsota za resnično kapo bi bila nenegativna. S tem odpade še zadnji par M/D, torej je X oddaljen.
