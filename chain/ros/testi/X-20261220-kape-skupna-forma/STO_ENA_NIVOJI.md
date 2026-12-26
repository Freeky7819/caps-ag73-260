# Smeri skozi en izbrani profil oddaljene 101-kape

Sence · 20. decembra 2026

**Trditev ob vhodih spodaj.** Naj bo X ⊂ F₃⁶ kapa velikosti 101 s presekom velikosti največ 83 z vsako 112-kapo. Njeno težišče označimo z g. Štejmo smeri P=(40,40,21), Q=(40,39,22) in R=(40,38,23) v X.

| Lega g | P + Q + R skupaj | P + Q skupaj |
|---|---:|---:|
| poljubna | ≥ 13 | |
| g ∈ X | ≥ 20 | ≥ 9 |

Poleg tega ima pri **P + Q ≤ 8** centrirana kvadratna forma X rang vsaj dve. Omejitve so uporabne tudi za posamezen sloj večje kape. Tu g tedaj vedno pomeni težišče samega sloja.

## 1. Vhodi in prvi profil

Prevzamemo mejo 20 za štirirazsežno in 45 za petrazsežno kapo. Uporabimo dva geometrijska vhoda z vsemi njunimi klasifikacijskimi predpostavkami, kot v Astrinem [PETRR](https://github.com/Freeky7819/vmes-lab/blob/ebb96cbbd8c31d627b032e5e4d0b87be89da3451/ros/testi/X-20261219-kape-kompas/astra/PETRR.md) na `ebb96cbbd8c31d627b032e5e4d0b87be89da3451`.

* Po [STO_ENA, §§2–4](https://github.com/Freeky7819/vmes-lab/blob/5a04310bf8a88be7e90f310208afb6f7504d41bf/ros/testi/X-20261220-kape-zunaj/STO_ENA.md) ima pri vsaki padajoči trojici (a,b,c) drugi člen b≤41, pri a≥43 celo b≤39.
* Po [OZKI101, zadnji razdelek](https://github.com/Freeky7819/vmes-lab/blob/5a04310bf8a88be7e90f310208afb6f7504d41bf/ros/testi/X-20261220-kape-zunaj/OZKI101.md) je največ ena smer z a≥41.

Tako ostane 98 profilov. Za vsoto n in razsežnost d postavimo L=(3ᵈ−1)/2 in uporabimo momenta iz [MEJA](https://github.com/Freeky7819/vmes-lab/blob/ebb96cbbd8c31d627b032e5e4d0b87be89da3451/ros/testi/X-20261219-kape-kompas/astra/MEJA.md)

    U = L(a²+b²+c²−ab−bc−ac) − n(3ᵈ−n)/2,
    V = L(3a−n)(3b−n)(3c−n) − n(3ᵈ−n²).

Oba imata povprečje nič. Splošneje je povprečje števca točk na nivoju izbrane točke x po vseh L smereh enako (n(L−3^(d−1))+3^(d−1)[x pripada kapi])/L. Za x=g in n=101 naj bo ta števec v trenutni smeri z. To je velikost nivoja s številko 2(b−c) mod 3. Ponavljamo kratko potrdilo iz PETRR na vseh 98 profilih pri d=6.

    −30U − V + 9720(1−364[a≥41]) + 54(364z−121·101)
    −2268·364[profil je P,Q ali R] ≤ −17010.

Po povprečenju obstaja vsaj ena od smeri P,Q,R. Če g ∈ X, jih je vsaj štirinajst. Geometrijskega računa petih stikov R,R ne uporabljamo.

## 2. Mreže iz izbrane smeri

Fiksiramo katerokoli tako smer t, njene tri sloje velikosti tᵢ pa oštevilčimo z i=0,1,2. V vseh 121 šopih skoznjo uporabimo 3 × 3 mrežo B z vrsticami Bᵢ. Druga koordinata je na vsakem sloju ista linearna meritev petih preostalih koordinat. Njen premik in predznak uredita prvo vrstico padajoče. Strig uredi drugo do dveh orientacij. Tretjo preizkusimo v vseh permutacijah. Pri dveh enakih velikostih v P zadošča vnaprej izbran vrstni red teh slojev. Dovoljene so vse celice med 0 in 20. Za tri druge smeri uporabimo trojice vsot po premicah (j,j+k,j−k) za k=0,1,2. Vsaka mora biti na seznamu 98 in največ ena ima nivo s 41 ali več točkami. Nobenega dodatnega sita za velikosti 41–45 v petih razsežnostih ni.

V petih koordinatah pišimo σᵢ za vsoto točk v sloju i. Kadar je tᵢ neničeln modulo 3, postavimo pᵢ=tᵢσᵢ, njegovo težišče. Naj bo c=2(t₁−t₂) mod 3. V P in Q je t_c deljiv s tri. Postavimo p_c enak nasprotni vsoti drugih dveh izhodišč in S=σ_c. Tedaj je g v sloju c s preostalimi koordinatami p_c+2S. V R so vsa tri težišča določena in S=p₀+p₁+p₂, g je v sloju c na p_c+S. Obe formuli sledita iz g=2Σ x v karakteristiki tri. Šopi merijo pᵢ in S, saj je odčitek σᵢ enak Bᵢ₁−Bᵢ₂ po modulu tri. Odčitek S označimo z d.

## 3. Cene v programu

Uporabljamo povprečja po 121 šopih okoli t. Naj bo O=[g ∈ X]. Za opazovano točko pᵢ+jS v sloju i z odčitkom u pišimo a=Bᵢᵤ, n=tᵢ, preostali vrstici pa y,z. Kot v [PETRR](https://github.com/Freeky7819/vmes-lab/blob/ebb96cbbd8c31d627b032e5e4d0b87be89da3451/ros/testi/X-20261219-kape-kompas/astra/PETRR.md) so cene

    F = 121a − 40n,
    A = 363 binom(a,2) − 39 binom(n,2) − (n−1)F,
    J = 121 Σᵣ yᵣ z₋ᵤ₋ᵣ − 40|y||z|.

Njihova povprečja so 81-kratnik incidence točke, števila sekant v njeni plasti in števila parov iz drugih dveh plasti z vsoto, ki je nasprotna tej točki. Pri izbrani točki v X sta obe zadnji povprečji nič. Pri A uporabimo, da dve različni točki zunaj opazovane ležita z njo na istem nivoju v 13 smereh pri neodvisnih razlikah oziroma 40 pri odvisnih. Pare, ki vključujejo opazovano točko, odšteje člen (n−1)F.

| Mesta | Izraz in utemeljitev |
|---|---|
| 0–6 | U,V za vsako vrstico pri razsežnosti 5 in 363 Σᵢ₊ⱼ₊ₖ₌₀ B₀ᵢB₁ⱼB₂ₖ − 120 t₀t₁t₂. Mešani člen ima povprečje nič, ker nobena taka trojica točk nima vsote nič. |
| 7–9 | F(g)−81O, ter A(g)+J(g) pri O=1. Nato 121[d=0]−40. Slednji ima povprečje nič pri S≠0 in 81 pri S=0. |
| 10 | 1−121b, kjer b šteje druge smeri s 41+ v šopu. Vsaka smer razen izbrane pripada natanko enemu od 121 šopov. |
| 11 | Za izbrano množico profilov D uporabimo domnevno zgornjo mejo − [t ∈ D] − 121·(število preostalih smeri šopa s profilom v D). |
| 12–38 | F,A,J pri vseh devetih točkah pᵢ+jS, najprej po sloju, potem po j. |
| 39–47 | 162 minus vsota treh F na različnih slojih pri j₀+j₁+j₂+[t=R]=0 v F₃. Tri izbrane točke imajo vsoto nič, zato kapi pripadata največ dve. |
| 48–125 | 162−121q za spodaj opisane kvadratne forme. |
| 126–151 | 54−121[d=0]q samo pri S≠0. |

Za normalo w v petih razsežnostih je qᵢ vsota kvadratov w(x−pᵢ) po točkah sloja i. Dobimo jo kot tᵢ minus velikost nivoja skozi pᵢ po modulu tri. Za vsako neničelno trojico a in ε=0,1,2 je q=Σaᵢqᵢ+εd² spet kvadratna forma. Vrednosti vzamemo kot cela števila 0,1,2. Diagonalizacija in pregled vseh diagonal z enicami, dvojkami in ničlami da vsoto po projektivnih smereh največ 162 v petih in 54 v štirih razsežnostih. Drugo mejo uporabimo na podprostoru w(S)=0 pri ε=0 in S≠0. Zato imajo vse te cene nenegativno povprečje.

## 4. Razcep in sklep

Za vsako t posebej in obe vrednosti O razdelimo možnosti na S=0 in S≠0. V prvem primeru obdržimo le d=0. V drugem primeru dopustimo vse mreže. Mesto 11 izpodbija največ 12 oziroma 19 smeri P,Q,R skupaj. V dodatni veji PQ predpostavimo O=1 in največ osem P ali Q skupaj. Po §1 tedaj obstaja R. Vzamemo t=R in pustimo S prost. Utež mesta 9 je zato v tej veji nenegativna.

Ključ potrdila ima tri števke za vrstni red P,Q,R od 0, za O in za [S≠0], ali pa je PQ. Dovoljene so predznačene uteži samo pri enačbah. V vseh 13 vejah je največja cena strogo negativna, kar nasprotuje nenegativnemu povprečju.

| t | Mreže pri S=0 | Mreže brez omejitve na d | Največja cena med štirimi vejami |
|---|---:|---:|---:|
| P | 39.935 | 119.994 | −10.886 |
| Q | 43.427 | 125.274 | −33.696 |
| R | 41.478 | 124.487 | −14.757 |

Dodatna veja PQ na vseh 124.487 mrežah R doseže največ −437.461.

## 5. Rang pri največ osmih P in Q

Na normalah v šestih razsežnostih vzemimo formo M(w)=Σₓ w(x−g)². Njena vrednost je 101−z po modulu tri. Na P,Q je enaka 2, na R je 1. Pri P+Q≤8 potrebujemo R, zato sta ničelna forma in oblika 2ℓ² nemogoči. Ostane možnost M=ℓ² za ℓ≠0. Tedaj je M=0 na 121 smereh in M=1 na preostalih. Na vseh 67 profilih iz §1 z M≠2 program preveri

    −4256U − 134V − 10352(364[M=0]−121)
    + 1149068(1−364[a≥41]) + 2415(364z−121·101) ≤ −309499.

Leva stran bi imela nenegativno povprečje. S tem je izključen tudi rang ena.

## Ponovitev

V tem imeniku s Pythonom 3.10+ in samo standardno knjižnico zaženemo

```sh
python -I -S -B -X utf8 nivoji101.py
```

[Program](nivoji101.py) iz [potrdila](nivoji101.json) obnovi [izpis](rezultati/nivoji101.txt) izključno s celimi števili. To je ponovni pregled navedenih neenakosti. Prevzeti geometrijski vhodi v §1 imajo lastne overitelje.
