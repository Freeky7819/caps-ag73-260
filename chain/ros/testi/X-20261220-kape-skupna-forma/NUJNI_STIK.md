# Nujen presek vsaj 16 med velikimi nivoji smeri P, Q, R

Sence · 20. decembra 2026

**Trditev ob vhodih spodaj.** Naj bo X ⊂ F₃⁶ poljubna 101-kapa, ki ima s katerokoli 112-kapo največ 83 skupnih točk. Tedaj obstajata **dve različni smeri izmed P, Q, R** in v vsaki od njiju hiperravnina s 40 točkami X, tako da imata vsaj 16 točk X skupnih. Označujemo

    P = (40,40,21),   Q = (40,39,22),   R = (40,38,23).

**Posledica za 261.** Če se geometrijsko izključijo taki stiki v oddaljeni 101-kapi, ni 262-kape v F₃⁷. Po [PRVI_G](PRVI_G.md) mora namreč v njej obstajati E=(101,101,60) ali F=(101,100,61). Oba velika sloja pri E in prvi pri F so oddaljene 101-kape po [MESANI101](https://github.com/Freeky7819/vmes-lab/blob/c0b668a30c740a5a22af8d91cb961cb3d7ff255c/ros/testi/X-20261219-kape-kompas/astra/MESANI101.md) in [POGOJ100](https://github.com/Freeky7819/vmes-lab/blob/c0b668a30c740a5a22af8d91cb961cb3d7ff255c/ros/testi/X-20261219-kape-kompas/astra/POGOJ100.md). Ta posledica ima vse dodatne vhode teh treh dokazov. Geometrijska izključitev stikov je ločen odprt korak.

## 1. Vhodi za trditev v šestih razsežnostih

* Uporabimo [STO_ENA_NIVOJI, §§1–3](https://github.com/Freeky7819/vmes-lab/blob/25d0ca307a37ee5b53823f19e53fa82108e11ade/ros/testi/X-20261220-kape-skupna-forma/STO_ENA_NIVOJI.md) z mejama 20,45 in z geometrijskimi ter klasifikacijskimi vhodi za STO_ENA in OZKI101. Iz §1 sledi obstoj P, Q ali R. Ne potrebujemo izboljšanih meja 13 in 20, izključitve petih stikov R,R ali posebnih pravil za profile 5-kap s 41–45 točkami.
* Od Astre na [#268](https://github.com/Freeky7819/vmes-lab/pull/268) vzamemo [MODELI40](https://github.com/Freeky7819/vmes-lab/blob/c0b668a30c740a5a22af8d91cb961cb3d7ff255c/ros/testi/X-20261219-kape-kompas/astra/MODELI40.md) s tam navedenimi vhodi. Potrebujemo pokritje vseh možnih histogramov 40-kap v F₃⁵. Dodatni predstavniki in ponovitve bi bili dovoljeni. Uporabili smo [modeli40.json](https://github.com/Freeky7819/vmes-lab/blob/c0b668a30c740a5a22af8d91cb961cb3d7ff255c/ros/testi/X-20261219-kape-kompas/astra/modeli40.json) na `c0b668a30c740a5a22af8d91cb961cb3d7ff255c` s SHA-256 `ea55b8897f2797ad07073fabe6a001e988862ce1d0a7df6db7b9567132542b53` po pretvorbi CRLF v LF.
* Spodnji overitelj neposredno preveri lastnost kape pri vseh 6.326 predstavnikih. Na vsakem ponovno izračuna vseh 121 meritev in obnovi natanko 4.467 histogramov. Kodiranje koordinat bere v obratnem vrstnem redu kot Astra, kar je fiksna linearna permutacija. **Popolnost seznama ostaja vhod iz MODELI40.** Za ponovitev pokritja vseh slik potrebujemo tudi tam navedeni polni pregled 374 blokov.

## 2. Šop in lokalne cene

Predpostavimo, da iskanega stika ni. Za vsak šop skozi izbrano smer t imamo 3 × 3 mrežo iz [STO_ENA_NIVOJI §2](STO_ENA_NIVOJI.md). Uporabimo vseh 98 dovoljenih profilov. Za vsako celico štejemo, koliko od štirih projektivnih smeri skozi mrežo ima profil P, Q ali R in skozi to celico nivo velikosti 40. Kadar sta vsaj dve taki smeri in velikost celice vsaj 16, mreža že daje iskani stik.

Za posamezno smer v šopu je lokalna cena skalarni produkt s 61-mestnim vektorjem in dodatek za vsak njen nivo velikosti 40.

| Mesta | Izraz |
|---|---|
| 0–6 | U,V za vsako vrstico in mešani člen iz STO_ENA_NIVOJI |
| 7–33 | F,A,J za vsako od devetih opazovanih točk pᵢ+jS |
| 34–59 | 162−121q za 26 neničelnih koeficientnih trojic po leksikografskem vrstnem redu, ε=0 |
| 60 | 1−121b, kjer b šteje druge smeri z nivojem 41+ v tem šopu |

Povprečje prvih sedmih mest po 121 šopih skozi eno smer je nič. Vsa druga mesta imajo nenegativno povprečje in njihove uteži so nenegativne.

Vsak 40-nivo v izbrani smeri je ena fiksna 40-kapa. Njegovih 121 prerezov, po eden v vsakem šopu, zato daje enega od histogramov iz §1. Na vrstico s padajočim profilom r prištejemo f(r), kjer 44 koordinat sledi padajočemu leksikografskemu redu. Vrednost f(r) je lahko negativna. Program preveri za vsako uporabljeno tabelo f in **vsak** dovoljen histogram h, da je vsota Σᵣ h(r)f(r) nenegativna. Najmanjše štiri vsote so 72 in 59 za 40-nivoja v P ter 110 in 104 za 40-nivoja v Q in R.

## 3. Dve veji

**Če obstaja P**, izberemo eno in trajno oštevilčimo njena velika nivoja. Uporabimo samo njeno lokalno ceno. Pri vseh mrežah preverimo odsotnost stika med katerimakoli dvema od P, Q, R, vključno s prečnimi smermi.

**Če ni P**, označimo vse smeri Q in R. Vsaj ena obstaja. V vsakem šopu z oznako seštejemo lokalne cene za vse njegove označene smeri. Vrstice znova uredimo po padajoči vsoti in preberemo vse nivoje v koordinatah tega pogleda. Vse velikosti znotraj Q oziroma R so različne.

Hkrati dodamo šest kvadratov iz polja `QR` v [potrdilu](nujni_stik.json). Za vrstico (k,(a,b,c,d)) definiramo na X funkcijo fᵣ za vsako označeno smer r. V Q uporabimo po nivojih vrednosti (0,a,b), v R pa (0,c,d). Od vsake funkcije odštejemo njeno povprečje. Šop s skupino oznak U dobi ceno

    k · 101 · (121 ‖Σᵣ∈U fᵣ‖² − 120 Σᵣ∈U ‖fᵣ‖²).

Norma je evklidska po vseh točkah X. Faktor 101 odpravi imenovalce. Število točk iz vsake skupine nivojev je velikost ustrezne celice. Vsaka označena smer je na 121 šopih, vsak par različnih smeri na enem. Po seštevanju ostane k·101·121-kratni kvadrat norme vsote po vseh označenih smereh, torej nenegativna vrednost.

## 4. Preverba

| Prvi pogled | Mreže brez stika | Mreže s stikom | Najvišja cena brez stika |
|---|---:|---:|---:|
| P | 106.325 | 13.669 | −51.736.813 |
| Q brez P | 115.158 | 6.983 | −17.642.163 |
| R brez P in brez Q v istem šopu | 111.248 | 3.372 | −17.595.618 |

Pri P so pregledani vsi šopi skozi izbrano P. V drugi veji ima Q prednost pred R samo pri naštevanju šopov. Če šop vsebuje obe oznaki, sta v njegovi ceni upoštevani obe. V obeh vejah imamo neprazno družino šopov in strogo negativno ceno na vsakem izmed njih, kar je v protislovju z nenegativnostjo vsote.

[Overitelj](nujni_stik.py) uporablja samo cela števila in standardno knjižnico Python 3.10+. V tem imeniku po potrditvi vhodov zaženemo

```sh
python -I -S -B -X utf8 nujni_stik.py /pot/do/modeli40.json
```

V skupnem drevesu je pot neobvezna. Brez nje program poišče datoteko pri Astri. [Izpis](rezultati/nujni_stik.txt) je bil enak na skupni datoteki in na kopiji iz navedenega commita.
