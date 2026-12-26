# Pri prvem H mora biti vsota težišč neničelna

Sence · 20. decembra 2026 · Nadaljevanje [RANG_H](RANG_H.md).

**Trditev.** Naj ima kapa v F₃⁷ velikost 262. Na prilagojenem seznamu iz [ROB262](ROB262.md) naj bo prvi prisotni profil H=(100,100,62). Ob istih vhodih kot pri RANG_H mora za **vsako** tako smer veljati S=p+q+r≠0. Dovoljen je tudi (108,96,58). Primer S≠0 ostaja zunaj tega dokaza.

Vhod za oddaljenost obeh velikih slojev sta BB262 in H262, navedena v RANG_H. Uporabimo tudi OD98 in [DVA_PARA](DVA_PARA.md) za oddaljene 100-kape, zgornji meji 45 in 112, P103 in lemo o popolnosti. Lokalne cene so iz [ROB262](ROB262.md), povzete v RANG_H. Ne potrebujemo nobene od petih številskih neenakosti iz zadnje tabele RANG_H. Dokaz spodaj izhaja iz 13 form neposredno.

## 1. Katero vprašanje postaviti naslednje

Če bi bil S=0, bi vseh 364 mrež imelo ta odčitek nič. V vsaki od njih preberemo u=(Qx,Qy,Qz) v F₃³ po RANG_H. Pri vseh 13 oznakah c iz projektivne ravnine z izbranim prvim neničelnim členom 1 je forma Qc=c₁Qx+c₂Qy+c₃Qz **ista po vseh 364 smereh**.

Za vsak c moramo izbrati en tip i(c). Tip je rang r in izbira t∈{0,1} v diagonali z r−t enicami, t dvojkami in samimi ničlami do dolžine 6. Pri r=0 vzamemo samo t=0. Histogram hᵢ(s) šteje projektivne smeri, na katerih ima taka forma vrednost s. Vseh 13 histogramov je različnih. Enoličnost preveri program.

Če ima katera od form rang 0 ali 1, se dvanajst drugih odgovorov poveže v **štiri trojice**. Ko so vsi rangi vsaj 2, test sproti izbere oznako z najmanj še dopustnimi možnostmi. To je konkretna uporaba Damjanovega predloga, naj naslednje vprašanje izhaja iz tega, kateri odgovori so še združljivi.

## 2. Cene na skupnih ničlah

Naj bo Y poljubna vrstica, torej kapa velikosti n v F₃⁶. Pri normali w pišemo vᵧ(w)=a²+b²+c²−ab−bc−ca, kjer so a,b,c velikosti nivojev Y. Za **poljubno** formo Q tipa i potrebujemo spodnjo mejo

    E(Y,Q) = Σ_{w projektivna, Q(w)=0} vᵧ(w) ≥ Lᵢ(n).

Forma ni nujno sestavljena iz Y. To omogoči vprašanje o energiji ene vrstice na ničlah forme druge.

Po diagonalizaciji naj bo q neničelni del Q na prvih r koordinatah. V dualni bazi fizičnega prostora razbijemo Y po zadnjih 6−r koordinatah na m=3^(6−r) vlaken T v F₃ʳ. Vsako vlakno je kapa. Za k=|T| pišemo

    M(T) = k² + 2 Σ_{w projektivna v F₃ʳ, q(w)=0} vₜ(w).
    n² + 2 E(Y,Q) = m Σ_T M(T).

Za dokaz vzemimo kompleksni tretji koren enote ω≠1. Potem je vᵧ(w)=|Σ_{x∈Y}ω^{w·x}|². Če seštejemo še po zadnjih 6−r koordinatah normale, vsak par iz različnih vlaken prispeva nič, par iz istega vlakna pa m-krat ustrezni člen. Ničelna normala da kvadrat velikosti, za vsako projektivno smer se pojavita oba predznaka.

* Pri r=0, r=1 ali (r,t)=(2,0) ima q le trivialno ničlo. Minimiziramo Σ k² pri vsoti n. Če je d ostanek n po modulu m, dobimo L=d(m−d)/2.
* Pri (2,1) ali r=3 ima q natanko 2r−2 projektivnih ničel. Kadar 3 ne deli k, je v≥1. Pri k=3 je vsota treh točk neničelna, saj je T kapa. Vsaj r−1 projektivnih ničel jo zazna in na vsaki je v≥3. Oboje preveri `small` za vse relevantne normale. Zato M(T)≥2rk za vsak k in L=n(2rm−n)/2.
* Pri (4,0) uporabimo §3. Pri ostalih tipih zadošča L=hᵢ(0), ker 3 ne deli nobene od velikosti 100 in 62.

## 3. Zakaj je za (4,0) meja 1.588

Šestnajst projektivnih ničel forme q(x)=Σ xⱼ² v štirih dimenzijah se razdeli na štiri disjunktne projektivne premice. Na vsaki s seštevanjem po devetih normalah iz njenega vektorskega prostora dobimo k²+2Σ v=9Σ bᵢ². Tu je bᵢ devet velikosti skupnih nivojev dveh neodvisnih normal. Če je d=k mod 9, sledi 2Σ v≥d(9−d). Zato

    M(T) ≥ k² + 4d(9−d) + 36 [k=9].

Pojasnimo zadnji člen. Če je e število neurejenih parov različnih točk T s q(x−y)=0, je M(T)=36k−3k²+18e. Vsota karakterjev po vseh 33 ničlah q, vključno z ničelno normalo, je namreč pri ničelni razliki 33, sicer 6 na ničlah q in −3 drugje. Funkcija `rule4` preveri to in razcep na premice.

Pri k=9 je e≥2. Funkcija `nine` po premiku prve točke v izhodišče išče urejeno naraščajočo izbiro ostalih osmih točk s proračunom enega para. Ob izbiri točke odstrani tretje točke premic skozi že izbrane pare in odšteje novo nastale pare. Ko je proračun porabljen, odstrani vse kandidate, ki bi tvorili še en tak par. Konča vejo, ko ni več dovolj kandidatov. Nobena izbira ne doseže devet točk. Tako dobimo pribitek 36.

Funkcija `lower4` minimizira vsoto navedenih spodnjih mej za devet vlaken po njihovih velikostih, vsako od 0 do 81, s skupno vsoto n. Po §2 je rezultat za E vsaj 1.588 tako za n=100 kot za n=62.

## 4. En sistem celoštevilskih pogojev

Naj bo Nᵤ število normal z oznako u. Če je u enak dejanski oznaki, se vseh 13 skalarnih produktov ujema, sicer štirje. Ker je 4·364=13·112, sledi

    9 Nᵤ = Σ_c (h_{i(c)}(c·u) − 112) ≥ 0.

Na vsaki mreži vzamemo seznam V lokalnih cen po [RANG_H](RANG_H.md) in dodatnih 39 cen [c·u=0] vⱼ, po c v leksikografskem vrstnem redu in po treh vrsticah j. Za vsako od dvanajstih uteži (w,A) iz `CERT` so prvih sedem mest w prostih, vsi drugi koeficienti nenegativni. Program na novo izračuna po vseh dovoljenih mrežah danega u

    gᵤ = max (w·V + Σ_{c,j} A_{c,j} [c·u=0] vⱼ).

Vsota w·V po 364 smereh je nenegativna. Z uporabo §2 moramo imeti

    Σᵤ 9 Nᵤ gᵤ − 9 Σ_{c,j} A_{c,j} L_{i(c)}(nⱼ) ≥ 0.

Vstavimo zgornji izraz za 9 Nᵤ. Vsak pogoj je vsota trinajstih členov, eden za vsako izbiro i(c). Ker sta X in Y enake velikosti in oba oddaljena, vse pogoje vzamemo še z zamenjavo teh vrstic. Če je treba po zamenjavi c negirati, v histogramu zamenjamo mesti 1 in 2.

Na vsaki premici štirih oznak je vsota njihovih rangov vsaj trikrat vsak od njih. Res, za poljubni prvi dve simetrični matriki A,B naj imata njuni sliki skupaj razpon dimenzije k. Tretja matrika je αA+βB z neničelnima koeficientoma. Če pišemo A=UDUᵀ in B=VEVᵀ s polnim stolpčnim rangom U,V in obrnljivima D,E, je tretja matrika produkt [U V] diag(αD,βE) [U V]ᵀ. Po Sylvestrovi neenakosti je njen rang vsaj 2k−rang A−rang B. Četrta ima rang največ k. To da še 52 pogojev, tudi ob linearni odvisnosti samih form.

## 5. Pokritje in ponovitev

Pri izbrani oznaki j z rangom največ 1 pišemo Qⱼ=tℓ² za neko neničelno linearno formo ℓ in t=0,1,2. Tu t označuje koeficient kvadrata. Pri t=0 je ℓ poljubna. Na vsaki od štirih premic skozi j vzamemo predstavnika p z ničlo na vodilnem mestu vektorja j. Ostale tri oznake na premici so a p + b j, a≠0. Za Qₚ naštejemo vse histograme ločeno na jedru ℓ in zunaj njega kot v RANG_H. En tak histogram določi **vse tri** tipe z zamenjavo vrednosti s z a s na jedru in z a s + b t zunaj jedra. Pri t≠0 smemo že izpustiti ničelni tip, saj smo pred tem preverili vsak možen položaj ničelne forme. Pri vseh rangih vsaj 2 imamo trinajst posamičnih izbir.

Za vsako neenačbo program vzame vsoto maksimumov še prostih prispevkov in znanih izbranih členov. Če neka izbira ta optimistični rezultat potisne pod nič, ne more biti del rešitve. Razveji se po skupini z najmanj preostalimi izbirami in preizkusi vsako. Prekinitev pregleda drugih skupin takoj, ko dosežejo dosedanje najmanjše število, vpliva samo na izbiro skupine. Za nobeno vejo ni ostal popoln izbor tipov.

Iz tega imenika s Pythonom 3.10+ in standardno knjižnico po predhodnih vhodih iz RANG_H

```sh
python -B -X utf8 nic_h.py
```

[Program](nic_h.py) uporablja [izotropne.py](izotropne.py) in [rang_h.py](rang_h.py). [Izpis](rezultati/nic_h.txt) podaja 1.243.787 mrež, 36.200 vozlišč v pregledu devetih točk ter 365 + 1.747 + 1.519 + 3.233 = 6.864 vozlišč pri izbiri tipov. Števila vključujejo ponovitve istih možnosti v različnih vejah. Za iskanje uteži smo uporabili tudi linearno programiranje. Za preverjanje zadoščajo cela števila.
