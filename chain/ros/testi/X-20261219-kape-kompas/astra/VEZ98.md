# Trije izločeni profili pri 262 točkah

20. decembra 2026. **Ob vhodih [STIRI103](STIRI103.md), [ROB104](ROB104.md) in [PRESEK98](PRESEK98.md) se v nobeni smeri ne pojavi (102,98,62).** Poleg tega sta prepovedana (104,95,63) in (106,94,62) zunaj prilagojenega seznama. Od prvotnih 132 kandidatov za prvo smer jih ostane devet. Vsi uporabljeni klasifikacijski in geometrijski vhodi so opisani v [VERIGA262](VERIGA262.md). Delo pri 262 točkah je ločeno od zamrznjene poti za izključitev 263.

```text
python -I -S -B -X utf8 vez98.py
```

[Program](vez98.py), [potrdilo](vez98.json), [izpis](rezultati/vez98.txt). Standardna knjižnica Pythona 3.10+, 24 vej, 24.427.952 mrež po vejah, največ −766.267. Skupni program `previous` preveri unijo 135 že prepovedanih profilov. Nobena od treh novih izločitev ne uporabi katere od drugih dveh.

## Izbira meritev v 98-rezu

Pri (102,98,62) uporabimo [OBA103](OBA103.md). X je vsebovan v 112-kapi. Y ni vsebovan v nobeni. Razcepimo ga glede na presek vsaj 84 z morebitno 112-kapo. Za vsak primer preverimo vseh šest oznak U,V iz [SIDRO](SIDRO.md). Dovoljene mreže, obe siti, podizbori šestih izbrisov, 27 točk in kvadratne forme so iz [VRH263](VRH263.md), [VRH107](VRH107.md) in [STIRI103](STIRI103.md). Pri 102 je prva velikost deljiva s 3. V primeru U≠0 zato dodatno uporabimo formo na jedru njegove ocene, kot je utemeljeno v [VRH262](VRH262.md).

**Oddaljeni Y.** Po [OD98 §5](https://github.com/Freeky7819/vmes-lab/blob/5a04310bf8a88be7e90f310208afb6f7504d41bf/ros/testi/X-20261220-kape-zunaj/OD98.md) ima po vseh smereh največ en nivo velikosti vsaj 42. Zato ima cena 1−364·[max y≥42] nenegativno vsoto.

**Bližnji Y.** Po PRESEK98 je Y dobljen iz 112-kape z največ dvema dodatkoma in do 16 izbrisi. Za vsako smer starša označimo za posebno tisto z velikostmi (22,45,45). Takih je natanko 56. Druge imajo velikosti (40,36,36). Iz [popolnosti pri Sencah](https://github.com/Freeky7819/vmes-lab/blob/5a04310bf8a88be7e90f310208afb6f7504d41bf/ros/testi/X-20261220-kape-isti-dvig/popolni.py) vzamemo idejo za neposredno preveritev. Izračun v `complete` za vsakega od 1.092 nivojev prešteje unijo nivoja in tretjih točk vseh njegovih sekant. V vsakem primeru dobimo vso pripadajočo hiperravnino s 243 točkami. Če na kakem nivoju dodamo točko, moramo tam vsaj eno prvotno točko izbrisati.

* V vsaki posebni smeri je min y≤23. V navadni je max y≤42 že brez uporabe popolnosti velikega nivoja. To zadošča pri oznakah −1,0,1,2.
* Pri neodvisnih U,V (oznaka 4) dodamo še 364·[min y≤23]−56. Neenakost je enostranska, ker lahko tudi navadna smer izpolni test.
* Pri U−V=0 in U≠0 (oznaka 3) dodamo isto ceno. V navadni smeri se lahko vsak nivo poveča za največ ena. Zato je max y≤41, srednja velikost je največ 37, najmanjša pa vsaj 36−16=20. Kandidat za posebno smer ostane dovoljen že pri min y≤23. Teh dveh vrstic ne ločujemo na podlagi neoznačene velikosti 22.

Vse mreže zadnje veje, 946.207 po filtrih, imajo ceno največ −6.858.799. Ključna dodatna meritev je omejitev na srednji in največji nivo hkrati. Pri obeh profilih zunaj seznama je X vsebovan po P102 in PRESEK. Y pustimo poljuben. Pri (104,95,63) je deljiva zadnja velikost, pri (106,94,62) nobena. Uporabimo enake kvadratne cene kot v [ROB104](ROB104.md).
