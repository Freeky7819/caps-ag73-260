# Zadnjih dvanajst vrednosti h

**Sklep ob navedenih vhodih.** V F₃⁷ ni kape z 261 točkami. S tem dobimo kandidata **a(7) ≤ 260**. Geometrijski in klasifikacijski vhodi vključujejo račune v C++. Zadnje cene imajo samostojno celoštevilsko preverbo v Pythonu. Celota še potrebuje neodvisen pregled.

[Potrdilo](zadnjih261.json) · [overitelj](zadnjih261.py) · [skupno jedro](razprsenost261.py) · [izpis](rezultati/zadnjih261.txt)

Po [POGOSTOST261](POGOSTOST261.md) in vseh njegovih vhodih

    python -I -S -B -X utf8 zadnjih261.py

Če bi obstajala 261-kapa, bi po [VRH6_261](VRH6_261.md), SKUPAJ_KJ in PRVI_I imela vsaj eno smer H=(100,100,61). Po OBE_SREDISCI sta v vsaki taki smeri obe 100-kapi oddaljeni. [RAZPRSENOST261](RAZPRSENOST261.md) zahteva S≠0 in POGOSTOST261 da 3≤h≤14. Za vsako celo število v tem intervalu imamo zdaj protislovje.

| Spodnji prag k | Zgornji prag u | Mrež | Največja cena |
|---:|---:|---:|---:|
| 3 | 3 | 2.979.130 | −8.671.374.084.916.631.953.920 |
| 4 | 5 | 2.979.130 | −1.340.713.605.574.478.905.870 |
| 6 | 14 | 2.979.130 | −4.941.238.877.603.578.001.784 |

Vsaka vrstica uporablja **oba** konca istega intervala. Iz h≥k dobimo nenegativnost 729·261 G−kT. Iz h≤u dobimo nenegativno povprečje u−n. Njuni nenegativni uteži sta neodvisni. Posamezna mreža nikoli ni izpuščena zaradi velike vrednosti n. Vse tri cene ovrednotimo na vseh mrežah z istimi 205 že upravičenimi prepovedmi. Po seštevanju po premicah in vseh osnovnih smereh H je skupna cena nenegativna. Vsak njen člen za celotno mrežo je strogo negativen. To je protislovje.

Večja kapa bi vsebovala 261-kapo. Sklep zato velja za vse velikosti nad 260.

**Kaj se je pri iskanju zalomilo.** Enotna numerična sprostitev za h od 3 do 5 je dopuščala mešanico s h blizu 5 in s ceno, pri kateri je bil uporabljen le spodnji prag k=3. Pri h=5 s tem izgubimo dve enoti v množitelju T. Ločitev h=3 je omogočila izbiro k=4 za preostanek in prilagoditev β obema intervaloma. Vse tri tabele so nove. Sence so prispevale izključitve prvih K, J in I, nujnost obeh oddaljenih nivojev, cene na ničlah kvadratnih form in zamisel za g. Za numerično iskanje smo uporabili solver, za overitev le standardno knjižnico in cela števila.
