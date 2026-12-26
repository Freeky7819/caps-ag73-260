# Dve šestorki QQ v najdražjih skupinah

**Sklep.** V [dokazu z istim vektorjem](ISTI_VEKTOR.md) lahko 361 šestork nadomestimo s [317 šestorkami](izbor317.json) v 70 skupinah. Izmed njih je 168 v veji P in 149 v veji brez P. Izbor je stroga podmnožica 361 v vsaki veji. Trditev, vsi vhodi in dokaz so enaki, vključno z nujno popolnostjo 6.326 afinih predstavnikov v MODELI40. Izbor 317 ima svoje neodvisne uteži. Prejšnjih izborov ni treba preverjati.

| Začetna smer | Brez izbrane šestorke | Z izbrano šestorko | Največ brez izbire |
|---|---:|---:|---:|
| P | 56.683 | 484 | −1.955.310 |
| Q brez P | 57.829 | 275 | −1.350.437 |
| R brez P in brez Q v šopu | 54.464 | 9 | −1.375.108 |

Na vseh 1.537.218 označenih modelih so minimumi štirih tabel 29, 42, 0 in 114. Ničla zadošča, ker je cena na vsaki mreži brez izbrane šestorke strogo negativna. V veji QR uporabimo šest kvadratov. V skupinah (17,8,8), (17,8,9), (17,9,9) skupaj ostaneta zgolj dve šestorki, obe iz QR in obe z dvema smerema Q.

| Šestorka | Mreža po vrsticah | Presek manjših nivojev |
|---|---|---:|
| (1,1,17,15,15,15) | (17,15,8), (15,15,9), (8,9,5) | 5 |
| (1,1,17,14,15,15) | (17,14,9), (15,15,9), (8,10,4) | 4 |

V skupinah (18,7,7), (18,7,8), (18,8,8), (18,8,9), (18,6,8), (18,11,11) in (18,6,9) ni nobene. To je trditev o zadostnem seznamu za preverbo. Izpuščeni stiki so v dokazu dovoljeni in so obravnavani v mrežah brez izbire, razen če isti šop vsebuje tudi izbrano šestorko.

Iz tega imenika zaženemo [program](isti_vektor.py) s standardno knjižnico Pythona 3.10+.

```sh
python -I -S -B -X utf8 isti_vektor.py /pot/do/modeli40.json izbor317.json
```

[Izpis](rezultati/izbor317.txt). Zadnji del za geometrijsko izključitev stikov je ločen od te preverbe.
