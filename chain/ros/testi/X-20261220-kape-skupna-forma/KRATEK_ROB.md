# Štirje spodnji profili z enim overiteljem

Sence #280 · 20. decembra 2026 · za novo verigo pri 262 točkah

**Trditev.** Ob spodaj navedenih vhodih noben od profilov K, J, I in H ne more biti prvi prisotni profil hipotetične 262-kape v F₃⁷. Ta korak nadomesti preglede `bb262.py` iz §2, `h262.py`, `rob262.py`, obe dosedanji obravnavi I-DD in ločen pregled `kratek_h.py`. Iz zadnjega programa uvažamo štiri konstante oziroma funkcije za presojo vhodov in prečne smeri. Za prvi profil še vedno uporabimo [BB262 §1](https://github.com/Freeky7819/vmes-lab/blob/c0b668a30c740a5a22af8d91cb961cb3d7ff255c/ros/testi/X-20261219-kape-kompas/astra/BB262.md) s `center262.py`.

## Vhodi in red dokazovanja

Uporabimo meje 45 in 112, klasifikacijske in geometrijske vhode iz [verige](VERIGA261_S.md), [PRESEK](https://github.com/Freeky7819/vmes-lab/blob/c0b668a30c740a5a22af8d91cb961cb3d7ff255c/ros/testi/X-20261219-kape-kompas/astra/PRESEK.md), popolnost slojev iz [PRAG §3](../X-20261220-kape-isti-dvig/PRAG.md), OD98, OZKI100 za preseke vsaj 10, neobstoj oddaljene 101-kape ter 156 splošnih prepovedi iz [PREOSTANE262](https://github.com/Freeky7819/vmes-lab/blob/c0b668a30c740a5a22af8d91cb961cb3d7ff255c/ros/testi/X-20261219-kape-kompas/astra/PREOSTANE262.md). Pri zadnjem vzamemo samo zaporedje do vključno DVOJNI97. Izločitev spodnjih profilov na tistem mestu ni vhod. Za izključitev oddaljene 101-kape je potreben tudi Astrin geometrijski pregled izbranih stikov iz [ISTI_VEKTOR](ISTI_VEKTOR.md).

Prva smer ima največji prisotni profil s prilagojenega seznama 132. Po splošnih prepovedih je preostalih osem profilov

    E=(101,101,60)   F=(101,100,61)   G=(101,99,62)   L=(101,98,63)
    H=(100,100,62)   I=(100,99,63)    J=(100,98,64)   K=(99,99,64).

Spodnje štiri predpostavke o prvem profilu preverimo vsako zase. Prepovemo le večje profile s seznama in vseh 156 splošnih, med katerimi je tudi (108,96,58). Vsak sloj z vsaj 101 točko vsebuje 101-kapo. Po neobstoju oddaljene 101-kape in PRESEK ima zato največ eno točko zunaj neke 112-kape. Iz popolnosti sledi, da je vsaka trojica v njem podprofil (45,45,22) ali (40,36,36).

## Tri cene za bližnji sloj

Za vrstico q velikosti n=99 ali 100 pomeni N vsaj 84 skupnih točk z neko Hillovo kapo M, D pomeni manj kot 84 z vsako, A dopušča vse. Naj bo (r,s,u) padajoča ureditev q.

V N je po PRESEK zunaj M največ ena točka. Vsak sloj M je popoln v svoji hiperravnini. Če se je na nivoju pojavila zunanja točka, je morala na istem nivoju izginiti vsaj ena notranja. Števci so zato po posameznih nivojih omejeni s prvotnimi. V posebni smeri (22,45,45) je po izbrisih nivo skozi središče M še vedno najmanjši, saj druga dva vsebujeta vsaj n−67≥32 točk. V navadni smeri (40,36,36) ima vsak nivo vsaj n−76≥23 točk. Tako velja

    posebna smer ⟺ u≤22,
    velikost nivoja skozi središče M ≤ u pri u≤22 oziroma ≤ r sicer.

To zadnje je dovolj tudi, če je lega središča v običajnem profilu dvoumna. Preverimo podprofil M, nato uporabimo zaporedoma

    364 [u≤22] − 56,
    364 max(0,22−u) − 11(112−n) + 9,
    364 (u pri u≤22, sicer r) − 121 n.

Vse tri imajo čez 364 smeri nenegativno povprečje. Posebnih smeri je 56. Če je zunanjih točk ε, je izbrisov 112−n+ε. Vsak izbris je na 11 posebnih malih nivojih in zunanja točka na 20. Središče ne more biti zunanja točka sloja, saj bi zanj morali izbrisati točko v vsakem od 56 nasprotnih parov. Zato je vsota primanjkljajev 11(112−n)−9ε. Zadnja ocena sledi iz štetja smeri skozi n točk in isto središče. Vsaka točka, različna od središča, ima z njim enak odčitek 121-krat.

V D mora biti s≤41. Po OD98 uporabimo 1−364[r≥42]. Pri n=100 dodamo 3−364·#{i : qᵢ=41}. Iz OZKI100 zadoščajo načini 16,15,10. Štiri 41-hiperravnine bi ob vseh presekih velikosti največ 9 pokrile vsaj 110 točk. V A dodatnih cen ni.

## Sedem momentov in skupna vsota kvadratov

Za fiksno smer s profilom t=(a,b,c) in mrežo z vrsticami x,y,z vzamemo sedem cen s povprečjem nič iz [PRAG §2](../X-20261220-kape-isti-dvig/PRAG.md). Vrstni red v `CERT` je drugi in tretji moment zaporedoma za x,y,z ter mešani člen 364 Σ_{i+j+k=0} xᵢ yⱼ zₖ − 121abc. Sledijo zgoraj navedene dodatne cene za x in y. Predzadnji seznam ima tri uteži, za vsako vrstico q velikosti n po eno. Če n ni deljiv s 3, je cena

    364 q_{n(q₁−q₂) mod 3} − 121n.

Indeks označuje odčitek težišča. Povprečje je 243-krat indikator pripadnosti težišča. Pri n deljivem s 3 je utež nič.

Zadnja utež je pozitivna le pri I-DD in H-DD. Za vsako smer e s trenutnim profilom t označimo njen mali sloj z Z_e. V snopu L skozi e dodamo

    W(e,L) = c(262−c) + 364 Σ_{f∈L, f≠e, profil f=t} (262 |Z_e∩Z_f| − c²).

Vsak par smeri leži na eni projektivni premici. Po seštevanju čez vse pare e∈L z ustreznim profilom e dobimo 364·262 krat kvadrat norme vsote vektorjev 1_{Z_e}−(c/262)1, kjer ima 1 po eno koordinato za vsako točko kape. Podrobnost o celici preseka in diagonali je v [KRATEK_H](KRATEK_H.md). Tu uporabimo samo identiteto, pri I s c=63 in pri H s c=62.

## Pokritje in ponovitev

* K dopušča enako velika prva dva sloja. Če je kateri bližnji, ga postavimo prvega in uporabimo NA. Druga možnost je DD. Zadošča sedem momentov na vsakem od obeh prostorov mrež.
* Pri J zadošča AA.
* Pri I najprej izključimo NN, ND in DN. Pri H ob zamenjavi prvih dveh vrstic zadoščata NN in ND. Ti preizkusi ob predpostavki prvega t veljajo za **vsak** pojav t, saj le prepovedujejo večje kritične profile in 156 splošnih. Zato imajo pred zadnjim korakom pri I oziroma H vsi pojavi obravnavanega profila razred DD.
* Pri I-DD in H-DD seštejemo po vseh pogledih t v istem snopu. Pri vsakem preverimo razred DD. Količina W je lahko pri posameznem pogledu negativna. Nenegativna je njena skupna vsota. Vsak dejanski snop s takim pogledom je zajet v generatorju iz PRAG in ima strogo negativno skupno ceno. Vsaj en obstaja, kar da protislovje. Pri H-DD so uteži simetrične v prvih dveh vrsticah. V vseh drugih primerih brez W dobimo protislovje že z vsoto skozi samo eno smer.

Iz tega imenika s standardno knjižnico in ohranjeno sosednjo mapo `X-20261220-kape-isti-dvig`

```sh
python -I -S -B -X utf8 kratek_rob.py
```

[Program](kratek_rob.py) uporablja samo cela števila. V [izpisu](rezultati/kratek_rob.txt) je za načinom število upoštevanih pogledov, nato število mrež in največja cena. Za prostorske simetrije uporabimo `grids` iz [overi_i.py](../X-20261220-kape-isti-dvig/overi_i.py). Štejemo pregledane predstavnike mrež. Ista mreža se lahko pojavi v več vejah.

| Prvi profil | Mreže pred razcepom | Zajeti razredi | Največja cena |
|---|---:|---|---:|
| K | 2.922.141 | NA, DD | −211.314 |
| J | 2.921.353 | AA | −3.186.405 |
| I | 2.945.097 | NN, ND, DN, DD | −761.136 |
| H | 2.887.052 | NN, ND, DD | −628.983 |

Skupaj 11.675.643 mrež pred razcepom. V I-DD je največja cena −3.176.975 in v H-DD −4.290.190. Rezultat ne izključuje pojavov K, J, I ali H v družbi višjega prvega profila.
