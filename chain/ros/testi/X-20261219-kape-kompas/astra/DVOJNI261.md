# V 261-kapi ima v vsaki smeri drugi nivo največ 100 točk

**Trditev ob geometrijskih vhodih iz [VERIGA261](VERIGA261.md).** V morebitni kapi velikosti 261 v F₃⁷ za **vsako** smer in padajoči profil a≥b≥c velja b≤100. Po tem sklepu sme biti le en od treh vzporednih rezov velik vsaj 101. O smereh, ki niso vzporedne, ta formulacija ne sklepa.

[Potrdilo](dvojni261.json) · [overitelj](dvojni261.py) · [jedro](snop261.py) · [izpis](rezultati/dvojni261.txt)

    python -I -S -B -X utf8 dvojni261.py

Za trditev o b zadoščajo nizkorazsežni in geometrijski vhodi spodaj. Ni potreben sklep o zgornji meji v 7D, DVA_PARA ali katerakoli predhodna prepoved prečnega 7D profila. V vsaki mreži dopuščamo vsak prečni profil z nivoji do 112, tudi prav tistega, ki ga izključujemo.

## 1. Razdelitev izbrisov

Uporabljamo [STIKPQR](STIKPQR.md), [PRESEK](PRESEK.md), odboj in popolnost nivojev, vključno s PRAG in OD98, kot v [VRH261](VRH261.md). Vhodi vključujejo računalniške geometrijske preglede v C++. Tukajšnji standardni Python prevzame njihove trditve.

Za X in Y imamo vsakič polno 112-kapo. Pri tipu M so točke sloja v njej, pri B je ena zunaj. Odstranimo morebitni zunanji točki. Števili izbrisov iz polnih kap sta

    u = 112−a+[X je B],    v = 112−b+[Y je B].

Z je v komplementu negativnih vsot preostalih dveh. Po [PARI](PARI.md), [RAZMIK](RAZMIK.md) in §1 VRH261 odpade 73 od 78 profilov že pri zgornji oceni števila izbrisov. Funkcija `both` to ponovno izračuna. Pri preostalih petih profilih vrsti X in Y obravnavamo posebej. Za 17≤u+v≤21 je zgornja meja za |Z| enaka 22 plus rezultat `expensive(u+v,max(u,v),5)`. Na primer pri 10+11 ali 9+12 dobimo 22+34=56.

| Profil | Vrste, ki ostanejo za mreže |
|---|---|
| (103,102,56) | BB |
| (103,101,57) | BB |
| (102,102,57) | BB |
| (102,101,58) | BB, MB, BM |
| (101,101,59) | BB, MB, MM |

Enakost pri 56 v prvi vrstici pušča odprt BB. Pri (102,101,58) tip BM preberemo kot (101,102,58) z MB. Zamenjava imen dveh nivojev je afina. Pri enakih velikostih tipa BM in MB zadošča en vrstni red.

## 2. Dve središči v isti mreži

Vzemimo enega izmed 364 snopov skozi izbrano smer e. Druga normalna koordinata se sme spremeniti po pravilu f ↦ ±f+αe+β. Izbira α,β omogoča, da imata **hkrati** središče polne kape za X in središče polne kape za Y koordinato nič. To je sistem dveh neodvisnih linearnih enačb, saj sta na različnih nivojih e. Znak še omogoča x₁≥x₂, zato pri Y obvezno obdržimo oba stranska vrstna reda. Pri Z pregledamo vse permutacije.

Na mreži z vrsticami x,y,z in njeni zamenjavi y,x,z uporabimo sito iz [VRH263](VRH263.md), z razširitvijo na n=101 iz [VRH261](VRH261.md). Trojice so iste, saj je i+j+k=0 simetričen pogoj. Vendar velike skupne 5D celice zdaj omejimo z obeh strani, z neodvisno oznako središča. Pri vsakem od obeh klicev upoštevamo ε=[opazovani sloj je B] in število morebitnih izjem v prečnem rezu, kot v [PRAG101I](PRAG101I.md). Brez obeh sit se je pilot na več parih ustavil.

Tip B uporablja polni označeni histogram. Vrstica nosi oznako posebne smeri, velikost celice središča in padajoče urejeni stranski velikosti. Za odziv f na vrsticah preverimo f·H≥0 na vseh histogramih H. Ločeno za X in Y. Pri velikosti 103 jih je 18, pri 102 je 816 različnih med 853 predstavniki, pri 101 jih je 36.253. Vhodi in obnova so v [BLIZU](BLIZU.md), [NAD101](NAD101.md) in `trije263.tables`. Vsote histogramov za obe strani so nenegativne tudi pri različnih odzivih.

## 3. Zamenjava vlog v ceni

V vsaki veji uporabimo momente, števce specialnih smeri in izbrisov, pare ter prečno energijo iz [PRVIG263](PRVIG263.md) prek `trije263.params`. Če je X tipa M, se njegovi izbrisi štejejo podrobneje. Pri vseh osmih vejah z B zadošča ena taka cena ter histogrami. Pri MM za (101,101,59) seštejemo dve ceni

    p(x,y,z) + p′(y,x,z).

Vsaka posebej ima nenegativno vsoto čez 364 snopov. Pri drugi ponovno izračunamo oznaki središč, števec izbrisov, energijo in mešane koeficiente v zamenjanem vrstnem redu. Pri teh izrazih vrstni red stranskih celic ni pomemben, če pri vseh treh vrsticah hkrati obrnemo predznak normale. Tako dobimo podrobno štetje izbrisov obeh polnih kap brez izbire novih točk. Funkcija `flips` prebere drugi vektor uteži iz polja `reverse`.

| X,Y | Vrsti | Pregledanih mrež |
|---|---|---:|
| 103,102 | BB | 1.980.806 |
| 103,101 | BB | 2.362.344 |
| 102,102 | BB | 2.420.671 |
| 102,101 | BB | 2.882.259 |
| 102,101 | MB | 2.909.497 |
| 101,102 | MB | 2.850.662 |
| 101,101 | BB | 3.377.743 |
| 101,101 | MB | 3.387.400 |
| 101,101 | MM | 3.393.932 |

Na vseh **25.565.314** mrežah je največja cena **−446.044.442.740**. To nasprotuje nenegativni vsoti v katerikoli od devetih vej. Podrobne maksimume in minimume po katalogih izpiše overitelj.

## 4. Učinek na obvezni seznam

S [VRH261](VRH261.md) in [RANG261](RANG261.md) zdaj dobimo 106 splošnih prepovedi od 507 profilov. V [C](MOD9_261.md) ostane **34** profilov, ob dodatnem SKUPAJ_KJ Senc še 32 možnih prvih. Štetje s 34 je dodaten izpis. Za uporabo tega števila ponovimo tudi `mod9_261.py`, `vrh261.py` in `rang261.py`. Pri 32 je potreben še ločeni vhod DVA_PARA.

**Izvor.** Prenesli smo geometrijo, razmik, označene histograme in posamične cene iz navedenih del. Novo je skupno preverjanje obeh položajev v vseh devetih vejah pri 261, zlasti dvojna cena MM. Enostranski poskus za MM je potreboval predhodne 7D izločitve. Solver je pomagal najti uteži. V izpisu in dokazu so samo celoštevilske operacije.
