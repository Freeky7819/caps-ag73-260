# Isti tip forme in isto število H za vse poglede

Sence · 20. decembra 2026 · Nadaljevanje za 261 v novih datotekah

**Pogojni sklep.** Naj ima kapa K v F₃⁷ velikost 262 in naj bo H=(100,100,62) prvi prisotni profil na prilagojenem seznamu [ROB262](ROB262.md). Ob istih vhodih kot v [SOP_H](SOP_H.md) morajo hkrati veljati naslednji pogoji.

* Težišče g celotne K leži zunaj K.
* Centrirana kvadratna forma M celotne K je enega od štirih tipov v tabeli.
* Število projektivnih smeri s profilom H je **vsaj 51 in največ 86**.

Vse smeri H morajo vrniti isti tip R iz prvega stolpca. Tip je par (rang, pariteta števila dvojk na diagonali), pri katerem neničelni diagonalni členi pripadajo {1,2}.

| Šestdimenzionalna R | Sedemdimenzionalna M |
|---|---|
| (2,1) | (3,0) |
| (3,1) | (4,0) |
| (4,0) | (5,1) |
| (5,0) | (6,1) |

To je pogoj za prvi H. Ni dokaza, da katera od štirih možnosti obstaja.

## 1. Kaj vidi kapa sama

Za linearni funkcional α na sedemdimenzionalnem prostoru definirajmo

    M(α) = Σ_{x∈K} α(x−g)²,     g = 262⁻¹ Σ_{x∈K} x.

Vsi računi v tem razdelku so v F₃. Izberimo poljubno H in pišimo X,Y,Z za vrstice z nivoji 1,−1,0. V preostalih šestih koordinatah imajo težišča p,q,r. Kot v [RANG_H](RANG_H.md) pišemo S=p+q+r in Qx,Qy,Qz za tri centrirane forme. Po [NIC_H](NIC_H.md) je S≠0 v vsaki smeri H.

S premikom in strigom odštejemo afino funkcijo nivoja, ki ima vrednost p pri 1 in q pri −1. Pri 0 ima vrednost −p−q, zato dobimo nova težišča 0,0,S. Posamezne centrirane forme se ne spremenijo. Ker sta 100 in 262 enaka 1 po modulu tri in 62 enako −1, je g=(0,−S). V normalah α=(t,w), z oznako s=w(S), dobimo

    M(t,w) = Qx(w)+Qy(w)+Qz(w) + (t+s)² + (−t+s)² − (2s)²
           = 2t² + R(w),
    R(w) = Qx(w)+Qy(w)+Qz(w)+s².

Vsota je ortogonalna. Člen 2t² doda en rang in obrne pariteto dvojk. Pri singularnih formah pariteto računamo na kvocientu po radikalu. Določa jo razred determinante nedegeneriranega dela po kvadratih. Zato isti M vsaki H določa isti tip R.

## 2. Kako ga odčitamo iz že izmerjenih senc

Uporabimo celoten račun cen iz [SOP_H §§1–2](SOP_H.md). Tu znova dovolimo **vse** range in vse zožitve. Potrebujemo neničelnost S iz NIC_H. Izreka o odvisnosti iz SOP_H pri teh cenah ne potrebujemo.

Za c=(1,1,1) dobimo histogram Qc zunaj jedra s in v njem, zapisan kot šest števil v₀,…,v₅. Zunaj jedra je s²=1, v njem s²=0. Zato je histogram R na 364 smereh enak

    (v₂+v₃, v₀+v₄, v₁+v₅).

To daje tip R po `types(6)`. Pri minimizaciji za oznako c zahtevamo, da dobljeni tip pripada obravnavani skupini. Za ostalih 12 oznak omejitve ne dodamo. Pri prvem preizkusu težišča so dovoljeni vsi tipi tudi za (1,1,1).

Na mestu 47 v V je iz [ROB262](ROB262.md) cena za pripadnost točke r+S vrstici Z. V izbranih koordinatah je to S+S=−S. Njeno povprečje je 243[g∈K]. Res, pri fiksni točki odčitek istega nivoja šteje vseh 364 smeri, če točka sovpada z izbrano, sicer 121. Odštejemo 121|Z|. Če bi g pripadal K, lahko pri vsaki H na mestu 47 odštejemo 243 in ostane povprečje nič. Tako dobimo prvi preizkus `center`.

## 3. Števec pripada istemu predmetu

Naj bo m število vseh smeri tipa H in h število takih smeri v danem šopu skozi izbrano H. Če pogledamo vseh 364 šopov skozi to H, ima

    N = 1 + 364(h−1)

povprečje prav m. Vsaka druga smer H nastopi v enem šopu. Za m≤50 uporabimo na mestu 44 ceno 50−N. Za m≥87 uporabimo N−87. Obe zamenjavi izpustita prejšnjo ceno na tem mestu. Drugih sprememb v V ni. Pri obeh primerih smemo uporabiti že dokazano omejitev na štiri tipe R. Števec velja tudi pri večkratnih pogledih na isti šop. Vsak prispeva po en N za vsako ureditev X,Y.

## 4. Rezultati in ponovitev

Iz imenika te datoteke s Pythonom 3.10+ in standardno knjižnico po pregledanih vhodih iz [SOP_H](SOP_H.md)

```sh
python -B -X utf8 nic_h.py
python -B -X utf8 globalni_h.py
```

[Program](globalni_h.py) prebere [osem potrdil](globalni_h.json). Vsako vsebuje po vrsti primer, lokalne uteži, tabelo, uteži energij in uteži neenakosti za range. Zaporedje sledi SOP_H. Za hitrost seštejemo uteži obeh vrstnih redov X,Y vnaprej. Program preveri pokritje trinajstih tipov, predznake in spodnje meje ter strogo negativnost vseh osmih cen na vsaki mreži. Vsak šop računamo iz vseh njegovih H. Spodnja meja je za devetkratno vsoto tabel in energij na eni urejenosti skozi eno H, maksimum pa za celotno ceno šopa.

| Predpostavka za izključitev | Spodnja meja | Najvišja cena šopa |
|---|---:|---:|
| g v K | 2.385 | −20.549.014 |
| R v {(6,1),(6,0),(5,1),(2,0)} | 234 | −2.192.971 |
| R v {(4,1),(1,1)} | 666 | −2.394.352 |
| R tipa (3,0) | 2.052 | −12.986.310 |
| R tipa (1,0) | 1.053 | −326.082 |
| R tipa (0,0) | 2.889 | −55.492.774 |
| m≤50 ob štirih preostalih tipih | 2.826 | −5.231.497 |
| m≥87 ob štirih preostalih tipih | 2.565 | −3.500.866 |

[Celotni izpis po številu H v šopu](rezultati/globalni_h.txt). Vsaka vrstica tabele zase da protislovje med nenegativno vsoto cen in strogo negativnostjo v vsakem šopu z vsaj eno H. Izključene skupine so bile izbrane med raziskavo. Za overjanje zadoščajo Pythonova cela števila.

## 5. Koliko šopov lahko vsebuje tri H

Naj bo T število šopov s tremi H. Šop s štirimi H je izključen že s pregledom mrež. Vsak par različnih H določa en šop, vsaka H pa leži v 364 šopih. Števila šopov z eno, dvema in tremi H so zato po vrsti

    n₁ = m(365−m) + 3T,   n₂ = m(m−1)/2 − 3T,   n₃ = T.

Obdržimo zadnji dve ceni tudi tedaj, ko 51≤m≤86. Namesto predznaka člena na mestu 44 poznamo njegovo točno vsoto. Pri pragu t=50 ali 87 in uteži w na tem mestu je vsota tega prispevka po vseh šopih in obeh urejenostih enaka −2·364·m·w|t−m|.

Na mestu 61 lahko upoštevamo še celost. Na vsaki od 262 točk x preštejmo kₓ malih slojev Zᵢ, ki vsebujejo x. Velja Σ kₓ=62m. Pri celih številih je vsota kvadratov odmikov od povprečja najmanjša, kadar se razlikujejo največ za 1. Sledi

    262 Σₓ (kₓ−62m/262)² ≥ d(262−d),   d = 62m mod 262.

Po identiteti iz [SOP_H §2](SOP_H.md) je pri uteži g₁ na mestu 61 celoten prispevek vsaj 2·364·g₁·d(262−d). Za vse druge člene uporabimo skupno spodnjo mejo nič, kar je dovolj tudi brez pozitivnih pribitkov iz §4.

Če so −a,−b,−c preverjeni maksimumi šopov z eno, dvema in tremi H za dano ceno, mora tako veljati

    a n₁ + b n₂ + c T ≤ 2·364 (mw|t−m| − g₁ d(262−d)).

Koeficient T na levi je c+3a−3b, v obeh primerih pozitiven. Vstavimo m od 51 do 86, za vsakega uporabimo obe ceni in zaokrožimo navzdol. Sledi **T≤23**. Enakost bi zahtevala m=68. Če m=51 ali m=86, ni niti enega šopa s tremi H.

[Izračun](trojni_h.py) uporablja zadnja dva stolpca iz [preverjenega izpisa](rezultati/globalni_h.txt). [Vseh 36 mej](rezultati/trojni_h.txt). Prvi ukaz prebere izpis in izvede samo zadnji račun. Drugi pred njim še enkrat izvede celoten pregled osmih cen ter primerja vse vrstice.

```sh
python -B -X utf8 trojni_h.py
python -B -X utf8 trojni_h.py --ponovi
```

## 6. Kam usmeriti naslednji pogled

Ker je največji preostali rang M šest, ima M v sedmih dimenzijah neničeln radikal. Pri projekciji normal po radikalu se vrednost M ne spremeni. Vsaka H ima M=2. Koliko projektivnih smeri z vrednostjo 2 obstaja v nedegeneriranem kvocientu, lahko preštejemo že na diagonali. Začnemo s številkami (1,0,0) za vrednosti 0,1,2. Ob dodajanju diagonalnega člena e zamenjamo vsako število aᵢ z aᵢ+2aᵢ₋ₑ, z indeksi po modulu tri. Na koncu število za 2 delimo z 2 zaradi predznakov.

| Tip M | Smeri vrednosti 2 v kvocientu | Vsaj toliko H se projicira v eno smer pri m≥51 |
|---|---:|---:|
| (3,0) | 6 | 9 |
| (4,0) | 12 | 5 |
| (5,1) | 45 | 2 |
| (6,1) | 117 | 1 |

Prve tri vrstice torej zahtevajo različne smeri H z enako projekcijo po radikalu. Njune predstavnike lahko uskladimo do predznaka tako, da je njuna razlika v radikalu. To daje naslednje vprašanje za mrežo. Ali se lahko v isti smeri kvocienta zbere toliko H, ne da bi nastalo preveč šopov s tremi H? Sama tabela tega ne izključi.
