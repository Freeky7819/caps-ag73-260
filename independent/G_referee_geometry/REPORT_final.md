# Recenzija dopolnila G_dopolnilo.tar.gz

Orodja: ukazna lupina (Python, g++) in pošiljanje datotek. Povezanega računalnika, spleta in spomina nisem uporabil. Preklopa modela nisem zaznal. Navedeni so samo končani teki; izpisi so v arhivu v dopolnilo/izpisi.

## 1. G6, točka 4: POTRJENO
- Razlika med starimi in novimi skriptami je ena vrstica v vsaki: isti_vektor.py:197, izbor518.py:203, nujni_stik.py:168, parents[1] -> parents[0]. Drugih sprememb v teh treh datotekah ni.
- Vse tri se brez argumentov končajo z OK (24, 20, 37 s). Stare padejo s FileNotFoundError.
- Z/REZULTATI.md: vse lokalne povezave obstajajo. G2, G4 in G6 uporabljajo postopek iz razdelkov 2–4 (modeli 41, skupna celica, osi, priče). Vhod za 41-kape je Thackeray, torej W2.
- Razdelki 1–3 navajajo meje za 103 (a <= 42, b <= 41, sosednji rezi do 16, vsote 36 in 39). Teh pri 98, 100 in 101 ne smemo prevzeti. Koda jih ne: presek.cpp:346–357 da tam 20 na celico in 45 na premico. Predpostavka bi nastala le ob dobesednem branju; v OD98 §5 naj to izrecno piše.
- sence/znotraj/REZULTATI.md: lema o rezu z vsaj 17 točkami je samostojna in ne uporablja klasifikacije. Računski del (10 trojic, 21 form, preživeli obliki (1,2) in (3,0), primanjkljaj 72/9 = 8 proti 12) sem ponovil z lastno kodo. Na vseh 6.326 modelih je največji rez velik vsaj 18.
- Razdelek 2 istega dokumenta ima pragove za 103. STO_ENA §4 jih zamenja s 16+d in 56+d ter z 225 in 226, kar je pravilno: 243-18 in 243-17.
- Manjka le še PREDREG.md, na katerega se sklicuje sence/REZULTATI.md. Ni vhod dokaza. Povezava na GOSTA103 zadeva samo 103.

## 2. G7, razširjeni vzorec
- Pravilna koda: 9 blokov C++ se ujema (40 s), 9 blokov s Pythonom se ujema (2 min 55 s).
- M2, M6 in M7: zdaj ujete vse tri.
- Luknja ostane. Če zamenjava k1,k2 manjka samo pri a=17 ali samo pri a=18, vzorec napake NE ujame. V vzorcu ni nobenega obrnjenega bloka z a=17 ali a=18; takih blokov je 813 in 203. To je tudi pomanjkljivost mojega prejšnjega priporočila, ki je zahtevalo le po en blok za vsak a. Bloka (748,5,8) in (903,5,6) ti napaki ujameta, na pravilni kodi pa se ujemata. (755,5,6) in (907,4,5) ne zadoščata.
- Polni zagon: SAMPLE se uporabi samo pri --vzorec (vrstica 173). Privzeti izpis stare in nove skripte je bajt za bajtom enak. Seznam vseh 1.714 klicev jedra za 15.666 blokov ima isti SHA. Polnega iskanja nisem pognal.
- NAPAKA (manjša), točka 4: STIKPQR.md:5 in :90 ter rezultati/stikpqr_python.txt še vedno opisujejo štiri bloke (122.278 parov, 896.540 vozlišč, 704 price). Ukaz --python --vzorec, ki ga kliče ponovi261.py:99, zdaj požene devet blokov in tega izpisa ne obnovi.

## 3. rez17_101, drugi program
Ista trditev: A = P brez d točk, d = 0, 1, 2; B vsebuje 17-kapo Y; |B| <= 40; |C| >= 16+d; |B|+|C| = 56+d; list se zapre le, če je zunaj ene 112-kape največ 17 točk.

Popolnost razcepa: POTRJENO.
- Grupa ima 720 linearnih delov, vložitev je 4.077.216 = 242·240·234·216/720. Simetrij Y program ne uporablja, zato lege le ponavlja.
- 143 tipov prevzame iz paketa. Moja razvrstitev iz prvega dela je z njimi v bijekciji.
- Vsi pari izbrisov so zajeti. Meja 8 za skupni prispevek para (vrstica 42) velja, ker so pari točk Y z isto razliko disjunktni; trije zaporedni bi ležali na premici.

Zavrnjene veje: POTRJENO.
- need = max(17, 40-r) sledi iz |B| >= 56+d-|H|. Točka s ceno nad r bi pustila manj kot 16+d mest za C.
- Šest bitnih ravnin zadošča, ker je cena največ 45.
- Vejitev točka/brez točke je popolna. Ko so cene nič, program razcepi po premicah v L in H; vsaka kapa izpusti vsaj eno točko premice, v L ne točke iz Y.
- Zapiranje: 101-17 = 84 skupnih točk.

Primerjava z arhivom paketa: 143 od 143 tipov, 0 odprtih v obeh. Pri 56 tipih, kjer paket pregleda vse lege, so pragi za d = 0, 1, 2 enaki. Pri drugih 87 paket reducira po simetrijah Y, zato števila niso neposredno primerljiva. V kopiji paketnega programa sem redukcijo izklopil pri tipih 0 in 3: 990/184953/12091983 in 2196/268244/14057052, enako kot drugi program.

Ponovitve:
- drugi program, tipi 0, 3, 30, 141, 142: vsi števci enaki priloženemu izpisu (142: 396.270.801 vozlišč, 981.567 listov, odprto 0);
- paketni program, tipi 0, 3, 141, 142: vrstice enake arhivu;
- tretja, moja izvedba z drugo mejo (dvodelno prirejanje namesto cen) na 10.489 primerih tipov 3, 30, 141, 142: izvedljivost se ujema v vseh (213 izvedljivih), oddaljenih 0. Primere je izbral drugi program, zato ta preizkus ne preverja, ali je kak primer izpuščen že pred pragom; to pokriva primerjava pragov.

Opombi:
- kontrola_neg.txt: prva vrstica (142, prvih 600.000 leg) ima odprto 0 in sama ne kaže ničesar. Kontrolo nosi samo druga vrstica (141, odprto 19.240), ki sem jo ponovil. Pri vseh legah tipa 142 dobim 1.255.296 odprtih.
- Stolpec crt je v polnem izpisu povsod 0. Razcep po premicah se torej v pravem teku nikoli ne sproži, preizkušen je le v negativni kontroli.

## 4. Popravki prejšnjih ocen
- G6 točka 4: iz NAPAKA v POTRJENO.
- G7 točka 4: iz POTRJENO v NAPAKA (manjša), ker dopolnilo kode ni uskladilo z besedilom.
- G1, G2, G4 točka 4: prej sem zapisal POTRJENO, čeprav je manjkal dokument, na katerega se sklicujejo. Pravilna ocena za prvotni paket je bila VRZEL v dokumentaciji. Zdaj je POTRJENO.
- G6, vhod rez17_101: iz računsko NEPREGLEDANO v POTRJENO za argument, obe kodi in ponovljene tipe. Preostali tipi so iz izpisov.
- G7: trditev, da bloki z a >= 17 niso nikoli primerjani s Pythonom, ne velja več; primerjani so štirje.
- G3, G5: brez sprememb.

## Tabela (točke 1–4)
| | 1 razcep | 2 rezanje | 3 priče | 4 besedilo in koda |
|---|---|---|---|---|
| G1 | POTRJENO | POTRJENO | POTRJENO | POTRJENO |
| G2 | POTRJENO | POTRJENO | POTRJENO | POTRJENO |
| G3 | POTRJENO | POTRJENO | POTRJENO | POTRJENO |
| G4 | POTRJENO | POTRJENO | POTRJENO | POTRJENO |
| G5 | POTRJENO | POTRJENO | ni prič | POTRJENO |
| G6 | POTRJENO | POTRJENO | POTRJENO | POTRJENO |
| G7 | POTRJENO | POTRJENO | POTRJENO | NAPAKA (manjša) |

POTRJENO velja za argument in kodo, ne za izvedbo polnih računov.

## Samo iz arhiva (polni računi: NEPREGLEDANO)
| Trditev | Kaj |
|---|---|
| G7 | 15.666 blokov STIKPQR razen mojih vzorcev |
| G6 | polni stiki pri 101 (stik101, mesani, ostali, ozki101); rez17_101 za 138 tipov, zanje dva neodvisna izpisa |
| G5 | 198 od 374 blokov, vsi s sidrom 17 |
| G4 | ozki100, razredi 16, 15, 10, 5, r |
| G2 | smeri98 |
| G3 | §1, nezrcalni pari z osmimi izbrisi zunaj vzorca 33.141 |
| G1 | izbrisa 98, izjemna, lega41 |

# Drugo dopolnilo (G_dopolnilo_2.tar.gz)

Ta razdelek nadomesti zgornjo tabelo in točko 2, kjer se razlikujeta.

## Spremembe
Spremenjene so natanko štiri datoteke: stikpqr.py (ena vrstica, dva bloka v SAMPLE), STIKPQR.md (vrstici 5 in 90), rezultati/stikpqr_python.txt, OD98.md (dva stavka v vrstici 38). Certifikat in jedro C++ sta nespremenjena, privzeti izpis je bajt za bajtom enak.
Ukaz --python --vzorec se konča uspešno (3 min 8 s); izpis je bajt za bajtom enak priloženemu (brez upoštevanja CR). Števila v STIKPQR.md se ujemajo: 11 blokov, 4.328.732 parov, 5.533.769 vozlišč, 1.793 prič.
NAPAKA (manjša): VERIGA260.md:118 še vedno piše, da je rezultati/stikpqr_python.txt zajel štiri bloke s 122.278 pari osi.

## Podtaknjene napake, C++ --vzorec
Pravilna koda uspe (11 blokov). Ujete: zamenjava k1,k2 manjka samo pri a = 16, 17, 18 ali 19 (vsaka posebej); M2, M6, M7; preskok vseh blokov p=q; izpuščen drugi spust po priči pri vseh a.
Neujete:
| Napaka | Vzorec | Blok, ki jo ujame |
|---|---|---|
| P1 bloki p=q pri a=16 se preskočijo | ne ujame | 632 8 8 ali 348 9 9 |
| P4 drugi spust po priči izpuščen samo pri a=17 | ne ujame | 778 8 8 |
| P5 deljeni bloki (parts>1) se preskočijo | ne ujame | 778 8 8 |
Vzorec nima bloka p=q pri a=16 (3.134 blokov, 60.281.805 od 86.779.310 prič), bloka s pričami pri a=17 (5 blokov, 53.710 prič) in deljenega bloka. Polni zagon primerja vsako vrstico z arhivom, zato bi te napake pokazal.

## Dodaten račun
Lasten iskalnik na celih blokih 348, 632 in 778: pari z dopolnitvijo 2, 9 in 4.020, enako številu prič v arhivu, odprto 0. Blok 778 ima 29.675.520 parov in je prvi blok z a=17 in pričami, ki sem ga preveril v celoti.

## Končna tabela
| | 1 razcep | 2 rezanje | 3 priče | 4 besedilo in koda |
|---|---|---|---|---|
| G1 | POTRJENO | POTRJENO | POTRJENO | POTRJENO |
| G2 | POTRJENO | POTRJENO | POTRJENO | POTRJENO |
| G3 | POTRJENO | POTRJENO | POTRJENO | POTRJENO |
| G4 | POTRJENO | POTRJENO | POTRJENO | POTRJENO |
| G5 | POTRJENO | POTRJENO | ni prič | POTRJENO |
| G6 | POTRJENO | POTRJENO | POTRJENO | POTRJENO |
| G7 | POTRJENO | POTRJENO | POTRJENO | NAPAKA (manjša, VERIGA260.md:118) |
Seznam računov, preverjenih samo iz arhiva, ostaja enak kot zgoraj.

# Tretje dopolnilo (G_dopolnilo_3.tar.gz)

## Sprememba
popravi3.py je spremenil samo VERIGA260.md:118, in sicer samo navedeni stavek. VERIGA261.md v paketu ni; skript ga je preskočil, zato popravka tam nisem mogel preveriti.
Ukaz --python --vzorec se konča uspešno (2 min 40 s), izpis je enak priloženemu: 11 blokov, 4.328.732 parov. Novi stavek se ujema.

## Preostali zastareli opis
NAPAKA (manjša): VERIGA260.md:54, vrstica osnove: »štirje bloki STIKPQR v Pythonu«. Pravilno: enajst blokov. Drugih v 1.119 pregledanih datotekah nisem našel.
Opomba: STIKPQR.md:68 pravi, da je prvi polni tek uporabil 1.782 opravil; sedanja koda jih naredi 1.714. Stavek opisuje pretekli tek, zato ga ne štejem za napako.

## Popravek mojih prejšnjih trditev o kontrolah
V prejšnjih krogih sem spregledal tri programe v mapi X-20261220-kape-skupna-forma: brez_reza.py, brez_prenosa.py, pregled_osi.py. Vsi trije se na pravilni kodi končajo z OK (13 s, 340 s, 82 s). Izpisa brez_reza in pregled_osi sta enaka priloženima.
- Trditev iz prvega poročila, da obrnjeni bloki v paketu niso nikoli primerjani s Pythonom, je bila napačna: brez_reza.py neposredno pregleda obrnjeni blok (133,8,9).
- Trditev, da kontrole ne pokrijejo blokov p=q pri a=16, velja samo za --vzorec. brez_reza.py pregleda (348,9,9) in (632,8,8), brez_prenosa.py 297 blokov s pričami.
| Napaka | brez_prenosa.py |
|---|---|
| M2 | ujame |
| P1, p=q pri a=16 | ujame |
| M7-17, M7-18 | ne ujame (ujame --vzorec) |
| P4, drugi spust pri a=17 | ne ujame (ujame --cpp --primer 778 8 8) |
| P5, deljeni bloki | ne ujame (ujame --cpp --primer 778 8 8) |
Teh treh programov ne omenja noben dokument .md v paketu in jih ponovi261.py ne kliče.

## Manjkajoči sklici
VERIGA261.md, VERIGA262.md, rezultati/ozki100_druga.txt (VERIGA260.md:103), EVIDENCA_DATOTEK.md, PREDREG.md. Noben ni vhod argumenta G1–G7. Posledica za G4: manjka izpis ponovitve razredov 5 in r. Za r obstaja ozki100_r.txt, za razred 5 (216 blokov, 3.492.018.856 parov) pa so v paketu samo vrstice v ozki100.json, brez izpisa ponovitve.

## Končna tabela
Enaka kot pri drugem dopolnilu; pri G7, točka 4, je razlog zdaj VERIGA260.md:54.

# Četrto dopolnilo (G_dopolnilo_4.tar.gz)

## Spremembe
Natanko pet datotek iz PREBERI.txt: štiri spremenjene, ena dodana. Drugih razlik ni. Števila 11 blokov, 1.714 opravil in 91.862.985 vozlišč se ujemajo z mojimi teki.
NAPAKA (manjša), G1 točka 4: OD98.md:59 še navaja 89.527.355 vozlišč pri 99. Nova koda da 89.522.607. To število ni bilo popravljeno skupaj z vrstico 20. Prag 99 ni potreben za G1.

## izbrisa.cpp
Pomen iskanja je ohranjen: POTRJENO.
- Iskanje bere samo e[0..n), n <= 6, zato začetna ničla ne vpliva na rezultat. Odpravi kopiranje nedoločenih vrednosti.
- stable_sort spremeni samo vrstni red enako dolgih seznamov. Zanka po prvem izpraznjenem seznamu je popolna za vsak vrstni red, pohlepna meja je veljavna za vsak vrstni red. Vrstni red vpliva samo na število vozlišč.

| Tek | Parov | Zrcalnih | Vozlišč | Izid |
|---|---|---|---|---|
| nova, g++, 98 | 1.905.024 | 22 | 91.862.985 | PASS, 67 s |
| nova, clang++, 98 | 1.905.024 | 22 | 91.862.985 | PASS |
| stara, g++, 98 | 1.905.024 | 22 | 91.862.252 | PASS |
| nova, g++, 99 | 1.905.024 | 22 | 89.522.607 | PASS |
| stara, g++, 99 | 1.905.024 | 22 | 89.519.576 | PASS |

Staro število iz OD98 (91.869.629) s staro kodo na g++ ne nastane; to potrjuje, da je bilo odvisno od knjižnice.
Dodatne kontrole:
- split proti lastnemu iskanju brez urejanja in brez pohlepne meje: 80.854 naključnih nezrcalnih parov, cilji 1–8, neujemanj 0. Pri ciljih 1–4 je bil odgovor da v 153 primerih, zato preizkus ni prazen. Največja dosežena razlika v vzorcu je 4, prepovedana je 8.
- Brez izjeme za zrcalne pare program javi natanko 22 parov, vse z 22 prostimi mesti.
- AddressSanitizer in UBSan na 40 okvirjih: brez napake.
osem_std.cpp (G3) te težave nima: kopira samo zapisane robove in sezname razvrsti s stabilnim štetjem.

## ozki100_druga.txt
- Razred 5: 216 blokov, 3.492.018.856 parov, 55.333.970 po mejah, 55.333.970 vozlišč, 0 prič, 0 odprtih. Enako vsoti vrstic v ozki100.json, tabeli v OZKI100.md in mojemu prejšnjemu štetju parov.
- VERIGA260.md:103: 216 + 30 = 246 in skupaj 3.636 se ujema, sklic se izide.
- Izpis vsebuje samo vsote in vrstico »Ponovljeno 5 vse vrstice«, ne posameznih 216 vrstic. Vrstic zato iz njega ni mogoče primerjati posamezno.
- Razred r sem ponovil (19 s): izpis je enak priloženemu, razen dveh vrstic za razred 5, ki ga nisem pognal.

## Končna tabela
| | 1 razcep | 2 rezanje | 3 priče | 4 besedilo in koda |
|---|---|---|---|---|
| G1 | POTRJENO | POTRJENO | POTRJENO | NAPAKA (manjša, OD98.md:59) |
| G2 | POTRJENO | POTRJENO | POTRJENO | POTRJENO |
| G3 | POTRJENO | POTRJENO | POTRJENO | POTRJENO |
| G4 | POTRJENO | POTRJENO | POTRJENO | POTRJENO |
| G5 | POTRJENO | POTRJENO | ni prič | POTRJENO |
| G6 | POTRJENO | POTRJENO | POTRJENO | POTRJENO |
| G7 | POTRJENO | POTRJENO | POTRJENO | POTRJENO |

Seznam samo iz arhiva se skrajša: izbrisa 98 (G1) in razred r (G4) sta ponovljena v celoti. Drugo ostane.

# Peto dopolnilo (G_dopolnilo_5.tar.gz)
- Edina razlika je število v OD98.md:59: 89.527.355 -> 89.522.607. Ujema se s prejšnjim in ponovljenim tekom pri 99.
- Polni teki nove kode, vsi PASS, 1.905.024 parov, 22 zrcalnih: prag 98 91.862.985, prag 99 89.522.607, prag 100 86.812.885 vozlišč.
- V 1.122 besedilnih datotekah sta edini števili vozlišč iz izbrisa.cpp v OD98.md:20 in OD98.md:59; obe se ujemata. Starih vrednosti ni več. Za prag 100 paket števila ne navaja.
- Števila parov v MEJA.md, ZNAK103.md, DVOJICA.md in NUJNI102.md izvirajo iz drugih programov, sprememba jih ne zadeva.

## Končna tabela
Vse točke 1–4 pri G1–G7: POTRJENO (G5, točka 3: ni prič). Velja za argument in kodo. Seznam polnih računov, preverjenih samo iz arhiva, je enak kot po četrtem dopolnilu.
