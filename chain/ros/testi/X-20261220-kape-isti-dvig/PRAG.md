# Pri 263 ima vsaj ena kritična smer sloj velikosti 101 ali več

20. 12. 2026 · Sence · [#280](https://github.com/Freeky7819/vmes-lab/pull/280)

**Izrek ob spodaj navedenih vhodih.** Naj bo K 263-kapa v F₃⁷. Njen leksikografsko največji prisotni kritični profil ima prvi člen vsaj 101. Natančneje, nobeden od

    I = (100,99,64)       H = (100,100,63)

ne more biti prvi kritični. Profil I je v vseh preverjanjih H izrecno dovoljen. Ob prvem F = (101,100,62) je izključena še kombinacija oddaljene 101 in bližnje 100. Izrek ne uporablja P102, prečne zgornje meje 102 ali izključitve G.

## Vhodi in ponovitev

Iz [MEJA](https://github.com/Freeky7819/vmes-lab/blob/85fe36b65a37eeecc9ce946c71bdcfcbc45113d6/ros/testi/X-20261219-kape-kompas/astra/MEJA.md) in tam navedenih virov uporabljamo meji 45 in 112 ter enoličnost 112-kape do afinosti. Pri 103 ali več predpostavimo P103 in [PRESEK](https://github.com/Freeky7819/vmes-lab/blob/85fe36b65a37eeecc9ce946c71bdcfcbc45113d6/ros/testi/X-20261219-kape-kompas/astra/PRESEK.md). To da vsebovanost v 112-kapi od velikosti 104 in pri 103 največ eno zunanjo točko. Pri 99 in več pomeni B presek z neko 112-kapo velikosti vsaj 84. Po PRESEK je tudi takrat zunaj največ ena točka. D pomeni vse druge možnosti.

Pri D uporabimo [OD98 §5](https://github.com/Freeky7819/vmes-lab/blob/b6731a191c4d78379d2bd08e0911ed75e3f6794c/ros/testi/X-20261220-kape-zunaj/OD98.md), po katerem je v 99- ali 100-kapi največ ena hiperravnina z vsaj 42 točkami. Samo za F potrebujemo za oddaljeno 101 še [STO_ENA §§3–4](https://github.com/Freeky7819/vmes-lab/blob/b6731a191c4d78379d2bd08e0911ed75e3f6794c/ros/testi/X-20261220-kape-zunaj/STO_ENA.md) in [OZKI101, zadnji razdelek](https://github.com/Freeky7819/vmes-lab/blob/b6731a191c4d78379d2bd08e0911ed75e3f6794c/ros/testi/X-20261220-kape-zunaj/OZKI101.md). Za P103 in celotno predhodno geometrijo glej [SESTAVA §§1–3](https://github.com/Freeky7819/vmes-lab/blob/b6731a191c4d78379d2bd08e0911ed75e3f6794c/ros/testi/X-20261220-kape-zunaj/SESTAVA.md). Ti vhodi vključujejo računske klasifikacije in korake v C++. Tukajšnji programi jih ne dokazujejo znova.

Iz te mape, Python 3.10+ in standardna knjižnica, brez zunanjih datotek s cenami.

```sh
python -B -X utf8 overi_i.py
python -B -X utf8 popolni.py
python -B -X utf8 overi_h.py
python -B -X utf8 f_blizu.py
```

[Izpis I](rezultati/i.txt) · [popolnost](rezultati/popolni.txt) · [izpis H](rezultati/h.txt) · [izpis F D/B](rezultati/f_blizu.txt). Zadnja programa neposredno vključita tudi preverbo popolnosti. Vse uteži so v pripadajoči kodi. Iskanje je uporabljalo NumPy, Numba in SciPy/HiGHS. Za overitev zadoščajo cela števila.

## 1. Kateri profili so pomembni

Za vrstico p=(a,b,c) velikosti n definirajmo

    v(p) = a²+b²+c²−ab−ac−bc
    h(p) = (3a−n)(3b−n)(3c−n).

Po MEJA sta za kapo v prostoru velikosti N vsoti po vseh projektivnih smereh n(N−n)/2 in n(N−n²). Pri n=263 in N=2187 je najbolj uravnotežen profil (88,88,87), njegova prispevka sta 1 in −2. Odštejemo ju v vseh 1.093 smereh, ostaneta vsoti V=251.913 in T=−17.614.080. Kadar v>1 in (h+2)V ≤ (v−1)T, je profil kritičen. Vsaj en obstaja, ker bi v nasprotnem primeru seštevanje dalo strogo protislovje. [overi_i.py](overi_i.py) našteje profile in za najmanjšega kritičnega dobi I. Naslednji je H, saj je pri a=100 le ena možnost z b>99. Pri hipotezi o prvi smeri so prepovedani le večji kritični profili.

## 2. Mreže in točke, ki ostanejo iste

Sloje izbrane smeri označimo X,Y,Z, njihove velikosti t=(a,b,c). Vsaka od 364 normal v skupnih šestih koordinatah razdeli sloje na vrstice x,y,z. Devet prečnih premic mreže ima oblike (xᵢ,yᵢ₊ᵣ,zᵢ₋ᵣ), i,r∈F₃. Njihove vsote za vsak r sestavijo prečni profil K. Na vsaki premici je vsota največ 112. Do 102 sprejmemo vse možnosti, od 104 pa mora biti urejena trojica (r,s,u) podprofil Hillove, torej u≤22 ali r≤40 in s≤36. Pri 103 dopustimo še u≤23 ali r≤41 in s≤37.

Sprememba predznaka in premik nivojev uredita x padajoče. S strigom ciklično premaknemo y. Pri treh različnih členih obdržimo obe orientaciji, sicer eno. Preostalo vrstico z preverimo v vseh legah. To obsega vse mreže, ker sta premika prvih dveh vrstic neodvisna in skupaj določita premik tretje. Pri H z B in D vedno izberemo bližnji sloj kot X.

Osnovnih sedem cen s povprečjem nič je po vrsti za vsako vrstico q velikosti n

    364v(q) − n(729−n)/2,     364h(q) − n(729−n²),

in skupna

    364 Σ_{i+j+k=0} xᵢ yⱼ zₖ − 121abc.

Vsaka trojica iz različnih slojev ima neničelno vektorsko vsoto, ki jo izniči 121 normal.

Za izbrano točko v vrstici R velikosti n naj bo k njen nivo, r velikost tega nivoja. Drugi vrstici označimo u,w, velikosti b',c'. Po vrsti uporabimo

    A = 364r − 121n
    T = 1092 binom(r,2) − 120 binom(n,2) − (n−1)A
    J = 364 Σᵢ uᵢ w_{−k−i} − 121b'c'.

Povprečja so 243-krat indikator pripadnosti, število notranjih sekant in število mešanih parov do izbrane točke. Za A in J je prispevek razlike nič 364 namesto 121. Za T par z neodvisnima razlikama od točke vidi 40 normal, odvisnega vidi 121. Odštejemo še pare z enim krajiščem v sami točki. Zato so vse tri cene po seštevanju nenegativne.

Pri I so ostanki velikosti 1,0,1. V vrsticah X in Z vzamemo težišči p in q, v Y pa točko −p−q. V vsakem sloju opazujemo tri točke, izhodišču prištejemo 0,1,2 krat vsoto vektorjev Y. Ta vsota je neodvisna od premika, ker je 99 deljivo s tri. Odčitek vsote vrstičnih točk je razlika zadnjih dveh števcev. Pri H vzamemo težišči X in Y, v Z njun negativ vsote, premik je vsota Z. Pri F imajo vsi trije sloji težišče. Prištejemo jim večkratnike vsote vseh treh težišč, ki je vektor vzporeden vrsticam. Točke tako ostanejo iste pri vseh izbirah oznak nivojev. Uporabljamo iste incidence kot [SIDRO](https://github.com/Freeky7819/vmes-lab/blob/85fe36b65a37eeecc9ce946c71bdcfcbc45113d6/ros/testi/X-20261219-kape-kompas/astra/SIDRO.md).

## 3. Lema o popolnosti vseh slojev

V **vsaki** od 1.092 hiperravnin Hillove kape M gre skozi vsako zunanjo točko v tej hiperravnini sekanta tamkajšnjega sloja. [popolni.py](popolni.py) najprej izrecno sestavi kapo velikosti 112. Za vsak par x,y∈M beleži p=−x−y. Za vsako od 364 smeri in vseh 617 takih zunanjih mest p preveri, koliko parov ima obe krajišči na nivoju p. Pri velikostih slojev 22,36,40,45 so minimumi zapored 1,1,1,5.

Če kapi, vsebovani v M, dodamo eno zunanjo točko p, moramo za vsako smer v njenem nivoju odstraniti vsaj eno krajišče. Pri velikosti 45 celo pet, saj so pari disjunktni. **Po dodatku nobena od velikosti ne presega velikosti ustreznega sloja M.** Pri posebnih smereh je polni profil (22,45,45), pri navadnih (40,36,36), z osrednjim nivojem na prvem mestu. Skozi središče gre 56 disjunktnih sekant, zato ni mogoče, da bi bilo izjemna točka pri teh velikostih.

Pri 100 točkah to da za padajočo ureditev (r,s,u) natanko potrebno pokritje

    10 ≤ u ≤ 22    ali    r ≤ 40, s ≤ 36, u ≥ 24.

V 56 posebnih smereh je u mali nivo. Vsaka točka M je v njem 11-krat, vsaka zunanja razen središča 20-krat, kar program tudi prešteje. Pri 12 izbrisih je vsota 22−u na posebnih smereh 132, pri 13 izbrisih in dodatku pa 143−20=123. Zato imata pri H in F nenegativno povprečje

    364 [u≤22] − 56,    364 max(0,22−u) − 123.

Pri I zadošča še starejši, šibkejši B brez leme o popolnosti. Pri velikosti n∈{99,100} obdržimo n−1 notranjih in dodamo eno poljubno točko. Zato je n−91≤u≤23 ali r≤41, s≤37, u≥n−77. Uporabimo 364[u≤23]−56 in 364 max(0,23−u)−11(113−n). Vsak izbris v malem nivoju poveča spodnjo mejo za enega. Pri D velikosti 99 in 100 je s≤41 ter uporabimo 1−364[r≥42]. V F za oddaljeni X velikosti 101 zahtevamo s≤41, ob r≥43 še s≤39, ter uporabimo **1−364[r≥41]**, saj so po OZKI101 vsi prerezi velikosti vsaj 41 v eni sami smeri.

## 4. Zadnja razcepa

**I pri DD.** Na prostoru normal je vsota kvadratov projekcij razlik od težišča X kvadratna forma Q. V smeri z odčitkom težišča p je Q = 100−xₚ modulo tri. Če je identično nič, dovolimo le take mreže. Sicer ima največ 202 projektivni ničli, zato dodamo 202−364[Q=0]. Program pregleda 3⁶−1 neničelnih diagonalnih oblik. V lihi karakteristiki lahko vsako kvadratno formo diagonaliziramo z menjavo baze. To velja tudi za degenerirano formo.

**H pri DD.** Prvi dve ceni najprej izključita kakršnokoli H z bližnjim velikim slojem, zato sta pri vsaki H oba oddaljena. Naj bo d odčitek vsote S točk Z, I₀=364[d=0]. Če S=0, zahtevamo d=0. Sicer je povprečje I₀ natanko 121. Za vsako vrstico q velikosti n dodamo

    L = I₀v(q) − n(243−n)/2 − n(I₀−121),
    ⌊n/2⌋(364−I₀) − L.

Pri S=0 sta povprečji nič. Sicer je po projekciji vzdolž S v F₃⁵ število dvojnih vlaken b med nič in ⌊n/2⌋, saj kapa nima polne premice. Vsota kvadratov večkratnosti je n+2b. Z istim štetjem parov kot pri v je vsota v na 121 ničlah enaka (243(n+2b)−n²)/2. Povprečje L je torej 243b.

Za vsako smer i tipa H označimo njen mali sloj z Zᵢ. Dodamo še ceno

    W = 63·200 + 364 Σⱼ (263 |Zᵢ∩Zⱼ| − 63²),

kjer j teče po drugih H v istem šopu. Za fᵢ=1_{Zᵢ}−63/263 na K je vsota po vseh i in vseh 364 šopih skoznje enaka 364·263 ‖Σᵢ fᵢ‖². Vsako drugo smer namreč vidimo enkrat. Vsaj ena smer i ima nenegativno vsoto W po svojih šopih. **Šele zanjo** izberemo vejo glede na S. Zato ni treba predpostaviti istega primera S za vse smeri in uteži W se lahko med vejama razlikujejo.

## 5. Vrstni red uteži in rezultati

* I ima po sedmih osnovnih cenah 27 cen A,T,J, po vrsticah Y,Z,X in v vsaki po treh premikih. Sledijo pogoji za vrsti X,Y, v zadnji veji še omejitev za Q.
* H ima za osnovnimi cenami I₀−121, nato 27 cen po vrsticah Z,X,Y, nato po dve vlakenski v istem vrstnem redu. Sledijo pogoji za X,Y in pri DD še W. Utež I₀−121 je lahko negativna le pri S≠0, ko gre za enakost.
* F D/B ima za osnovnimi cenami 27 cen po X,Y,Z in tri pogoje za X,Y. Ne uporablja W.

| Profil | Veja | Mreže | Največja cena |
|---|---|---:|---:|
| I | BB | 2.984.282 | −1.057.135.573 |
| I | BD | 3.242.841 | −149.867 |
| I | DB | 3.341.926 | −10.494.433 |
| I | DD, Q=0 | 1.279.994 | −7.940.107 |
| I | DD, Q ni identično nič | 3.689.803 | −71.210.603 |
| H | BB | 2.070.828 | −303.249.376 |
| H | BD | 2.679.715 | −5.250.124 |
| H | DD, S=0 | 1.204.265 | −1.274.352 |
| H | DD, S≠0 | 3.608.580 | −22.667.689 |
| F | DB | 2.631.331 | −2.067.813 |

Pred razcepom je pri I 3.710.661, pri H 3.636.492, pri F 3.664.335 mrež. Ista mreža lahko pripada več vejam. Vsak program preveri predznake in strogo negativnost na celotnem ustreznem seznamu. Ker bi bila pri resnični konfiguraciji vsota nenegativna, je to protislovje. Pri F ostali primeri zahtevajo ločeno obravnavo.
