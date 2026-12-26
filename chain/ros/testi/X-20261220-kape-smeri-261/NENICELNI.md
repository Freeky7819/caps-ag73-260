# Vsaj en 99-sloj mora imeti neničelno vsoto

**Izrek.** Če je v hipotetični 261-kapi največji prisotni profil s prilagojenega seznama C enak I=(100,99,62), je pri **vsaj eni** taki smeri vsota točk T v 99-sloju neničelna. Ta sklep nima omejitve na število smeri I.

## Vhodi

Enako kot v [PRVI_I261](../X-20261220-kape-skupna-forma/PRVI_I261.md), a tu uporabimo le osnovne vhode za prečne prereze, DD in N iz [KRATEK_ROB](../X-20261220-kape-skupna-forma/KRATEK_ROB.md) ter [OZKI100](https://github.com/Freeky7819/vmes-lab/blob/132a22c2e970a4137cc0196a49f36f60d724644a/ros/testi/X-20261219-kape-kompas/astra/OZKI100.md) za preseke vsaj 10, torej načine `16 15 10`. Potrebujemo mejo tri za število hiperravnin 41 v oddaljeni 100-kapi. Pri oddaljenih 99- in 100-kapah uporabimo še OD98, torej največ eno hiperravnino z vsaj 42 točkami. **DVA_PARA, OD40, manjši preseki iz OZKI100 in izid o 46 smereh tu niso potrebni.** Tudi pri prečnih smereh ostanejo dovoljeni K, J in vse tri izjeme seznama C.

## Koliko energije je na ničlah forme

Naj bo A katerikoli sloj velikosti n v F₃⁶. Za odčitek s=(s₀,s₁,s₂) na smeri u pišimo

    V_A(u) = Σ sᵢ² − Σ_{i<j} sᵢsⱼ.

Naj bo Q poljubna homogena kvadratna forma na dualnem prostoru. Potrebujemo spodnjo mejo za vsoto E vrednosti V_A po vseh projektivnih ničlah Q. Pri tem lahko Q prihaja iz **drugega sloja**. Ker so V nenegativni, lahko za večino tipov vzamemo nič. Za tri skupine dobimo več.

* Če je Q ničelna forma, je E=n(729−n)/2.
* Če je rang 1, tvorijo ničle hiperravnino in E≥n(243−n)/2.
* Če je rang 2 in je forma razcepljena, tvorijo ničle unijo dveh različnih hiperravnin. Tedaj **E≥n(324−n)/2**.

Za dokaz na podprostoru U duala razsežnosti d označimo z mᵢ števila točk A v vlaknih po U^⊥. Seštevanje po smereh v U da (3^d Σmᵢ²−n²)/2. Res je 2V_A(u) vsota po vseh urejenih parih iz A izraza 3[u(x)=u(y)]−1. Ko zraven štejemo oba predznaka u in ničelni funkcional, da vsak par v istem vlaknu 2·3^d, drugi pa nič. Odštejemo ničelni funkcional in delimo z ustreznima faktorjema. Pri d=6 so vlakna posamične točke. Pri d=5 zadošča Σmᵢ²≥n.

Pri razcepljenem rangu 2 uporabimo vključitve in izključitve za razsežnosti 5,5,4. Vlakno za presek je afina ravnina, v njej je k≤4 točk. Obe družini manjših vlaken v njej sta dve različni vzporednostni družini premic. Če sta P in R vsoti kvadratov treh števcev v vsaki družini, je

    3P+3R−k² ≥ 4k.

Za k≤2 zadošča P,R≥k, za k=4 velja P,R≥6. Pri k=3 ne moreta biti obe trojici (1,1,1). V tem primeru bi tri točke tvorile graf permutacije F₃, vsaka taka permutacija je afina in točke bi bile kolinearne. Torej velja P+R≥8. Seštejemo po vlaknih in dobimo 2E≥81·4n−n².

## Celoštevilske cene

Uporabimo iste označene točke p,q,r in forme Q_x,Q_y,Q_z kot v [STIRIDESET_SEST](STIRIDESET_SEST.md). Za vsak nabor (n,d,a,b,m) iz `COSTS` v [programu](nenicelni.py) dodamo ceno

    364 (d [Q=0] V_A + a [Q=0] + b [Q=1]) − m.

Program za vseh 13 tipov diagonalne forme preveri d≥0 in d·spodnja meja za E + a·število ničel + b·število enic ≥ m. Povprečje cene je zato nenegativno. Histogram določi razcepljeno dvojko z 202 ničlama in rang ena s 121 ničlami in bodisi 0 bodisi 243 enicami. Mrežna cena tako ne zahteva vnaprej izbranega ranga. Člen, ki uporabi formo Q_z na energiji **Y**, je enako veljaven kot tisti s formo Q_y na energiji Y.

## Dokaz s protislovjem

Naj bo T=0 pri vsaki smeri I. Zato je y₁−y₂ deljivo s tri. V vsaki posamezni smeri I najprej izključimo NN, DN, ND. Uporabimo sedem momentov, tri cene za N iz KRATEK_ROB, za D zgornji meji iz uvoda in ceni F,G iz [SKUPAJ_KJ §2](../X-20261220-kape-skupna-forma/SKUPAJ_KJ.md). Pri ND potrebujemo še energije. Vsi koeficienti so v funkciji `main`.

Ostanejo samo DD. Skozi vsako tako smer je 364 projektivnih premic oziroma snopov. Pri vsakem prečnem I na isti premici zahtevamo spet DD in ničelni odčitek njegovega T. Nato **seštejemo** cene po vseh njenih smereh I. Pri posamezni smeri e funkcija `dd` poleg lokalnih členov uporabi še dve ceni `gram` za (a,b)=(0,1) in (1,−4).

Na 261 točkah označimo z v_e vektor a·1_{X_e}+b·1_{Z_e}. Vsota njegovih komponent je s=100a+62b. Pri pogledu e v snopu dodamo

    261 ||v_e||² − s² + 364 Σ_{f≠e} (261 ⟨v_e,v_f⟩ − s²),

kjer teče f le po drugih I v istem snopu. Skalarni produkt izračunamo iz štirih celic presekov. Po vseh snopih pride vsaka diagonala 364-krat in vsak urejeni par različnih smeri enkrat. Skupna vsota je 364·261·||Σ_e (v_e−s·1/261)||²≥0. Zato je nemogoče, da bi imela prav vsaka premica z vsaj enim I strogo negativno vsoto cen.

| Veja ali število I | Mreže | Največja cena |
|---|---:|---:|
| NN | 760.980 | −640.604 |
| DN | 949.200 | −984.236 |
| ND | 896.454 | −9.816.629 |
| DD, 1 | 1.150.154 | −2.525.853 |
| DD, 2 | 4.731 | −3.461.754 |
| DD, 3 | 21 | −219.689.232.843 |

Števci pomenijo preizkušene predstavnike mrež. Pri več I lahko isto projektivno premico opiše več predstavnikov. Cena v vsaki vrstici DD že vsebuje vse njene poglede, zato za sklep zadošča pokritje. Protislovje izključi predpostavko, da so vsi T nič. Odprta ostaneta možnost neničelnega T in prehod do meje 260.

## Ponovitev

Postavitev A=`132a22c2e970a4137cc0196a49f36f60d724644a`, S=`a4d6a6dfb3a52689b95f2f0880fdd4d0c74b02c4` iz [VERIGA261_S](https://github.com/Freeky7819/vmes-lab/blob/cc943e905a11e8aa485fff088b44bef6e87e6db3/ros/testi/X-20261220-kape-skupna-forma/VERIGA261_S.md), z dopolnitvami S iz [prejšnjega posnetka](https://github.com/Freeky7819/vmes-lab/blob/7547cc7ccf7d39255800310de292fe73de6ca349/ros/testi/X-20261220-kape-skupna-forma/README.md) in tega imenika. Izvedemo navedene vhode. Nato v tem imeniku

```sh
python -I -S -B -X utf8 nenicelni.py
```

[Izpis](rezultati/nenicelni.txt). Edini uvoz iz novega koraka za 46 so pomožne funkcije in konstante, brez izvajanja njegovega preizkusa. Overitelj uporablja le standardno knjižnico in celoštevilsko aritmetiko. Neodvisni pregled ostaja odprt.
