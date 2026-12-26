# Izključitev (103,97,62) z dvema smerema znotraj iste 97-kape

20. decembra 2026. **Pri 262 točkah ob vhodih [JEDRO97](JEDRO97.md) in [PLAST94](PLAST94.md) se profil (103,97,62) ne pojavi v nobeni smeri.** Na spremenjenem seznamu je s tem a≤101. Preostalih osem profilov našteva [pregled](PREOSTANE262.md). To ni trditev o vseh profilih zunaj seznama.

```text
python -I -S -B -X utf8 dvojni97.py
```

[Program](dvojni97.py), [potrdilo](dvojni97.json), [izpis](rezultati/dvojni97.txt). Uporabljamo le standardno knjižnico Pythona 3.10+ ter predhodne vhode. Iz obeh predhodnih izračunov potrebujemo neodvisnost U,V in 155 prepovedi v prečnih smereh.

## Geometrijska lema v šestih dimenzijah

Naj bo Y poljubna 97-kapa. Imenujmo smer označeno, če ima dva vzporedna nivoja 42+. Sestavimo unijo obeh velikih nivojev. Pri dveh različnih označenih smereh naj bosta velikosti unij s in t.

**Velja s+t≤169.** Vsak od dveh velikih nivojev prve smeri je 5-kapa velikosti od 42 do 45. Druga smer ga prereže v tri vzporedne 4-kape. Iz [MEJA](MEJA.md) in [DOPOLNITEV](DOPOLNITEV.md) je vsota dveh največjih velikosti največ 36. To velja tudi za izjemno 42-kapo Δ. Funkcija `geometry` za vsako velikost ponovi maksimum po `meja.fits5`. Zato ima presek obeh unij največ 2·36=72 točk. Njuna unija je vsebovana v Y in ima največ 97 točk.

Ker je vsaka od s,t vsaj 84, sta dovoljeni le dvojici velikosti 84 in 84 ali 84 in 85, do vrstnega reda. Pri vsaj dveh označenih smereh je torej vsaka tipa (42,42,13) ali (43,42,12), druga vrsta pa se pojavi največ enkrat. To je omejitev glede na **isto** Y. Projekciji dveh različnih 97-kap bi lahko vsaka zase dopuščali večji par.

## Dve celoštevilski ceni

Naj bo m število označenih smeri v Y. Štejemo jih po vseh 364 prečnih funkcionalih. Obe ceni uporabljata lemo o projekciji iz [JEDRO97](JEDRO97.md) za vektorje iz U,V,U+V,U−V. Vsi so zaradi neodvisnosti neničelni. Pri posamezni ceni zadoščajo tisti z neničelno utežjo. Kondicioniranje temelji na globalnem m, zato ga za vsak pogled ne izbiramo znova.

| Veja | Pogoji in dodatna cena na eni mreži | Mreže | Največ |
|---|---|---:|---:|
| m≤3 | 3−364·[smer Y je označena] | 2.471.812 | −7.500.356 |
| m≥4 | Ohranimo le dovoljena tipa označenih smeri. Cena je 1−364·[smer Y je tipa (43,42,12)]. | 2.469.567 | −1.659.132 |

Dodatka imata v ustrezni veji nenegativno vsoto. Druge cene, 26 kombinacij form, 27 označenih točk, histogrami izbrisov in lokalni filtri so iz [JEDRO97](JEDRO97.md). Po vseh pregledih ima vsaka dopustna mreža strogo negativno ceno. Vsota za resnično kapo bi bila nenegativna. Obe možnosti sta izključeni, brez predpostavke o tem, ali je 97-kapa blizu kake 112-kape.

Mejo med vejama smo v iskanju izbrali po odzivu cen. Geometrijska lema velja že od dveh smeri. Za prvi del dokaza bi bilo mogoče izpustiti ločeno izločitev m=0 pri oznaki 4 v JEDRO97. Zanjo zadostuje prva vrstica tabele. Iskanje je preizkusilo tudi prečne histograme posameznih velikih profilov in nekatere kombinacije form na podprostorih. Teh dodatnih poskusov ni treba predpostaviti.
