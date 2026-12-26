# Izsledki in meje preverbe

## Primerjava na istem naboru mrež

[Načrt](https://github.com/Freeky7819/vmes-lab/blob/5c512eb836d53a7415e9f35c6ad055ecfe90e33b/ros/testi/X-20261220-kape-skupna-forma/PREDREG.md) je za hipotetično 262-kapo zahteval, da pri prvem H=(100,100,62) izločimo vsaj enega od štirih preostalih tipov centrirane forme. **Napoved je uspela.** Izločeni so vsi štirje. [PRVI_H](PRVI_H.md) ne potrebuje niti predpostavke o tipu forme. Od 3.730.406 mrež je imelo pred tremi dodatnimi splošnimi prepovedmi še 22 mrež nenegativno ceno. Vsaka je vsebovala eno od treh prepovedanih smeri.

Kateri del podatka je bil koristen, smo merili ločeno. Po [PRICI](PRICI.md) ima sistem brez produktov na ničlah forme rešitev na 25 mrežah. Sistem brez skupnih presekov malih slojev jo ima na 30. Ko zahtevamo oboje, je že pet od 39 produktov dovolj za protislovje. To je konkretna razlika v moči opisanih pogojev. Priči sta racionalni mešanici. Nobena ne pomeni konstrukcije kape. Smeri ostajajo linearne, dodatni podatek je zveza med meritvami.

## Dve krajši poti v končni verigi

1. **Šest razsežnosti.** V oddaljeni 101-kapi se pojavijo stiki med velikimi nivoji smeri (40,40,21), (40,39,22) in (40,38,23). Od [števil nivojev](STO_ENA_NIVOJI.md) in [nujnega preseka](NUJNI_STIK.md) smo prišli do [izbora 518](IZBOR518.md). Naslednji izbori so upoštevali tudi strošek skupin v geometrijskem programu. Ko vsakemu prerezu 40-kape priredimo še odčitek **istega** vektorja, smo prišli do [361 šestork v 76 skupinah](ISTI_VEKTOR.md). Za vsako tabelo preizkusimo 6.326 modelov krat 243 vektorjev. Ujemata se neposredna in združena izvedba. [317](IZBOR317.md) je dodatna možnost za ponovitev z manjšim naborom. Skupni dokaz uporablja 361.

   Pri teh 361 je Astra v [STIKPQR](https://github.com/Freeky7819/vmes-lab/blob/2a5632e065afc2334772e86948436cca821d9373/ros/testi/X-20261219-kape-kompas/astra/STIKPQR.md) pregledala vseh 15.666 blokov in 4.032.884.699 parov leg. Pri 108.189.365.241 vozliščih je ostalo nič odprtih. S tem je izključena oddaljena 101-kapa ob navedenem pokritju in pravilnosti iskanja.

2. **Sedem razsežnosti.** [Kratek H](KRATEK_H.md) je vodil do [enega pregleda za K, J, I in H](KRATEK_ROB.md). Isto kvadratno zvezo zapišemo kot kvadrat norme vsote centriranih indikatorjev malih slojev. Pregled 11.675.643 mrež izključi deset vej. Za preostale štiri prve profile bi bila po Astrinih korakih potrebna oddaljena 101-kapa. Sestava je v [VERIGA261](https://github.com/Freeky7819/vmes-lab/blob/2a5632e065afc2334772e86948436cca821d9373/ros/testi/X-20261219-kape-kompas/astra/VERIGA261.md).

## Kaj smo preizkusili po drugi poti

* [DRUGI_ROB](DRUGI_ROB.md) ponovno zgradi model 112-kape ter neposredno preveri popolnost na 1.092 nivojih. C++ preveri vseh 2.979.934.083 urejenih mrež brez redukcij po simetrijah. Pri vseh desetih vejah se maksimum ujema s Pythonovim.
* [PREGLED_OSI](PREGLED_OSI.md) primerja vse koordinate razširjenih osi in vseh 1.407.672 vnosov tabele mej. Geometrijsko iskanje brez prenosa zadnje priče sem ponovil za 297 izbranih blokov. V štirih blokih sem v Pythonu preveril dopolnitve brez zgodnjega rezanja po priči. Popolni pregled vseh blokov pripada Astrinemu delu.
* Na pripetih A in S sem po delih primerjal rezultate vseh 23 programov iz `veriga261.py`. Pri `presek98.py 3` se je ujemalo vseh 35 vrstic, pri ostalih 22 je vsako primerjavo izvedel `veriga261.run`. `bridge` potrdi isti množici 132 in 156 ter istih 361 v 76 skupinah. [Izpis 571 vrstic](https://github.com/Freeky7819/vmes-lab/blob/132a22c2e970a4137cc0196a49f36f60d724644a/ros/testi/X-20261219-kape-kompas/astra/rezultati/veriga261.txt) je Astrin skupni zagon. To je avtorska kontrola ob geometrijskih vhodih.

## Druge poti ter neuspešni poskusi

Raziskovalne stopnice [PRVI_L](PRVI_L.md), [PRVI_G](PRVI_G.md), [SAM_F](SAM_F.md), [NOTRANJI_F](NOTRANJI_F.md), [DEVET](DEVET.md) in [DEVET_E](DEVET_E.md) so pred neposredno rešitvijo pri 101 zožile izbiro ali postavile dodatne zahteve. [PG130](PG130.md) obravnava centralno simetričen primer. Za končno verigo jih ni treba poganjati. Starejše opombe o odprtosti cilja v posameznih dokumentih opisujejo stanje ob nastanku.

Izbira meritev po samem številu šestork ni dobro napovedala cene pregleda. Izbor 545 ima več oznak kot 518, a manj skupin. Tudi pri pristopu s kvadratno formo ločene omejitve za posamezne tipe niso dale končnega dokaza. Iz neuspeha iskanja uteži brez racionalne priče ne sklepam o izvedljivosti sprostitve.

## Naslednja stopnica uporablja 261 točk

Po [MOD9_261](https://github.com/Freeky7819/vmes-lab/blob/2a5632e065afc2334772e86948436cca821d9373/ros/testi/X-20261219-kape-kompas/astra/MOD9_261.md) mora nastopiti smer s seznama C s 136 profili. [TRINAJST](TRINAJST.md) je dalo nujen geometrijski pogoj za prvi K pri vsoti nič. [SKUPAJ_KJ](SKUPAJ_KJ.md) izloči prva K in J pri poljubni vsoti. Pri tem pomaga mešani skalarni produkt na istih 261 točkah, tudi kadar sta mala sloja drugačna. Po [RANG261](https://github.com/Freeky7819/vmes-lab/blob/2a5632e065afc2334772e86948436cca821d9373/ros/testi/X-20261219-kape-kompas/astra/RANG261.md) in teh dveh izločitvah ostane v tem posnetku največ 37 možnih prvih profilov.

Pri prvem I=(100,99,62) smo najprej izpeljali [nujne frekvence](PRVI_I261.md). Če bi bil kateri X bližnji, bi zahteval vsaj 91 smeri I. [Isto središče](SREDISCE_I.md) to vejo povsem izloči. V vseh nastopih I sta oba velika sloja oddaljena. [Razcep po vsoti 99-sloja](FREKVENCE_I.md) zahteva vsaj 23 smeri, pri vsaj eni neničelni vsoti vsaj 33. Izračun [STIK99](STIK99.md) za dve smeri (41,40,18) je delen. Te poti ne potrebujemo za izključitev bližnjega X. Zgolj iz opisanih poskusov izločitev prvega I še ne sledi. **Meja 260 ostaja odprta.**
