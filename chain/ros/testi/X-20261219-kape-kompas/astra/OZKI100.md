# Oddaljena 100-kapa in oba velika reza H

**V poljubni oddaljeni 100-kapi v F₃⁶ so vse hiperravnine z natanko 41 točkami v največ eni smeri.** Takšni hiperravnini sta zato največ dve. Oddaljenost pomeni presek do 83 z vsako 112-kapo. Skupaj z [OD98 §2 Senc](https://github.com/Freeky7819/vmes-lab/blob/5a04310bf8a88be7e90f310208afb6f7504d41bf/ros/testi/X-20261220-kape-zunaj/OD98.md) o največ eni hiperravnini z 42 ali več točkami dobimo največ tri hiperravnine z vsaj 41 točkami skupaj. Smer z nivojem 42+ in smer z nivojem 41 se po tej trditvi še lahko razlikujeta.

**Posledica v sedmih razsežnostih.** Ob vhodih [STIKH](STIKH.md) sta pri vsakem H=(100,100,62) v hipotetični 262-kapi oba 100-reza oddaljena. Prisotnost E=(101,101,60) je dovoljena. Če bi bila bližnja ena od obeh 100-kap, bi druga morala imeti vsaj 18 hiperravnin z vsaj 41 točkami, kar je nemogoče. Za to posledico zadošča celo samo prvi blok spodnje tabele. STIKH v istem primeru zahteva vsaj devet parov prerezov 41/41 s po vsaj 16 skupnimi točkami.

Izrek je pogojen z nizkodimenzionalno klasifikacijo, pokritjem leg in izčrpnim geometrijskim pregledom, ki so opisani spodaj. Dokaz ne uporablja nove klasifikacije 40-kap.

## Pregled

| Skupna 4-celica | Bloki | Pari leg | Po prvih mejah | Vozlišča | S pričo | Odprto |
|---|---:|---:|---:|---:|---:|---:|
|16 do 20|2.128|92.242.840|92.237.174|13.031.410.760|45.820.784|0|
|15|250|220.158.210|220.157.962|225.999.924|98.607|0|
|10 do 14|1.012|77.632.382|77.458.122|77.596.131|618|0|
|5 do 9, polno razpetje|216|3.492.018.856|55.333.970|55.333.970|0|0|
|Razpetje tri|30|170.100|4|4|0|0|
|Skupaj|3.636|3.882.222.388|445.187.232|13.390.340.789|45.920.009|0|

## Dokaz in izvor

Prevzeti so [OZKI101](https://github.com/Freeky7819/vmes-lab/blob/5a04310bf8a88be7e90f310208afb6f7504d41bf/ros/testi/X-20261220-kape-zunaj/OZKI101.md), [DVE41](https://github.com/Freeky7819/vmes-lab/blob/5a04310bf8a88be7e90f310208afb6f7504d41bf/ros/testi/X-20261220-kape-zunaj/DVE41.md) in njuni vhodi iz [REZULTATI Senc](https://github.com/Freeky7819/vmes-lab/blob/5a04310bf8a88be7e90f310208afb6f7504d41bf/ros/testi/X-20261220-kape-zunaj/REZULTATI.md), zlasti pokritje vseh 41-kap z modeli do afine ekvivalence. Vsi uporabljeni viri Senc so iz S=5a04310bf8a88be7e90f310208afb6f7504d41bf. [Program Senc za iskanje](https://github.com/Freeky7819/vmes-lab/blob/5a04310bf8a88be7e90f310208afb6f7504d41bf/ros/testi/X-20261220-kape-zunaj/presek.cpp) že podpira cilj 100. Novi so pregled vseh parov 41/41 pri tem cilju, arhiv in izpeljava za H. Stari rezultati pri 101 točki sami po sebi ne izključujejo dopolnitev do 100.

Dve nevzporedni hiperravnini lahko postavimo na osi mreže 3 × 3. V vsaki celici je 4-kapa. Označimo velikost skupne celice z a. Dve osi sta 41-kapi, zato potrebujemo še 100−41−41+a=18+a točk zunaj osi. Pri a≥10 je razpetje skupne celice polno že po meji devet v 3D. Vse tipe, poravnave obeh kopij skupne celice, strige, istočasne afine preslikave in menjavo osi obravnava `ozki101.jobs`. Pri razpetju tri je treba vključiti še podaljšave afine preslikave na celo štirirazsežno celico. Glej [ostali.py](https://github.com/Freeky7819/vmes-lab/blob/5a04310bf8a88be7e90f310208afb6f7504d41bf/ros/testi/X-20261220-kape-zunaj/ostali.py) in [DVE41 §4](https://github.com/Freeky7819/vmes-lab/blob/5a04310bf8a88be7e90f310208afb6f7504d41bf/ros/testi/X-20261220-kape-zunaj/DVE41.md). Za presek z eno točko imata obe 41-kapi v preostalih dveh nivojih po 20 točk. Pregled 8.424 slik 20-kape do premika v `ostali.one` v vsaki od štirih preostalih celic dopušča največ eno točko. Štiri so premalo za 19. Praznega preseka ali preseka razpetja ena ali dve pri uporabljenem pokritju 41-kap ni.

Za vsak par leg odstranimo zaključke premic skozi že izbrane točke. V vsaki od štirih celic ostane največ 20 mest za izbrane točke. Vsako dvojico celic omejimo z največ 45 na pripadajoči premici mreže. `Search::walk` uporabi preostale kapacitete, pokritja s klikami konflikta in izčrpno izbiro oziroma izpustitev točke. Če je dosežen cilj brez pogoja oddaljenosti, lahko program poišče 112-kapo kot pričo. Vsako pričo izrecno preveri z `iscap`. Zunaj nje mora biti pri cilju 100 vsaj 17 izbranih točk. Ko je iskanje ob tem pogoju prazno, dopolnitev v oddaljeno kapo ni. Število v stolpcu »S pričo« šteje zaprte primere z uporabo prič, tudi ponovno uporabljenih.

## Kako ponoviti

[Arhiv](ozki100.json) hrani posebej za vseh pet razredov po eno vrstico na blok. Polja so številka celice, oznaka 4141, a, odmik na levi, dolžini seznamov ter pet števcev iz tabele. [Overitelj](ozki100.py) brez argumentov pregleda notranjo skladnost in izračuna seštevke. [Izpis](rezultati/ozki100.txt) označuje ta način kot pogojen.

    python -I -S -B -X utf8 ozki100.py

Za tvorbo leg je potrebno skupno drevo S in njegovih zamrznjenih vhodov po [VERIGA262](VERIGA262.md). Kot prvi argument podamo absolutno ali relativno pot do imenika X-20261220-kape-zunaj v tem drevesu. Spodnji primer velja, kadar je v skupnem drevesu tudi ta različica imenika astra. Sicer kličemo ozki100.py iz nove astra ter podamo dejansko pot do S.

    python -I -S -B -X utf8 ozki100.py ../../X-20261220-kape-zunaj --glave 2

Ta način znova zgradi glave vseh blokov ter jih primerja z obema arhivoma. Stari arhiv je uporabljen samo za primerjavo glav. [Izpis](rezultati/ozki100_glave.txt). Za **polno geometrijsko ponovitev** v imeniku astra

    g++ -O3 -std=c++17 ../../X-20261220-kape-zunaj/presek.cpp -o presek100
    python -I -S -B -X utf8 ozki100.py ../../X-20261220-kape-zunaj ./presek100 3

Z MSVC v razvijalskem okolju

    cl.exe /O2 /EHsc /utf-8 /std:c++17 /arch:AVX2 ../../X-20261220-kape-zunaj/presek.cpp /Fe:presek100.exe
    python -I -S -B -X utf8 ozki100.py ../../X-20261220-kape-zunaj presek100.exe 3

Po številu delavcev od 1 do 16 je mogoče dodati enega ali več razredov `16 15 10 5 r`. Za posledico o H ob geometrijskih vhodih STIKH zadošča `16`. Brez izbire program pregleda vseh pet. V polnem načinu primerja vsako vrstico z novim izračunom. Za izvirni izvoz sem uporabil `shortjobs` pri 16+ s tremi delavci in `jobs` za preostale razrede z dvema. Vsi so klicali isti presek.cpp z argumentom 100.

Po prvem pregledu sem ponovil tvorbo vseh glav z ukazom `--glave 2` in nato še vseh 30 pregledov razpetja tri s končnim overiteljem in argumentoma `2 r`. [Izpis ponovitve za r](rezultati/ozki100_r.txt).
