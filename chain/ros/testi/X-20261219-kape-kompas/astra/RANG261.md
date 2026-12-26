# Še dve splošni prepovedi pri 261 s skupno lego vektorja

**Izrek ob vhodih [VRH261](VRH261.md).** V hipotetični 261-kapi v F₃⁷ nobena smer nima profila (108,98,55) ali (108,97,56). Skupaj imamo 101 splošno prepoved, od tega 97 iz [seznama C](MOD9_261.md). Pri največjem nivoju 108 je zato drugi velik največ **96**. Na seznamu za izbiro prve smeri ostane 39 možnosti. Z dodatnim vhodom [DVA_PARA](https://github.com/Freeky7819/vmes-lab/blob/a4d6a6dfb3a52689b95f2f0880fdd4d0c74b02c4/ros/testi/X-20261220-kape-isti-dvig/DVA_PARA.md) in po [PRVIK261](PRVIK261.md) jih je 38, ob uporabi [SKUPAJ_KJ Senc](https://github.com/Freeky7819/vmes-lab/blob/1bc90e562bfa42f6c873c6ea2304569a442d0651/ros/testi/X-20261220-kape-skupna-forma/SKUPAJ_KJ.md) največ **37**. Zadnja dva koraka izločata le izbiro prve smeri.

[Overitelj](rang261.py) · [cene in števci](rang261.json) · [izpis](rezultati/rang261.txt)

    python -I -S -B -X utf8 mod9_261.py
    python -I -S -B -X utf8 vrh261.py
    python -I -S -B -X utf8 rang261.py

Prvi ukaz utemelji izbiro C. Drugi preveri začetnih 99 prepovedi. Tretji preveri enakost z množico, ki jo uporabi, in opravi novi preiskavi. Vse cene se preverijo izključno s celimi števili. Zadnji izpis omenja tudi pogojni sklep s PRVIK261. Za SKUPAJ_KJ glej še ukaze v povezanem dokumentu Senc. Ob ponovitvi `skupaj_kj.py` na njihovem posnetku 1bc90e56 z vhodoma iz [VERIGA261](VERIGA261.md) sem dobil enakih vseh 18 vrstic, vključno z največjo vrednostjo −230.114 pred razcepom. To preverjanje ne ponavlja geometrijskega iskanja DVA_PARA. Za osnovno izločitev obeh profilov pri 108 ti dve lemi nista potrebni.

## 1. Katera vektorja opazujemo

Velikosti X,Y,Z so a,b,c. V X izberimo središče O njegove 112-kape M. Lego O poznamo v vseh 364 smereh. Za a=108 so v M štirje izbrisi. Pri b=98 ne more biti Y vsebovan v 112-kapi po funkciji `gap` iz VRH261. Pri istem izračunu kakor tam dobimo razdelitev izbrisov 4 in 14. Zato je drugi nivo v y največ 41 po OD98. Pri b=97 za vrstico y sprejmemo vse možnosti.

Uporabimo vektorja iz [SIDRO](SIDRO.md) v skupnem 6-prostoru. S_X,S_Y,S_Z so vsote točk, izračunane v istih koordinatah.

    U = S_X − aO,   V = c S_Y + b S_Z − 2bc O.

Prvotna normala je na X,Y,Z zaporedoma 0,1,2. Na obeh vektorjih torej izgine. Pri drugi normali izberemo odčitek O enak nič. V vrsticah x,y,z dobimo

    r = x₁−x₂,     s = c (y₁−y₂) + b (z₁−z₂)          v F₃.

Dodajanje prvotne normale drugi ne spremeni teh dveh odčitkov. Pri nasprotnem predznaku se oba obrneta. Vrstni red štirih vektorjev je U,V,U+V,U−V. Oznaka −1 pomeni U=V=0. Pri odvisnosti, ko nista oba nič, je ničeln natanko eden izmed štirih. Oznaka 0,1,2 ali 3 pove njegov indeks od nič. Pri neodvisnosti uporabimo oznako 4.

Pri vsakem ničelnem vektorju je odčitek vedno nič. Pri vsakem neničelnem je takih smeri 121. Pri neodvisnosti je skupnih ničel 40 in med njimi vsaj dve posebni smeri M. Če je k izmed štirih vektorjev po prištetju O v M, dobimo s štetjem posebnih smeri skozi vsakega vsoto 80−9k. Vsaka od 56 posebnih smeri prispeva enkrat ali štirikrat. Skupnih posebnih ničel je torej 8−3k in nenegativnost zahteva k≤2.

V potrdilu se poleg cen iz VRH261 pojavijo `=ni` za 364·[i-ti odčitek je nič]−121, `=nn` za 364·[r=s=0]−40 ter `lol` za 364·[posebna in r=s=0]−2. Oznaka `klj.k` je projekcijska cena za vrstico j iz VRH261, tokrat za vektor z dvema trojiškima števkama k v bazi U,V. Neničelnost samega vektorja za to ceno ni pogoj.

## 2. Najprej razcep po 36 histogramih

V vsakem izmed 36 histogramov iz `lega.options(108)` je bodisi 364 bodisi 121 odčitkov r=0. Prva skupina ima dva histograma, druga 34. Za vsako oznako uporabimo ustrezno skupino. Vsaka označena vrstica x ima ceno f(x). Zahtevamo, da za vsak možen histogram H obstaja vsaj ena cena s f·H≥0. Za vsako ceno posebej preverimo strogo negativnost na vseh dovoljenih mrežah. Tako resnični X izbere eno ceno za vseh svojih 364 smeri.

| Profil | Oznaka | Pokritih | Število cen |
|---|---|---:|---:|
| (108,98,55) | −1, 0 | vse v obeh | 1 za vsako |
| (108,98,55) | 1, 2, 3 | vse v vseh treh | 1 za vsako |
| (108,98,55) | 4 | 34 od 34 | 2 |
| (108,97,56) | −1, 0, 2, 3 | vse v vseh štirih | 1 za vsako |
| (108,97,56) | 1 | 34 od 34 | 2 |
| (108,97,56) | 4 | 33 od 34 | 1 |

V tem delu sta oba profila v prečnih pogledih še vedno dovoljena. V zadnji vrstici ostane samo histogram z indeksom 32 v urejenem seznamu od nič.

## 3. En vektor mora ustrezati vsem smerem

Za zadnjo vrstico pri (108,97,56) lahko zdaj v prečnih pogledih izpustimo že izključeni profil (108,98,55). Na seznamu izbrisov iz [lega.deletions](lega.py) dobimo **osem izbir** s histogramom 32. Potrebujemo pokritje predstavnikov. Ne trdimo, da so vse te izbire afino neekvivalentne.

Pri vsaki izbiri D izračunamo dejanske odčitke X=M∖D na normalah iz `lega.P`. Za V preizkusimo vseh 729 vektorjev istega prostora. Obdržimo tiste, pri katerih je skupnih ničel z U točno 40. Ker U ni ničeln, ostane 726 vektorjev, vsi razen elementov ⟨U⟩.

Vsaki vrstici x dodamo eno od treh oznak. Kadar je x₁>x₂, vzamemo s. Kadar je x₁<x₂, zamenjamo nivoja ter vzamemo −s. Pri enakosti obdržimo samo [s≠0], saj orientacija tedaj ni določena. To je natanko pravilo `fixed` skupaj z izbiro predznaka v `marked`. Za vsak D in vsak V isto izbiro ohranimo pri vseh 364 normalah. Tako iz 8·726 možnosti dobimo **150 različnih histogramov dolžine 54**. Pri vsaki preverimo tudi, da po pozabi oznak dobimo histogram 32. Izpustimo le vrste, ki jih ni v nobenem izmed 150 histogramov.

Čez vse možnosti uporabimo šest celoštevilskih cen na razširjenih oznakah. Po vrsti je pokritih 3, 7, 37, 53, 54 in nazadnje **150** histogramov. Vsaka cena je strogo negativna na vseh 515.437 preostalih mrežah. Znova je bistveno, da mora resnična kapa uporabiti isti D in isti V. Prostega izbiranja novega V za vsako normalo ta zadnji korak ne dopušča.

Oba profila skupaj imata 20 cen, 7.939.292 vrednotenj mrež s ponovitvami in največjo ceno −81.436.341.388. Neodvisnost U,V je bila pri prejšnjih korakih samo oznaka z nekaj števci. Tu zaradi zadnjega odprtega primera vpeljemo celoten označeni histogram.

**Izvor.** Razcep po rangu, projekcijske cene, 36 histogramov in osnovna geometrija so prevzeti iz zgoraj povezanih del. Novi so konkretna pokritja pri 261 ter uporaba vseh 150 skupnih možnosti v zadnji veji. Prva poskusna optimizacija za 150 je imela nenadzorovano prosto ceno starega histograma. Njen rezultat sem zavrgel. Pri drugi sem jo izključil, overitelj preverja končne cene neposredno. Pri iskanju je pomagal LP. Meja 260 ostaja odprta.
