# Profil (101,97,63) zahteva v C vsaj H

**Pri 261 točkah ob vhodih spodaj.** Če nastopi (101,97,63), je neki profil iz [C](MOD9_261.md) leksikografsko vsaj H=(100,100,61). Kadar ima obravnavana 101-kapa eno zunanjo točko glede na Hillovo kapo, mora biti nek profil iz C vsaj (101,98,62). Vse profile primerjamo v padajoči ureditvi.

Posledično sta ob prvem I=(100,99,62) zunaj C po vsem prostoru prepovedana **(105,96,60)** in **(101,97,63)**. Ob prvem H je prvi od teh prepovedan, pri drugem bi morala biti njegova 101-kapa vsebovana v 112-kapi.

[Potrdilo](prag101i.json) · [overitelj](prag101i.py) · [jedro](snop261.py) · [izpis](rezultati/prag101i.txt)

    python -I -S -B -X utf8 prag105.py
    python -I -S -B -X utf8 prag101i.py

## Izpeljava

Uporabljamo prejšnji [PRAG105](PRAG105.md) z njegovimi geometrijskimi vhodi, med katerimi sta [STIKPQR](STIKPQR.md) in [PRESEK](PRESEK.md). Pri 101 je zato preostala izbira M ali B. M pomeni vsebovanost v Hillovi 112-kapi. B pomeni eno točko zunaj in 12 izbrisanih iz 112-kape. Razcep za 101 je tako kot v verigi za 261 odvisen od ločenih klasifikacijskih in računalniških korakov, vključno s C++. Ne uporabljamo končne meje v 7D, DVA_PARA in sklepa o prepovedanih 101 profilih. Dodatna smer (99,98,64) ostane dovoljena.

Vsaka veja je dokaz s protislovjem. Predpostavimo (101,97,63) in dovoljeni prag v C. S tem odpade (105,96,60). V vseh treh drugih pogledih snopa pustimo vsak profil iz C do vključno praga in vse preostale profile zunaj C. Za 97 in 63 zahtevamo samo lastnosti kape.

| Vrsta 101 | Največji dovoljeni profil iz C | Število mrež | Največja cena |
|---|---|---:|---:|
| M | (100,99,62) | 3.377.712 | −381.442.263.077 |
| B | (100,100,61) | 3.391.292 | −331.732.806.997 |

### Mreža in cena

Normalizacija je enaka kot pri [PRAG105](PRAG105.md). Prva celica x₀ leži na nivoju središča polne kape, razvrstimo x₁≥x₂, v drugi vrstici dovolimo oba ciklična reda in v tretji vse ureditve. Pri prečni trojici z vsoto n≥101 zahtevamo podprofil (45,45,22) ali (40,36,36). Pri vseh devetih prečnih trojicah z znano geometrijo uporabimo [VRH263, razdelek o filtrih](VRH263.md) in razširitev na n=101 iz [VRH261](VRH261.md). V veji B pri mejah 25, 33 in 37 ter v številu možnih izbrisov za odboj prištejemo še 1 za izjemo v X. Na primer, pogoj za isti 45-starš na stranski veliki celici je xᵢ≥37+ε+e za ε=[X je B] in zgornjo mejo e za število izjem prečnega reza.

Osnovno ceno iz [PRVIG263](PRVIG263.md) ovrednoti `trije263.params`. Poleg nje uporabimo [SIDRO](SIDRO.md) v 27 točkah. Tudi pri B je središče **polne** kape fiksna točka. Tam uporabimo samo splošne ocene pripadnosti, sekant in mešanih parov. Funkcija `no_tail` zahteva ničelne uteži vseh dodatnih ocen, ki bi terjale vsebovanost X. Pri naravnih velikostih vrstic ni zahteve po deljivosti s tri.

Pri B z `sredina101.enumerate101` in `blizu.generate` znova zgradimo vseh **36.253** označenih histogramov (71 vrst vrstic). Za upravičenost vrnitve ene notranje točke glej [NAD101](NAD101.md). Za vsako od desetih sekant zunanje točke mora manjkati vsaj en konec. Po izbiri po enega konca ostaneta še dva izbrisa. Zato je mogoče vsaj enega od njiju vrniti do 102 ob isti zunanji točki. Pri 102 pregledamo vse možnosti ponovnega odvzema do 101. Najmanjša skalarna vrednost priložene cene na histogramih je 346.

Tako ima vsota cene čez 364 snopov v obeh primerih nenegativen predznak, toda vsaka posamezna mreža ima strogo negativno ceno. Iz pregledanih pragov sledita oba sklepa.

### Zapis

Zapis jedra `snop261.one` vsebuje profil, vrsti X in Y, število mrež, uteži za `params`, uteži za `marks`, ceni na histogramih X in Y ter stikalo za odboj še z druge strani. V tem potrdilu sta cena na histogramih Y in drugo sito izključena. Vse uteži se preverijo celoštevilsko s standardno knjižnico. Za iskanje smo uporabili solver.

**Izvor.** Sence so vprašale po drugi od treh izpuščenih smeri za delo pri I. Nova sta konkretna pragova za oba tipa 101. Iz obstoječih dokazov smo prevzeli geometrijo, tipe cen, katalog in način preverjanja. Pri večjem pragu H je pilot pri M ostal odprt. To ni priča za obstoj.
