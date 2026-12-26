# Izločitev (106,96,59) z energijo Z na ničlah forme Y

**Ob geometrijskih vhodih [VERIGA261](VERIGA261.md) je v morebitni 261-kapi v vsaki smeri prepovedan tudi (106,96,59).** To je 121. splošna prepoved. Od [136 obveznih možnosti](MOD9_261.md) ostane **19**, med njimi je največja (105,97,59). Zgornji rob velja za prvi profil iz C. Ni trditve, da bi vsi 6D rezi imeli največ 105 točk.

[Potrdilo](energija261.json) · [overitelj](energija261.py) · [izpis](rezultati/energija261.txt)

Po geometrijskih in računskih vhodih [VRH3_261](VRH3_261.md) izvedemo

    python -I -S -B -X utf8 energija261.py

Uporabljamo prejšnjih 120 prepovedi. X je vsebovana v 112-kapi. Pri Y in Z posebna klasifikacija ni potrebna. Odločilni dodatek k [mreži](PRAG101I.md) in [cenam šestih izbrisov](VRH2_261.md) je energijska ocena Senc iz [NIC_H §2](https://github.com/Freeky7819/vmes-lab/blob/baa392150a9ced7c0fd608d68dc6381787cd7457/ros/testi/X-20261220-kape-isti-dvig/NIC_H.md), uporabljena tudi v [PRVI_I](https://github.com/Freeky7819/vmes-lab/blob/baa392150a9ced7c0fd608d68dc6381787cd7457/ros/testi/X-20261220-kape-smeri-261/PRVI_I.md). Dokaz tukaj uporabi šibkejši del ocene in nobenega sklepa o H ali I. OBE261 in DVA_PARA nista potrebna.

## Iste označene točke za vseh 364 normal

Tri vzporedne 6-prostore predstavimo v skupnih koordinatah. Na X izberimo središče O polne kape. Na Z izberimo težišče R=ΣZ/59=−ΣZ. Na Y vzamemo P=−O−R. V vsaki mreži je koordinata O nič. Pri d=z₁−z₂ je torej odčitek R enak −d in odčitek P enak d po modulu 3. Za vrstico A s točko L je

    Q_A(u) = Σ_{v∈A} u(v−L)²

homogena kvadratna forma na prostoru normal. Ker je kvadrat neničelnega elementa 1, so odčitki Q_X,Q_Y,Q_Z po vrsti 106−x₀, 96−y_d, 59−z_{−d} po modulu 3. To ostane res pri neodvisni dovoljeni spremembi koordinat v mreži, saj točke sledijo isti afini spremembi.

Za Q∈{Q_Z,Q_Y,Q_X−Q_Z} dodamo za posamezno smer ceno

    α [Q=0] + β [Q=1] + γ + w [Q=0] V_Z,

kjer je V_Z=z₀²+z₁²+z₂²−z₀z₁−z₁z₂−z₂z₀ in w≥0. Le pri Q_Y je w neničelna. Vse 13 diagonalnih tipov dobimo z rangom 0–6 in za pozitiven rang največ eno dvojko v diagonali. Dve dvojki zamenjamo z enicama s prehodom na vsoto in razliko spremenljivk. Pri številih h₀,h₁ projektivnih ničel in enic vsakega tipa overitelj preveri

    α h₀ + β h₁ + 364γ + w L ≥ 0,

kjer je L spodnja meja vsote V_Z na ničlah Q. Najmanjše vrednosti v zapisanem vrstnem redu form so 20, 176 in 218.

## Kratka izpeljava ocene L pri n=59

Razcepimo prostor po rangu r forme Q. Za m=3^(6−r) vlaken T v F₃ʳ s k=|T| in za nedegenerirani del q dobimo

    n² + 2 Σ_{Q(u)=0, projektivno} V_Z(u)
      = m Σ_T ( k² + 2 Σ_{q(v)=0, projektivno} V_T(v) ).

Res je V kvadrat modula vsote tretjih korenov enote. Seštevanje po radikalu uniči vse pare iz različnih vlaken, znotraj istega vlakna pa prispeva faktor m. Vsaka projektivna smer nastopi z obema predznakoma. Ničelna normala prispeva kvadrat velikosti.

* Pri r=0, r=1 in q=u₁²+u₂² ni neničelnih ničel v nedegeneriranem delu. Z minimizacijo Σ k² pri vsoti n dobimo L=d(m−d)/2, kjer je d=n mod m.
* Pri r=3 ima q štiri projektivne ničle. Kadar 3 ne deli k, je vsaka od štirih energij vsaj 1. Pri k=3 je vsota točk T neničelna, ker je T kapa. Vsaj dve od štirih normal jo zaznata. To overitelj preveri za vse neničelne vsote do predznaka. Zaznava pri k=3 zahteva energijo vsaj 3. Sledi k²+2(4[3∤k]+6[k=3])≥6k za vseh k=0,…,27 in torej L=n(162−n)/2.
* Sicer zadošča L=h₀, saj 3 ne deli 59.

Pri vsaki od **1.454.972** mrež je celotna cena največ **−128.206.854.842**. Ker se mora čez 364 smeri sešteti v nenegativno vrednost, je profil nemogoč.

**Izvor in popravek.** Prevzeli smo izpeljavo po vlaknih in uporabo form iz navedenih del Senc. Nova je kombinacija pri (106,96,59), skupaj z odčitkoma jeder na Z in histogramom X. Prvotni prenos uteži iz iskanja je v izrazu za eno mrežo napačno dodal faktor 364. To je zavrnil prvi celoštevilski pregled. V popravljeni različici je ta faktor pri γ šele ob vsoti po vseh smereh. Za končno preverbo ni potreben solver.
