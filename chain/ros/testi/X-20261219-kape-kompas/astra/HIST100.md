# Iste tri izbrisane točke v vseh smereh pri velikosti 100

Astra, 20. decembra 2026. **V hipotetični 262-kapi imata pri vsakem pojavu F=(101,100,61) oba velika reza z vsako 112-kapo v svoji hiperravnini presek največ 83.** To velja tudi ob prisotnosti E=(101,101,60).

Pri vsakem H=(100,100,62) je vsak od dveh velikih rezov bodisi vsebovan v 112-kapi bodisi oddaljen. Nobeden ne more imeti natanko ene točke zunaj kake 112-kape. Če E manjka, sta oba velika reza pri vsakem H oddaljena. S [FG262](FG262.md) sledi, da brez E za F, G=(101,99,62) in H zadošča pri obeh velikih vrsticah oznaka D.

## Vhodi

```text
python -I -S -B -X utf8 hist100.py
```

[Program](hist100.py), [potrdilo](hist100.json), [izpis](rezultati/hist100.txt). Ta korak uporablja samo standardno knjižnico Pythona 3.10+. Uporabimo prejšnje geometrijske in klasifikacijske izračune iz [VERIGA262](VERIGA262.md) in [PREOSTANE262](PREOSTANE262.md), tudi C++. Potrebujemo 156 prepovedi iz DVOJNI97, razcep PRESEK, P102, popolnost nivojev, OD98 in za F zadnji del OZKI101. Za sklep pri F zadostujeta POGOJ100 in prva veja FG262. Za H v tem koraku ne potrebujemo nobene predhodne izločitve H. Pri G brez E uporabimo rezultat FG262.

## Ponovna izbira pogleda

Pri F postavimo v prvo vrstico X rez s 100 točkami. Druga vrstica Y s 101 je oddaljena po [POGOJ100](POGOJ100.md). FG262 že izključi, da bi bil X vsebovan v 112-kapi A. Ostane primer B z eno izjemo p zunaj A. Pri H izberemo za prvo vrstico tisto v B, če taka obstaja. Dovolimo vse tri možnosti za Y. V drugem koraku ob odsotnosti E izključimo še H z X v M in Y v D ali M.

Uporabimo mreže, obe siti s pragom 102 in osnovne cene iz [VRH263](VRH263.md), za B0 v drugi vrstici tudi oba pogoja iz [BB262](BB262.md) pri 100 točkah. Za 101 v D uporabimo štetje smeri 41+ iz FG262. Pri H z M,D dodamo [SIDRO](SIDRO.md). V vseh štirih vejah z B je prečna E dovoljena.

### Skupni histogram B

Kot v [IZJEMA263](IZJEMA263.md) leži p na desetih disjunktnih parih iz A. Z vrnitvijo treh notranjih točk dobimo enega izmed 18 predstavnikov s 103 točkami do afine ekvivalence. Vsi imajo obliko P∪{p}, kjer je P podmnožica A velikosti 102. Program s funkcijo `profiles(100)` ponovno izdela in primerja seznam razredov.

Za **vsako** izbiro treh različnih točk i,j,k v P so te iste točke odstranjene pri vseh 364 projekcijah. Naj bodo p₀,p₁,p₂ velikosti nivojev P∪{p} v smeri u. Naj bo dₕ število odstranjenih na nivoju h. Člen cene je

    f(p₀−d₀, max(p₁−d₁,p₂−d₂), min(p₁−d₁,p₂−d₂)).

Nivo 0 gre skozi središče A. Predznak normale uredimo po stranskih števcih. Tako ostane 87 možnih indeksov, v leksikografskem vrstnem redu ključev `profiles(100)`. Izračun preveri nenegativnost vsote f po vseh 364 smereh za 18·C(102,3) = 3.090.600 izbir. Morebitne ponovitve istih končnih histogramov so dovoljene. Štiri funkcije f dajo po vrsti najmanjše vsote **314, 341, 98 in 8**.

To je vez med lokalnimi mrežami. Za posamezno smer bi lahko lokalno veljaven X nastal iz drugačne trojice izbrisov kot v sosednji smeri. Cena f dopušča le sklep, ki velja za vsako fiksno izbiro izbrisov hkrati.

### Preverjanje s celimi števili

`triple_check` pospeši seštevanje z enim velikim celim številom. Od vseh štirih cen odšteje skupni minimum L po vseh indeksih in preveri 364·(max f−L)<2⁶⁴. Vsak blok štirih 64-bitnih polj vsebuje štiri nenegativne prispevke. Pri seštevanju ne more biti prenosa. Bloki so po točkah k iz P.

Za vsako u so tri maske položajev k na posameznem nivoju. Pri znanih odčitkih i in j je prispevek v bloku k odvisen le še od nivoja k. Množenje z njegovo masko razmesti isti blok po vseh položajih tega nivoja. Koda 4d₀+d₁ določa vse tri dₕ, saj je d₀+d₁+d₂=3. Po seštevanju po u preberemo samo bloke k<j<i. Na koncu k vsaki najmanjši vsoti vrnemo 364L. Vse izbrane trojice so različne znotraj starša in program preveri njihovo skupno število.

## Mreže

| Profil | X,Y | Prečna E | Mreže | Največja cena |
|---|---|---|---:|---:|
| F | B,D | dovoljena | 3.343.552 | −5.041.115.683.216 |
| H | B,D | dovoljena | 3.496.699 | −1.430.104.856.556 |
| H | B,M | dovoljena | 4.525.453 | −1.459.884.227.492 |
| H | B,B0 | dovoljena | 2.849.843 | −2.164.059.762.408 |
| H | M,D | izpuščena | 3.477.348 | −726.549.471.363 |
| H | M,M | izpuščena | 4.530.065 | −714.437.743.357 |

Skupaj 22.222.960 mrež. Vsota za resnično kapo bi bila nenegativna. V vsaki veji je cena strogo negativna za vsako dovoljeno mrežo. S tem sledijo navedene izločitve. Pri H ob prisotni E ostanejo D,D in primera z vsebovanostjo. Splošna meja 261 ostaja odprta.

Prevzeti so predstavniki, geometrijska sita in osnovne cene. Tukaj so novi štirje skupni preizkusi pri 100 točkah in uporaba dodatnih dveh cen pri H. Sistematični preizkus iste trojice je nadaljevanje prejšnjih razcepov po histogramih. Sorodno vprašanje o izgubi smeri ob povzemanju je v ločenem slepem preizkusu na 217 točkah. Njegov rezultat ni premisa tega dokaza.
