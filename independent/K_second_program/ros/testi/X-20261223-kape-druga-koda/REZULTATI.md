# Izid in ocena za strežnik

**K ostaja NEODLOČENO.** Protiprimera v pilotu ni bilo. Polnega
računa nisem zagnal in strežnika nisem najel. Slepi preizkus čaka
na naročnikovo datoteko. Tehnične kontrole spodaj se nanašajo na
drugo kodo. H1 in H2 ostajata premisi.

## Pokritje

Izhodišče je `7f21b12d1c7bd4ea362091c336460c6a40971e82`. Dokaz je
bil pred iskanjem shranjen v commitu
`f332c585648c08580223922c45089b23196fded4`. Računska koda za spodnje
meritve je v `6968bcada`. [Evidenca](EVIDENCA_DATOTEK.md) navaja
vse odprte vhodne datoteke.

| Kontrola oziroma enota | Rezultat |
|---|---:|
| Veljavne 40-kape in tabele | 6.326 in 361 |
| Pojavitve zahtevanih profilov po obeh postopkih | 687.545 |
| Afini razredi X | 909 |
| Vsota redov avtomorfizmov, dvakrat preverjena po razredih | 6.253 |
| Predstavniki osi | 578.435 |
| Slike po razvitju vseh profilov | 4.741.672 |
| Skupine razredov in urejenih profilov | 23.538 |
| Pari osi s skupno pripravo domen | 5.656.565.751 |
| Primeri po posameznih tabelah | 15.375.182.057 |
| Surove identifikacije iz pojavitev | 20.826.574.395 |
| Vsota uteži po razvitju orbit | 20.826.574.395 |
| Načrtovani bloki | 108.905 |

[Izpis priprave in podpisi](rezultati/priprava.txt) vsebuje tudi
razčlenitev po velikosti preseka. Prvi dve masi sta preverjeni pred
iskanjem. Tretjo, iz vsakega dejansko obiskanega para, mora za celotni
račun potrditi strežniški pregled. Trenutni status nove strežniške
serije je 0 od 108.905 blokov, odprtih je 15.375.182.057 primerov.
Piloti ne dajejo dobropisa pri tem številu.

## Kontrole

- **Pozitivna kontrola.** Za tabele 13, 14, 21 in 83 (indeksi od nič)
  je iskanje brez oddaljenosti na celih domenah našlo 101-podkape H.
  Šele po najdbi preverimo vsebovanost. Projekcija ima funkciji s
  kodama 49 in 53 ter odmika 2, 2. Kontrolne križe smo našli tudi v
  katalogu in po poti za strežnik izločili pri d = 83. Celotne točke
  so v [izpisu](rezultati/pozitivne.txt). [Ločeni pregled](rezultati/ponovitev.txt)
  izračuna projekcijo iz šesteric in preveri še pare in velikosti celic.
- **Razdalja.** [Ločen izpis](rezultati/preslikave.txt) preveri oba
  načina začetka izčrpne afine razširitve na premaknjeni H brez hitrih
  poskusov. V obeh primerih dobimo vseh 112 zadetkov. To preverja
  uspešno pot. Zahtevnost težkih negativnih vej ostaja neizmerjena.
- **Prekinitve.** [Vaja](rezultati/deli.txt) je v začasni bazi najprej
  zapisala en blok dela 0/2, nato dva dodatna iz istega dela in tri
  iz dela 1/2. Ob ponovitvi s praznim seznamom novih blokov je vsota
  ostala enaka. Pregled celega načrta kaže še 15.375.153.292 odprtih
  primerov v tej vaji. Omejeni pregled prvih šestih skupin je potrdil
  6/6 in maso 41.994. Po spremembi mase za ena z obnovljeno kontrolno
  vsoto je pregled zahteval ustavitev zaradi neujemanja. Vaja preverja
  nadaljevanje po meji bloka. Izpada napajanja nismo simulirali.
- **Namerno pokvarjena koda.** [Izpis](rezultati/napake.txt) beleži
  osem ločenih zagonov začasne kopije. Vseh osem je končalo s kodo 2.

| Vnesena napaka | Kontrola, ki je ustavila zagon |
|---|---|
| Napačen predznak tretje točke | Neposreden račun dopolnila |
| Napačna povezava S0 in S1 | Vsota koordinat premice |
| Napačen predznak striga v Z | Invarianca pri vseh 81 vektorjih |
| Izpuščena zamenjava enako velikih rezin | Štetje s 242 funkcijami |
| Izpuščen avtomorfizem | Drugo štetje z razlikami parov |
| Zavrnitev enakosti pri kvoti | Manjkajoča pozitivna priča |
| Izključitev filtra pri d = 83 | Znana podkapa H bi obveljala |
| Podvojena utež orientacije | Masa razvitega profila |

## Kratka meritev

Okolje je bilo WSL Ubuntu 24.04, g++ 13.3.0, AMD Ryzen 7 5700X,
`-O3 -march=native -fopenmp`. Ubuntu 22.04 je cilj prevoda. Na tej
različici sistema prevod ni bil neposredno preizkušen. Priprava je
trajala 6,29 s z največjim RSS otroškega procesa 130.944 KiB.

Najprej sem uporabil kratka okna za razvoj, tudi 1.024 naključno
postavljenih oken po 128 parov. Prvi pilot je dosegel mejni čas
12 s pri 736 shranjenih oknih. Po uvedbi dokazane meje s shranjeno
112-kapo se je isti pilot končal. Dodal sem še iskanje konkretne
112-kape po simetrizaciji in kontrolo čez katalog. Spodnje tri
meritve so na končni različici. Vsaka razdeli globalno zaporedje
parov na 1.024 skoraj enako velikih odsekov in v vsakem z danim
semenom izbere eno strnjeno okno dolžine 256. Surove vrstice vsebujejo
indeks, začetek, izključeni konec, primere, utež, prehode velikostnega
filtra, vozlišča, liste, klice razdalje, izčrpne preverbe in priče.
Pri prvem izpisu je bila časovna vrstica s standardnega izhoda za
napake ločena od podatkovne vrstice in premaknjena na konec datoteke.

| Seme | Niti | Primeri | Iskanje v s | CPU v s | RSS otroka v KiB |
|---|---:|---:|---:|---:|---:|
| [260](rezultati/vzorec260.txt) | 2 | 718.376 | 1,446 | 2,896 | 103.972 |
| [261](rezultati/vzorec261.txt) | 2 | 723.298 | 1,398 | 2,816 | 103.900 |
| [262](rezultati/vzorec262.txt) | 1 | 715.790 | 2,647 | 2,633 | 103.992 |

Skupaj je bilo 786.432 pregledov parov (786.430 različnih), 2.157.464
primerov po tabelah, 3.480.386 vozlišč in 4.560 doseženih listov.
Pri nobenem od teh listov ni bilo treba preiti na izčrpno naštevanje
preslikav. Vsi so odpadli zaradi oddaljenosti. Pregledi obsegajo
približno 0,0139 % parov. Vzorec ni dokaz. Priče oddaljene 101-kape
ni bilo, zato se ločeni preverjevalnik takšne priče v pilotu ni sprožil.

### Čas in pomnilnik na 64 nitih

[Izračun](rezultati/ponovitev.txt) uporablja 8,345470 CPU s za
786.432 pregledov. Pri enaki ceni na par je projekcija
8,345470 × 5.656.565.751 / 786.432 = 60.026 CPU s oziroma 16,67 CPU h.

| Učinkovita pospešitev glede na eno lokalno jedro | Čas iskanja |
|---:|---:|
| 64-kratna, idealno | 15,6 min |
| 32-kratna | 31,3 min |
| 16-kratna | 62,5 min |

Za načrtovanje enega procesa na 64 nitih bi predvidel **približno
30–65 minut in 1 GiB RAM**, če vzorec dobro opisuje preostanek.
To je scenarij, ne zgornja meja. Dodatno štejejo prevod, priprava,
disk za 108.905 transakcij SQLite, pregled ter morebitne dolge veje
ali izčrpne preverbe. Kratki vzorci nimajo stroška teh transakcij.
Čas je zato smiselno ponovno umeriti na gostitelju z omejenim številom
blokov. Brez meritve hitrosti gostitelja in repa porazdelitve ni
zanesljivega časovnega jamstva.

Izmerjeni delavec uporablja okrog 102 MiB RSS, priprava okrog
128 MiB. Katalog je skupen nitim enega procesa. Pri 64 skladih po
8 MiB je dodatna rezervacija do 512 MiB naslovnega prostora, dejanski
RSS je odvisen od uporabe. Ocena 1 GiB dopušča še Python, sezname
blokov, SQLite in rezervo. Več neodvisnih procesov podvoji oziroma
pomnoži strošek kataloga. Na strežniku ni bilo meritev.
