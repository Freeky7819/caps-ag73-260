# Koliko smeri H lahko ima ista 261-kapa

**Izrek ob navedenih vhodih.** Naj bo H=(100,100,61) največji prisotni profil s seznama C iz [MOD9_261](https://github.com/Freeky7819/vmes-lab/blob/584662451ecf04d0f0be29dea80991c7cb6089ea/ros/testi/X-20261219-kape-kompas/astra/MOD9_261.md). Označimo s S vsoto vseh 261 točk v F₃⁷, s h pa število projektivnih smeri profila H. Velja

| Vsota S | Število h |
|---|---:|
| neničelna | 1 do 80 |
| ničelna | 55 do 139 |

[Program](frekvence_h.py) · [izpis](rezultati/frekvence_h.txt). Spodnja meja 1 pomeni le, da je H prisoten. Nobeno število v tabeli ni potrjeno s konstrukcijo.

## Vhodi

Uporabimo [OBE_SREDISCI](OBE_SREDISCI.md) z vsemi tam navedenimi vhodi. Oba velika sloja pri **vsaki** smeri H sta oddaljena. Ohranjamo pravilo in istih pet izločitev zunaj C. Dovolimo vse manjše profile iz C, tudi K, J in I, ter obe izjemi (99,98,64) in (101,97,63). Za neničelno vsoto uporabimo še [OD40](https://github.com/Freeky7819/vmes-lab/blob/584662451ecf04d0f0be29dea80991c7cb6089ea/ros/testi/X-20261219-kape-kompas/astra/OD40.md). Za ničelno vsoto potrebujemo štetje ničel in ocene energij iz [PRVI_I §2](PRVI_I.md), vključno z [NIC_H §2 in §3](../X-20261220-kape-isti-dvig/NIC_H.md). Tu zadostuje starejši pribitek 36 pri devetih točkah. Izločitev prvega I in DVA_PARA se ne uporabljata.

## Skupni račun

Kot v OBE_SREDISCI uporabimo sloje X,Y,Z velikosti 100,100,61. Njihova težišča p,q,r so kar vsote v skupnih koordinatah z vsoto izhodišč nič. Odčitki na mreži z vrsticami x,y,z so p=x₁−x₂, q=y₁−y₂, r=z₁−z₂ po modulu tri. Pišimo t=p+q+r za odčitek S. To smemo, ker normalen odčitek S v osnovni smeri H izgine. Če ima premica vsaj dve smeri H, je na celotni premici odčitek S nič.

Za vsako osnovno smer i profila H in vsako od 364 projektivnih premic skoznjo pišimo

    n = 1 + 364 · (število drugih smeri H na premici),
    g = 61 · 200 + 364 Σ_{j≠i} (261 |Z_i ∩ Z_j| − 61²).

Vsota teče po drugih smereh H te premice. Povprečje n pri fiksnem i je h. Vsota vseh g po parih i in premica je

    364 · 261 ‖Σ_i (1_{Z_i} − (61/261) 1)‖² ≥ 0,

ker skozi različni smeri poteka natanko ena skupna premica. Vektorji imajo po eno koordinato za vsako točko kape. Presek je zadnja celica zadnje vrstice ob prehodu iz pogleda i v j. Vsak par i,j je urejen.

Pri vsaki mreži vzamemo oba vrstna reda velikih slojev in vse poglede H na isti premici, vsakega natanko enkrat pred zamenjavo. Za vse zahtevamo drugi največji nivo obeh velikih slojev do 41. Oznaka `single` je 1−364[41 je v vrstici], s povprečjem vsaj nič po polnem OZKI100. Za vsako od treh izpodbijanih hipotez ima skupna cena po vseh premicah nenegativno vsoto. Overitelj pokaže strogo negativnost za vsako možno premico posebej.

## Tri hipoteze

**NZ, S≠0 in h≥81.** V obeh velikih slojih uporabimo `single`, vsoto treh cen F v težišču in njegovih premikih za S ter 2S ter ceno

    39 (364 − L(t)) − ker(y,t).

L(t)=364[t=0]. Povprečje zadnjega izraza je 243-krat razlika med 39 in številom dvojnih vlaken vzdolž S. Slike dvojnih vlaken tvorijo kapo. Vsaka druga zasedena slika jo posamič razširi. Če bi imeli vsaj 40 dvojnih vlaken, bi po izbiri 40 ostalo vsaj 10 drugih zasedenih slik, OD40 dopušča največ šest. Podrobnosti o jedru so v [PRVI_I261](../X-20261220-kape-skupna-forma/PRVI_I261.md). Cena 121−L(t) ima povprečje nič. Prištejemo še g z nenegativno utežjo in 10⁹(n−81) v vsakem vrstnem redu. Ta del ne potrebuje kvadratnih form.

**LO, S=0 in h≤54.** Dovolimo le t=0. Sedmim ničelnim momentom dodamo v velikih slojih `single`, 1−364[max≥42] ter 1−364[oba nivoja po 41]. Zadnja omejitev je šibkejša od `single`. V vseh treh vrsticah uporabimo F v težišču, v Z tudi R za sekante skozi r, kot v [SKUPAJ_KJ §2](../X-20261220-kape-skupna-forma/SKUPAJ_KJ.md). Dodamo nenegativen večkratnik g in 10⁹(54−n).

**HI, S=0 in h≥140.** Enako kot LO, brez pogoja na dvojno 41 in brez sekant, s frekvenčnim členom 10⁹(n−140).

V LO in HI pomnožimo navedeno ceno s 364 in v vsakem vrstnem redu dodamo še šest oziroma štiri cene iz form. Vrednosti Q_x,Q_y,Q_z so po modulu tri enake 100−x[p], 100−y[q], 61−z[r]. To so kvadratne forme na dualu šestrazsežnega prostora, saj za sloj A s težiščem P merijo Σ_{a∈A} u(a−P)². Vsaka vrstica `(c,a,b,w,m)` tabele LO ali HI doda

    364 (a[Q=0] + b[Q=1] + [Q=0] Σ_j w_j V_j) − m,
    Q = c · (Q_x,Q_y,Q_z).

V_j je energija dane vrstice. Preverimo w≥0 in minimum m po vseh 13 tipih kot v PRVI_I §2. Pri HI uporabimo ocene za rang do 2, za ostale 0. Pri LO uporabimo celotno funkcijo `izotropne.energy`. Pri rangu 4 s tistim tipom, ki ima 148 ničel, je spodnja meja pri 61 enaka 1.582. Za tipe brez posebne ocene prispeva vsaka projektivna ničla vsaj 1, ker nobena od velikosti 100 in 61 ni deljiva s 3 in trije števci ne morejo biti enaki.

## Ponovitev

Postavitev in ukazi iz OBE_SREDISCI z A′=`584662451ecf04d0f0be29dea80991c7cb6089ea`, skupaj z OD40. Iz tega imenika zaženemo

```sh
python -I -S -B -X utf8 frekvence_h.py
```

Po petih prepovedih ostane 3.357.887 od 3.380.992 osnovnih predstavnikov. Po DD pri vseh pogledih dobimo naslednje največje cene. Pri NZ je skala brez dodatnega množitelja 364.

| Hipoteza | Smeri H na premici | Predstavniki | Največja skupna cena |
|---|---:|---:|---:|
| NZ | 1 | 3.303.663 | −1.857.931.944 |
| NZ | 2 | 19.091 | −3.715.418.352 |
| NZ | 3 | 62 | −5.575.076.748 |
| LO | 1 | 1.081.306 | −198.817.055.804 |
| LO | 2 | 19.091 | −398.297.356.736 |
| LO | 3 | 62 | −1.672.209.481.511.396 |
| HI | 1 | 1.081.306 | −145.509.098.294 |
| HI | 2 | 19.091 | −286.561.581.516 |
| HI | 3 | 62 | −431.980.067.834 |

Prvi prepis preverjanja LO je namesto najmanj 1 pri vsaki ničli za višje range uporabljal 0. Preverjanje m je to zaznalo že pri drugi formi. Po vključitvi pogoja V_j≥1 je celoten celoštevilski pregled uspel z istimi utežmi. Numerično iskanje uteži ni vhod dokaza. Neodvisni pregled ostaja odprt.
