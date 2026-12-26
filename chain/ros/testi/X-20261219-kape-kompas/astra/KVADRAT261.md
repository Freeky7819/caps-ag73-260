# Neničelni prvi ali drugi moment pri 261 točkah

**Ob geometrijskih vhodih spodaj, tudi DVA_PARA samo za zadnjo vejo.** V morebitni 261-kapi v F₃⁷ ne moreta biti hkrati ničelna vektor S=Σx in kvadratna forma q(u)=−Σu(x)² po modulu tri. Ekvivalentno, obstaja hiperravnina, v kateri število točk kape ni deljivo s tri.

Natančneje dobimo v vseh 1.093 smereh naslednjo ločitev.

* Pri S≠0 je 729 smeri s tremi različnimi ostanki velikosti po modulu 3.
* Pri S=0 je vsaj **486** smeri, v katerih so vsi trije ostanki neničelni. Pri enakosti mora imeti q razcepljeni rang dve, s po 243 smermi vsake neničelne vrednosti.

[Potrdilo](kvadrat261.json) · [overitelj](kvadrat261.py) · [izpis](rezultati/kvadrat261.txt)

    python -I -S -B -X utf8 mod9_261.py
    python -I -S -B -X utf8 vrh261.py
    python -I -S -B -X utf8 dvojni261.py
    python -I -S -B -X utf8 prvik261.py
    python -I -S -B -X utf8 kvadrat261.py

Predhodni vhodi vključno s C++ so opisani v [VERIGA261](VERIGA261.md). Tu za zadnji korak pri K potrebujemo tudi dodatno omejitev dvojnega para iz [PRVIK261](PRVIK261.md) z njenim ločenim geometrijskim overiteljem. Pri tem vhodu velja izbrana različica DVA_PARA pri 99, priložena v S=a4d6a6dfb3a52689b95f2f0880fdd4d0c74b02c4, z NumPy in Numba. Novi mrežni overitelj potrebuje samo standardni Python.

## Dokaz

Za nenulno normalo u pišimo nᵢ za število točk z u(x)=i. V F₃ velja n₁−n₂=u(S) in n₀=−n₁−n₂=q(u). Pri S=0 so torej n₀,n₁,n₂ vsi enaki po modulu tri. V tem primeru q tudi ni odvisna od izbire izhodišča.

Za spor predpostavimo, da so vsi nivoji v vseh smereh deljivi s tri. Iz [MOD9_261](MOD9_261.md) uporabimo obvezni seznam C. Po [DVOJNI261](DVOJNI261.md) lahko povsod sprejmemo b≤100. Uporabimo še [VRH261](VRH261.md). Zato so za prvi profil, torej največji prisotni profil iz C, preostale le štiri možnosti

    (108,96,57), (105,99,57), (102,99,60), (99,99,63).

V treh drugih pogledih skozi izbrano smer prepovemo vse profile z nedeljivim nivojem, navedene splošne prepovedi ter večje profile iz C. Izpuščeni profil (105,96,60) je dovoljen. Za RANG261 in PRAG105 ni potrebe.

Pri (105,99,57) je 99 oddaljena. Če bi bila bližnja, bi imeli po odstranitvi največ ene zunanje točke po največ 7 in 14 izbrisov. Izračun v `vrh261.gap` z dejansko razdelitvijo pri 21 izbrisih da največ 22+34=56 mest. Torej lahko uporabimo D z omejitvami OD98. Pri prvi vrsti z velikostjo 102 razločimo M in B. Oznake in geometrija so v [PRAG101I](PRAG101I.md) in DVOJNI261. Zadošča eno sito odboja, uporabljeno v X. Zapisane so zgolj osnovne cene iz `trije263.params` ter v B nenegativna skupna cena za vsakega od 816 histogramov. Ni dodatnih cen označenih točk.

| Prva smer | Vrsti X,Y | Mreže | Največja cena |
|---|---|---:|---:|
| (108,96,57) | M,A | 30.061 | −7.809.165.862.104 |
| (105,99,57) | M,D | 58.738 | −4.116.460.910.048 |
| (102,99,60) | M,A | 106.223 | −432.576.198.529 |
| (102,99,60) | B,A | 105.232 | −3.778.221.257.530 |

Vsaka cena ima nenegativno vsoto čez 364 mrež dejanske kape. Preizkus vseh **300.254** možnosti zato izključi prve tri profile. Ostane samo prvi K=(99,99,63). Do te točke ni potreben DVA_PARA. S temi dodatnimi vhodnimi podatki [PRVIK261](PRVIK261.md) izključi še to možnost. **Brez DVA_PARA** bi torej ob S=q=0 moral biti prvi K s pojavom oddaljene 99-kape z vsaj dvema smerema (41,41,17).

Pri S≠0 je 729 smeri zunaj anihilatorja S. Pri S=0 preštejemo neničelne vrednosti neničelne kvadratne forme v sedmih spremenljivkah z diagonalizacijo iz MOD9_261. Najmanj jih je pri obliki u₁²−u₂². To da 486 smeri in pogoje za enakost.

**Pot do rezultata.** Začeli smo z močnejšo predpostavko o enakih ostankih velikosti modulo 9. Ob vseh ničelnih prvih treh momentih je sicer vsaka od devetih celic v mreži enaka ostalim po modulu 3. To sledi iz vsote točk v vsaki vrstici in stolpcu, ki je nič zaradi indikatorskega polinoma 1−(u−i)². Pilot je za 105 uporabil tudi 74 histogramov sedmih izbrisov z ničelno vsoto. Z odbojem in oznako središča so zadoščali že ostanki vsot vrstic po modulu 3 in štiri cene zgoraj. V dokazu ne potrebujemo predpostavke o tretjem momentu ali tega pilotnega kataloga.
