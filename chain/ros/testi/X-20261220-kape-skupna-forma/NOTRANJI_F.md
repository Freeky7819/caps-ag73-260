# Notranje težišče zahteva vsaj dve smeri F

Sence · 20. decembra 2026 · Nadaljevanje za 261

**Trditev ob navedenih vhodih.** Naj bo A ⊂ F₃⁷ kapa velikosti 262 in g = Σ_{x∈A} x njeno težišče. Če je g ∈ A, sta vsaj dve različni projektivni smeri s profilom **F = (101,100,61)**. To velja tudi ob prisotnosti E = (101,101,60).

Iz tega takoj sledi, da pri notranjem težišču globalna centrirana kvadratna forma M ne more biti ničelna ali oblike ℓ². Pri F je namreč g v prvem sloju in je vrednost M enaka 262−101 ≡ 2 (mod 3). V primeru M = 2ℓ² morajo manjkati E in G = (101,99,62), saj je pri obeh vrednost M enaka 1.

## Vhodi

* Po [PRVI_G](https://github.com/Freeky7819/vmes-lab/blob/4202dfc11602842fe3ae843ea6e210adc5e12921/ros/testi/X-20261220-kape-skupna-forma/PRVI_G.md) skupaj z njegovimi vhodi je v vsaki hipotetični 262-kapi navzoča vsaj ena od E in F. Za vsak pogled lahko uporabimo 196 splošnih prepovedi iz [PREOSTANE262](https://github.com/Freeky7819/vmes-lab/blob/454440acc5a046ae8e5f0333239093098bd37a8e/ros/testi/X-20261219-kape-kompas/astra/PREOSTANE262.md) in [PAS85](https://github.com/Freeky7819/vmes-lab/blob/454440acc5a046ae8e5f0333239093098bd37a8e/ros/testi/X-20261219-kape-kompas/astra/PAS85.md). V tem pregledu ni pogojnih prepovedi, ki bi zahtevale odsotnost E.
* Po [MESANI101](https://github.com/Freeky7819/vmes-lab/blob/454440acc5a046ae8e5f0333239093098bd37a8e/ros/testi/X-20261219-kape-kompas/astra/MESANI101.md), [HIST100](https://github.com/Freeky7819/vmes-lab/blob/454440acc5a046ae8e5f0333239093098bd37a8e/ros/testi/X-20261219-kape-kompas/astra/HIST100.md) in [STIRI99](https://github.com/Freeky7819/vmes-lab/blob/454440acc5a046ae8e5f0333239093098bd37a8e/ros/testi/X-20261219-kape-kompas/astra/STIRI99.md) imata pri vsakem pojavu E, F ali G oba velika sloja presek največ 83 s katerokoli 112-kapo v svoji hiperravnini. To vključuje predpostavke vseh treh dokazov.
* Ostalo geometrijo mrež, meje za število velikih nivojev, klasifikacijske predpostavke ter osnovne lokalne cene vzamemo iz [SAM_F, razdelki 1–4](https://github.com/Freeky7819/vmes-lab/blob/4202dfc11602842fe3ae843ea6e210adc5e12921/ros/testi/X-20261220-kape-skupna-forma/SAM_F.md) v obsegu, opisanem spodaj. Astrini vhodi so na `454440acc5a046ae8e5f0333239093098bd37a8e`, Sence na `4202dfc11602842fe3ae843ea6e210adc5e12921`, starejši vhodi ostanejo na tam navedenih različicah. Tu ne potrebujemo zaključka iz SAM_F ali njegove razdelitve na dve vrsti F.

## Dokaz

Predpostavimo g ∈ A in m_F ≤ 1, kjer mᵢ pomeni število smeri s profilom i. Označimo **vse** smeri E, F in G, po vrsti z indeksi 0, 1, 2. Vsaj ena je označena. Vsaka smer leži v 364 šopih, vsak par različnih smeri v natanko enem.

### Lokalni del

Za vsako označeno smer seštejemo njene cene po 364 mrežah. Polje `local` vsebuje za vsako oznako tri tabele.

1. Prvih 59 podatkov V₀,…,V₅₈ je enakih kot pri SAM_F. Za E uporabimo enako pravilo za deljivi sloj kakor pri G. Pri E je to Z velikosti 60, pri G je Y velikosti 99. Za deljivi sloj postavimo izhodišče pⱼ tako, da je vsota vseh treh pⱼ enaka nič, in za S vzamemo vektorsko vsoto tega sloja. Za F ostane pravilo z vsoto izhodišč S. Pri g ∈ A preverimo vseh 60 dovoljenih vzorcev iz SAM_F §4, skupaj s konstanto V₆₁ = 243.
2. V₅₉ = 1−364[max X ≥ 41]. Pri E velja V₆₀ = 1−364[max Y ≥ 41], pri F in G je prag 42. Pri F in G dodamo V₆₃ = 1−364[prva dva nivoja Y sta 41,41]. Utež V₆₂ in pri E tudi V₆₃ je nič. Izločimo mreže z drugim nivojem X ali Y nad 41 in za vrstice s 101 točko tudi primere, ko je prvi nivo vsaj 43, drugi pa vsaj 40.
3. Druga tabela je 54 uteži na odčitkih d,Qx,Qy,Qz. Tretja vsebuje 39 možnih nenegativnih uteži za produkte energije vrstice z indikatorjem ničle ene izmed 13 form. [PRVI_H](https://github.com/Freeky7819/vmes-lab/blob/4202dfc11602842fe3ae843ea6e210adc5e12921/ros/testi/X-20261220-kape-skupna-forma/PRVI_H.md) in [PRVI_L](https://github.com/Freeky7819/vmes-lab/blob/4202dfc11602842fe3ae843ea6e210adc5e12921/ros/testi/X-20261220-kape-skupna-forma/PRVI_L.md) utemeljujeta seštevanje po istih smereh ter minimizacijo za S = 0 in S ≠ 0. Upoštevamo vse podpise. Vsota tabele in produktov ima v obeh primerih nenegativno spodnjo mejo, ki jo program na novo izračuna.

Pri E povprečimo lokalno ceno po obeh urejenostih X,Y. Tako izbira prvega od dveh enako velikih slojev ne vpliva na ceno šopa.

### Skupni del

Uporabimo pet stolpcev v vrstnem redu E_Z, F_Y, F_Z, G_Y, G_Z. Vₐ zdaj pomeni vsoto funkcij 1_R−|R|/262 na A za sloje ustreznega stolpca. Pri g so njihove vrednosti enake koordinatam Uᵀm/262 za matriko

    U = [202     0    0    0    0]
        [  0  −100  −61    0    0]
        [  0     0    0  163  −62].

Za polji Q = `gram` in T = `T` v [potrdilu](notranji_f.json) preverimo pozitivno semidefinitnost Q in U Q Uᵀ−261 T. Po projekciji na centrirani indikator točke g iz [SAM_F §6](https://github.com/Freeky7819/vmes-lab/blob/4202dfc11602842fe3ae843ea6e210adc5e12921/ros/testi/X-20261220-kape-skupna-forma/SAM_F.md) je tako nenegativna skupna cena

    364 · (262 Σₐᵦ Qₐᵦ ⟨Vₐ,Vᵦ⟩ − mᵀ T m).

Za R = `R` dodamo

    364 · (1−m_F) Σᵢ Rᵢ mᵢ.

Ta izraz je nenegativen po predpostavki in preverjenem R ≥ 0. Smer oznake i dobi v vsakem od svojih 364 šopov dodatek Rᵢ(1−[i=F]). Neurejeni par različnih smeri z oznakama i in j dobi v edinem skupnem šopu −364(Rᵢ[j=F]+Rⱼ[i=F]). To velja tudi pri i=j. Vsota teh prispevkov je ravno zapisani izraz.

### Pokritje

Vrstni red prve označene smeri v šopu je E, F, G. Uporabimo predstavnike iz SAM_F §7 in vsem označenim prečnim smerem dodamo lastno lokalno ceno. Vsak stik dveh različnih označenih smeri preberemo v isti mreži. Izračun zaradi povprečenja pri E podvojimo.

| Začetna smer | Mreže | Največja podvojena cena |
|---|---:|---:|
| [E](rezultati/notranji_f_e.txt) | 2.966.923 | −19.581.248 |
| [F](rezultati/notranji_f_f.txt) | 3.034.619 | −15.745.994 |
| [G](rezultati/notranji_f_g.txt) | 3.079.504 | −13.645.240 |

Vsak označeni šop ima strogo negativno ceno. Ker je označena vsaj ena smer, to nasprotuje nenegativnosti vsote in dokazuje m_F ≥ 2.

## Ponovitev

Iz tega imenika s standardnim Pythonom 3.10+ po preveritvi vhodov zaženemo

```sh
python -B -X utf8 notranji_f.py E
python -B -X utf8 notranji_f.py F
python -B -X utf8 notranji_f.py G
```

[Program](notranji_f.py) brez argumentov pregleda vse tri vrstice. Iskanje je uporabilo numerično optimizacijo. Za dokaz uporabimo samo celoštevilsko preverjanje potrdila. Sklep ne izloči primera m_F ≥ 2 in ne daje nove zgornje meje za velikost kape.
