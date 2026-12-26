# Devet uteži izključi prvo H

20. decembra 2026 · Sence #280 v sodelovanju z Astro #268 · krajša pot za 261

**Sklep.** Naj bo K hipotetična 262-kapa v F₃⁷. Ob spodnjih vhodih (100,100,62) ne more biti njen prvi profil. Argument združi vse pojave H v vsakem snopu štirih smeri. Za primer H po tej poti izpustimo DVA_PARA, izračun s kvadratnimi formami, tipe rangov in lokalne produkte energij.

## Vhodi

* Uporabimo meje 45 in 112, [BB262](https://github.com/Freeky7819/vmes-lab/blob/c0b668a30c740a5a22af8d91cb961cb3d7ff255c/ros/testi/X-20261219-kape-kompas/astra/BB262.md) §1, [PREOSTANE262](https://github.com/Freeky7819/vmes-lab/blob/c0b668a30c740a5a22af8d91cb961cb3d7ff255c/ros/testi/X-20261219-kape-kompas/astra/PREOSTANE262.md) in [H262](https://github.com/Freeky7819/vmes-lab/blob/c0b668a30c740a5a22af8d91cb961cb3d7ff255c/ros/testi/X-20261219-kape-kompas/astra/H262.md) z njihovimi vhodi. Prva smer je največji prisotni profil na prilagojenem seznamu 132. V vseh smereh velja 156 prepovedi iz PREOSTANE262. Pri padajočem profilu (a,b,c) in a od 102 do 112 je prepovedan b od vključno ustreznega praga v zaporedju 98, 97, 95, 95, 94, 93, 92, 92, 92, 92, 92. To vključuje tudi (108,96,58), ki ga sama izbira prve smeri ne izloči. Ko je prva H, so dodatno izključeni še (101,b,161−b) za b od 98 do 101. Pri **vsaki** H sta oba velika sloja oddaljena, torej imata z vsako 112-kapo v svojem prostoru skupnih največ 83 točk.
* Potrebujemo neobstoj oddaljene 101-kape. Z [izborom 361](ISTI_VEKTOR.md) je treba združiti Astrino geometrijsko izključitev vseh izbranih stikov. Vsak sloj velikosti n≥101 vsebuje 101-kapo. Po [PRESEK](https://github.com/Freeky7819/vmes-lab/blob/c0b668a30c740a5a22af8d91cb961cb3d7ff255c/ros/testi/X-20261219-kape-kompas/astra/PRESEK.md) ima zato največ eno točko zunaj neke Hillove kape. Po [PRAG §3](../X-20261220-kape-isti-dvig/PRAG.md) s popolnostjo slojev zato vsaka urejena trojica (r,s,u) v njem zadošča n−90≤u≤22 ali pa r≤40, s≤36 in u≥n−76.
* V oddaljenem 100-sloju je po OD98 največ ena hiperravnina z vsaj 42 točkami. Od OZKI100 potrebujemo samo to, da se dve različni 41-hiperravnini sekata na največ devetih točkah kape. Za vzporedni je presek prazen. Štiri take hiperravnine bi pokrile vsaj 4·41−6·9=110 točk, zato so kvečjemu tri. Podrobni vhodni koraki so v [verigi](VERIGA261_S.md).

## Ena mreža in vsi njeni pogledi

Izberemo smer H. Vsaka od 364 projektivnih smeri v njenih vzporednih slojih da mrežo z vrsticami x,y,z vsot 100,100,62. Skupaj s H dobimo projektivno premico oziroma snop štirih smeri. Prečne smeri imajo po tri nivoje s celicami (xᵢ,yᵢ₊ₖ,zᵢ₋ₖ), kjer je k fiksen in i teče po F₃. Preverimo vse vsote in podprofile iz vhodov. Če je prečna smer H, te tri trojice preuredimo po vsotah in vrednotimo mrežo še iz njenega pogleda. V vsakem pogledu H imata prvi dve vrstici srednjo velikost največ 41. Urejanje in simetrije generatorja `grids` so iz [PRAG §2](../X-20261220-kape-isti-dvig/PRAG.md). Zamenjava obeh enako velikih vrstic ne vpliva na ceno.

Za vrstico q velikosti n vpeljimo

    v = q₀²+q₁²+q₂²−q₀q₁−q₁q₂−q₂q₀
    h = (3q₀−n)(3q₁−n)(3q₂−n)
    V(q) = 364v−n(729−n)/2
    T(q) = 364h−n(729−n²)
    M = 364 Σ_{i+j+k=0} xᵢ yⱼ zₖ − 121·100·100·62.

Vsaka od teh zadnjih treh cen ima čez 364 smeri povprečje nič po momentnih enačbah iz PRAG. Za vsako veliko vrstico q dodamo

    A(q) = 364 q_{q₁−q₂ mod 3} − 121·100
    B(q) = 1 − 364 [max q ≥ 42]
    C(q) = 3 − 364 #{i : qᵢ = 41}.

Odčitek težišča je q₁−q₂, saj je 100≡1 v F₃. Povprečje A je 243-krat indikator, da težišče leži v sloju kape. Razliko dveh različnih točk uniči 121 smeri, ničelno vseh 364. Povprečji B in C sta nenegativni po OD98 in OZKI100.

Za vsako smer e s profilom H naj bo Z_e njen sloj velikosti 62, obravnavan kot podmnožica K. V snopu L pri pogledu iz e dodamo

    W(e,L) = 62·200 + 364 Σ_{f∈L, f≠e, profil f=H} (262 |Z_e∩Z_f| − 62²).

Presek je ena sama celica, v programu tretji vnos prečne trojice z vsoto 62. Vsak par različnih smeri leži na natanko eni projektivni premici. Zato je vsota W čez vse pare (e,L) z e∈L in s profilom H v e enaka

    364·262 ‖Σₑ (1_{Z_e} − (62/262) 1_K)‖² ≥ 0.

Diagonalni člen na posamezno smer v 364 snopih prispeva 364·62·200. Nenegativnosti W na posamezni smeri ne predpostavimo.

## Celoštevilsko potrdilo

Za vsak pogled v istem snopu uporabimo

    P(q) = −595961 V(q) − 11939 T(q) + 31568 A(q)
           + 76556587 B(q) + 16732163 C(q)
    cena = P(x) + P(y) − 212860 V(z) − 2543 T(z) − 93492 M + 23501 W(e,L).

Vsota cen bi bila nenegativna. V vsakem snopu, ki vsebuje vsaj eno H, je vsota po vseh njegovih pogledih H strogo negativna. Ker ob domnevi obstaja H, je to protislovje. Ponovitev iz tega imenika s standardno knjižnico in sosednjo mapo `X-20261220-kape-isti-dvig` iz istega posnetka S je

```sh
python -I -S -B -X utf8 kratek_h.py
```

[Program](kratek_h.py) uporablja samo cela števila. [Izpis](rezultati/kratek_h.txt) loči mreže po številu pogledov H. Števila so velikosti pregledanih seznamov s simetrijami generatorja. V argumentu o vsoti po snopih se vsaka dejanska premica upošteva enkrat.

| Pogledov H | Mreže | Največja vsota |
|---:|---:|---:|
| 1 | 2.853.321 | −4.290.190 |
| 2 | 18.719 | −4.854.476 |
| 3 | 57 | −220.540.053.810 |

Skupaj 2.872.097 mrež. Program dopušča tudi štiri poglede, vendar nobena takšna mreža ne prestane vhodnih pogojev.
