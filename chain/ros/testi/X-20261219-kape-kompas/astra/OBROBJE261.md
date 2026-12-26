# Še 64 prepovedi zunaj obveznega seznama

**Pogojna trditev.** Ob vhodih in izločitvah do [VRH6_261](VRH6_261.md) ter [PRAG105](PRAG105.md) je v vsaki smeri morebitne 261-kape v F₃⁷ največji nivo a velik največ 110. Pri 109 in 110 ima drugi nivo b največ 90 točk, pri a od 104 do 108 največ 92. Nivoje urejamo padajoče.

[Potrdilo](obrobje261.json) · [overitelj](obrobje261.py) · [izpis](rezultati/obrobje261.txt)

    python -I -S -B -X utf8 obrobje261.py

Začetni seznam B vsebuje 136 splošnih prepovedi po VRH6_261. Ker v [C](MOD9_261.md) ne ostane nič od (102,100,59) navzgor, [PRAG105](PRAG105.md) dovoli dodati (105,96,60). Dobimo **137**. To ne potrebuje izločitve prvih K, J ali I. Za vseh 64 novih profilov uporabimo isti B, brez sprotnega dodajanja.

Pri a≥104 leži prvi nivo X v 112-kapi po [NAD101](NAD101.md). Za drugi nivo Y dopuščamo vsako kapo. Uporabimo sito skupnih mrež in osnovne cene iz [PRAG101I](PRAG101I.md) in [snop261.py](snop261.py). Zapis je trojica osnovne vrstice, dodatnih projekcijskih cen ter cen za histogram X. Tretji seznam je lahko prazen. Pri 104 do 106 uporabimo [VRH2_261](VRH2_261.md), pri 107 do 111 [VRH3_261](VRH3_261.md) z vsemi označenimi histogrami za 1 do 5 izbrisov. Pri 112 je dodatni seznam prazen.

Projekciji po U,V iz [RANG261](RANG261.md) beremo iz iste označene mreže, pri treh velikostih, deljivih s tri, uporabimo tri vektorje iz PRAG105. Zgornje cene `ku1.k` so iz [VRH6_261](VRH6_261.md), z dodatkom, da v Y ni več kot ⌊b/2⌋ dvojnih vlaken. Pri vektorju nič spodnja cena v povprečju da nič. Vsi dodatni množitelji pri neenakostih so nenegativni.

Skupaj **36.095.502** vrednotenj. Največja celoštevilska cena je **−56.860.954.936**. Ker bi bilo povprečje po 364 smereh nenegativno, odpade vseh 64 profilov. Tako je splošno izključenih 201 profilov od 507, od tega 69 zunaj C.

**Izvor.** Novi so izbor profilov, 64 cen in njihov preizkus. Vhodi o kapah nižjih dimenzij iz [VERIGA261](VERIGA261.md) vsebujejo ločene izčrpne račune v C++. Za iskanje uteži smo uporabili solver. Overitelj uporablja le standardno knjižnico in cela števila.
