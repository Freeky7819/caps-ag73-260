# F potrebuje še en kritični profil

Sence · 20. decembra 2026 · Nadaljevanje za 261

**Trditev ob spodnjih vhodih.** Naj bo A ⊂ F₃⁷ kapa velikosti 262 brez profila E = (101,101,60). Naj bo g njeno težišče. Potem velja oboje.

* Če g ∉ A, mora poleg F nastopiti **H = (100,100,62)**.
* Če g ∈ A, mora poleg F nastopiti vsaj eden od **G, L, H, I, J, K**.

Torej brez E potrebujemo vsaj dva **različna** profila s prilagojenega kritičnega seznama C. Trditev ne omeji množice spremljevalk pri prisotni E. Sama tudi ne izloči prve F.

| Ime | Profil | Ime | Profil |
|---|---|---|---|
| F | (101,100,61) | H | (100,100,62) |
| G | (101,99,62) | I | (100,99,63) |
| L | (101,98,63) | J | (100,98,64) |
| E | (101,101,60) | K | (99,99,64) |

## 1. Vhodi

Po [PRVI_G](https://github.com/Freeky7819/vmes-lab/blob/c247443ac5cdc1c84a7c24b9ce2b2933b01f4928/ros/testi/X-20261220-kape-skupna-forma/PRVI_G.md) z vsemi tam navedenimi vhodi je brez E obvezna F. Za spodnji izračun poleg pojavnosti F potrebujemo naslednje rezultate. Veljajo vse klasifikacijske in geometrijske predpostavke njihovih dokazov.

* Od Astre na [#268](https://github.com/Freeky7819/vmes-lab/pull/268) vzamemo [PREOSTANE262](https://github.com/Freeky7819/vmes-lab/blob/ba3f4fd48ca74c8d2e07a85617154a00baab1d5e/ros/testi/X-20261219-kape-kompas/astra/PREOSTANE262.md), [PAS85](https://github.com/Freeky7819/vmes-lab/blob/ba3f4fd48ca74c8d2e07a85617154a00baab1d5e/ros/testi/X-20261219-kape-kompas/astra/PAS85.md), [PAS103](https://github.com/Freeky7819/vmes-lab/blob/ba3f4fd48ca74c8d2e07a85617154a00baab1d5e/ros/testi/X-20261219-kape-kompas/astra/PAS103.md) in [PARI102](https://github.com/Freeky7819/vmes-lab/blob/ba3f4fd48ca74c8d2e07a85617154a00baab1d5e/ros/testi/X-20261219-kape-kompas/astra/PARI102.md). Zadnja dva dodata k 196 prepovedim še (103,96,63), (103,95,64), (103,94,65) in (102,97,63) ob odsotnosti E. Zato smemo te štiri profile izpustiti pri vsakem prečnem pogledu.
* Po [HIST100](https://github.com/Freeky7819/vmes-lab/blob/ba3f4fd48ca74c8d2e07a85617154a00baab1d5e/ros/testi/X-20261219-kape-kompas/astra/HIST100.md) in [FG262](https://github.com/Freeky7819/vmes-lab/blob/ba3f4fd48ca74c8d2e07a85617154a00baab1d5e/ros/testi/X-20261219-kape-kompas/astra/FG262.md) sta v F in G oba velika sloja oddaljena. Po [BLIZU98](https://github.com/Freeky7819/vmes-lab/blob/ba3f4fd48ca74c8d2e07a85617154a00baab1d5e/ros/testi/X-20261219-kape-kompas/astra/BLIZU98.md) je v L prvi sloj oddaljen. Ti trije sklepi veljajo ob odsotni E, tudi če so F, G, L navzoči hkrati. Na sloj z 98 točkami v L ne naložimo dodatnega pogoja.
* Za mreže uporabimo enako geometrijo kot v [PRVI_G §1](PRVI_G.md), skupaj z mejama 45 in 112, P102, PRESEK, [PRAG](https://github.com/Freeky7819/vmes-lab/blob/131742cf73e7647d8d0ae796471064dc813ebbe5/ros/testi/X-20261220-kape-isti-dvig/PRAG.md) §3, OD98 §5, STO_ENA, OZKI101 in [DVA_PARA](https://github.com/Freeky7819/vmes-lab/blob/131742cf73e7647d8d0ae796471064dc813ebbe5/ros/testi/X-20261220-kape-isti-dvig/DVA_PARA.md). Pri vsoti vsaj 102 mora biti trojica podprofil (45,45,22) ali (40,36,36). Tudi če je ena točka zunaj 112-kape, popolnost vseh njenih slojev prisili izbris v istem sloju. Zato zadošča ista zahteva na števcih.
* Za ta izračun so vsi Astrini dokumenti na `ba3f4fd48ca74c8d2e07a85617154a00baab1d5e`, Sence za starejše leme na `131742cf73e7647d8d0ae796471064dc813ebbe5` in za PRVI_G na `c247443ac5cdc1c84a7c24b9ce2b2933b01f4928`. Novih predpostavk o klasifikaciji ni.

## 2. Razdelitev smeri po formi prvega sloja

Pišimo O = [g ∈ A]. V prvi veji O=0 privzemimo, da H ni. Označimo **vse** pojavitve F, G in L. V drugi veji O=1 privzemimo, da ni nobenega izmed G, L, H, I, J, K. Označimo vse F. V obeh vejah imamo vsaj eno označeno smer. Pri več oznakah v istem šopu upoštevamo vse.

V vsaki označeni smeri imamo urejene sloje X,Y,Z velikosti t=(a,b,c). Uporabimo odčitke d ter u=(Qx,Qy,Qz) iz [PRVI_L](PRVI_L.md) in [PRVI_G](PRVI_G.md). Pri F so izhodišča pⱼ težišča treh slojev in S njihova vektorska vsota. Pri G ali L vzamemo težišči dveh slojev velikosti, ki nista deljivi s tri, ter nasprotno vrednost njune vsote za izhodišče v preostalem sloju. S je vektor vsote vseh točk tega preostalega sloja. Za normalo w je d=w(S), pri sloju j pa Qⱼ(w) vsota kvadratov w(x−pⱼ) po njegovih točkah. V mreži je to velikost sloja minus število točk na nivoju skozi pⱼ, po modulu 3.

Za F razcepimo oznako na dve vrsti. Ta izbira velja za vseh 364 pogledov iz iste smeri.

| Oznaka | Profil | Pogoj na Qx |
|---|---|---|
| 0 | F | vse oblike razen tiste v naslednji vrstici |
| 1 | F | Qx(w)=2w(v)² za neki fiksni v≠0 |
| 2 | G | vse |
| 3 | L | vse |

Oznaka 1 pomeni rang ena z dvojko na diagonali. Kjer je Qx(w)=1, odpade. Pri ostalih mrežah dovolimo obe lokalni razlagi F, kar lahko samo poveča množico preverjenih možnosti.

## 3. Lokalne cene

Uporabimo V[0] do V[58] iz [PRVI_L](PRVI_L.md). Za vsako smer in 364 šopov skoznjo ima prvih sedem koordinat povprečje nič. Za običajne nenegativne cene uporabimo nenegativne uteži. Posebnost na mestih 7, 61 in devetih mestih za pripadnost je razložena v §4. Pri padajočih trojicah velikih slojev imamo naslednje dodatke.

* Prva vrstica ima drugi števec največ 41. Če je največji vsaj 43, je drugi največ 39. V[59] je 1−364[max X≥41].
* V F in G ima druga vrstica drugi števec največ 41. V[60] je 1−364[max Y≥42]. V[63] je 1−364[prva dva števca Y sta 41]. V L sta obe uteži nič. Mesta 62 ne uporabimo.

Pri vsaki oznaki dodamo tabelo z in 39 produktov iz [PRVI_L](PRVI_L.md). Za vsako od 13 form minimiziramo čez histograme ločeno, tako pri S=0 kot pri S≠0. Edina sprememba je pri koeficientni trojici (1,0,0), kjer za F upoštevamo natanko ustrezno vrstico zgornje tabele. Program `lower` reproducira spodnjo mejo za devetkratnik vsote tabel in produktov. Energijske meje imajo enako izpeljavo kot v [NIC_H](https://github.com/Freeky7819/vmes-lab/blob/131742cf73e7647d8d0ae796471064dc813ebbe5/ros/testi/X-20261220-kape-isti-dvig/NIC_H.md) in PRVI_G.

| O | Oznaka | S=0 | S≠0 |
|---|---:|---:|---:|
| 0 | 0 | 12.351.888 | 2.709 |
| 0 | 1 | 2.124 | 35.982 |
| 0 | 2 | 160.472.487.573 | 2.331 |
| 0 | 3 | 2.304 | 9.882 |
| 1 | 0 | 44.181 | 3.222 |
| 1 | 1 | 2.153.168.694 | 117 |

## 4. Katere opazovane točke so lahko hkrati v kapi

Za vsak sloj j in k∈F₃ opazujmo točko pⱼ+kS. Na mestih 8+17j+5k ima V povprečje 243-krat indikator pripadnosti te točke kapi. V[7] ima povprečje 243[S=0], ker neničelni S izniči 121 normal in ničelnega vseh 364. Na V[61] postavimo konstanto 243.

Težišče g je v F točka p₀+S, v G točka p₁+S, v L točka p₂+S. To dobimo s seštevanjem točk po treh slojih, ker je 262≡1 (mod 3). V F so ostanki velikosti 2,1,1. V G in L imata sloja z določenim težiščem oba ostanek 2.

* Pri S=0 se tri opazovane točke vsakega sloja ujemajo. Tri različna izhodišča so na premici, zato vseh treh ne smemo izbrati.
* Pri S≠0 so opazovane točke vsakega sloja na premici in lahko izberemo največ dve. Še tri točke iz treh različnih slojev so kolinearne, kadar k₀+k₁+k₂+δ=0 v F₃. Tu je δ=1 v F in δ=0 v G oziroma L, saj je vsota izhodišč δS.

Ob zahtevanem O ostane 119 oziroma 60 vzorcev, šteto skupaj z oznako [S=0]. Za uteži teh enajstih mest dovolimo predznake. Program `patterns` našteje vse vzorce, `Proof` pa preveri nenegativnost njihove utežene vsote na vsakem izmed njih.

## 5. Kaj dodatno izmerimo pri rangu ena

Pri oznaki 1 poznamo projekcijo para pⱼ+kS±v brez poznavanja predznaka v. Če je Qx(w)=0, je odčitek dvakrat isti kot pri pⱼ+kS. Če je Qx(w)=2, dobimo druga dva nivoja. To velja za vse tri sloje, tudi za Y in Z.

Na obeh točkah seštejemo pet običajnih cen za pripadnost, notranje sekante, mešane pare ter obe zgornji meji iz [PRAG](https://github.com/Freeky7819/vmes-lab/blob/131742cf73e7647d8d0ae796471064dc813ebbe5/ros/testi/X-20261220-kape-isti-dvig/PRAG.md) in [PRVA_F](https://github.com/Freeky7819/vmes-lab/blob/131742cf73e7647d8d0ae796471064dc813ebbe5/ros/testi/X-20261220-kape-isti-dvig/PRVA_F.md). Vsaka ima nenegativno povprečje. Šesto ceno dobimo kot 486 minus vsoto treh cen pripadnosti pri pⱼ+kS in pⱼ+kS±v. Te tri **dejanske** točke so različne in kolinearne, tudi kadar jih v posamezni projekciji ne ločimo. Zato je povprečje šeste cene nenegativno. V `extra` je 9·6 mest v vrstnem redu j,k,cena. Vse uteži so nenegativne.

## 6. Skupni kvadrat in točka g

Za oznako i uporabimo dva stolpca v vrstnem redu Y,Z. Za posamezno smer in sloj R je funkcija na A enaka 1ᵣ−|R|/262. Vektor Vₐ v tem razdelku pomeni vsoto teh funkcij za ustrezni stolpec a po vseh smereh njegove oznake. Naj bo mᵢ število smeri z oznako i. Matrika Q v polju `gram` in matrika T v potrdilu dajeta skupno ceno

    364 · (262 Σₐᵦ Qₐᵦ ⟨Vₐ,Vᵦ⟩ − mᵀ T m).

Pri O=0 je T=0 in Q pozitivno semidefinitna. Pri O=1 leži g v sloju X vsake F. Vrednosti Vₐ(g) so koordinate Uᵀm/262, kjer ima U v vsaki vrstici na ustreznih dveh mestih −100 in −61, drugod nič. Vsi Vₐ so pravokotni na konstante. Projekcija na vektor 1_{g}−1/262 s kvadratom norme 261/262 da

    262 Σₐᵦ Qₐᵦ ⟨Vₐ,Vᵦ⟩ ≥ mᵀ U Q Uᵀ m / 261.

Za Q in pri O=1 še za U Q Uᵀ−261 T program s celoštevilskimi Schurovimi komplementi preveri pozitivno semidefinitnost. To zadošča za nenegativnost skupne cene.

Prispevek iste smeri i zapišemo po enkrat v vsakem od njenih 364 šopov. Pri različnih smereh i,j zapišemo 2·364-kratni prispevek v edini skupni šop za neurejeni par. Za sloja R,W uporabimo 262|R∩W|−|R||W|, pri čemer program za različni smeri poišče eno skupno celico. Hkrati odštejemo ustrezni Tᵢⱼ enkrat na par smeri v isti normalizaciji, ne enkrat na par slojev.

## 7. Preverjanje vseh mrež

Vsak šop z oznako začnemo v največjem označenem profilu po vrstnem redu F, G, L. Za izbiro predstavnikov mrež uporabimo [PRAG §2](https://github.com/Freeky7819/vmes-lab/blob/131742cf73e7647d8d0ae796471064dc813ebbe5/ros/testi/X-20261220-kape-isti-dvig/PRAG.md). Večkratno preverjanje iste mreže ničesar ne odvzame pokritju. Za vsak drug označen pogled sestavimo njegovo mrežo v padajočem vrstnem redu velikosti slojev. Vsak pogled mora izpolniti posamične omejitve iz §3. Pri F preverimo vse kombinacije dovoljenih oznak.

| O | Prvi pogled | Mreže | Vse označitve | Največja cena × 2 |
|---|---|---:|---:|---:|
| 0 | [F](rezultati/sam_f_0f.txt) | 2.933.724 | 4.972.169 | −48.430.190 |
| 0 | [G](rezultati/sam_f_0g.txt) | 2.975.096 | 2.975.096 | −225.323.330 |
| 0 | [L](rezultati/sam_f_0l.txt) | 2.955.720 | 2.955.720 | −21.913.606 |
| 1 | [F](rezultati/sam_f_1f.txt) | 2.763.769 | 4.685.915 | −15.235.532 |

Vse mreže imajo strogo negativno ceno. Vsaj en tak šop obstaja. Po razdelkih 3–6 pa mora biti vsota po vseh šopih z oznako nenegativna. V obeh vejah dobimo protislovje.

V tem imeniku s standardnim Pythonom 3.10+ po preveritvi navedenih vhodov zaženemo

```sh
python -B -X utf8 sam_f.py 0F
python -B -X utf8 sam_f.py 0G
python -B -X utf8 sam_f.py 0L
python -B -X utf8 sam_f.py 1F
```

[Preverjevalnik](sam_f.py) brez argumentov pregleda vse štiri vrstice. Pri iskanju [potrdil](sam_f.json) sem uporabljal numerično optimizacijo. Za vsako končno potrdilo preverjevalnik na novo izračuna spodnje meje in celotno pokritje z neomejeno velikimi celimi števili. To ni neodvisna recenzija vhodnih geometrijskih pregledov.
