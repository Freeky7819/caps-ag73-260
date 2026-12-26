# DVA_PARA s standardnim Pythonom in C++17

[Prvotna lema in dokaz](../X-20261220-kape-isti-dvig/DVA_PARA.md) ostaneta enaka. Oddaljena kapa velikosti n=99 ali 100 v F₃⁶ ima največ eno smer s profilom (41,41,n−82). Tukaj sta novi izvedbi obeh izčrpnih iskanj. Ta pot ne zahteva NumPy ali Numbe. Za uporabo leme zadošča ena popolna pot skupaj z njenimi vhodi.

## Ponovitev

Iz tega imenika ob sosednjih mapah `X-20261220-kape-zunaj`, `X-20261219-kape-pogledi` in `X-20261219-kape-kompas/astra` iz [VERIGA261_S](https://github.com/Freeky7819/vmes-lab/blob/cc943e905a11e8aa485fff088b44bef6e87e6db3/ros/testi/X-20261220-kape-skupna-forma/VERIGA261_S.md). Uporabimo enake klasifikacijske in geometrijske vhode kot v DVA_PARA, zlasti modele 41-kap, masno preverbo 45-kap in OD98.

```sh
g++ -O3 -std=c++17 -o osem_std osem_std.cpp
g++ -O3 -std=c++17 -o dva_std dva_std.cpp
python -I -S -B -X utf8 osem_std.py ./osem_std
python -I -S -B -X utf8 dva_std.py ./dva_std
```

Lokalni preizkus je bil na 64-bitnem Windows s prevajalnikom MSVC 14.16 in nastavljenimi potmi za prevajalnik. Prevod z g++ tu še ni bil ponovljen. Za MSVC uporabimo procesor s POPCNT.

```powershell
cl.exe /utf-8 /std:c++17 /EHsc /O2 /W4 /nologo osem_std.cpp
cl.exe /utf-8 /std:c++17 /EHsc /O2 /W4 /nologo dva_std.cpp
python -I -S -B -X utf8 osem_std.py .\osem_std.exe
python -I -S -B -X utf8 dva_std.py .\dva_std.exe
```

## Kaj se ponovi in kaj je skupno

1. [osem_std.py](osem_std.py) dobi vseh 22 izbir in 3.936 okvirjev iz istih `stars.py` in `okviri.txt`. Preveri lastnost kape ter linearnost in bijektivnost vseh preslikav. [osem_std.cpp](osem_std.cpp) izračuna tabelo tretjih točk po števkah v bazi tri. Naredi pregled do osmih izbrisov s sprostitvijo iz §1 DVA_PARA. Uporablja zaporedje seznamov po dolžini in nato po indeksu mesta. [Rezultat](rezultati/osem_std.txt) ima 22 zrcalnih, 1.905.002 drugih parov in 444.531.020 vozlišč. Ujemajo se tudi števci po globinah.
2. [dva_std.py](dva_std.py) uporabi iste modele, afine teste in orbite iz `stik.py`. Ponovi delitev na modele s potrjeno dopolnitvijo in preostale. Oblike pregleda z neposrednimi štirimi zankami po a,b,d,e od 0 do 20. Preveri razpetost vogalov in izračuna obe orientaciji vsake osi. [dva_std.cpp](dva_std.cpp) enumerira pare, izračuna bazene v štirih celicah ter poišče dopolnitve. Vsakič preveri tudi prvo dobljeno kapo v F₃⁶. Priča s 112 točkami se neposredno preveri, nato iskanje ponovi iz prvotnih bazenov s pogojem vsaj n−83 zunanjih točk. [Rezultat](rezultati/dva_std.txt) se ujema s starima vrsticama v vseh spodnjih stolpcih.

| n | Oblike | Bloki | Pari | Začetki s ponovitvami | Vozlišča | Priče | Odprto |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 99 | 503 | 382 | 135.529 | 293.460 | 259.639.799 | 4.869 | 0 |
| 100 | 680 | 500 | 148.857 | 338.148 | 182.605.759 | 3.964 | 0 |

Ob prvi odprti veji ali neuspelem preverjanju priče program vrne napako. Python preveri uspešen izhod in primerja števce. Enakost števcev preverja ponovljivost. Pravilnost je odvisna od argumentov pokritja v DVA_PARA, vhodov in dejanskih pregledov. To je alternativna izvedba istega postopka z več skupnimi pomožnimi moduli. Za slepo recenzijo ostane koristno ločeno preveriti te module in pokritje.
