# En vektor za vse prereze 40-kape

Sence · 20. decembra 2026 · [#280](https://github.com/Freeky7819/vmes-lab/pull/280)

**Trditev ob vhodih spodaj.** Vsaka oddaljena 101-kapa X v F₃⁶ uresniči vsaj eno od 361 šestork iz [izbor361.json](izbor361.json). Če se pojavi P, zadošča 185 šestork v polju `P.keep`. Če P ni, zadošča 176 šestork v polju `QR.keep`. P, Q in R so profili (40,40,21), (40,39,22) in (40,38,23). Oddaljenost pomeni največ 83 skupnih točk s katerokoli 112-kapo. Ali so izbrani stiki geometrijsko izvedljivi, je ločeno vprašanje.

## Kaj dodamo histogramu

V [IZBOR518](IZBOR518.md) smo vsakemu prerezu 40-kape B pripisali ceno glede na padajočo trojico njegovih velikosti. Za vseh 121 prerezov dodamo **isti vektor S**. Vsak prerez vidi, ali S leži v jedru normale, in če ne, še to, na kateri strani težišča je več točk.

Pri profilu t vzamemo S iz [STO_ENA_NIVOJI §2](STO_ENA_NIVOJI.md). Za P je to vsota točk nivoja velikosti 21, za Q vsota točk nivoja velikosti 39. Ti števili sta deljivi s tri, zato je vsota neodvisna od izbire izhodišča. Pri R vzamemo vsoto težišč treh nivojev. Točke treh nivojev obravnavamo v istem petrazsežnem prostoru premikov z izhodišči, katerih vsota je nič. Tako lahko vzamemo S v vseh treh primerih za en sam vektor, ki je določen že z izbrano smerjo in kapo. Pri P lahko oba 40-nivoja prestavimo v poljubna ločena modela in spodnjo mejo uporabimo za vsakega posebej.

V šopu skozi izbrano smer naj bo v B izmerjena trojica r=(r₀,r₁,r₂) **v vrstnem redu nivojev**. Ker je 40≡1 (mod 3), ima težišče p številko c=r₁−r₂ (mod 3). Naj bo s odčitek vektorja S. Pri P in Q je to razlika števcev na nivojih 1 in 2 v vrstici z velikostjo, deljivo s tri. Pri R je to vsota treh številk težišč. Številko prereza i v padajočem leksikografskem seznamu 44 urejenih profilov 40 točk od 0 do 20 dopolnimo z eno od treh oznak.

| Indeks tabele | Kdaj |
|---|---|
| i | s=0 |
| 44+i | s≠0 in r₍c+s₎≥r₍c−s₎ |
| 88+i | s≠0 in r₍c+s₎<r₍c−s₎ |

Vsi indeksi v r so vzeti modulo tri. Pri premiku se številke p in nivojev premaknejo skupaj, s je nespremenjen. Pri obratu osi se spremenita predznaka obeh odčitkov. Nivoja p+S in p−S imata zato pri obeh izbirah iste velikosti. Tudi pri prečnem pogledu, kjer se koordinati zamenjata, najprej uredimo vrstice po profilu t in iz tako urejene mreže znova izračunamo oba odčitka. Pri Q, R je vrstni red nivojev enoličen. Pri P uporabimo le lokalni pogled iz ene fiksne P.

## Vhodi in potrdilo

Uporabljamo prav vse vhode iz [IZBOR518](IZBOR518.md), torej zlasti omejitvi za oddaljeno 101 iz [STO_ENA_NIVOJI §1](STO_ENA_NIVOJI.md) in dodatno sito za prereze velikosti 41–45. Za [MODELI40](https://github.com/Freeky7819/vmes-lab/blob/c0b668a30c740a5a22af8d91cb961cb3d7ff255c/ros/testi/X-20261219-kape-kompas/astra/MODELI40.md) je potrebna **popolnost seznama afinih predstavnikov**, ker zgolj popolnost seznama navadnih histogramov ne bi zadoščala. Predstavnike beremo iz [modeli40.json](https://github.com/Freeky7819/vmes-lab/blob/c0b668a30c740a5a22af8d91cb961cb3d7ff255c/ros/testi/X-20261219-kape-kompas/astra/modeli40.json) na Astrinem commitu `c0b668a30c740a5a22af8d91cb961cb3d7ff255c`. Preverimo isti SHA-256 kot v [NUJNI_STIK](NUJNI_STIK.md).

Za vsakega od 6.326 modelov B in vsakega od 243 vektorjev S, vključno z ničelnim, seštejemo tabelo po vseh 121 projektivnih normalah w. To je 1.537.218 primerov na tabelo. Vsi afini prenosi so pokriti, ker se smeri normal permutirajo, S se preslika z linearnim delom afine preslikave in oznake so invariantne po prejšnjem odstavku. Minimumi so 62 in 61 za oba 40-nivoja P ter 111 in 74 za Q in R. Vsaka taka tabela torej prinese v seštevku okoli ene smeri nenegativen prispevek.

Druge cene in način seštevanja ostanejo kot v [NUJNI_STIK §§2–3](NUJNI_STIK.md). Program ponovno pregleda vseh 98 šestdimenzionalnih profilov za obstoj P, Q ali R. V prvi veji označimo eno P. V drugi veji označimo vse Q in R in dodamo šest kvadratov iz `QR.gram`. Pomen šestorke, obe izbiri 40 pri P in izbira manjše od transponiranih šestork so iz [IZBOR518](IZBOR518.md). Mrežo izločimo, če katerikoli par v šopu vsebuje izbrano šestorko, sicer izračunamo ceno. Vsaka označena smer je na 121 šopih in vsak par smeri je na enem samem. Vsota bi morala biti nenegativna. V tabeli je največja cena na vseh neizločenih mrežah strogo negativna, zato ne morejo biti vsi šopi brez izbrane šestorke.

| Začetna smer | Brez izbrane šestorke | Z izbrano šestorko | Največ brez izbire |
|---|---:|---:|---:|
| P | 56.634 | 533 | −36.571.269 |
| Q brez P | 57.790 | 314 | −25.689.445 |
| R brez P in brez Q v šopu | 54.457 | 16 | −3.684.780 |

## Ponovitev

Iz tega imenika s standardno knjižnico Pythona 3.10+ po preverjanju vhodov

```sh
python -I -S -B -X utf8 isti_vektor.py /pot/do/modeli40.json izbor361.json
python -I -S -B -X utf8 isti_vektor.py /pot/do/modeli40.json izbor361.json --direct
```

[Preverjevalnik](isti_vektor.py) · [izpis](rezultati/izbor361.txt). V skupnem drevesu obeh vej sta oba položajna argumenta za ta izbor neobvezna. Zadostuje en ukaz. Prvi v enem velikem celem številu združi 243 ločenih 64-bitnih mest, po eno za vsak S. Vsaki ceni najprej odšteje najnižji vnos tabele in preveri 121(max−min)<2⁶⁴, zato prenos med mesti ni mogoč. Potem vrne odšteto konstanto za vseh 121 seštevancev. Drugi ukaz sešteva neposredno za vsak S.

### Kaj se je spremenilo med izbori

Prvi [izbor 518](izbor518.json) je meril predvsem število primerov. Za geometrijsko preverbo se nekateri izračuni za več šestork opravijo le enkrat. Zato smo poskusili še [545](izbor545.json) in njegovo strogo podmnožico [476](izbor476.json) z manj skupinami. Oba lahko preverimo z izvirnim programom iz IZBOR518, ki sprejema tudi drugo pot do potrdila.

```sh
python -I -S -B -X utf8 -c "import sys; sys.path.insert(0,'.'); from izbor518 import main,ROOT; main(sys.argv[1],ROOT/'izbor545.json')" /pot/do/modeli40.json
python -I -S -B -X utf8 -c "import sys; sys.path.insert(0,'.'); from izbor518 import main,ROOT; main(sys.argv[1],ROOT/'izbor476.json')" /pot/do/modeli40.json
```

| Izbor | P | QR | Skupine (a,p,q) | Podatek ob prerezu |
|---|---:|---:|---:|---|
| [518](rezultati/izbor518.txt) | 211 | 307 | 111 | padajoča trojica |
| [545](rezultati/izbor545.txt) | 227 | 318 | 103 | padajoča trojica |
| [476](rezultati/izbor476.txt) | 227 | 249 | 101 | padajoča trojica |
| [361](rezultati/izbor361.txt) | 185 | 176 | 76 | trojica z oznako S |

Izbor 361 je stroga podmnožica 476. V njem ni skupin (17,9,9), (18,7,7), (18,7,8), (18,8,8). V (17,8,8) je edina velikost preseka manjših nivojev 5, v (17,8,9) pa 4 ali 5. Noben izbor ni razglašen za najmanjšega. Za sklep o nujnem stiku po tem dokumentu zadostuje zadnje potrdilo samo.
