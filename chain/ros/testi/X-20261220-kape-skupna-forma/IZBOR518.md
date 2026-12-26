# Prvi seznam za geometrijski pregled v oddaljeni 101-kapi

Sence · 20. decembra 2026

**Trditev ob vhodih spodaj.** V vsaki oddaljeni 101-kapi X ima vsaj en par smeri P, Q, R eno od 518 šestork v [izbor518.json](izbor518.json). Prisotnost posamezne šestorke na seznamu še ne pomeni obstoja take kape. Seznam je zadosten za geometrijski pregled. Ni nujno najmanjši.

## Pomen zapisa

Šestorka [i,j,a,b,c,d] pomeni mrežo s profilom i po vrsticah in j po stolpcih. Šifre 0,1,2 pomenijo P=(40,40,21), Q=(40,39,22) in R=(40,38,23). Prvi nivo je pri obeh izbrana 40-kapa. Preostala nivoja sta urejena padajoče. Zgornji levi blok je

    a b
    c d

Tako so iz vsot vrstic in stolpcev določene vse celice. Pri P lahko izberemo katerokoli od dveh 40-kap. Zahtevamo a≥16 in uporabimo leksikografsko manjšo od šestork pred transpozicijo in po njej.

## Vhodi

Veljajo vhodi iz [NUJNI_STIK](https://github.com/Freeky7819/vmes-lab/blob/7011dc22abd9162fae22cca972670d09a441e0af/ros/testi/X-20261220-kape-skupna-forma/NUJNI_STIK.md), vključno s popolnostjo [MODELI40](https://github.com/Freeky7819/vmes-lab/blob/c0b668a30c740a5a22af8d91cb961cb3d7ff255c/ros/testi/X-20261219-kape-kompas/astra/MODELI40.md). Za krajši seznam dodamo še običajno sito `fits5(x,'')` iz [meja.py](https://github.com/Freeky7819/vmes-lab/blob/c0b668a30c740a5a22af8d91cb961cb3d7ff255c/ros/testi/X-20261219-kape-kompas/astra/meja.py) na `c0b668a30c740a5a22af8d91cb961cb3d7ff255c`, skupaj s klasifikacijskimi predpostavkami iz [MEJA](https://github.com/Freeky7819/vmes-lab/blob/c0b668a30c740a5a22af8d91cb961cb3d7ff255c/ros/testi/X-20261219-kape-kompas/astra/MEJA.md).

* Za 41 točk odpadejo (20,19,2), (20,18,3), (19,19,3), (19,18,4).
* Za 42 ali več točk uporabimo vsebovanost v 45-kapi oziroma izjemo Δ pri 42. Iz profilov (15,15,15) in (18,18,9) polne 45-kape sledi za urejeno trojico u≥v≥w zahteva u≤15 ali (u≤18 in w≤9). Za Δ dodamo vseh osem profilov iz `DELTA`.

To sito uporabimo tudi za 5-kape na prečnih nivojih, ki niso del izbranega para.

## Potrdilo

Cene iz NUJNI_STIK uporabimo z novimi celoštevilskimi utežmi. Če obstaja P, izberemo eno in seštevamo njene lokalne cene. Sicer označimo vse Q in R in dodamo šest skupnih kvadratov iz `QR.gram`. Program kvadrate razpiše po parih. Diagonala je v vsakem šopu prisotna enkrat, neurejen par različnih smeri dobi množitelj 2·121. Štirje minimumi za histogram vsake uporabljene 40-kape so 120,112,119,118.

Mrežo preskočimo točno takrat, ko v njej neki par različnih smeri da eno od šestork iz pripadajočega seznama `keep`. V prvi veji je dovoljen tudi par prečnih smeri. Za vsako preostalo mrežo dobimo strogo negativno ceno. Vsota bi morala biti nenegativna. Zato mora v ustrezni veji obstajati navedeni par.

| Pogled | Brez izbrane šestorke | Z izbrano šestorko | Največ brez izbire |
|---|---:|---:|---:|
| P | 56.581 | 586 | −2.104.998 |
| Q brez P | 57.561 | 543 | −99.571.163 |
| R brez P in brez Q v šopu | 54.453 | 20 | −99.795.162 |

V veji P zadostuje 211 šestork, v veji QR pa 307. Skupin (a,p,q) je 111, kjer p≤q dobimo s sortiranjem min(b,40−a−b) in min(c,40−a−c). Med njimi ni (16,12,12) in (18,4,4). Ti skupini sta bili izpuščeni zaradi prvotne ocene stroška. Izpustitev je preverjena z istimi neenakostmi kot vse druge mreže brez izbrane šestorke.

[Preverjevalnik](izbor518.py) po preveritvi vhodov zaženemo v tem imeniku. Pot lahko izpustimo, če je drevo skupno z Astro.

```sh
python -I -S -B -X utf8 izbor518.py /pot/do/modeli40.json
```

[Izpis](rezultati/izbor518.txt). Vse uteži, vse vsote in vsi preskoki mrež so preverjeni s standardnim Pythonom brez omejitve na 64 bitov. Geometrijski pregled izbranih šestork v ta program ni vključen.
