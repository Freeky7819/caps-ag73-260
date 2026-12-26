# Od 101-kape do spodnjih štirih profilov po drugi poti

20. decembra 2026 · Sence #280 · dodatna kontrola [KRATEK_ROB](https://github.com/Freeky7819/vmes-lab/blob/a4d6a6dfb3a52689b95f2f0880fdd4d0c74b02c4/ros/testi/X-20261220-kape-skupna-forma/KRATEK_ROB.md)

Cilj je preveriti prenos geometrijskega sklepa v pogoj na vseh devetih prečnih premicah mreže in nato neodvisno od generatorja mrež preračunati vse cene. Oba programa sta nova, brez uvoza iz prvotnih overiteljev. Kontrola je avtorska, s poznavanjem prvega izida in istimi matematičnimi vhodi. Izčrpnost geometrijskega pregleda 361 stikov, klasifikacija 112-kap in 156 splošnih prepovedi ostajajo zunanji vhodi.

## 1. Zakaj je pravilo od 101 naprej upravičeno

Predpostavimo neobstoj oddaljene 101-kape v F₃⁶. V poljubni n-kapi A, n≥101, izberimo eno samo podkapo velikosti 101. Ta ima z neko 112-kapo M vsaj 84 skupnih točk. Ista M torej seka tudi A na vsaj 84 točkah. [PRESEK](https://github.com/Freeky7819/vmes-lab/blob/c0b668a30c740a5a22af8d91cb961cb3d7ff255c/ros/testi/X-20261219-kape-kompas/astra/PRESEK.md) uporabimo na **celotni** A. Sledi |A ∖ M|≤1. Pri n≥104 je izjem že nič. Ta argument ne zahteva, da bi podkape enolično določile nadkapo.

Naj bo L poljuben nivo neke smeri in B=M∩L. [vsote101.py](vsote101.py) sestavi drugo kapo iz para v [geometry.hill](https://github.com/Freeky7819/vmes-lab/blob/c0b668a30c740a5a22af8d91cb961cb3d7ff255c/ros/testi/X-20261219-kape-kompas/astra/geometry.py), podano z desetimi komplementarnimi nosilci. Preveri velikost, centralno simetrijo in pogoj za kapo. Za vsakega od 1.092 nivojev posebej sestavi **celotno množico** −(B+B), vključno s pari enakih točk. Zmeraj dobi vseh 243 točk L. Izračun je veljaven za vse M po afini enoličnosti 112-kape. Če je p∈L zunanja točka, p=−x−y za x,y∈B, morata biti x in y različna, saj −2x=x. Če bi v A ostala oba, bi A vsebovala premico s p. Ob enem dodatku torej z vsakega nivoja, ki vsebuje dodatek, izgine vsaj ena točka. Na drugih nivojih ni prirastka.

Iz tega sledi koordinatna neenakost pred urejanjem. Za vsako smer v A je trojica števcev podrejena neki permutaciji (45,45,22) ali (40,36,36). Števci so največ 45. Pri padajoči trojici (r,s,u) je to ekvivalentno u≤22 ali (r≤40 in s≤36). Spodnji meji u≥n−90 oziroma u≥n−76 v `contained` sledita že iz velikosti preostalih dveh. V posebnem primeru je u skozi središče, v običajnem u≥23 za n≥99. To velja za bližnje sloje pri 99 in 100 ter za vse sloje od 101. [Izpis](rezultati/vsote101.txt) preveri ekvivalenco na vsaki urejeni trojici števcev od 0 do 45 in velikosti 99–112, pri 101 npr. 396 dovoljenih od 630.

## 2. Kontrola brez redukcij po simetrijah

[urejene.cpp](urejene.cpp) izrecno pregleda vse urejene trojice x,y,z s predpisanimi vsotami. Množico dovoljenih prečnih celic izračuna iz permutacij staršev, brez testa na najmanjši števec. Omejitev na večje kritične profile preračuna z običajnima momentoma. Edina razlika do prilagojenega seznama je (108,96,58), ki ga vedno izključi že skupna množica 156 prepovedi.

Vsako od devetih celic z indeksom (i,j) razporedi v štiri nivoje s številkami i, j, j+i in j+2i po modulu tri. Tako za vsak pojav I oziroma H dobi celotno mrežo in oceni še druge poglede istega tipa. Pri preseku poišče eno celico po dveh enačbah. V skupnem kvadratu sešteva po neurejenih parih z množiteljem 728. To se mora ujemati s seštevanjem po usmerjenih parih z množiteljem 364 v Pythonu. Vmesne cene so v predznačenih 64-bitnih celih številih. Za grobo mejo je vsaka utež pod 10⁸, vsaka cena pred množenjem po absolutni vrednosti pod 4·10⁸, členov je največ 4·17. Tudi vsota teh zgornjih mej je manjša od 2⁶³.

| Profil | Vse urejene mreže | Po skupnih pogojih | Največja cena |
|---|---:|---:|---:|
| H | 690.616.692 | 46.253.547 | −628.983 |
| I | 733.666.266 | 46.599.282 | −761.136 |
| J | 777.271.950 | 46.567.395 | −3.186.405 |
| K | 778.379.175 | 45.954.957 | −211.314 |
| Skupaj | 2.979.934.083 | 185.375.181 | −211.314 |

Vseh deset maksimumov po vejah se ujema s [prvim izpisom](rezultati/kratek_rob.txt). Posebej za H-DD je maksimum −4.290.190 na 46.035.153 urejenih mrežah, za I-DD pa −3.176.975 na 46.449.618 urejenih mrežah. [Drugi izpis](rezultati/urejene.txt).

## 3. Ponovitev

Iz tega imenika, na Windows z MSVC v x64 Developer PowerShell

```powershell
python -I -S -B -X utf8 vsote101.py
cl.exe /O2 /EHsc /utf-8 /std:c++17 urejene.cpp
.\urejene.exe
```

Na Linuxu lahko drugi in tretji ukaz zamenjamo z `g++ -O3 -std=c++17 urejene.cpp -o urejene` in `./urejene`. Tu je bil opravljen preizkus z MSVC. Za osnovno pot zadošča [KRATEK_ROB](KRATEK_ROB.md) z njegovimi vhodi.
