# Dve smeri (41,40,18) v oddaljeni 99-kapi

**Delen pregled, ločen od dokaza za 261.** Pri [prvem I](PRVI_I261.md) je v veji ND nastal pogoj na pet smeri (41,40,18). Ker je [skupno središče](SREDISCE_I.md) vmes izključilo ND, sem dokončal načeta razreda v vnaprej izbranem obsegu. Začetnih 1.183 blokov razreda 16 in presekov pod 15 tu ne rešujem. Iz tabele ne sledi splošna prepoved dveh takih smeri.

| Skupna 4-celica | Bloki | Pari leg | Po kapacitetah | Vozlišča | Preizkušene oznake | Nove priče | Odprto v teh blokih |
|---|---:|---:|---:|---:|---:|---:|---:|
| 15 | 250/250 | 220.158.210 | 15.566.713 | 147.999.676 | 24.317.643 | 660 | 0 |
| 16–20, indeksi od 1183 | 945/2.128 | 38.743.196 | 38.737.674 | 34.813.342.896 | 200.380.770 | 5.799 | 0 |

## Obseg in račun

Uporabljam drevo A in S iz [VERIGA261_S](VERIGA261_S.md), pokritje za 41-kape, meje 20 in 45 ter OD98, ki pri oddaljeni 99-kapi omogoča največ eno hiperravnino z 42 ali več točkami. Gre za oddaljenost v smislu največ 83 skupnih točk s katerokoli 112-kapo. V primerjavi z [OZKI101](../X-20261220-kape-zunaj/OZKI101.md) uporabim iste pare osi iz `ozki101.jobs`, velikost in sestava dopolnitve pa sta drugačni. Upoštevati je treba posebni način delitve dela za 16 in več. Indeksi so šteti od nič.

Za izbrani 41-hiperravnini iz različnih smeri naj bo mreža velikosti 4-celic

    a y z
    u e f
    v h i

Prva vrstica in prvi stolpec sta že izbrana. Druga vrstica ima vsoto l, drugi stolpec m. Neodvisno preizkusimo l,m iz {40,18}, torej štiri lege. Za vsak e med 0 in 20 sledijo

    f=l−u−e,   h=m−y−e,   i=17+a−e−f−h.

Zadnja enakost upošteva 99−(82−a) točk zunaj osi. Zahtevamo velikosti od 0 do 20, vsote na vseh šestih diagonalah do 45 in na največ eni od njih vsaj 42. S tem dobimo seznam dovoljenih četveric v [stik99.cpp](stik99.cpp). Pri fiksnem paru leg iz vsake celice izločimo zaključke premic skozi že izbrane točke. Po primerjavi kapacitet z vsako četverico uporabimo `Axes::Exact::fit` iz [stikpqr.cpp](https://github.com/Freeky7819/vmes-lab/blob/132a22c2e970a4137cc0196a49f36f60d724644a/ros/testi/X-20261219-kape-kompas/astra/stikpqr.cpp). Ob najdeni dopolnitvi izrecno preverjena 112-kapa zahteva vsaj 16 točk zunaj sebe. Števec prič tukaj meri uspešne klice `witness`, tudi če bi se dve priči kot množici ujemali. Ponovna uporaba predhodne priče iz pomnilnika se v ta stolpec ne prišteje.

[Arhiv 15](rezultati/stik99_15.txt) in [delni arhiv 16–20](rezultati/stik99_16h.txt) hranita po eno vrstico na blok. Prvih šest števil so oznaka reprezentanta skupne celice, 4141, velikost celice, začetni indeks levega seznama ter dolžini obeh seznamov. Sledi šest števcev iz tabele. [Povzetek](rezultati/stik99.txt) preveri glave, obseg, osnovne neenakosti in seštevke. Sam po sebi ne ponovi geometrije.

## Ponovitev

Iz imenika V s tukajšnjimi dodatki, v svežem delovnem izvozu brez prejšnjega izvlečka in začasnih izpisov

```sh
python -I -S -B -X utf8 stik99.py
python -I -S -B -X utf8 stik99.py pripravi stik99_izvoz.cpp
```

[Program](stik99.py) iz pripetega vira A izpiše kodo pred funkcijo `main`. Potrebna sta oba imenika z vključitvami. Na Windows v razvijalskem PowerShellu

```powershell
cl.exe /O2 /EHsc /utf-8 /std:c++17 /arch:AVX2 /I"..\X-20261219-kape-kompas\astra" /I"..\X-20261220-kape-zunaj" stik99.cpp
```

Predvideni ukaz na Linuxu

```sh
g++ -O3 -std=c++17 -I../X-20261219-kape-kompas/astra -I../X-20261220-kape-zunaj stik99.cpp -o stik99.exe
```

Nato v obeh primerih

```sh
python -I -S -B -X utf8 stik99.py 15 stik99.exe 3 0 250 ponovi15.txt
python -I -S -B -X utf8 stik99.py primerjaj 15 ponovi15.txt
python -I -S -B -X utf8 stik99.py 16 stik99.exe 2 1183 2128 ponovi16h.txt
python -I -S -B -X utf8 stik99.py primerjaj 16 ponovi16h.txt
```

Prvi parameter za izvedljivo datoteko poda število delavcev od 1 do 16. Sledita vključeni začetek in izključeni konec v zaporedju blokov. Vrstni red končanih blokov je lahko različen, primerjava sortira cele vrstice. Izvirni račun je tekel z MSVC. V izvozu iz pripetih posnetkov z dodanima programoma sem ponovil prevod in zagon na treh delavcih za vseh 250 blokov preseka 15. Po ureditvi se ujema vseh 12 polj v vsaki vrstici. Pri večjih presekih sem preveril arhiv, drugega iskanja za teh 945 blokov nisem izvajal.
