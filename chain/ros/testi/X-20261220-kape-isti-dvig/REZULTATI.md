# Od enega odgovora do omejitve vseh pogledov

**Predregistrirani preizkus je uspel.** Načrt je za 263 točk zahteval popolno izločitev vsaj prvega I. Izločena sta oba, I in H. Pogojni izrek in vsi vhodi so v [PRAG](PRAG.md). Kontrola naštevanja pri prejšnjem H s 264 točkami je dala 3.334.900 mrež, od tega 3.314.316 DD, 2.913.441 BD in 2.616.662 BB, kot v #267. Razredi se lahko prekrivajo.

## 263 točk in sklep za mejo 262

Ločena [izključitev F](PRVA_F.md) je postala odveč, ko sva z Astro ugotovila, da pri [skupni ceni](PRVA_E.md) števec E sme biti tudi nič. Pri 37 predhodnih nekritičnih izključitvah zadošča ločitev na največ 69 in vsaj 70 smeri E. Po 7.186.786 dovoljenih mrežah dobimo zgornji meji −34.295.894 in −26.211.658. Vsota iste cene na dejanski kapi bi bila nenegativna. Obe veji sta torej nemogoči.

Zakaj je pomemben skupen odgovor? [Priča s 37 mrežami](mesanica.py) prestane lokalne nenegativnosti in celo navedeni preizkus s pozitivno semidefinitno matriko. Gledano iz E bi bilo smeri E približno 97,724, gledano iz F pa 48,182. Racionalna odgovora se razlikujeta. Tako mešanico lahko zavržemo še preden zahtevamo celo število. V [PRVA_E §7](PRVA_E.md) so omejitve priče in natančni pogoji. Različica [prosta_g.py](prosta_g.py) pri G dopušča poljuben drugi sloj.

Dodatno sem ponovil robni del [PRESEK98](https://github.com/Freeky7819/vmes-lab/blob/1fcfb3c56332ce46dc11c5551ff67f638ec1c802/ros/testi/X-20261219-kape-kompas/astra/PRESEK98.md). [rob98.py](rob98.py) pri 28 izbrisih in potrebnih 14 dodatkih uporabi istih 18 začetnih baz in isti korak iz Astrinega `presek.py`. Razveja najprej po pozitivnih utežeh, nato po ničelnih. Po doseženem pragu za vsako zaključeno vejo še prešteje posamično združljive preostale dodatke. Če jih je premalo, ni skupne dopolnitve. V [izpisu](rezultati/rob98.txt) je 3.972.013 obiskov dveh rekurzij in 234 končnih pregledov, skupaj 3.972.247. Do konca pride 6 primerov s šestimi, 78 s sedmimi in 150 z osmimi dodatki. V zadnji skupini je skupaj 240 možnih posameznih nadaljevanj. Program preverja primanjkljaj za vsako vejo posebej. Gre za kontrolo istega vhodnega postopka.

[Zamrznjeni skupni recept](https://github.com/Freeky7819/vmes-lab/blob/d1fd419aa9200cc7559c8bf202513f2fe5b4cc8a/ros/testi/X-20261219-kape-kompas/astra/VERIGA262.md) loči sklepno celoštevilsko preverbo od predhodne geometrije in zunanjih klasifikacij. A=1fcfb3c56332ce46dc11c5551ff67f638ec1c802, S=5a04310bf8a88be7e90f310208afb6f7504d41bf. Na teh posnetkih se [os43](rezultati/uvozi_os43.txt) ujema v vseh 69 vrsticah. Pomožni izvoz preveri 780 datotek. Meja 262 ostane kandidat ob navedenih vhodih.

## 262 točk in odprto vprašanje o meji 261

Prilagojeni seznam ima 132 profilov. Profil (108,96,58) je dovoljen. Naslednje trditve obravnavajo leksikografsko največji **prisotni** profil s tega seznama.

1. [K,J,I](ROB262.md) odpadejo kot prvi ob BB262, [DVA_PARA](DVA_PARA.md) in tam navedenih odvisnostih. Pri zadnji I-DD je najvišja cena −17.378.405 na 3.440.164 mrežah.
2. Pri prvem H=(100,100,62) imata po BB262 in H262 oba velika sloja vsake H status D. [RANG_H](RANG_H.md) poveže 13 form. [NIC_H](NIC_H.md) izloči ničelno vsoto težišč v vsaki H.
3. [SOP_H](SOP_H.md) pokaže, da morajo v vsaj eni H tri forme postati odvisne na skupni hiperravnini. [GLOBALNI_H](GLOBALNI_H.md) določi štiri preostale tipe skupne forme, izloči pripadnost težišča in zoži število H na 51 do 86. Šopov s tremi H je največ 23, pri obeh krajiščih nič.
4. Iz odprtega linearnega preizkusa ne sledi obstoj kape. Smiselna naslednja delitev je po projekciji vseh H po radikalu skupne forme. Pri rangu 3 se mora vsaj devet smeri H preslikati v eno smer v kvocientu. Pri rangu 6 isti argument ne prisili niti dveh.

[Ukazi](README.md) · [omejitve in potek](EVIDENCA_DATOTEK.md)
