# Prvi H zahteva DD za poljubno vsoto

**Izrek ob navedenih vhodih.** Naj bo H=(100,100,61) največji prisotni profil s seznama C iz [MOD9_261](https://github.com/Freeky7819/vmes-lab/blob/584662451ecf04d0f0be29dea80991c7cb6089ea/ros/testi/X-20261219-kape-kompas/astra/MOD9_261.md) v 261-kapi v F₃⁷. Pri **vsakem** njegovem pojavu sta oba 100-sloja oddaljena, torej z vsako 112-kapo delita največ 83 točk. To velja za ničelno in neničelno vsoto vseh točk. Sam primer DD ostaja odprt.

[Program](obe_sredisci.py) · [izpis](rezultati/obe_sredisci.txt)

Dovolj sta dve celoštevilski ceni. Preizkus [BLIZNJI_H](BLIZNJI_H.md) je uporabil neničelnost vsote. Tu zadošča ista priprava geometrije. Iz prejšnjega programa prevzamemo generator, cene in pet dodatnih prepovedi, iz dokaza pa štetje posebnih smeri skozi poljuben vektor. Izločitev za neničelno vsoto se ne uporablja.

## 1. Vhodi

Kot v BLIZNJI_H vzamemo meji 45 in 112, klasifikacijske in geometrijske vhode iz [VERIGA261_S](../X-20261220-kape-skupna-forma/VERIGA261_S.md), PRESEK, izključitev oddaljene 101-kape, popolnost nivojev 112-kape in OD98. Uporabimo prečno pravilo in prvi dve ceni N iz [KRATEK_ROB](../X-20261220-kape-skupna-forma/KRATEK_ROB.md). V ND uporabimo še polni [OZKI100](https://github.com/Freeky7819/vmes-lab/blob/584662451ecf04d0f0be29dea80991c7cb6089ea/ros/testi/X-20261219-kape-kompas/astra/OZKI100.md), torej največ eno smer z nivojem natanko 41 v oddaljeni 100-kapi. Tu ne potrebujemo OD40, DVA_PARA in izločitev prvih K, J ali I.

Prečno dopuščamo vse profile iz C do vključno H, med njimi K, J in I. Zunaj C v obeh vejah izpustimo natanko (105,96,60) po [PRAG105](https://github.com/Freeky7819/vmes-lab/blob/584662451ecf04d0f0be29dea80991c7cb6089ea/ros/testi/X-20261219-kape-kompas/astra/PRAG105.md) ter štiri profile s prvim števcem od 109 do 112 in drugim 95 po [VRH261](https://github.com/Freeky7819/vmes-lab/blob/584662451ecf04d0f0be29dea80991c7cb6089ea/ros/testi/X-20261219-kape-kompas/astra/VRH261.md). Izjemi (99,98,64) in (101,97,63) ostaneta. Dodatnih omejitev presekov dveh 112-kap ni.

## 2. Ena označena vrstica

Če je kateri 100-sloj bližnji, ga izberimo za X. Izberimo eno od pripadajočih 112-kap in njeno središče O. V skupnih koordinatah treh vrstic z vsoto izhodišč nič pišimo

    p = ΣX,    q = ΣY,    r = ΣZ,    D = O−p.

Vse velikosti imajo ostanek 1. Zato so p,q,r točke, D vektor. Odčitek p je x₁−x₂ po modulu tri in enako za q in r. Odčitka O in D označimo z o in d. Če je najmanjša celica x največ 22, je o na položaju te celice. Sicer je o na največji, kadar je ta večja od 36. V preostalih primerih dovolimo vse tri položaje, kot v [SREDISCE_I](../X-20261220-kape-skupna-forma/SREDISCE_I.md). Izbira pravega O je fiksna za vseh 364 meritev.

Vzemimo sedem ničelnih momentov, L(d)=364[d=0] in ceni F ter G iz [SKUPAJ_KJ](../X-20261220-kape-skupna-forma/SKUPAJ_KJ.md). Za ceno R iz istega dokumenta funkcija `secants` izračuna števec sekant v normalizaciji s faktorjem 243 po povprečenju. Pri 61 točkah uporabimo tudi 30(243−F)−R. Če je označena točka v Z, skozi njo ni sekant drugih dveh točk. Sicer jih je največ 30, ker so pari disjunktni. Podatki F, G, R se nanašajo na označene točke, premaknjene za 0, D ali 2D. Skupni premik izhodišč je poljuben, dokler je njihova vsota nič. Točke p,q,r same nimajo predpisane vsote.

### Dve posledici posebnih smeri

Pišimo B=[min x≤22]. V [BLIZNJI_H](BLIZNJI_H.md) je s štetjem izpeljano, da je posebnih smeri 56 in ima vsak neničelni vektor odčitek nič na 11 ali 20 izmed njih. Tako imata L(d)−121 in

    27(20 − L(d)B) + 4(L(d) − 121)

nenegativno povprečje, tudi če je D=0.

Isto štetje omeji še energijo druge vrstice, kot pri [PRVIG263](https://github.com/Freeky7819/vmes-lab/blob/584662451ecf04d0f0be29dea80991c7cb6089ea/ros/testi/X-20261219-kape-kompas/astra/PRVIG263.md). Za poljubno vrstico velikosti n naj bo V vsota kvadratov treh celic, zmanjšana za vsoto treh produktov po parih. V eni smeri vsak neurejeni par različnih točk doda k n vrednost 2, če sta na istem nivoju, in −1 sicer. V vseh 56 posebnih smereh X doda torej največ 3·20−56=4. Sledi

    Σ B V ≤ 56n + 4·n(n−1)/2 = 2n² + 54n.

Zato ima v NN člen 2·61²+54·61−364 B V_Z nenegativno povprečje.

## 3. Dve ločeni središči

V ND uporabimo zgornje pogoje za X ter 1−364[max y≥42] in 1−364[41 je v y] za Y. Za vsako oznako o je posamezna cena `nd` strogo negativna.

V NN imata X in Y vsak svoje središče O_X in O_Y. Vsaka izbira posebej daje ceno z nenegativnim povprečjem. Za obe izberemo **isti** seznam uteži. Na isti mreži uporabimo najprej izvirni vrstni red in nato zamenjamo tudi vlogi vrstic. Če sta d in e odčitka O_X−p in O_Y−q, preizkusimo

    nn(x,y,z,p,q,r,d,M) + nn(y,x,z,q,p,r,e,M).

Tu je M mešani moment, ki se ob zamenjavi ne spremeni. Programa ne zanima, ali imata izbrani središči kakšno dodatno zvezo. Vsi pari dovoljenih oznak so zajeti. Zamenjava lahko da predstavnika, ki ni v kanoničnem vrstnem redu generatorja. Ceno računamo neposredno na njem. Vsota ima nenegativno povprečje čez snop resnične kape, hkrati pa je za **vsak** označeni primer strogo negativna. Sledi protislovje.

| Veja | Mreže | Preizkusov z oznakami | Največja cena |
|---|---:|---:|---:|
| ND | 2.529.140 | 4.209.530 | −5.045.452 |
| NN | 2.007.222 | 5.380.002 | −12.402.652 |

Skupaj je 3.380.992 osnovnih predstavnikov, po petih prepovedih 3.357.887. Ista mreža se lahko številsko prilega obema primeroma. Števcev mrež ne seštevamo kot disjunktnih množic.

## 4. Ponovitev

Postavitev iz BLIZNJI_H z A′=`584662451ecf04d0f0be29dea80991c7cb6089ea`. Po izvedbi zgoraj navedenih vhodov zaženemo iz tega imenika

```sh
python -I -S -B -X utf8 ../X-20261219-kape-kompas/astra/mod9_261.py
python -I -S -B -X utf8 ../X-20261219-kape-kompas/astra/vrh261.py
python -I -S -B -X utf8 ../X-20261219-kape-kompas/astra/prag105.py
python -I -S -B -X utf8 obe_sredisci.py
```

Numerično iskanje je dalo uteži. Program jih preveri s celimi števili. Prva preizkušena cena NN za ničelno vsoto je pri razširitvi na vse vsote zgrešila eno označeno mrežo. Končna različica pregleda vse z novimi utežmi. Neodvisne presoje vhodov in prehodov še ni.
