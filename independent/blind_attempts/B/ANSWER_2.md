Pravila ostajajo ista: povezanega računalnika ne uporabljam (»uporabnikov računalnik in njegov disk« je prepovedan), vse teče v oblačnem delovnem prostoru tega pogovora. Najprej preverim, ali razvrstitev 41-kap obstaja kot priložena datoteka, in ali dodatne momentne omejitve zožijo B4.

538 milijonov nalog je preveč za kontrolno datoteko, zato bo naloga en par razredov (182.950 nalog). Izmerim hitrost.

Štetje deluje. Iskanje parov sloj–sloj pa traja 3 minute že za 20 razredov in raste kvadratno, zato drsine najprej razvrstim v razrede izomorfnosti, pare pa sestavljam znotraj razreda.

Za B1 je koda polna, testirana in na strežniku izvedljiva v nekaj urah. Za B2 in B3 je koda napisana, vendar ne znam oceniti, koliko časa bo trajal zadnji korak. Za B4 izčrpnega računa iz dovoljenih vhodov ne znam sestaviti. Vse štiri trditve so do vrnitve izpisov še vedno NEODLOČENE.

**Pravila in okolje.** Med nalogo se je ta pogovor povezal z vašim računalnikom. Ker pravila to prepovedujejo, ga nisem uporabil: vse je teklo v oblačnem delovnem prostoru pogovora. Model ostaja Opus 5.5.
- **Orodja:** ukazna lupina (C++17 z g++ 13, Python 3.13), knjižnici `scipy` (HiGHS) in `python-sat`.
- **Splet:** en WebFetch na arXiv:2206.09719. Članek nima priloženih datotek, na voljo je le PDF različice v1. The page lists no ancillary files. It gives only the PDF link (https://arxiv.org/pdf/2206.09719v1).

## B1: koda polna, račun izvedljiv
**Zakaj račun pokrije vse primere** (podrobno v README.txt):
- **Zadošča pregledati kompletne kape.** Če B1 ne velja, obstaja kompletna kapa X z vsaj 98 točkami, ki ni 112-kapa.
- **Možni veliki sloji.** Uporabim razvrstitev iz izreka 6.3 pri Thackerayju: every 42-cap 5-flat is either a 45-cap 5-flat minus three cap points or a Δ686. Every 5-dimensional cap of size at least 43 comes from a 45-cap 5-flat by removing at most two cap points. Torej je vsak sloj z ≥42 točkami K45 brez največ 3 točk ali Δ686.
- **Moja Δ686.** S SAT sem dobil kompletno 42-kapo. Ker K45 brez 3 točk ni kompletna, je to Δ686.
- **Postavitve.** Oba sloja se premikata neodvisno, zato zadošča en predstavnik na levi odsek Lin Aut(Â)\GL(5,3). Število naštetih postavitev se natanko ujema s pričakovanim: KK 660.508.992, DD 1.651.272.480.
- **Iskanje.** Argument dominacije zmanjša problem na pare (C, V), kjer je V minimalna množica odstranjenih točk in je C maksimalna kapa v tretjem sloju. Iskanje v globino doseže vsak tak par, vsak nastali X pa izčrpno preverim na vsebovanost v 112-kapi.

**Testi (vsi uspešni):**
- Pri L = −I program najde Hillovo kapo in jo označi kot vsebovano v 112-kapi.
- Pri pragu 96 najde znano 96-kapo kot neprimer, pri pragu 97 ne najde ničesar.

**Čas in pomnilnik:** okoli 200 nitnih ur, torej 3 do 4 ure na 64 nitih, pomnilnik pod 200 MB.

**Kako preberete izid:** če so datoteke `b1_*_PROTIPRIMERI.txt` po polnem teku prazne, je B1 DOKAZANO. Dodatna predpostavka je le, da je Δ686 en sam razred izomorfnosti. Vsaka vrstica v teh datotekah je eksplicitna kapa, ki jo lahko neodvisno preverite.

## B2 in B3: koda polna, čas lepljenja ni omejen
Seznama 41-kap v literaturi ni: dve od trinajstih možnosti izreka sta le družini, prilog pa ni. Zato ga program `c5_41` izračuna sam.
- **Lema za razvrstitev:** po ILP (momenti 2., 3. in spodnja meja 4. reda) ima vsaka 41-kapa smer z najmanjšim slojem t ≤ 8. Pri t ≥ 9 povsod je ILP nerešljiv.
- **Kontrole:** razvrstitev 4-kap preverjena z dvojnim štetjem; program najde obe znani 41-kapi, K45 brez 4 točk in Δ686 brez 1 točke.
- **Čas razvrstitve:** okoli 290 nitnih ur.

Program `glue23` nato zlepi dve nevzporedni hiperravnini s po 41 točkami in našteje vse dopolnitve. Pri tem uporablja P2. Oddaljenosti najdenih kandidatov program ne odloči.

**Odprto:** na vzorcu 30 parov ima en par 5,4·10⁷ vozlišč. Gre za dopolnitve blizu Hillove kape, ki jih P2 poreže šele pozno. Celotnega časa zato ne znam oceniti.

**Predlog:** najprej poženite štetje in vzorčni tek (oba sta v `zazeni.sh`) in mi vrnite izpise.

## B4: izčrpnega računa ne znam sestaviti
Momenti 2. in 3. reda, spodnja meja 4. reda ter P2 in P3 skupaj dopuščajo 101-kapo, v kateri ima vsaka hiperravnina največ 40 ali celo 39 točk. Dokazano je le, da ima vsaka 101-kapa hiperravnino z vsaj 39 točkami.

Račun po slojih bi torej potreboval razvrstitev 39- in 40-kap v F₃⁵. Te ni med dovoljenimi viri in je ne znam izvesti v razumnem času. P4 tega ne zapre, ker velja le za pare hiperravnin z vsaj 41 točkami.

## Tabela
| Trditev | Izid zdaj | Kako preverjeno | Čas |
|---|---|---|---|
| B1 | NEODLOČENO; po praznem izpisu DOKAZANO | koda in testi gotovi; štetje postavitev se natanko ujema | ~200 nitnih ur |
| B2 | NEODLOČENO | razvrstitev 41-kap gotova (~290 nitnih ur); čas lepljenja neznan | vzorec najprej |
| B3 | NEODLOČENO | kot B2 | vzorec najprej |
| B4 | NEODLOČENO | ILP: vedno obstaja hiperravnina z ≥39 točkami; izčrpen račun ni na voljo | – |

Datoteke:
- `srv_B1-B4.tar.gz`: vsa koda, vhodne datoteke, `README.txt` z utemeljitvami in `zazeni.sh`.
- `TESTNI_IZPISI.txt`: surovi izpisi kontrol in vzorčnih tekov.