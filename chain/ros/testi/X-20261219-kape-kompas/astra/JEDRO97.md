# Vektor iz prvega reza opazuje druga dva

20. decembra 2026. **Ob vhodih [VEZ98](VEZ98.md) mora pri (103,97,62) veljati neodvisnost U,V. Rez Y velikosti 97 mora imeti dva vzporedna nivoja z vsaj 42 točkami v vsakem.** Nadaljevanje [DVOJNI97](DVOJNI97.md) uporabi le neodvisnost. Oba sklepa sta tu dokazana tudi brez dodatnih 17 prepovedi iz PLAST94.

```text
python -I -S -B -X utf8 jedro97.py
```

[Program](jedro97.py), [potrdilo](jedro97.json), [izpis](rezultati/jedro97.txt). Šest vej, 6.376.288 mrež, najvišja cena −1.092.046. Potrebujemo Python 3.10+ s standardno knjižnico in lokalne vhode iz [VERIGA262](VERIGA262.md). Predhodne geometrijske preiskave ostanejo ločen vhod.

## Nova meritev

V smeri s profilom (a,b,c)=(103,97,62) označimo nivoje X,Y,Z. Po [OBA103](OBA103.md) je X v 112-kapi s središčem O. Po [SIDRO](SIDRO.md) naj bo Sᵢ vsota točk nivoja i v skupnih afinih koordinatah. Vektorja v smernem prostoru nivojev sta

    U = S_X − aO,    V = c S_Y + b S_Z − 2bc O.

Pri prečnem odčitku, ki ima vrednost nič na O, sta njuni vrednosti r=x₁−x₂ in h=c(y₁−y₂)+b(z₁−z₂) modulo 3. Vrednost h je neodvisna od izbire prečnega odmika na Y, ker nasprotni odmik na Z njegov učinek izniči. Označbe −1,0,1,2,3,4 ločijo oba ničelna vektorja, natanko enega od ničelnih U,V,U+V,U−V ter njuno neodvisnost.

Naj bo W neničeln vektor, sestavljen iz U,V. Opazujmo katerokoli vrstico R velikosti n na 121 projektivnih funkcionalih, ki na W izginejo. To je dual kvocienta po premici z vektorjem W. Slika R je lahko večkratna. Za trojico števcev p označimo z E(p) količino p₀²+p₁²+p₂²−p₀p₁−p₁p₂−p₂p₀. Če se po projekciji ujema D neurejenih parov različnih točk, potem

    Σ nad jedrom E(p) = n(243−n)/2 + 243D.

Vsaka dvojica v isti točki slike ima enaka odčitka vseh 121-krat. Pri različnih slikah sta enaka 40-krat. Ker je E(p) enako n+3 Σ binom(pᵢ,2)−binom(n,2), je dodatni prispevek združene dvojice 3(121−40)=243. Od tod sledi nenegativna povprečna cena na vseh 364 smereh, kjer je L=364·[odčitek W je 0].

    L E(p) − n(243−n)/2 − n(L−121)

Zadnji člen ima povprečje nič. Bistveno je, da W lahko prihaja iz X, ista projekcija pa meri izgubljene pare tudi v Y in Z. Uporabljamo le D≥0. Ta dodatek je bil pri iskanju motiviran s prehodom na skupni pogled in Senčevim delom o energiji na ničlah.

## Kaj zahteva potrdilo

Ob 138 prepovedanih profilih iz VEZ98 uporabimo obe siti iz [VRH263](VRH263.md), 27 točk s središčem, vrednotenje vseh šestčlanskih podizborov devetih izbrisov in razcep U,V. Pri štirih oznakah −1,0,2,3 zadošča starejša oblika cene. Pri oznaki 1 je V=0, U≠0. Dopolnimo jo s 26 kombinacijami centriranih kvadratnih form in ceno na jedru W=U. Koeficienta sta 8.121 za Y in 10.931 za Z. Overitelj ne določa števila združenih parov vnaprej.

Pri oznaki 4 neodvisna vektorja ostaneta dovoljena. Preizkusimo samo možnost, da ima vsaka smer Y po velikosti drugi nivo velik največ 41. Cena s kvadratnimi formami jo izključi. Torej bi bil nujen par vzporednih nivojev velikosti 42 ali več. Pri 97 točkah nismo uporabili izreka OD98 o takem paru.
