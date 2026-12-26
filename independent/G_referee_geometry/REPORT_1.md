# Recenzija paketa recenzija260: G1–G7

Pred začetkom o tem dokazu nisem videl ničesar. Poznal sem le splošna dejstva o kapah (največje velikosti 9, 20, 45, 112), ki jih naloga navaja kot W1.

Orodje: samo ukazna lupina (Python, g++). Brez spleta, spomina, repozitorijev, brskalnika, skillov, podagentov. Preklopa modela nisem zaznal; delovni proces se je enkrat znova zagnal, delo se je nadaljevalo iz iste mape.
Odstopanje: uradni polni zagon modeli40.py sem pomotoma sprožil in ga pred koncem ustavil; njegovega izpisa nisem uporabil.

## Pomen izidov
- POTRJENO: prebral sem argument in kodo, napake nisem našel, navedeni lastni račun se ujema.
- "Polni zagon" je ločeno: velikih iskanj nisem ponovil v celoti. Zanje imam le arhiv paketa in svoj vzorec.

## Raba W1 in W2
- W1: meje 9 in 20 v G5 (REZ40, tvorba), enoličnost 20-kape v G5, meja 20 na celico in 45 na premico v G1–G4, G6, G7, 112-kapa kot definicija oddaljenosti.
- W2: G1, G2, G3, G4 (banke 41–45) in sito fits5 v G6. Neodvisno sem jo izpeljal iz seznama 40-kap: 258, 30, 4, 1, 1 razredov pri 41–45 in 0 pri 46. W2 je torej odveč, če velja G5.

## G7
1. POTRJENO. Vseh 913 predlog je paroma neekvivalentnih, vsak od 517.127 rezov se preslika na natanko eno. Število osi sem dobil po drugi poti, iz orbit grup avtomorfizmov modelov: L 342.905/103.044/87.122/2.533/695 in R 2.634.857/399.407/1.175.135/283.000/1.027.248. Vseh deset se ujema. Primer bi izpadel, če bi bili dve predlogi ekvivalentni, če bi manjkal avtomorfizem ali če pri |B|=|C| ne bi bilo obeh usmeritev.
2. POTRJENO. Prepovedi stikpqr.cpp:142–162 pokrijejo vse premice mreže. Bounds (91–106) je pravi minimum po predponah. Klike dajo zgornjo mejo. Zanka 67–83 pregleda prvo izbrano točko med prvimi slack+1.
3. POTRJENO. Oddaljena 101-kapa ima zunaj vsake M vsaj 18 točk (presek.cpp:159). M se preveri z iscap (219). Meja cut velja le za isti par osi (165); drugi spust se začne znova iz celotnih bazenov (176).
4. POTRJENO.
5. POTRJENO. Lasten iskalnik: 34 celih blokov in 37 delov blokov, a=16–20, tudi obrnjeni bloki in a=17 s pričami. Število parov z dopolnitvijo se ujema s pričami arhiva, odprtih 0, zunaj M največ 1 točka. Pri prvi primerjavi delov se trije niso ujemali (47/45, 37/35, 7/6). Vzrok je izbira predstavnika L: vsota po delu R ni invariantna. Z istim predstavnikom na obeh straneh se vsi trije ujemajo (39, 10, 5).
6. NAPAKA V KONTROLAH (ne v kodi):
   - M2 (izpuščena zamenjava k1,k2, stikpqr.cpp:121), M6 (preskok a>=17) in M7 gredo skozi --cpp --vzorec. Privzeti zagon brez --cpp ne ujame nobene napake v C++ (M1, M2, M6).
   - Vzorec ima štiri bloke, vsi a=16, nobeden obrnjen. Obrnjenih blokov je 2.805, blokov z a>=17 je 3.527; ti v paketu nikoli niso primerjani s pythonsko izvedbo.
   - Ciljni blok (580,8,10) ujame M2, (912,6,6) ujame M6. M1, M3, M4, M5, M8 vzorec ujame.
   Polni zagon (15.666 blokov, 108e9 vozlišč): NEPREGLEDANO, samo arhiv.

## G6
1. POTRJENO. Mreže do premika, predznaka in striga, 98 profilov, obe 40-ravnini pri P, vse prečne dvojice.
2. POTRJENO. Vsota vsake značilke po 121 šopih je nič ali nenegativna; kjer je cena strogo negativna, izpustitev ni možna.
3. V sami izbiri 361 priče ne nastopajo. V vhodih (stik101, mesani, ostali) velja isto kot pri G4. V rez17_101.cpp:198–206 je prag 17 točk zunaj M pravilen (101−17=84).
4. NAPAKA (manjša): isti_vektor.py:197, izbor518.py:203 in nujni_stik.py:168 uporabljajo ROOT.parents[1], pravilno je parents[0]. ISTI_VEKTOR.md trdi, da sta argumenta neobvezna; ukaz brez argumentov se konča s FileNotFoundError. S podano potjo deluje, veriga260.py jo poda.
   STO_ENA.md in STO_DVE.md se sklicujeta na Z/REZULTATI.md in sence/znotraj/REZULTATI.md, ki ju v paketu ni. Lemo o rezu z vsaj 17 točkami nadomesti REZ40.
5. POTRJENO. Lastna izvedba da 56.634/533/−36.571.269, 57.790/314/−25.689.445, 54.457/16/−3.684.780, minimume tabel 62, 61, 111, 74 in obstoj P/Q/R z −17.010. Značilke držijo na 300 resničnih 101-kapah (P 135, Q 165) in 200 manjših kapah tipa R. Cene cena101 držijo na 325 resničnih kapah (13 od 14 primerov; primera delta tako ni mogoče preveriti), cena101.py se izteče. Seznami parov 41 proti 42+ se ujemajo za vse velikosti 6–20 polnega razpetja, vzorec brez oddaljene.
   NEPREGLEDANO: rez17_101 (143 tipov, 376.272.675 leg; vir za b<=39 pri a>=43) in polni zagoni stikov: kodo sem prebral, računa nisem ponovil.
6. Ni zahtevano.

## G5
1. POTRJENO. Moja razvrstitev kap v F3^4 od petih točk navzgor da 748, 143, 20, 1, 1 razredov pri 16–20. Lastna izvedba REZ40 da istih 18 kritičnih profilov, 4.826 in 2.461 mrež ter isti največji ceni.
2. POTRJENO. first, gap in can (zgradi40.cpp:87–163) odstranijo le neminimalne slike ali veje brez dovolj točk.
3. Se ne uporablja (112-kap ni).
4. POTRJENO.
5. POTRJENO na obsegu: vseh 88 blokov s sidrom 18–20 (332.245 slik), obe družini c=0,1 (16.004 slik, 8.424 leg) in 88 od 286 blokov s sidrom 17 (4.059 slik). Manjkajočih razredov 0. Neodvisno od REZ40: v 4.837 poskusih sem modelu izbrisal 6, 9 ali 11 točk in naštel vse dopolnitve (1.880.296), manjkajočih 0. Burnside: 1.775 razredov 40-podmnožic 45-kape in 16 v Δ, enako kot MODELI40.
   Preostalih 198 blokov s sidrom 17: samo arhiv in 15 blokov po celem naboru, primerjanih s SHA arhiva.
6. NAPAKA V KONTROLAH: modeli40.py brez argumentov ne ujame niti pokvarjenega generatorja (N1, N2) niti izbrisanega modela z deljenim histogramom (N3). N3 ujamejo poravnave40.py, od40.py in isti_vektor.py; N1 in N2 ujame primerjava SHA v polnem zagonu. SHA v arhivu je nastal z istim generatorjem, zato sam ne bi razkril napake, ki bi bila tam že od začetka.

## G4
1. POTRJENO. Lastni seznami: 5–9 3.492.018.856, 10–14 77.632.382, 15 220.158.210, 16–20 159.943.558 parov (pred prepolovitvijo z menjavo osi; po njej arhiv navaja 92.242.840). Nepolno razpetih je 30 celic, enojcev trije, praznih presekov ni. Menjava osi v shortjobs je pravilna.
2. POTRJENO (presek.cpp: possible, cover, walk). 3. POTRJENO: pri cilju 100 vsaj 17 zunaj M; predpomnjena M zapre primer le po praznem iskanju s tem pogojem. 4. POTRJENO, SHA datotek se ujemajo.
5. POTRJENO na vzorcu 9,8 milijona parov, a=5–20, oddaljenih 0.
6. NAPAKA V KONTROLAH: ozki100.py brez argumentov ne ujame nobene od K1–K4. Polni zagon jih zavrne že po SHA. Ob izklopljenem SHA razred r ne ujame K2, K3, K4; razred 10 jih ujame.
   Polni zagon (13,4e9 vozlišč): NEPREGLEDANO, samo arhiv.

## G2
1–4 POTRJENO. Različni ravnini 42+ sta vzporedni (G1) ali nevzporedni (OD98 §5). Seznam: 9.430.042 parov pri a>=15 in 53.525.936 + 117 pri manjših, enako arhivu. Večja kapa se zmanjša na 98 zunaj obeh slojev (unija <= 90).
5. POTRJENO na vzorcu 9 milijonov parov: oddaljenih 0, zunaj M največ 2 točki. Moja prva rekonstrukcija 681 parom ni našla priče; z močnejšo rekonstrukcijo v novem vzorcu (453 tisoč parov, a=16–18) jo najde vsem.
Polni zagon (1,0e9 vozlišč): NEPREGLEDANO, samo arhiv. 6. Ni zahtevano.

## G3
1–4 POTRJENO. V vsaki smeri (41,41,.) je vsaj ena 41-kapa brez dopolnitve do 45, sicer sta para zrcalna in je kapa bližnja.
5. Drugi del sem z lastno kodo ponovil v celoti: 26 profilov, 503 in 680 oblik, 135.529 in 148.857 parov, 4.869 in 3.964 dopolnitev, odprtih 0. Vse enako arhivu.
   Prvi del (osem izbrisov): lastna masa 3.936 okvirjev, 22 zrcalnih parov v celoti, 33.141 naključnih od 1.905.002 nezrcalnih. Preostanek samo arhiv.
6. Ni zahtevano.

## G1
1. POTRJENO: P–P do šest izbrisov, Δ–P do tri, Δ–Δ. Vsaka 42-kapa je v 45-kapi (29 razredov) ali Δ (1).
2. POTRJENO: razvejitev v izbrisa.cpp:18–72 šteje vsaj en izbris na rob, drugo krajišče dobi zastonj. izjemna.cpp in lega41.cpp prav tako.
3. Zrcalni primer da celo 112-kapo P, t−P, −t+S; vse zasedene vsote imajo vsaj devet predstavitev.
4. POTRJENO.
5. POTRJENO na vzorcu: masa okvirjev 30.023.136 = |GL(5,3)|/15.840, 22 zrcalnih parov, 33.141 nezrcalnih brez preseganja, 746.567 leg Δ–P in Δ–Δ. Vzorec Δ je šibek: redkih leg (12 primerov s 14 prostimi mesti) ne bi zadel. Polni zagoni: samo arhiv.
6. Ni zahtevano.

## Priporočila
1. V SAMPLE v stikpqr.py dodaj obrnjen blok s pričami (npr. 580 8 10) in po en blok z a=17, 18, 19, 20; primerjaj jih s pocasi361.py.
2. modeli40.py brez argumentov naj preveri še SHA seznama in nekaj blokov generatorja.
3. Popravi parents[1] v treh datotekah. Dodaj manjkajoča dokumenta REZULTATI.md.
4. Zaženi in shrani polni rez17_101 v drugi izvedbi; to je najmanj neodvisno preverjen vhod.

## Tabela
| Trditev | Izid | Kako preverjeno | Približen strojni čas |
|---|---|---|---|
| G7 | POTRJENO za argument, kodo in vzorec; polni zagon NEPREGLEDANO | lastne osi, 34 blokov in 37 delov | 25 min |
| G6 | izbira 361 POTRJENO; vhod rez17_101 računsko NEPREGLEDANO | lastna izvedba cen, resnične kape | 7 min |
| G5 | POTRJENO za argument in kodo; 198 blokov sidra 17 le iz arhiva | lasten generator, zaprtost, Burnside | več kot 60 min |
| G4 | POTRJENO za argument, kodo in vzorec; polni zagon NEPREGLEDANO | lastni seznami, vzorec parov | 15 min |
| G2 | POTRJENO za argument, kodo in vzorec; polni zagon NEPREGLEDANO | lastni seznami, vzorec parov | 9 min |
| G3 | POTRJENO; §1 zunaj vzorca le iz arhiva | §2 v celoti z lastno kodo | 1 min (in vzorec pri G1) |
| G1 | POTRJENO za argument, kodo in vzorec; polni zagon NEPREGLEDANO | masa, zrcalni pari, vzorec | 4 min |
