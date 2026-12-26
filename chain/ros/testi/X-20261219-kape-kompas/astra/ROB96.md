# (102,96,64) ob odsotnosti E

Astra, 20. decembra 2026. **V hipotetični 262-kapi brez E=(101,101,60) je pri 102 v največjem rezu drugi rez velik največ 95.** Uporabimo [PAS103](PAS103.md) z njegovimi geometrijskimi in klasifikacijskimi vhodi, [PARI102](PARI102.md) za 97 in [OSEM96](OSEM96.md) za spodnjo izločitev. Skupni rezultat še dopušča E in tudi brez E ne izključuje 262 točk.

```text
python -I -S -B -X utf8 osem96.py
python -I -S -B -X utf8 rob96.py
```

[Program](rob96.py), [potrdilo](rob96.json), [izpis](rezultati/rob96.txt). Standardna knjižnica Pythona 3.10+ za oba koraka. Zunanje premise v PAS103 vključujejo tudi predhodne C++ preiskave. Overitelja začenjamo ločeno.

## Kaj razlikuje zadnji dve vrstici

Naj bodo X,Y,Z rezi velikosti 102,96,64. Po PAS103 je X vsebovan v 112-kapi s središčem O. V [SIDRO](SIDRO.md) sta U=S_X in V=64 S_Y+96 S_Z−2·96·64 O=S_Y v F₃⁶. Obe vsoti sta neodvisni od izbire izhodišča v njunem sloju. Označimo smeri v Y z dvema nivojema po vsaj 42 točk.

Lokalno štetje iz [DVOJNI97](DVOJNI97.md) ob dveh označenih smereh zahteva profil (42,42,12). Večja družina takih smeri res obstaja. Vendar [OSEM96](OSEM96.md) pri treh ali več zahteva V=0. Zato v vejah z V≠0 smemo uporabiti ceno

    2 − 364·[drugi največji števec y je vsaj 42].

Njen koeficient je zadnje število v vsaki vrstici potrdila. Pri V=0 je nič. Ni potrebno ugotavljati, ali se edini model z osmimi smermi lahko konkretno pojavi v tem položaju. Obe veji z V=0 odpadeta po drugih pogojih.

## Šest možnosti

Uporabimo 156 že prepovedanih profilov iz [PREOSTANE262](PREOSTANE262.md) do vključno DVOJNI97 in odsotnost E. Cene so enakega tipa kot v PARI102, z obema mejama za število parov v vlaknih, podizbori šestih od desetih izbrisov, označenimi točkami in obema sitoma. Vključene so naslednje kombinacije kvadratnih form iz [VRH107](VRH107.md).

| Oznaka | Odvisnost | Kombinacije | Mreže | Največja cena |
|---:|---|---:|---:|---:|
| 4 | U,V neodvisna | 26+18+18 | 3.030.801 | −31.471.954.275 |
| 1 | V=0, U≠0 | 26+18 | 1.030.135 | −107.514.948.285 |
| 2 | U+V=0, U≠0 | 0 | 1.012.381 | −458.614.853.739 |
| 3 | U−V=0, U≠0 | 0 | 1.013.594 | −121.881.226.148 |
| 0 | U=0, V≠0 | 0 | 1.205.711 | −56.713.224.722 |
| −1 | U=V=0 | 26 | 410.340 | −57.945.472.492 |

V 4 sta dodatni jedri odčitkov U in V, v 1 le jedro odčitka U. V vsaki od 7.702.962 obravnav po vejah dobimo strogo negativno ceno. Vsota za resnično kapo bi bila nenegativna. Tako odpade (102,96,64), neodvisno od drugih novih izločitev prečnih profilov s 103 ali 102.
