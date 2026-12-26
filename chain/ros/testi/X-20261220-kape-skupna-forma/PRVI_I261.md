# Kako pogosto mora isti profil I nastopiti pri 261 točkah

**Pogojni sklep.** Vzemimo hipotetično 261-kapo v F₃⁷ in predpostavimo, da je njen leksikografsko največji prisotni profil s prilagojenega seznama C iz [MOD9_261](https://github.com/Freeky7819/vmes-lab/blob/132a22c2e970a4137cc0196a49f36f60d724644a/ros/testi/X-20261219-kape-kompas/astra/MOD9_261.md) enak I=(100,99,62). Za **vsako** tako smer označimo tri sloje z X,Y,Z v tem vrstnem redu. Bližnji sloj (N) ima z neko 112-kapo vsaj 84 skupnih točk, oddaljeni (D) z vsako največ 83.

* Y je vedno oddaljen. Smeri I je v vsej kapi **vsaj 22**.
* Če je X pri vsaj eni smeri I bližnji, je vseh smeri I **vsaj 91**. Pri vsaki taki smeri ima njen Y vsaj **35** hiperravnin z natanko 41 točkami in vsaj **5** smeri profila (41,40,18).
* Če je smeri I od 22 do 90, sta torej pri **vseh** oba velika sloja oddaljena.

To so nujni pogoji. Izključitev prvega I in cilj 260 ostajata odprta. Smeri K in J ter vse tri izjeme iz C so v prečnih pogledih dovoljene. Sklep ne zahteva izključitve prvega K ali J.

## Vhodi

Enako kot v [SKUPAJ_KJ §1](SKUPAJ_KJ.md) pri A=`132a22c2e970a4137cc0196a49f36f60d724644a`, S=`a4d6a6dfb3a52689b95f2f0880fdd4d0c74b02c4`, skupaj z [OD40](https://github.com/Freeky7819/vmes-lab/blob/132a22c2e970a4137cc0196a49f36f60d724644a/ros/testi/X-20261219-kape-kompas/astra/OD40.md) in spodaj navedenim obsegom [OZKI100](https://github.com/Freeky7819/vmes-lab/blob/132a22c2e970a4137cc0196a49f36f60d724644a/ros/testi/X-20261219-kape-kompas/astra/OZKI100.md). Za uporabo pri 261 potrebujemo še [DVA_PARA](../X-20261220-kape-isti-dvig/DVA_PARA.md) za Y. Po [KRATEK_ROB](KRATEK_ROB.md) uporabimo pravilo za prečne sloje z vsaj 101 točko, sedem ničelnih momentov in tri cene za N. V D sta pri obeh velikostih dovoljena največ ena hiperravnina z vsaj 42 točkami in torej drugi največji nivo do 41. Y ima največ eno smer z dvema nivojema po 41.

### Tri ocene za oddaljeni X

Naj bo h število nivojev velikosti 41 v tekoči smeri. Za prvi dve oceni zadošča OZKI100 na presekih velikosti vsaj 10, tj. načini `16 15 10`.

1. Vseh takih hiperravnin je največ tri, ker bi štiri skupaj pokrile vsaj 4·41−6·9=110 točk. Cena `xL` je 3−364h.
2. Dve vzporedni skupaj s tretjo bi pokrili vsaj 3·41−2·9=105 točk. Zato je vsota [h≥1]+2[h=2] po vseh smereh največ tri. Cena `both` je 3−364([h≥1]+2[h=2]).
3. Celoten OZKI100, vključno z načinoma `5 r` in preostalimi majhnimi preseki, omeji vse te hiperravnine na eno smer. Cena `single` je 1−364[h≥1]. Uporablja jo le DD0. Brez nje DDw še vedno da vsaj 19 smeri I.

### Označene točke in dvojna vlakna

Uporabimo skupne afine koordinate z izhodišči z vsoto nič. Pri velikostih 100,99,62 so ostanki modulo 3 enaki 1,0,−1. Težišči sta p=S_X in r=−S_Z. Določata točko −p−r v Y. Vektor T=S_Y je neodvisen od izhodišča. K vsaki od teh točk prištejemo kT za k=0,1,2. Pogoji F,R,G v [SKUPAJ_KJ §2](SKUPAJ_KJ.md) se uporabijo na teh mestih. Za vsako mesto P velja še cena

    r = ⌊n/2⌋ (243−F) − R.

Če je P v sloju, ne leži kot tretja točka na nobeni sekanti preostalih točk. Sicer so pari na sekantah skozi P disjunktni. Po povprečenju je zato cena nenegativna. V imenih cen, denimo `ry2`, označuje mala r to oceno, y sloj in 2 večkratnik T.

Vzemimo še jedrni ceni L−121 in K=ker(q,T) iz SKUPAJ_KJ. Pri X in Y je veljavna tudi zgornja cena U=(364−L)·39−K. Pri T=0 je povprečje nič. Sicer je povprečje U enako 243-krat razliki med 39 in številom dvojnih vlaken vzdolž T. Zakaj jih je največ 39? Dve vlakni s po dvema točkama prepovesta celotno tretje vlakno na njuni premici v kvocientu, saj vsota dveh dvoelementnih podmnožic F₃ pokrije F₃. Če izberemo 40 dvojnih vlaken, so torej njihove slike 40-kapa v F₃⁵. Vsaka druga zasedena slika je **posamič** dopustna razširitev te 40-kape. Ostati jih mora vsaj ⌈99/2⌉−40=10, po OD40 pa jih je največ šest. Tu se ne zahteva, da bi vse dodatne slike skupaj tvorile kapo.

## Frekvenca pri fiksnem pogledu

V vsakem od 364 snopov skozi izbrano smer I naj bo u število preostalih smeri I v njem. Povprečje 1+364u je natanko število vseh smeri I, ker je druga smer z izbrano na natanko eni projektivni premici. Ta račun zajame tudi smeri z drugačno vrsto sloja X. Pri testih ND0, DD0 in DDw dodamo ceno `extra` enako predpostavljeni zgornji meji minus 1+364u, tj. **b−(1+364u)**. Pri ND1 in ND2 od b odštejemo 364-krat število nivojev 41 v Y oziroma 364-krat indikator, da ima Y v tem pogledu profil (41,40,18). Vsaka dodana cena ima ob preizkušani predpostavki nenegativno povprečje.

[Celoštevilski overitelj](prvi_i261.py) uporabi isti generator in enake simetrije kot SKUPAJ_KJ. Pri menjavi koordinat se odčitki težišč in mest spremenijo skupaj z vrsticami. Vsi testi so zato neodvisni od izbire predstavnika. Pregledanih je 3.453.384 mrež. V vsakem primeru ima skupna cena po 364 snopih nenegativno povprečje in na vsaki posamezni dovoljeni mreži strogo negativen maksimum. Sledi protislovje za vsako vrstico posebej.

| Test | Dodatna predpostavka | Mreže | Največja cena |
|---|---|---:|---:|
| NN | brez | 2.237.887 | −363.968 |
| DN | brez | 2.798.272 | −2.689.274 |
| ND0 | največ 90 smeri I | 2.631.631 | −4.353.948 |
| ND1 | največ 34 hiperravnin 41 v Y | 2.631.631 | −12.747.234 |
| ND2 | največ 4 smeri (41,40,18) v Y | 2.631.631 | −969.666 |
| DD0 | največ 21 smeri I | 3.426.503 | −691.715 |
| DDw | največ 18 smeri I, šibkejši vhod | 3.426.503 | −4.435.637 |

## Ponovitev

Iz imenika V iz [VERIGA261_S](VERIGA261_S.md), z dodatnima datotekama `skupaj_kj.py` in `prvi_i261.py` iz te veje, po izvedbi navedenih vhodov

```sh
python -I -S -B -X utf8 prvi_i261.py
```

[Referenčni izpis](rezultati/prvi_i261.txt). V vrsticah brez dodatne predpostavke številka −1 označuje izklop člena `extra`. Nobena cena ne uporablja plavajoče vejice.
