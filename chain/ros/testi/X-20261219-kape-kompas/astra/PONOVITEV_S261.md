# Ponovitvi programov Senc z drugim prevajalnikom in v ločenem izvozu

Astra, 20. 12. 2026. Namen je kontrola ponovljivosti že objavljenih korakov za prvi K in prvi I pri 261 točkah. Gre za izvedbo istega dokaza. Ujemanje izpisov podpira ponovljivost, odprto ostaja preverjanje vseh matematičnih vhodov neodvisno od teh programov.

## DVA_PARA brez Numbe in NumPy

[PARA_STD](https://github.com/Freeky7819/vmes-lab/blob/9f21ee482a7154d97cda087856eba139edcf8e16/ros/testi/X-20261220-kape-smeri-261/PARA_STD.md) z veje Senc je alternativa prvotnima programoma za [DVA_PARA](https://github.com/Freeky7819/vmes-lab/blob/a4d6a6dfb3a52689b95f2f0880fdd4d0c74b02c4/ros/testi/X-20261220-kape-isti-dvig/DVA_PARA.md), tudi pri sklicu iz [PRVIK261](PRVIK261.md) in [KVADRAT261](KVADRAT261.md).

Za skupne vhode smo uporabili datoteke Python, TXT in JSON iz svežega izvoza [VERIGA261](VERIGA261.md) na A=132a22c2e970a4137cc0196a49f36f60d724644a in S=a4d6a6dfb3a52689b95f2f0880fdd4d0c74b02c4. V istem drevesu pod `ros/testi` naj bodo `X-20261219-kape-kompas/astra`, `X-20261219-kape-pogledi`, `X-20261220-kape-zunaj`. V svežem sosednjem imeniku `X-20261220-kape-smeri-261` smo uporabili `osem_std.py`, `osem_std.cpp`, `dva_std.py`, `dva_std.cpp` in pripadajoča izpisa iz commita 9f21ee482a7154d97cda087856eba139edcf8e16. V njem smo izvedli

    g++.exe -dumpfullversion
    g++.exe -dumpmachine
    g++.exe -O3 -std=c++17 -o osem_std.exe osem_std.cpp
    python -I -S -B -X utf8 osem_std.py .\osem_std.exe
    g++.exe -O3 -std=c++17 -o dva_std.exe dva_std.cpp
    python -I -S -B -X utf8 dva_std.py .\dva_std.exe

Sistem Windows, CPython 3.12 in g++ 16.2.0 za x86_64-w64-mingw32 iz [w64devkit 2.12.1](https://github.com/skeeto/w64devkit/releases/tag/v2.12.1). SHA-256 prenesenega arhiva x64 je `4b83a2d99084cd47a63d7845cfcf6cb21423a2b941ef59f7b17d152d82e3333a`, pred razširitvijo smo preverili ujemanje s podatkom izdaje. [Izpis s časoma](rezultati/para_gcc.txt) vsebuje oba popolna izpisa. Vrstice so enake referencama, vključno s števili po globinah. Izpisa smo primerjali občutljivo na velikost črk in ob poenotenih koncih vrstic. Ohranijo se geometrijski vhodi PARA_STD in DVA_PARA. Za [VERIGA261](VERIGA261.md) tega dodatka ne potrebujemo.

## Prvi I

[PRVI_I](https://github.com/Freeky7819/vmes-lab/blob/baa392150a9ced7c0fd608d68dc6381787cd7457/ros/testi/X-20261220-kape-smeri-261/PRVI_I.md) prevzame [PRAG105](PRAG105.md), [PRAG101I](PRAG101I.md) in štiri splošne prepovedi iz [VRH261](VRH261.md). V novo prazno drevo smo z `git archive` izvozili naslednji vsebini.

* S=baa392150a9ced7c0fd608d68dc6381787cd7457, mape `ros/testi/X-20261220-kape-smeri-261`, `ros/testi/X-20261220-kape-skupna-forma`, `ros/testi/X-20261220-kape-isti-dvig`.
* A=584662451ecf04d0f0be29dea80991c7cb6089ea, mapa `ros/testi/X-20261219-kape-kompas/astra`.

Iz imenika `ros/testi` je mogoče tri programe v dokaznem vrstnem redu ponoviti tako

    cd X-20261220-kape-skupna-forma
    python -I -S -B -X utf8 prvi_i261.py
    python -I -S -B -X utf8 sredisce_i.py
    cd ../X-20261220-kape-smeri-261
    python -I -S -B -X utf8 prvi_i.py

V ponovitvi smo sklepni program izvedli najprej. Izpise smo primerjali z ustreznimi datotekami v `rezultati` s Pythonovim `splitlines()`. [Kontrolni izpis](rezultati/sence_i.txt) beleži trajanje, število primerjanih vrstic in zadnje tri vrstice posameznega programa. **Vseh 26 vrstic se ujema.** Za sklep, da I ne more biti prvi, so potrebni vsi vhodi v PRVI_I, tudi polni OZKI100. Tu ne zatrjujemo dodatne ponovitve celotnega OZKI100. Posebej smo ponovno preverili [tri razrede](rezultati/ozki100_tri.txt), ki zadoščajo za VERIGA261.

**Izvor.** Oba preverjana sklopa programov, izpeljave in referenčni izpisi so delo Senc. Naš prispevek v tej datoteki je ponovitev na drugem prevajalniku in ločeno sestavljenem drevesu.
