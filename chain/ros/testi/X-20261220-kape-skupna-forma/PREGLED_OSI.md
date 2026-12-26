# Preverba osi in ponovnega iskanja v STIKPQR

**Rezultat pregleda.** V [Astrinem koraku STIKPQR](https://github.com/Freeky7819/vmes-lab/blob/2b5b529e94ef4b9161d1a845ff01bb88b39ebdf6/ros/testi/X-20261219-kape-kompas/astra/STIKPQR.md) se vse koordinate razširjenih osi in vseh 15.666 velikosti produktov ujemajo s Pythonom. Pri ponovitvi brez prenosa zadnje priče med četvericami v 297 izbranih blokih je odprtih primerov nič. Dodatno smo za štiri bloke v Pythonu izpisali statistike vseh dopolnitev brez reza po priči. To je pregled implementacije in dveh vzorcev. Celotno geometrijsko iskanje za vse bloke je poseben korak Astrine verige.

Uporabljena sta A=`2b5b529e94ef4b9161d1a845ff01bb88b39ebdf6` iz #268 in S=`a4d6a6dfb3a52689b95f2f0880fdd4d0c74b02c4` iz #280. Uporabimo skupno drevo iz [recepta](VERIGA261_S.md), z A za vso mapo `astra`. V mapo V dodamo samo tri tukaj navedene programe iz tega posnetka #280. Preverbo smo izvedli na Windows, Python 3.12 in MSVC. Sveža kopija vstopne točke C++ nastane z odpiranjem v načinu `x` in ne spreminja izvirnika.

## 1. Katera os je katera

Po normalizaciji sta fiksna vrstica in stolpec X,Y,Z ter X,U,V. Z in V sta manjša sosednja nivoja velikosti p,q. Pri enakih velikostih pošljemo obe ureditvi. Strig osi, ki en element manjšega nivoja pošlje v nič, na nasprotnem prišteje isti element in pusti X pri miru. Če je manjši nivo prazen, se enak postopek začne z večjim. Ključ v množici ima najprej manjši nivo. Klic `expand(k,n,false)` vrne večjega in nato manjšega. Pri cenejšem transponiranem produktu zamenjamo tudi srednji mesti četverice.

Za H(A,B) = F₃⁴ ∖ (−A−B) so štirje bazeni prostih točk v vrstnem redu H(Z,V), H(Y,V), H(Z,U), H(Y,U). Za pare celic 01, 23, 02, 13, 03, 12 so fiksne tretje celice U,V,Y,Z,X,X. V isti celici se ob vsaki izbiri odstranijo tretje točke z vsemi prejšnjimi izbirami v njej.

[Program](pregled_osi.py) v kopiji `stikpqr.cpp` doda vhod za dejanska `read` in `expand` ter izpiše razširjene osi v vrstnem redu uporabe. Python ločeno sestavi dovoljene ključe z `osi40.axes`. Primerja vse koordinate za vseh 913 predlog in za vsak n od nič do polovice ostanka. Primerja tudi dejanske velikosti produktov z datoteko `stikpqr.json`. Iz vseh 361 izvornih oznak obnovi mreže ter preveri prehod na 76 skupin. Tabelo `need[w][u][v]` nato primerja z neposrednim minimumom prve zahteve med četvericami z zadnjimi tremi zahtevami največ u,v,w in s privzeto vrednostjo 21. Preveri vsako orientacijo posebej.

[Izpis](rezultati/pregled_osi.txt) zajema 536.299 levih in 5.519.647 desnih osi, 12.861 blokov brez obrata, 2.805 z obratom in 4.032.884.699 parov pred rezanjem. Za tabelo mej je preverjenih 2·76·21³ = 1.407.672 vnosov. Pri tem preverjamo izvedbo poravnave po danih vhodih. Popolnost klasifikacije 40-kap ostaja vhod.

## 2. Kaj se prenese po najdeni priči

Oddaljena 101-kapa ima zunaj **vsake** 112-kape vsaj 18 točk. Klic `witness` preveri predlagano 112-kapo z neposrednim testom kape, tudi če jo je sestavil z rezervnim postopkom `recover`. Če je pet fiksnih celic skupaj že prispevalo g₀ zunanjih točk, jih morajo štiri proste celice prispevati vsaj max(0,18−g₀). Ta meja ostane veljavna pri vsaki novi četverici na istih oseh. Če pričo zamenjamo, zadošča ohraniti samo omejitev zadnje preverjene priče. Ob menjavi para osi se meja postavi na nič.

Klic `fit` vsakič pobriše izbrane točke, dobi kopijo bazenov in kopijo zahtev. Rekurzija odšteva izbrane zunanje točke. Za preostanek uporablja zgornjo mejo, ki sešteje po celicah manjše od števila še zahtevanih in števila dosegljivih zunanjih točk. V izbrani celici s s točkami in zahtevo k mora biti prva izbira med prvimi s−k+1 v vrstnem redu. Odpadanje kandidatov, ki v drugi celici pustijo premalo združljivih točk, velja že pred izbiro. Če do priče ne pridemo ali drugi spust uspe, program prijavi odprt primer.

[Preizkus brez prenosa](brez_prenosa.py) spremeni eno mesto. Prvo iskanje za prav vsako četverico začne z ničelno omejitvijo. Drugi spust uporabi novo pričo. Izbrani so vsi bloki s pričo in do 20 milijoni vozlišč v izvirniku, vsi obrnjeni bloki s pričo ter blok (778,8,8). Vrstice se morajo ujemati do vključno števila četveric po začetnih filtrih. [Izpis](rezultati/brez_prenosa.txt) pokrije 297 blokov, med njimi 20 obrnjenih.

| Izvedba | Pari osi | Četverice po filtrih | Vozlišča | Priče | Odprto |
|---|---:|---:|---:|---:|---:|
| Izvirna | 94.320.025 | 170.191.406 | 2.159.556.392 | 4.726.555 | 0 |
| Vedno znova | 94.320.025 | 170.191.406 | 2.437.796.356 | 4.748.362 | 0 |

## 3. Štirje neposredni pregledi

[Python brez reza](brez_reza.py) deluje s 729-bitnimi množicami v F₃⁶. Poišče vse dopolnitve brez pokrivanja s klikami ali izločanja po 112-kapi. Preveri vsako 101-kapo. Za prvi zadetek pri danih oseh sestavi kandidatko za 112-kapo iz incidenčnih števil, preveri vse njene pare in jo nato primerja z vsemi zadetki na istih oseh. Vzorčenje vključuje obrat in par osi z več izvedljivimi četvericami.

[Izpis](rezultati/brez_reza.txt) za predloge 132, 133, 348 in 632 pokrije 678 parov. Na 17 od njih najde 362 dopolnitev. Najmanjši presek z isto pričo na danem paru je 100. Pri 348 na dveh parih najde skupaj šest izvedljivih izbir četverice. Ti preizkusi uporabljajo osi in oznake iz Astrinega Pythona.

## Ponovitev

Iz imenika V v svežem skupnem izvozu, z x64 Developer PowerShell

```powershell
python -I -S -B -X utf8 pregled_osi.py pripravi osi261.cpp
cl.exe /nologo /std:c++17 /O2 /EHsc /arch:AVX2 /utf-8 /I"../X-20261219-kape-kompas/astra" /I"../X-20261220-kape-zunaj" osi261.cpp
python -I -S -B -X utf8 pregled_osi.py overi osi261.exe
python -I -S -B -X utf8 brez_reza.py
python -I -S -B -X utf8 brez_prenosa.py pripravi sveze361.cpp
cl.exe /nologo /std:c++17 /O2 /EHsc /arch:AVX2 /utf-8 /I"../X-20261219-kape-kompas/astra" /I"../X-20261220-kape-zunaj" sveze361.cpp
python -I -S -B -X utf8 brez_prenosa.py overi sveze361.exe
```

Pod Linuxom je ustrezna zamenjava za oba ukaza za prevajanje

```sh
g++ -std=c++17 -O3 -march=native -I../X-20261219-kape-kompas/astra -I../X-20261220-kape-zunaj osi261.cpp -o osi261.exe
g++ -std=c++17 -O3 -march=native -I../X-20261219-kape-kompas/astra -I../X-20261220-kape-zunaj sveze361.cpp -o sveze361.exe
```
