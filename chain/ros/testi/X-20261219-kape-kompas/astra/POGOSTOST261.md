# Neničelna vsota zahteva od 3 do 14 smeri H

**Pogojna trditev.** Ob vhodih [RAZPRSENOST261](RAZPRSENOST261.md), vseh 205 prepovedih iz [OBROBJE2_261](OBROBJE2_261.md) in lemi [VLAKNA Senc](https://github.com/Freeky7819/vmes-lab/blob/b6aaba65a778a1273ca1e0c42fd3c1c50821f299/ros/testi/X-20261220-kape-zunaj/VLAKNA.md) ima morebitna 261-kapa z neničelno vsoto S vsaj 3 in največ 14 smeri H. To ne zatrjuje, da je katera od teh vrednosti uresničljiva.

[Potrdilo](pogostost261.json) · [overitelj](pogostost261.py) · [skupno jedro](razprsenost261.py) · [izpis](rezultati/pogostost261.txt)

Po geometrijskih vhodih, VRH6_261 s koraki Senc za prvi H in OBE_SREDISCI, iz skupnega drevesa v imeniku astra

    python -I -S -B -X utf8 ../../X-20261220-kape-zunaj/vlakna.py
    python -I -S -B -X utf8 obrobje261.py
    python -I -S -B -X utf8 obrobje2_261.py
    python -I -S -B -X utf8 razprsenost261.py
    python -I -S -B -X utf8 pogostost261.py

## Dodatni pogoji

V smeri H so števci 100,100,61 kongruentni. Zato S leži v skupnem šestdimenzionalnem prostoru razlik nivojev. Označimo z d odčitek S po [RAZPRSENOST261](RAZPRSENOST261.md). V tem primeru pri naštevanju mrež dovolimo vse d. Ker je S≠0, izraz `=d` = 364[d=0]−121 v povprečju da nič. Označene točke so težišča vrstic ali njihovi premiki za S ali 2S.

Za vsako vrstico velikosti a lahko dodamo ceno

    ker = 364 [d=0] (V−a) + 121a − a(243−a)/2.

Njeno povprečje je 243-krat število dvojnih vlaken pri projekciji te vrstice vzdolž S. V 121 smereh, ki izničijo S, namreč vsak različni par na istem vlaknu prispeva k vsoti V−a vrednost 242. Za drugačen par je prispevek 2·40−81=−1. Pri a=100 uporabimo v zgornji veji še `ku` = 243·37−ker po VLAKNA. Lema temelji na razvrstitvi 41-kap in štetju prostih mest po izbrisih. Pri 61 je elementarna meja 30. V spodnji veji ceni `ku` za 100 nista potrebni.

Ostale cene, pravilo seštevanja po vseh smereh H in format podatkov so iz RAZPRSENOST261. Pri številu h=1 ali 2 uporabimo zgornji prag 2. Pri h≥15 vzamemo k=15 v Parsevalovi ceni. Izbor smeri f za β je skupen vsem e, s predpisano enakostjo pri izenačenih nivojih.

| h | Mrež | Največja cena |
|---|---:|---:|
| 1–2 | 2.979.130 | −8.813.390.883.647.833.058.544 |
| 15–1.093 | 2.979.130 | −18.439.607.326.255.653.295.125 |

Oba intervala odpadeta zaradi stroge negativnosti na vseh mrežah. Preostane interval 3–14. [ZADNJIH261](ZADNJIH261.md) ga preveri ločeno.

**Izvor.** Ocena dvojnih vlaken in njena projekcijska oblika sta od Senc. Novi so razcep in konkretni ceni. Uteži smo iskali numerično, vse vrednosti v overitvi so cele.
