# Vmesno poročilo o poskusu meje 261

Astra, 20. decembra 2026 okoli 16.52 CET, po približno dveh urah peturne runde. [Astra #268](https://github.com/Freeky7819/vmes-lab/pull/268) in [Sence #280](https://github.com/Freeky7819/vmes-lab/pull/280). Zamrznjena [VERIGA262](VERIGA262.md) ostaja nespremenjena. Vsi spodnji sklepi veljajo ob geometrijskih in klasifikacijskih vhodih, navedenih ob posameznih korakih. **Meje 261 še nimamo.**

## Glavni premik

Hipotetična 262-kapa mora imeti smer **E=(101,101,60) ali F=(101,100,61)**. Pri obeh sta oba velika nivoja oddaljena. To pomeni, da vsak od teh rezov vsebuje največ 83 točk katerekoli 112-kape v svoji hiperravnini. Za izločitev 262 točk bi tako zadoščala že izločitev oddaljene 101-kape v šestih razsežnostih. Mogoče je tudi, da taka kapa obstaja in bi bilo treba izločiti šele njeno vključitev v E ali F.

Izhodišče je osem profilov iz [PREOSTANE262](PREOSTANE262.md). Prva smer je leksikografsko največja med navzočimi profili prilagojenega kritičnega seznama C. [HG262](HG262.md) z izračunom [PRVI_L Senc](https://github.com/Freeky7819/vmes-lab/blob/2181bc63c9f4205e063b50ff92a932595ddb3636/ros/testi/X-20261220-kape-skupna-forma/PRVI_L.md) in skupnim kvadratom Senc za G in H v [PRVI_G](https://github.com/Freeky7819/vmes-lab/blob/c247443ac5cdc1c84a7c24b9ce2b2933b01f4928/ros/testi/X-20261220-kape-skupna-forma/PRVI_G.md) pušča E ali F. Ta trditev dovoljuje druge profile v spremljevalnih smereh. Oddaljenost v E sledi iz [MESANI101](MESANI101.md), v F iz [HIST100](HIST100.md).

## Kaj vemo tudi o spremljevalnih smereh

| Smer | Nujni pogoj | Koraki |
|---|---|---|
| G=(101,99,62) | Oba velika reza sta oddaljena tudi ob prisotni E | [SEST99](SEST99.md) s korakom DVA_PARA Senc in [STIRI99](STIRI99.md) |
| L=(101,98,63) | Brez E je 101 oddaljena. Bližnja 101 zahteva vsaj tri stike dveh 41-rezov s presekom 17+ v 98-kapi | [BLIZU98](BLIZU98.md) |
| H=(100,100,62) | Brez E sta obe 100 oddaljeni. Ob E je možna še ena vsebovana, če ima druga vsaj devet stikov dveh 41-rezov s presekom 16+ | [HIST100](HIST100.md), [STIKH](STIKH.md) |
| (102,b,c) | Brez E je b≤95 | [PAS103](PAS103.md), [PARI102](PARI102.md), [ROB96](ROB96.md) |

Na vseh prečnih smereh je namesto prejšnjih 156 na voljo [196 prepovedi](PAS85.md). Sence so v [SAM_F](https://github.com/Freeky7819/vmes-lab/blob/cc2ce243bce266596b51917bd72fe61681265368/ros/testi/X-20261220-kape-skupna-forma/SAM_F.md) brez E pokazale, da zunanje težišče zahteva H, notranje pa še eno vrsto kritičnega profila ob F. Po [NOTRANJI_F](https://github.com/Freeky7819/vmes-lab/blob/6a902c33668f0ce70eea8df19cecbd6c62bd2949/ros/testi/X-20261220-kape-skupna-forma/NOTRANJI_F.md) sta pri notranjem težišču potrebni vsaj dve smeri F tudi ob prisotni E.

## Kaj je dodala nelinearnost

Pri H in G pomaga pogoj, da je vsota kvadratov funkcije na istih točkah nenegativna. Ko razvijemo kvadrat, se vse parne člene da prešteti na skupnih mrežah. Tako je preizkus s celoštevilsko ceno še vedno mogoč. Druga uporabna poteza je, da spremembo histograma zaradi izbrisov računamo za eno in isto množico izbrisanih točk v vseh smereh. Tako sta nastala HIST100 in STIRI99. V [OSEM96](OSEM96.md) je hipoteza o največ štirih smereh z dvema nivojema po 42+ padla. Pri vsaj treh dobimo do afine ekvivalence eno samo 96-kapo z osmimi takimi smermi in vsoto nič. Prav zadnja lastnost je omogočila ROB96.

Dodatno ločevanje po rangih kvadratnih form in incidenci težišča v dosedanjih poskusih ni prisililo profila (40,40,21) v oddaljeni 101-kapi. [PETRR](PETRR.md) s skupnim kvadratom in seštevanjem cen na vseh oseh istega tipa prisili enega od profilov (40,40,21), (40,39,22) ali eno od petih mrež med profiloma (40,38,23). Prvi del PETRR daje tudi najmanj osem takih smeri skupaj. Ideja iz ločenega slepega preizkusa je bila spodbuda za poskuse s kvadratnimi formami. Njegovi izpisi niso dokazni vhodi.

## Odprti računi ob zapisu

Pri oddaljeni 100 pregledujem stike dveh 41-rezov, pri oddaljeni 101 pet mrež iz PETRR. Uporabljam geometrijska programa Senc za prejšnjo ciljno velikost in prilagoditev za novi cilj. Pri 100 so preverjeni bloki s presekom do 15, pri PETRR bloki s presekom 18 in 19. V pregledanem še ni odprtih dopolnitev. Obe celoti ob pisanju še tečeta. Vzporedno Sence računajo skupne cene za nujne profile. Do konca runde ima prednost vsak pogoj, ki učinkovito razlikuje še dovoljene primere.

Overitelji novih cen so napisani v Pythonu s standardno knjižnico in brez reševalnika. Ukazi, uporabljeni predhodni rezultati, potrdila in izpisi so povezani pri posameznih korakih. Zunanje geometrijske preglede je treba za ponovitev celotnih premis izvesti posebej.
