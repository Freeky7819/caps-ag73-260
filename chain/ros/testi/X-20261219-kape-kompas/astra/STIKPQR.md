# Brez oddaljene 101-kape v F₃⁶

**Računski izrek ob vhodih spodaj.** Vsaka 101-kapa v F₃⁶ ima z neko 112-kapo vsaj 84 skupnih točk. V povezavi s [PRESEK](PRESEK.md) ima zunaj nje največ eno točko. Pri 104 in več točkah je v celoti vsebovana v njej. Izrek pri 101 je nov korak v sodelovanju Astre in Senc. Po prvem izčrpnem pregledu ostaja predmet neodvisne presoje.

[Certifikat](stikpqr.json) · [overitelj](stikpqr.py) · [izpis pokritja](rezultati/stikpqr.txt) · [jedro C++](stikpqr.cpp) · [alternativno jedro Python](pocasi361.py) · [ponovitev enajstih blokov](rezultati/stikpqr_python.txt)

## Od kod pride 361

Oddaljena pomeni največ 83 skupnih točk z vsako 112-kapo. Po [ISTI_VEKTOR Senc](https://github.com/Freeky7819/vmes-lab/blob/a4d6a6dfb3a52689b95f2f0880fdd4d0c74b02c4/ros/testi/X-20261220-kape-skupna-forma/ISTI_VEKTOR.md) bi imela taka 101-kapa med dvema različnima smerema stik z oznako iz [izbora 361](https://github.com/Freeky7819/vmes-lab/blob/a4d6a6dfb3a52689b95f2f0880fdd4d0c74b02c4/ros/testi/X-20261220-kape-skupna-forma/izbor361.json). V njem je 185 oznak v veji s P in 176 brez P. Izbira uporablja naslednje vhode.

* [OD98](https://github.com/Freeky7819/vmes-lab/blob/a4d6a6dfb3a52689b95f2f0880fdd4d0c74b02c4/ros/testi/X-20261220-kape-zunaj/OD98.md), [STO_ENA](https://github.com/Freeky7819/vmes-lab/blob/a4d6a6dfb3a52689b95f2f0880fdd4d0c74b02c4/ros/testi/X-20261220-kape-zunaj/STO_ENA.md), mešani pari, [OZKI100](OZKI100.md) za preseke vsaj 10, [OZKI101](https://github.com/Freeky7819/vmes-lab/blob/a4d6a6dfb3a52689b95f2f0880fdd4d0c74b02c4/ros/testi/X-20261220-kape-zunaj/OZKI101.md) za preostale in [REZ40](REZ40.md). S tem so vsi nivoji 41+ oddaljene 101 v največ eni smeri. V njej je drugi velik največ 41, ob prvem vsaj 43 pa največ 39.
* [MODELI40](MODELI40.md) za pokritje vseh 40-kap v F₃⁵. Pri odčitku v več smereh ene 40-kape moramo upoštevati isti vektor. Pri izboru Sence pregledajo cene na vseh 6.326·243 možnostih za vsako ustrezno tabelo. [OD40](OD40.md) omogoča še ponovno izpeljavo višjih 5D vhodov iz istega seznama.

Tu dokažemo **geometrijski del**. Nobena od teh 361 oznak se ne uresniči z oddaljeno 101-kapo. Ne potrebujemo prejšnjega seznama za 102, prej preizkušenih širših izborov ali rezultata za 7D.

## Mreža in izbira osi

Tipi 0,1,2 pomenijo P=(40,40,21), Q=(40,39,22) in R=(40,38,23). Oznaka (i,j,a,b,c,d) določa vrstično in stolpčno smer. Če postavimo u=40−i in v=40−j, je mreža velikosti

    a          b          40−a−b
    c          d          u−c−d
    40−a−c     v−b−d      a+b+c+d+21−u−v.

Sence v `izbor518.labels` pri P upoštevajo vsak možni nivo s 40 točkami kot ničelnega. V njihovem kanoničnem zapisu je i≤j, pri enakosti še b≤c. V polju `labels` certifikata hranimo šestorke pred spodnjo spremembo vrstnega reda. `--izbor` preveri točno ujemanje obeh seznamov.

1. V prvi vrstici postavimo večji sosednji nivo pred manjšega, enako v prvem stolpcu. Ob izenačenju zamenjamo njuna položaja, v [PORAVNAVE40](PORAVNAVE40.md) pa sta pri enakosti ustvarjeni obe možnosti. Vsaka permutacija treh nivojev je afina.
2. Velikosti manjših sosedov označimo s p,q. S transpozicijo lahko uredimo p≤q. Pri enakosti s transpozicijo uredimo še preostali izvendiagonalni velikosti. Vse permutacije delujejo na **celotni** matriki. Dobimo 76 ključev (a,p,q) in za vsak ključ seznam različnih štiric k preostalih velikosti, branih po vrsticah. Skupaj je še vedno 361 štiric s ključi.
3. Delamo v koordinatah iz [OSI40](OSI40.md). Prva vrstica je (X,Y,Z), prvi stolpec (X,U,V), velikosti X,Z,V so a,p,q. Obe 40-kapi morata imeti isti X kot podmnožico F₃⁴. Pokritje vseh 517.127 pojavitev in prenos na isto predlogo sta iz PORAVNAVE40. Od 913 predlog jih ima 902 neprazen par za katerega od 76 ključev. Izberemo manjši produkt L[p] × R[q] ali L[q] × R[p] ter v drugem primeru ponovno transponiramo k. Tudi pri nespremenjeni velikosti osi upoštevamo njene dejanske točke. Enakost velikosti sama ne bi zadoščala.

## Izčrpni preizkus štirih celic

Označimo preostale štiri celice z 0,1,2,3 v vrstnem redu po vrsticah. Skupaj morajo vsebovati 101−80+a=21+a točk. Če je H(B,C) komplement −B−C v F₃⁴, so začetne možnosti

    H(Z,V)  H(Y,V)
    H(Z,U)  H(Y,U).

Vsaka prepoved tu izvira iz premice z dvema že postavljenima točkama. Dve točki iz različnih novih celic sta v sporu, če njuna negativna vsota leži v spodaj navedeni že postavljeni celici.

| Par | 01 | 23 | 02 | 13 | 03 | 12 |
|---|---|---|---|---|---|---|
| Tretja celica | U | V | Y | Z | X | X |

Tako so pokrite vse premice z dvema različnima novima celicama. Tri različne celice preostalega kvadrata 2×2 v F₃² ne ležijo na premici. Znotraj celice pri dodajanju t in že izbranem w odstranimo −t−w. Sledijo pospešitve.

* Začetne kapacitete omejimo na 20, saj nobena k ne zahteva več. Tabela `Bounds.need` je minimum k₀ med štiricami s k₃,k₁,k₂ v danih mejah, z vrednostjo 21 pri prazni množici. Izračuna se s tremi zaporednimi minimumi po predhodnih indeksih v naraščajočem vrstnem redu trojk. Kjer velikosti še ne poznamo, začasno uporabimo 20. Python primerja štirice posamično.
* `cover` razbije možnosti na klike grafa sporov. V vsaki kliki lahko ostane največ ena točka. Ko število klik doseže 21+a, lahko test opustimo. V nasprotnem primeru po razbitju ni dovolj mest.
* `search` vzame še nezapolnjeno celico z najmanjšo razliko med številom preostalih možnosti in zahtevo. Negativna razlika zapre vejo. Posamično lahko odstranimo točko, ki bi sama v drugi celici prepovedala več, kot je tam rezerve. Pri rezervi s mora biti prva izbrana točka med prvimi s+1. Za vsako možnost rekurzivno obravnavamo vse poznejše točke. Vnovična presoja vseh celic po izbiri ne izgubi dopustne rešitve.

## Zakaj prva najdena dopolnitev ni dovolj

Pri najdbi 101 točke funkcija `witness` iz [presek.cpp Senc](https://github.com/Freeky7819/vmes-lab/blob/a4d6a6dfb3a52689b95f2f0880fdd4d0c74b02c4/ros/testi/X-20261220-kape-zunaj/presek.cpp) predlaga 112-kapo M. Odločilna je neposredna kontrola `iscap` vseh 112 točk in parov. Uspeh načina rekonstrukcije ni dodatna predpostavka. Če predlog ne prestane preverjanja in ne uspe niti rezervni predlog, je blok odprt.

Oddaljena 101-kapa ima zunaj vsake konkretne M vsaj 18 točk. Odštejemo prispevek petih že postavljenih celic, nato znova preiščemo **vse** izbire za isto k s preostalim pragom. V veji s preostalimi zahtevami rᵢ in možnostmi Tᵢ je mogoče dodati zunaj M največ vsoto min(rᵢ, |Tᵢ ∖ Mᵢ|). Če pri ponovitvi najdemo rešitev, jo štejemo kot odprto, četudi bi jo druga priča morda izločila.

Ker sta osi pri naslednji štirici istega para nespremenjeni, pogoj zadnje M velja tudi zanjo. Ob novi priči lahko prejšnjo pozabimo. S tem kvečjemu razširimo iskanje. Za nov par se pogoj ponastavi. Nikjer ne sklepamo o vseh dopolnitvah iz ene najdene.

## Izid in obseg preverbe

| a | Bloki | Pari osi | Vrednotenja k | Vozlišča | Priče 112 | Odprto |
|---:|---:|---:|---:|---:|---:|---:|
|16|12.139|905.475.742|1.479.564.081|31.826.433.500|86.725.600|0|
|17|3.030|1.808.115.700|2.507.202.633|57.878.297.212|53.710|0|
|18|493|1.313.676.997|663.104.389|18.439.800.785|0|0|
|19|3|3.332.420|384.092|44.805.231|0|0|
|20|1|2.283.840|4.888|28.513|0|0|
|Skupaj|15.666|4.032.884.699|4.650.260.083|108.189.365.241|86.779.310|0|

Števci prič štejejo klice z uspešno konstrukcijo, ne različnih množic. Po začetnem situ ostane 1.658.252.557 parov. Prvi polni tek je uporabil 1.782 opravil in sedem delavcev, sedanja delitev jih naredi 1.714. Za vsak blok so v `rows` zaporedoma indeks predloge, a, obe dejansko uporabljeni velikosti p,q, število štiric, velikosti L,R, število obdelanih desnih osi, pari po situ, vrednotenja k, vozlišča, priče in odprti primeri. Preverimo ujemanje glav, enkratno pokritje vseh nepraznih produktov in nič odprtih. Pri delitvi bloka po indeksih desne osi modulo t mora vsota po disjunktnih ostankih dati vse stolpce iste vrstice.

## Ponovitev

Iz imenika astra, s skupnim drevesom iz #268 in #280 pri S=a4d6a6dfb3a52689b95f2f0880fdd4d0c74b02c4. Po celotni klasifikaciji MODELI40 in drugih predhodnih geometrijskih vhodih v Linuxu

    Z=../../X-20261220-kape-zunaj
    V=../../X-20261220-kape-skupna-forma
    g++ -O3 -std=c++17 -I"$Z" stikpqr.cpp -o stikpqr.exe
    python -I -S -B -X utf8 stikpqr.py --izbor "$V/izbor361.json" --cpp ./stikpqr.exe -j 7

V okolju x64 Developer PowerShell za MSVC

    $z = '../../X-20261220-kape-zunaj'
    $v = '../../X-20261220-kape-skupna-forma'
    cl.exe /O2 /EHsc /utf-8 /std:c++17 /arch:AVX2 "/I$z" stikpqr.cpp
    python -I -S -B -X utf8 stikpqr.py --izbor "$v/izbor361.json" --cpp stikpqr.exe -j 7

Ločeni [ključni program Senc](https://github.com/Freeky7819/vmes-lab/blob/a4d6a6dfb3a52689b95f2f0880fdd4d0c74b02c4/ros/testi/X-20261220-kape-skupna-forma/isti_vektor.py) zaženemo v V z argumenti `../X-20261219-kape-kompas/astra/modeli40.json izbor361.json --direct`. Primerjava oznak v stikpqr.py sama ne dokazuje izbire 361.

* `python -I -S -B -X utf8 stikpqr.py` ponovi poravnave, vse tabele obeh osi, pokritje in seštevke. Samo pri tem ukazu ostane geometrija štirih celic prevzeti vhod. Števci brez ponovitve iskanja niso dokaz izčrpnosti.
* Možnost `--cpp` uporablja neposredno [stikpqr.cpp](stikpqr.cpp), ki vključuje [rr101.cpp](rr101.cpp) in prek njega `presek.cpp`. Preveri se vsaka vrstica, vključno s številom vozlišč. Dovoljenih je od 1 do 16 delavcev.
* Možnost `--python` brez C++ ponovi iskanje v standardni knjižnici. Pri tako velikem številu parov je zelo počasna. Preveril sem `--python --vzorec`, torej enajst blokov s 4.328.732 pari osi, 5.533.769 vozlišči in 1.793 pričami. Med njimi so bloki z a od 16 do 20 in obrnjeni bloki pri a = 17, 18 in 19 (pri a = 20 obrnjenega ni). Za posamezen blok uporabimo npr. `--python --primer 474 9 10`. Enota je indeks predloge od 0 do 912 in manjši velikosti obeh osi v naraščajočem vrstnem redu. Primerjava je ločena pri iskanju, poravnave in priprava osi so skupne.

Prevzeti so 5D in 6D postopki, izrecno navedeni zgoraj, ter bitne operacije, pokritje s klikami in jedro za priče iz presek.cpp. Prispevek te poti so izbor po cenah Senc, nova banka 40, prenosi in osni seznami, preizkus več štiric hkrati, iskanje z natančnimi kapacitetami ter druga izvedba zadnjega spusta. Celotna 7D meja potrebuje še izločitve prvih profilov.
