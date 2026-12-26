# Zgornji rob v vseh smereh

20. decembra 2026. Nadaljevanje [VEZ98](VEZ98.md) pri hipotetični 262-kapi. **V vsaki njeni smeri** z velikostmi a≥b≥c so izključeni še naslednji pari.

* Pri a od 108 do 112 in b med 92 in 94 je takih profilov 15.
* Pri a=107 in b=93 ali 94 sta še dva.

```text
python -I -S -B -X utf8 plast94.py
```

[Program](plast94.py), [potrdilo](plast94.json), [izpis](rezultati/plast94.txt). Po [VEZ98](VEZ98.md) smemo že na začetku izločiti 138 profilov. 17 dodatnih izločamo po padajočem leksikografskem vrstnem redu, ob prepovedi vsakega od prej izločenih. Pri vseh je X po P102 in PRESEK v celoti vsebovan v 112-kapi. Za Y ne privzamemo dodatnih omejitev. Veljajo isti vhodi kot v [NEKRIT262](NEKRIT262.md). Uporabimo [vrh263.branch](vrh263.py) s prečnim pragom 102 in obema filtroma. Pri zadnji ceni dodamo še meritve na devetih afinih točkah iz [OBE263](OBE263.md). Kataloga izbrisov ne potrebujemo.

Pregled zajame 8.588.464 mrež. Največja celoštevilska cena je −595.018. Preverimo tudi posledice za vse profile pri 262 točkah. Izhajamo iz 155 prepovedi z ozirom na vse smeri, ne le na prvo.

| Če je a vsaj | Potem je b največ |
|---:|---:|
| 104 | 94 |
| 106 | 93 |
| 107 | 92 |
| 108 | 91 |

Vse štiri posledice veljajo tudi pri več kot 262 točkah. Če bi katera odpovedala, bi iz dveh vzporednih nivojev obdržali zahtevani spodnji meji za a in b. Njuna vsota je manjša od 262, zato lahko do 262 dopolnimo z drugimi točkami prvotne kape. Z urejanjem velikosti obe zahtevani meji ostaneta doseženi.
