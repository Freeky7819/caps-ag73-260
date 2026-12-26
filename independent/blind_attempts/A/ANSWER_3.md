Najprej preverim namig, da je S1 vedno kapa. Če ne drži, moram to upoštevati pri vsem nadaljnjem delu.

Iskanje brez dodatne simetrije je prepočasno. Ustavim ga in najprej s hitro hevristiko ocenim, kako velik je μ sploh lahko.

Pri k ≤ 4 je največja velikost 3, 4 oziroma 6. Primer k = 5 najprej preverim s ciljem 10: če ne najde nič, je μ ≤ 9.

μ = 9. Izčrpno iskanje po vseh afinih razsežnostih (k = 2…5) je trajalo nekaj milisekund. To neodvisno preverim še s Pythonom in pogledam strukturo največjih primerov.

Lokalno iskanje je našlo 12 različnih polnih 42-kap (in 1158 polnih 41-kap). Polne 42-kape preverim neodvisno in jih primerjam med seboj.

Najdenih je 161589 polnih 40-kap. Največji 2d + f pri d = 38 je tudi tu 85, spet empirično. Zberem kodo in surove izpise.

Pred začetkom nisem videl ničesar o tem problemu. **A1 ostaja NEODLOČENA:** velikost |D| = 40 sem v celoti dokazal, pri 39 in 38 pa ostane en ozek podprimer, za katerega imam samo empirične dokaze.

**Okoliščine seje.** Uporabil sem lupino Bash (Python 3 in g++) v oblačni delovni mapi in SendUserFile. Spletnega iskanja v tej seji nisem uporabil, ker sem imel razvrstitev že iz prejšnje. Tvojega računalnika, spomina, preteklih pogovorov, repozitorijev in podagentov nisem uporabil. Model je ves čas Opus 5.5, brez novega preklopa. Vsi navedeni teki so se končali; surovi izpisi so v `SUROVI_IZPISI_3.txt`.

## Opomba k namigu »S1 je kapa«

V splošnem S1 ni kapa. Pri Hillovi kapi M in smeri e = (0,0,0,0,0,1) je 20 premic z dvema točkama in |S1| = 72 > 45, S1 pa ima 240 kolinearnih trojic (`s1check.py`). Tri kolinearne slike so dovoljene, kadar se njihove višine vzdolž e ne seštejejo v 0. Zato nikjer ne predpostavljam, da je S1 kapa. Uporabljam le S1 ⊂ F(D), kar velja vedno. V podprimerih spodaj, kjer je F(D) kapa, to tudi dokažem.

## Dokazano

Kot doslej je f(D) število prostih točk: točk izven D, ki ne ležijo na nobeni sekanti D. Ostale oznake:
- Dva prosta z, z' sta **nezdružljiva**, če tretja točka njune premice leži v D; sicer sta **združljiva**, in tedaj je D ∪ {z, z'} kapa.
- **T(F)** je množica tretjih točk premic skozi pare točk iz F.

**Lema (μ = 9).** Kapa F ⊂ F₃⁵, za katero je T(F) kapa, ima največ 9 točk.
- Brez škode F vsebuje 0, e₁, …, e_k in leži v k-flatu. Lastnost je afino invariantna in dedna.
- Izčrpno iskanje za k = 2, 3, 4, 5 da največje velikosti 3, 4, 6, 9 (`mu2.cpp`, nekaj ms).
- Neodvisna implementacija v Pythonu (`mu_py.py`) da enako. Primer pri 9 točkah ima |T(F)| = 36.

**Uporaba leme.** Če so vse proste točke paroma nezdružljive, je F(D) kapa: tri kolinearne proste točke bi imele tretjo točko v D. Poleg tega velja T(F(D)) ⊂ D. Zato je f(D) ≤ 9.

**Δ686 v koordinatah.** Lokalno iskanje je našlo 12 polnih 42-kap z enakimi invariantami.
- Polna 42-kapa ni 45-kapa brez treh točk, zato je po izreku 6.3 (Thackeray, arXiv:2206.09719) to Δ686.
- Najmanjše število sekant skozi zunanjo točko je 3, kar se ujema z opombo v oddelku 3 članka.
- Izčrpno po vseh X ⊂ Δ686: največji 2d + f je 82 pri |X| = 2, 83 pri |X| = 3 in 84 pri |X| = 4 (`deltaX.cpp`).

**|D| = 40 — DOKAZANO.**
- D v 45-kapi: 2d + f ≤ 86 (izračunano v prejšnji seji).
- D ⊂ Δ686: 2d + f = 82.
- Sicer bi združljiv par dal 42-kapo, ki vsebuje D. Po izreku 6.3 bi bila to 45-kapa brez treh točk ali Δ686, kar je izključeno. Zato so vse proste točke paroma nezdružljive, po lemi f ≤ 9 in 2d + f ≤ 89.

**|D| = 39 in 38 — zaprti podprimeri.**
- D v 45-kapi ali v Δ686: 2d + f ≤ 86.
- Vse proste točke paroma nezdružljive: 2d + f ≤ 87.

Iz istih argumentov sledi še ena lastnost: vsaka prosta točka z je združljiva z največ 9 drugimi prostimi točkami.

## Kaj manjka

Če D ni v 45-kapi ali Δ686 in nimamo zgoraj zaprtega primera, iz izreka 6.3 sledi, da je D polna kapa E brez nekaj točk X. Pri tem je X sestavljen iz prostih točk D. Takšna točka je prosta natanko tedaj, ko vse sekante E skozi njo zadenejo X; ima torej največ |X| sekant. Najmanjša trditev, ki manjka:

> **(R)** Naj bo E polna kapa v F₃⁵ in X ⊂ E. Število točk izven E, katerih vse sekante E zadenejo X, je največ:
> - 16, če je |E| = 41 in |X| = 2 (d = 39);
> - 17, če je |E| = 41 in |X| = 3 (d = 38);
> - 18, če je |E| = 40 in |X| = 2 (d = 38).

(R) skupaj z zgornjim dokazuje A1.

Empirični preizkus (ni dokaz, ker ne vem, ali sem našel vse polne kape):

| polne kape | koliko najdenih | največji 2d + f | meja |
|---|---|---|---|
| 41-kape | 6834 kap, 16 invariant | 86 pri d = 39, 85 pri d = 38 | 96 |
| 40-kape | 161589 | 85 | 96 |

Največje število zunanjih točk, ki jih sprosti X, je bilo 7, potrebno pa bi bilo vsaj 17, 18 oziroma 19.

**Kaj sem poskusil in zakaj ne zapre.**
- Ocene s štetjem sekant in ravnin ter Ramseyjeve ocene na grafu združljivosti (stopnja ≤ 9, neodvisna množica ≤ 9, trikotniki samo kolinearni) dajo meje okoli 40–90 točk, potrebnih je 18–20.
- Fourierjev pristop v F₃⁶ pri smeri e je krožen: da natanko |K∩(K+e)| = d in nič več.

**Kateri račun bi trditev zaprl.** Za podprimer |E| = 41 bi zadoščal popoln seznam polnih 41-kap iz dodatnih datotek k izreku 6.3. Nanj bi pognali `e41X.cpp`, ki teče sekunde. Za |E| = 40 polne 40-kape niso razvrščene. Za njihovo razvrstitev nimam zasnovanega programa z izmerjeno oceno časa, zato strežniškega programa ne prilagam.

| Trditev | Izid | Kako preverjeno | Čas |
|---|---|---|---|
| A1, \|D\| = 40 | DOKAZANO | izrek 6.3 + lema μ = 9 (izčrpno, dve implementaciji) + Δ686 v koordinatah | < 1 min |
| A1, \|D\| = 39, 38, D v 45-kapi, v Δ686 ali z vsemi prostimi paroma nezdružljivimi | DOKAZANO | isto + izčrpno za Δ686 \ X | < 1 min |
| A1, \|D\| = 39, 38, ostali primeri (trditev R) | NEODLOČENO | prevedba dokazana; R preizkušen na 6834 polnih 41-kapah in 161589 polnih 40-kapah (empirično) | ~2 min |
| A1 v celoti | NEODLOČENO | manjka samo R | — |

Vse datoteke so v `koda_in_izpisi_3.tar.gz`, skupaj z Δ686 in vsemi najdenimi polnimi kapami.