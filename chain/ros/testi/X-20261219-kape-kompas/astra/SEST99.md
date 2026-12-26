# Šest smeri z dvema 41-kapama pri (101,99,62)

20. decembra 2026. **Ob vhodih [PRVI101](PRVI101.md) bi bližnji rez X pri kateremkoli pojavu G=(101,99,62) zahteval v Y vsaj šest smeri (41,41,17).** Pri tem bi bil Y oddaljen. [DVA_PARA Senc](https://github.com/Freeky7819/vmes-lab/blob/131742cf73e7647d8d0ae796471064dc813ebbe5/ros/testi/X-20261220-kape-isti-dvig/DVA_PARA.md) dopušča največ eno. Tako ob tem dodatnem vhodu **pri vsakem pojavu G velja oddaljenost X**. Tega lahko uporabimo tudi na prečnih smereh ob prisotnosti E in F.

## Vhodi in ukaz

```text
python -I -S -B -X utf8 sest99.py
```

[Program](sest99.py), [potrdilo](sest99.json), [izpis](rezultati/sest99.txt). Pri 262 točkah uporabimo 156 prepovedi iz [DVOJNI97](DVOJNI97.md) skupaj s predhodnimi vhodi in prvih pet izločitev iz PRVI101. Dodatnih 40 prepovedi iz PAS85 tu ni treba uporabiti. Šest je spodnja meja iz tega izračuna v Pythonu 3.10+ s standardno knjižnico. Za protislovje posebej potrebujemo DVA_PARA s tam navedenimi programi tudi z NumPy in Numba. Ti imajo lastne geometrijske in klasifikacijske vhode. Dokaz šestih smeri njihove zgornje meje ne uporabi.

## Dokaz

X je podmnožica 112-kape s središčem O, Y je oddaljena 99-kapa. V X uporabimo 11 izbrisov s podizbori 6, v Y pogoj o največ enem nivoju z vsaj 42 točkami po OD98. Uporabimo oba filtra in osnovne cene iz [VRH263](VRH263.md), 27 točk iz [SIDRO](SIDRO.md) in razcep po vektorjih U in V iz [JEDRO97](JEDRO97.md). Konvencija za V je enaka kot pri drugih profilih, zato je tu V=62 S_Y v skupnem smernem prostoru nad F₃. To je dobro določeno, saj 99 izgine modulo tri. U=S_X−101 O. Z oznakami −1,0,1,2,3,4 pokrijemo vse možnosti od dveh ničelnih vektorjev do neodvisnosti.

Za vsak W, ki je po oznaki neničeln in ga izbere funkcija `rank`, na vsaki od treh vrstic p velikosti n dodamo znano ceno

    L E(p) − n(243−n)/2 − n(L−121),   L = 364·[odčitek W je 0].

Po JEDRO97 je njeno povprečje 243-krat število združenih parov v projekciji vzdolž W. Niso potrebne ocene od zgoraj. Pri neodvisnosti med drugim uporabimo smer iz vsote X tudi za vrstice Z. Ne potrebujemo nobene meje za rang kvadratne forme.

Predpostavimo, da se v Y profil (41,41,17) pojavi v največ petih smereh. Za vsak pogled s trojico y smemo uporabiti dodatno ceno

    5 − 364·[dva od treh členov y sta 41].

Po vseh 364 smereh ima nenegativno vsoto. Preverimo šest cen. Med 8.018.194 pregledi mrež po vejah je največja vrednost −1.324.595.252. Pri vsaki oznaki je torej vsaka mreža strogo negativna, njena vsota po resnični kapi pa bi bila nenegativna. To dokazuje prvi sklep. Že neodvisna zgornja meja pet bi zadoščala namesto DVA_PARA.

## Kako je bila izbrana meritev

V prvem linearnem modelu so nekatere priče pri G uporabile isti profil (41,41,17) v številnih smereh. To je mogoče v tabeli lokalnih profilov. Geometrijski vhod Senc pa primerja dve taki smeri istega Y. Pri vnovičnem iskanju z omejitvijo na eno smer smo dobili cene z rezervo. Po dvigu praga na pet smo nad vsemi mrežami ponovili celoštevilsko preverbo. Teh dveh pilotskih nastavitev ne štejemo za ločeni potrditvi.
