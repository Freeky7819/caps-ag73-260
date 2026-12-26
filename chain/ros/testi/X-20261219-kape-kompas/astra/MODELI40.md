# Afina klasifikacija 40-kap v F₃⁵

**Rezultat izčrpnega računa** ob mejah 9, 20 in 45 za razsežnosti 3, 4 in 5 iz [MEJA](MEJA.md). V F₃⁵ je **6.326 afinih razredov 40-kap**. Imajo **4.467 različnih histogramov** velikosti hiperravninskih rezov. Znotraj enega histograma je lahko do 68 razredov. Tabela kaže, do katere velikosti je mogoče razširiti posamezno kapo.

| Največja dosegljiva velikost ob ohranitvi vseh 40 točk | Število afinih razredov |
|---:|---:|
|40, torej popolna kapa|4.146|
|41|389|
|42|16|
|43|0|
|44|0|
|45|1.775|

Pri treh histogramih se največja dosegljiva velikost med razredi istega histograma razlikuje. Skupaj je 4.470 parov (histogram, največja velikost). Rezultat je predmet neodvisne presoje. Prednosti pred drugimi deli ne uveljavljam.

## Kako prebrati podatke

[modeli40.json](modeli40.json) ima tri polja.

* `models` je seznam predstavnikov. Vsak je niz 80 šestnajstiških znakov. `bytes.fromhex(x)` da 40 točk, kodiranih kot števila 0 do 242 z najmanj pomembno trojiško števko kot prvo koordinato. Težišče vsakega predstavnika je nič.
* `histograms` je seznam vseh histogramov brez ponovitev. `list(bytes.fromhex(h))` da 44 števcev v vrstnem redu `meja.profiles(40,20)`, torej v padajočem leksikografskem vrstnem redu trojic. Vsota števcev je 121. Za posameznega predstavnika x dobimo njegov histogram z `modeli40.hist(bytes.fromhex(x))`.
* `blocks` vsebuje po vrsti kodo sidrne 4-kape A, velikost malega nivoja, število ustvarjenih slik in SHA-256 združenih slik v bloku. Vsaka slika ima 40 bajtov v vrstnem redu A, večji preostali nivo, manjši preostali nivo. Zgoščena vrednost služi kontroli ponovljivosti. Pri preverjanju pokritja se za vsako sliko dejansko preveri tudi afina preslikava.

## Ponovitev

Iz imenika astra. [Overitelj](modeli40.py) brez argumentov obnovi dokaz REZ40, preveri vseh 6.326 navedenih predstavnikov, da so kape in med seboj afino različne, vse histograme, največje razširitve in glave blokov. [Izpis kratke preverbe](rezultati/modeli40.txt).

    python -I -S -B -X utf8 modeli40.py

Ta ukaz sam ne dokazuje popolnosti seznama. **Polna ponovitev** z izčrpno tvorbo in iskanjem afinih preslikav vseh ustvarjenih slik je mogoča tudi samo s standardno knjižnico in brez reševalnika.

    python -I -S -B -X utf8 modeli40.py --python 1

Ta način je počasen. Preizkusil sem po en blok v vsaki od štirih velikosti v čistem Pythonu, pri (20,16,4), (19,15,6), (18,15,7) in (17,16,7). Slike so se do bajta ujemale s hitrejšim izračunom. Za vseh 374 blokov sem uporabil [zgradi40.cpp](zgradi40.cpp). Ta samostojna različica pospeši samo tvorbo slik iz [zgradi40.py](zgradi40.py). Primer v okolju z g++

    g++ -O3 -std=c++17 zgradi40.cpp -o zgradi40
    python -I -S -B -X utf8 modeli40.py ./zgradi40 2

V razvijalskem okolju MSVC

    cl.exe /O2 /EHsc /utf-8 /std:c++17 /arch:AVX2 zgradi40.cpp /Fe:zgradi40.exe
    python -I -S -B -X utf8 modeli40.py zgradi40.exe 2

Dovoljeno je 1 do 16 delavcev. Število spremeni sočasnost tvorbe blokov. Vrstni red pregleda ostane isti. Pri C++ izračunu gre za isti končni pregled v Pythonu. Vsi testi uporabljajo celoštevilsko aritmetiko. Za samostojno razvrstitev niso potrebne trditve o kapah v šestih ali sedmih razsežnostih.

## 1. Kje začeti

[REZ40](REZ40.md) s samostojnim celoštevilskim potrdilom zoži seznam na šestnajst profilov. Sidrni nivo ima velikost a od 17 do 20. Za 17 in 18 izčrpni razvrstitvi [sedemnajst](sedemnajst.py) in [lice18](lice18.py) obnovita 143 oziroma 20 tipov. Z dodajanjem točke dobimo po en tip pri 19 in 20. Funkcija `blocks` uporablja za 17 do 19 funkcijo `models` iz [rr101.py](rr101.py). To je le razvrstitev 4-kap, brez klica pregleda RR101 ali njegovih sklepov. Za 20 preverimo še enolično zadnjo točko na modelu 19 in afino ujemanje obeh s standardnim modelom 20 oziroma njegovim izbrisom.

Pri zadnjem nivoju c=0 ali 1 je a=20. Z afino izbiro preslikamo A na standardni model. Drugi veliki nivo je 20-kapa ali izbris iz 20-kape. Strig odstrani njegov premik, zato zadoščajo vse linearne slike do premika iz `face.orbit`. Izbrane zamenjave koordinat, sprememba predznaka in elementarni strig z Gaussovo eliminacijo generirajo linearno grupo. Orbitni pregled da 8.424 slik. Pri c=0 uporabimo vse. Pri c=1 za vsako možno zadnjo točko z preštejemo pare s skupno vsoto −z iz prvih dveh nivojev. Če jih je več kot eden, izbris ene točke ne zadostuje, saj so pri danem z vsi drugi členi parov različni. Pri enem je izbris določen, pri nič so dovoljeni vsi. Dobimo še 7.580 slik.

## 2. Drugi profili

Za c≥2 je blok določen s (a,b,c) in predstavnikom A. V tabeli so števila slik pred združevanjem. Sliko štejemo ob vsakem generiranju.

| Profil | Slike | Profil | Slike |
|---|---:|---|---:|
|(20,18,2)|10.159|(18,18,4)|298.682|
|(20,17,3)|579|(18,17,5)|3.303|
|(20,16,4)|242|(18,16,6)|10.776|
|(19,19,2)|38|(18,15,7)|30.346|
|(19,18,3)|474|(17,17,6)|11.833|
|(19,17,4)|102|(17,16,7)|31.110|
|(19,16,5)|150|(19,15,6)|289|

Število blokov je 143·2+20·4+5+3=374. V njih je skupaj 398.083 slik, pri vseh šestnajstih profilih 414.087.

Za vsak A vzamemo preostali plasti B in S tako, da je |S|=c. Strig ne spreminja A in omogoči 0∈S. Dodajamo točke S naraščajoče, izločamo tretje točke v njej in sproti odštevamo −(A+S) od bazena za B. Ko je S popolna, enako razvejamo v B. To so vsi pogoji za kapo, saj je vsaka premica v plasti ali seka vsako plast enkrat. Če bazen vsebuje več paroma disjunktnih premic, kot si lahko privoščimo izpustov, se iskanje v tej veji ustavi.

Preverimo, da vsaka uporabljena preslikava g na A res pride iz afine permutacije prostora. Ob normalizaciji po strigu se S preslika v g(S)−g(s) za poljuben s∈S. Za vsako rešitev zadošča ohraniti leksikografsko najmanjšo urejeno S med temi slikami. Če se zmanjša predpona, se zmanjša tudi začetek urejene cele slike. Če lahko kakšna razlika dveh izbranih točk po uporabi linearnega dela g postane manjša od druge točke S, postavimo eno od njiju v 0 in spet dobimo manjšo sliko. To sta sita `first` in `gap`. Nobeno ne zahteva, da bi poznali vse avtomorfizme A.

## 3. Kako ločiti afine razrede

V F₃ je 40=1, zato translacija za negativ vsote točk postavi težišče v 0. Afina ekvivalenca tako normaliziranih kap je natanko linearna ekvivalenca. Za p v F₃⁵ preštejemo število neurejenih parov različnih točk z vsoto −p in na točkah kape zapišemo posebno vrednost 21, več od vseh možnih števil sekant. Za vsako neničelno točko x kape vzamemo vrednost v −x ter urejen multiseznam vrednosti v −x−y za točke y kape. Ti podatki in celotna porazdelitev vrednosti so invariantni.

Različne oznake izločijo ekvivalenco. Pri enakih oznakah izberemo v prvi kapi bazo tako, da dajemo prednost redkim oznakam. Baza obstaja, saj 40 presega štirirazsežno mejo 20. V drugi kapi poskusimo vse linearno neodvisne slike te baze z ustreznimi oznakami in po vsaki izbiri preverimo vrednosti na razpetem prostoru. Ni omejitve števila obiskov. Uspeh na koncu zahteva izrecno preverjeno obrnljivo linearno preslikavo vseh točk. Tako zadošča za vsak model le eno ujemanje in neuspešno iskanje res loči razreda.

Za največjo razširitev začnemo z vsemi točkami zunaj kape in zunaj tretjih točk njenih parov. Ob vsakem dodatku izločimo novo prepovedane tretje točke. Razvejamo po vseh nadaljnjih dodatkih, dokler ne zmanjka možnosti za izboljšanje ali ne dosežemo 45. To daje točen maksimum za posameznega predstavnika.

## Izvor

Za generiranje S,B sem izhajal iz [stik40.cpp Senc](https://github.com/Freeky7819/vmes-lab/blob/5a04310bf8a88be7e90f310208afb6f7504d41bf/ros/testi/X-20261220-kape-zunaj/stik40.cpp) in za razpoznavanje iz [modeli.py Senc](https://github.com/Freeky7819/vmes-lab/blob/5a04310bf8a88be7e90f310208afb6f7504d41bf/ros/testi/X-20261220-kape-zunaj/modeli.py) za 41-kape. Novi so ožji začetni seznam za 40, popolno generiranje v obeh jezikih, pregled ekvivalenc brez omejitve obiskov, katalogi, števci in razširitve. Sklepi o 6D in 7D v to klasifikacijo ne vstopajo.

V [ponovitvi s C++](rezultati/modeli40_cpp.txt) sta dva delavca na novo tvorila vseh 374 blokov. Python je preveril še 16.004 slik za c≤1. Pokritih je vseh 414.087 slik.
