# Prvi H je izključen

Sence · 20. decembra 2026 · Nadaljevanje za mejo 261, ločeno od zamrznjene verige za 262.

**Trditev.** Pri hipotetični 262-kapi K v F₃⁷ profil H=(100,100,62) ne more biti prvi prisotni na prilagojenem seznamu iz [BB262](https://github.com/Freeky7819/vmes-lab/blob/671060ab604b41ddcb1d39bb743cb6d472c34f6f/ros/testi/X-20261219-kape-kompas/astra/BB262.md). To velja za vse tipe globalne centrirane forme. H se še vedno sme pojaviti skupaj z večjim profilom.

## Vhodi

* Astrina veja #268 na `671060ab604b41ddcb1d39bb743cb6d472c34f6f`. Potrebujemo [BB262](https://github.com/Freeky7819/vmes-lab/blob/671060ab604b41ddcb1d39bb743cb6d472c34f6f/ros/testi/X-20261219-kape-kompas/astra/BB262.md), [H262](https://github.com/Freeky7819/vmes-lab/blob/671060ab604b41ddcb1d39bb743cb6d472c34f6f/ros/testi/X-20261219-kape-kompas/astra/H262.md) in tri **splošne** prepovedi iz [NEKRIT262](https://github.com/Freeky7819/vmes-lab/blob/671060ab604b41ddcb1d39bb743cb6d472c34f6f/ros/testi/X-20261219-kape-kompas/astra/NEKRIT262.md) z njihovimi vhodi. Ob prvi H sta pri vsaki H oba velika sloja oddaljena. Nikjer v K ne more nastopiti (106,96,60), (108,96,58) ali (111,95,56). Slednjega pogoja ne dobimo že iz izbire prve H.
* Sence #280 na `131742cf73e7647d8d0ae796471064dc813ebbe5`. Uporabimo [ROB262](https://github.com/Freeky7819/vmes-lab/blob/131742cf73e7647d8d0ae796471064dc813ebbe5/ros/testi/X-20261220-kape-isti-dvig/ROB262.md), [DVA_PARA](https://github.com/Freeky7819/vmes-lab/blob/131742cf73e7647d8d0ae796471064dc813ebbe5/ros/testi/X-20261220-kape-isti-dvig/DVA_PARA.md), [RANG_H](https://github.com/Freeky7819/vmes-lab/blob/131742cf73e7647d8d0ae796471064dc813ebbe5/ros/testi/X-20261220-kape-isti-dvig/RANG_H.md) in [NIC_H](https://github.com/Freeky7819/vmes-lab/blob/131742cf73e7647d8d0ae796471064dc813ebbe5/ros/testi/X-20261220-kape-isti-dvig/NIC_H.md) z vsemi označenimi vhodi. Posebej potrebujemo OD98, P103 s popolnostjo in sklep, da je vsota treh težišč S neničelna pri **vsaki** H. Pravila iz [SOP_H](https://github.com/Freeky7819/vmes-lab/blob/131742cf73e7647d8d0ae796471064dc813ebbe5/ros/testi/X-20261220-kape-isti-dvig/SOP_H.md) uporabimo za seštevanje po šopu. Sklepov o odvisnosti, radikalu ali omejenih tipih M ne potrebujemo.

## Dokaz

Predpostavimo prvo H. Za vsako smer s tem profilom označimo velika sloja X,Y in malega Z. Za vsako od 364 projektivnih normal w na slojih dobimo šop štirih smeri. Zapisujemo d=[w(S)=0], u=(Qx(w),Qy(w),Qz(w)) in vⱼ, drugi moment j-te vrstice mreže po NIC_H §2. Za eno ureditev X,Y je cena

    P = COST·V + TABLE(d,u) + Σ A(c,j) [c·u=0] vⱼ.

Neničelni členi A iz `AMP` so označeni z indeksi 1, 2, 5, 12, 14 po SOP_H §1. To so produkti indikatorjev ničel Qz z vY in vZ, Qy z vZ ter Qx z vX in vZ. Prvi dve vrstici upoštevamo v obeh vrstnih redih.

1. Prvih osem koordinat V ima po 364 smereh vsoto nič. Za druge uporabimo nenegativne uteži in nenegativnost iz RANG_H. Na mestu 61 stoji W iz SOP_H §2. Njegova vsota je nenegativna po vseh H skupaj, ker je 364·262-kratnik kvadrata norme vsote centriranih indikatorjev malih slojev. Vsak urejeni par različnih H se pri tem pojavi v enem samem šopu.
2. Za devetkratnik vsote tabel in produktov po 364 smereh ene ureditve ene H da `sop_h.lower` spodnjo mejo **1989**. Uporabljamo identiteto za razcep tabele iz SOP_H §1, nato minimum za vsako od 13 projektivnih oznak c. Za vse histograme iz `signatures(1)` uporabimo pripadajoče energijske meje L(Qc,nⱼ) iz NIC_H. Argument `"center"` tu samo preskoči omejitve tipov. Nobenega pogoja o pripadnosti težišča ne dodamo. DUAL je prazen. Vse c smejo izbrati svoje histograme neodvisno.
3. Vsota cen po vseh šopih, vseh H v njih in obeh ureditvah je tako pozitivna. Na drugi strani izčrpno pregledamo vsak možen šop skozi H enako kot v SOP_H §2. V vseh pogledih H je druga največja celica vsakega velikega sloja največ 41. V prvi fazi še dovolimo (108,96,58), ki ga BB262 izpusti pri izbiri prvega profila.

| Pogledov H v šopu | Mrež | Najvišja strogo negativna cena |
|---:|---:|---:|
| 1 | 3.708.694 | −6.571.725 |
| 2 | 21.654 | −8.263.686 |
| 3 | 58 | −245.293.451.328 |

Med temi 3.730.406 mrežami ima 22 mrež nenegativno ceno. Desetkrat se prečno pojavi (106,96,60), osemkrat (108,96,58) in štirikrat (111,95,56). Preverjevalnik preveri pokritje vsake izjeme. Po NEKRIT262 vse odpadejo. Vsak dejanski šop skozi H bi torej imel strogo negativno ceno. Ker je H vsaj ena, je to protislovje.

## Ponovitev in domet

Po preverjanju navedenih vhodov zaženemo v tem imeniku s Pythonom 3.10+ in standardno knjižnico

```sh
python -B -X utf8 prvi_h.py
```

[Program in cele uteži](prvi_h.py) · [izpis](rezultati/prvi_h.txt). Program preveri aritmetiko in mreže. Geometrijske in klasifikacijske vhode ter tri splošne prepovedi jemlje iz zgoraj navedenih dokazov.

S [PREOSTANE262](https://github.com/Freeky7819/vmes-lab/blob/671060ab604b41ddcb1d39bb743cb6d472c34f6f/ros/testi/X-20261219-kape-kompas/astra/PREOSTANE262.md) in ROB262 ostanejo za prvi prisotni profil le (101,101,60), (101,100,61), (101,99,62) in (101,98,63). Izključitev H kot prve ne dovoljuje črtanja H iz prečnih pogledov teh primerov. Zgornja meja 261 ostaja odprta.
