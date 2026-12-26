# Pri 261 točkah odpade prvi K z obema mogočima vsotama točk

**Trditev ob vhodih spodaj.** Naj C pomeni seznam 136 iz [MOD9_261](MOD9_261.md). V hipotetični 261-kapi v F₃⁷ leksikografsko največji prisotni profil iz C ne more biti K=(99,99,63). Tako za izbiro prve smeri ostane **135** profilov, pri ničelni vsoti točk največ **49**. K je najmanjši iz C. Če je navzoč še večji profil iz C, je K v drugih smereh še vedno dovoljen.

[Potrdilo](prvik261.json) · [overitelj](prvik261.py) · [izpis](rezultati/prvik261.txt)

    python -I -S -B -X utf8 mod9_261.py
    python -I -S -B -X utf8 prvik261.py

Prvi ukaz dokaže zadostnost seznama C. Pri sami izločitvi K zadostuje definicija C. Drugi ukaz pregleda vse potrebne mreže z običajnimi celimi števili. Uteži so bile poiskane z linearnim programiranjem. Pri overitvi uporabljamo samo standardno knjižnico.

## Kaj privzamemo

* Meji 45 in 112, afina enoličnost 112-kape M in njeni prerezi iz [BLIZU](BLIZU.md). Po [PRESEK](PRESEK.md) ima bližnja 99-kapa N, torej taka s presekom vsaj 84 z neko M, zunaj te M največ eno točko. Vsak sloj M je popoln v svoji hiperravnini po [PRAG §3](https://github.com/Freeky7819/vmes-lab/blob/a4d6a6dfb3a52689b95f2f0880fdd4d0c74b02c4/ros/testi/X-20261220-kape-isti-dvig/PRAG.md). Zato so velikosti nivojev bližnje 99-kape omejene z ustreznimi velikostmi pri M. Če na neki nivo pride zunanja točka, mora tam manjkati vsaj ena točka M.
* Od velikosti **104** naprej je vsaka 6-kapa vsebovana v 112-kapi. Zadošča že pot prek P103 in PRESEK iz [VERIGA262 §2](VERIGA262.md). Prečnih trojic z vsoto pod 104 na ta način sploh ne omejimo. Torej tudi nova izločitev oddaljenih 101-kap ni potrebna.
* Pri oddaljeni 99-kapi D, torej s presekom največ 83 z vsako M, je po [OD98 §5](https://github.com/Freeky7819/vmes-lab/blob/a4d6a6dfb3a52689b95f2f0880fdd4d0c74b02c4/ros/testi/X-20261220-kape-zunaj/OD98.md) skupaj največ en nivo z vsaj 42 točkami. **Dodatni geometrijski vhod samo pri DD** je [DVA_PARA Senc](https://github.com/Freeky7819/vmes-lab/blob/a4d6a6dfb3a52689b95f2f0880fdd4d0c74b02c4/ros/testi/X-20261220-kape-isti-dvig/DVA_PARA.md) pri 99. Po njem ima D največ eno smer (41,41,17). Za njegovo ponovitev sta v imeniku `X-20261220-kape-isti-dvig` pri S=a4d6a6dfb3a52689b95f2f0880fdd4d0c74b02c4 potrebna `python -B -X utf8 osem.py 3` in `python -B -X utf8 dva_para.py` z NumPy in Numba. Tega dodatnega geometrijskega računa tukaj nismo znova izvedli. Vhod ni potreben za verigo do **261**.
* Že brez DVA_PARA dobimo naslednji alternativni sklep. Ob prvem K sta oba velika sloja pri **vsakem** K oddaljena. Nek tak sloj bi moral imeti dve različni smeri (41,41,17), sicer velja isti dokaz DD. Ker je 2·82−99=65>4·16, se torej v njem dve hiperravnini s po 41 točkami sekata v vsaj **17** točkah.

## Skupna cena

Za smer e s profilom K označimo nivoje z X,Y,Z v padajočem vrstnem redu velikosti. V snopu L skozi e odčitamo tri vrstice x,y,z po drugi normali. Snop je projektivna premica v prostoru smeri. Za vsak e jih je 364, v vsakem še tri smeri. Smeri v snopu poleg e režemo s stolpci

    (xᵢ, yᵢ₊ᵣ, zᵢ₋ᵣ) za r=0,1,2 in i=0,1,2.

Indeksi tečejo po F₃. Prečne vsote morajo biti največ 112. Pri velikosti vsaj 104 so trojice podprofili (45,45,22) ali (40,36,36). Trojico vsot za en r sprejmemo, če je njen profil K ali je zunaj C. Dovolimo tudi vse tri profile, ki jih je MOD9_261 izpustil.

Po [PRVII](PRVII.md) imajo povprečje nič po 364 snopih tri cene 364V−n(729−n)/2, tri cene 364H−n(729−n²) za ustrezne velikosti n in mešana cena 1092 Σᵢ₊ⱼ₊ₖ₌₀ xᵢyⱼzₖ−363·99·99·63. Vsota trojice točk iz različnih nivojev je neničeln vektor v skupnem 6-prostoru. Ta vektor ima odčitek nič v 121 smereh.

Za N, pri najmanjšem nivoju u in največjem r, uporabimo kot v [KRATEK_ROB](https://github.com/Freeky7819/vmes-lab/blob/a4d6a6dfb3a52689b95f2f0880fdd4d0c74b02c4/ros/testi/X-20261220-kape-skupna-forma/KRATEK_ROB.md) naslednje tri izraze.

    364 [u≤22]−56
    364 max(0,22−u)−11·13+9
    364 (u če u≤22, sicer r)−121·99

Prvi ima povprečje nič, druga dva nenegativno. Posebne smeri so natanko tiste z u≤22. V navadni smeri je vsak nivo velik vsaj 99−76=23. Vsak izbris je v 11 posebnih malih nivojih, vsaka dodana zunanja točka v 20. Pri ε zunanjih je izbrisov 13+ε, zato je vsota primanjkljajev 143−9ε. Središče M ne more biti dodatek, saj zahteva 56 izbrisov. Tretji izraz zgoraj omeji odčitek nivoja skozi središče. Za D uporabljamo 1−364[r≥42] in v DD še 1−364[(r,s,u)=(41,41,17)] za urejeno vrstico.

### Odčitek vektorja iz drugega sloja

Ker so **vse tri** velikosti deljive s tri, so vsote točk S_X,S_Y,S_Z v skupnem 6-prostoru neodvisne od izhodišč v nivojih. Odčitki pri izbrani normali so x₁−x₂, y₁−y₂, z₁−z₂. Za vrstico U velikosti n in poljubno izbrano linearno kombinacijo T teh treh vektorjev uporabimo

    ker(U,T) = 364·[odčitek T je nič]·(V(U)−n)+121n−n(243−n)/2.

Če je T=0, je povprečje nič. Sicer je v anihilatorju T skupaj 121 smeri. Dve točki U imata tam isti odčitek 40-krat, razen pri razliki v ⟨T⟩, ko ga imata 121-krat. Z V(U)=3 Σ binom(uᵢ,2)+n−binom(n,2) dobimo povprečje 243-krat število združenih parov v projekciji vzdolž T. Zato je koeficient pri ker lahko v vseh primerih nenegativen, brez izbire med ničelnim in neničelnim T. V ključu `kl<j>.<b>` pomeni j indeks vrstice od nič, tri trojiške števke b pomenijo koeficiente T.

* Pri ND vstavimo v X vektor S_Y, v Y vektorje S_Z, S_Y−S_Z in S_X, v Z vektor S_Y.
* Pri DD za vsakega od X,Y potrebujemo le njegovo lastno vsoto, S_Z in S_X±S_Y.

### Zakaj šteje vsota čez vse K

V NN in ND lahko najprej izberemo katerikoli pojav K z bližnjim X. Vsaka taka mreža ima strogo negativno ceno. Torej ob predpostavki prvega K pri nobenem K ni bližnjega velikega sloja.

V DD dodamo pri vsakem e v L s profilom K in malim slojem Zₑ še

    63·198 + 364 Σ_{f∈L, f≠e, profil f=K} (261 |Zₑ∩Z_f| − 63²).

Vsak par smeri je v enem snopu. Skupna vsota je 364·261 krat kvadrat norme vsote vektorjev 1_{Zₑ}−(63/261)1 po vseh e s profilom K. Zato je nenegativna. Zadošča stroga negativnost **vsote cen čez vse poglede K v posameznem snopu**.

Predstavnike mrež izberemo enako kot v PRVII. Prvo vrstico lahko uredimo s spremembo predznaka in odmikom. Drugo z neodvisnim odmikom, do ciklične permutacije. Tretjo preizkusimo v vseh vrstnih redih. Sprememba obeh odmikov je realizirana s prištevanjem večkratnika prve normale in konstante, zato je odmik tretje vrstice že določen. V DD pri vsakem drugem K zamenjamo vlogo vrstic in ene od treh družin stolpcev. Preverimo pogoje D in seštejemo cene. Uteži DD so simetrične v X in Y. Pri zamenjavi se spremeni predznak S_X−S_Y, kar ohrani odčitek nič. Vej z drugimi K ne štejemo večkrat v sklepu o vsoti. Računsko lahko isto neenačbo preverimo večkrat.

| Primer | Mreže pred dodatno kontrolo | Odpadle po OD98 pri drugem K | Največja preverjena cena |
|---|---:|---:|---:|
| NN | 2.908.925 | 0 | −2.945.417.741.522 |
| ND | 3.593.232 | 0 | −572.337.495.555 |
| DD | 4.611.616 | 644 | −18.168.311.150 |

**Izvor in omejitev.** Momenti, projekcija vzdolž vektorja, bližnji sloji in skupni kvadrat izhajajo iz navedenih predhodnih del Astre in Senc. Nov korak je njihova konkretna kombinacija v teh treh potrdilih. Samostojna cena enega pogleda DD v poskusih ni zadoščala. K odpade tudi brez razcepa po vsoti vseh točk in brez štetja hiperravnin 41 v [TRINAJST](https://github.com/Freeky7819/vmes-lab/blob/29b73fa65c8743594874644c33c7c5f1584e22f5/ros/testi/X-20261220-kape-skupna-forma/TRINAJST.md). Ta rezultat še ne izključi 261-kape.
