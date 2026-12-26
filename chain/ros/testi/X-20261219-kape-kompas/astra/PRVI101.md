# Prva smer s 101 točko zahteva oddaljeni rez

20. decembra 2026. **Če je v hipotetični 262-kapi leksikografsko največji prisotni profil s prilagojenega seznama G ali L, mora imeti njegov največji rez X z vsako 112-kapo v svoji hiperravnini največ 83 skupnih točk.** Prejšnja primera E in F imata to lastnost že po [MESANI101](MESANI101.md) in [POGOJ100](POGOJ100.md). Pri E sta oddaljena oba velika reza.

Uporabljam oznake E=(101,101,60), F=(101,100,61), G=(101,99,62), L=(101,98,63). Pri drugih velikostih kape so bile črke uporabljene drugače. Ločeno od dokaza tega dokumenta [PRVI_H Senc](https://github.com/Freeky7819/vmes-lab/blob/e004c80fc93aa21c210386aedb26ef944d9e5ed2/ros/testi/X-20261220-kape-skupna-forma/PRVI_H.md) skupaj z [ROB262](https://github.com/Freeky7819/vmes-lab/blob/131742cf73e7647d8d0ae796471064dc813ebbe5/ros/testi/X-20261220-kape-isti-dvig/ROB262.md) in [PREOSTANE262](PREOSTANE262.md) omeji prvo smer na te štiri profile. Dodatni premisi Senc vključujeta tudi njuno geometrijsko preverjanje DVA_PARA.

## Ponovitev

```text
python -I -S -B -X utf8 prvi101.py
```

[Program](prvi101.py), [potrdilo](prvi101.json), [izpis](rezultati/prvi101.txt). Veljajo predhodni izreki in geometrijski vhodi po [pregledu](PREOSTANE262.md) do vključno DVOJNI97. Iz [pas85.py](pas85.py) uvozimo zgolj sestavo prejšnjih 156 prepovedi. Nobena nova prepoved iz PAS85 ni potrebna. Python 3.10+ s standardno knjižnico.

## Kaj zahteva vsak od devetih primerov

Pri velikostih 101 in 99 po [PRESEK](PRESEK.md) ločimo podmnožico neke 112-kape (M), natanko eno zunanjo točko (B ali B0 z neoznačenim središčem) in oddaljeni primer (D). Pri velikosti 98 uporabljamo samo M in poljubno kapo A. Mreže, oba filtra in cene so iz [VRH263](VRH263.md). Pri X v M seštejemo po vseh izbirah šestih izmed enajstih izbrisov in upoštevamo še [SIDRO](SIDRO.md). Pri X v B je vsota cene preverjena na vseh 36.253 histogramih iz [SREDINA101](ISTI_OBJEKT.md).

| Profil | Vrsti X in Y | Katere dodatne smeri morajo manjkati |
|---|---|---|
| G | M,M in M,B0 | nobene |
| G | B,M in B,B0 in B,D | nobene |
| L | B,M | nobene |
| G | M,D | E |
| L | M,A | E in F |
| L | B,A | E |

Pri vseh devetih je največja cena mreže strogo negativna. Skupaj je 32.330.860 pregledov po vejah, največ −43.771.607.991. Pri pravih rezih bi bila vsota po 364 smereh nenegativna. V vejah z A je dovoljeno vse, kar smo dovolili pri M, zato lahko zadnjo presojo naredimo neodvisno od šeste.

**Tudi kadar smer ni prva**, je pri G z bližnjim X edina možnost M,D in nujna je prisotnost E. Pri L z bližnjim X mora obstajati E ali F. Če je X v B, mora obstajati E in Y ni vsebovan v 112-kapi. Pri prvi G oziroma L manjkajo zahtevani večji profili, zato morata biti njuna X oddaljena. Pogoj za vsak pojav G je dodatno obravnavan v [SEST99](SEST99.md).
