# Ponovitev z dvema posnetkoma

**zamrznjeno na commitih A=1fcfb3c56332ce46dc11c5551ff67f638ec1c802 S=5a04310bf8a88be7e90f310208afb6f7504d41bf**

To je dodatek k skupnemu [receptu VERIGA262.md](https://github.com/Freeky7819/vmes-lab/blob/d1fd419aa9200cc7559c8bf202513f2fe5b4cc8a/ros/testi/X-20261219-kape-kompas/astra/VERIGA262.md) za **236 ≤ a(7) ≤ 262** ob tam navedenih vhodih. A in S sta posnetka kode ter podatkov. Dokument, ki zapiše oba že obstoječa SHA, je na kasnejšem commitu. [A](https://github.com/Freeky7819/vmes-lab/tree/1fcfb3c56332ce46dc11c5551ff67f638ec1c802/ros/testi/X-20261219-kape-kompas/astra/) ima `stik40_astra.py`. [S](https://github.com/Freeky7819/vmes-lab/tree/5a04310bf8a88be7e90f310208afb6f7504d41bf/ros/testi/) vsebuje tako geometrijo iz #267 kakor [isti dvig](https://github.com/Freeky7819/vmes-lab/tree/5a04310bf8a88be7e90f310208afb6f7504d41bf/ros/testi/X-20261220-kape-isti-dvig/) iz #280.

Pri izvozu program izklopi samodejno pretvorbo koncev vrstic samo za ta klic Gitovega ukaza. Za vseh 577 + 203 datotek primerja vsebino neposredno z identifikatorji objektov v drevesu vsakega commita. Tako dobimo enake datoteke tudi na Windows z nastavitvijo `core.autocrlf=true`. Dodatna kontrola za zaključek je [seznam 51 podpisov SHA-256](https://github.com/Freeky7819/vmes-lab/blob/d1fd419aa9200cc7559c8bf202513f2fe5b4cc8a/ros/testi/X-20261219-kape-kompas/astra/podpisi262.sha256).

## Hitra kontrola

Iz korena klona vmes-lab, na veji #280 z [dodatnim programom](posnetek262.py). Potrebujemo Python 3.10+ in Git. Mapa za izvoz mora biti nova in njena nadrejena mapa mora obstajati. Program ne spremeni trenutne veje. Za Windows v PowerShellu na primer

```powershell
git fetch --no-tags origin refs/pull/268/head refs/pull/280/head
$cilj = Join-Path 'D:\Projekti' ('ponovitev262-' + [guid]::NewGuid().ToString('N'))
python -I -S -B -X utf8 ros/testi/X-20261220-kape-isti-dvig/posnetek262.py $cilj --zakljucek 2
```

Na Linuxu, iz korena klona, z izbranim novim imenikom za izvoz

```sh
git fetch --no-tags origin refs/pull/268/head refs/pull/280/head
python3 -I -S -B -X utf8 ros/testi/X-20261220-kape-isti-dvig/posnetek262.py ../ponovitev262 --zakljucek 2
```

Brez `--zakljucek 2` dobimo le izvoz in hiter preizkus uvozov. Oba vrstna reda preverimo v ločenih procesih, z menjavo vrstnega reda imenikov v iskalni poti Pythona in z menjavo zaporedja uvoza. Preverimo tudi istovetnost funkcij, ki jih kličejo `os43.py`, `petqq.py`, `polni40.py` in `skupaj102.py`. V svežem drevesu lahko posebej poženemo še `python -I -S -B -X utf8 uvozi262.py` iz imenika astra.

Možnost `--zakljucek N` požene `veriga262.py` z N delavci v PRESEK98, primerja vseh 297 vrstic z `astra/rezultati/veriga262.txt` brez razlik v koncu vrstice LF/CRLF ter zahteva izhodno kodo nič. Ob uspehu izpiše `Zaključek 297/297, vse vrstice enake.` in `OK`. Referenčni izpis je pričakovani rezultat in se ne uporablja za izbiro vej.

Možnost `--os43 POT_DO_PROGRAMA` uporabi že prevedeni [os43.cpp](https://github.com/Freeky7819/vmes-lab/blob/5a04310bf8a88be7e90f310208afb6f7504d41bf/ros/testi/X-20261220-kape-zunaj/os43.cpp) iz S z dvema delavcema in [os43.py](https://github.com/Freeky7819/vmes-lab/blob/5a04310bf8a88be7e90f310208afb6f7504d41bf/ros/testi/X-20261220-kape-zunaj/os43.py). Gonilnik na novo izračuna in primerja vseh 69 vrstic. Tudi to možnost je treba podati pri ustvarjanju novega imenika. Če sta podani obe, teče najprej os43.

## Obseg

Celoten recept vključuje še predhodno geometrijo, klasifikacijske vhode in iskanja v C++. V njem velja omejitev **1–16 delavcev** za [stik102](https://github.com/Freeky7819/vmes-lab/blob/5a04310bf8a88be7e90f310208afb6f7504d41bf/ros/testi/X-20261220-kape-zunaj/stik102.py#L135), tudi za stik101, in **1–32** za [pregled101](https://github.com/Freeky7819/vmes-lab/blob/5a04310bf8a88be7e90f310208afb6f7504d41bf/ros/testi/X-20261220-kape-zunaj/pregled101.py#L23) ter [pregled102](https://github.com/Freeky7819/vmes-lab/blob/5a04310bf8a88be7e90f310208afb6f7504d41bf/ros/testi/X-20261220-kape-zunaj/pregled102.py#L23). Parameter PRESEK98 je ločen.

Pri prehodu iz #267 na S sta poddrevesi `X-20261220-kape-zunaj` in `X-20261219-kape-sence/znotraj` enaki posnetku `b6731a191c4d78379d2bd08e0911ed75e3f6794c`. Med starim zaključkom na A₀=`717cc63363dff72cb18274202325c53c1b60910b` in A se niso spremenili `veriga262.py`, njegov referenčni izpis in šest modulov, ki jih bere iz S. V primerjavi s prejšnjim posnetkom istega dviga `c447a51fc1030f4246b77110a5b761b518a780f2` ima samo `overi_i.py` med šesterico dodan neobvezen parameter `exceptions=()`. Pri tem zaključku ostane prazen.
