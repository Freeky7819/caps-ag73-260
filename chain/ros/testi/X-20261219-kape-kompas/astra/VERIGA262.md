# Od vhodov do 236 ≤ a(7) ≤ 262

**zamrznjeno na commitih A=1fcfb3c56332ce46dc11c5551ff67f638ec1c802 S=5a04310bf8a88be7e90f310208afb6f7504d41bf**

20. decembra 2026. **Izrek ob spodaj navedenih vhodih.** Za največjo množico točk v F₃⁷ brez treh različnih točk z vsoto nič velja 236 ≤ a(7) ≤ 262. Za spodnjo mejo zadošča preveritev vseh 27.730 parov [znane konstrukcije Calderbanka in Fishburna](https://doi.org/10.1007/BF01388452). Za zgornjo mejo je treba preveriti geometrijske in klasifikacijske vhode ter sklep pri 263 točkah. Rezultat označujemo kot kandidata do neodvisne presoje vseh teh sestavin. Prednosti pred drugimi deli ne uveljavljamo.

| Posnetek | Veja | Vsebina |
|---|---|---|
| [A](https://github.com/Freeky7819/vmes-lab/commit/1fcfb3c56332ce46dc11c5551ff67f638ec1c802) | `run/X-20261219-kape-kompas-astra` v [#268](https://github.com/Freeky7819/vmes-lab/pull/268) | [astra](https://github.com/Freeky7819/vmes-lab/tree/1fcfb3c56332ce46dc11c5551ff67f638ec1c802/ros/testi/X-20261219-kape-kompas/astra) in [pogledi](https://github.com/Freeky7819/vmes-lab/tree/1fcfb3c56332ce46dc11c5551ff67f638ec1c802/ros/testi/X-20261219-kape-pogledi) |
| [S](https://github.com/Freeky7819/vmes-lab/commit/5a04310bf8a88be7e90f310208afb6f7504d41bf) | `agent/codex/X-20261220-kape-isti-rez` v [#280](https://github.com/Freeky7819/vmes-lab/pull/280) | [isti dvig](https://github.com/Freeky7819/vmes-lab/tree/5a04310bf8a88be7e90f310208afb6f7504d41bf/ros/testi/X-20261220-kape-isti-dvig), [geometrija](https://github.com/Freeky7819/vmes-lab/tree/5a04310bf8a88be7e90f310208afb6f7504d41bf/ros/testi/X-20261220-kape-zunaj) in [znotraj](https://github.com/Freeky7819/vmes-lab/tree/5a04310bf8a88be7e90f310208afb6f7504d41bf/ros/testi/X-20261219-kape-sence/znotraj) |

S vsebuje tudi geometrijo iz [#267](https://github.com/Freeky7819/vmes-lab/pull/267) pri `b6731a191c4d78379d2bd08e0911ed75e3f6794c`. Datoteke obeh geometrijskih map so tam enake. Mapa `X-20261220-kape-isti-dvig` ima drugo ime kot veja, na kateri je. Za ponovitev zadoščata A in S. Uporabimo točna posnetka, četudi sta se veji medtem premaknili.

[297 vrstic pričakovanega izpisa](rezultati/veriga262.txt) · [glavni overitelj](veriga262.py) · [priprava in ponovitev](ponovi262.py) · [predhodna veriga](VERIGA.md) · [preverjanje uvozov](uvozi262.py)

A in S določata vhodne datoteke. Ta recept in pomožni program za izvoz sta zaradi navedbe že znanih identifikatorjev objavljena v naslednjem commitu. Za zagon uporabimo pomožni program ob **tem** dokumentu v #268. V posnetku A je starejše besedilo recepta. Njegovih štirih posnetkov ne mešamo s spodnjima. Vsa nadaljnja raziskava za 261 je ločena od teh vhodov.

## 1. Ponovitev z enim programom

Iz korena klona vmes-lab, ki vsebuje ta dokument in [ponovi262.py](ponovi262.py), prenesemo oba vrhova PR. Program bere lokalne Gitove objekte. Ciljna mapa mora biti nova in njena nadrejena mapa mora obstajati. Za spodnje primere na Windows je to D:\Projekti. Vsak zagon naredi ločen izvoz in v njem preveri vsebino vsake datoteke proti izbranemu objektu v Gitu.

```powershell
git fetch --no-tags origin refs/pull/268/head refs/pull/280/head
$program = 'ros/testi/X-20261219-kape-kompas/astra/ponovi262.py'
python -I -S -B -X utf8 $program D:\Projekti\kape262-osnove osnove
python -I -S -B -X utf8 $program D:\Projekti\kape262-konec zakljucek --presek98 4
python -I -S -B -X utf8 $program D:\Projekti\kape262-vse celota --presek98 4
```

Izberemo enega od obsegov.

| Obseg | Delo |
|---|---|
| `seznam` | Izvozi, preveri datoteke in izpiše vse ukaze po vrsti, brez računanja. |
| `osnove` | Preizkusi oba vrstna reda uvozov, preveri 236 točk, Astrino lokalno ceno STIK40, seznam 64 in primerjavo njegovega pokritja z arhivi. |
| `zakljucek` | Zažene samo veriga262.py in zahteva ujemanje vseh 297 vrstic z referenco po poenotenju koncev vrstic. |
| `celota` | Osnove, modeli, prevajanje, geometrija, vsi potrebni stiki, ponovni pregled pokritja in zaključek. |

Za Python uporabljamo 3.10+ in standardno knjižnico. Za izvoz potrebujemo Git in tar. Za celoto je na Windows predvideno okolje x64 Developer PowerShell za Visual Studio 2022 s procesorjem AVX2. Na Linuxu pomožni program izbere `g++ -O3 -std=c++17 -pthread`, imena izvršljivih datotek obdrži s končnico `.exe`. Primer za Linux iz korena klona po istem prenosu vej je

```sh
python3 -I -S -B -X utf8 ros/testi/X-20261219-kape-kompas/astra/ponovi262.py ./kape262-linux celota --presek98 4
```

**Meje za vzporednost.** `stik102.py` in njegov klic iz `stik101.py` sprejmeta **1 do 16** delavcev, enako `ozki101.py`. `pregled.py`, `pregled101.py` in `pregled102.py` sprejmejo **1 do 32**. Za to pot zadoščata stik101 in pregled101. Možnost `--presek98` ureja samo PRESEK98, privzeto 1. Števila 98, 16, 17, 18 in 19 v posameznih drugih ukazih označujejo tudi velikosti in jih ne nadomeščamo s številom jeder.

### Hitri zaključek v že sestavljenem drevesu

V mapi astra z istima posnetkoma A in S uporabimo

```text
python -I -S -B -X utf8 uvozi262.py
python -I -S -B -X utf8 veriga262.py ../../X-20261220-kape-isti-dvig
```

`veriga262.py` sprejme tudi absolutno pot in neobvezno število delavcev. Uvozi (`popolni.py`, `overi_i.py`, `overi_h.py`, `f_blizu.py`, `visoki.py`, `prva_e.py`) so iz S. V A uporabi `presek98.json`, `vrh263.json`, `blizuEF263.json`, `obE263.json`, `izjema263.json` in `nekrit263.json` ter podporne module in podatke za histograme. Ta zagon preverja cene in pokritost sklepnega dela. Predhodni C++ pregledi ostanejo ločeni.

**Popravek imen.** Datoteka Astre je `stik40_astra.py`. Podatki so še vedno v `stik40.json`. Popravljeni so `skupaj102.py`, `petqq.py` in `polni40.py`. Edini `stik40.py` v skupnem drevesu pripada Sencam in iz njega `os43.py` uvozi `models`. Pri starem izvozu lahko datoteka z opuščenim imenom ostane na disku. Uporabimo prazen imenik. [Preizkus](uvozi262.py) preveri identiteto obeh funkcij in poti datotek v dveh novih procesih.

## 2. Vhodi in njihov izvor

**Prevzeto.** Uporabimo največje velikosti 20, 45, 112 in afino enoličnost pri teh velikostih v razsežnostih 4, 5 in 6. Za velikost 20 da [MASA64](MASA64.md) tudi neodvisno izpeljavo, ki jo lahko zaženemo že po izvozu iz §1. Viri so [Edel in sod.](https://doi.org/10.1006/jcta.2002.3261), [Potechin](https://doi.org/10.1007/s10623-007-9132-z) in [Thackeray do dimenzije 7](https://arxiv.org/abs/2206.09804v1). V F₃⁵ potrebujemo tudi dopolnitev od 42 do 45 razen izjemne 42-kape Δ, omejitve za 41-kape in izčrpnost razvrstitve iz [Thackerayjevega izreka 6.3, tabele 2 in računske priloge](https://arxiv.org/abs/2206.09719v1). Podrobnosti, vključno s štirimi prepovedanimi profili pri 41, so v [MEJA](MEJA.md) in [DOPOLNITEV](DOPOLNITEV.md). Modeli vsebujejo tudi družino (20,20,1). Preverjanje vsake dane kape samo po sebi še ne dokazuje izčrpnosti tega seznama.

Za zgornjo mejo potrebujemo več. [PARI](PARI.md), [BLIZU](BLIZU.md), [PRESEK](PRESEK.md) in [RAZMIK](RAZMIK.md) obravnavajo velike preseke z modelom 112, izjeme, izbrise in velikost komplementa vsote dveh slojev. [DVOJICA](DVOJICA.md), [NUJNI102](NUJNI102.md) in [ODBOJ](ODBOJ.md) dajejo lokalne omejitve za starše velikosti 45. Širši zagon v §4 vključuje tudi zgodovinske vmesne izide in kontrole. V končno verigo vstopajo le lokalne leme. Nobena predhodna sedemdimenzionalna številčna meja ni premisa.

* [preveri.py](preveri.py) združi med drugim overi, stars, face, devet, spomin, blizu, presek, burnside, tocke, histogrami, dalje, razmik in odboji. Pomembni podatki so [okviri.txt](okviri.txt), [razredi.txt](razredi.txt), [podpisi.txt](podpisi.txt) in [podatki41.txt](podatki41.txt). Pri prvem pregledu 45-kap je 3.936 okvirjev, pri šestih izbrisih 10.968 histogramov.
* V [pogledih](../../X-20261219-kape-pogledi/inputs.py) iz koordinat znova sestavimo banko in jo primerjamo s `rezultati/hist.json`. Pričakujemo 44 različnih histogramov za 41 in 4 za 42, vključno z Δ. [Sence](https://github.com/Freeky7819/vmes-lab/blob/5a04310bf8a88be7e90f310208afb6f7504d41bf/ros/testi/X-20261220-kape-zunaj/REZULTATI.md) dobijo iz 9.033 zapisov 278 predstavnikov za pokritje 41-kap. Število histogramov ni število afinih razredov. Iz starega poskusa pri 104 ne potrebujemo njegovega sklepa. Izvor podatkov 41 lahko dodatno primerjamo z ukazom `python -I -S -B -X utf8 vir41.py POT_DO_ARHIVA` iz mape astra. [Opis pretvorbe in kontrolna vsota](DOPOLNITEV.md) se nanašata na [izvorni arhiv](https://arxiv.org/src/2206.09719v1).

Spodnja tabela pokaže, kje ostajajo zunanji računi. Pri trditvah o oddaljenih kapah je prostor F₃⁶. Zapis 41+ pomeni vsaj 41 točk in šteje vsako afino hiperravnino posebej.

| Vhod iz #267 | Kaj smemo uporabiti | Kaj preveriti |
|---|---|---|
| [STO_ENA §§1–3,5](https://github.com/Freeky7819/vmes-lab/blob/5a04310bf8a88be7e90f310208afb6f7504d41bf/ros/testi/X-20261220-kape-zunaj/STO_ENA.md) | Oddaljena 101 ima največ eno hiperravnino 42+. V profilu (r,s,t) je s≤41, ob r≥43 pa s≤40. | 481 blokov stik101, 14 primerov cena101, ena101 in mesani |
| [DVE41 §4](https://github.com/Freeky7819/vmes-lab/blob/5a04310bf8a88be7e90f310208afb6f7504d41bf/ros/testi/X-20261220-kape-zunaj/DVE41.md) in [OZKI101](https://github.com/Freeky7819/vmes-lab/blob/5a04310bf8a88be7e90f310208afb6f7504d41bf/ros/testi/X-20261220-kape-zunaj/OZKI101.md) | Pri oddaljeni 101 sta dva sloja 41+ lahko samo vzporedna. Za P103 zadošča že presek do 9 pri nevzporednih. | ostali za mešane pare, pet načinov ozki101 za 41 proti 41, nič odprtih |
| [STO_DVE §2](https://github.com/Freeky7819/vmes-lab/blob/5a04310bf8a88be7e90f310208afb6f7504d41bf/ros/testi/X-20261220-kape-zunaj/STO_DVE.md), [DVE41 §2](https://github.com/Freeky7819/vmes-lab/blob/5a04310bf8a88be7e90f310208afb6f7504d41bf/ros/testi/X-20261220-kape-zunaj/DVE41.md) in [TOCKE41](https://github.com/Freeky7819/vmes-lab/blob/5a04310bf8a88be7e90f310208afb6f7504d41bf/ros/testi/X-20261220-kape-zunaj/TOCKE41.md) | Pri oddaljeni 102 odpadejo še vzporedni pari 41+. Tako je skupaj največ ena hiperravnina 41+. | 16 primerov cena102, nato par41 in zadnji štirje pari v tocke41, izpis `140803 OK` |
| [CISTA43](https://github.com/Freeky7819/vmes-lab/blob/5a04310bf8a88be7e90f310208afb6f7504d41bf/ros/testi/X-20261220-kape-zunaj/CISTA43.md) | V oddaljeni 102 je r≤42. Cene bi sicer zahtevale 43 in stik s 40 v 18 točkah. Oba možna tipa odpadata. | cista43 ima 37 vej in 110.716 cen, največ −4.639.888.360. os43 pregleda 10.258.545 in 3.399.746 parov, nič odprtih. |
| [OD98 §§1–3](https://github.com/Freeky7819/vmes-lab/blob/5a04310bf8a88be7e90f310208afb6f7504d41bf/ros/testi/X-20261220-kape-zunaj/OD98.md) | Dva vzporedna sloja 42+ pri vsaj 98 točkah pomenita vsebovanost v 112-kapi. | izbrisa in izjemna, vključno s parom Δ proti Δ |

**Zakaj prenos s 101 zadošča.** Dve izbrani hiperravnini skupaj nosita največ 90 točk. Iz oddaljene 102 ali 103 lahko do 101 brišemo zunaj njune unije in ohranimo oba reza. Zato za nevzporedne pare ne potrebujemo nove preiskave pri 102. Pri 103 bi štiri hiperravnine 41+ že pokrile vsaj 4·41−6·9=110 točk. Po [KRATEK103](KRATEK103.md) prva cena na 92 profilih prisili vsaj 25 smeri (40,40,23), druga na 128.856 mrežah pa vsaj štiri hiperravnine 41+. To je protislovje. Tako dokažemo **P103 brez uporabe r≤42 pri 102**. CISTA43 tudi sama ne uporablja P103. Pri 104 in več nato uporabimo PRESEK.

### Dva dodatna geometrijska vhoda

[STO_ENA §4](https://github.com/Freeky7819/vmes-lab/blob/5a04310bf8a88be7e90f310208afb6f7504d41bf/ros/testi/X-20261220-kape-zunaj/STO_ENA.md) z [lemo o 40-kapi](https://github.com/Freeky7819/vmes-lab/blob/5a04310bf8a88be7e90f310208afb6f7504d41bf/ros/testi/X-20261219-kape-sence/znotraj/REZULTATI.md) za oddaljeno 101 z r≥43 okrepi mejo na s≤39. [OD98 §5](https://github.com/Freeky7819/vmes-lab/blob/5a04310bf8a88be7e90f310208afb6f7504d41bf/ros/testi/X-20261220-kape-zunaj/OD98.md) da pri oddaljeni kapi velikosti vsaj 98 največ eno hiperravnino 42+ med vsemi smermi. Pri 101 je v prvem pregledu 143 tipov in 376.272.675 leg pred izbrisi. Drugi pregled obsega 648 blokov.

### Od 102 točk do 64 stikov

Pod obema omejitvama za oddaljeno 102 iz zgornje tabele imenujmo P=(40,40,22) in Q=(40,39,23). [SKUPAJ102](SKUPAJ102.md) šteje vse poglede P in Q v istem šopu. Osnovni momenti zahtevajo najmanj 12 takih smeri. Od 80.334 mrež ostane zunaj izbranega seznama 80.123, vse s ceno največ −9.461.436. Zato mora obstajati vsaj ena od [64 mrež](manj102.json). Za to ponovitev je treba navesti ime datoteke. Privzeti daljši seznam ima 86 mrež.

Pri vsakem tipu četverica (a,b,c,d) pomeni zgornji levi blok, bran po vrsticah. P smemo obrniti v enakih velikostih, pri istem tipu lahko smeri tudi zamenjamo. Prva koordinata a določi skupno celico dveh 40-kap.

| Stik | a=16 | a=17 | a=18 | a=19 | Skupaj |
|---|---:|---:|---:|---:|---:|
| PP | 3 | 14 | 16 | 5 | 38 |
| PQ | 0 | 6 | 10 | 5 | 21 |
| QQ | 0 | 1 | 2 | 2 | 5 |
| Tipov skupne celice za vsako ustrezno mrežo | 748 | 143 | 20 | 1 | |

**Prava omejitev je oddaljenost.** [primer16.py](https://github.com/Freeky7819/vmes-lab/blob/5a04310bf8a88be7e90f310208afb6f7504d41bf/ros/testi/X-20261220-kape-zunaj/primer16.py) pokaže dejanski stik (16,15,15,16) v 102-kapi, vsebovani v 112-kapi. Ima največji sloj 45 in skupaj 65 slojev 41+. Če iskanje najde dopolnitev blizu neke 112-kape, mora preveriti to pričo in še enkrat preiskati isti par z zahtevo vsaj 19 točk zunaj priče. Že ena bližnja dopolnitev sama ne izključuje oddaljene.

**Neodvisna kontrola v Pythonu.** [MASA64](MASA64.md) s štetjem mas orbit in incidenc iz koordinat arhivov potrdi popolnost vseh 748+143+20+1 modelov za zahtevane mreže, brez vnaprejšnjega seznama velikosti orbit. Za 16 točk je povprečje H enako −70. Že H≤−70 da natanko sedem potrebnih profilov. Z dvojnim štetjem možnih dodatnih točk sledi tudi [a(4)=20](rezultati/masa64.txt). Obe kontroli lahko zaženemo pred dolgim preizkusom leg.

### Uporaba v sklepu za 262

1. V F₃⁶ pomeni bližina presek z neko 112-kapo velikosti vsaj 84. Po [PRESEK](PRESEK.md) ostane pri bližnjih kapah od 99 navzgor največ en dodatek, od 104 noben. Posebej potrebujemo [ISTA](ISTA.md), [ODBOJ](ODBOJ.md) ter [PARI](PARI.md) in [RAZMIK](RAZMIK.md) za dva velika reza.
2. Za oddaljeno 102 uporabimo mejo r≤42 in največ en nivo 41+ po vseh smereh. Iz [SKUPAJ102](SKUPAJ102.md) sledi, da bi se moral pojaviti eden od 64 stikov. [MOST64](https://github.com/Freeky7819/vmes-lab/blob/5a04310bf8a88be7e90f310208afb6f7504d41bf/ros/testi/X-20261220-kape-zunaj/MOST64.md) in [MASA64](MASA64.md) zajameta zahtevane modele. Izločitev vseh **oddaljenih** dopolnitev po [CE102](CE102.md) da P102, torej je vsaka 102-kapa bližnja. Pri večjih kapah lahko najprej izberemo 102 točki. Tako dobimo tudi P103. Prejšnje številčne meje za a(7) niso premisa.
3. Iz [OD98](https://github.com/Freeky7819/vmes-lab/blob/5a04310bf8a88be7e90f310208afb6f7504d41bf/ros/testi/X-20261220-kape-zunaj/OD98.md) vzamemo oba dela. Dva vzporedna nivoja 42+ pri 98 ali več silita v vsebovanost. Oddaljena kapa te velikosti ima skupaj največ en nivo 42+. Pri oddaljeni 101 potrebujemo po [STO_ENA §4](https://github.com/Freeky7819/vmes-lab/blob/5a04310bf8a88be7e90f310208afb6f7504d41bf/ros/testi/X-20261220-kape-zunaj/STO_ENA.md) ob r≥43 še s≤39. Za skupni korak uporabimo **zadnji razdelek [OZKI101](https://github.com/Freeky7819/vmes-lab/blob/5a04310bf8a88be7e90f310208afb6f7504d41bf/ros/testi/X-20261220-kape-zunaj/OZKI101.md)**. Vsi nivoji 41+ oddaljene 101 so v največ eni smeri. Dva sta še lahko vzporedna. Besedili STO_ENA in OZKI101 sta enaki kot v #267.

[Neodvisni pregled starejše poti](https://github.com/Freeky7819/vmes-lab/blob/b7bd61989e29ad48570042cf9a8e422288f71e26/ros/testi/X-20261220-kape-slepa265/README.md) obravnava sklep do 265. Njegov uspeh se ne razširi samodejno na dodatne primere 41/41, 40/40 in nove cene. Posebej je treba pregledati popolnost razvejanj v #267, vključno s ponovnimi pregledi po najdbi bližnje priče. Potrdilo o številu primerov samo ne potrjuje matematične pravilnosti izčrpnega iskanja.

## 3. Zakaj zaključek deluje

Zadošča izključiti 263 točk, saj je vsaka podmnožica kape kapa. Pri N=263 po [PREHOD](PREHOD.md) dobimo 123 kritičnih profilov. Za vsako smer s padajočimi velikostmi p=(a,b,c) uporabimo V=a²+b²+c²−ab−bc−ca in H=(3a−N)(3b−N)(3c−N). Odštejemo njuni vrednosti za (88,88,87), kar da v,h. Ker ∑V=N(2187−N)/2 in ∑H=N(2187−N²), je ∑v pozitivna. Pri v=0 je h=0. Zato je vsaj enkrat v>0 in h∑v≤v∑h. Prva smer je leksikografsko največji **prisotni** kritični profil.

| Korak | Kaj je dejansko potrebno | Kontrolni izid |
|---|---|---:|
| [PRESEK98](PRESEK98.md) | Za 98 s presekom vsaj 84 največ dva dodatka. Popolnost malih nivojev da R98. | Pri 28 izbrisih 3.972.247 obiskov in 234 končnih primerov |
| [VRH263](VRH263.md) | 64 profilov odpade po razmiku. 54 drugih preverimo po 103 vejah. | 176.163.861 mrež, največ −84.847 |
| [BLIZUEF263](BLIZUEF263.md) | Potrebnih je le pet bližnjih vej E. Če E obstaja, je prva. | 14.995.647 mrež, največ −1.252.427 |
| [OBE263](OBE263.md) in [IZJEMA263](IZJEMA263.md) | Pri F in G dovolimo E. Izločimo bližino katerega koli od velikih slojev. | 51.702.523 mrež in posebej 21.053.632 dvigov |
| [NEKRIT263](NEKRIT263.md) | Zadostuje 37 nekritičnih profilov, ki jih zahteva skupna cena. | 28.201.137 mrež, največ −205.858 |
| [Skupna cena E,F,G](https://github.com/Freeky7819/vmes-lab/blob/5a04310bf8a88be7e90f310208afb6f7504d41bf/ros/testi/X-20261220-kape-isti-dvig/PRVA_E.md) | Vsaj ena smer med njimi. En skupni števec in vsota kvadratov. | 7.186.786 mrež za vsako od dveh cen |
| [H, I](https://github.com/Freeky7819/vmes-lab/blob/5a04310bf8a88be7e90f310208afb6f7504d41bf/ros/testi/X-20261220-kape-isti-dvig/PRAG.md) | Če ni nobene od E,F,G, je prva H ali I. | Pred razcepom 3.636.492 in 3.710.661 mrež |

Po vrhu so možne E=(101,101,61), F=(101,100,62), G=(101,99,63), H=(100,100,63), I=(100,99,64). Za E,F,G sta ob odsotnosti višjih kritičnih profilov oba velika reza oddaljena. Nikjer pri izločanju bližnjih v F in G nismo zahtevali obstoja E. Enako velja za potrebne nekritične profile.

**Poenostavitev.** Označimo vse smeri E,F,G in predpostavimo, da je vsaj ena označena. Naj bo m število smeri E v celi kapi, e pa njihovo število v šopu S. Pri vsakem označenem pogledu i je

    N(i,S) = 364e − 363 [i ima tip E].

Povprečje po 364 šopih skozi i je m, ker vsako drugo smer vidimo enkrat. Uporabimo eno skupno vejo za vse poglede, 69−N pri m≤69 oziroma N−70 pri m≥70. Poleg lokalnih cen uporabijo Sence centrirane indikatorje slojev na istih 263 točkah. Za njihove kombinacije gᵢ je globalni prispevek nenegativna kombinacija izrazov 364·263 ‖Σᵢ gᵢ‖². Vsak urejeni par različnih smeri nastopi v enem šopu, zato se ti izrazi dajo izračunati iz celic mrež. Natančna konstrukcija je v [PRVA_E §§2–5](https://github.com/Freeky7819/vmes-lab/blob/5a04310bf8a88be7e90f310208afb6f7504d41bf/ros/testi/X-20261220-kape-isti-dvig/PRVA_E.md).

[Maksimuma](https://github.com/Freeky7819/vmes-lab/blob/5a04310bf8a88be7e90f310208afb6f7504d41bf/ros/testi/X-20261220-kape-isti-dvig/prva_e.py) po vseh označenih šopih sta −34.295.894 in −26.211.658. Vsota bi morala biti hkrati negativna in nenegativna. Argument velja **tudi pri m=0**, ko so označene le F oziroma G in je 69−N povsod 69. To je razširitev formulacije za prvo E, brez spremembe cen Senc. Ločeni poti za prvo F in prvo G sta odveč. Če ni označenih smeri, preverimo H z dovoljeno I, nato še I. Možnosti so izčrpane.

## 4. Ročna ponovitev vseh korakov

Naslednji ukazi so samostojen recept za isto računanje kot pri `celota`, s pripravo izvoza iz korena klona vmes-lab in z vsemi bloki v isti seji PowerShell. Uporabljamo `python.exe -I -S -B -X utf8`. Vsako prevajanje spodaj uporablja x64 MSVC. Za g++ uporabimo iz vsakega imena `ime.cpp` ukaz `g++ -O3 -std=c++17 -pthread ime.cpp -o ime.exe` v istem imeniku. Poleg potrebnih računov so vključene nekatere starejše kontrole. Dodatna ukaza za uvoze in zgodnji pregled arhiva sta diagnostična. Za končno pokritje uporabimo `most64.py` brez stikal.

```powershell
$ErrorActionPreference = 'Stop'
function Invoke-KapeCmd([string]$Program) {
    & $Program @args
    if ($LASTEXITCODE -ne 0) { throw "Napaka $LASTEXITCODE pri $Program $args" }
}
function Invoke-KapePy {
    Invoke-KapeCmd python.exe -I -S -B -X utf8 @args
}
$A = '1fcfb3c56332ce46dc11c5551ff67f638ec1c802'
$S = '5a04310bf8a88be7e90f310208afb6f7504d41bf'
$W = Join-Path 'D:\Projekti' ('kape-ponovitev-' + [guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Path $W | Out-Null
$env:TEMP = $W
$env:TMP = $W
Invoke-KapeCmd git.exe fetch --no-tags origin refs/pull/268/head refs/pull/280/head
Invoke-KapeCmd git.exe -c core.autocrlf=false archive --format=tar "--output=$W\astra.tar" $A ros/testi/X-20261219-kape-kompas/astra ros/testi/X-20261219-kape-pogledi
Invoke-KapeCmd git.exe -c core.autocrlf=false archive --format=tar "--output=$W\sence.tar" $S ros/testi/X-20261220-kape-zunaj ros/testi/X-20261219-kape-sence/znotraj ros/testi/X-20261220-kape-isti-dvig
Invoke-KapeCmd tar.exe -xf "$W\astra.tar" -C $W
Invoke-KapeCmd tar.exe -xf "$W\sence.tar" -C $W
$testi = Join-Path $W 'ros\testi'
$astraDir = Join-Path $testi 'X-20261219-kape-kompas\astra'
$senceDir = Join-Path $testi 'X-20261220-kape-zunaj'
$poglediDir = Join-Path $testi 'X-20261219-kape-pogledi'
$dvigDir = Join-Path $testi 'X-20261220-kape-isti-dvig'
$znotrajDir = Join-Path $testi 'X-20261219-kape-sence\znotraj'
Set-Location -LiteralPath $astraDir
Invoke-KapePy uvozi262.py
```

Konstrukcija 236 ter modeli, simetrije, odboji in razmiki iz prejšnjih korakov.

```powershell
Set-Location -LiteralPath $astraDir
$preveriTocke = @'
from pathlib import Path
from itertools import combinations
r = Path('kapa236.txt').read_text('ascii').splitlines()
assert all(len(u) == 7 and set(u) <= set('012') for u in r)
T = {tuple(map(int,u)) for u in r}
assert len(T) == len(r) == 236
for x,y in combinations(T,2):
    assert tuple((-a-b)%3 for a,b in zip(x,y)) not in T
print(len(T))
'@
Invoke-KapePy -c $preveriTocke
Invoke-KapePy stik40_astra.py 2

Set-Location -LiteralPath $astraDir
Invoke-KapePy preveri.py 3 --razsiritev --odboji
Invoke-KapePy par102.py 3
Invoke-KapePy par100.py 3
Invoke-KapePy delta102.py
Invoke-KapePy par99.py 2
Invoke-KapePy nujni102.py 3
Invoke-KapePy legasest.py
Invoke-KapePy odboj.py
Invoke-KapePy tipi41.py
Set-Location -LiteralPath $poglediDir
$preveriH = @'
import os, sys
sys.path.insert(0, os.getcwd())
import inputs
h = inputs.generate()
assert h == inputs.read()
print({k:len(v) for k,v in h.items()})
'@
Invoke-KapePy -c $preveriH
Set-Location -LiteralPath $senceDir
Invoke-KapePy modeli.py
```

Geometrija oddaljenih kap od 98 do 103. Podrobnejši opis vsakega gonilnika je v [VERIGA §§2–3 in 5](VERIGA.md).

```powershell
Set-Location -LiteralPath $senceDir
foreach ($src in 'presek.cpp','izbrisa.cpp','izjemna.cpp','lega41.cpp','os43.cpp') {
    Invoke-KapeCmd cl.exe /O2 /EHsc /utf-8 /std:c++17 /arch:AVX2 $src
}
Invoke-KapePy stik101.py presek.exe 3
Invoke-KapePy cena101.py
Invoke-KapePy ena101.py presek.exe 2
Invoke-KapePy mesani.py presek.exe 2
Invoke-KapePy ostali.py presek.exe 2
foreach ($vel in 16,15,10) {
    Invoke-KapePy ozki101.py presek.exe $vel 3
}
Invoke-KapePy ozki101.py presek.exe 5 2
Invoke-KapePy ozki101.py presek.exe r 2
Invoke-KapePy cena102.py
Invoke-KapePy tocke41.py
Invoke-KapePy os43.py os43.exe 4
Invoke-KapePy cista43.py
Invoke-KapePy izbrisa.py izbrisa.exe 98
Invoke-KapePy izjemna.py lega41.exe izjemna.exe 98
Set-Location -LiteralPath $astraDir
Invoke-KapePy kratek103.py

Set-Location -LiteralPath $znotrajDir
Invoke-KapePy tezisce.py
Set-Location -LiteralPath $senceDir
Invoke-KapeCmd cl.exe /O2 /EHsc /utf-8 /std:c++17 /arch:AVX2 rez17_101.cpp
Invoke-KapePy pregled101.py rez17_101.exe 3
Invoke-KapePy smeri98.py presek.exe 3
```

Seznam 64 stikov in celotna preiskava za P102. Parameter `--stanje` je samo vmesna diagnostika in ga v tem receptu ne uporabimo. Polni pregled zahteva tudi zadnji klic brez tega parametra. Referenčni arhiv obsega 5.819 blokov, 3.134.809.451 parov leg, 15.646.695 ponovnih pregledov s pričo in nič odprtih.

```powershell
Set-Location -LiteralPath $astraDir
Invoke-KapePy skupaj102.py manj102.json
Set-Location -LiteralPath $senceDir
Invoke-KapePy primer16.py
Invoke-KapePy most64.py

Set-Location -LiteralPath $senceDir
Invoke-KapePy prelet.py
Set-Location -LiteralPath $astraDir
Invoke-KapePy masa64.py

Set-Location -LiteralPath $senceDir
Invoke-KapeCmd cl.exe /O2 /EHsc /utf-8 /std:c++17 /arch:AVX2 stik40.cpp
foreach ($vel in 17,18,19) {
    Invoke-KapePy stik40.py stik40.exe $vel 3
    Invoke-KapePy dodatne40.py stik40.exe $vel 3
    Invoke-KapePy qq40.py stik40.exe $vel 3
    Invoke-KapePy vec40.py PQ stik40.exe $vel 3
}
Invoke-KapePy vec40.py PP stik40.exe 18 3
Invoke-KapePy vec40.py PP stik40.exe 17 2 --rob
Invoke-KapePy vec40.py PP stik40.exe 17 3
Invoke-KapePy stik16.py stik40.exe 16 6
Invoke-KapePy most64.py
```

Zaključek pri 263 točkah. Ne uporablja rezultatov poznejšega raziskovanja pri 262 točkah.

```powershell
Set-Location -LiteralPath $astraDir
Invoke-KapePy veriga262.py $dvigDir
```

Zadnja vrstica glavnega overitelja je `Ob vhodih VERIGA262.md je a(7) <= 262`.


## 5. Kaj je bilo dejansko ponovljeno

* Za izvorno različico s [programom pri 717cc633](https://github.com/Freeky7819/vmes-lab/blob/717cc63363dff72cb18274202325c53c1b60910b/ros/testi/X-20261219-kape-kompas/astra/veriga262.py) in dvigom pri `c447a51fc1030f4246b77110a5b761b518a780f2` sem dvakrat preveril sklep v pomnilniku. Pri drugem zagonu so moduli in vhodne datoteke prišli neposredno iz Gita. Po odstranitvi diagnostičnih vrstic o naloženih datotekah je vseh 297 vrstic enakih referenci. To je tudi število vrstic pri neodvisni ponovitvi Clauda, ki jo je Damjan sporočil 20. decembra. Po istem sporočilu je na Linuxu z g++ uspelo vseh 66 korakov starejšega paketa za 263. To je poročilo o ločeni ponovitvi. Število klicev v novem programu je drugačno, ker je drugačen tudi zaključek.
* Preimenovanje je preverjeno v pravem skupnem drevesu. [Preizkus uvozov in štirih programov](rezultati/uvozi262.txt) primerja izpise s prejšnjimi po odstranitvi robnih praznin. Dejanska [ponovitev os43 in cista43](rezultati/os43_ponovitev.txt) uporablja MSVC 19.43 in štiri delavce. Odprtih primerov je nič. Astrin `stik40.json` in Senčeva C++ koda sta nespremenjena.
* Z A in S sta uspela načina [seznam](rezultati/seznam262.txt) in [osnove](rezultati/osnove262.txt). Ponovi262 preveri 577 datotek iz A in 203 iz S. To šteje tudi dokumentacijo, zgodovinske kontrole in druge datoteke istih map. [Seznam SHA-256](podpisi262.sha256) je ožji in zajema glavni overitelj ter 50 datotek, ki jih je uporabil prvotni sklepni zagon, z vrednostmi za A in S. V korenu svežega izvoza jih na Linuxu lahko preverimo z `sha256sum -c POT_DO/podpisi262.sha256`. Edina sprememba med temi datotekami glede na prvotni sklep je dodatni privzeto prazni argument `exceptions=()` v Senčevi funkciji `overi_i.grids`. V sklepnem zagonu ostane prazen.
* V tej zamrznitvi nisem še enkrat zagnal celotne večurne geometrije. Zgodovinski pregledi, neodvisna ponovitev na drugem strežniku in ponovitev aritmetike ne odpravijo potrebe po matematičnem pregledu razvrstitev, redukcij in izčrpnosti iskanja.

[Stanje delovnih dreves in potrditev objave](rezultati/git_status262.txt) je zabeleženo ob zamrznitvi. Poznejše dokumentacijske dopolnitve ne spremenijo izbranih vhodov.
