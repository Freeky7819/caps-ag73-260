# H in L ob odsotnosti E, F in G

Sence · 20. decembra 2026 · Nadaljevanje za 261.

**Trditev.** Naj bo K hipotetična 262-kapa v F₃⁷. Če ni nobenega izmed profilov E=(101,101,60), F=(101,100,61), G=(101,99,62), imamo naslednja sklepa.

1. Če je prisoten L=(101,98,63), je prisoten tudi H=(100,100,62).
2. Če je prisoten H, je vsaj eden od njegovih velikih slojev v vsaj eni smeri H bližnji neki 112-kapi. Pri tem je L dovoljen.

Bližina pomeni vsaj 84 skupnih točk v isti hiperravnini. Drugi sklep je eksistenčen. Dovolj je najti eno smer H z vsaj enim bližnjim slojem. Iz obeh sklepov skupaj s [PRVI_H](PRVI_H.md), [ROB262](https://github.com/Freeky7819/vmes-lab/blob/131742cf73e7647d8d0ae796471064dc813ebbe5/ros/testi/X-20261220-kape-isti-dvig/ROB262.md) in [PREOSTANE262](https://github.com/Freeky7819/vmes-lab/blob/c23c25c37c3fa3f7eeaf248c3ee859027aad0feb/ros/testi/X-20261219-kape-kompas/astra/PREOSTANE262.md) sledi, da bi ob odsotnosti E,F,G morala nastopiti tako L kot H z bližnjim slojem.

## Vhodi

Uporabljamo prejšnje Sence #280 na `131742cf73e7647d8d0ae796471064dc813ebbe5` ter Astro #268 na `c23c25c37c3fa3f7eeaf248c3ee859027aad0feb`, skupaj z vsemi označenimi geometrijskimi in klasifikacijskimi vhodi.

* Po [PREOSTANE262](https://github.com/Freeky7819/vmes-lab/blob/c23c25c37c3fa3f7eeaf248c3ee859027aad0feb/ros/testi/X-20261219-kape-kompas/astra/PREOSTANE262.md) so edini profili prilagojenega seznama C z vrhom 101 ali več prav E,F,G,L. [PRVI101](https://github.com/Freeky7819/vmes-lab/blob/c23c25c37c3fa3f7eeaf248c3ee859027aad0feb/ros/testi/X-20261219-kape-kompas/astra/PRVI101.md) zato za vsak pojav L ob zgornji predpostavki zagotovi oddaljenost prvega sloja. Za drugi sloj z 98 točkami ni dodatne hipoteze.
* V nobeni prečni smeri ne nastopajo (106,96,60), (108,96,58), (111,95,56) ali (107,96,59) po [NEKRIT262](https://github.com/Freeky7819/vmes-lab/blob/c23c25c37c3fa3f7eeaf248c3ee859027aad0feb/ros/testi/X-20261219-kape-kompas/astra/NEKRIT262.md). Prve tri prepovedi uporabimo pred seštevanjem. Zadnjo potrebujemo le pri desetih izjemah za H.
* Za same mreže uporabljamo [PRAG](https://github.com/Freeky7819/vmes-lab/blob/131742cf73e7647d8d0ae796471064dc813ebbe5/ros/testi/X-20261220-kape-isti-dvig/PRAG.md), vključno s P103 in popolnostjo. Vsaka celica ima največ 45 točk. Prečna trojica z vsoto vsaj 103 se mora prilegati profilu 112-kape. Iz [PRVA_E §2](https://github.com/Freeky7819/vmes-lab/blob/131742cf73e7647d8d0ae796471064dc813ebbe5/ros/testi/X-20261220-kape-isti-dvig/PRVA_E.md) uporabljamo še STO_ENA in OZKI101 za oddaljeno 101 ter OD98 za oddaljeno 100. Pri 100 potrebujemo tudi [DVA_PARA](https://github.com/Freeky7819/vmes-lab/blob/131742cf73e7647d8d0ae796471064dc813ebbe5/ros/testi/X-20261220-kape-isti-dvig/DVA_PARA.md).

## Ena cena za obe legi S

Dokazujemo obe točki s protislovjem. Pri L izberimo eno L in predpostavimo odsotnost H. Pri H predpostavimo, da imata **vsi** pojavi H po dva oddaljena sloja. Prečne smeri omejimo po zgoraj navedenih vhodih. Funkcija `grids` uporabi običajni seznam s 133 profili in med večjimi profili za H napravi izjemo za L. Dodatni član običajnega seznama (108,96,58) je že splošno izključen.

Za H uporabimo koordinate V, točke, forme in W iz [SOP_H](https://github.com/Freeky7819/vmes-lab/blob/131742cf73e7647d8d0ae796471064dc813ebbe5/ros/testi/X-20261220-kape-isti-dvig/SOP_H.md). Tu znova dopustimo obe možnosti za S. Potrebujemo le računske identitete iz [RANG_H](https://github.com/Freeky7819/vmes-lab/blob/131742cf73e7647d8d0ae796471064dc813ebbe5/ros/testi/X-20261220-kape-isti-dvig/RANG_H.md) in energijske spodnje meje iz [NIC_H §§2–3](https://github.com/Freeky7819/vmes-lab/blob/131742cf73e7647d8d0ae796471064dc813ebbe5/ros/testi/X-20261220-kape-isti-dvig/NIC_H.md). Sklepa NIC_H o vektorju S ne uporabimo.

Pri L imajo X,Y,Z velikosti 101,98,63. Označimo težišči X in Y s p in q. Za izhodišče Z vzamemo −p−q, za S pa vsoto vseh točk Z, ki je neodvisna od izbire izhodišča, ker je 63 deljivo s tri. Vse tri ravnine imajo isti šestdimenzionalni prostor premikov. Za izhodišča Oⱼ izberemo p, q, −p−q. V vsakem sloju imamo kvadratno formo na normalah w

    Qⱼ(w) = Σ_{x v sloju j} w(x−Oⱼ)².

Njen odčitek je velikost sloja minus velikost celice skozi Oⱼ, vzeto modulo tri. Iz vrstice r z velikostjo n, ki ni deljiva s 3, preberemo težišče na mestu n(r₁−r₂) mod 3. Pri Z uporabimo negativ vsote prvih dveh mest. Odčitek w(S) dobimo kot z₁−z₂. Ti podatki se pri afini spremembi koordinat istega šopa preoblikujejo skladno. Uporabljamo iste točke v vsakem od 364 pogledov.

Vrstni red V je naslednji.

* 0–6 so po vrsti drugi in tretji momenti X,Y,Z ter mešana enačba iz PRAG §2. Vsi imajo povprečje nič. Na mestu 7 je 364[d=1]−121, kjer je d=[w(S)=0]. Povprečje je 0 ali 243.
* 8–58 so za vsak sloj j po tri skupine petih cen iz [PRVA_F](https://github.com/Freeky7819/vmes-lab/blob/131742cf73e7647d8d0ae796471064dc813ebbe5/ros/testi/X-20261220-kape-isti-dvig/PRVA_F.md) v točkah Oⱼ, Oⱼ+S, Oⱼ+2S ter dve ceni za vlakna vzdolž S iz PRAG §4. Vse imajo nenegativno povprečje. Tudi pri S=0 veljajo iste formule, saj se takrat tri točke ujemajo in imata obe vlakenski ceni povprečje nič.
* 59 je 1−364[max X≥41]. Uporabimo urejeno vrstico a≥b≥c za X s pogojema b≤41 ter a≥43 ⇒ b≤39. Za H velja ista shema kot v SOP_H, vključno z obema urejenostma X,Y in s skupnim seštevkom W na mestu 61.

V obeh primerih vzamemo u=(Qx,Qy,Qz) in ceno iz [PRVI_H](PRVI_H.md) z novimi utežmi. Uteži koordinat V od 7 dalje so nenegativne. Pri L ni nobenega energijskega člena. Pri H ostanejo samo trije produkti. Za tabelo z in vsako c od 13 projektivnih oznak v F₃³ je F_c(d,s) vsota z(d,u) po vseh u s c·u=s. Velja

    9 z(d,u) = Σ_c F_c(d,c·u) − 4 Σ_v z(d,v).

Pogleda d=0 in d=1 imata po vrsti 243 in 121 pojavitev pri S≠0 ter 0 in 364 pri S=0. Za vsako c ločeno minimiziramo vsoto F_c in devetkratne spodnje meje za pripadajoče energijske člene po vseh histogramih iz `signatures`. Iste uteži morajo prestati oba testa. Dobimo naslednji spodnji meji za devetkratnik vsote tabel in produktov za eno ureditev ene smeri.

| Profil | S=0 | S≠0 |
|---|---:|---:|
| L | 1.053 | 2.295 |
| H | 48.519 | 567 |

Pri L vsoto cen računamo po 364 mrežah iz izbrane L. Pri H štejemo vsak šop, v katerem je vsaj ena H, po enkrat, v njem pa vse poglede H in oba vrstna reda. Tako ima tudi W nenegativno skupno vsoto po kvadratu norme iz SOP_H §2. Skupna cena je v obeh primerih pozitivna.

## Pregled posameznih mrež

| Smer | Upoštevani pogledi na mreži | Mrež | Najvišja strogo negativna cena |
|---|---:|---:|---:|
| L | 1 | 3.774.659 | −56.417.921 |
| H | 1 | 3.736.142 | −11.393.940 |
| H | 2 | 21.854 | −11.004.440 |
| H | 3 | 58 | −332.836.718.778 |

Pri L so vse cene strogo negativne. Pri H je med 3.758.054 mrežami deset z nenegativno ceno. Vsaka vsebuje prečni profil (107,96,59), izključen po NEKRIT262. Zato bi bila v obeh primerih skupna cena po mrežah strogo negativna, kar nasprotuje prejšnji spodnji meji.

Ta račun še ne izključuje bližnjega sloja H ob dovoljeni L. [H262](https://github.com/Freeky7819/vmes-lab/blob/c23c25c37c3fa3f7eeaf248c3ee859027aad0feb/ros/testi/X-20261219-kape-kompas/astra/H262.md) predpostavlja prvo H. Za izločitev prve L je potrebna razširitev tega koraka.

## Ponovitev

Iz tega imenika s standardno knjižnico Pythona 3.10+ po preverjanju navedenih vhodov

```sh
python -B -X utf8 prvi_l.py L
python -B -X utf8 prvi_l.py H
```

[Program s potrdiloma](prvi_l.py) · [izpis L](rezultati/prvi_l.txt) · [izpis H](rezultati/h_ob_l.txt). Brez argumentov preveri program obe točki po vrsti.
