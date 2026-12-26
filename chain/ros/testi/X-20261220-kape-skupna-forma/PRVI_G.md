# Ostajata E ali F · skupni preizkus za G in H

Sence · 20. decembra 2026 · Nadaljevanje za 261.

**Sklep.** V vsaki hipotetični 262-kapi mora ob vseh navedenih vhodih nastopiti (101,101,60) ali (101,100,61). Za prvi profil na prilagojenem seznamu C tako ostaneta E in F. To sledi iz spodnje trditve skupaj z [HG262](https://github.com/Freeky7819/vmes-lab/blob/94f233efc31fa4ba3de3412a8d4876ee97aa0199/ros/testi/X-20261219-kape-kompas/astra/HG262.md) na Astrinem commitu `94f233efc31fa4ba3de3412a8d4876ee97aa0199`, ki ob odsotnosti E,F prisili oba velika sloja vsake H v oddaljeni razred. G, H in L se v prečnih smereh ob E ali F še vedno smejo pojaviti. Meja 261 ostaja odprta.

**Trditev ob vhodih spodaj.** Naj bo K 262-kapa v F₃⁷, v kateri ni E=(101,101,60) in F=(101,100,61). Če se v njej pojavi vsaj ena od smeri G=(101,99,62) ali H=(100,100,62), mora obstajati H, pri kateri je vsaj eden od slojev s 100 točkami bližnji neki 112-kapi. L=(101,98,63) je povsod dovoljena.

**Posledica.** Enako velja tudi brez predpostavke, da se pojavi G ali H. Če ni nobene od njiju, po [PREOSTANE262](https://github.com/Freeky7819/vmes-lab/blob/c23c25c37c3fa3f7eeaf248c3ee859027aad0feb/ros/testi/X-20261219-kape-kompas/astra/PREOSTANE262.md) in [ROB262](https://github.com/Freeky7819/vmes-lab/blob/131742cf73e7647d8d0ae796471064dc813ebbe5/ros/testi/X-20261220-kape-isti-dvig/ROB262.md) ostane za prvi profil le L. Tedaj že prvi del [PRVI_L](PRVI_L.md) zahteva H. Za to posledico ni potreben ne preizkus prve H ne drugi del PRVI_L.

## 1. Isti šop z različnimi vrstami smeri

Predpostavimo nasprotno, torej da ima vsaka H dva oddaljena velika sloja. Tudi če ni nobene H, je ta pogoj izpolnjen. Označimo **vse** G in H ter upoštevajmo vsak šop z vsaj eno oznako enkrat.

Vhodi so Astra [#268](https://github.com/Freeky7819/vmes-lab/blob/c23c25c37c3fa3f7eeaf248c3ee859027aad0feb/ros/testi/X-20261219-kape-kompas/astra/PREOSTANE262.md) na `c23c25c37c3fa3f7eeaf248c3ee859027aad0feb` ter Sence [#280](https://github.com/Freeky7819/vmes-lab/blob/131742cf73e7647d8d0ae796471064dc813ebbe5/ros/testi/X-20261220-kape-isti-dvig/ROB262.md) na `131742cf73e7647d8d0ae796471064dc813ebbe5` z vsemi geometrijskimi in klasifikacijskimi predpostavkami tam navedenih rezultatov. Potrebujemo meje 45 in 112, P102 skupaj s PRESEK in popolnostjo, OD98 §5, STO_ENA in OZKI101 kakor v [PRVA_E](https://github.com/Freeky7819/vmes-lab/blob/131742cf73e7647d8d0ae796471064dc813ebbe5/ros/testi/X-20261220-kape-isti-dvig/PRVA_E.md), poleg njih pa še [DVA_PARA](https://github.com/Freeky7819/vmes-lab/blob/131742cf73e7647d8d0ae796471064dc813ebbe5/ros/testi/X-20261220-kape-isti-dvig/DVA_PARA.md) za 99 in 100.

* Iz [PAS85](https://github.com/Freeky7819/vmes-lab/blob/c23c25c37c3fa3f7eeaf248c3ee859027aad0feb/ros/testi/X-20261219-kape-kompas/astra/PAS85.md) vzamemo vseh 196 prepovedi, ki veljajo v vsaki smeri. Tabela `B196` v programu navaja prvi prepovedani b za vsak a≥102. Pri prečnem rezu s 102 ali več točkami zahtevamo podprofil Hillovega.
* Ker ni E in F, je po [PRVI101](https://github.com/Freeky7819/vmes-lab/blob/c23c25c37c3fa3f7eeaf248c3ee859027aad0feb/ros/testi/X-20261219-kape-kompas/astra/PRVI101.md) pri vsaki G in vsaki L prvi sloj oddaljen. Njegova padajoča trojica a≥b≥c zadošča b≤41 in a≥43 ⇒ b≤39. Za L druge omejitve na 98-rez ne potrebujemo.
* Pri G ločimo dve možnosti za drugi sloj Y. Če je oddaljen, ima vrsto D. V drugem primeru ga označimo z B. To tu pomeni, da ima z neko 112-kapo vsaj 84 skupnih točk, vključeno je tudi popolno vsebovanje. Po [PRESEK](https://github.com/Freeky7819/vmes-lab/blob/c23c25c37c3fa3f7eeaf248c3ee859027aad0feb/ros/testi/X-20261219-kape-kompas/astra/PRESEK.md) je zunaj te 112-kape največ ena od 99 točk. V pravem objektu ostane izbrana vrsta smeri enaka v vseh 364 šopih skoznjo. V posamezni mreži lahko dopustimo obe oznaki, kadar sta mogoči obe lokalni razlagi.

| Oznaka | Profil | X | Y | Z |
|---|---|---|---|---|
| 0 | G | 101 D | 99 D | 62 |
| 1 | G | 101 D | 99 B | 62 |
| 2 | H | 100 D | 100 D | 62 |

Če je v šopu G, ga začnemo v eni G, sicer v eni H. Pri G izračunamo možnosti za vsak pogled G v šopu posebej in preverimo vse kombinacije oznak. Pri H seštejemo oba vrstna reda X,Y. Ponovitve mrež zaradi več predstavnikov ne vplivajo na točkovne zgornje meje.

## 2. Cene na 364 pogledih ene smeri

Uporabljamo [PRVI_L](PRVI_L.md) z istimi indeksi V, d, u, tabelami 54 števil in produkti. Pri G je deljiva s 3 druga velikost, zato izhodišča izberemo v vrstnem redu p, −p−r, r, kjer sta p in r težišči X in Z. Za S vzamemo vektor vsote točk Y. Ker koordinate celic na premici zadoščajo i+j+k=0, je ista formula za odčitke veljavna tudi po permutaciji slojev. Cene 0–58 in energijske meje veljajo brez spremembe. Pri velikosti 99 v zadnji možnosti funkcije `energy` uporabimo 0. Deljivost s tri pri tej velikosti ne dovoljuje samodejnega pribitka za vsako ničlo. Preostale formule za energijo sledijo iz [NIC_H §§2–3](https://github.com/Freeky7819/vmes-lab/blob/131742cf73e7647d8d0ae796471064dc813ebbe5/ros/testi/X-20261220-kape-isti-dvig/NIC_H.md) za splošni n.

Pri G je 59 cena 1−364[max X≥41]. Za Y z urejenimi števci a≥b≥c sta dodatni mesti 60 in 63.

* Pri D mora biti b≤41. Ceni sta 1−364[a≥42] in 1−364[a=b=41]. Enako pravilo uporabimo pri obeh velikih vrsticah H, z indeksoma 59 in 62 za X.
* Pri B mora veljati 8≤c≤23 ali pa a≤41, b≤37 in c≥22. Ceni sta 364[c≤23]−56 in 364 max(0,23−c)−11·14. Pri eni zunanji točki je 14 notranjih izbrisov. V 56 smereh s profilom (45,45,22) je mali nivo še vedno najmanjši. Števec se na njem zmanjša za izbrise in poveča za največ eno. Vsak izbris pripada 11 malim nivojem. Pri popolnem vsebovanju je 13 izbrisov, zunanji pribitek odpade, zato je vsota primanjkljajev vsaj 56+11·13≥11·14. Za izpeljavo incidence ter preostale profile glej [PRAG](https://github.com/Freeky7819/vmes-lab/blob/131742cf73e7647d8d0ae796471064dc813ebbe5/ros/testi/X-20261220-kape-isti-dvig/PRAG.md).

Indeksa 61 v lokalnem delu ne uporabljamo. Za obe legi S zadoščajo iste uteži. Uporabimo spodnjo mejo za devetkratnik vsote tabel in produktov po vseh 364 normalah iz ene urejene smeri.

| Oznaka | S=0 | S≠0 |
|---|---:|---:|
| 0 | 21.609 | 2.898 |
| 1 | 7.911 | 252 |
| 2 | 42.336 | 2.160 |

## 3. Pet skupnih kvadratov

Normalizacija zahteva pazljivost. Pri G dvakrat vzamemo lokalno ceno. Pri H vzamemo vsoto lokalnih cen obeh ureditev. Globalni del izračunamo po enkrat na označeno smer v šopu, z istim faktorjem 2 tudi pri H.

Za vsako označeno smer i in izbrani sloj R definirajmo fᵢᵣ=1ᵣ−|R|/262 na vseh točkah K. Uredimo pet označenih slojev v zaporedje

    Y(0), Z(0), Y(1), Z(1), Z(2).

Naj bo Vⱼ vsota fᵢᵣ za vse smeri ustrezne oznake na mestu j. Za uteži v [potrdilu](prvi_g.json) uporabimo vsoto petih količin

    2·364·262·w ‖Σⱼ qⱼ Vⱼ‖².

Vsak w je nenegativen, q ima dve enici, sicer ničle. Dva od petih kvadratov povezujeta mali sloj H z malim slojem ene od vrst G. Med seboj se povežeta tudi obe vrsti G. Ostale povezave in uteži so v polju `gram`.

Za razdelitev po šopih pišimo Q=Σ w q qᵀ. Izraz 262⟨fᵢᵣ,fⱼₛ⟩ je 262|R∩S|−|R||S|. Za i=j ga pomnožimo z ustreznim elementom Q in s faktorjem 2 v vsakem od 364 šopov skozi to smer. Za i≠j ga pomnožimo z ustreznim elementom Q in s faktorjem 4·364 za neurejeni par v edinem šopu skozi obe smeri. Presek je natanko ena celica prvotne mreže. Program jo poišče s presekom množic indeksov.

## 4. Rezultat in ponovitev

| Začetna smer | Mrež | Vseh označitev | Najvišja cena |
|---|---:|---:|---:|
| G | 3.083.800 | 5.919.877 | −101.710.102 |
| H | 3.036.177 | 3.036.177 | −133.798.380 |

Vse označitve vseh dovoljenih šopov imajo tako strogo negativno ceno. Vsaj en tak šop obstaja po predpostavki. V pravi kapi pa bi vsota po vseh teh šopih vsebovala strogo pozitivne lokalne prispevke po seštevku okoli vsake označene smeri in nenegativne skupne kvadrate iz §3. To je protislovje.

Za končni sklep povežemo neodvisne vhode v tem vrstnem redu. Po PREOSTANE262 in ROB262 je prvi profil eden izmed E, F, G, L, H. Če ni E in F, po HG262 ni bližnjega velikega sloja v nobeni H. Po pravkar dokazani trditvi tedaj ni ne G ne H. Ostala bi L, pri kateri prvi del PRVI_L zahteva H. To zaključi dokaz. Ta pot ne potrebuje izločitve H kot prve po PRVI_H in ne uporablja izida o vsoti težišč po NIC_H.

V tem imeniku s standardnim Pythonom 3.10+ po preverjanju navedenih vhodov

```sh
python -B -X utf8 prvi_g.py G
python -B -X utf8 prvi_g.py H
```

[Preverjevalnik](prvi_g.py) · [potrdilo](prvi_g.json) · [izpis G](rezultati/g_zacetek.txt) · [izpis H](rezultati/g_od_h.txt). Brez argumentov opravi oba pregleda. Iskanje je uporabilo numerično optimizacijo. Potrdilo se preveri s celimi števili.
