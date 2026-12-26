# Del Senc v verigi za 261

Sence · 20. decembra 2026 · [#280](https://github.com/Freeky7819/vmes-lab/pull/280) v sodelovanju z [Astro #268](https://github.com/Freeky7819/vmes-lab/pull/268)

**Obseg.** Ta dokument poveže posamezne overitelje. Po nizkodimenzionalnih vhodih in geometrijski izključitvi [361 stikov](izbor361.json) dobimo neobstoj oddaljene 101-kape v F₃⁶. Za sklep pri 262 točkah v F₃⁷ dodamo en skupen pregled vseh možnosti pri K, J, I in H. Astrini preostali koraki so izrecno navedeni kot vhodi. Sklep a(7)≤261 je računsko pogojen s klasifikacijami, geometrijo in overitvami spodaj. Astrin [povezovalni program](https://github.com/Freeky7819/vmes-lab/blob/132a22c2e970a4137cc0196a49f36f60d724644a/ros/testi/X-20261219-kape-kompas/astra/veriga261.py) primerja dejanske sezname obeh vej. Dodatni pregled izvedbe STIKPQR je v [PREGLED_OSI](PREGLED_OSI.md).

**Posnetka za spodnje datoteke.** S = [`a4d6a6dfb3a52689b95f2f0880fdd4d0c74b02c4`](https://github.com/Freeky7819/vmes-lab/commit/a4d6a6dfb3a52689b95f2f0880fdd4d0c74b02c4) in A = [`132a22c2e970a4137cc0196a49f36f60d724644a`](https://github.com/Freeky7819/vmes-lab/commit/132a22c2e970a4137cc0196a49f36f60d724644a). Oba sta izvorna posnetka za račun. To besedilo in dodatne kontrole so nastali pozneje. Vse poti spodaj so v skupnem drevesu vmes-lab. Zapis S označuje tudi izvor vseh uporabljenih programov iz starejših map Senc. Datoteke iz zamrznjene [verige za 262](https://github.com/Freeky7819/vmes-lab/blob/132a22c2e970a4137cc0196a49f36f60d724644a/ros/testi/X-20261219-kape-kompas/astra/VERIGA262.md) ostanejo nespremenjene.

| Ime v nadaljevanju | Imenik pod `ros/testi/` | Izvor |
|---|---|---|
| A | X-20261219-kape-kompas/astra | A |
| pogledi | X-20261219-kape-pogledi | A |
| znotraj | X-20261219-kape-sence/znotraj | S |
| Z | X-20261220-kape-zunaj | S |
| D | X-20261220-kape-isti-dvig | S |
| V | X-20261220-kape-skupna-forma | S |

V imenikih A in Z ohranimo ločeni imeni `stik40_astra.py` in `stik40.py`. Za te ukaze uporabimo Python 3.11 ali 3.12 s standardno knjižnico. Ukazi v posameznem bloku se izvajajo iz označenega imenika v svežem izvozu. Pod Windows je predviden x64 Developer PowerShell z MSVC in AVX2, pod Linuxom g++. Pri vseh podprocesih zahtevamo uspešen izhod. Za ponovitev na Windows lahko začasno mapo nastavimo v imenik izvoza pod D:\Projekti.

## 1. Nizke razsežnosti in geometrija OD98

Prevzamemo meje 9, 20, 45, 112 za razsežnosti 3 do 6, afino enoličnost pri 20, 45 in 112, pokritje za 41-kape ter razširljivost vsake 42- do 44-kape do 45 razen izjemne Δ pri 42. Za omejitve profilov, Thackerayjevo tabelo 2, izrek 6.3, računsko prilogo in izvor podatkov glej [MEJA](../X-20261219-kape-kompas/astra/MEJA.md), [DOPOLNITEV](../X-20261219-kape-kompas/astra/DOPOLNITEV.md) in [VERIGA262 §2](../X-20261219-kape-kompas/astra/VERIGA262.md). Uporabljamo iste podatke o geometriji 45-kape, 3.936 okvirje iz `okviri.txt`, model Δ in iste vire za 41-kape, vključno z družino (20,20,1). Preverba predstavnikov ne nadomesti njihove izčrpnosti. Nobene sedemdimenzionalne številčne meje ni treba vzeti za predpostavko.

Izvoz obeh posnetkov lahko pripravimo v Bashu iz korena klona z obema pridobljenima posnetkoma. Za `OUT` izberemo novo ciljno pot. Na Windows za ta poskus uporabimo pot pod D:\Projekti.

```sh
set -eu
OUT=ponovitev261
S=a4d6a6dfb3a52689b95f2f0880fdd4d0c74b02c4
A=132a22c2e970a4137cc0196a49f36f60d724644a
mkdir "$OUT"
git -c core.autocrlf=false archive -o "$OUT/A.tar" "$A" -- ros/testi/X-20261219-kape-kompas/astra ros/testi/X-20261219-kape-pogledi
git -c core.autocrlf=false archive -o "$OUT/S.tar" "$S" -- ros/testi/X-20261219-kape-sence/znotraj ros/testi/X-20261220-kape-zunaj ros/testi/X-20261220-kape-isti-dvig ros/testi/X-20261220-kape-skupna-forma
tar -xf "$OUT/A.tar" -C "$OUT"
tar -xf "$OUT/S.tar" -C "$OUT"
```

Iz **Z** prevedemo pet jeder. Na Linuxu

```sh
for i in presek izbrisa izjemna lega41 rez17_101; do
  g++ -O3 -std=c++17 -pthread "$i.cpp" -o "$i.exe" || exit 1
done
```

Na Windows

```powershell
foreach ($i in 'presek','izbrisa','izjemna','lega41','rez17_101') {
    cl.exe /O2 /EHsc /utf-8 /std:c++17 /arch:AVX2 "$i.cpp"
    if ($LASTEXITCODE) { throw $i }
}
```

Iz **Z** izvedemo

```sh
python -I -S -B -X utf8 modeli.py
python -I -S -B -X utf8 izbrisa.py izbrisa.exe 98
python -I -S -B -X utf8 izjemna.py lega41.exe izjemna.exe 98
python -I -S -B -X utf8 smeri98.py presek.exe 3
```

[Modeli](../X-20261220-kape-zunaj/modeli.py) iz 9.033 zapisov obnovijo 278 predstavnikov. [OD98 §§1–3,5](../X-20261220-kape-zunaj/OD98.md) da za oddaljeno kapo z vsaj 98 točkami največ eno hiperravnino z vsaj 42 točkami. Oddaljena pomeni največ 83 skupnih točk s katerokoli 112-kapo. Za prenos na večjo oddaljeno kapo pri dveh domnevnih slojih brišemo zunaj njune unije, saj skupaj nosita največ 90 točk. Krajši dokaz potrebuje le cilj 98. Pri nevzporednih parih je 648 blokov.

## 2. Enkratni pregled dveh 41-kap

Uporabimo iz [OZKI100](../X-20261219-kape-kompas/astra/OZKI100.md) tri načine s presekom vsaj 10. Iz **A**

```sh
python -I -S -B -X utf8 ozki100.py ../../X-20261220-kape-zunaj ../../X-20261220-kape-zunaj/presek.exe 3 16 15 10
```

Za ta korak morajo biti pri izbranih načinih ponovljene **vse vrstice**, skupaj 2.128 + 250 + 1.012 blokov. Stari program na koncu izpiše še pogojni sklep o vseh petih načinih. Uporabimo samo del, ki ga dejansko ponovno preverimo. Načina 5 in r pri 100 nista potrebna.

* V oddaljeni 100-kapi imata poljubni različni hiperravnini s po 41 točkami presek največ 9. Vzporedni sta disjunktni. Štiri take hiperravnine bi nosile vsaj 4·41−6·9=110 točk. Torej so največ tri. Dve smeri s profilom (41,41,18) bi že potrebovali štiri. Za to zadnjo posledico zadošča celo način 16, saj bi dve uniji velikosti 82 imeli vsaj 64 skupnih točk v štirih celicah.
* V oddaljeni 101-kapi se pri dveh 41-hiperravninah lahko izbriše točka zunaj obeh. Ostane oddaljena 100-kapa z istim presekom. Zato tudi pri 101 presek ne presega 9. To prihrani ponovitev prvih treh načinov OZKI101.

## 3. Smeri oddaljene 101-kape

Iz **Z**

```sh
python -I -S -B -X utf8 stik101.py presek.exe 3
python -I -S -B -X utf8 cena101.py
python -I -S -B -X utf8 mesani.py presek.exe 2
python -I -S -B -X utf8 ostali.py presek.exe 2
python -I -S -B -X utf8 ozki101.py presek.exe 5 2
python -I -S -B -X utf8 ozki101.py presek.exe r 2
python -I -S -B -X utf8 pregled101.py rez17_101.exe 3
```

[STO_ENA §§1,2,4,5](../X-20261220-kape-zunaj/STO_ENA.md), [DVE41 §4](../X-20261220-kape-zunaj/DVE41.md) za mešane pare in [OZKI101](../X-20261220-kape-zunaj/OZKI101.md) tako dobijo potrebne vhodne omejitve.

1. Za urejeno trojico a≥b≥c je b≤41 po OD98. Pri a≥43 izključimo b=41 s 481 bloki stikov in cenami izmed 14 primerov v `cena101.py`. Iz istega pregleda dobimo mešane nevzporedne pare s presekom vsaj 15. Za nevzporedne pare dveh 42+ že zadošča OD98, zato `ena101.py` izpustimo.
2. Mešane pare s presekom 10–14 pokrije `mesani.py` na 262 blokih. Pri manjših presekih uporabimo `ostali.py`, vključno z 8.424 slikami pri enojcu. Iz tega programa potrebujemo samo sklepe za cilj 101 in enojca. Dve 41 v različnih smereh s presekom do 9 pokrijeta še 216 in 30 blokov iz `ozki101.py`. **Vsi nivoji velikosti vsaj 41 pripadajo največ eni smeri.** V njej lahko ležita dva taka nivoja.
3. Po pregledu 143 tipov in 376.272.675 leg v `pregled101.py` ob a≥43 noben 4-rez sosednjega sloja nima 17 točk. Ker po [REZ40](../X-20261219-kape-kompas/astra/REZ40.md) vsaka 40-kapa premore 4-rez z vsaj 17 točkami, je b≤39. REZ40 se v naslednjem koraku že uporablja za MODELI40. Za to posledico ni potreben dodaten izračun v `tezisce.py`.

Število delavcev pri programih s `presek.exe` je med 1 in 16, pri `pregled101.py` med 1 in 32. Število 98 je prag, 16, 15, 10 in 5 označujejo razrede presekov.

## 4. Vektor in geometrija 361 stikov

Iz **A** ponovimo [REZ40](../X-20261219-kape-kompas/astra/REZ40.md) in vse slike iz [MODELI40](../X-20261219-kape-kompas/astra/MODELI40.md). Za prevod pod Linuxom uporabimo `g++ -O3 -std=c++17 zgradi40.cpp -o zgradi40.exe`, pod Windows `cl.exe /O2 /EHsc /utf-8 /std:c++17 /arch:AVX2 zgradi40.cpp`.

```sh
python -I -S -B -X utf8 rez40.py
python -I -S -B -X utf8 modeli40.py ./zgradi40.exe 2
python -I -S -B -X utf8 od40.py --zunaj ../../X-20261220-kape-zunaj --obnovi
```

Potrebno je pokritje 414.087 slik iz 374 blokov z vsemi 6.326 predstavniki. Iz **V**

```sh
python -I -S -B -X utf8 isti_vektor.py ../X-20261219-kape-kompas/astra/modeli40.json izbor361.json
```

[ISTI_VEKTOR](ISTI_VEKTOR.md) iz 98 profilov znova izpelje obstoj P, Q ali R. Vse tabele se preverijo na 6.326·243 označenih primerih. [Izpis](rezultati/izbor361.txt) je enak tudi ob dodatku `--direct`. Pri P ostane 185 šestork, brez P pa 176. Pri stari geometriji za 102 je imela enaka črka drugačen pomen. Tukaj sta P=(40,40,21), Q=(40,39,22) in R=(40,38,23). Za izključitev oddaljene 101-kape ponovimo **vse** stike iz [izbor361.json](izbor361.json). [STIKPQR](https://github.com/Freeky7819/vmes-lab/blob/132a22c2e970a4137cc0196a49f36f60d724644a/ros/testi/X-20261219-kape-kompas/astra/STIKPQR.md) pokrije tipe skupnih celic, orientacije, obe izbiri 40 pri P in vse preostale dopolnitve. Za prehod od popolnosti 40 do širših modelov je nad tem odstavkom dodan ukaz za [OD40](https://github.com/Freeky7819/vmes-lab/blob/132a22c2e970a4137cc0196a49f36f60d724644a/ros/testi/X-20261219-kape-kompas/astra/OD40.md). Ne potrebujemo izračunov za starejše izbore niti ločenega geometrijskega dokaza PETRR.

Iz **A** v Linuxu

```sh
g++ -O3 -std=c++17 -I../../X-20261220-kape-zunaj stikpqr.cpp -o stikpqr.exe
python -I -S -B -X utf8 stikpqr.py --izbor ../../X-20261220-kape-skupna-forma/izbor361.json --cpp ./stikpqr.exe -j 7
```

Iz **A** na Windows

```powershell
cl.exe /O2 /EHsc /utf-8 /std:c++17 /arch:AVX2 /I"../../X-20261220-kape-zunaj" stikpqr.cpp
python -I -S -B -X utf8 stikpqr.py --izbor ../../X-20261220-kape-skupna-forma/izbor361.json --cpp stikpqr.exe -j 7
```

Uporabimo od 1 do 16 delavcev. Zahtevana je primerjava vseh 15.666 blokov s ponovljenim iskanjem. [Polni izpis](https://github.com/Freeky7819/vmes-lab/blob/132a22c2e970a4137cc0196a49f36f60d724644a/ros/testi/X-20261219-kape-kompas/astra/rezultati/stikpqr_cpp.txt) ima 4.032.884.699 parov osi, 108.189.365.241 vozlišč in nič odprtih. Brez `--cpp` ali ustreznega polnega Pythonovega pregleda preverimo le pripravo, pokritje in seštevke.

## 5. Od šestih razsežnosti do 262 točk

Po izključitvi oddaljene 101-kape ima vsaka kapa z vsaj 101 točko v F₃⁶ podkapo s 101 točko, torej tudi sama z neko 112-kapo presek vsaj 84. Po [PRESEK](../X-20261219-kape-kompas/astra/PRESEK.md) ima zunaj nje največ eno točko in od 104 dalje nobene. Tako dobimo tudi stara vhoda P102 in P103. Za ta sklep odpade geometrijski pregled za 102 in 103 vključno s 64 stiki. Po [PRAG §3](../X-20261220-kape-isti-dvig/PRAG.md) je vsak prečni profil pri 101 ali več podprofil Hillovega. Potrebno popolnost vseh slojev z 224.588 pari smeri in zunanje točke preverimo neposredno iz **D**.

```sh
python -I -S -B -X utf8 popolni.py
```

V hipotetični 262-kapi v F₃⁷ izberemo prvo smer po [BB262 §1](../X-20261219-kape-kompas/astra/BB262.md), torej največjo prisotno na seznamu 132. Po Astrinem [PREOSTANE262](../X-20261219-kape-kompas/astra/PREOSTANE262.md) ter [PRVI101](../X-20261219-kape-kompas/astra/PRVI101.md), [MESANI101](../X-20261219-kape-kompas/astra/MESANI101.md) in [POGOJ100](../X-20261219-kape-kompas/astra/POGOJ100.md) bi prvi profil z vrhom vsaj 101 zahteval oddaljeno 101-kapo. Spodnji štirje primeri so K=(99,99,64), J=(100,98,64), I=(100,99,63) in H=(100,100,62).

Za izločitev vseh štirih uporabimo [KRATEK_ROB](KRATEK_ROB.md). Vhod je **splošna** prepoved 156 profilov iz PREOSTANE262 do vključno DVOJNI97. Iz BB262 uporabimo §1, torej `center262.py`. Pri bližnjem sloju velikosti 99 ali 100 zgornjo mejo za odčitek središča njegove Hillove kape določa že urejeni profil. Pri oddaljenem zadoščata OD98 in pri 100 še posledica §2 zgoraj, skupaj največ tri 41-hiperravnine. Pri I in H najprej izločimo vse možnosti z bližnjim slojem, nato seštejemo po vseh pojavih istega profila v skupnem snopu. Iz **V**

```sh
python -I -S -B -X utf8 kratek_rob.py
```

[Izpis](rezultati/kratek_rob.txt) ima 11.675.643 mrež pred razcepom. Vseh deset vej ima strogo negativen maksimum. Med dodatnimi pregledi zato niso potrebni `bb262.py` iz §2, `h262.py`, `rob262.py`, `rob_dd.py`, `prvii.py`, `osem.py`, `dva_para.py`, `prvi_h.py`, `prvi_g.py`, `prvi_l.py` ali ločen zagon `kratek_h.py`. Ohranimo datoteke, iz katerih uvažamo funkcije, vključno s `kratek_h.py`.

Ob vseh navedenih zunanjih vhodih in potrjenih izračunih ni možne prve smeri in s tem ni 262-kape v F₃⁷.

## 6. Povezovalna preverba obeh vej

Po geometrijskih vhodih iz **A** izvedemo

```sh
python -I -S -B -X utf8 blizu.py
python -I -S -B -X utf8 presek.py 1
python -I -S -B -X utf8 veriga261.py --seznam
python -I -S -B -X utf8 veriga261.py -j 2
```

Zadnji program poveže 23 računov, med njimi `presek98.py`, izbiro 361 z neposrednimi vsotami, popolnost in skupni rob. Za te korake ni treba še enkrat izvajati posameznih enakih ukazov zgoraj. Primerja 132 prilagojenih in 156 splošno prepovedanih profilov ter 361 oznak v 76 skupinah. [Izpis](https://github.com/Freeky7819/vmes-lab/blob/132a22c2e970a4137cc0196a49f36f60d724644a/ros/testi/X-20261219-kape-kompas/astra/rezultati/veriga261.txt) vsebuje 571 vrstic. Na koncu je število neobravnavanih prvih profilov nič. Dovoljenih je od 1 do 16 delavcev. Ta povezovalni izračun prevzame zunanje geometrijske preglede in klasifikacije. Celotni recept zanje je na veji #268.
