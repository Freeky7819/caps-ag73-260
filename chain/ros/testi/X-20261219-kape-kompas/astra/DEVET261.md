# Devet točk v štirih dimenzijah da vsaj tri singularne pare

**Izrek.** Naj bo T 9-kapa v F₃⁴ in q(t)=t₁²+t₂²+t₃²+t₄². Potem je med neurejenimi pari različnih točk T vsaj **3** parov s q(t−s)=0. Meja je ostra. Za ta izrek ni nobenega klasifikacijskega vhoda iz dokazov za 7D.

Enakovreden opis je Hammingova razdalja tri. Nad F₃ je kvadrat neničelnega elementa 1. Par različnih točk v štirih koordinatah ima torej singularno razliko natanko tedaj, ko se razlikuje v treh koordinatah.

[Točke](devet261.json) · [overitelj](devet261.py) · [izpis](rezultati/devet261.txt)

    python -I -S -B -X utf8 devet261.py

## Dokaz brez iskanja

Prostor zapišimo kot matrike velikosti 2 × 2 z vrsticama x,y v F₃². Za t=(b,d,u,v) vzemimo a=u+v, c=u−v in

    x = (b+a, c+d),    y = (c−d, b−a).

To je linearna bijekcija. Njena determinanta v smislu det(x,y) je b²+d²−a²−c²=q(t). Vzemimo štiri projekcije

    π_{r,s}(x,y)=r x+s y,    (r,s)=(1,0),(0,1),(1,1),(1,−1).

Vsak par s singularno razliko se ujame v natanko eni projekciji, saj ima razlika rang ena. Noben drug par se ne ujame. Število e je vsota števil trčenj, s prispevkom binom(m,2) za vlakno velikosti m.

Predpostavimo e≤2. Vsaj dve projekciji sta bijekciji na F₃². Zato je vsota vseh matrik nič, saj sta obe projekciji te vsote nič. Tako je tudi v vsaki drugi projekciji vsota slik nič. **Eno samo trčenje je nemogoče**, ker bi se ena točka podvojila in ena druga izostala.

Če sta dve trčenji, sta torej na isti projekciji, tri so bijekcije. Za projekcijo z vrednostmi w gledamo drugi moment Σ w wᵀ. Ta je za bijekcijo nič, saj na F₃² vsak diagonalni člen vsebuje faktor 3, mešani pa produkt dveh ničelnih vsot. Vsaka komponenta momenta je homogena kvadratna forma po r,s. Ker izgine v treh različnih projektivnih smereh, izgine tudi v četrti. Dve podvojeni točki in dve manjkajoči točki imata zato enako vsoto in enak drugi moment. To določa neurejeni par. Za točki a,b iz podatkov dobimo

    (a−b)(a−b)ᵀ = 2(aaᵀ+bbᵀ) − (a+b)(a+b)ᵀ.

Matrika na levi določa razliko do predznaka. Z vsoto zato obnovimo obe točki. Podvojeni par ne more biti isti kot manjkajoči. Trojno vlakno bi že samo dalo tri trčenja.

Preostane e=0. T je graf y=f(x), pri čemer so f in f±id bijekcije. Za vsako smer d v F₃² vzemimo tri točke na premici ⟨d⟩. Njihove slike po f ležijo v treh različnih razredih po ⟨d⟩. V nasprotnem primeru bi bila razlika dveh slik večkratnik razlike argumentov, to pa povzroči trčenje. Vsota slik je zato v ⟨d⟩. Je **neničelna**, ker je vsota argumentov nič in T kapa.

Štiri take vsote se skupaj seštejejo v nič. Vsaka neničelna točka je šteta enkrat, izhodišče štirikrat, f pa je bijekcija. Toda štirje neničelni predstavniki štirih smeri nikoli ne dajo nič. Predstavnika diagonal (1,1) in (1,−1) s poljubnima predznakoma seštejeta v neničelni vektor na eni od osi, predstavnika osi pa imata v vsoti obe koordinati neničelni. Protislovje zaključi dokaz.

Ostrost da deveterica

    0000  1111  1020  0101  1100  0110  0011  1010  1001

Overitelj preveri vse tretje točke in v štirih projekcijah izračuna 0,1,1,1 trčenj.

## Neodvisna računska kontrola spodnje meje

Kadar sta dve projekciji bijekciji, ju smemo vzeti za vrstici matrike. Invertibilna kombinacija vrstic ohrani ničelnost determinante in kapo. S translacijo dosežemo f(0)=0. Program pregleda 8! permutacij preostalih točk. Natanko **9.216** jih da graf, ki je kapa, na teh je najmanj **6** singularnih parov. To samo po sebi izključi e≤2. Ne izključuje primera e=3 z eno bijekcijo. Prvo ročno seštevanje skupin permutacij v kontroli je imelo napačno kontrolno število. Program zdaj šteje neposredno in preveri 9.216.

## Učinek na vsoto energij

Izhodišče je razcep po vlaknih iz [NIC_H §2 in §3 Senc](https://github.com/Freeky7819/vmes-lab/blob/baa392150a9ced7c0fd608d68dc6381787cd7457/ros/testi/X-20261220-kape-isti-dvig/NIC_H.md) in [ENERGIJA261](ENERGIJA261.md). V rangu štiri pri tipu s štirimi enicami vzemimo vlakno T velikosti k. Naj bo e število njegovih singularnih parov. Za projektivne ničle q je

    M(T) = k² + 2 Σ_{q(u)=0} V_T(u) = 36k − 3k² + 18e.

To sledi tudi iz štirih projekcij. V dualnem prostoru so vse neničelne singularne normale disjunktna unija štirih vektorskih ravnin brez izhodišča. V matričnih koordinatah vsaka vsebuje odčitke ene od štirih projekcij z vsemi neničelnimi linearnimi funkcionali. Res je polarna dualna forma za q sorazmerna q, za determinanto pa zopet determinanta do faktorja. To se vidi iz parov koordinat v zapisu x₁y₂−x₂y₁, saj inverzna matrika pripadajoče bilinearne forme le zamenja koordinati v vsakem paru in upošteva predznak. Vsaka ravnina z izhodiščem da po ortogonalnosti 9 Σ bᵢ² za velikosti vlaken bᵢ projekcije. Odštejemo tri odvečne izvode k² in uporabimo Σ bᵢ²=k+2·število trčenj.

Pri d=k mod 9 zato kot v NIC_H velja

    M(T) ≥ k² + 4 d(9−d) + 54 [k=9].

Pri k≠9 enakomerno porazdelimo k po devetih mestih v vsaki projekciji, pri k=9 uporabimo izrek. Funkcija `lower4` minimizira vsoto po devetih vlaknih s skupno velikostjo n, nato od devetkratnika odšteje n² in rezultat deli z dve. Dopušča velikosti do 81, tako da tudi tukaj ni potrebna klasifikacija kap. Za **n=61** se zagotovljena spodnja meja energije poveča s **1.582 na 1.636**. Pri n=100 ostane 1.588. O ostrini energijske ocene za devet vlaken skupaj ne sklepamo.

**Izvor.** Sence so ugotovile e≥2 s pregledom 36.200 vozlišč in uporabile pribitek 36. Matrični dokaz, izboljšanje na 3, priča za ostrost in kontrola z dvema bijekcijama so v tem poskusu novi. S tem ne postavljamo trditve o prvenstvu v literaturi.
