# Prvi I zahteva vsaj 46 smeri I

**Izrek ob navedenih vhodih.** Naj bo I=(100,99,62) leksikografsko največji prisotni profil s prilagojenega seznama C pri hipotetični 261-kapi v F₃⁷. Potem se I pojavi v **vsaj 46 smereh**. To pokrije ves vnaprej navedeni interval 23–32 iz [napovedi](https://github.com/Freeky7819/vmes-lab/blob/27c4daa940d56627e2f714f9dafdea54af70e329/ros/testi/X-20261220-kape-smeri-261/PREDREG.md). Za mejo 260 ostaja delo tudi pri večjem številu smeri I.

## Vhodi

Potrebujemo [PRVI_I261](../X-20261220-kape-skupna-forma/PRVI_I261.md) z njegovimi vhodi, vključno s polnim OZKI100, in [SREDISCE_I](../X-20261220-kape-skupna-forma/SREDISCE_I.md). Tako je pri vsakem I vsak od dveh velikih slojev X,Y oddaljen od vseh 112-kap (DD). Obdržimo isti generator mrež, iste tri izjeme in iste pogoje na prečnih smereh. Uporabimo tudi DD pri vsaki prečni smeri I. Dodatnih splošnih prepovedi za 261 ne potrebujemo. Vloga prejšnjega [FREKVENCE_I](../X-20261220-kape-skupna-forma/FREKVENCE_I.md) je primerjava.

## Dve kvadratni formi

Za izbrani I uporabimo skupne afine koordinate treh slojev z izhodišči z vsoto nič. Naj bodo p=ΣX, r=−ΣZ, q=−p−r označene točke in T=ΣY vektor. Pri odčitku linearnega funkcionala u v skupnem 6-prostoru pišemo x,y,z za tri vrstice mreže. Odčitki p,r,q,T so x₁−x₂, z₂−z₁, −p−r, y₁−y₂ po modulu 3. Če je h katerakoli od vrstic, a njena označena točka, definiramo

    Q_h(u) = Σ_{v v sloju h} u(v−a)² = |h| − h_{u(a)}   v F₃.

Za vse snope je a ista točka. Zato je to homogena kvadratna forma na F₃⁶, tudi če a ni točka kape. Na projektivnih smereh so njene vrednosti enolične. Uporabimo bodisi Q_x bodisi Q_x+Q_y+Q_z.

Po diagonalizaciji ima forma rang d med 0 in 6 in največ en koeficient 2. Dva koeficienta 2 lahko zamenjamo z dvema 1 po zamenjavi koordinat (s+t,s−t). Za vsako možnost začnemo s številom vektorjev (3^(6−d),0,0) in za vsak neničelni diagonalni koeficient c zamenjamo števec vᵢ z vᵢ+2v_{i−c} hkrati za vse i. Odstranitev ničelnega vektorja in deljenje s številom predznakov da tri cela števila (z₀,z₁,z₂) s skupno vsoto 364. To je natanko celoštevilsko deljenje vsakega števca z dve, zaokroženo navzdol. Za vseh 13 možnosti imata člena

    364 [Q(u)=0] − z₀,      364 [Q(u)=1] − z₁

pri pravi izbiri histograma ničelno povprečje.

## Predpostavimo največ 45 smeri I

* Če ima kak I vektor T≠0, izberemo takega in uporabimo Q_x. Odčitek vektorja T izgine v natanko 121 od 364 snopov. Pri prečnih I dovolimo T=0 in T≠0.
* Sicer pri **vseh** I velja T=0. Izberemo poljuben I in uporabimo Q_x+Q_y+Q_z. Zdaj mora biti tudi **pri vsakem prečnem I** v njegovi 99-vrstici razlika drugega in tretjega števca nič po modulu 3. Pogoja ne prenašamo med pogledi, dokler prva veja ni izključena.

Če je u′ število drugih smeri I v snopu, je povprečje 1+364u′ točno število vseh smeri I. Program dopušča nenegativno utež za 45−(1+364u′). Druge cene imajo pomen iz [SKUPAJ_KJ §2](../X-20261220-kape-skupna-forma/SKUPAJ_KJ.md) in PRVI_I261. Poleg sedmih momentov so to omejitve za DD, F,R,G za označene točke s premiki za kT in ker za T. Člen T je 121−364[u(T)=0] samo v prvi veji. Člena z0,z1 sta prav zgornji enakosti za formo. Vsota ima tako nenegativno povprečje. Števci, premiki in odčitki se ob spremembi koordinat spremenijo skupaj, zato je uporaba istih simetrij kot v PRVI_I261 dopustna.

[Overitelj](stirideset_sest.py) za vsako ceno izračuna maksimum pri referenčnem histogramu. Menjava histograma zamenja samo konstanto in jo je mogoče prišteti neposredno k maksimumu. Program preveri, da v vsaki veji vsak histogram vsaj pri eni ceni da strogo negativen maksimum. To je protislovje za obe veji.

| Veja | Dopustne mreže | Cena | Referenčni histogram | Največ | Pokritih histogramov |
|---|---:|---:|---|---:|---:|
| izbrani T≠0 | 3.425.166 | 0 | (202,81,81) | −741.199 | 11 |
| | | 1 | (364,0,0) | −1.753.642 | 1 |
| | | 2 | (121,0,243) | −11.402.201 | 1 |
| vsi T=0 | 1.154.906 | 3 | (202,81,81) | −9.219.674 | 12 |
| | | 4 | (364,0,0) | −71.471 | 1 |

## Ponovitev

Izvedemo vhode iz SREDISCE_I pri A=`132a22c2e970a4137cc0196a49f36f60d724644a` in S=`a4d6a6dfb3a52689b95f2f0880fdd4d0c74b02c4` z novimi datotekami S iz [posnetka](https://github.com/Freeky7819/vmes-lab/blob/7547cc7ccf7d39255800310de292fe73de6ca349/ros/testi/X-20261220-kape-skupna-forma/README.md). Nato iz tega imenika ob sosednjih mapah S

```sh
python -I -S -B -X utf8 stirideset_sest.py
```

[Izpis](rezultati/stirideset_sest.txt). Uteži so bile poiskane s plavajočo vejico. Preverjanje uporablja le standardno knjižnico in cela števila. Gre za samopreverbo s skupnim generatorjem mrež, brez slepe recenzije.
