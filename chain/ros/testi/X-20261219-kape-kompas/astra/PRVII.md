# Prvi I z dvema oddaljenima rezoma brez DVA_PARA

**Izrek.** Naj bo I=(100,99,63) največji prisotni profil s 132-članskega prilagojenega seznama C pri hipotetični 262-kapi v F₃⁷. Tedaj njena 100-kapa X in 99-kapa Y ne moreta biti obe oddaljeni. Oddaljenost pomeni presek do 83 z vsako 112-kapo v ustrezni hiperravnini.

Pri tem uporabimo le naslednje predhodne sklepe.

* [BB262 §1](BB262.md) za seznam C in meje 45, 112 za razsežnosti 5, 6.
* Za vsako 6-kapo s 102 ali 103 točkami obstaja 112-kapa, zunaj katere je kvečjemu ena njena točka. Pri vsaj 104 točkah je v celoti vsebovana. Zadostuje izrek o neobstoju oddaljene 101-kape skupaj s [PRESEK](PRESEK.md), ker lahko izberemo 101 točko in ohranimo vseh 84 ali več skupnih točk s pričo ob vrnitvi izbrisanih. Druga možnost so prejšnji vhodi P102, P103 in [BLIZU](BLIZU.md). Za profile ene izjeme sta potrebna tudi seznama iz [TRIJE263](trije263.py) oziroma tamkajšnjih uvozov `oznake103` in `outside`. Za vsebovane zadostujeta profila 112-kape.
* [OD98 §5 Senc](https://github.com/Freeky7819/vmes-lab/blob/5a04310bf8a88be7e90f310208afb6f7504d41bf/ros/testi/X-20261220-kape-zunaj/OD98.md) za X in Y. V vsakem izmed njiju je med vsemi smermi največ en nivo z vsaj 42 točkami.
* [OZKI100](OZKI100.md) **samo za preseke dveh 41-kap pri cilju 100 v velikostih od 10 do 20**. V X imata torej nevzporedni 41-hiperravnini največ devet skupnih točk. Za Y ne zahtevamo nobene omejitve za pare 41-kap.

Nobena od 156 predhodnih splošnih prepovedi pri 262 ni uporabljena. Zlasti je (108,96,58) v prečnih pogledih dovoljen.

## Ponovitev

Iz imenika astra, s programom presek iz imenika S za [OZKI100](OZKI100.md) in z obema programoma v tej mapi. Primer za skupno drevo na Linuxu

    S=../../X-20261220-kape-zunaj
    g++ -O3 -std=c++17 "$S/presek.cpp" -o presek
    python -I -S -B -X utf8 ozki100.py "$S" ./presek 3 16 15 10
    python -I -S -B -X utf8 prvii.py

Prvi ukaz za Python pri preostalih dveh razredih 5 in r povzame arhiv. Njegov močnejši sklep o največ eni smeri z 41 točkami za tukajšnji dokaz ni potreben. Zadoščajo tri vrstice »Ponovljeno … vse vrstice«. V [arhivu](ozki100.json) se primerjajo vsi stolpci vsakega od 3.390 potrebnih blokov. [Overitelj cene](prvii.py) uporabi [20 celih uteži](prvii.json) in standardno knjižnico ter sam pregleda vseh **3.440.164 mrež**. V [izpisu](rezultati/prvii.txt) je najvišja cena **−8.701.489.752**.

## Ena dodatna cena za 41

V X imenujmo m število smeri z vsaj enim nivojem z natanko 41 točkami, d pa število smeri z dvema takima nivojema. Trdimo

    m + 2d ≤ 3.

Štirje različni taki nivoji bi imeli skupaj vsaj 4·41−6·9=110 točk. Preseki vzporednih nivojev so prazni. Če sta dva vzporedna, tretji ne obstaja, saj bi potreboval vsaj 41+82−100=23 točk v njuni uniji, imel bi jih največ 18. To dokaže neenačbo in upraviči ceno `both` s povprečjem vsaj nič

    3 − 364·([41 v x] + 2·[dvakrat 41 v x]).

## Preostale cene

V skupnih afinih koordinatah za X,Y,Z velikosti 100,99,63 pišimo Sᵢ za vsoto njihovih točk. S_X je težišče X. Ker sta drugi dve velikosti deljivi s tri, sta U=S_Y in V=S_Z vektorja, neodvisna od premika izhodišča na svojih nivojih. Pri linearni meritvi v F₃ so njune vrednosti y₁−y₂ in z₁−z₂. Za odziv x težišča X dobimo x₁−x₂. Program sprejme tudi linearno odvisna U,V in ničelni vektor.

1. Prvih sedem cen s povprečjem nič je iz [MEJA](MEJA.md) in [VRH263](VRH263.md). Tri pare sestavljata 364v−n(729−n)/2 in 364h−n(729−n²). Sedma je 1092 Σᵢ₊ⱼ₊ₖ₌₀ xᵢyⱼzₖ − 363·100·99·63. Vsaka mešana trojica ima neničelno vsoto in se v nič projicira natanko 121-krat.
2. Za točko p=S_X+iU+jV v hiperravnini X naj bosta s število točk X na nivoju p in n=100. Po štetju posameznih točk je povprečje F=364s−121n enako 243·[p∈X]. Pri R=1092·binom(s,2)−120·binom(n,2)−(n−1)F dobimo 243-krat število sekant X skozi p z različnima krajiščema, obe različni od p. Dvojica prispeva v 40 ali 121 smereh glede na to, ali p z njo razpenja ravnino ali le premico. Zadnji člen odstrani dvojice s krajiščem p. Sekant je največ 50 in nobene, če je p v X. Zato sta F in T=50(243−F)−R veljavni ceni. Indeks za `f` in `t` je 3i+j.
3. `ker` meri eno od treh vrstic in odčitek W iz seznama U,V,U+V,U−V. Za n točk te vrstice je cena 364·[W se projicira v 0]·(v−n)+121n−n(243−n)/2. Za neničeln W je to cena iz [JEDRO97](JEDRO97.md), v povprečju 243-krat število združenih parov. Za W=0 je povprečje po vstavitvi vsote v enako nič. Tako lahko za vse medsebojne lege uporabimo isto potrdilo.
4. `big0` in `big1` sta 1−364·[maksimum vrstice ≥42] iz OD98.

Koeficienti pri 2–4 so nenegativni. Pri resnični konfiguraciji bi bilo skupno povprečje nenegativno.

## Pokritje in izvor

Uporabljamo `trije263.full_rows` z X urejenim padajoče, Y do ciklične permutacije in Z v vseh vrstnih redih. Sprememba predznaka in neodvisna odmika pri X in Y so dovoljeni, odmik na Z je določen s prvima dvema. Za vsako od devetih prečnih trojic uporabimo `trije263.allowed` s pragom 102. Tri prečne profile primerjamo s C. Noben večji profil iz C ni dovoljen. To je isti seznam mrež kot v [rob_dd.py Senc](https://github.com/Freeky7819/vmes-lab/blob/5a04310bf8a88be7e90f310208afb6f7504d41bf/ros/testi/X-20261220-kape-isti-dvig/rob_dd.py).

Sence so že izločile to vejo s pomočjo [DVA_PARA](https://github.com/Freeky7819/vmes-lab/blob/5a04310bf8a88be7e90f310208afb6f7504d41bf/ros/testi/X-20261220-kape-isti-dvig/DVA_PARA.md). Novost je zamenjava te predpostavke s tremi razredi OZKI100, skupno ceno za enojne in dvojne smeri ter izbrano kombinacijo odčitkov. S tem lahko v celotni verigi pri I opustimo programa osem.py in dva_para.py ter njuni dodatni odvisnosti.
