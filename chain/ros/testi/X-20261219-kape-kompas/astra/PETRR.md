# Oddaljena 101-kapa potrebuje tesen stik

Naj bo X oddaljena 101-kapa v F₃⁶. Z vsako 112-kapo ima torej največ 83 skupnih točk. Uporabljamo iste geometrijske in klasifikacijske vhode kakor za oddaljeno 101 v [VERIGA262](VERIGA262.md). Označimo tri profile

    P = (40,40,21),   Q = (40,39,22),   R = (40,38,23).

**Vsaj osem od 364 smeri je tipa P, Q ali R. Če je težišče v X, jih je vsaj štirinajst. Če ni P niti Q, nastopi par različnih smeri R z eno od naslednjih petih mrež.** Nivoji so urejeni po padajoči velikosti, smeri zamenjamo tako, da je drugi člen vsaj tolikšen kot tretji. Štiri navedene velikosti in vsote vrstic ter stolpcev določajo vso mrežo.

| 40/40 | 40/38 | 38/40 | 38/38 |
|---:|---:|---:|---:|
|17|17|16|10|
|17|17|16|11|
|18|16|16|11|
|18|17|15|11|
|19|18|13|13|

## Ponovitev

    python -I -S -B -X utf8 petrr.py

[Overitelj](petrr.py) in [celoštevilsko potrdilo](petrr.json) obnovita [izpis](rezultati/petrr.txt). Za ta korak zadostuje standardna knjižnica. Geometrijska izločitev petih mrež je ločeno vprašanje.

## Zakaj osem

Po [OZKI101, zadnji razdelek](https://github.com/Freeky7819/vmes-lab/blob/5a04310bf8a88be7e90f310208afb6f7504d41bf/ros/testi/X-20261220-kape-zunaj/OZKI101.md) je med smermi največ ena z nivojem 41 ali več. Po [STO_ENA, razdelki 2–4](https://github.com/Freeky7819/vmes-lab/blob/5a04310bf8a88be7e90f310208afb6f7504d41bf/ros/testi/X-20261220-kape-zunaj/STO_ENA.md) je pri padajočem profilu p=(a,b,c) drugi člen največ 41, pri a≥43 celo največ 39. Ti dve posledici starega geometrijskega računa zadoščata za seznam `trije263.rows(101,'D')` in omejitev števila velikih smeri.

Za profil velikosti n v razsežnosti d sta U in V člena `meja.entries` iz [MEJA](MEJA.md). Pri L=(3ᵈ−1)/2 sta

    U = L(a²+b²+c²−ab−bc−ac) − n(3ᵈ−n)/2
    V = L(3a−n)(3b−n)(3c−n) − n(3ᵈ−n²).

Oba imata po smereh povprečje nič. Število točk na nivoju težišča je z(p), velikost tistega nivoja, pri katerem se preostali velikosti ujemata po modulu tri. Zato ima 364z−121·101 povprečje 243, če je težišče v X, sicer nič. Za vsak dovoljeni p overitelj pri d=6 potrdi

    −30U − V + 9720(1−364[a≥41]) + 54(364z−121·101)
    −2268·364[p ∈ {P,Q,R}] ≤ −17010.

Po povprečenju sledi vsaj 17010/2268 = 15/2 smeri ter pri notranjem težišču še 54·243/2268 več.

## Če ostane samo R

Metoda sledi [STIK40](STIK40.md) in [PETQQ](PETQQ.md). Okoli vsake smeri R je 121 projektivnih premic oziroma šopov. Vsak vsebuje štiri smeri. Vrstice mreže 3 × 3 v pogledu iz R imajo vsote t=(40,38,23). Izbira predznaka in premika druge koordinate uredi prvo vrstico, strig uredi drugo do dveh orientacij, tretja dovoljuje vse permutacije. `dopolni.layouts` preveri štirirazsežno mejo 20 in pogoje `fits5` za vsako 5-kapo, ki je nivo katere od štirih smeri. Za vsak šop vzamemo ceno v **vseh** smereh R na njem. Znotraj vsakega pogleda so vrstice spet urejene po velikosti.

Prvih sedem členov ima povprečje nič. To sta U,V za vsako vrstico pri d=5 in mešani člen za vrstice x,y,z

    363 Σ_{i+j+k=0} xᵢ yⱼ zₖ − 120·40·38·23.

Za devet trojic u v F₃³ s Σuᵢtᵢ=1 je p=ΣuᵢSᵢ afina točka, kjer je Sᵢ vsota točk plasti i, i=0,1,2. Je v nivoju i=38u₁+2·23u₂ po prvi koordinati. Če so dⱼ razlike števcev 1 in 2 v vrsticah, je njen drugi odčitek h=Σuⱼdⱼ. V njeni vrstici dolžine n označimo števec nivoja h s k, drugi vrstici z y,z. Dodamo tri člene

    F = 121k−40n
    A = 363 binom(k,2)−39 binom(n,2)−(n−1)F
    J = 121 Σⱼ yⱼ z₋ₕ₋ⱼ−40|y||z|.

Njihova povprečja so 81-kratnik incidence točke, števila neurejenih parov iz lastne vrstice s vsoto −p in števila takih mešanih parov iz preostalih dveh vrstic, kot v PETQQ. V vseh treh vrsticah je tᵢ obrnljiv modulo tri. Za vrstico x dolžine tᵢ je qᵢ=tᵢ−x_{tᵢdᵢ} modulo tri vsota kvadratov odčitkov razlik od njenega težišča. Ostanek q=2q₁+q₂ v {0,1,2} je zato vrednost kvadratne forme v petih spremenljivkah. Z diagonalizacijo in pregledom vseh rangov ter predznakov dobimo Σq≤162 po projektivnih normalah. Dodamo 162−121q. Nazadnje prispeva vsak pogled 1−121b, kjer b šteje smeri z nivojem 41+ v tem šopu. Vsota teh prispevkov za fiksno R je nenegativna.

## Skupni kvadrat

Na 101 točki za vsako smer r tipa R vzemimo funkcijo fᵣ z vrednostmi 2,1,0 na nivojih 40,38,23 in odštejmo njeno povprečje 118/101. Za šop s k smermi R uporabimo enkrat

    101·(121 ‖Σᵣ fᵣ‖² − 120 Σᵣ ‖fᵣ‖²).

Po seštetju po vseh šopih nastopi vsak diagonalni člen 121-krat in vsak par različnih smeri natanko enkrat pred množenjem s 121. Dobimo 101·121-kratnik kvadrata norme skupne vsote po vseh smereh R. Koeficienti certifikata so nenegativni razen pri sedmih enačbah. Na pravi kapi je skupna cena torej nenegativna.

Od 54.473 pregledanih mrež jih 15 vsebuje enega od izbranih stikov. Na ostalih 54.458 je največja cena −36.966.431.303. Če bi vsi izbrani stiki manjkali, bi bila skupna cena strogo negativna, saj R obstaja. To je protislovje.

Pri iskanju sem s cenami, odvisnimi od stroška prihodnjega geometrijskega pregleda po predlogu Senc, zmanjšal seznam stikov. Nov je izračun za 101, vključno s seznamom petih stikov in konkretnimi utežmi. Ne trdim, da je seznam najmanjši.
