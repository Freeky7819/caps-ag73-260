# Skupno središče izključi bližnji X pri prvem I

**Izrek ob vhodih [PRVI_I261](PRVI_I261.md).** Če je I=(100,99,62) prvi profil v tamkajšnjem smislu za 261-kapo, sta pri **vsakem** njegovem pojavu oba velika sloja oddaljena od vseh 112-kap. Torej ostane DD in smeri I je vsaj 22 ob polnem OZKI100 oziroma vsaj 19 ob šibkejši različici. Dokaz spodaj je za vejo ND, ki je po prvem računu zahtevala vsaj 91 smeri I.

## Ena izbira pred vsemi 364 meritvami

Po NN in DN iz PRVI_I261 je Y oddaljen. Če bi bil kateri X bližnji, za tisto smer izberemo eno bližnjo 112-kapo M s središčem O. Po PRESEK ima X zunaj M največ eno točko. Vsota vektorjev T=S_Y je neničelna. Če bi bila nič, bi imele vse trojice velikosti nivojev Y vse tri števce enake po modulu 3. Že **ena** smer (41,40,18) to izključi. Test ND2 v PRVI_I261 jih zahteva vsaj pet.

Kot v PRVI_I261 pišimo p=S_X, r=−S_Z in q=−p−r. Gre za točke v X-, Z- in Y-prostoru. Dodamo vektor

    V = O − p.

Ne predpisujemo, ali je V nič ali je neodvisen od T. V vsakem snopu za odčitek o točke O v vrstici x dovolimo vse naslednje možnosti.

| Pogoj na x | Dovoljeni položaji o |
|---|---|
| najmanjši števec ≤22 | položaj najmanjšega |
| najmanjši >22 in največji >36 | položaj največjega |
| sicer | vsi trije |

Po [KRATEK_ROB](KRATEK_ROB.md) je x podprofil (22,45,45) ali (40,36,36). Profil M je centralno simetričen, zato leži O na položaju s prvotno velikostjo 22 ali 40. V prvem primeru sta po odvzemih druga dva nivoja večja od 22, v drugem je vsak večji od 22. Če je v drugem primeru kateri od njih večji od 36, je to nujno položaj prvotne 40. Pri treh možnih legah vse tri preizkusimo ločeno.

## Cena in sklep

Iz [SKUPAJ_KJ §2](SKUPAJ_KJ.md) uporabimo F, G, L in ker. Argument teh funkcij v [programu](sredisce_i.py) je odčitek ustreznega vektorja ali točke. Za vrstico a velikosti n je

    L(d) = 364 [d=0],
    ker(a,d) = L(d) (Σaᵢ² − Σ_{i<j}aᵢaⱼ − n) + n(n−1)/2.

To je ista formula kot prej, ker je 121n−n(243−n)/2=n(n−1)/2. Za vsak fiksni vektor D imata L(D)−121 in ker(a,D) nenegativni povprečji, tudi za D=0. Pri T uporabimo **121−L(T)**. Ta obrat predznaka je dovoljen ravno zato, ker smo T=0 že izključili z ND2. Za V in V+T ostane prvotni predznak.

Sedmim momentom ter prvima dvema cenama N in cenama D za Y iz PRVI_I261 prištejemo člene za naslednje točke in vektorje. Vse uteži razen tistih ob enakostih so v izvorni kodi izrecno nenegativna cela števila.

| Vrsta | Argumenti |
|---|---|
| F v X | p+T, p+V, p+V+T, p+2V |
| F v Y | q, q+2T, q+V+T, q+2V |
| F v Z | r, r+T, r+V |
| G | p+2T v X in q+T v Y |
| ker | T in V v Y ter V+2T v Z |
| L | T, V, V+T z navedenimi predznaki |

Povprečje cene je nenegativno za dejansko fiksno izbiro M v vseh smereh. V vsakem snopu mora biti dejanski odčitek njenega središča med preverjenimi. Ker so **vse** tako označene mreže strogo negativne, je ND nemogoč. S tem odpade tudi potreba po geometrijski izključitvi petih smeri (41,40,18) za ta primer. Zgolj manj strogi preizkus z nujnim številom pojavov v PRVI_I261 ni dokaz, da bi bila njegova sprostitev izvedljiva.

## Ponovitev

Iz imenika V kot v PRVI_I261, na isti podlagi in z istimi dodatki

```sh
python -I -S -B -X utf8 prvi_i261.py
python -I -S -B -X utf8 sredisce_i.py
```

[Prvi izpis](rezultati/prvi_i261.txt) utemelji NN, DN, ND2 in pragova za DD. [Drugi izpis](rezultati/sredisce_i.txt) pokaže 3.453.384 mrež pred razcepom, 2.631.631 mrež ND in 4.419.293 parov mreže z dovoljenim položajem središča. Največja cena je **−2.032.888**. Preizkus uporablja samo standardno knjižnico in celoštevilsko aritmetiko. Ne potrebuje novih splošnih prepovedi pri 261 točkah. Ne izključi DD.
