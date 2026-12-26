# Kaj v preostalih smereh zahteva (105,96,60)

Za morebitno 261-kapo v F₃⁷ vzemimo množico C iz [MOD9_261](MOD9_261.md). Če se v **katerikoli** smeri pojavi (105,96,60), se v **drugi** smeri pojavi profil iz C, leksikografsko vsaj **(102,100,59)**. Profile vedno uredimo padajoče.

Torej sme preizkus, pri katerem so vsi prisotni profili iz C kvečjemu (102,99,60), prepovedati (105,96,60) po vsem prostoru. Sem spadata tudi prva I=(100,99,62) in H=(100,100,61). To ni splošna prepoved. Pri višjem pragu (102,100,59) je v pilotu ostala racionalna sprostitev brez najdene ločitve. Iz nje ne sklepamo na obstoj kape.

[Potrdilo](prag105.json) · [overitelj](prag105.py) · [preverjeni izpis](rezultati/prag105.txt)

    python -I -S -B -X utf8 prag105.py

## Dokaz ob geometrijskih vhodih

Za spor predpostavimo, da je (105,96,60) prisoten in da iz C ni nobenega profila nad pragom (102,99,60). Program iz dveh momentov in treh izpustitev preveri definicijo C. Pusti **vseh 11** njegovih spodnjih profilov in **vse** profile izven C, vključno z obravnavanim. Ne uporablja niti sklepa o 101 splošni prepovedi iz VRH261 in RANG261 niti DVA_PARA.

Kot v [VRH261 §2](VRH261.md) je 105-kapa X vsebovana v 112-kapi. Za Y s 96 in Z s 60 točkami zahtevamo samo lastnosti kape. Uporabljamo iste geometrijske vhode kot sito v VRH261, povzete v [VERIGA261](VERIGA261.md). Posebej to vključuje STIKPQR, PRESEK, PRAG, OD98 in odboj v velikih prečnih rezih. Navedene vhode je treba preveriti ločeno. Meja v sedmih razsežnostih ni vhod.

Skozi izbrano smer gre 364 projektivnih premic. Za drugo normalo na vsaki premici dobimo mrežo 3 × 3 z vrsticami x,y,z. Izhodišče v X je središče polne kape. Oba stranska stolpca uredimo s spremembo predznaka. Drugo vrstico lahko ciklično premaknemo s prištevanjem večkratnika prve normale in za tretjo pregledamo vse vrstne rede. Pri vseh devetih prečnih trojicah uporabimo sito. Za vsak j iz F₃ zahtevamo, da imajo tri vsote xᵢ+yᵢ₊ⱼ+zᵢ₋ⱼ dovoljeni profil.

Za vsako mrežo seštejemo tri dele cene. Vsak ima na resnični kapi čez 364 premic nenegativno vsoto.

1. `trije263.params` doda momente, štetje sedmih izbrisov, parov in posebnih smeri kot v [PRVIG263](PRVIG263.md).
2. `sidro.marks` uporabi [SIDRO](SIDRO.md) za točke, sekante in mešane pare, določene s središčem X in vsotami točk v nivojih.
3. Vse velikosti so deljive s tri. Iz vsot S_X,S_Y,S_Z dobimo še pet projekcij kot v [PRVIK261](PRVIK261.md) brez njegovega sklepa. Oznaka `klj.k` pomeni vrstico j od 0 do 2 in linearno kombinacijo T z zaporednimi trojiškimi števkami k. Za to vrstico velikosti n je cena

       364 [odčitek T je nič] (V−n) + 121n − n(243−n)/2.

   Pri T=0 je povprečje nič. Sicer dobimo 243-krat število združenih parov v projekciji vzdolž T. Uteži so nenegativne.

Največja cena med **1.783.951** preverjenimi mrežami je **−366.933.963.253**. To nasprotuje nenegativni vsoti. Sledi trditev, ker je naslednji profil v C natanko (102,100,59).

**Izvor.** Sence so vprašale po tem profilu pri delu na I in H. Iz prej navedenih del smo prenesli vse vrste cen in sito. Nova sta prag in konkretna celoštevilska kombinacija. Uteži so bile poiskane s solverjem. Overitev uporablja samo standardno knjižnico.
