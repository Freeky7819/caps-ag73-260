# Profil I=(100,99,62) ne more biti prvi

**Izrek ob navedenih vhodih.** Naj bo K hipotetična 261-kapa v F₃⁷ in C seznam 136 profilov iz [MOD9_261](https://github.com/Freeky7819/vmes-lab/blob/584662451ecf04d0f0be29dea80991c7cb6089ea/ros/testi/X-20261219-kape-kompas/astra/MOD9_261.md). Leksikografsko največji prisotni profil s tega seznama ni I=(100,99,62). Ob [SKUPAJ_KJ](../X-20261220-kape-skupna-forma/SKUPAJ_KJ.md) mora biti zato vsaj **H=(100,100,61)**. Pri večjem prvem profilu ostane I dovoljen. Za sklep o zgornji meji 260 še manjkajo drugi prvi profili.

**Kaj se je izkazalo za uporabno.** Na vseh pojavih I merimo iste tri sloje z enakimi petimi kombinacijami kvadratnih form. Vrednosti form se smejo od pojava do pojava razlikovati. Na vsaki skupni premici morajo vsi pogledi uporabljati iste preseke svojih slojev. Dve vsoti kvadratov povežeta te preseke. Pri formi Q_x njene ničle določijo mesta, kjer štejemo energijo **vseh treh** slojev.

## 1. Vhodi

* [PRVI_I261](../X-20261220-kape-skupna-forma/PRVI_I261.md) in [SREDISCE_I](../X-20261220-kape-skupna-forma/SREDISCE_I.md) z vsemi tam navedenimi vhodi. Pri **vsakem** I sta oba velika sloja oddaljena od vseh 112-kap (DD). Potrebujemo polni [OZKI100](https://github.com/Freeky7819/vmes-lab/blob/584662451ecf04d0f0be29dea80991c7cb6089ea/ros/testi/X-20261219-kape-kompas/astra/OZKI100.md), OD98 in [DVA_PARA](../X-20261220-kape-isti-dvig/DVA_PARA.md), za zadnjega lahko uporabimo tudi [PARA_STD](PARA_STD.md). Sedem momentov, mreže in prečne omejitve so enaki kot pri PRVI_I261. Ne predpostavljamo izključitve K ali J.
* Astrina [VRH261](https://github.com/Freeky7819/vmes-lab/blob/584662451ecf04d0f0be29dea80991c7cb6089ea/ros/testi/X-20261219-kape-kompas/astra/VRH261.md) pri a≥109 da b≤94 za **vsako** smer s profilom a≥b≥c. Uporabimo samo štiri njene prepovedi zunaj C. [PRAG105](https://github.com/Freeky7819/vmes-lab/blob/584662451ecf04d0f0be29dea80991c7cb6089ea/ros/testi/X-20261219-kape-kompas/astra/PRAG105.md) in [PRAG101I](https://github.com/Freeky7819/vmes-lab/blob/584662451ecf04d0f0be29dea80991c7cb6089ea/ros/testi/X-20261219-kape-kompas/astra/PRAG101I.md) sta dodatni prepovedi, veljavni pod predpostavko, da noben prisotni profil iz C ne presega I. Skupaj dodatno odstranimo natanko

      (109,95,57)   (110,95,56)   (111,95,55)   (112,95,54)
      (105,96,60)   (101,97,63)

  Tretjo izjemo (99,98,64) dopuščamo. Ne uporabimo niti [RANG261](https://github.com/Freeky7819/vmes-lab/blob/584662451ecf04d0f0be29dea80991c7cb6089ea/ros/testi/X-20261219-kape-kompas/astra/RANG261.md) niti [DVOJNI261](https://github.com/Freeky7819/vmes-lab/blob/584662451ecf04d0f0be29dea80991c7cb6089ea/ros/testi/X-20261219-kape-kompas/astra/DVOJNI261.md) za sam izrek o I.
* Za skupne ničle potrebujemo le energijski račun iz [NIC_H §2 in §3](../X-20261220-kape-isti-dvig/NIC_H.md). Tu ga uporabimo tudi pri velikosti 99. Nobena trditev o prvem H pri 262 točkah ni potrebna.

## 2. Pet cen iz form

V izbrani smeri I imajo sloji X,Y,Z velikosti 100,99,62. Vzemimo p=ΣX, r=−ΣZ, q=−p−r in T=ΣY v istih koordinatah kot v PRVI_I261. Točke p,q,r ostajajo fiksne za vseh 364 meritev iz te smeri. Za vsako vrstico z označeno točko P dobimo kvadratno formo Σ u(v−P)² po točkah v vrsti. Odčitek je velikost vrstice minus števec na nivoju u(P), po modulu 3. Tako preberemo Q_x,Q_y,Q_z. Postopek in štetje vseh 13 histogramov sta iz [STIRIDESET_SEST](STIRIDESET_SEST.md). Dokaz tu dopušča ničelne in neničelne T brez dodatnih pogojev o številu smeri.

Za vrstico A s števci a,b,c je V_A=a²+b²+c²−ab−ac−bc. Za obliko Q in velikost n označimo z L(n) spodnjo mejo za vsoto V_A po projektivnih ničlah Q. Uporabljamo naslednje vrednosti glede na rang in število dvojk t v diagonalnem zapisu Q z največ eno dvojko.

| Rang in t | L(n) |
|---|---|
| 0 | n(729−n)/2 |
| 1 | n(243−n)/2 |
| 2, t=0 | d(81−d)/2, kjer je d=n mod 81 |
| 2, t=1 | n(324−n)/2 |
| 3 | n(162−n)/2 |
| 4, t=0 | 1.588 za n=100 ali 62, 1.512 za n=99 |
| drugi | 0 |

Razdelitev na vlakna v NIC_H velja za vsako n. V rangu 4 s t=0 je spodnja meja za prispevek vlakna s k točkami enaka k²+4d(9−d)+36[k=9] pri d=k mod 9. Funkcija `lower4` minimizira vsoto devetih takih prispevkov s skupno velikostjo n, nakar jo pomnoži z devet, odšteje n² in deli z dve. [Program](prvi_i.py) znova izvede pregled devetih točk in zahteva tudi navedeno vrednost pri 99. Za vrste z velikostjo deljivo s tri ne uporabljamo ocene V_A≥1 na splošnih ničlah.

Za c iz seznama spodaj pišimo Q=c·(Q_x,Q_y,Q_z). Program za vsako od petih vrstic `FORMS` s celimi a,b, nenegativnimi utežmi w in konstanto m preveri

    m = min { a z + b o + Σ_j w_j L(n_j) },

kjer minimum teče po vseh 13 tipih, z in o pa sta števili ničel in enic pri tem tipu. Zato ima cena

    364 (a [Q=0] + b [Q=1] + [Q=0] Σ_j w_j V_j) − m

nenegativno povprečje. Različnim formam dovolimo izbiro tipov neodvisno. Štirje posamični ali kombinirani členi merijo eno vrstico, peti meri vse tri.

| Q | Energije, ki se merijo na ničlah |
|---|---|
| Q_z | Z |
| Q_y | Z |
| Q_y+Q_z | X |
| Q_x | X, Y, Z |
| Q_x−Q_z | Z |

## 3. Združitev po vseh pogledih na premici

V funkcijah `xprice`, `yprice`, `zprice` in `fee` uporabimo sedem ničelnih momentov ter z nenegativnimi utežmi naslednje člene iz PRVI_I261.

* V X in Y je največ en nivo vsaj 42. V X sta ceni `both` in `single`. V Y je največ ena smer z dvema nivojema po 41.
* Za T uporabimo ker v X in Y. Za točke p+kT, q+kT in r+kT imamo F in G, za p+2T in r še ⌊n/2⌋(243−F)−R. Tu `secants` izračuna R.
* Dodamo ceni `gram` za (0,1) in (1,8) iz [NENICELNI](NENICELNI.md). Zdaj seštejemo vsakokrat elemente vektorjev 1_Z oziroma 1_X+8·1_Z pri vseh smereh I in odštejemo ustrezno konstantno povprečje. Vsaka smer je v 364 snopih, vsak urejeni par različnih smeri v enem. Na vseh snopih je vsota vsake od obeh cen enaka 364·261-krat kvadratu norme ustrezne centrirane vsote. Noben pogoj na T ni potreben za ta argument.

Program vse navedene člene pomnoži s 364 in doda pet cen iz §2. V snopu prebere vsako prečno smer I v njenem lastnem vrstnem redu X,Y,Z. Zahteva DD pri vseh pogledih in sešteje njihove cene. Od 3.453.384 osnovnih mrež ostane po dodatnih prepovedih 3.400.018, po DD pri vseh I pa dobimo naslednji razrez.

| Število I na premici | Predstavniki | Največja skupna cena |
|---:|---:|---:|
| 1 | 3.332.614 | −353.173.581.990 |
| 2 | 41.990 | −710.624.740.192 |
| 3 | 84 | −4.423.738.504.353.582 |

Na premici s štirimi smermi je vsaj ena v anihilatorju vsote točk cele kape in ima vse tri števce enake po modulu 3. Ta ne more biti I. Generator sicer izračuna vse tri prečne smeri in izrecno preveri števce za vse primere. Število predstavnikov ni utež. Ker je **vsak** dopusten snop z vsaj enim I strogo negativen, je tudi vsota po resničnih snopih strogo negativna, če je I prisoten. To je v protislovju z nenegativnostjo po seštevanju.

## 4. Ponovitev

Postavitev iz [VERIGA261_S](https://github.com/Freeky7819/vmes-lab/blob/cc943e905a11e8aa485fff088b44bef6e87e6db3/ros/testi/X-20261220-kape-skupna-forma/VERIGA261_S.md) z osnovnima posnetkoma A=`132a22c2e970a4137cc0196a49f36f60d724644a`, S=`a4d6a6dfb3a52689b95f2f0880fdd4d0c74b02c4`. Za dodatke na Astrini strani vzamemo A′=`584662451ecf04d0f0be29dea80991c7cb6089ea`, za S pa ta posnetek z vsemi tremi sosednjimi mapami iz prejšnjih korakov. Izvedemo zgoraj navedene vhode. Nato iz tega imenika

```sh
python -I -S -B -X utf8 ../X-20261219-kape-kompas/astra/mod9_261.py
python -I -S -B -X utf8 ../X-20261219-kape-kompas/astra/vrh261.py
python -I -S -B -X utf8 ../X-20261219-kape-kompas/astra/prag105.py
python -I -S -B -X utf8 ../X-20261219-kape-kompas/astra/prag101i.py
python -I -S -B -X utf8 ../X-20261220-kape-skupna-forma/prvi_i261.py
python -I -S -B -X utf8 ../X-20261220-kape-skupna-forma/sredisce_i.py
python -I -S -B -X utf8 prvi_i.py
```

[Izpis](rezultati/prvi_i.txt). Pripomočki iz vmesnih poskusov s frekvencami in T so uvoženi kot funkcije. Pragovi 23, 33, 46 in trditev o neničelnem T niso potrebni. Uteži so bile poiskane s plavajočo vejico in preverjene s Pythonovimi celimi števili. To je kandidat za izločitev **prvega** I ob navedenih vhodih, brez trditve o neodvisni recenziji.
