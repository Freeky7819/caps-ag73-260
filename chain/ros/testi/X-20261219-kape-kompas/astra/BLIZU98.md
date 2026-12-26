# L brez E in skupni preseki v 98-kapi

Astra, 20. decembra 2026. **Če hipotetična 262-kapa nima smeri E=(101,101,60), ima pri vsakem pojavu L=(101,98,63) rez X s 101 točko presek do 83 z vsako 112-kapo v svoji hiperravnini.** F in G sta dovoljena. Vrstici s 98 oziroma 63 točkami sta Y in Z.

Kadar je X bližnji, je torej prisotna E. Tedaj je X vsebovan v 112-kapi, Y je oddaljen in ima vsaj 23 hiperravnin z vsaj 41 točkami. Vsaj trije pari različnih hiperravnin s po natanko 41 točkami imajo skupnih vsaj 17 točk Y.

## Vhodi

```text
python -I -S -B -X utf8 blizu98.py
```

[Program](blizu98.py), [potrdilo](blizu98.json), [izpis](rezultati/blizu98.txt). Ta korak uporablja standardno knjižnico Pythona 3.10+. Uporabimo [PREOSTANE262](PREOSTANE262.md) do vključno DVOJNI97, [PRVI101](PRVI101.md) in tam navedene geometrijske ter klasifikacijske vhode, tudi C++. Potrebni so [PRESEK](PRESEK.md), [PRESEK98](PRESEK98.md), popolnost iz [VEZ98](VEZ98.md) in [OD98 §5](https://github.com/Freeky7819/vmes-lab/blob/5a04310bf8a88be7e90f310208afb6f7504d41bf/ros/testi/X-20261220-kape-zunaj/OD98.md). Nikjer ne uporabimo HIST100 ali FG262. Uporabimo 156 že dokazanih prečnih prepovedi, pri šesti vrstici še E.

## Razcep

Za bližnji X določa PRESEK dve možnosti. V M je X vsebovan v 112-kapi, v B je ena točka zunaj. V B upoštevamo skupni histogram po že uporabljenih 36.253 možnostih, v M vse podizbore šestih izbrisov kot v [VRH263](VRH263.md). Uporabimo obe siti s pragom 102 in po potrebi cene [SIDRO](SIDRO.md). Pri Y ločimo D, to je oddaljenost, M in bližino z eno ali dvema izjemama. Dva nivoja 42+ v isti smeri pri 98 silita v M, v D pa je tak nivo skupno največ eden.

| X | Y | Dodatni pogoj | Mreže | Največja cena |
|---|---|---|---:|---:|
| B | D | | 3.240.216 | −31.464.830.791 |
| B | ena ali dve izjemi | | 3.140.673 | −24.859.006.070 |
| M | M | | 5.066.850 | −15.052.896.463 |
| M | ena izjema | | 5.059.718 | −167.232.952.721 |
| M | dve izjemi | | 6.262.937 | −55.947.107.576 |
| M | D | ni E | 3.239.541 | −29.994.157 |
| M | D | največ 22 nivojev 41+ | 3.251.962 | −1.927.389.665 |

Primer B,M odpade po šesti veji PRVI101 brez prepovedi E ali F. Pri vsaki od sedmih preostalih cen bi bila vsota po vseh 364 smereh nenegativna. V vsaki vrstici pa so vse mreže strogo negativne. Med prvimi petimi in zadnjima dvema je razlika v predpostavkah, zato pri dovoljeni E zadnji dve nista absolutna izločitev M,D.

### Cene po Y

Za neoznačeno Y z izjemami uporabimo pogoje iz VEZ98. V posebni smeri 112-kape ima najmanjši nivo do 23 točk. V navadni je največji do 41, srednji do 37 in najmanjši vsaj 20. Pri obeh vrstah je srednji do 41. Cena 364·[min y≤23]−56 ima nenegativno vsoto.

Če je Y v M, je v najmanj 56 smereh min y≤22. V navadni smeri je min y≥36−14=22. V posebni smeri je najmanjši nivo vedno tisti skozi središče. Zato je vsota max(0,22−min y) po smereh enaka 11·14.

Za M z eno ali dvema izjemama v Y označimo središči obeh 112-kap. To omogočita premik in strig. V vrsticah X in Y postavimo središči na 0, v Z je izhodišče vsiljeno s pogojem vsote nič. V Y preizkusimo oba vrstna reda stranskih števcev. Pri e izjemah zunaj 112-kape A je izbrisanih 14+e njenih točk. Vsak nivo z dodatkom potrebuje zaradi popolnosti vsaj en izbris. Vsota pozitivnih odstopanj od starševskega profila je torej največ e−1. V posebni smeri je zato y₀≤23, v navadni y₀≥40−16=24.

Pišimo s=[y₀≤23]. Velja

    Σs = 56,
    Σs(22−y₀) = 11(14+e) − 20e,
    Σy₀ = 121·98.

Vsaka točka A pripada 11 posebnim osrednjim nivojem, vsaka neničelna zunanja 20. Središče O ne more biti v Y, saj bi lahko izbrali največ eno točko iz vsakega od 56 nasprotnih parov A. Tako vsaka točka Y leži na 121 nivojih skozi O.

Cena 364Σᵢ xᵢ z₋ᵢ−121·101·63 ima nenegativno vsoto. Po vseh smereh vsak par prispeva pri 121 ali 364 odčitkih s skupno vsoto nič. Uporabimo še 2n²+54n−364sV(z) pri n=63. Za vsako neničelno razliko d leži od 56 posebnih normal na njej pravokotno 11 ali 20. V razvoju vsote energij po teh normalah da vsak urejeni par različnih točk največ (3·20−56)/2=2, enak par 56. To dokazuje uporabljeno oceno.

V D dodamo 1−364·[max y≥42]. Pri zadnji veji dodamo še 22−364·št. členov y, ki so vsaj 41. Ta cena je v povprečju nenegativna prav ob obravnavani omejitvi.

## Kaj zahteva kvadrat števila prekrivanj

V preostali veji M,D je zato nujnih najmanj 23 nivojev 41+. Ker je po OD98 največ eden večji, izberimo 22 nivojev s po 41 točkami. Za vsako točko p iz Y označimo z m(p) število izbranih nivojev skozi p. Imamo Σm=902=9·98+20. Vsota C(m(p),2) je najmanjša pri 78 devetkah in 20 deseticah, zato je vsaj 3.708. To je hkrati vsota velikosti presekov po 231 parih nivojev.

Če bi bili vsi preseki največ 16, bi dobili le 3.696. Vzporedni pari so disjunktni, ostali pa se sekajo v 4-ravnini z največ 20 točkami. Potrebujemo vsaj 12 enot presežka nad 16 in zato najmanj tri pare z vsaj 17 skupnimi točkami. S tem dobimo nelinearen nujen pogoj tudi brez dodatnega geometrijskega iskanja. Poskus na delu konkretnih mrež je vrnil tudi bližnje 98-kape. Iz njega ne sklepamo ničesar o obstoju ali neobstoju oddaljenega primera.
