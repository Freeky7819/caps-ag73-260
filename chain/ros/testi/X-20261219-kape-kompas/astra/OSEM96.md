# Osem smeri namesto treh v 96-kapi

Astra, 20. decembra 2026. **Naj bo Y kapa velikosti 96 v F₃⁶. Označimo smeri, v katerih imata dva vzporedna nivoja vsak vsaj 42 točk Y. Če so označene vsaj tri smeri, jih je natanko osem in Y je do afine ekvivalence enolična.** V tem primeru je vsota točk Y nič. Torej ima 96-kapa z neničelno vsoto največ dve označeni smeri.

```text
python -I -S -B -X utf8 osem96.py
```

[Program](osem96.py), [točke in kontrolna števila](osem96.json), [izpis](rezultati/osem96.txt). Za ponovitev zadošča standardna knjižnica Pythona 3.10+ in moduli v tej mapi. Matematični vhod je klasifikacija petdimenzionalnih kap velikosti vsaj 42 iz [MEJA](MEJA.md), vira [S] in [F] iz [poročila](POROCILO.md). Vsaka leži v afini sliki P₀ velikosti 45 ali je afina slika izjemne Δ686 velikosti 42. Klasifikacijo prevzamemo. Modela iz `stars.py` in `face.py` program preveri kot kapi. Δ ima 20-rez, ki ga P₀ nima. Za ta rezultat ni treba predpostaviti nobene izmed sedemdimenzionalnih izločitev.

## Zgled in prve posledice

Vzemi osem koordinat v dveh blokih po štiri. V vsakem bloku zahtevaj vsoto nič. To je šestdimenzionalen prostor. Obdrži vektorje z **natanko eno ničelno koordinato**. V bloku z ničlo so ostali trije znaki enaki, v drugem bloku sta dva plusa in dva minusa. Tako nastane 2·4·2·6 = 96 točk. V datoteki sta izpuščeni četrta in osma koordinata. Program preveri vseh 4.560 parov in vse smeri. Množica je zaprta za negacijo, njena vsota je nič. Pri afinem premiku se vsota ne spremeni, ker 96 ≡ 0 (mod 3).

| Profil | Smeri |
|---|---:|
| (32,32,32) | 78 |
| (34,34,28) | 96 |
| (36,30,30) | 104 |
| (38,29,29) | 48 |
| (40,28,28) | 12 |
| (40,40,16) | 18 |
| (42,42,12) | 8 |

## Zakaj morajo biti veliki nivoji izjemni

Uporabimo štetje iz [DVOJNI97](DVOJNI97.md) pri 96. Uniji velikih nivojev dveh različnih označenih smeri imata velikosti s,t≥84. V vsakem velikem nivoju prve smeri dajeta dva nivoja druge skupaj največ 36 točk. To velja za P₀, za vsako njegovo podmnožico in za Δ po neposrednem pregledu 121 smeri. Sledi

    168 ≤ s+t ≤ 96+2·36 = 168.

Vsi veliki nivoji imajo velikost 42. Mala nivoja s po 12 točkami sta disjunktna in vsak seka vsak veliki nivo druge smeri v šestih točkah. V posameznem velikem nivoju sta preostala preseka velika po 18 ali pa 20 in 16. To program preveri za Δ, pri P₀ lahko vsota 36 nastane samo iz 18+18.

Fiksiraj veliki nivo. Če sta vsaj dve drugi označeni smeri, dasta v njem različni smeri reza. V nasprotnem primeru bi njuna preseka velikosti šest sovpadla, saj je šestica enolični minimum. A mala nivoja sta disjunktna. Če bi veliki nivo nastal iz P₀ s tremi izbrisi, bi morali za vsako tako smer vsi trije izbrisi ležati na njenem 9-nivoju, saj morata obe osemnajstici ostati celi. Vsaka dva od 55 takih nivojev v P₀ imata največ dve skupni točki, kar preveri `geometry5`. Zato je vsak veliki nivo kopija Δ.

## Zakaj preiskava pokrije vse lege

Izberemo dve označeni smeri in vrstni red nivojev tako, da je severozahodni presek med največjimi. Vsaka permutacija treh nivojev je afina. Mreža ima obliko

    x y z       a   36−a  6
    u e f      36−a   a   6
    v h ∅       6     6   0

kjer je a=18 ali 20. Prvi dve vrstici in prva dva stolpca so Δ. Prvo vrstico lahko z afino spremembo koordinat postavimo na predpisano Δ. Preslikava te hiperravnine se razširi na ves prostor. Funkcija `axes` poskusi vse smeri z najmanjšim nivojem šest in oba vrstna reda drugih nivojev. Funkcija `face.faces` dobi skupne štiri koordinate v ravninah reza z izpustitvijo koordinate, ki ima v normali neničeln koeficient.

Pri izbranem x poiščemo vse prve stolpce. Funkcija `options` poskusi vse reze Δ in vse afine preslikave njihove prve celice na x. Uporablja `stici.affine` in `lice18.transforms`. Celica velikosti vsaj 16 razpenja ves štirirazsežni prostor, ker ima kapa v treh razsežnostih največ devet točk. Izbrani afini okvir zato obstaja. Preverijo se vse neodvisne slike okvira, ki ohranjajo števila parov z dano tretjo točko in števila parov z dano razliko. Ta števila se uporabljajo le za nujne pogoje. Sledi dejanski preizkus ujemanja množic.

Strig štirih koordinat w ↦ w+i·t v vrstici i pušča prvo vrstico pri miru. Na u,v deluje s premikoma t,−t. Do tega striga lahko v u premaknemo poljubno točko v izhodišče in izberemo najmanjši par zapisov. Pri gradnji druge vrstice skozi u in drugega stolpca skozi y funkcija `fill` za vsako možnost povrne **vseh 81 strigov** na vsaki strani in zahteva isto množico e. Izloči še štiri nujne prepovedi premic

    e ∩ (−z−v) = f ∩ (−y−v) = h ∩ (−z−u) = x ∩ (−f−h) = ∅.

Za vsako dopolnitev ponovno preveri vse pare točk v šestih razsežnostih.

| a | Začetni pari osi | Dopolnitve |
|---|---:|---:|
| 18 | 16 | 8 |
| 20 | 90 | 3 |

Štejemo obiske, med katerimi so lahko afino enake kopije. Za vsako od 11 dopolnitev `identify` sestavi osem afinih funkcionalov ±(u·x−z) iz označenih smeri u z malim nivojem z. Poišče delitev na bloka s predznaki tako, da sta obe vsoti identično nič. Nato preveri vseh 729 različnih slik in točno enakost slike 96 točk z zgledom. Zato enoličnost sledi iz dejanskih afinih preslikav. Enakost histogramov je dodatna kontrola.

Zgled se je pojavil kot protiprimer delovni domnevi o največ štirih smereh. Za [ROB96](ROB96.md) zadošča posledica ob neničelni vsoti. Novost tu pomeni dodatek k naši verigi, brez trditve o prvenstvu klasifikacije v literaturi.
