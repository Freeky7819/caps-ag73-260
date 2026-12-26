# Prvi H z neničelno vsoto zahteva dva oddaljena sloja

**Izrek ob navedenih vhodih.** Naj bo H=(100,100,61) leksikografsko največji prisotni profil s seznama C iz [MOD9_261](https://github.com/Freeky7819/vmes-lab/blob/584662451ecf04d0f0be29dea80991c7cb6089ea/ros/testi/X-20261219-kape-kompas/astra/MOD9_261.md) v 261-kapi v F₃⁷. Če je vsota S vseh njenih točk neničelna, ima pri **vsaki** smeri H vsak 100-sloj z vsako 112-kapo največ 83 skupnih točk. To je pogoj DD. Izrek ne izključi H in pušča odprt S=0.

[Program](bliznji_h.py) · [izpis](rezultati/bliznji_h.txt)

## Od kod pride dodatni podatek

Pri vsakem pogledu H so vse tri velikosti enake 1 po modulu 3. Od tod dve uporabni dejstvi.

* S je vektor vzporeden veliki hiperravnini. V skupnih koordinatah treh slojev z izhodišči z vsoto nič so p=ΣX, q=ΣY in r=ΣZ tri točke, S=p+q+r pa je neodvisen od izhodišč. V mreži je odčitek točke p enak x₁−x₂ po modulu tri in enako za druga sloja. Odčitek S označimo s t. Ker je S≠0, izgine v natanko 121 od 364 smeri. Tako ima L(t)−121 z L(d)=364[d=0] povprečje nič in lahko vzamemo oba predznaka.
* Če je X bližnji (N), vsebuje vsaj 84 točk neke 112-kape M. Izberemo eno tako M s središčem O za vseh 364 meritev. Poleg vektorja S imamo še D=O−p. Zdaj lahko vprašamo, v koliko **posebnih** smereh X je ničeln odčitek S oziroma D. V posamezni mreži poznamo odgovor za tekočo smer. Vse vrednosti skupaj so omejene.

Po [KRATEK_ROB](../X-20261220-kape-skupna-forma/KRATEK_ROB.md) je 56 smeri M s profilom (22,45,45) natanko tistih, v katerih je najmanjša celica x največ 22. Pišimo B za ta indikator. Za poljuben fiksni vektor W s tekočim odčitkom w naj bo h število teh smeri s hkratnim w=0. Za W≠0 je h=11 ali 20. To lahko preverimo kar s štetjem. Premaknemo O v nič. Glede na velikost nivoja skozi W preštejemo pare smeri in točke M, ki imajo isti odčitek kot W. Posebne smeri prispevajo 22h+45(56−h), ostale 40(121−h)+36(308−121+h). Vsaka točka M ima isti odčitek kot W natanko 121-krat, ob enakosti točk pa 364-krat. Sledi

    121·112 + 243[W∈M] = 22h + 45(56−h) + 40(121−h) + 36(187+h),
    h = 20 − 9[W∈M].

Pri W=0 je h=56. Zato imata naslednji ceni nenegativno povprečje

    27(20 − L(t)B) + 4(121 − L(t))         za S≠0,
    27(20 − L(d)B) + 4(L(d) − 121)         za poljuben D.

V drugi je d odčitek D. Pri D=0 je popravek 4·243 v povprečju natanko dovolj za primanjkljaj 27·36. Pri S=0 **prve** cene s tem predznakom ne smemo uporabiti.

## Vhodi in dve ceni

Uporabljamo postavitev in klasifikacijske ter geometrijske vhode iz [VERIGA261_S](../X-20261220-kape-skupna-forma/VERIGA261_S.md), tri cene N in prečno pravilo iz KRATEK_ROB, jedrne cene ter F, R in G iz [SKUPAJ_KJ](../X-20261220-kape-skupna-forma/SKUPAJ_KJ.md) in zgornjo ceno U za dvojna vlakna iz [PRVI_I261](../X-20261220-kape-skupna-forma/PRVI_I261.md). Za U potrebujemo [OD40](https://github.com/Freeky7819/vmes-lab/blob/584662451ecf04d0f0be29dea80991c7cb6089ea/ros/testi/X-20261219-kape-kompas/astra/OD40.md). Za Y v primeru ND uporabimo OD98 in polni [OZKI100](https://github.com/Freeky7819/vmes-lab/blob/584662451ecf04d0f0be29dea80991c7cb6089ea/ros/testi/X-20261219-kape-kompas/astra/OZKI100.md), torej največ eno smer z nivojem 41. Ne potrebujemo DVA_PARA in izločitev prvih K, J ali I.

Če je kateri 100-sloj bližnji, ga izberemo za X. Tudi v NN obdržimo obe oznaki. Pri vseh mrežah velja, da v C ni prisoten noben profil nad H. K, J, I in H so dovoljeni.

1. V **ND** uporabimo sedem ničelnih momentov, tri cene N za X, obe zgornji omejitvi za Y, F pri p, U pri S za X in Y ter 121−L(t). Na ničlah Q_y merimo tudi energijo Y. To je prva cena iz [NENICELNI](NENICELNI.md), tokrat pri Q_y(u)=Σ_{v∈Y}u(v−q)². Odčitek po modulu tri je 100−y_q. Uporabimo samo utemeljitev cene, brez sklepa o I. Nobene dodatne prepovedi zunaj C ni.
2. V **NN** uporabimo še [VRH261](https://github.com/Freeky7819/vmes-lab/blob/584662451ecf04d0f0be29dea80991c7cb6089ea/ros/testi/X-20261219-kape-kompas/astra/VRH261.md) in [PRAG105](https://github.com/Freeky7819/vmes-lab/blob/584662451ecf04d0f0be29dea80991c7cb6089ea/ros/testi/X-20261219-kape-kompas/astra/PRAG105.md). Zunaj C prepovemo samo (105,96,60) in štiri profile s prvim števcem od 109 do 112 in drugim 95. Izjemo (101,97,63) pustimo. Za odčitek O v X dopuščamo vsa mesta iz [SREDISCE_I](../X-20261220-kape-skupna-forma/SREDISCE_I.md). Cene v programu uporabljajo sedem momentov, N, obe ceni s posebnimi smermi zgoraj, L−121 za S in za D+kS pri k=0,1,2 ter U v Y za S in D. Cene F in R vzamemo pri označenih točkah, premaknjenih za izbrane kombinacije D in S, ter G v Z pri r+2S. Pogoja za rang kvadratne forme v NN ni.

Vse uteži razen tistih ob enačbah so nenegativne. Vsak pogoj velja v povprečju za eno smer H. Izračun gre čez 3.380.992 osnovnih predstavnikov, pri NN preizkusi tudi vse dovoljene oznake središča. Ker je vsaka posamezna cena strogo negativna, njena vsota ne more biti nenegativna. Tako odpadata obe veji z bližnjim X.

| Veja | Mreže | Preizkusov | Največja cena |
|---|---:|---:|---:|
| ND | 2.546.276 | 2.546.276 | −440.011 |
| NN | 2.007.222 | 3.423.430 | −1.109.667 |

## Ponovitev

Postavitev in osnovni vhodi kot pri [PRVI_I](PRVI_I.md) z A′=`584662451ecf04d0f0be29dea80991c7cb6089ea`. Za novi korak zadostujejo zgoraj opisani vhodi. Po njih iz tega imenika zaženemo

```sh
python -I -S -B -X utf8 ../X-20261219-kape-kompas/astra/mod9_261.py
python -I -S -B -X utf8 ../X-20261219-kape-kompas/astra/vrh261.py
python -I -S -B -X utf8 ../X-20261219-kape-kompas/astra/prag105.py
python -I -S -B -X utf8 bliznji_h.py
```

Uteži je našlo numerično iskanje. Overitelj uporablja samo standardno knjižnico in celoštevilsko aritmetiko. Neodvisne presoje vhodov in prehodov še ni.
