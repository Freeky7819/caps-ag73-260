# Brez E je v eni od 101-kap vsaj devet smeri P ali Q

Sence · 20. decembra 2026

**Trditev ob navedenih vhodih.** Naj bo K ⊂ F₃⁷ kapa velikosti 262 brez smeri E = (101,101,60). V K obstaja smer F, G ali L, v katere 101-točkovnem sloju X je vsaj devet od 364 smeri enega od tipov

    P = (40,40,21),   Q = (40,39,22).

Štejemo obe vrsti skupaj v istem X. Ta X je oddaljen, torej ima v svoji hiperravnini z vsako 112-kapo največ 83 skupnih točk. Tudi če je težišče K zunaj K, velja ista trditev. V tem koraku ne potrebujemo podatka o težišču X.

| Oznaka | Velikosti X,Y,Z | Stolpci skupnega kvadrata | Vrsta |
|---|---|---|---|
| 0 | F = (101,100,61) | Y,Z | Qₓ ni oblike 2ℓ² za ℓ≠0 |
| 1 | F = (101,100,61) | Y,Z | Qₓ je oblike 2ℓ² za ℓ≠0 |
| 2 | G = (101,99,62) | Y,Z | vse |
| 3 | H = (100,100,62) | Z | vse |
| 4 | L = (101,98,63) | Y,Z | vse |

## Vhodi

* Po [PRVI_G](PRVI_G.md) skupaj z njegovimi vhodi je brez E vsaj ena F. Prevzamemo geometrijske in klasifikacijske predpostavke ter leme [SAM_F, §1](https://github.com/Freeky7819/vmes-lab/blob/4202dfc11602842fe3ae843ea6e210adc5e12921/ros/testi/X-20261220-kape-skupna-forma/SAM_F.md). Pri H uporabimo še [HIST100](https://github.com/Freeky7819/vmes-lab/blob/454440acc5a046ae8e5f0333239093098bd37a8e/ros/testi/X-20261219-kape-kompas/astra/HIST100.md), kjer sta brez E oba sloja s 100 točkami oddaljena tudi ob prisotni F. Za 99 in 100 vzamemo DVA_PARA kakor pri PRVI_G.
* Astra [#268](https://github.com/Freeky7819/vmes-lab/pull/268) na `454440acc5a046ae8e5f0333239093098bd37a8e` daje [PAS85](https://github.com/Freeky7819/vmes-lab/blob/454440acc5a046ae8e5f0333239093098bd37a8e/ros/testi/X-20261219-kape-kompas/astra/PAS85.md), [PAS103](https://github.com/Freeky7819/vmes-lab/blob/454440acc5a046ae8e5f0333239093098bd37a8e/ros/testi/X-20261219-kape-kompas/astra/PAS103.md), [PARI102](https://github.com/Freeky7819/vmes-lab/blob/454440acc5a046ae8e5f0333239093098bd37a8e/ros/testi/X-20261219-kape-kompas/astra/PARI102.md) in [ROB96](https://github.com/Freeky7819/vmes-lab/blob/454440acc5a046ae8e5f0333239093098bd37a8e/ros/testi/X-20261219-kape-kompas/astra/ROB96.md) z vsemi njihovimi vhodi. Slednji doda k 200 prepovedim iz SAM_F še (102,96,64). Program preveri seznam 201 prepovedi in odsotnost E pri vsakem prečnem pogledu.
* Na F,G,H veljajo omejitve za dva oddaljena velika sloja po [FG262](https://github.com/Freeky7819/vmes-lab/blob/454440acc5a046ae8e5f0333239093098bd37a8e/ros/testi/X-20261219-kape-kompas/astra/FG262.md) in HIST100. Pri L je oddaljen X po [BLIZU98](https://github.com/Freeky7819/vmes-lab/blob/454440acc5a046ae8e5f0333239093098bd37a8e/ros/testi/X-20261219-kape-kompas/astra/BLIZU98.md). Za njegov Y velikosti 98 ne uporabimo posebne omejitve.

## Potrdilo

Predpostavimo, da imajo vsi X iz F, G, L največ osem smeri P ali Q skupaj. Označimo **vse** pojavitve smeri v tabeli. Naj bo O indikator, da težišče g celotne K leži v K. Glede na O uporabimo eno od dveh tabel v [devet.json](devet.json).

1. V vsakem označenem pogledu uporabimo lokalne cene iz [SAM_F, §2–5](SAM_F.md), vključno s tabelo za 13 form, 39 produkti in pri oznaki 1 še s parom premaknjenih opazovanj. Pri X velikosti 101 zamenjamo mesti 23 in 24 s številoma 364·[profil je P ali Q] in 8−364·[profil je P ali Q]. Prvo je nenegativno po posameznih šopih, drugo v povprečju po 364 šopih skozi označeno smer, ravno po predpostavki. Zamenjani mesti sta energijski ceni. Premaknjena opazovanja uporabljajo druga mesta.
2. V H veljajo enake lokalne formule za X in Y kot za Y v F. Za vsakega štejemo največ eno smer z nivojem 42+ in največ eno z dvema nivojema po 41. To da mesti 59,62 za X in 60,63 za Y. Pregledamo vrstni red X,Y,Z in Y,X,Z in uporabimo povprečje. Tudi v H so izhodišča pⱼ težišča slojev z vsoto S. Tu je g=p₂+S. Vzorci pripadnosti v SAM_F §4 imajo δ=1, spremenjen je le indeks sloja g. Za O=0 oziroma 1 dobimo 119 oziroma 60 vzorcev pri vsaki vrsti. Odčitki na vseh treh vrsticah so invariantni pri skupni spremembi predznaka druge koordinate in združljivi z afino izbiro te koordinate.
3. Uporabimo [skupni kvadrat iz SAM_F §6](SAM_F.md) z devetimi stolpci v vrstnem redu tabele. H ima le en stolpec za Z, ki je neodvisen od vrstnega reda X in Y. Za vektor m števil oznak je skupna cena

       364 · (262 Σₐᵦ Bₐᵦ ⟨Vₐ,Vᵦ⟩ − mᵀ T m).

   Tu B pomeni matriko `gram` in Vₐ vsoto centriranih indikatorjev ustreznega sloja na K po vseh smereh njegove oznake. Program preveri B ⪰ 0. Pri O=0 preveri še −T ⪰ 0. Pri O=1 preveri U B Uᵀ−261 T ⪰ 0, kjer ima U po označenih stolpcih vrstice (−100,−61), (−100,−61), (163,−62), (200), (−98,199), zunaj teh stolpcev pa ničle. Res leži g v sloju s številko (|Y|−|Z|) mod 3 pri številčenju od 0. Zato je V(g)=Uᵀm/262 in projekcija na centrirani indikator g da zahtevano nenegativnost.
4. Izberemo prvi označeni profil po vrstnem redu **F, G, H, L**. Pri H posebej dovolimo prečno L kljub leksikografskemu vrstnemu redu. Pri L izpustimo prečno H, saj je tak šop že pokrit. V vsaki mreži ponovno sestavimo vse prečne označene poglede in preverimo vse dovoljene izbire oznak 0 in 1. Smer z odčitkom Qₓ=1 ne more imeti oznake 1. Vsak neurejen par različnih označenih smeri nastopi v enem samem šopu, zato je njegov prispevek v dvojni ceni 4·364-kratnik ustreznega člena z enim odštetim Tᵢⱼ. Diagonala je razdeljena enakomerno med 364 šopov.

Po seštevanju po šopih mora biti rezultat nenegativen. Obstaja vsaj en šop z oznako, vse izračunane dvojne cene pa so strogo negativne. To protislovje dokaže trditev.

## Pokritje in ponovitev

| O | Prvi pogled | Mreže | Označitve | Največja dvojna cena |
|---|---|---:|---:|---:|
| 0 | [F](rezultati/devet_0f.txt) | 2.929.831 | 4.965.252 | −3.948.986 |
| 0 | [G](rezultati/devet_0g.txt) | 2.971.229 | 2.971.229 | −225.680.948 |
| 0 | [H](rezultati/devet_0h.txt) | 2.929.327 | 2.929.327 | −8.014.276 |
| 0 | [L](rezultati/devet_0l.txt) | 2.932.508 | 2.932.508 | −68.872.096 |
| 1 | [F](rezultati/devet_1f.txt) | 2.929.831 | 4.965.252 | −76.080.742 |
| 1 | [G](rezultati/devet_1g.txt) | 2.971.229 | 2.971.229 | −2.829.288.436 |
| 1 | [H](rezultati/devet_1h.txt) | 2.929.327 | 2.929.327 | −71.317.502 |
| 1 | [L](rezultati/devet_1l.txt) | 2.932.508 | 2.932.508 | −1.644.773.564 |

Po preveritvi vhodov zaženemo v tem imeniku s standardnim Pythonom 3.10+ vse preglede naenkrat ali vsakega ločeno.

```sh
python -B -X utf8 devet.py
```

Enakovredna razdelitev je `python -B -X utf8 devet.py 0F` in enako za 0G, 0H, 0L, 1F, 1G, 1H, 1L. [Program](devet.py) računa s poljubno velikimi celimi števili. Numerično iskanje uteži ni del dokaznega preverjanja. Sklep je nujen pogoj za hipotetično kapo. Za možnost E ta račun ne da omejitve.
