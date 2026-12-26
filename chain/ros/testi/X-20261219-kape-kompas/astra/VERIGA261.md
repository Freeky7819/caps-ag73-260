# Od vhodov do 236 ≤ a(7) ≤ 261

**Dokazna posnetka A=132a22c2e970a4137cc0196a49f36f60d724644a S=a4d6a6dfb3a52689b95f2f0880fdd4d0c74b02c4**

20. decembra 2026 · [Astra #268](https://github.com/Freeky7819/vmes-lab/pull/268) in [Sence #280](https://github.com/Freeky7819/vmes-lab/pull/280)

**Izrek ob spodaj navedenih vhodih.** Naj bo a(7) največja velikost množice točk v F₃⁷ brez treh različnih točk z vsoto nič. Tedaj **236 ≤ a(7) ≤ 261**. Spodnjo mejo dajo [točke](https://github.com/Freeky7819/vmes-lab/blob/132a22c2e970a4137cc0196a49f36f60d724644a/ros/testi/X-20261219-kape-kompas/astra/kapa236.txt) znane [konstrukcije Calderbanka in Fishburna](https://doi.org/10.1007/BF01388452). Zgornjo dobimo z izključitvijo 262 točk. Vsaka večja kapa bi vsebovala tako podkapo.

To je kandidat za računski dokaz. Za neodvisno presojo so bistveni pokritje klasifikacij, geometrijska iskanja in matematični prehodi med programi. Uspeh zadnjih 23 preverjanj sam potrdi sklep ob teh vhodih. Prednosti pred drugimi deli ne uveljavljamo.

[Program za ponovitev](ponovi261.py) · [sklepni overitelj](https://github.com/Freeky7819/vmes-lab/blob/132a22c2e970a4137cc0196a49f36f60d724644a/ros/testi/X-20261219-kape-kompas/astra/veriga261.py) · [571 referenčnih vrstic](https://github.com/Freeky7819/vmes-lab/blob/132a22c2e970a4137cc0196a49f36f60d724644a/ros/testi/X-20261219-kape-kompas/astra/rezultati/veriga261.txt) · [del Senc](https://github.com/Freeky7819/vmes-lab/blob/cc943e905a11e8aa485fff088b44bef6e87e6db3/ros/testi/X-20261220-kape-skupna-forma/VERIGA261_S.md) · [ločena zamrznjena veriga za 262](VERIGA262.md)

## 1. Kako ponoviti

V klonu `vmes-lab` uporabimo `ponovi261.py` ob tem dokumentu. Oba sta objavljena po določitvi A in S. Vhodne datoteke program izvozi iz točno navedenih dveh commitov, tudi če sta veji vmes napredovali. Vhodov pri 262 ne spreminjamo. Iz prejšnje verige potrebujemo lokalne leme. Zgornjo mejo v sedmih razsežnostih izpeljemo na novo.

| Oznaka | Pot pod `ros/testi/` | Posnetek |
|---|---|---|
| A | `X-20261219-kape-kompas/astra` | [A, run/X-20261219-kape-kompas-astra](https://github.com/Freeky7819/vmes-lab/commit/132a22c2e970a4137cc0196a49f36f60d724644a) |
| P | `X-20261219-kape-pogledi` | A |
| Z | `X-20261220-kape-zunaj` | [S, agent/codex/X-20261220-kape-isti-rez](https://github.com/Freeky7819/vmes-lab/commit/a4d6a6dfb3a52689b95f2f0880fdd4d0c74b02c4) |
| D | `X-20261220-kape-isti-dvig` | S |
| V | `X-20261220-kape-skupna-forma` | S |
| znotraj | `X-20261219-kape-sence/znotraj` | S |

Primeri so iz korena klona na veji #268. Vsak zagon potrebuje novo ciljno mapo s prej obstoječo nadrejeno mapo. Najprej prenesemo obe zgodovini. Nato izberemo želeni obseg. Prva dva primera sta uporabna pred polno ponovitvijo.

```powershell
git fetch --no-tags origin refs/pull/268/head refs/pull/280/head
$program = 'ros/testi/X-20261219-kape-kompas/astra/ponovi261.py'
python -I -S -B -X utf8 $program D:\Projekti\preveri261-seznam seznam -j 4
python -I -S -B -X utf8 $program D:\Projekti\preveri261-sklep zakljucek -j 4
python -I -S -B -X utf8 $program D:\Projekti\preveri261-vse celota -j 4
```

V Linuxu lahko po enakem prenosu zgodovine za polno ponovitev izberemo novo podmapo klona.

```sh
python3 -I -S -B -X utf8 ros/testi/X-20261219-kape-kompas/astra/ponovi261.py ./preveri261-linux celota -j 4
```

Potrebujemo Git, tar in Python s standardno knjižnico. Priporočamo CPython 3.11 ali 3.12. Uporabimo običajne trditve `assert` brez možnosti `-O`. Za polno geometrijo je na Windows predviden x64 Developer PowerShell za Visual Studio 2022 z MSVC in AVX2. Na Linuxu uporabimo g++ s C++17 in pthread. Imena izvršljivih datotek obdržijo končnico `.exe`. Podprogrami za dokaz ne potrebujejo reševalnika, NumPy ali Numbe. Začasne datoteke podprocesov gredo v izvoz. Vsak neuspešen izhod ustavi ponovitev.

| Obseg | Številke | Kaj dejansko preveri |
|---|---:|---|
| `seznam` | 1–43 | Izvoz 733 + 302 datotek s primerjavo vsake z Gitovim objektom, izpis delovnih map in ukazov, tudi 23 podukazov. Brez geometrijskega iskanja. |
| `osnove` | 1–5 | Uvozi, 236 točk in 27.730 parov, REZ40, OD40, štirje bloki STIKPQR v Pythonu. |
| `glave` | 6–9 | Predstavniki, glave OZKI100, poravnave in osi STIKPQR, seznam zaključnih programov. |
| `modeli` | 10–15 | Tvorba vseh slik 40, dopolnitve do konca, obnovitev bank, okvirji 45. |
| `geometrija` | 16–31 | Pet jeder v Z, OD98, izbrani razredi stikov pri 100 in 101 ter pregled 17-rezov. |
| `stiki` | 32–33 | Prevod in polna ponovitev 15.666 blokov STIKPQR. |
| `lokalno` | 34–42 | Pari, bližnji rezi, razmik, označeni histogrami, dodatna klasifikacija NAD101. |
| `zakljucek` | 43 | 23 programov v čistih procesih, povezava obeh seznamov in primerjava celotnega izpisa. |
| `celota` | 1–43 | Vsi navedeni računski sklopi po vrsti v istem izvozu. |

`-j` sprejme 1 do 16 delavcev, privzeto 3. V zadnjem sklopu pomeni največ toliko sočasnih programov, PRESEK98 pri tem uporablja en proces za pregled. Pri samostojnih klicih imata `stik102.py` in prek njega `stik101.py` največ 16 delavcev, `pregled.py` in `pregled101.py` največ 32. Števila 98, 16, 15, 10 in 5 na drugih mestih so pragovi oziroma oznake razredov. Izvoz mora biti svež tudi zaradi starega imena `stik40.py`. V A je `stik40_astra.py`, v Z `stik40.py`. [Preizkus](uvozi262.py) preveri obe zaporedji uvoza.

### Ročni pregled ukazov

Za celotne ukazne vrstice s parametri uporabimo `seznam`. Ta pokliče isti iterator `programi` kot `celota`. Spodaj je vrstni red še v strnjeni obliki. Pred vsakim programom Python stoji `python -I -S -B -X utf8`. Imena map v levem stolpcu so delovni imeniki, `j` nadomestimo s številom delavcev. V A pomeni `Z` v argumentih `../../X-20261220-kape-zunaj` in `izbor` pomeni `../../X-20261220-kape-skupna-forma/izbor361.json`. Večvrstični ukazi `-c` so v [ponovi261.py](ponovi261.py) zapisani kot `TOCKE`, `HIST` in `CHECKS`.

| Mapa | Programi po vrsti |
|---|---|
| A | `uvozi262.py`, `-c TOCKE`, `rez40.py`, `od40.py --zunaj Z`, `stikpqr.py --izbor izbor --python --vzorec` |
| A | `modeli40.py`, `ozki100.py Z --glave j 16 15 10`, `stikpqr.py --izbor izbor`, `veriga261.py --seznam` |
| A | Prevedi `zgradi40.cpp`, nato `modeli40.py ./zgradi40.exe j` in `od40.py --zunaj Z --obnovi` |
| P, Z, A | Po vrsti `-c HIST` v P, `modeli.py` v Z in `stars.py j` v A |
| Z | Prevedi `presek.cpp`, `izbrisa.cpp`, `izjemna.cpp`, `lega41.cpp` in `rez17_101.cpp` |
| Z | `izbrisa.py izbrisa.exe 98`, `izjemna.py lega41.exe izjemna.exe 98`, `smeri98.py presek.exe j` |
| A | `ozki100.py Z Z/presek.exe j 16 15 10` |
| Z | `stik101.py presek.exe j`, `cena101.py`, `mesani.py presek.exe j`, `ostali.py presek.exe j` |
| Z | `ozki101.py presek.exe 5 j`, `ozki101.py presek.exe r j`, `pregled101.py rez17_101.exe j` |
| A | Prevedi `stikpqr.cpp` s potjo za vključitve Z, nato `stikpqr.py --izbor izbor --cpp ./stikpqr.exe -j j` |
| A | `overi.py j`, `blizu.py`, `presek.py j`, `dalje.py j`, `razmik.py`, `legasest.py`, `odboj.py`, `-c CHECKS`, `nad101.py` |
| A | `veriga261.py -j j` in primerjava z `rezultati/veriga261.txt` |

Prevod posameznega jedra X je `g++ -O3 -std=c++17 -pthread X.cpp -o X.exe` ali `cl.exe /nologo /O2 /EHsc /utf-8 /std:c++17 /arch:AVX2 X.cpp`. Pri `stikpqr.cpp` pred imenom datoteke dodamo `-I../../X-20261220-kape-zunaj` oziroma `/I../../X-20261220-kape-zunaj`.

## 2. Vhodi iz nižjih razsežnosti

**Prevzeto.** Uporabljamo meje 9 v treh, 20 v štirih in 112 v šestih razsežnostih, afino enoličnost pri 20 in 112 ter standardni model Hillove 112-kape M. Za vire in predstavnike glej [pregled nizkih razsežnosti](https://www.sciencedirect.com/science/article/pii/S0012365X14003069), [Edel in sod.](https://doi.org/10.1006/jcta.2002.3261), [Potechin](https://doi.org/10.1007/s10623-007-9132-z), [Thackeray](https://arxiv.org/abs/2206.09804v1) in [MEJA](MEJA.md). [MASA64](MASA64.md) omogoča ločen pregled klasifikacije pri 16–20 v F₃⁴. Neobvezni ukaz je `python -I -S -B -X utf8 masa64.py` v A.

**Pet razsežnosti.** V prejšnji verigi je bila med vhodi izčrpnost razvrstitve iz [Thackerayjevega izreka 6.3, tabele 2 in računske priloge](https://arxiv.org/abs/2206.09719v1). Modeli 41, vključno z družino (20,20,1), model Δ pri 42 in podatki o 45 imajo isti izvor kakor v [DOPOLNITEV](DOPOLNITEV.md) in [MEJA](MEJA.md). Sklop `modeli` dodatno izpelje pokritje teh velikosti iz velikosti 40. V [opisu Senc](https://github.com/Freeky7819/vmes-lab/blob/a4d6a6dfb3a52689b95f2f0880fdd4d0c74b02c4/ros/testi/X-20261220-kape-skupna-forma/KRATEK_ROB.md) lahko zato omenjene 5D vhode vzamemo kot zaključke naslednjih korakov.

1. [REZ40](REZ40.md) s štetjem in dvema cenama prisili eno od šestnajstih smernih trojic. Za največji rez dobimo vsaj 17, za drugega vsaj 15 in za najmanjšega največ 7 točk. [MODELI40](MODELI40.md) obnovi v štirih razsežnostih 143, 20, 1 in 1 tip pri velikostih 17–20. Za najmanjši rez velikosti 0 ali 1 neposredno ustvari 16.004 slik. Za ostale preišče 374 blokov. Pri **414.087 slikah** preveri dejanske afine preslikave na predstavnike, skupaj **6.326 razredov** in 4.467 histogramov. [Izpis](rezultati/modeli40_cpp.txt) pripada polni ponovitvi. Nadomestilo za koraka 10–11 v standardni knjižnici je `python -I -S -B -X utf8 modeli40.py --python 1`.
2. [OD40](OD40.md) za vsak možni dodatek ene točke preveri preslikavo v naslednji seznam, skupaj 10.381 preslikav. Pri 45 preveri, da ni dodatka. Omejitev na 45 v pomožnem povzetku MODELI40 ne odreže nobene veje te indukcije. Vse večje kape bi vsebovale 40 točk. Za 41 do 45 dobimo 258, 30, 4, 1 in 1 afinih razredov. Vsaka 42-kapa razen ene Δ in vse 43- ter 44-kape so v neki 45-kapi. [Primerjava](rezultati/od40_s.txt) s 278 modeli iz 9.033 zapisov Z preveri tudi pokritje banke 41. V P so posebej preverjeni histogrami, med njimi 44 pri 41 in 4 pri 42.
3. [Program stars.py](stars.py) preveri maso 3.936 okvirjev iz [okviri.txt](okviri.txt) in lokalni račun manjkajočih vsot. Za ostrejšo oceno pri pragu 98 uporabimo še `izbrisa.py` iz Z. V [PARI](PARI.md), [BLIZU](BLIZU.md), [PRESEK](PRESEK.md), [RAZMIK](RAZMIK.md) ter [ODBOJ](ODBOJ.md) vzamemo lokalne sklepe o vsotah, izbrisih in presekih. Iz [ISTI_OBJEKT](ISTI_OBJEKT.md), [SIDRO](SIDRO.md) in [VRH263](VRH263.md) vzamemo označene histograme in pravila za cene. Korak 41 preveri tudi 36.253 označenih histogramov za 101. [NAD101](NAD101.md) v koraku 42 je dodatna posledica po §3 in §4. Njegova tabela ni pogoj za izključitev 262.

## 3. Geometrija oddaljene 101-kape

V F₃⁶ imenujemo kapo **bližnjo**, če ima z neko 112-kapo vsaj 84 skupnih točk, sicer je **oddaljena**. V vsaki smeri razporedimo velikosti treh vzporednih nivojev padajoče kot r,s,t. Zapis 42+ šteje posamezne hiperravnine z vsaj 42 točkami.

* Po [OD98 §§1–3,5](https://github.com/Freeky7819/vmes-lab/blob/a4d6a6dfb3a52689b95f2f0880fdd4d0c74b02c4/ros/testi/X-20261220-kape-zunaj/OD98.md) dva vzporedna nivoja 42+ pri vsaj 98 točkah silita v 112-kapo. Bližina sama dopušča tudi točke zunaj take kape. Pri oddaljeni je s≤41 in med vsemi smermi je največ en nivo 42+. Za nevzporedni del preverimo 648 blokov. Iz večje oddaljene kape lahko ohranimo oba nivoja in izbrišemo drugje do 98, saj je v njuni uniji največ 90 točk. Brisanje ohrani oddaljenost.
* [OZKI100](OZKI100.md) pri oddaljeni 100-kapi izključi preseke dveh različnih 41-hiperravnin velikosti vsaj 10. Potrebujemo načine 16, 15, 10 z **2.128 + 250 + 1.012 = 3.390** bloki. Vzporedni sta disjunktni. Štiri take hiperravnine bi pokrile vsaj 4·41−6·9=110 točk, zato so največ tri. Pri 101 lahko izbrišemo eno točko zunaj unije dveh in dobimo enako omejitev preseka. Zaključne vrstice starega programa o vseh petih načinih presegajo tukaj preverjeni obseg. Uporabimo samo tri izbrane razrede z oznako `vse vrstice`.
* [STO_ENA §§1,2,4,5](https://github.com/Freeky7819/vmes-lab/blob/a4d6a6dfb3a52689b95f2f0880fdd4d0c74b02c4/ros/testi/X-20261220-kape-zunaj/STO_ENA.md), [DVE41 §4](https://github.com/Freeky7819/vmes-lab/blob/a4d6a6dfb3a52689b95f2f0880fdd4d0c74b02c4/ros/testi/X-20261220-kape-zunaj/DVE41.md) in [OZKI101](https://github.com/Freeky7819/vmes-lab/blob/a4d6a6dfb3a52689b95f2f0880fdd4d0c74b02c4/ros/testi/X-20261220-kape-zunaj/OZKI101.md) pokrijejo še preostale primere pri oddaljeni 101. Pri r≥43 odpade s=41. Pregled stikov ima 481 blokov ter 14 primerov cen. Za nevzporedne mešane pare 42+ in 41 je pri presekih 10–14 še 262 blokov, pri manjših še `ostali.py`, vključno z 8.424 slikami pri enojcu. Za 41 proti 41 do preseka 9 ostaneta načina 5 in r v Z, z 216 in 30 bloki. Vsi nivoji velikosti vsaj 41 torej pripadajo največ eni smeri. Pri r≥43 pregled 143 tipov in 376.272.675 leg iz `pregled101.py` izključi rez z vsaj 17 točkami v sosednjem nivoju. Po REZ40 dobimo s≤39.

### Zakaj mora nastopiti eden od 361 stikov

[ISTI_VEKTOR Senc](https://github.com/Freeky7819/vmes-lab/blob/a4d6a6dfb3a52689b95f2f0880fdd4d0c74b02c4/ros/testi/X-20261220-kape-skupna-forma/ISTI_VEKTOR.md) iz preostalih 98 profilov prisili P=(40,40,21), Q=(40,39,22) ali R=(40,38,23). Pri 40-kapi v enem nivoju v vseh 121 smereh ohrani **isti vektor**. Pri P je to vsota točk nivoja 21, pri Q vsota točk nivoja 39, pri R vsota treh težišč v skupnih koordinatah. Tabela cene upošteva še lego vektorja glede na prerez. Za vsako tabelo program preveri 6.326·243 = 1.537.218 možnosti. Dobimo 185 šestork, če je P prisoten, in 176 brez P. Izračun je v prvem podukazu koraka 43. Logično je predpostavka za naslednji sklep. [Izbor](https://github.com/Freeky7819/vmes-lab/blob/a4d6a6dfb3a52689b95f2f0880fdd4d0c74b02c4/ros/testi/X-20261220-kape-skupna-forma/izbor361.json) je v datoteki in se ob koncu preveri glede na obe strani.

### Kako odpadejo vsi stiki

[PORAVNAVE40](PORAVNAVE40.md) in [OSI40](OSI40.md) obdelata 517.127 pojavitev skupne celice velikosti 16–20 in 913 predlog. [STIKPQR](STIKPQR.md) upošteva obe izbiri 40 pri P, orientacije in vse dopustne preostale štirice velikosti v mreži 3 × 3. Seznam 361 oznak se združi v 76 skupin. Za vsak par osi in vsako še možno štirico je treba izključiti vsako oddaljeno dopolnitev. Ko najdemo dopolnitev, izrecno preverimo predlagano 112-kapo M. Oddaljena 101-kapa bi imela zunaj te M vsaj 18 točk. S tem pogojem ponovno preiščemo možnosti. Neuspešna rekonstrukcija priče ali preživela dopolnitev bi pustila odprt primer.

| Bloki | Pari osi | Obiski vozlišč | Uspešne konstrukcije prič | Odprto |
|---:|---:|---:|---:|---:|
| 15.666 | 4.032.884.699 | 108.189.365.241 | 86.779.310 | **0** |

[Potrdilo](stikpqr.json) s [ponovitvijo C++](rezultati/stikpqr_cpp.txt) preveri ujemanje vsake vrstice. Priče se smejo ponoviti. Zgolj primerjava glav in števcev iz potrdila ne dokazuje izčrpnosti iskanja. Počasna alternativa korakoma 32–33 v A je `python -I -S -B -X utf8 stikpqr.py --izbor ../../X-20261220-kape-skupna-forma/izbor361.json --python`. [Preizkus te alternative](rezultati/stikpqr_python.txt) je zajel štiri bloke s 122.278 pari osi.

**Posledica.** V F₃⁶ ni oddaljene 101-kape. Vsaka večja kapa vsebuje 101 točko in je tudi sama bližnja. Po PRESEK ima vsaka bližnja kapa z vsaj 99 točkami zunaj izbrane M največ eno točko, od 104 dalje nobene. Tako dobimo tudi stara vhoda P102 in P103. Prejšnjih 64 stikov za 102 v tej poti ne potrebujemo.

## 4. Prehod v sedem razsežnosti

Pri bližnji kapi z vsaj 99 točkami je vsaka trojica velikosti po ustrezni permutaciji po koordinatah navzgor omejena s trojico M. Ta ima 56 posebnih smeri (22,45,45) in 308 navadnih (40,36,36). Razlog za omejitev je [popolnost vsakega nivoja](https://github.com/Freeky7819/vmes-lab/blob/a4d6a6dfb3a52689b95f2f0880fdd4d0c74b02c4/ros/testi/X-20261220-kape-isti-dvig/PRAG.md). Če ena zunanja točka pade vanj, mora iz tega nivoja manjkati vsaj ena točka. `popolni.py` preveri 364·617 = 224.588 parov smeri in zunanje točke. Pri bližnji 98-kapi [PRESEK98](PRESEK98.md) da do dve zunanji točki. V vsaj 56 smereh je tedaj najmanjši nivo velik največ 23.

Naj bo K domnevna 262-kapa. Smer je normala do predznaka. Med 1.093 smermi zapišemo profil p=(a,b,c) padajoče. V vsaki od 364 projektivnih premic skozi dano smer so njen profil in še trije, izračunani iz mreže devetih velikosti. Vrstice x,y,z pripadajo trem izbranim nivojem, drugi trije profili so vsote po stolpcih in obeh družinah diagonal v F₃². Vsako smer, različno od dane, dobimo na natanko eni taki premici.

### Izbira prve smeri

Za p=(a,b,c) označimo V=a²+b²+c²−ab−bc−ca, H=(2a−b−c)(2b−a−c)(2c−a−b), m pa število točk na nivoju skozi težišče K. Za n=262 je to edini nivo, pri katerem sta preostala števca enaka po modulu 3. Z Δ označimo razliko od vrednosti pri (88,87,87). Momentni identiteti iz [MEJA](MEJA.md) in štetje skupnih nivojev skozi težišče dajo

    Σ ΔV = 251082,   Σ ΔH = −17413920,   Σ Δm ≥ −816.

S tem je vsota cen (ΔH−10Δm)·251082 − (−17413920+8160)·ΔV nepozitivna. Ker je Σ ΔV pozitivna, vsaj en neuravnotežen profil doseže nepozitivno ceno. [BB262 §1](BB262.md) da seznam **C s 132 profili**. Iz navadnega seznama 133 izostane (108,96,58). To na tej stopnji omeji samo izbiro prve smeri. Prva je poljubna smer z leksikografsko največjim prisotnim profilom iz C.

### Izločanje profilov

V posamični veji izberemo celoštevilsko ceno za mrežo. Momentne enakosti dajo člene s skupno vsoto nič. Vsak drug člen mora imeti utemeljeno nenegativno vsoto z uporabljeno utežjo. Pri razcepu po histogramih zadošča, da za vsak resnični histogram vsaj ena preizkušena cena izpolni to zahtevo. Vsaka takšna cena je na vseh dovoljenih mrežah te veje strogo negativna, kar izključi vejo. Natančni členi in pravila za izpuščanje mrež so navedeni v posameznih dokazih. Optimizacija je služila iskanju uteži. V overiteljih sklepamo s celimi števili.

Pri profilu na vrhu preostalega seznama C njegova izločitev kot prvega izloči **vsak** pojav. Če bi se pojavil, bi moral biti prisoten enak ali večji prvi profil, vsi večji pa so že odpadli. Tako po vrsti izključimo začetni del seznama. Nekatere dodatne prepovedi zunaj C potrebujejo svoje dokaze. Nobene izločitve zgolj kot prvega sredi še odprtega seznama ne uporabimo kot splošne.

Vrstni red 23 podukazov [veriga261.py](veriga261.py) je spodaj. Vsi ukazi brez navedenih argumentov vzamejo le ime programa. Pri posameznih korakih v A so dokaz, podatki in izpis praviloma v `IME.md`, `ime.json` in `rezultati/ime.txt`. [PREOSTANE262](PREOSTANE262.md) je zgodnejši pregled prvih 17 korakov v A po PRESEK98. Tamkajšnje odprte primere zaključimo tu.

| Št. | Mapa in program | Kaj uporabimo |
|---:|---|---|
| 1 | V, `isti_vektor.py ../X-20261219-kape-kompas/astra/modeli40.json izbor361.json --direct` | Izbira 361 iz §3 |
| 2 | D, `popolni.py` | Popolnost vseh nivojev M |
| 3 | A, `presek98.py` | Ocena pri 98 iz začetka §4 |
| 4 | A, `center262.py` | C s 132 profili |
| 5–6 | A, [vrh262.py](VRH262.md), [vrh107.py](VRH107.md) | Ostane 58, nato 47 |
| 7–9 | A, [dve102.py](DVE102.md), [blizu101.py](BLIZU101.md), [vrh106.py](VRH106.md) | Ostane 25 |
| 10 | A, [mesani101.py](MESANI101.md) | Ostane 23, pri E bi bila oba velika nivoja oddaljena |
| 11–12 | A, [vrh105.py](VRH105.md), [vrh104.py](VRH104.md) | Ostane 18, nato 14 |
| 13–14 | A, [oba103.py](OBA103.md), [stiri103.py](STIRI103.md) | Ostane 10 |
| 15–16 | A, [nekrit262.py](NEKRIT262.md), [rob104.py](ROB104.md) | Prepovedi zunaj C |
| 17 | A, [vez98.py](VEZ98.md) | Ostane 9 |
| 18–20 | A, [plast94.py](PLAST94.md), [jedro97.py](JEDRO97.md), [dvojni97.py](DVOJNI97.md) | Ostane 8 |
| 21–22 | A, [pogoj100.py](POGOJ100.md), [prvi101.py](PRVI101.md) | Pri F ter prvi G ali L je potreben oddaljeni nivo 101 |
| 23 | V, [kratek_rob.py](https://github.com/Freeky7819/vmes-lab/blob/a4d6a6dfb3a52689b95f2f0880fdd4d0c74b02c4/ros/testi/X-20261220-kape-skupna-forma/KRATEK_ROB.md) | Izloči K, J, I in H kot prve |

Po DVOJNI97 dobimo **156 splošnih prepovedi B**. Izmed njih jih je 124 v C. Pri a=102,…,112 je prepovedana vsaka trojica z b vsaj toliko, kot kaže ustrezni člen zaporedja

    98, 97, 95, 95, 94, 93, 92, 92, 92, 92, 92.

To popolnoma določa B med padajočimi trojicami z vsoto 262 in a≤112. `bridge` izračuna obe množici v dveh zapisih in zahteva njuno enakost po elementih, vključno s prepovedmi zunaj C. Preveri še ujemanje vseh šestork in pokritje glav STIKPQR. V C ∖ B je točno osem trojic.

| Profil prve smeri | Zakaj je nemogoč |
|---|---|
| E=(101,101,60) | MESANI101 zahteva oddaljeni 101 pri obeh velikih nivojih. |
| F=(101,100,61) | POGOJ100 zahteva oddaljeni 101. |
| G=(101,99,62), L=(101,98,63) | Pri prvi G oziroma L manjkajo zahtevani večji profili iz PRVI101. Bližnja 101 je zato nemogoča. Vse štiri profile z vrhom 101 kot prve izloči §3. |
| K=(99,99,64) | KRATEK_ROB, dve veji, največ −211.314. |
| J=(100,98,64) | Isti program, ena veja, največ −3.186.405. |
| I=(100,99,63) | Štiri veje, največ −761.136. |
| H=(100,100,62) | Tri veje, največ −628.983. |

### Kje se uporabi nelinearni pogoj

Pri I in H Sence najprej izločijo vsak pojav izbranega profila t z vsaj enim bližnjim velikim nivojem, ob predpostavki, da je t prvi. Za preostanek [KRATEK_ROB](https://github.com/Freeky7819/vmes-lab/blob/a4d6a6dfb3a52689b95f2f0880fdd4d0c74b02c4/ros/testi/X-20261220-kape-skupna-forma/KRATEK_ROB.md) vzame za vsak pojav e mali nivo Zₑ velikosti c. V vsakem snopu L skozi e prišteje

    W(e,L) = c(262−c) + 364 Σ_{f∈L, f≠e, profil f=t} (262 |Zₑ∩Z_f| − c²).

Posamična vrednost je lahko negativna. Ker je skozi e 364 snopov, par različnih smeri pa se pojavi natanko enkrat, je skupna vsota enaka

    364·262 ‖Σₑ (1_{Zₑ} − (c/262)1)‖² ≥ 0.

Koordinate teh vektorjev so **iste točke K**. To pojasni, zakaj lahko navzkrižno meritev seštejemo. Preverjanje strogih negativnih cen je tedaj po vseh pogledih t istega snopa skupaj. Pred razcepom je 11.675.643 mrež. [Vseh deset vej](https://github.com/Freeky7819/vmes-lab/blob/a4d6a6dfb3a52689b95f2f0880fdd4d0c74b02c4/ros/testi/X-20261220-kape-skupna-forma/rezultati/kratek_rob.txt) se konča s strogo negativnim maksimumom. DVA_PARA, stari ROB262, ločena PRVII in KRATEK_H kot samostojen izračun za ta sklep niso potrebni. Uvožene funkcije iz datotek ohranimo.

**Sklep.** V obveznem C ni možnega prvega profila. Domnevna 262-kapa ne obstaja. Zadnje vrstice overitelja so

```text
Ista izbira 361, skupin 76 blokov 15666
E, F, G, L kot prve zahtevajo oddaljeno 101-kapo, izključeno s STIKPQR.
K, J, I, H kot prve odpadejo s KRATEK_ROB.
Neobravnavanih prvih profilov 0
Ob vhodih VERIGA261.md je a(7) <= 261
```

## 5. Kaj smo ponovili in kaj ostaja za recenzijo

* Astra je z dvema razdelitvama opravil ponovila vse bloke STIKPQR. V drugem teku prek končnega vmesnika `--cpp -j 7` so se ujemale vse vrstice, vključno s števili obiskanih vozlišč. Jedro C++ je pri obeh tekih isto. Ločena izvedba zadnjega iskanja v Pythonu je za zdaj preizkušena na vzorcu iz §3.
* Prvi skupni tek `veriga261.py -j 3` je dal objavljenih 571 vrstic. Program zahteva ujemanje izpisov vseh 23 programov z njihovimi referencami in dodatno poveže množice. `ponovi261.py` primerja tudi celotnih 571 vrstic, pri čemer poenoti konce vrstic. Tudi [ponovitev z `-j 4`](rezultati/ponovi261.txt) iz svežega izvoza A in S je potrdila vseh 571 vrstic. V svežih izvozih A in S smo preizkusili `seznam`, `osnove`, `glave`, prevod vseh sedmih jeder z MSVC in izbrane druge ukaze, med njimi korake 13–14, 21–23, 26, 38–42 in neobvezni `masa64.py`. Vseh 648 blokov [OD98](rezultati/od98_ponovitev.txt) se ujema. Ločeno so v [OZKI100](rezultati/ozki100_tri.txt) ponovljene vse vrstice treh potrebnih načinov. Zapis o delnih ponovitvah ne pomeni enega neprekinjenega zagona `celota` z novim programom.
* Sence so v [DRUGI_ROB](https://github.com/Freeky7819/vmes-lab/blob/b42ba79c652a7348dfed787889a649b9b9a75cf5/ros/testi/X-20261220-kape-skupna-forma/DRUGI_ROB.md) z drugo enumeracijo na 2.979.934.083 urejenih mrežah dobile enakih deset maksimumov. V [PREGLED_OSI](https://github.com/Freeky7819/vmes-lab/blob/22ef6c6a6aa3ee57d148236debc3964b9daa348d/ros/testi/X-20261220-kape-skupna-forma/PREGLED_OSI.md) so dodatno preverile osi, tabele najmanjših zahtev, 297 blokov brez prenosa priče in vzorec brez rezanja. Obe preverbi sta objavljeni ločeno, po posnetku S. Ne uvajata nove premise.
* Pri recenziji je treba preveriti zlasti izčrpnost generiranja slik, poravnav in osi, pravilnost vsakega rezanja v globinskem iskanju, pokritje po razcepih ter razločevanje med splošno prepovedjo in izločitvijo prve smeri. V `veriga261.py` sklep o povezavah med lemami sledi tukajšnjemu matematičnemu argumentu. Program ni formalizacija dokaza v dokazovalniku.

## 6. Kaj je ločeno od tega izreka

Za napad na **260** bi morali izključiti 261 točk. [MOD9_261](MOD9_261.md), [VRH261](VRH261.md) in [RANG261](RANG261.md) obravnavajo ta drug cilj. Pri 261 je 97 od 136 možnosti za prvo smer izločenih v vseh smereh. Ostane 39 možnosti za prvo smer, ob dodatnih vhodih [SKUPAJ_KJ](https://github.com/Freeky7819/vmes-lab/blob/1bc90e562bfa42f6c873c6ea2304569a442d0651/ros/testi/X-20261220-kape-skupna-forma/SKUPAJ_KJ.md) največ 37. DVA_PARA se pojavi v tem zadnjem dodatku. Odprtega seznama ne enačimo s številom pravih kap. Noben od teh rezultatov ne nastopa v dokazu za 261.
