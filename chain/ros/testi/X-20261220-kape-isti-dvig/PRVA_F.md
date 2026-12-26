# F ne more biti prva kritična smer pri 263

**Trditev.** Hipotetična 263-kapa nima F = (101,100,62) za svoj leksikografsko največji prisotni kritični profil. Profilov G, H in I ne prepovemo. Uporabljamo iste geometrijske vhode kot v [PRAG](PRAG.md), vključno s P103, in [Astrin BLIZUEF263](https://github.com/Freeky7819/vmes-lab/blob/4f5e8233d141c29e16ad49395ca3e236b900eec6/ros/testi/X-20261219-kape-kompas/astra/BLIZUEF263.md) v #268. P102 tu ni potreben.

Ob predpostavki o prvi F je v **vsaki** smeri tipa F prvi sloj oddaljen po BLIZUEF263, zato je po [f_blizu.py](f_blizu.py) in [PRAG §3–5](PRAG.md) oddaljen tudi drugi. Tako dobimo odvisnosti brez kroga. V nadaljevanju izločimo zadnjo možnost DD.

## Pet visokih profilov

[visoki.py](visoki.py) dokaže, da ob odsotnosti vseh kritičnih profilov z največjim členom nad 101 ni nobene smeri z urejenim profilom

    (a,96,167−a), 108 ≤ a ≤ 112.

Ti profili so nekritični. Za vsakega bi bil prvi sloj vsebovan v 112-kapi po že znani dopolnitvi iz vhodov [PRAG](PRAG.md). Zato je vsak njegov profil podprofil Hillovega, po padajoči ureditvi (r,s,u) torej u≤22 ali r≤40 in s≤36. Spodnji meji u≥a−90 in u≥a−76 sledita iz vsote. Povprečje vsake izmed naslednjih dveh cen je nič

    364[u≤22] − 56,
    364 max(0,22−u) − 11(112−a).

Natanko 56 smeri je posebnih in vsak izbris zmanjša mali nivo enajstkrat. Na drugih je minimum večji od 22. Zato sta uteži obeh cen lahko poljubnega predznaka. Zadošča sedem osnovnih enačb iz PRAG in prva ali obe navedeni. Prečni pogoj je šibkejši kakor v naslednjem koraku in je enak funkciji `valid` v [overi_i.py](overi_i.py).

| a | Preverjene mreže | Največja cena |
|---:|---:|---:|
|108|938.064|−170.518.886|
|109|626.549|−49.299.809|
|110|427.951|−271.147.812|
|111|220.128|−150.253.519|
|112|113.398|−53.071.340|

## Vsi pogledi F na isti šop

[prva_f.py](prva_f.py) ohrani vse nekritične profile razen zgornjih petih. Pri prečnih slojih z vsaj 103 točkami uporabi lemo o popolnosti iz PRAG §3. Zato zahtevamo podprofil Hillovega tudi pri eni zunanji točki. V vsaki smeri F v danem šopu preverimo pravila za oddaljeno 101 in 100 iz PRAG ter jo vzamemo kot svoj pogled. Vrstice novega pogleda so tri vzporedne prečne premice, po velikosti padajoče. Vsaka permutacija treh nivojev je afina nad F₃.

Za pogled uporabimo naslednji vektor. Indeksi se začnejo pri 0.

* 0–6 so tri dvojice osnovnih momentov in ena enačba za mešane trojice.
* 7 je 364[d=0]−121, kjer je d vsota odčitkov treh težišč p,q,r. To so x₂−x₁, y₁−y₂, z₂−z₁ po modulu tri. Vsota težišč je vektor vzporeden slojem, zato ima cena nenegativno povprečje.
* 8–58 so trije bloki po 17 cen za X, Y, Z. Za vsakega od treh premikov težišča za 0,d,2d uporabimo A,T,J iz PRAG §2, nato ⌊n/2⌋(243−A)−T in min(b′,c′)(243−A)−J. Slednji sta po seštevanju nenegativni. Če je točka v kapi, skoznjo ni sekant ali mešanih parov. Sicer so krajišča v posameznem štetju disjunktna in 243−A ima povprečje 243. Na koncu vsakega bloka sledita dve vlakenski ceni iz PRAG §4 z vektorjem, katerega odčitek je d. Veljata pri ničelnem in neničelnem vektorju.
* 59 in 60 sta 1−364[max x≥41] in 1−364[max y≥42] po OZKI101 in OD98.
* 61 je W iz PRAG §4 za velikost 62 in družino vseh F, torej 62·201 + 364 Σⱼ (263|Zᵢ∩Zⱼ|−62²).
* 62–87 so cene za vse neničelne trojice koeficientov v F₃³ v leksikografskem vrstnem redu. Vsote kvadratov odčitkov glede na pripadajoče težišče so X′=101−xₚ, Y′=100−y_q in Z′=62−zᵣ modulo tri. Za vsako linearno kombinacijo teh kvadratnih form uporabimo 486−364 Q, kjer je Q njen ostanek 0,1,2. Vsota teh ostankov po projektivnih smereh je največ 486, kar program preveri za vse diagonalne oblike v šestih razsežnostih. Vključno z ničelno je to veljavna meja za vse forme, ker je značilnost liha.

Za W je nenegativna vsota zagotovljena po vseh smereh F in njihovih šopih skupaj. Zato za **vsak šop** seštejemo cene vseh pogledov F. V vsoti po šopih, ki vsebujejo vsaj eno F, nastopi vsak par (smer F, šop skoznjo) natanko enkrat. Ob obstoju F je vsota neprazna in mora biti nenegativna. Na vsaki dovoljeni mreži je strogo negativna.

## Ponovitev

Iz imenika tega preizkusa s Pythonom 3.10+ in standardno knjižnico po preverbi vhodov in ukazih iz PRAG.

```sh
python -B -X utf8 prva_f.py
```

[Izpis](rezultati/f.txt) vključuje ponovitev popolnosti in petih visokih profilov. Osnovnih mrež je 3.513.482, po pogojih 3.428.249. Ena F se pojavi na 3.391.046 mrežah, dve na 37.147, tri na 56. Največja cena šopa je **−44.043.053**. Števila so za naštevanje z izbrano začetno smerjo, ne za neizomorfne šope.

**Kontrola.** V prvem poskusu overitve je pri 103 obveljala šibkejša podpora za eno izjemo iz prejšnje naloge. Mreža ((38,33,30),(41,41,18),(18,29,15)) je dala +796.590.195. Na njej je prečni profil (41,33,29) velikosti 103. Tega izključi prav lema o popolnosti. Sedanji program eksplicitno preveri lemo in zahteva pravilno podporo. Ločen [kontrolni program](kontrola264.py) uporabi izvirni prečni pogoj iz [H264](https://github.com/Freeky7819/vmes-lab/blob/b6731a191c4d78379d2bd08e0911ed75e3f6794c/ros/testi/X-20261220-kape-zunaj/H264.md) in dobi [vsa tri stara štetja](rezultati/kontrola264.txt).
