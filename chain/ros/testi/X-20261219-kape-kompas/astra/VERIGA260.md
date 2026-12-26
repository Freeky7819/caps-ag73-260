# Od vhodov do 236 ≤ a(7) ≤ 260

**Dokazna posnetka A=2194e81ce66ca6b2869836db5cdf84af9cb3f63b S=b6aaba65a778a1273ca1e0c42fd3c1c50821f299**

**Zaganjalnik in skupni izpis R=ba102f53b4ccd2a8f98cc3ae34947056706ff529**

20. decembra 2026 · [Astra #268](https://github.com/Freeky7819/vmes-lab/pull/268) in [Sence #280](https://github.com/Freeky7819/vmes-lab/pull/280)

**Izrek ob navedenih vhodih.** Naj bo a(7) največja velikost kape v F₃⁷, torej množice brez treh različnih točk z vsoto nič. Tedaj **236 ≤ a(7) ≤ 260**. Spodnjo mejo dajo [točke](https://github.com/Freeky7819/vmes-lab/blob/2194e81ce66ca6b2869836db5cdf84af9cb3f63b/ros/testi/X-20261219-kape-kompas/astra/kapa236.txt) znane [konstrukcije Calderbanka in Fishburna](https://doi.org/10.1007/BF01388452). Za zgornjo mejo neposredno izključimo 261 točk. Večja kapa bi vsebovala tako podkapo.

To je kandidat za računski dokaz. Izčrpnost geometrijskih iskanj, klasifikacije in matematični prehodi med koraki so del dokaznega bremena. Sklepni overitelj preveri 29 programov s celimi števili ob teh vhodih. Pregled geometrije zahteva še ločene izračune, med njimi programe v C++. Prednosti pred drugimi deli ne uveljavljamo.

[Zaganjalnik](https://github.com/Freeky7819/vmes-lab/blob/ba102f53b4ccd2a8f98cc3ae34947056706ff529/ros/testi/X-20261219-kape-kompas/astra/ponovi260.py) · [sklepni overitelj](https://github.com/Freeky7819/vmes-lab/blob/ba102f53b4ccd2a8f98cc3ae34947056706ff529/ros/testi/X-20261219-kape-kompas/astra/veriga260.py) · [848 referenčnih vrstic](https://github.com/Freeky7819/vmes-lab/blob/ba102f53b4ccd2a8f98cc3ae34947056706ff529/ros/testi/X-20261219-kape-kompas/astra/rezultati/veriga260.txt) · [prejšnja veriga za 261](VERIGA261.md) · [zamrznjena veriga za 262](VERIGA262.md)

**Zamisel.** V vsaki domnevni 261-kapi bi morala obstajati smer H=(100,100,61). Vsaki točki pripišemo število malih nivojev H, na katerih leži. Z vseh drugih smeri gledamo **isto funkcijo na istih točkah**. Vsoto kvadratov njenih projekcij znamo izračunati iz presekov parov malih nivojev. S tem pogoju iz posamezne mreže dodamo globalno omejitev. V §5 sta izpeljava in tabela vseh sedmih protislovij.

## 1. Kako ponoviti

V klonu `vmes-lab` uporabimo [ponovi260.py](https://github.com/Freeky7819/vmes-lab/blob/ba102f53b4ccd2a8f98cc3ae34947056706ff529/ros/testi/X-20261219-kape-kompas/astra/ponovi260.py) v različici [R](https://github.com/Freeky7819/vmes-lab/commit/ba102f53b4ccd2a8f98cc3ae34947056706ff529). Zaganjalnik izvozi datoteke iz A in S ter doda iz R samo `veriga260.py`. Primerja tudi izvorno kodo pomožnega `ponovi261.py` v R in A. Vsi spodnji sklici na lokalne vhodne datoteke se nanašajo na različico A, razen če je naveden drug posnetek. Sklepa o 261 iz predhodne verige ne potrebujemo.

| Oznaka | Pot pod `ros/testi/` | Posnetek |
|---|---|---|
| A | `X-20261219-kape-kompas/astra` | [A, run/X-20261219-kape-kompas-astra](https://github.com/Freeky7819/vmes-lab/commit/2194e81ce66ca6b2869836db5cdf84af9cb3f63b) |
| P | `X-20261219-kape-pogledi` | A |
| Z | `X-20261220-kape-zunaj` | [S, agent/codex/X-20261220-kape-isti-rez](https://github.com/Freeky7819/vmes-lab/commit/b6aaba65a778a1273ca1e0c42fd3c1c50821f299) |
| D | `X-20261220-kape-isti-dvig` | S |
| V | `X-20261220-kape-skupna-forma` | S |
| W | `X-20261220-kape-smeri-261` | S |
| znotraj | `X-20261219-kape-sence/znotraj` | S |

Začnemo v korenu klona, kjer je `origin` repozitorij `Freeky7819/vmes-lab`. Vsak zagon potrebuje novo ciljno mapo s prej obstoječo nadrejeno mapo. Najprej prenesemo obe zgodovini. Nato izberemo želeni obseg. Prva dva primera sta uporabna pred polno ponovitvijo.

```powershell
git fetch --no-tags origin refs/pull/268/head refs/pull/280/head
git worktree add --detach D:\Projekti\kontrola260-R ba102f53b4ccd2a8f98cc3ae34947056706ff529
Set-Location -LiteralPath D:\Projekti\kontrola260-R
$program = 'ros/testi/X-20261219-kape-kompas/astra/ponovi260.py'
python -I -S -B -X utf8 $program D:\Projekti\preveri260-seznam seznam -j 4
python -I -S -B -X utf8 $program D:\Projekti\preveri260-sklep zakljucek -j 4
python -I -S -B -X utf8 $program D:\Projekti\preveri260-vse celota -j 4
```

V Linuxu po enakem prenosu zgodovine v korenu delovnega drevesa R za cilj izberemo novo podmapo.

```sh
python3 -I -S -B -X utf8 ros/testi/X-20261219-kape-kompas/astra/ponovi260.py ./preveri260-linux celota -j 4
```

Potrebujemo Git, tar in Python s standardno knjižnico. Priporočamo CPython 3.11 ali 3.12. Uporabimo običajne trditve `assert` brez možnosti `-O`. Za polno geometrijo je na Windows predviden x64 Developer PowerShell za Visual Studio 2022 z MSVC in AVX2. Na Linuxu uporabimo g++ s C++17 in pthread. Imena izvršljivih datotek obdržijo končnico `.exe`. Podprogrami za dokaz ne potrebujejo reševalnika, NumPy ali Numbe. Začasne datoteke podprocesov gredo v izvoz. Vsak neuspešen izhod ustavi ponovitev.

| Obseg | Številke | Kaj dejansko preveri |
|---|---:|---|
| `seznam` | 1–47 | Izvoz 823 + 366 datotek s primerjavo vsake z Gitovim objektom, izpis delovnih map in ukazov, tudi 29 podukazov. Brez geometrijskega iskanja. |
| `osnove` | 1–5 | Uvozi, 236 točk in 27.730 parov, REZ40, OD40, enajst blokov STIKPQR v Pythonu. |
| `glave` | 6–9 | Predstavniki, glave OZKI100, poravnave in osi STIKPQR, seznam zaključnih programov. |
| `modeli` | 10–15 | Tvorba vseh slik 40, dopolnitve do konca, obnovitev bank, okvirji 45. |
| `geometrija` | 16–31 | Pet jeder v Z, OD98, vsi razredi OZKI100, stiki pri 101 ter pregled 17-rezov. |
| `stiki` | 32–33 | Prevod in polna ponovitev 15.666 blokov STIKPQR. |
| `lokalno` | 34–42 | Pari, bližnji rezi, razmik, označeni histogrami, dodatna klasifikacija NAD101. |
| `para` | 43–46 | Prevod in oba pregleda PARA_STD za oddaljeno 99-kapo. |
| `zakljucek` | 47 | 29 programov v čistih procesih, primerjava seznamov, pokritja intervalov in izpisa. |
| `celota` | 1–47 | Vsi navedeni računski sklopi po vrsti v istem izvozu. |

`-j` sprejme 1 do 16 delavcev, privzeto 3. V zadnjem sklopu pomeni največ toliko sočasnih programov, PRESEK98 pri tem uporablja en proces za pregled. Pri samostojnih klicih imata `stik102.py` in prek njega `stik101.py` največ 16 delavcev, `pregled.py` in `pregled101.py` največ 32. Števila 98, 16, 15, 10 in 5 na drugih mestih so pragovi oziroma oznake razredov. Izvoz mora biti svež tudi zaradi starega imena `stik40.py`. V A je `stik40_astra.py`, v Z `stik40.py`. [Preizkus](uvozi262.py) preveri obe zaporedji uvoza.

### Ročni pregled ukazov

Za celotne ukazne vrstice s parametri uporabimo `seznam`. Ta pokliče isti iterator `programi` kot `celota`. Spodaj je vrstni red še v strnjeni obliki. Pred vsakim programom Python stoji `python -I -S -B -X utf8`. Imena map v levem stolpcu so delovni imeniki, `j` nadomestimo s številom delavcev. V A pomeni `Z` v argumentih `../../X-20261220-kape-zunaj` in `izbor` pomeni `../../X-20261220-kape-skupna-forma/izbor361.json`. Večvrstični ukazi `-c` so v [ponovi261.py](ponovi261.py) zapisani kot `TOCKE`, `HIST` in `CHECKS`.

| Mapa | Programi po vrsti |
|---|---|
| A | `uvozi262.py`, `-c TOCKE`, `rez40.py`, `od40.py --zunaj Z`, `stikpqr.py --izbor izbor --python --vzorec` |
| A | `modeli40.py`, `ozki100.py Z --glave j`, `stikpqr.py --izbor izbor`, `veriga260.py --seznam` |
| A | Prevedi `zgradi40.cpp`, nato `modeli40.py ./zgradi40.exe j` in `od40.py --zunaj Z --obnovi` |
| P, Z, A | Po vrsti `-c HIST` v P, `modeli.py` v Z in `stars.py j` v A |
| Z | Prevedi `presek.cpp`, `izbrisa.cpp`, `izjemna.cpp`, `lega41.cpp` in `rez17_101.cpp` |
| Z | `izbrisa.py izbrisa.exe 98`, `izjemna.py lega41.exe izjemna.exe 98`, `smeri98.py presek.exe j` |
| A | `ozki100.py Z Z/presek.exe j` |
| Z | `stik101.py presek.exe j`, `cena101.py`, `mesani.py presek.exe j`, `ostali.py presek.exe j` |
| Z | `ozki101.py presek.exe 5 j`, `ozki101.py presek.exe r j`, `pregled101.py rez17_101.exe j` |
| A | Prevedi `stikpqr.cpp` s potjo za vključitve Z, nato `stikpqr.py --izbor izbor --cpp ./stikpqr.exe -j j` |
| A | `overi.py j`, `blizu.py`, `presek.py j`, `dalje.py j`, `razmik.py`, `legasest.py`, `odboj.py`, `-c CHECKS`, `nad101.py` |
| W | Prevedi `osem_std.cpp`, nato `osem_std.py ./osem_std.exe`. Prevedi `dva_std.cpp`, nato `dva_std.py ./dva_std.exe` |
| A | `veriga260.py -j j` in primerjava z `rezultati/veriga260.txt` |

V W prevajamo z `g++ -O3 -std=c++17 -o X.exe X.cpp` ali `cl.exe /utf-8 /std:c++17 /EHsc /O2 /W4 /nologo X.cpp`. Stikalo `--gcc` v zaganjalniku izbere g++ tudi na Windows. Za ostala jedra X je ukaz `g++ -O3 -std=c++17 -pthread X.cpp -o X.exe` ali `cl.exe /nologo /O2 /EHsc /utf-8 /std:c++17 /arch:AVX2 X.cpp`. Pri `stikpqr.cpp` pred imenom datoteke dodamo `-I../../X-20261220-kape-zunaj` oziroma `/I../../X-20261220-kape-zunaj`.

## 2. Vhodi iz nižjih razsežnosti

**Prevzeto.** Uporabljamo meje 9 v treh, 20 v štirih in 112 v šestih razsežnostih, afino enoličnost pri 20 in 112 ter standardni model Hillove 112-kape M. Za vire in predstavnike glej [pregled nizkih razsežnosti](https://www.sciencedirect.com/science/article/pii/S0012365X14003069), [Edel in sod.](https://doi.org/10.1006/jcta.2002.3261), [Potechin](https://doi.org/10.1007/s10623-007-9132-z), [Thackeray](https://arxiv.org/abs/2206.09804v1) in [MEJA](MEJA.md). [MASA64](MASA64.md) omogoča ločen pregled klasifikacije pri 16–20 v F₃⁴. Neobvezni ukaz je `python -I -S -B -X utf8 masa64.py` v A.

**Pet razsežnosti.** V prejšnji verigi je bila med vhodi izčrpnost razvrstitve iz [Thackerayjevega izreka 6.3, tabele 2 in računske priloge](https://arxiv.org/abs/2206.09719v1). Modeli 41, vključno z družino (20,20,1), model Δ pri 42 in podatki o 45 imajo isti izvor kakor v [DOPOLNITEV](DOPOLNITEV.md) in [MEJA](MEJA.md). Sklop `modeli` dodatno izpelje pokritje teh velikosti iz velikosti 40. V [opisu Senc](https://github.com/Freeky7819/vmes-lab/blob/b6aaba65a778a1273ca1e0c42fd3c1c50821f299/ros/testi/X-20261220-kape-skupna-forma/KRATEK_ROB.md) lahko zato omenjene 5D vhode vzamemo kot zaključke naslednjih korakov.

1. [REZ40](REZ40.md) s štetjem in dvema cenama prisili eno od šestnajstih smernih trojic. Za največji rez dobimo vsaj 17, za drugega vsaj 15 in za najmanjšega največ 7 točk. [MODELI40](MODELI40.md) obnovi v štirih razsežnostih 143, 20, 1 in 1 tip pri velikostih 17–20. Za najmanjši rez velikosti 0 ali 1 neposredno ustvari 16.004 slik. Za ostale preišče 374 blokov. Pri **414.087 slikah** preveri dejanske afine preslikave na predstavnike, skupaj **6.326 razredov** in 4.467 histogramov. [Izpis](rezultati/modeli40_cpp.txt) pripada polni ponovitvi. Nadomestilo za koraka 10–11 v standardni knjižnici je `python -I -S -B -X utf8 modeli40.py --python 1`.
2. [OD40](OD40.md) za vsak možni dodatek ene točke preveri preslikavo v naslednji seznam, skupaj 10.381 preslikav. Pri 45 preveri, da ni dodatka. Omejitev na 45 v pomožnem povzetku MODELI40 ne odreže nobene veje te indukcije. Vse večje kape bi vsebovale 40 točk. Za 41 do 45 dobimo 258, 30, 4, 1 in 1 afinih razredov. Vsaka 42-kapa razen ene Δ in vse 43- ter 44-kape so v neki 45-kapi. [Primerjava](rezultati/od40_s.txt) s 278 modeli iz 9.033 zapisov Z preveri tudi pokritje banke 41. V P so posebej preverjeni histogrami, med njimi 44 pri 41 in 4 pri 42.
3. [Program stars.py](stars.py) preveri maso 3.936 okvirjev iz [okviri.txt](okviri.txt) in lokalni račun manjkajočih vsot. Za ostrejšo oceno pri pragu 98 uporabimo še `izbrisa.py` iz Z. V [PARI](PARI.md), [BLIZU](BLIZU.md), [PRESEK](PRESEK.md), [RAZMIK](RAZMIK.md) ter [ODBOJ](ODBOJ.md) vzamemo lokalne sklepe o vsotah, izbrisih in presekih. Iz [ISTI_OBJEKT](ISTI_OBJEKT.md), [SIDRO](SIDRO.md) in [VRH263](VRH263.md) vzamemo označene histograme in pravila za cene. Korak 41 preveri tudi 36.253 označenih histogramov za 101. [NAD101](NAD101.md) v koraku 42 je dodatna posledica po §3 in §4. NAD101 je mogoče brati po prvih treh podukazih zaključka, ki so logično pred 7D izločitvami.

## 3. Geometrija oddaljene 101-kape

V F₃⁶ imenujemo kapo **bližnjo**, če ima z neko 112-kapo vsaj 84 skupnih točk, sicer je **oddaljena**. V vsaki smeri razporedimo velikosti treh vzporednih nivojev padajoče kot r,s,t. Zapis 42+ šteje posamezne hiperravnine z vsaj 42 točkami.

* Po [OD98 §§1–3,5](https://github.com/Freeky7819/vmes-lab/blob/b6aaba65a778a1273ca1e0c42fd3c1c50821f299/ros/testi/X-20261220-kape-zunaj/OD98.md) dva vzporedna nivoja 42+ pri vsaj 98 točkah silita v 112-kapo. Bližina sama dopušča tudi točke zunaj take kape. Pri oddaljeni je s≤41 in med vsemi smermi je največ en nivo 42+. Za nevzporedni del preverimo 648 blokov. Iz večje oddaljene kape lahko ohranimo oba nivoja in izbrišemo drugje do 98, saj je v njuni uniji največ 90 točk. Brisanje ohrani oddaljenost.
* [OZKI100](OZKI100.md) pri oddaljeni 100-kapi izključi nevzporedni hiperravnini s po 41 točkami. V korakih 7 in 24 preverimo **vseh pet razredov in vseh 3.636 blokov**. V [načinih 16, 15, 10](rezultati/ozki100_tri.txt) je 2.128 + 250 + 1.012 = 3.390 blokov. V [načinih 5 in r](rezultati/ozki100_druga.txt) je še 216 + 30 = 246 blokov. Vse 41-hiperravnine so torej vzporedne, kar da največ eno smer z 41. Pri 101 lahko izbrišemo točko zunaj unije dveh takih hiperravnin.
* [STO_ENA §§1,2,4,5](https://github.com/Freeky7819/vmes-lab/blob/b6aaba65a778a1273ca1e0c42fd3c1c50821f299/ros/testi/X-20261220-kape-zunaj/STO_ENA.md), [DVE41 §4](https://github.com/Freeky7819/vmes-lab/blob/b6aaba65a778a1273ca1e0c42fd3c1c50821f299/ros/testi/X-20261220-kape-zunaj/DVE41.md) in [OZKI101](https://github.com/Freeky7819/vmes-lab/blob/b6aaba65a778a1273ca1e0c42fd3c1c50821f299/ros/testi/X-20261220-kape-zunaj/OZKI101.md) pokrijejo še preostale primere pri oddaljeni 101. Pri r≥43 odpade s=41. Pregled stikov ima 481 blokov ter 14 primerov cen. Za nevzporedne mešane pare 42+ in 41 je pri presekih 10–14 še 262 blokov, pri manjših še `ostali.py`, vključno z 8.424 slikami pri enojcu. Za 41 proti 41 do preseka 9 dodatno ponovimo načina 5 in r v Z, z 216 in 30 bloki. Vsi nivoji velikosti vsaj 41 torej pripadajo največ eni smeri. Pri r≥43 pregled 143 tipov in 376.272.675 leg iz `pregled101.py` izključi rez z vsaj 17 točkami v sosednjem nivoju. Po REZ40 dobimo s≤39.

### Zakaj mora nastopiti eden od 361 stikov

[ISTI_VEKTOR Senc](https://github.com/Freeky7819/vmes-lab/blob/b6aaba65a778a1273ca1e0c42fd3c1c50821f299/ros/testi/X-20261220-kape-skupna-forma/ISTI_VEKTOR.md) iz preostalih 98 profilov prisili P=(40,40,21), Q=(40,39,22) ali R=(40,38,23). Pri 40-kapi v enem nivoju v vseh 121 smereh ohrani **isti vektor**. Pri P je to vsota točk nivoja 21, pri Q vsota točk nivoja 39, pri R vsota treh težišč v skupnih koordinatah. Tabela cene upošteva še lego vektorja glede na prerez. Za vsako tabelo program preveri 6.326·243 = 1.537.218 možnosti. Dobimo 185 šestork, če je P prisoten, in 176 brez P. Izračun je v prvem podukazu koraka 47. Logično je predpostavka za naslednji sklep. [Izbor](https://github.com/Freeky7819/vmes-lab/blob/b6aaba65a778a1273ca1e0c42fd3c1c50821f299/ros/testi/X-20261220-kape-skupna-forma/izbor361.json) je v datoteki in se ob koncu preveri glede na obe strani.

### Kako odpadejo vsi stiki

[PORAVNAVE40](PORAVNAVE40.md) in [OSI40](OSI40.md) obdelata 517.127 pojavitev skupne celice velikosti 16–20 in 913 predlog. [STIKPQR](STIKPQR.md) upošteva obe izbiri 40 pri P, orientacije in vse dopustne preostale štirice velikosti v mreži 3 × 3. Seznam 361 oznak se združi v 76 skupin. Za vsak par osi in vsako še možno štirico je treba izključiti vsako oddaljeno dopolnitev. Ko najdemo dopolnitev, izrecno preverimo predlagano 112-kapo M. Oddaljena 101-kapa bi imela zunaj te M vsaj 18 točk. S tem pogojem ponovno preiščemo možnosti. Neuspešna rekonstrukcija priče ali preživela dopolnitev bi pustila odprt primer.

| Bloki | Pari osi | Obiski vozlišč | Uspešne konstrukcije prič | Odprto |
|---:|---:|---:|---:|---:|
| 15.666 | 4.032.884.699 | 108.189.365.241 | 86.779.310 | **0** |

[Potrdilo](stikpqr.json) s [ponovitvijo C++](rezultati/stikpqr_cpp.txt) preveri ujemanje vsake vrstice. Priče se smejo ponoviti. Zgolj primerjava glav in števcev iz potrdila ne dokazuje izčrpnosti iskanja. Počasna alternativa korakoma 32–33 v A je `python -I -S -B -X utf8 stikpqr.py --izbor ../../X-20261220-kape-skupna-forma/izbor361.json --python`. [Preizkus te alternative](rezultati/stikpqr_python.txt) je zajel enajst blokov s 4.328.732 pari osi.

**Posledica.** V F₃⁶ ni oddaljene 101-kape. Vsaka večja kapa vsebuje 101 točko in je tudi sama bližnja. Po PRESEK ima vsaka bližnja kapa z vsaj 99 točkami zunaj izbrane M največ eno točko, od 104 dalje nobene. Tako dobimo tudi stara vhoda P102 in P103. Prejšnjih 64 stikov za 102 v tej poti ne potrebujemo.

## 4. Prehod v sedem razsežnosti

Pri bližnji kapi z vsaj 99 točkami je vsaka trojica velikosti po ustrezni permutaciji po koordinatah navzgor omejena s trojico M. Ta ima 56 posebnih smeri (22,45,45) in 308 navadnih (40,36,36). Razlog za omejitev je [popolnost vsakega nivoja](https://github.com/Freeky7819/vmes-lab/blob/b6aaba65a778a1273ca1e0c42fd3c1c50821f299/ros/testi/X-20261220-kape-isti-dvig/PRAG.md). Če ena zunanja točka pade vanj, mora iz tega nivoja manjkati vsaj ena točka. `popolni.py` preveri 364·617 = 224.588 parov smeri in zunanje točke. Pri bližnji 98-kapi [PRESEK98](PRESEK98.md) da do dve zunanji točki. V vsaj 56 smereh je tedaj najmanjši nivo velik največ 23.

### Še dva vhoda pri 99 in 100

* [DVA_PARA](https://github.com/Freeky7819/vmes-lab/blob/b6aaba65a778a1273ca1e0c42fd3c1c50821f299/ros/testi/X-20261220-kape-isti-dvig/DVA_PARA.md) za oddaljeno kapo velikosti n=99 ali 100 da največ eno smer z dvema vzporednima hiperravninama s po 41 točkami. Uporabimo izvedbo [PARA_STD](https://github.com/Freeky7819/vmes-lab/blob/b6aaba65a778a1273ca1e0c42fd3c1c50821f299/ros/testi/X-20261220-kape-smeri-261/PARA_STD.md) brez NumPy in Numbe. Ta ponovi pregled osmih izbrisov na 22 zrcalnih in 1.905.002 drugih parih, nato 382 in 500 blokov pri 99 in 100. Odprtih primerov je nič. Pri MSVC za ta del potrebujemo POPCNT.
* [VLAKNA](https://github.com/Freeky7819/vmes-lab/blob/b6aaba65a778a1273ca1e0c42fd3c1c50821f299/ros/testi/X-20261220-kape-zunaj/VLAKNA.md) za poljubno kapo z vsaj 97 točkami v F₃⁶ da največ 37 dvojnih vlaken pri projekciji vzdolž vsakega neničelnega vektorja. Uporablja klasifikacijo 41-kap in štetje prostih mest po največ treh izbrisih. V §6 je tudi pot, ki tega podatka pri končnem razcepu ne potrebuje.

### Prva smer in skupne mreže

Naj bo T domnevna 261-kapa, N=261, S=Σₓ∈T x. Črka S v formulah pomeni vektor. Med 1.093 smermi, to je normalami do predznaka, izberemo profil p=(a,b,c) padajočih velikosti treh nivojev. Seznam vseh 507 številskih možnosti uporablja a≤112. Za

    V(p) = a²+b²+c²−ab−bc−ca,    W(p) = (3a−N)(3b−N)(3c−N)

velja ΣV=N(2187−N)/2 in ΣW=N(2187−N²) po [MEJA](MEJA.md). Pogoj V>0 in W·ΣV≤V·ΣW izbere 139 možnosti. Po [MOD9_261](MOD9_261.md) smemo **samo za izbor prve smeri** odstraniti tri

    (105,96,60), (101,97,63), (99,98,64).

Med preostalimi **136** v množici C je vsaj en prisoten profil. Dokaz primerja celotno vsoto 2016 V+29 W, ki je 7.653.042, z nujnim prispevkom smeri zunaj C ob domnevi, da so vse zunaj. Na Ann(S) meri kvadratno formo, na podprostoru njenih ničel pa po potrebi kubični in četrti red po modulu 9. Spodnji vsoti 8.328.096 pri S≠0 in 8.817.984 pri S=0 sta obe preveliki.

**Prvi** je leksikografsko največji prisotni profil iz C. Za vsako smer e je 364 projektivnih premic skozi e. Mreža 3 × 3 na taki premici ima vrstice x,y,z, ki razčlenijo tri nivoje X,Y,Z osnovne smeri. Preostale tri smeri f imajo za j∈F₃ po tri velikosti

    xᵢ + y_{i+j} + z_{i−j},    i∈F₃.

Vsaka smer razen e se pojavi na eni sami od teh premic. Zato lahko v mreži izločimo katerikoli **splošno prepovedan** prečni profil. Pri preizkusu določenega prvega profila smemo izločiti še vse večje člane C. Velja tudi obratni korak, ki je pomemben pri (101,99,61). Če so vsi večji člani C že izločeni in trenutni profil ne more biti prvi, se sploh ne more pojaviti.

V posamični veji izberemo celoštevilsko ceno za mrežo. Momentne enakosti dajo člene s skupno vsoto nič. Vsak drug člen mora imeti utemeljeno nenegativno vsoto z uporabljeno utežjo. Pri razcepu po histogramih zadošča, da za vsak resnični histogram vsaj ena cena izpolni to zahtevo. Če je ustrezna cena na vseh dopustnih mrežah te veje strogo negativna, sledi protislovje. Pri nekaterih korakih Senc in v §5 je treba sešteti še po vseh pojavih istega profila. Natančne cene in pogoji za izpuščanje mrež so v posameznih dokazih. Reševalnike smo uporabili pri iskanju uteži.

### Vseh 29 podukazov koraka 47

Ukazi v tabeli uporabljajo enako predpono za Python kot v §1. Vsi razen prvega so brez argumentov. V A pripadajo programu `ime.py` praviloma `IME.md`, `ime.json` in `rezultati/ime.txt`. Pri Sencah so nekatere uteži v kodi. [veriga260.py](veriga260.py) primerja vsak izpis z referenčnim in posebej izračuna preseke seznamov. Nekateri dokumenti opisujejo še odprto stanje ob nastanku posameznega koraka. Za vrstni red in končni obseg velja spodnja tabela.

| Št. | Mapa in program | Kaj iz njega potrebujemo |
|---:|---|---|
| 1 | V, [isti_vektor.py](https://github.com/Freeky7819/vmes-lab/blob/b6aaba65a778a1273ca1e0c42fd3c1c50821f299/ros/testi/X-20261220-kape-skupna-forma/ISTI_VEKTOR.md) `../X-20261219-kape-kompas/astra/modeli40.json izbor361.json --direct` | Izbira 361 za §3 |
| 2 | D, [popolni.py](https://github.com/Freeky7819/vmes-lab/blob/b6aaba65a778a1273ca1e0c42fd3c1c50821f299/ros/testi/X-20261220-kape-isti-dvig/PRAG.md) | Popolnost vseh nivojev M |
| 3 | A, [presek98.py](PRESEK98.md) | Največ dve izjemi pri bližnji 98-kapi |
| 4 | Z, [vlakna.py](https://github.com/Freeky7819/vmes-lab/blob/b6aaba65a778a1273ca1e0c42fd3c1c50821f299/ros/testi/X-20261220-kape-zunaj/VLAKNA.md) | Največ 37 dvojnih vlaken |
| 5 | A, [mod9_261.py](MOD9_261.md) | Seznam C s 136 profili |
| 6 | A, [vrh261.py](VRH261.md) | 73 prepovedi po razmiku in 26 po mrežah. V C ostane 41 |
| 7 | A, [rang261.py](RANG261.md) | Izloči (108,98,55) in (108,97,56). Ostane 39 |
| 8 | A, [dvojni261.py](DVOJNI261.md) | Po obeh središčih b≤100 v vsaki smeri. Ostane 34 |
| 9 | A, [vrh2_261.py](VRH2_261.md) | Še 4 in 7 splošnih prepovedi. Ostane 23 |
| 10 | A, [vrh3_261.py](VRH3_261.md) | Še tri, tudi (108,96,57). Ostane 20 |
| 11 | A, [obe261.py](OBE261.md) | Nujna oddaljenost drugega nivoja za navedene 99 in 100 |
| 12 | A, [energija261.py](ENERGIJA261.md) | Izloči (106,96,59) z energijo Z na ničlah forme Y. Ostane 19 |
| 13 | A, [vrh4_261.py](VRH4_261.md) | Še štiri izločitve. Ostane 15 |
| 14 | A, [obe98_261.py](OBE98_261.md) | Y velikosti 98 pri a od 101 do 104 ni vsebovana v M |
| 15 | A, [devet261.py](DEVET261.md) | V 9-kapi v štirih dimenzijah so vsaj trije pari na Hammingovi razdalji tri |
| 16 | A, [vrh5_261.py](VRH5_261.md) | Še sedem izločitev. V C ostane osem |
| 17 | A, [vrh6_261.py](VRH6_261.md) | Skupaj 136 splošnih prepovedi B, med njimi 132 v C |
| 18 | A, [prag105.py](PRAG105.md) | (105,96,60) zahteva v C vsaj (102,100,59) |
| 19 | A, [prag101i.py](PRAG101I.md) | (101,97,63) zahteva v C vsaj (100,100,61) |
| 20 | V, [skupaj_kj.py](https://github.com/Freeky7819/vmes-lab/blob/b6aaba65a778a1273ca1e0c42fd3c1c50821f299/ros/testi/X-20261220-kape-skupna-forma/SKUPAJ_KJ.md) | Izloči prva K in J |
| 21 | V, [prvi_i261.py](https://github.com/Freeky7819/vmes-lab/blob/b6aaba65a778a1273ca1e0c42fd3c1c50821f299/ros/testi/X-20261220-kape-skupna-forma/PRVI_I261.md) | Pri prvem I mora biti v vsakem I drugi veliki nivo oddaljen |
| 22 | V, [sredisce_i.py](https://github.com/Freeky7819/vmes-lab/blob/b6aaba65a778a1273ca1e0c42fd3c1c50821f299/ros/testi/X-20261220-kape-skupna-forma/SREDISCE_I.md) | Pod istim pogojem še prvi veliki nivo |
| 23 | W, [prvi_i.py](https://github.com/Freeky7819/vmes-lab/blob/b6aaba65a778a1273ca1e0c42fd3c1c50821f299/ros/testi/X-20261220-kape-smeri-261/PRVI_I.md) | Izloči prvi I s petimi formami in dvema vsotama kvadratov |
| 24 | W, [obe_sredisci.py](https://github.com/Freeky7819/vmes-lab/blob/b6aaba65a778a1273ca1e0c42fd3c1c50821f299/ros/testi/X-20261220-kape-smeri-261/OBE_SREDISCI.md) | Pri prvem H sta v vsakem H obe 100-kapi oddaljeni |
| 25 | A, [obrobje261.py](OBROBJE261.md) | Dodatnih 64 splošnih prepovedi zunaj C. Skupaj 201 |
| 26 | A, [obrobje2_261.py](OBROBJE2_261.md) | Še štiri zunaj C pri a=103. Skupaj 205 |
| 27 | A, [razprsenost261.py](RAZPRSENOST261.md) | Izloči S=0 za vse h |
| 28 | A, [pogostost261.py](POGOSTOST261.md) | Pri S≠0 ostane 3≤h≤14 |
| 29 | A, [zadnjih261.py](ZADNJIH261.md) | Izloči vseh dvanajst vrednosti |

### Zakaj od 136 ostane samo H

Pri podukazu 7 sama neodvisnost dveh vektorjev ne izloči zadnjega histograma pri (108,97,56). Zato za vsako od osmih možnosti izbrisa štirih točk iz M preizkusimo vseh 726 možnosti drugega vektorja zunaj premice prvega. Isti vektor mora veljati v vseh 364 normalah. Tako dobimo 150 označenih histogramov dolžine 54 in šest cen, ki jih skupaj pokrijejo. V podukazu 9 uporabimo še 10.968 histogramov za šest izbrisov in prenos na več izbrisov s povprečenjem po šestpodmnožicah. V podukazu 11 pri (101,99,61) in X⊆M potrebujemo predpostavko, da je profil prvi. Podukaz 17 jo lahko uporabi šele po izločitvi vseh večjih članov C, torej ob 134 prepovedih v njegovi veji M. Glej [vrstni red](VRH6_261.md).

Po podukazu 17 ostanejo v C∖B natanko

    K=(99,99,63),  J=(100,98,63),  I=(100,99,62),  H=(100,100,61).

Če bi bil prvi K ali J, dobimo protislovje s podukazom 20. Pri prvem I sta prepovedani še izjemi iz 18 in 19. Skupaj s štirimi profili (a,95,166−a) za a=109,…,112 iz podukaza 6 je to šest dodatnih prepovedi zunaj C. Pri vsakem I uporabimo oddaljenost obeh velikih nivojev iz 21–22. Podukaz 23 sešteje cene vseh pogledov I na isti premici, z 1, 2 ali 3 smermi I. Za 3.332.614, 41.990 in 84 predstavnikov so vsi trije maksimumi strogo negativni.

Torej je prvi H. V drugih smereh so **K, J in I še vedno dovoljeni**, enako (101,97,63) in (99,98,64). Podukaz 24 uporabi 18 in štiri zunanje prepovedi iz 6. Preveri 4.209.530 oznak za primer z enim bližnjim nivojem in 5.380.002 za primer z dvema. V vseh H morata biti oba velika nivoja oddaljena. Število h smeri H je vsaj ena.

Za preizkus S=0 zadošča seznam B₀=B∪{(105,96,60)} dolžine 137. Za S≠0 dodamo prepovedi iz 25–26. Oba sklopa uporabita le B₀. Skupaj na 36.095.502 in 34.876.836 mrežah s ponovitvami dobimo še 64 in 4 prepovedi. Seznam B₁ ima **205** elementov, od tega 73 zunaj C. V njem je presek s C isti kot pred razširitvijo. Dodatnih pogojev o tipu pri 101 in 102 iz podukaza 26 ne štejemo med prepovedi.

## 5. Skupni zadnji korak za H

### Kaj o objektu vidijo vsi pogledi hkrati

Za vsako smer e profila H naj bo Zₑ množica točk na njenem malem nivoju. Pišimo E za množico vseh teh smeri, h=|E| in c=61. Funkcijo štejemo na **točkah T**. Njena vsota je nič.

    D(x) = Σ_{e∈E} (N [x∈Zₑ] − c).

Za vsako od vseh 1.093 smeri f in vsak od treh nivojev j s točkami T_{f,j} in velikostjo s_{f,j} zapišemo

    A(e,f,j) = N |Zₑ ∩ T_{f,j}| − c s_{f,j},
    L(f,j) = Σ_{x∈T_{f,j}} D(x) = Σ_{e∈E} A(e,f,j),
    G = Σ_{f∈E} L(f,mali).

Množenje D(x) z lastno definicijo in seštevanje po x dasta Σₓ D(x)²=N G. V vsoti Σ_{f,j} L(f,j)² se diagonalni členi pojavijo 1.093-krat, različni točki pa sta skupaj na nivoju za 364 smeri. Ker je ΣₓD(x)=0, je ta vsota enaka **729 N G**.

Vsakemu profilu f priredimo tri cela števila β, po eno za vsako velikost nivoja, izenačenim velikostim enaka. Privzeta vrednost je nič. Izbira β je za vse e ista, tudi ko drugače uredimo vrstice ali stolpce. Postavimo

    Tβ = 2 Σ_{f,j} β(f,j) L(f,j) − h Σ_{f,j} β(f,j)².

Pri h≥k>0 velja

    729 N G − k Tβ
      = Σ_{f,j} (L(f,j)−k β(f,j))² + k(h−k) Σ_{f,j} β(f,j)² ≥ 0.

To je uporabna oblika Parsevalove identitete, ki jo je med preverjanjem predlagala tudi druga stran. Zadošča spodnji prag k za cel interval. Prištejemo lahko ločen člen za zgornji prag.

### Od kvadratov do celih števil na eni mreži

Pri izbranem e∈E naj bo P množica preostalih treh smeri na projektivni premici skozi e. Mreža iz §4 določa |Zₑ∩T_{f,i}| s tretjim seštevancem z_{i−j}. Na diagonali e=f so vrednosti A enake −6.100, −6.100 in 12.200. Vpeljemo količine

    F(e,f) = Σ_j (2 β(f,j) A(e,f,j) − β(f,j)²),
    n = 1 + 364 |P∩E|,
    g = c(N−c) + 364 Σ_{f∈P∩E} A(e,f,mali),
    t = F(e,e) + 364 Σ_{f∈P} F(e,f).

Povprečje n po 364 premicah je pri vsakem e enako h. Šele **vsota povprečij po vseh e∈E** da iz g vrednost G in iz t vrednost Tβ. Zato na celoti smemo uporabiti g ter 729 N g−k t z nenegativnima utežema. Dodamo še n−k in u−n za preizkušeni interval k≤h≤u. Posamezne mreže ne zavržemo zaradi n zunaj intervala.

Če je S=0, je nujno x₁−x₂+y₁−y₂+z₁−z₂=0 po modulu 3. Če je S≠0, leži S v prostoru razlik vsakega H, saj imajo vsi trije števci ostanek 1. Tedaj ima ta odčitek točno 121 ničel na 364 smereh. V drugi veji uporabimo tudi projekcijo vzdolž S. Natančno normalizacijo, dodatne cene na ničlah kvadratnih form in razpored polj v potrdilih opisujeta [RAZPRSENOST261](RAZPRSENOST261.md) in [POGOSTOST261](POGOSTOST261.md).

| Vsota točk | h | Seznam | Mrež | Največja skupna cena |
|---|---:|---|---:|---:|
| S=0 | 1–44 | B₀ | 1.100.459 | −64.408.029.360.739.810.883.261 |
| S=0 | 45–1.093 | B₀ | 1.100.459 | −68.484.453.880.709.315.761.323 |
| S≠0 | 1–2 | B₁ | 2.979.130 | −8.813.390.883.647.833.058.544 |
| S≠0 | 3 | B₁ | 2.979.130 | −8.671.374.084.916.631.953.920 |
| S≠0 | 4–5 | B₁ | 2.979.130 | −1.340.713.605.574.478.905.870 |
| S≠0 | 6–14 | B₁ | 2.979.130 | −4.941.238.877.603.578.001.784 |
| S≠0 | 15–1.093 | B₁ | 2.979.130 | −18.439.607.326.255.653.295.125 |

V vseh **17.096.568 vrednotenjih s ponovitvami** je cena strogo negativna. Ker je h≥1, bi moral pravi objekt prispevati vsaj en snop, po seštevanju vseh pa bi bila cena nenegativna. To je protislovje za vsako možnost S in h.

**Sklep.** Ob vhodih iz §§2–4 je 261-kapa v F₃⁷ nemogoča. Vsaka večja kapa bi vsebovala 261 točk z isto lastnostjo. Zadnji štirje izpisi skupnega overitelja so

```text
S=0 preverjenih vrednosti h 1093 nepokritih 0
S≠0 preverjenih vrednosti h 1093 nepokritih 0
Preverjenih programov 29
Ob vhodih VERIGA260.md je a(7) <= 260
```

## 6. Kaj je bilo ponovljeno in kaj še potrebuje presojo

* **Skupni sklep.** V novem izvozu A in S smo izvedli vseh 29 programov in dobili [848 vrstic](rezultati/veriga260.txt). Z [drugim zagonom](rezultati/ponovi260.txt) prek `ponovi260.py` v ločenem svežem izvozu z `-j 4` se je ujemalo vseh 848 po poenotenju koncev vrstic. Tudi `seznam`, `osnove`, `glave` in [`para --gcc`](rezultati/para260.txt) so uspešno končani, pri obeh delih PARA_STD se je ujemalo vseh 3 + 6 referenčnih vrstic. V obeh priloženih dnevnikih je lokalna pot do tolmača skrajšana v `python`. Uporabili smo 64-bitni Windows, CPython 3.12 in za ta prevod g++ iz [w64devkit 2.12.1](https://github.com/skeeto/w64devkit/releases/tag/v2.12.1).
* **Geometrija po delih.** V tej rundi smo v dveh delih ponovili vseh pet načinov OZKI100 iz [PONOVITEV_S260](PONOVITEV_S260.md), vseh [648 blokov OD98](rezultati/od98_ponovitev.txt), pregled 376.272.675 leg pri 101, celotno tvorbo modelov 40 in preostalih velikosti ter račune na 27.314.496 legah v `dalje.py`. Pri STIKPQR sta dve razdelitvi opravil na istem jedru C++ dali enake vrstice. [Drugi tek](rezultati/stikpqr_cpp.txt) je uporabil `--cpp -j 7`. Za samostojno izvedbo v Pythonu je bil preverjen vzorec štirih blokov iz §3. Pri primerjavi skupnih vhodov med posnetkoma iz VERIGA261 in tukajšnjima A in S so se od že obstoječih datotek spremenili samo zapisi v Markdownu. Celotnih 47 korakov nismo ponovno izvedli v enem neprekinjenem klicu `celota`.
* **Druga implementacija zadnje tabele.** Sence so v [SEDEM](https://github.com/Freeky7819/vmes-lab/blob/8ec855f4fb8bd52f76cf69ec2b2b1403010e2474/ros/testi/X-20261220-kape-smeri-261/SEDEM.md) z ločeno implementacijo dobile enakih sedem maksimumov. Ta preizkus pozna metodo ter prevzame potrdila in predhodne leme. Ne predstavlja slepe recenzije celote.
* **Dve preverjeni zamenjavi.** [BREZ37](BREZ37.md), v [ločenem posnetku](https://github.com/Freeky7819/vmes-lab/blob/a575425acbd645ff491a231b0e0577b04399df69/ros/testi/X-20261219-kape-kompas/astra/BREZ37.md), lahko po podukazu 27 nadomesti 28 in 29 s šestimi intervali pri S≠0 brez zgornjih cen za vlakna. V mapi A izvedemo `python -I -S -B -X utf8 brez37.py` z njegovim JSON. Druga možnost po 28 je [PREMICA_HI](https://github.com/Freeky7819/vmes-lab/blob/3407f11c6075c73f6f318df91c482e4b14a9094f/ros/testi/X-20261220-kape-smeri-261/PREMICA_HI.md) in [PARSEVAL_I](https://github.com/Freeky7819/vmes-lab/blob/3407f11c6075c73f6f318df91c482e4b14a9094f/ros/testi/X-20261220-kape-smeri-261/PARSEVAL_I.md) iz W pri S′=3407f11c6075c73f6f318df91c482e4b14a9094f. Za število i smeri I dobimo 11h+5i>644, od tod ob h≤14 sledi i≥99, drugi program da i≤98. [Ponovljenih je vseh 36 vrstic](PONOVITEV_S260.md). Obe zamenjavi sta zunaj osnovne poti s 47 koraki.
* **Recenzija.** Potrebni so pregled izčrpnosti slik in poravnav, vseh omejitev v globinskem iskanju, pokritja pri izjemah, prehoda iz lokalne v skupno ceno in razlikovanja med splošno prepovedjo ter pogojem na prvi profil. `bridge` preverja isti izbor 361 oznak in ujemanje seznamov med vejama, `intervals` pa izračuna pokritje obeh razcepov. Matematični pomen teh povezav je utemeljen tukaj in v povezanih dokazih. Programi ne formalizirajo vseh sklepanj v dokazovalniku.

**Kontrolne vsote SHA-256 za vsebino iz Gita z LF pri R**

```text
bca2adf9d647a35a41b655ec587a09a947005c4970db8222510860fe8f1d00a3  ponovi260.py
dc5d00e1316a39832607171f0174603f19f2155787d774b44e2652f3e48854f1  veriga260.py
9eb92c1c191a848af2601e878b64fff95952aba7c7885f6e0bdce3b90624187f  rezultati/veriga260.txt
```

**Prispevki.** Lokalni rezultati in skupni programi iz obeh prejšnjih verig so uporabljeni z navedenimi vhodi. Sence so prispevale ISTI_VEKTOR, PARA_STD, VLAKNA, prve K, J in I, nujnost obeh oddaljenih 100-kap ter pristop s kvadrati vsot po malih nivojih. Astra je sestavila katalog in stike pri 40, STIKPQR, MOD9_261, izločitve do štirih profilov, pragova in obrobje, razširitev na vse nivoje v §5, sedem celoštevilskih cen ter skupno ponovitev. Raziskave pri **260 točkah za cilj 259** so ločene. Noben tak rezultat ni uporabljen v tej verigi.
