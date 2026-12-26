# Katere 16-kape nastopijo kot rezi 40-kap

**Izrek ob pokritju [MODELI40](MODELI40.md).** Med 748 afinimi razredi 16-kap v F₃⁴ jih natanko 744 nastopi kot celoten presek neke 40-kape v F₃⁵ z afino hiperravnino. Pri vsaki od preostalih štirih je največja možna velikost kape s tem točnim presekom **39**. Pri 39 točkah nastopi vseh 748 razredov.

Vrstni red predstavnikov določa [poravnave40.json](poravnave40.json). Vsak par šestnajstiških števk pomeni eno točko v kodiranju x₀+3x₁+9x₂+27x₃.

| Indeks | Izjemni presek | Dosežen profil |
|---:|---|---|
|322|`00010304090a0c0e1b1c1e24292a2c35`|(17,16,6)|
|417|`00010304090a0c0e1b1c1e26282f333a`|(17,16,6)|
|659|`00010304090a0e11171b1c1e20242728`|(17,16,6)|
|720|`00010304090a0e111b1c1e24262a3145`|(17,16,6)|

## Ponovitev

    python -I -S -B -X utf8 stirje16.py

[Overitelj](stirje16.py), [dopolnitve](stirje16.json) in [izpis vseh štirih 39-kap](rezultati/stirje16.txt). Overitelj uporablja standardno knjižnico in sam ponovi [PORAVNAVE40](PORAVNAVE40.md) do vključno preverbe vseh 517.127 preslikav. Klasifikacijo 40-kap je treba preveriti ločeno s celotnim ukazom iz MODELI40.

## Zakaj je razredov ravno 748

Klasifikacija je različica [stik16.classes16 Senc](https://github.com/Freeky7819/vmes-lab/blob/5a04310bf8a88be7e90f310208afb6f7504d41bf/ros/testi/X-20261220-kape-zunaj/stik16.py). Tu zadostuje šest profilov namesto sedmih.

Za profil (a,b,c) in n=16 vzamemo v=a²+b²+c²−ab−bc−ca ter h=(3a−n)(3b−n)(3c−n). Po štetju parov in trojic iz [MEJA](MEJA.md) je povprečje h−4v po 40 smereh −122. Edini profil z vrednostjo natanko −122 je (7,6,3). Če bi bil tak vsak profil, bi bilo na nivoju težišča v vsaki smeri sedem točk, saj 16≡1 po modulu tri in sta 6 in 3 deljiva s 3. Toda vsota meritev skozi težišče je 13·16 ali 13·16+27 glede na pripadnost težišča kapi. Nobena vrednost ni 40·7. Obstaja torej smer s h−4v strogo pod povprečjem.

V takšni smeri so za tri nivoje s≥t≥r možne le naslednje velikosti. Število slik je izpis dejanskega naštevanja pred primerjavo s predlogami.

| (s,t,r) | Slike |
|---|---:|
|(9,7,0)|4.680|
|(9,6,1)|5.826|
|(8,8,0)|7.020|
|(8,7,1)|18.180|
|(8,6,2)|21.644|
|(7,7,2)|14.685|

V F₃³ s preprostim razvejanjem dobimo vse kape od 6 do 9 točk do translacij. Na prvem nivoju zadoščajo predstavniki po linearnih zamenjavah iz [lice18.orbits](lice18.py). Na drugem obdržimo vse translacijske razrede. Prva dva premika sta neodvisna zaradi striga. Na tretjem izberemo 0, 1 ali 2 točki iz komplementa negativne vsote prvih dveh množic. Vsi primeri so tako pokriti. Za vsako od 72.035 slik najdemo afino preslikavo na eno od predlog in za vsako predlogo vsaj eno sliko. Različnost predlog je že preverjena v PORAVNAVE40.

## Zgornji in spodnji del

Pri štirih navedenih predlogah ni nobene pojavitve v izčrpnem pregledu rezov 40-kap. Tudi večja kapa z natanko takim presekom ne obstaja, saj bi jo z izbrisi zunaj hiperravnine zmanjšali na 40. [Štiri priče](stirje16.json) podajo preostalih 23 točk 39-kape za vsak izjemni presek. Program neposredno pregleda vse pare in velikosti nivojev. Pri ostalih 744 predstavnikih lahko izbrišemo eno zunanjo točko iz ustrezne 40-kape.

Nova v tem poskusu sta povezava s celotnim seznamom rezov 40-kap in določitev štirih izjem z največjo razširitvijo. Razvrstitev na 748 razredov je prevzeta in tukaj še enkrat izpeljana. Primerjava prvenstva z literaturo ni bila opravljena.
