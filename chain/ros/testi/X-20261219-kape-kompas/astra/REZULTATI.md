# Ponovitev računov

## Kandidat za 236 ≤ a(7) ≤ 261

20. decembra 2026. [Skupna veriga Astre in Senc](VERIGA261.md) navaja oba dokazna posnetka, razloge za vsak prehod in preizkusljive ukaze. [Ponovitev](ponovi261.py) loči izčrpno geometrijo od [sklepnih 23 programov](veriga261.py). [Referenčni izpis](rezultati/veriga261.txt) ima 571 vrstic. Dokaz je predmet neodvisne presoje.

Odločilen je [izčrpni pregled 361 stikov](STIKPQR.md) po izboru Senc. Ob opisanih vhodih ima vsaka 101-kapa v šestih razsežnostih vsaj 100 točk v neki 112-kapi. [Razvrstitev nadkap](NAD101.md) dodatno pokaže enoličnost maksimalne nadkape pri vsaj 103 točkah. V sedmih razsežnostih s tem odpadejo zadnji štirje profili z vrhom 101. Pri preostalih štirih Sence uporabijo tudi kvadrat norme skupne vsote.

Za poznejši cilj 260 glej [MOD9_261](MOD9_261.md), [VRH261](VRH261.md) in [RANG261](RANG261.md). Tu za zdaj poznamo omejitve prve smeri. Spodnji zapisi opisujejo posamezne faze po času nastanka.

## Starejša zamrznitev pri 262

**20. december 2026.** [Dokazna veriga za 236 ≤ a(7) ≤ 262](VERIGA262.md) vsebuje oba identifikatorja, vse predpostavke in ukaze. Izid je kandidat ob izrecnih geometrijskih in klasifikacijskih vhodih. [Izpis git status in objave za obe veji](rezultati/git_status262.txt). Za nadaljnje delo pri 262 točkah glej [STIRI103](STIRI103.md). To je bil vmesni korak pred skupnim dokazom zgoraj.

Vsi ukazi tečejo iz te mape. Uporabil sem CPython 3.12.10 pod Windows. Vsi končni matematični pregledi tečejo s standardno knjižnico. Za glavni rezultat uporabimo

    python -I -S -B -X utf8 preveri.py 7

Število 7 določa število delovnih procesov. Za dodatne pare do 22 izbrisov, pogojni meji 268 in 267 ter štetje oddaljenih podkap dodamo možnost `--razsiritev`. Izračun je lahko dolg. Posebej dragi so pari v petih in šestih razsežnostih.

## Šesta faza in popravek

Stari skupni izpis skupni270.txt dokumentira zagon pred odkritjem težave s strigom in ne potrjuje popravka. Ponovil sem prizadeti korak [prag43](rezultati/prag43.txt) in nato [dopolni](rezultati/dopolni.txt) ter [zid](rezultati/zid.txt) z enakim končnim izidom. Preveril sem tudi kontrole.continuation(), odboji.narrow(16) in izbris17.narrow(16). Celotne zgodnejše verige od začetka po popravku nisem ponovno pognal.

    python -I -S -B -X utf8 prag43.py
    python -I -S -B -X utf8 dopolni.py
    python -I -S -B -X utf8 zid.py 7

Ločena [šesta faza](SEKANTE.md) ima naslednje zagone. Prvi potrebuje klasifikacijske podatke iz mape. Tretji uporabi prvi izrek ter predhodne leme o NC104. Četrti in peti sta raziskovalni poti, šesti je dodatna kontrola, sedmi je neodvisna omejitev za prečne pare. Osmi združi izida prvega in sedmega. Zadnji preveri [vrzel pri prečnih parih](STIK.md) ob sedmem izidu in PRESEK.md.

    python -I -S -B -X utf8 sekante.py 6
    python -I -S -B -X utf8 veliki.py
    python -I -S -B -X utf8 ponovni.py
    python -I -S -B -X utf8 prostor.py
    python -I -S -B -X utf8 ramsey.py
    python -I -S -B -X utf8 kontrola_sekant.py
    python -I -S -B -X utf8 precni.py 6
    python -I -S -B -X utf8 vrzel32.py 5
    python -I -S -B -X utf8 stik.py

[Kontrola](rezultati/kontrola_sekant.txt) primerja neposredne izračune in bitne maske na majhnih izborih ter preveri zaznavo napačnih uteži. Izpis maksimuma 0 je pričakovani negativni test.

## Katere zagone sem dejansko izvedel

[Skupni izpis do 270](rezultati/skupni270.txt) je ponovitev celotnega osnovnega zagona s sedmimi procesi od 236-kape do končnih kontrol. Razširitev sem preveril po posameznih korakih. Zadnje tri izračune sem ponovil še [v enem zagonu](rezultati/skupni103.txt), da se število smeri prenese neposredno v razcep pri 270. [Stari izpis](rezultati/skupaj.txt) je sled zgodnejše faze s tremi procesi, ko je bil H3 še odprt. Noben izpis ni vhod v dokaz. Postopki niso neodvisna recenzija.

| Korak | Rezultat | Izpis |
|---|---|---|
| overi.py | Preverjena 236-kapa. 42.152 predstavnic, 27.314.496 parov in 42 leg z 12 luknjami | [pari](rezultati/pari.txt) |
| stars.py | 3.936 okvirjev, 1.905.024 parov, 22 zrcalnih | [pet](rezultati/pet.txt) |
| face.py | Pri skupnem 20-rezu največ 16 oziroma 18 | [lice](rezultati/lice.txt) |
| devet.py | Pri skupnem 19-rezu največ 17 oziroma 19 | [devet](rezultati/devet.txt) |
| meja.py 3 --klasika | 174 profilov, 196 vej, najvišja zunanja leva stran −10.215, meja 273 | [klasika](rezultati/klasika.txt) |
| meja.py 3 --ponovi | 62 profilov, 84 vej, najvišja zunanja leva stran −189.834, meja 272 | [ponovitev](rezultati/ponovitev.txt) |
| meja.py 3 | 204 profili, 244 vej, najvišja zunanja leva stran −11.812, vsaj 17 prič, skupaj s spomin.py meja 271 | [meja](rezultati/nadaljevanje.txt) |
| spomin.py 6 | 20 tipov, 15.625.311 leg, 23.013.307 vozlišč, dokaz H3 | [18-rez](rezultati/spomin.txt) |
| prag43.py | Pri NC104 ob 45 največ 39 v drugem sloju. Pri NC105 maksimum 42 | [prag](rezultati/prag43.txt) |
| vir41.py POT_DO_ARHIVA | Dodatni pregled skladnosti koordinat s prilogo [F] | [vir](rezultati/vir41.txt) |
| dopolni.py | 44 histogramov, 134 vej, 1.138.818 izračunov, dopolnitev od 105 | [dopolnitev](rezultati/dopolni.txt) |
| zid.py 5 | 227 profilov, 249 vej, 116.659.083 zunanjih in 160.649 notranjih matrik, meja 270 | [zid](rezultati/zid.txt) |
| blizu.py | Osnovni prag 94, primer pri 98, 18 in 853 razredov | [blizu](rezultati/blizu.txt) |
| presek.py 4 | Izključene dodatne možnosti od 19 do 28 izbrisov, prag preseka 84 | [presek](rezultati/presek.txt) |
| burnside.py | Vseh 14 velikosti pri velikem preseku, ujemanje pri 102 in 103 | [burnside](rezultati/burnside.txt) |
| histogrami.py in tocke.py | Podpisi ločijo vseh 871 predstavnikov, točke neposredno preverjene | [histogrami](rezultati/histogrami.txt), [točke](rezultati/tocke.txt) |
| kontrole.py | 7 napačnih vhodov zavrnjenih, kontrola profila (112,103,54), 32 neposrednih seštevkov, 1.008 majhnih primerov, vseh 32.768 grafov na šestih ogliščih | [kontrole](rezultati/kontrole2.txt) |
| razsiritev.py | Ločen predhodni pregled do 14 izbrisov | [razširitev](rezultati/razsiritev.txt) |
| dalje.py 10 | Vseh 27.314.496 parov, od tega 98 s posebnim testom in en identičen par. Od 11 do 21 izbrisov in dve razdelitvi pri 22, brez odprtih vej | [dalje](rezultati/dalje.txt) |
| razmik.py | Točni ulomki in cene za velikosti 268 do 272 | [razmik](rezultati/razmik.txt) |
| sto_dve.py | 66 kritičnih profilov odpade po parih, 25 po 16.397.549 matrikah, meja 267 ob P102 | [sto dve](rezultati/sto_dve.txt) |
| prisila.py | 26.256.906 matrik in 30 momentnih pregledov, alternativa z 28 smermi | [prisila](rezultati/prisila.txt) |
| sto_tri.py | 44 vej, 33.099.555 matrik, meja 268 ob P103 | [sto tri](rezultati/p103.txt) |
| naboj.py 4 | 53 vej, 39.647.353 matrik, alternativa z 52 smermi | [štetje](rezultati/naboj.txt) |
| vzporedna.py | Dvakrat 2.039.719 matrik, 5 primerov, najmanj 201.610.140 oddaljenih 99-podkap pri 270 | [razcep](rezultati/vzporedna.txt) |

Za samostojen del pred ime skripte iz prvega stolpca postavimo python -I -S -B -X utf8. Pregledi, ki uporabljajo število procesov, brez številke začnejo z enim.

Pri desetih procesih je dalje.py med drugimi zagoni potreboval približno pol ure. Nekateri primeri ostanejo po zadnjem vmesnem izpisu dejavni več minut. Uspeh zaznamujeta končni izpis o 63 vsotah in izhod brez izjeme.

## Tretja faza

Zagon `python -I -S -B -X utf8 odboji.py 6` je [v celoti uspel](rezultati/odboji.txt). Predpostavlja predhodne leme. Ločeno sem izvedel tudi naslednje preglede.

| Korak | Rezultat | Izpis |
|---|---|---|
| sedemnajst.py 5 | 143 predstavnikov, 376.272.675 leg, 235 zrcalnih listov | [17-rez](rezultati/sedemnajst.txt) |
| vrnitev.py | 12 preostalih profilov pri d=38, vsi izključeni | [6D](rezultati/vrnitev.txt) |
| vrnitev7.py | 12 pragov za število dvojno zasedenih premic | [7D](rezultati/vrnitev7.txt) |
| ogledalo.py | Fazni test, 871 razredov | [središča](rezultati/ogledalo.txt) |
| kontrole_odboji.py | Premiki in neposredni odboji, dva pokvarjena vhoda, uporaba dopolnitve pri 105 | [kontrole](rezultati/kontrole3.txt) |
| primerjaj.py POT_DO_CARBONOVEGA_CERTIFIKATA | Vsi histogrami so enaki, tudi po poravnavi ničelnih stolpcev | [primerjava](rezultati/primerjaj.txt) |

Za skupno ovojnico imamo še možnost `--odboji`. Obe razširitvi sta neodvisni od vrstnega reda uporabnikovih argumentov. Vseh faz po spremembi ovojnice nisem v celoti zaganjal v enem procesu. Po uvedbi dodatnega filtra sem stare izračune prag43.py preveril tudi s privzeto vrednostjo 17.

## Četrta faza

Za [POVEZAVE](POVEZAVE.md) je samostojni ukaz brez odvisnosti `python -I -S -B -X utf8 pet.py`. V tem načinu bo preverjanje trajalo občutno dlje od izračuna z namigi. Začetno formulo v obeh načinih sestavi Python. Vseh 1.793.381 členov stisnjenega certifikata sem v Pythonu preveril z dvema različnima zaporedjema namigov.

* [Prva sled](rezultati/pet_smeri.txt) uporablja indekse iz prvotnega krajšanja dokaza. Teh začasnih indeksov ni treba shraniti. Tu je tudi izračun števila projektivnih razširitev pri 43.
* [Ponovitev](rezultati/pet_hitro.txt) s prevedenim namig.cpp in ukazom `python -I -S -B -X utf8 hitro_pet.py ./namig.exe` je iz stisnjenega certifikata znova pripravila drugačne indekse. Python je še enkrat izpeljal vsak člen do protislovja v vseh petih vejah. Ta zagon je bil pred dodatkom izpisa o številu razširitev. Priprava namigov je neobvezna, dokaz vseh posledic je v pet.py.
* [Kontrole](rezultati/kontrole_pet.txt) so iz `python -I -S -B -X utf8 kontrole_pet.py`. Neposredno enotsko propagacijo brez namigov sem v celoti preizkusil pri d od 0 do 2 ter na prvih 10.000 členih vsake od dveh preostalih vej. Celotnega počasnega načina brez namigov nisem pognal do konca. Kontrola preveri tudi vse peterice v primeru na 14 ogliščih in zavrnitev treh neveljavnih dokazov.

Projektivni izrek o 49-kapah in prehod do bližine sta matematična vhoda, navedena v FAZA.md in POVEZAVE.md. Certifikat preverja končno kombinatorično lemo. Ne vključuje ponovitve tujega projektivnega iskanja.

## Peta faza

Ob predhodnih lemah, za katere so zgoraj navedeni že izvedeni računi, uporabimo

    python -I -S -B -X utf8 nujni103.py 8
    python -I -S -B -X utf8 izbris17.py 6
    python -I -S -B -X utf8 kontrole_peta.py

- [Prag 102](rezultati/prag102.txt) je samostojni zagon prag102.py 4. V tej veji je edini geometrijski vhod a(5) ≤ 45. [Skupni zagon](rezultati/nujni103.txt) po uspešni preverbi vseh 245 vej ponovi tudi prag102.py z osmimi procesi. Koda znova sestavi vse mreže, tako pri 103 in več kot pri največ 102. Predhodnih geometrijskih pregledov iz prejšnjih faz v tem zagonu nisem ponavljal.
- [En izbris](rezultati/izbris17.txt) sem izvedel v dveh delih. Prvi je celotni inspect(6) iz izbris17.py s 143 predstavniki. V drugem sem prebral vseh 143 izpisanih vrstic prvega, jih primerjal s certifikatom s funkcijo summarize in pognal narrow na obeh cenah. Zgornji ukaz za ponovitev izvede vse zaporedoma in primerja rezultate neposredno v pomnilniku.
- [Dodatne kontrole](rezultati/kontrole_peta.txt) zavrnejo vseh 123 posamičnih izpustov cen pri pragu 102, tri pokvarjene lokalne cene in eno nedopustno ceno histogramov. Neposredno preverijo še vrednosti diagonalnih form in 9.585 možnosti prvega filtra izbrisa.

## Meje overitve

Geometrijske in klasifikacijske izreke, na katerih temeljijo računi, naštevajo MEJA.md, PARI.md, BLIZU.md in DOPOLNITEV.md. Vsak posamezni zagon predpostavlja svoje predhodne leme. Matematični prehodi med koraki so opisani v dokazih.

* Do 271 uporabljamo izreke o manjših razsežnostih. Potrebne tri lokalne implikacije H3 so preverjene v spomin.py.
* Pri 270 izrecno uporabimo še popolnost Thackerayjeve računske priloge za 41-kape. Pretvorba iz izvirne datoteke in vse lastnosti uporabljenih točk so preverjene. Izčrpnosti izvirnega avtorjevega iskanja ne dokazujemo znova.
* Starejši pogojni meji iz tabele izboljša [peta faza](NUJNI103.md) na 267 ob P103. P103 in P102 ostajata odprti.
* Kontrole povečajo možnost odkritja programske napake. Ne zamenjujejo popolnih pregledov in ne preverjajo veljavnosti objavljenih vhodnih izrekov.

## Odmev

    python -I -S -B -X utf8 odmev.py

[Izpis](rezultati/odmev.txt) in [dokaz](ODMEV.md) pokrivata 8 kap, 5 navideznih histogramov, preizkus prepoznavanja središča v modelu S in pogojne meje za matrike pri 19. Oddaljenost obeh popolnih kap uporablja središčno simetrijo 112-kap iz FAZA.md. Pri neenačbi (2) mora biti prag za notranje sekante posebej utemeljen.

## Merilo iz histograma pri 103

[Izrek, vhodni rezultati in dokaz](ZNAK103.md). Ukazi predpostavljajo delovno mapo astra in CPython 3.12. Pri izpisu rez103 se vrstni red tipov lahko spremeni.

    python -I -S -B -X utf8 par103.py 6
    python -I -S -B -X utf8 delta103.py
    python -I -S -B -X utf8 rez103.py 6
    python -I -S -B -X utf8 znak103.py
    python -I -S -B -X utf8 rob103.py

Vseh pet pregledov je uspelo. Za uporabo v iskalnem modelu glej score103 v rob103.py. Vsota 6m+n pri oddaljeni 103-kapi ne preseže 1. Vsaka bližnja doseže vsaj 6. Funkcija za podan histogram ne preverja obstoja ustrezne kape. Pri starejšem dokazu NUJNI103 in pri globalni meji ni sprememb.

## Prečne smeri in gostota pri 104

Po [ZNAK103](ZNAK103.md) zaženemo

    python -I -S -B -X utf8 stici.py 6
    python -I -S -B -X utf8 stici42.py 5
    python -I -S -B -X utf8 dve103.py
    python -I -S -B -X utf8 sam104.py
    python -I -S -B -X utf8 gosta104.py

[Dokaz in tabela po vejah](DVE.md). Pri oddaljeni 103-kapi ob a≥43 imajo vsi prečni sloji največ 41 točk in a=44 ni mogoč. Oddaljena 104-kapa ima maksimum do 42 ter najmanj 32 kritičnih smeri. Za ločeni dodatek ob lemi iz #263 zaženemo še

    python -I -S -B -X utf8 sosed16.py

Vseh šest pregledov je uspelo. Za 103 ob a=45 dodatni izračun zniža drugi sloj na največ 36 in izloči tudi 35.

## Kandidat za 269

Za preverbo novega dela po prejšnjih korakih glej [PREHOD.md](PREHOD.md). Ponovljena sta tudi oba glavna pregleda #264.

    python -I -S -B -X utf8 ../../X-20261219-kape-pogledi/close.py
    python -I -S -B -X utf8 ../../X-20261219-kape-pogledi/audit.py
    python -I -S -B -X utf8 prehod.py 5

Ob predhodnikih je izid 269 z 38 vejami. Potrebna je neodvisna recenzija.

## 20. december, izločitev 269

Po vhodih v [DVOJICA](DVOJICA.md) zaženemo

    python -I -S -B -X utf8 par102.py 3
    python -I -S -B -X utf8 par100.py 3
    python -I -S -B -X utf8 delta102.py
    python -I -S -B -X utf8 dvojica.py 5

Skupaj s predhodniki, vključno z dopolnitvijo od 104, dobimo 268. Izpisi so v mapi rezultati.

## Prisiljeni presek pri 103 v F₃⁶

Po [GOSTA103](GOSTA103.md) zaženemo

    python -I -S -B -X utf8 gosta103.py
    python -I -S -B -X utf8 gosta103.py --kratko

Obe različici izpišeta vsaj 20 širokih in 28 kritičnih smeri. Prva zahteva skupno vsaj 16, druga dovoljuje še skupno 15 pri paru 41. Oba izpisa sta v rezultati.

## Prehod do 266, kandidat v skupnem pregledu

Ob geometriji Senc iz #267 na a1bb4995 in vseh drugih vhodih iz [SPOJ102](SPOJ102.md) dobimo 266. Za nove korake zaženemo

    python -I -S -B -X utf8 par99.py 2
    python -I -S -B -X utf8 nujni102.py 5
    python -I -S -B -X utf8 vrh102.py 5
    python -I -S -B -X utf8 spoj102.py

Novi strukturni korak je 48 vej, nato 208 dodatnih vej in v zaključku 97.216 notranjih ter 8.003.903 zunanjih preizkusov. Samo pri prvem ukazu in v prvem sklepu drugega ne potrebujemo geometrije iz #267. Skupni P103 s starejšim [NUJNI103](NUJNI103.md) da tudi 267, ponovitev je v [izpisu](rezultati/ponovitev267.txt).

## Prehod do 265, kandidat v skupnem pregledu

Po [ODBOJ](ODBOJ.md) in [DVOJNISPOJ](DVOJNISPOJ.md), s tam navedenimi vhodi

    python -I -S -B -X utf8 odboj.py
    python -I -S -B -X utf8 prva266.py 4
    python -I -S -B -X utf8 vrh266.py 3
    python -I -S -B -X utf8 dvojnispoj.py

Nova geometrijska merila in 10.968 histogramov šestih izbrisov. Preverjeno 55 vej z največjo vrednostjo −133.475, 208 z največjo vrednostjo −168.674 in končni preizkus na 454.538 notranjih in 17.762.502 zunanjih mrežah. Preverbe uporabljajo izide iz #267 na a1de6b98 kot ločene vhode. Skupni rezultat je 265.

## Nujni pogoj pri velikosti 265

    python -I -S -B -X utf8 prag101.py 3
    python -I -S -B -X utf8 nujni101.py 4

[PRAG101](PRAG101.md) ob #267 izloči prva kritična profila (101,101,63) in (101,100,64) s 55.420 notranjimi mrežami in 19.948.147 dvigi. [NUJNI101](NUJNI101.md) doda 59.212.303 dvige in potrebuje samo veje za bližnje iz prvega ukaza. Brez oddaljene 101 v kateri koli hiperravnini 265 točk ne more obstajati. Sklep 264 je pogojen s P101.

## Prva kritična smer pri 265 ima oddaljeno 102

    python -I -S -B -X utf8 prag101.py 3
    python -I -S -B -X utf8 ista.py 4

Po [ISTA](ISTA.md) je prva kritična smer pri 265 ena od štirih s prvim slojem 102. Rezultat uporablja geometrijo iz #267 na 19bad208. V 60 vejah je po filtru 81.594.207 dvigov, najvišja cena −89.819. Za sklep 264 bi zadoščalo P102.

## Vrh in število kritičnih smeri pri 265

    python -I -S -B -X utf8 mnozica.py 3
    python -I -S -B -X utf8 vrh265.py 4

[MNOZICA](MNOZICA.md) pri vhodih #267 s cc0c0fb8 dobi najmanj 38 smeri, pri šibkejši omejitvi 37. [VRH265](VRH265.md) uporabi samo oddaljenost v teh smereh ter s≤40 in preveri 174 vej, preostalih mrež 113.278.262, maksimum −148.806. Največji rez ima 102 ali 103 točke. [Ponovitev računov #267](PONOVITEV.md) navaja ukaze in dve verziji izvora.

## Kvadratna forma pri 265

    python -I -S -B -X utf8 forma102.py 4

[FORMA102](FORMA102.md) ob dodatnem OD98 §5, z 58 vejami in 42.169.405 ocenami, daje prvo smer T ali U. Najvišja cena je −173.926. Če T ni, je v vsaki U poleg X oddaljena tudi Y. Skupaj je vsaj 75 smeri T,U,V in ob prisotni T vsaj 90.

## Majhni sloji

    python -I -S -B -X utf8 majhni.py

[MAJHNI](MAJHNI.md) izloči U brez T, 1.498.660 mrež z največjo vrednostjo −4.680.741. [Sence na a0ab52e2](https://github.com/Freeky7819/vmes-lab/blob/a0ab52e2a753cbcef2c53e59bf094e0f657c49aa/ros/testi/X-20261220-kape-zunaj/BREZT.md) izločijo T z največjo ceno −590.624.510. Ob vseh predhodnih vhodih je to skupni kandidat za a(7)≤264.

## Skupni kandidat za 264

    python -I -S -B -X utf8 skupaj264.py 3
    python -I -S -B -X utf8 meja264.py

[Pot do izpisa 264](MEJA264.md) in [osem lokalnih pregledov](rezultati/skupaj264.txt). Drugi ukaz ponovi samo zaključek. Vhodov pri Sencah v #267 in zunanjih klasifikacij s tem ne preverimo. Nova izvedba T s 6.535.056 ocenami in največjo −590.624.510, enaka v vseh 14 vejah kot pri BREZT.

## Prva kritična smer pri 264

    python -I -S -B -X utf8 prva264.py 3
    python -I -S -B -X utf8 sidro.py 3

[SIDRO](SIDRO.md) ima v prvem delu 59 izločitev in najvišjo ceno −352.385. V drugem 23 vej in največ −16.866. Za prvo kritično nad 102 morajo biti velikosti 104,98,62, skupna vsota neničelna in drugi sloj nevsebovan. Geometrijski vhodi so isti kot v [MEJA264](MEJA264.md).

## Osem kritičnih profilov pri 264

    python -I -S -B -X utf8 koren.py 2

Po PRVA264 in SIDRO izloči [KOREN](KOREN.md) tudi zadnji prvi profil nad 102, v osmih vejah s 4.194.500 mrežami in 5.617.946 dvigi, maksimum −1.902.162. Izid je strukturni, brez spremembe številčne meje.

* Opravek [SIDRO](SIDRO.md) nadomesti prejšnji overitelj za N=264. Pri istih 23 cenah sta se povečala dva posamična maksimuma. Skupni maksimum −16.866, geometrijski sklep in števci ostajajo enaki.

* [TRI264](TRI264.md) pri N=264 in vhodih SIDRO, KOREN in PRAG101. V vseh kritičnih smereh so 102 oddaljene, pri U=(102,101,61) in E=(101,101,62) tudi vse 101. Štirje preverjeni maksimumi −3.638.822, −1.687.190, −5.354.457, −782.417.

* [NASLEDNJI](NASLEDNJI.md) izloči kot prvi kritični smeri pri 264 tako F=(101,100,63) kot G=(101,99,64). Za F je dodatni vhod OZKI101 iz PR #267 pri a5e0cbdf. Za G zadoščajo izrecno navedeni vhodi TRI264 in OD98. Končnih šest cen za ti dve smeri ima skupni maksimum −10.366.

* [KRATEK103](KRATEK103.md) s 92 profili in 128.856 mrežami iz dveh vhodov pri 101 izpelje P103 brez klasifikacije stikov pri 102 ali 103. Geometrijo pri 101 še vedno predpostavlja.

* [STIK40](STIK40.md) zahteva pri 102 ob obeh lokalnih hipotezah vsaj 28 smeri iz para (40,40,22) in (40,39,23) ter stik dveh 40-rezov v vsaj 16 točkah. Ločeni koraki so obdelali 97.816 mrež.

### Popravek sam104 pri 44

Po STO_ENA §1 iz #267 in vhodih v [DVE](DVE.md) ponovimo `python -I -S -B -X utf8 sam104.py`. [Popravljeni izpis](rezultati/sam104.txt) vsebuje 262.801 preizkusov. Od desetih zamenjanih cen je največja vrednost −9.586.668. Pri 104 ostaja največji rez oddaljene kape do 42. Pri 103 je rez 44 izključen ob popravljenih vhodih.

### Krajši dokaz 264

Po [KRAJSA264](KRAJSA264.md) zaženemo `python -I -S -B -X utf8 krajsa264.py 1`. [Popolni lokalni izpis](rezultati/krajsa264.txt) ima pri 240 vejah največjo vrednost −89.819 in skupno 235.419.928 dvigov po filtru. U,V sta [preverjeni tudi posebej](rezultati/skupniUV.txt), T ima enakih 14 maksimumov kot prej. Izhodna koda 0, ob navedenih vhodih meja 264.

[PETQQ](PETQQ.md) pri 102 brez P in ob vhodih STIK40 prisili eno od petih mrež QQ. [Izpis](rezultati/petqq.txt) pokrije 40.526 mrež. To je lokalna alternativa brez geometrijske odločitve o teh petih primerih.

[SKUPAJ102](SKUPAJ102.md) pri 102 daje alternativo 41 PP, 29 PQ, 16 QQ. [Preverba](rezultati/skupaj102.txt) je obiskala 80.334 mrež, zunaj izbranih stikov ima 80.065 mrež maksimum −3.084.869. Potrdilo je neodvisno od že izvedenih geometrijskih izključitev.

[Krajši pregled](SKUPAJ102.md) pri 102. Ceno in nujnost seznama je isti celoštevilski overitelj ponovil za [64](rezultati/manj102.txt), [82](rezultati/rezerva102.txt) in [86](rezultati/skupaj102.txt) stikov.

[POLNI40](POLNI40.md) v 102-kapi s predpisanimi velikimi rezi izključi dve dopolnitvi do 45. [Izpis](rezultati/polni40.txt) za obe veji ima maksimum −9.927.197 oziroma −2.944.248.

[G263](G263.md) ob prvi smeri (101,99,63) izključi oddaljeni prvi sloj za obe vrsti drugega. [Izpis](rezultati/g263.txt) daje 6.933.872 mrež z največjo ceno −1.420.864.

[Alternativa 76](BREZ17.md) ob S≠0. Dve PP pri 17 lahko izpustimo, najvišja cena v [izpisu](rezultati/brez17.txt) je −989.484.

[CE102](CE102.md) poveže preglede iz obeh PR. P102 zadostuje ob drugih vhodih. Lokalni del ne potrjuje geometrije.

[Zaporedni zagon CE102](rezultati/ce102.txt) je uspel do izpisa 263 pod navedenimi pogoji. Izračun v koraku zadnjiFG ima 15.713.452 mrež in maksimum −10.366.

[MASA64](MASA64.md) in [izpis](rezultati/masa64.txt) potrdita popolno pokritje predstavnikov. [Primerjava arhivov za 64 in 76](rezultati/arhivi64.txt) s programom most64 iz #267 na 2cb0978b2 je uspela pri obeh.

[Celotna veriga](VERIGA.md) po obeh različicah. Skupni pregled od modelov do zadnjega izpisa, vključno s krajšo potjo do 264 in kandidaturo za 263.

[ISTI_OBJEKT](ISTI_OBJEKT.md) in [izpis](rezultati/sop13.txt). Trinajst izvedljivih šopov brez skupne celoštevilske projekcije. Priče so tri postavitve iste kape.

[Skupna sredina](ISTI_OBJEKT.md) in [celoštevilski izpis](rezultati/sredina101.txt). Vseh 357.760 trojic natančnih frekvenc je dosegljivih, skupna četverica ni.

[SKUPNA101](SKUPNA101.md) in [izpis](rezultati/skupna101.txt). Vse 3D projekcije z istima A in y zagotavljajo eno skupno 101, 102 ali 103. V enem 3D prostoru sama celoštevilskost ob pravih šopih ne zadostuje.

[Nosilca 41 in 45](ISTI_OBJEKT.md) zmanjšata število potrebnih frekvenc za isto sredino s štiri na dve pri danih A,y. [Ponovitev](rezultati/sredina101.txt).

[Prva G pri 263](PRVIG263.md) je izključena ob navedenih vhodih. [Celoten izpis](rezultati/prviG263.txt) združi G263 in šest novih cen brez P102.

[Bližnje veje E in F](BLIZUEF263.md) in njihov [izpis](rezultati/blizuEF263.txt).

[F in G ob prvi E](OBE263.md) in [izpis za 14 vej](rezultati/obE263.txt).

[Označena izjema](IZJEMA263.md), [izpis](rezultati/izjema263.txt).

[Kritični](VRH263.md) z [izpisom](rezultati/vrh263.txt) ob R98 in [nekritični](NEKRIT263.md) z [izpisom](rezultati/nekrit263.txt) brez R98.

[Presek 98](PRESEK98.md) zapre R98, posebej [prvi pregled 28 izbrisov](rezultati/presek98_prvi.txt).

[Kritična cena](rezultati/center262.txt), [dve bližnji](rezultati/bb262.txt), skupaj v [BB262](BB262.md).

- [VRH262](VRH262.md) in [MESANICA262](MESANICA262.md) pri 262. Na seznamu iz BB262 je a≤107 v vsaki prisotni smeri s seznama, z dvema racionalnima pričama omejitve skupne cene.

- [H262](H262.md) pri 262. V prvi H sta ob BB262 oba velika reza oddaljena. Za mešana primera zadošča P103.

- [VRH107](VRH107.md) pri 262. Na spremenjenem seznamu je v vsaki prisotni smeri a≤106. Pomožna veja potrebuje en skupni histogram prve 103.

- [DVE102](DVE102.md) pri katerikoli smeri in vsaj 262 točkah je drugi največji nivo velik največ 101.

- [BLIZU101](BLIZU101.md) za vsaj 262 izloča možnost dveh bližnjih nivojev s po vsaj 101 točko. Skupni [izpis](rezultati/veriga262.txt) za 263 točk je uspešen.

- [VERIGA262](VERIGA262.md) za celotno sestavo do pogojne meje 262.

- [VRH106](VRH106.md) in [MESANI101](MESANI101.md) pri 262. Še 23 kandidatov na spremenjenem seznamu pred upoštevanjem spodnjega roba Senc.

- [VRH105](VRH105.md) in [VRH104](VRH104.md). Pri 262 ima vsak prisotni profil s spremenjenega seznama a≤103 in pri 103 še b≤99. Ostane 14.

- [STIRI103](STIRI103.md) in [OBA103](OBA103.md) pri 262 pustita deset kandidatov. [ROB104](ROB104.md) z [NEKRIT262](NEKRIT262.md) povsod zahteva b≤94 pri a≥105 in b≤95 pri a=104.

## Po zamrznitvi 262

[Osem preostalih profilov](PREOSTANE262.md) in 156 prepovedi za vsak pojav. [Oddaljenost pri (101,100,61)](POGOJ100.md) velja tudi za prečni pogled. Izidi uporabljajo predhodne vhode, splošna zgornja meja se s tem še ne zniža.

## 20. 12., nelinearni pogled pri 261

[PRVI101](PRVI101.md) doda oddaljenost pri prvi G oziroma L. [SEST99](SEST99.md) ob dodatnem vhodu Senc tudi pri poljubni G. [PAS85](PAS85.md) pusti 196 prepovedi za vsak pojav. Nobeden teh sklepov sam še ne zniža meje na 261.

[HG262](HG262.md) ob PRVI_L in ROB262 Senc omeji prvi profil na E, F ali G. Pri vsakem H brez E in F sta oba velika sloja oddaljena.

[FG262](FG262.md) ob odsotnosti E zahteva dva oddaljena reza pri F in G. Po PRVI_G Senc je v tem primeru prisotna vsaj ena F.

[HIST100](HIST100.md) zahteva F-DD pri vsakem pojavu F. Pri H izloči B v obeh vrsticah, brez E velja H-DD.

[BLIZU98](BLIZU98.md) s 29.261.897 pregledi mrež dokazuje pri L brez E oddaljenost 101 in za preostalo možnost tri velike preseke v oddaljeni 98.

[STIRI99](STIRI99.md) zahteva v vsakem G oddaljeno 99. Ob SEST99 z DVA_PARA tudi oddaljeno 101.

Brez E sta pri 103 in 102 drugi velikosti največ 93 in 96. Pri (102,96,64) je 102 vsebovana. Dokaza [PAS103](PAS103.md) in [PARI102](PARI102.md).

[OSEM96](OSEM96.md) klasificira 96-kape s tremi ali več smermi z dvema nivojema 42+. [ROB96](ROB96.md) brez E zniža b pri a=102 na največ 95.

[STIKH](STIKH.md) pri vsakem H izloči M,M. Pri M,D je v oddaljeni 100 najmanj 18 nivojev 41+ in najmanj devet parov 41/41 s stikom 16+.

[PETRR](PETRR.md) v oddaljeni 101-kapi zahteva vsaj osem smeri tipov (40,40,21), (40,39,22) in (40,38,23) skupaj. Če prvih dveh ni, zadošča ločeno preveriti pet mrež zadnjega tipa.

[REZ40](REZ40.md) zoži potrebni seznam za poljubno 40-kapo z 18 na 16 profilov. Potrebna je smer z a≥17, b≥15 in c≤7.

[OZKI100](OZKI100.md) ob uporabljenih geometrijskih vhodih izloči nevzporedni 41/41 v oddaljeni 100-kapi. Pri H=(100,100,62) sta zdaj oba 100-reza oddaljena tudi ob E.

[RR101](RR101.md) ob vhodih PETRR prisili smer (40,40,21) ali (40,39,22) v vsaki oddaljeni 101-kapi.

[MODELI40](MODELI40.md) vsebuje 6.326 razredov, 4.467 histogramov ter pregled razširljivosti 40-kap v F₃⁵. Pokritje zahteva ponovitev vseh blokov, za katero je na voljo tudi čisti Python.

[SENCI40](SENCI40.md) vsebuje izrek o najmanjši menjavi, dva para kap z različno razširljivostjo in en histogram z vsaj 68 afinimi razredi. Vse to je neodvisno od popolnosti MODELI40.

[PORAVNAVE40](PORAVNAVE40.md) in [ŠTIRJE16](STIRJE16.md). Med vsemi 748 razredi 16-kap jih v 40-kapah nastopi 744, pri 39 vseh 748. Za izjemne štiri je 39 največja velikost kape s tem točnim presekom.

[OSI40](OSI40.md) pokrije pare 40-kap nad skupno predlogo z neodvisnima strigoma in isto afino preslikavo. [PRVII](PRVII.md) izloča prvi I-DD pri 262 s tremi razredi OZKI100 in OD98. Skupni pregled 3.440.164 mrež je celoštevilski.

[OD40](OD40.md) iz 40-kap znova izpelje pokritje za 41, 42, 43, 44 in 45 z 10.381 preverjenimi afinimi preslikavami. Od 41 točk naprej je maksimalna nadkapa enolična. Pri 40 jo lahko izberemo na dva načina v natanko 43 razredih.

[STIKPQR](STIKPQR.md) ob tam navedenih vhodih izključi vse oddaljene 101-kape. Izbor 361 Senc, vseh 15.666 blokov in 108.189.365.241 vozlišč v C++. Preverjanje sestave pokritja v Pythonu. Ločena izvedba zadnjega spusta v štirih poskusnih blokih.

Ob STIKPQR je pri 101 v F₃⁶ skupaj 6.508.617.711 afinih razredov, od tega jih 109 dopušča štiri maksimalne razširitve. [NAD101](NAD101.md) šteje vse velikosti od 101 do 112 in določa komponente grafa popolnih 103-kap.

[MOD9_261](MOD9_261.md) s podporo polinomov stopenj do štiri določi pri 261 obvezni seznam 136 profilov in število potrebnih nastopov pri štirih pragovih. Velja že ob a(6)≤112.

* [PRVIK261](PRVIK261.md) — (99,99,63) ne more biti prvi pri 261 ob DVA_PARA in navedenih vhodih. Brez DVA_PARA nujen v eni oddaljeni 99-kapi presek dveh 41-hiperravnin velikosti vsaj 17.

* [VRH261](VRH261.md) — v katerikoli smeri pri 261 mora veljati b≤102, pri a≥104 velja b≤100, pri a≥108 b≤98 in pri a≥109 celo b≤94.

* [RANG261](RANG261.md) — pri velikosti 261 in a=108 velja b≤96 v vsaki smeri. V C ostane 39 možnosti za prvo smer, ob SKUPAJ_KJ z njegovimi vhodi največ 37.

* [VERIGA261 §5](VERIGA261.md) — ponovljeni tudi zaključek iz svežega izvoza, celoten OD98 in trije uporabljeni načini OZKI100.

- [PRAG105](PRAG105.md) · Ob (105,96,60) je nek profil iz C vsaj (102,100,59). Ob geometrijskih vhodih VRH261, brez DVA_PARA.

- [PRAG101I](PRAG101I.md) · Ob prvem I odpade še (101,97,63). Ob H je pri njem 101 vsebovana, če se pojavi.

- [DVOJNI261](DVOJNI261.md) · Vsi drugi nivoji do 100. [KVADRAT261](KVADRAT261.md) · Pri S=0 je q neničelna in ima podporo na vsaj 486 smereh, z dodatkom DVA_PARA.

- [VRH2_261](VRH2_261.md) · 117 splošnih prepovedi, ostane 23 v C, brez DVA_PARA.

- [VRH3_261](VRH3_261.md), [OBE261](OBE261.md), [ENERGIJA261](ENERGIJA261.md) · 121 splošnih prepovedi, ostane 19 v C in z dodatki Senc 16 možnih prvih. [Ponovitvi Senc](PONOVITEV_S261.md).

- [DEVET261](DEVET261.md) · Najmanj 3 singularni pari v 9-kapi, ostro in brez geometrijskih vhodov. [OBE98_261](OBE98_261.md) in [VRH4_261](VRH4_261.md) · 125 splošnih prepovedi, ostane 15 v C.

- [VRH5_261](VRH5_261.md), [VRH6_261](VRH6_261.md) · 132 prepovedi v C, 4 zunaj C. S SKUPAJ_KJ in PRVI_I Senc nujno prvi H=(100,100,61).

- [RAZPRSENOST261](RAZPRSENOST261.md), [POGOSTOST261](POGOSTOST261.md), [ZADNJIH261](ZADNJIH261.md) z [OBROBJE261](OBROBJE261.md) in [OBROBJE2_261](OBROBJE2_261.md) · Skupaj s Sencami kandidat a(7) ≤ 260 ob navedenih geometrijskih vhodih. Sedem intervalov, vsi strogi.
