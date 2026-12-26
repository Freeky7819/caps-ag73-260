# Prva profila K in J pri 261 točkah odpadata skupaj

**Izrek ob navedenih vhodih.** Naj bo C seznam 136 profilov iz [MOD9_261](https://github.com/Freeky7819/vmes-lab/blob/132a22c2e970a4137cc0196a49f36f60d724644a/ros/testi/X-20261219-kape-kompas/astra/MOD9_261.md). V hipotetični 261-kapi v F₃⁷ je njen največji prisotni profil s tega seznama vsaj (100,99,62) v leksikografskem redu. Smeri

    K=(99,99,63),  J=(100,98,63)

torej ne morejo same pokriti vseh nastopov C. Obe ostaneta dovoljeni kot prečni smeri ob večjem prvem profilu. To je del raziskave zgornje meje 260. Še vedno ostajajo odprti primeri.

**Kaj se spremeni pri skupnem pogledu.** Oba mala sloja imata 63 točk, vendar sta lahko različni podmnožici iste kape. Na projektivni premici, kjer nastopita oba profila, je njun presek ravno ena celica mreže. Poleg dveh ločenih vsot kvadratov izmerimo še skalarni produkt obeh vsot vektorjev. Tako se iste točke pojavijo na obeh straneh računa.

## 1. Vhodi

Vzemimo A=`132a22c2e970a4137cc0196a49f36f60d724644a` in S=`a4d6a6dfb3a52689b95f2f0880fdd4d0c74b02c4` v postavitvi iz [VERIGA261_S](VERIGA261_S.md). V V dodamo [skupaj_kj.py](skupaj_kj.py) iz tega posnetka. Potrebujemo naslednje.

* Meji 45 in 112, klasifikacijske vhode, OD98, PRESEK, izključitev oddaljene 101-kape, popolnost in incidence za 112-kapo iz iste verige. Zato morajo biti pri vsaj 101 točki prečni prerezi podprofili (45,45,22) ali (40,36,36).
* [OZKI100](https://github.com/Freeky7819/vmes-lab/blob/132a22c2e970a4137cc0196a49f36f60d724644a/ros/testi/X-20261219-kape-kompas/astra/OZKI100.md) za preseke vsaj 10, torej največ tri hiperravnine z natanko 41 točkami pri oddaljeni 100-kapi. Pri oddaljeni 99-kapi uporabimo še [DVA_PARA](../X-20261220-kape-isti-dvig/DVA_PARA.md), vključno s tam navedenimi vhodi in programoma `osem.py` in `dva_para.py`. Ta dodatek je potreben šele pri 261 točkah.
* Astrin [mod9_261.py](https://github.com/Freeky7819/vmes-lab/blob/132a22c2e970a4137cc0196a49f36f60d724644a/ros/testi/X-20261219-kape-kompas/astra/mod9_261.py) za obveznost C. Preverimo 139 prvotnih kritičnih profilov in izpustimo (99,98,64), (101,97,63) in (105,96,60). V prečnih pogledih so vsi trije dovoljeni. Predpostavimo le, da v C ni prisotnega profila nad J. Ne uporabimo niti poznejših splošnih prepovedi niti predhodnega sklepa, da prvi K odpade.

Iz [PRVIK261](https://github.com/Freeky7819/vmes-lab/blob/132a22c2e970a4137cc0196a49f36f60d724644a/ros/testi/X-20261219-kape-kompas/astra/PRVIK261.md) prevzamemo uporabo jeder vseh linearnih kombinacij vsot v K. Iz [PRVII](https://github.com/Freeky7819/vmes-lab/blob/132a22c2e970a4137cc0196a49f36f60d724644a/ros/testi/X-20261219-kape-kompas/astra/PRVII.md) uporabimo štetja pri označenih točkah. Pri pregledu K ves čas dovolimo tudi J. Ni treba predpisati vsote točk cele kape ali števila nastopov posameznega profila.

## 2. Cene za vsako smer posebej

Za usmerjeni pogled z vrsticami X,Y,Z velikosti a,b,c in z njihovimi števci x,y,z vzamemo sedem momentov iz [KRATEK_ROB](KRATEK_ROB.md) z ustreznimi velikostmi. Povprečje vsakega po 364 snopih je nič. N pomeni vsaj 84 skupnih točk s kako 112-kapo, D največ 83 z vsako, A poljubno vrstico. V `PRICES` sledi za N ista trojica cen iz KRATEK_ROB. Za D pri obeh velikostih dodamo 1−364[max q≥42] in zahtevamo drugi največji prerez do 41. Za 99 dodamo 1−364[št. komponent 41 v q je 2], za 100 pa 3−364·(št. komponent 41 v q). Za vrstico velikosti 98 ni dodatnega pogoja.

**Jedra.** V skupnih afinih koordinatah v F₃⁶ naj bodo S_X,S_Y,S_Z vsote vektorjev treh slojev. V K so vse velikosti deljive s tri. Linearne kombinacije T teh vsot so neodvisne od izhodišč. V J uporabimo samo T=S_Z. Odčitek vsote za vrstico q je q₁−q₂ modulo 3. V `KERNEL` prva tri mesta niza pomenijo koeficiente T. Sledijo uteži za L−121 in tri cene po vrsticah. Tu je L=364, če je odčitek T nič, sicer 0. Če je T≠0, izgine v 121 smereh, sicer v vseh. Za q velikosti n pišimo V(q)=Σqᵢ²−Σ_{i<j}qᵢqⱼ. Uporabimo

    ker(q,T) = L (V(q)−n) + 121n − n(243−n)/2.

Za T≠0 je to po povprečenju 243-krat število parov v istem vlaknu projekcije vzdolž T. To sledi iz štetja 121 proti 40 v [JEDRO97](https://github.com/Freeky7819/vmes-lab/blob/132a22c2e970a4137cc0196a49f36f60d724644a/ros/testi/X-20261219-kape-kompas/astra/JEDRO97.md). Za T=0 je povprečje nič po identiteti za V. V obeh primerih je dovolj spodnja meja nič.

**Označene točke za J.** Izberemo izhodišča s skupno vsoto nič. Postavimo p=S_X, q=−S_Y, r=−p−q. Ker sta velikosti X,Y po modulu tri 1,2, sta p,q njuni težišči. Pri spremembi izhodišč se tudi r spremeni kot točka v Z. Za vsako od teh treh točk in za njen premik za iT, i=0,1,2, poznamo odčitek s. Za tako točko P v vrstici velikosti n s števcem h na njenem nivoju ter s preostalima vrsticama u,v velikosti b′,c′ uporabimo

    F = 364h − 121n,
    R = 546h(h−1) − 60n(n−1) − (n−1)F,
    G = 364 Σ_{i+j+s=0} uᵢvⱼ − 121b′c′.

Povprečja so 243-krat indikator pripadnosti P, 243-krat število sekant s tretjo točko P v njeni vrstici in 243-krat število parov v drugih vrsticah z vsoto −P. Pri R vsaka dvojica prispeva v 40 ali 121 smereh glede na razpetje s P. Odštejemo pare s krajiščem P. Vsaka vrstica v `SITES` podaja indeks sloja, večkratnik T in uteži F,R,G.

Vsi dodatni členi imajo nenegativne uteži. KNN, KND in JNA dobijo po snopu strogo negativno ceno. Ker smemo pri K bližnji sloj izbrati za prvega, sta pri vsakem K oba velika sloja D in pri vsakem J je prvi sloj D. To drži za vse nastope, tudi kadar na isti premici nastopa drug profil.

## 3. Skupni člen za dve različni vrsti smeri

Za e s profilom K ali J naj bo Z_e njegov mali sloj. V realnem prostoru s po eno koordinato za vsako od 261 točk postavimo

    v_e = 1_{Z_e} − (63/261)1,
    U = Σ_{e vrste K} v_e,   V = Σ_{e vrste J} v_e.

Matrika M v vrstnem redu K,J je

    15162   5264
     5264   2184

Njena determinanta je 5.404.112 in prvi diagonalni člen pozitiven. Za pogled e vrste t v snopu L dodamo ceno

    M_tt · 63·198 + 364 Σ_{f∈L, f≠e, profil f∈{K,J}}
                              M_{t,profil f} · (261 |Z_e∩Z_f| − 63²).

Vsaka smer je v 364 snopih. Vsak urejeni par različnih smeri nastopi v enem. Vsota dodanih cen je zato

    364·261 · (15162 ‖U‖² + 2·5264 ⟨U,V⟩ + 2184 ‖V‖²) ≥ 0.

To velja tudi, če je eden od obeh seznamov smeri prazen. Diagonalni člen plačamo pri vsakem pogledu. Mešani par štejemo v obeh vrstnih redih.

V vsakem snopu z ustrezno smerjo po vseh pogledih KDD in JDA prištejemo tudi cene iz §2. Pri KDD je funkcija simetrična v obeh velikih slojih. [Program](skupaj_kj.py) preveri simetrijo tudi pri jedrih. V mreži je presek malih slojev tretja komponenta edine prečne trojice z vsoto 63. Pri vsakem novem pogledu moramo mrežo znova obrniti, da se uporabijo njeni lastni sloji. Če kateri obvezni D odpade, je cel snop nemogoč po §2.

Vsak preostali snop z vsaj enim K ali J ima **strogo negativno** skupno ceno. Po seštevanju po snopih to nasprotuje zgornji nenegativni vsoti in nenegativnim vsotam cen iz §2. Vsaj en tak snop mora obstajati po MOD9_261 in začetni predpostavki.

## 4. Ponovitev

Iz imenika V s sosednjim `X-20261220-kape-isti-dvig` in po izvedbi vhodov

```sh
python -I -S -B -X utf8 ../X-20261219-kape-kompas/astra/mod9_261.py
python -I -S -B -X utf8 skupaj_kj.py
```

[Izpis](rezultati/skupaj_kj.txt) ima skupaj 6.921.851 mrež pred razcepom. Generator iz [overi_i.py](../X-20261220-kape-isti-dvig/overi_i.py) uporablja spremembo predznaka in neodvisna odmika pri x,y iz [PRAG](../X-20261220-kape-isti-dvig/PRAG.md). Globalni pregled pri K obravnava le snope brez J. Vse mešane snope pokrije zagon pri J. Številke so števci pregledanih predstavnikov, brez trditve o različnih geometrijskih snopih.

| Veja ali (število K, število J) | Mreže | Največja cena |
|---|---:|---:|
| KNN | 2.423.928 | −7.456.029 |
| KND | 2.841.765 | −3.353.342 |
| JNA | 2.648.057 | −1.035.402 |
| (1,0) | 3.397.960 | −8.713.230 |
| (2,0) | 22.635 | −8.900.124 |
| (3,0) | 117 | −2.851.698 |
| (0,1) | 3.354.906 | −230.114 |
| (0,2) | 45.387 | −15.300.144 |
| (0,3) | 136 | −16.021.658 |
| (1,1) | 22.577 | −3.034.896 |
| (1,2) | 269 | −1.026.612.426 |

Izračun uporablja standardno knjižnico in cela števila. Ločeni korak [TRINAJST](TRINAJST.md) ni potreben. Izrek pri 261 točkah ne spreminja zamrznjenih vhodov za 262.
