# Prvi K pri 261 točkah zahteva veliko 41-prerezov

**Pogojna posledica za naslednjo mejo.** V F₃⁷ predpostavimo 261-kapo z vsoto točk S=0. Naj bo K=(99,99,63) največji prisotni profil na seznamu C iz [MOD9_261](https://github.com/Freeky7819/vmes-lab/blob/c58c14bccb95a9b3dd5bd9bae3f733396e1c426d/ros/testi/X-20261219-kape-kompas/astra/MOD9_261.md). Tedaj v vseh smereh K velja naslednje.

1. Oba velika sloja sta oddaljena od vsake 112-kape, torej je njun presek z vsako največ 83.
2. V povprečju po vseh teh velikih slojih je število hiperravnin z natanko 41 točkami **strogo večje od 12**. Ob dodatnem vhodu [DVA_PARA](../X-20261220-kape-isti-dvig/DVA_PARA.md) je povprečje **strogo večje od 14**.
3. V nekem takem sloju obstajata dve 41-hiperravnini s skupno 4-celico velikosti od 16 do 20.

To je nujni pogoj. Za izključitev tega primera bi zadoščala izključitev opisanih presekov v oddaljeni 99-kapi. Preverba za 100 točk sama po sebi tega ne da. Izračun pri 261 točkah ni vhod v verigo za zgornjo mejo 261.

## Vhodi

Uporabimo a(4)≤20, a(5)≤45, a(6)≤112, OD98, PRESEK, izključitev oddaljene 101-kape, popolnost slojev Hillove kape in štetja pri bližnjem sloju iz [KRATEK_ROB](KRATEK_ROB.md) z istimi klasifikacijskimi ter računskimi vhodi kot v [receptu](VERIGA261_S.md). Zunanja pot od 101 do zgornje meje 261 za ta poskus ni potrebna. Za DD14 dodatno uporabimo lemo DVA_PARA o največ eni smeri z dvema 41-hiperravninama pri oddaljeni 99-kapi.

Ker je vsota točk nič, ima vsaka smer vse tri velikosti enake modulo 3. Med 507 padajočimi profili ostane 182 možnosti. Overitelj med njimi za C50 uporabi pogoj 1391V+20H<0 in preveri enakost s prvotnim kritičnim seznamom na teh profilih brez (105,96,60). Ta profil v prečnih smereh ostane dovoljen. Za obveznost prvega profila je na voljo Astrin MOD9_261. V tem koraku zadostuje sama predpostavka o prvem K. Števila njegovih pojavov ne predpisujemo.

## Preverba

Smer K določa tri vrstice x,y,z z vsotami 99,99,63. Vsak njen snop določi tri dodatne smeri. Pri vsaki mora biti profil dovoljen. Vsako prečno vrstico z vsaj 101 točko omejimo na podprofil (45,45,22) ali (40,36,36). Za izbrani pogled zadostuje preveriti

    x₁−x₂ + y₁−y₂ + z₁−z₂ = 0 mod 3.

To je vsota odčitkov po drugi koordinati. Prva ima vsoto nič že iz K, zato pogoj velja v vseh treh prečnih smereh. Generator `grids` uporablja iste simetrije kot v [PRAG](../X-20261220-kape-isti-dvig/PRAG.md). Pri zamenjavi prvih dveh slojev lahko edini bližnji sloj vedno postavimo na prvo mesto.

Sedem osnovnih členov s povprečjem nič in tri dodatne cene za N so enaki kot v [KRATEK_ROB](KRATEK_ROB.md). D zahteva drugi največji prerez do 41 in doda ceno 1−364[max q≥42]. Pri vseh utežeh, razen pri členih s povprečjem nič, preverimo nenegativnost. NN in ND dobita protislovje za vsako smer K posebej, zato pri DD v istem snopu smemo zahtevati DD za vse njegove poglede K.

Naj bo d(q) število komponent q, enakih 41. Pri DD12 dodamo za vsak veliki sloj

    12 − 364 d(q).

Če je povprečno število 41-hiperravnin po vseh teh slojih največ 12, je vsota teh členov nenegativna. Uteži za obe vrstici so enake in veljajo pri vseh pojavih K. Pri DD14 namesto 12 vzamemo 14 in dodamo 1−364[d(q)=2]. Ob DVA_PARA ima slednji izraz nenegativno vsoto že po snopih posamezne smeri.

Za vsak pogled e s profilom K v snopu L dodamo še

    W(e,L) = 63·198 + 364 Σ_{f∈L, f≠e, profil f=K} (261 |Z_e∩Z_f| − 63²).

Tu je Z_e mali sloj. Vsota po vseh takih parih e,L je 364·261 krat kvadrat norme vsote vektorjev 1_{Z_e}−(63/261)1. Kot v [KRATEK_H](KRATEK_H.md) po vseh pogledih istega snopa seštejemo celotno ceno. Vsak dejanski snop z vsaj enim K bi dal strogo negativno število, skupna vsota mora biti nenegativna. Obe povprečni zgornji predpostavki tako odpadeta.

## Presek

Že pri 13 izbranih hiperravninah s po 41 točkami ene 99-kape je skupaj 533 incidenc. Za število dᵢ teh hiperravnin skozi posamezno točko je vsota velikosti vseh parnih presekov Σᵢ binom(dᵢ,2). Najmanjša je pri čim bolj izenačenih dᵢ, torej vsaj 61·10+38·15=1180. Pri vseh presekih do 15 bi bila vsota največ 78·15=1170. Vsaj en par se torej seka v vsaj 16 točkah. Tak par je nevzporeden in njegova skupna 4-celica ima največ 20 točk.

Pri 15 hiperravninah spodnja meja naraste na 1611 proti 1575. Ker vsak par prispeva največ pet točk nad pragom 15, je tedaj **vsaj osem parov** s po vsaj 16 skupnimi točkami.

## Ponovitev

Iz tega imenika ob ohranjeni sosednji mapi `X-20261220-kape-isti-dvig`

```sh
python -I -S -B -X utf8 trinajst.py
```

[Program](trinajst.py) uporablja samo cela števila in standardno knjižnico. [Izpis](rezultati/trinajst.txt) za 1.164.938 mrež pred razcepom ima naslednje maksimume.

| Veja | Preverjene mreže | Največja cena |
|---|---:|---:|
| NN | 809.674 | −4.750.711 |
| ND | 949.547 | −174.406 |
| DD12 | 1.158.297 | −13.605.669 |
| DD14 | 1.158.297 | −676.770 |

Pri vsaki DD je 22.635 mrež z dvema in 117 s tremi pogledi K. Mreže iz različnih vej se lahko prekrivajo.
