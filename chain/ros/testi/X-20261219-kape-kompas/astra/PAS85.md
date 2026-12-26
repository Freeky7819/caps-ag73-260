# Še 40 prepovedi v poljubni smeri 262-kape

20. decembra 2026. **Ob vhodih [PREOSTANE262](PREOSTANE262.md) odpade še 40 profilov zunaj prilagojenega seznama C.** Skupaj je 196 prepovedi, ki veljajo tudi pri prečnih smereh. Število preostalih možnosti iz C se s tem korakom ne spremeni.

```text
python -I -S -B -X utf8 pas85.py
```

[Program](pas85.py), [potrdilo](pas85.json), [izpis](rezultati/pas85.txt). Python 3.10+ s standardno knjižnico in že utemeljenimi klasifikacijskimi ter geometrijskimi vhodi. Po korakih do [DVOJNI97](DVOJNI97.md) imamo 156 prepovedi. Pri tem koraku ne potrebujemo POGOJ100 ali rezultatov o prvih smereh Senc.

| Največji nivo a | Nova izločitev za b | Preostane b največ |
|---:|---|---:|
| 112 | 85 do 91 | 84 |
| 111 | 83 do 91 | 82 |
| 110 | 83 do 91 | 82 |
| 109 | 85 do 91 | 84 |
| 108 | 86 do 91 | 85 |
| 107 | 92 | 91 |
| 106 | brez spremembe | 93 |
| 105 | 94 | 93 |

To so pogoji pri **točni** vrednosti a. Iz tabele sledi tudi, da za vsako a≥108 velja b≤85. Zato pri 262 v nobeni smeri z a≥108 ne more biti b≥86. Pri več kot 262 točkah bi lahko ohranili vsaj 108 in 86 točk v teh dveh nivojih in nato obdržali še 68 poljubnih drugih točk. Tako se zadnja prepoved prenese tudi tja.

## Dokaz

Uredimo profile po padajočem leksikografskem vrstnem redu. Pri vseh novih primerih je a≥105, zato je po P102 in PRESEK celoten prvi rez X vsebovan v 112-kapi. Preostala reza pustimo prosta. Za vsak primer uporabimo [vrh263.branch](vrh263.py) s prečnim pragom 102 in obema geometrijskima filtroma iz [VRH263](VRH263.md). Med prečnimi pogledi prepovemo tudi predhodno izločene profile iz tabele. Na vrhu zadostujejo osnovni momenti in cene izbrisov, pri nekaterih vrsticah uporabimo še [27 točk](SIDRO.md), pri zadnji tudi [podizbore izbrisov](VRH265.md). Pri vsakem primeru je izpisano število mrež izračunano znova.

Skupaj je bilo 19.122.402 pregledov mrež. Največja celoštevilska cena je −5.878.600.494, torej je vsaka strogo negativna. Pri resničnem rezu bi morala imeti nenegativno vsoto po 364 smereh. S tem je vsak korak dopusten za naslednji primer.

Pri iskanju sem šel v vsaki vrstici od večjega b proti manjšemu in ustavil posamezno vrstico ob prvi neuspešni ločitvi. Iz tega ne sledi dosegljivost naslednjega profila. V ločenem preizkusu se je tudi (105,94,63) zaprl že s 156 prepovedmi. V tabeli ga zaradi enotne ponovitve računam zadnjega.
