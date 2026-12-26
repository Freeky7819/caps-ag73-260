# Poročilo: testi za problem dopolnitve kap v F₃⁶

Pred začetkom nisem videl ničesar o tem problemu razen besedila naloge (nobenih programov, testov ali rešitev). Imam le splošno matematično predznanje (npr. da je največja kapa v AG(6,3) velika 112 in je povezana s Hillovo 56-kapo v PG(5,3)). Vse spodaj sem zgradil in preveril sam.

## Število primerov (426)

| razred | d | obstaja | ne |
|---|---|---|---|
| R | null | 55 | 55 |
| R | 83 | 0 | 72 |
| M | null | 73 | 71 |
| M | d ≥ \|A\| ali »ne« že pri null | 17 | 19 |
| težki robni (napake) | null | – | 60 |
| težki robni (napake) | d = \|A\|−1 | – | 4 |

- **R**: 77 primerov z \|X\| = 16 (spremenjene celice afinih slik 112-kape), 27 z \|X\| = 20 in 6 z \|X\| = 19 (znani del iz SAT; vsi »ne«). \|X\| = 17 ali 18: SAT v doseženem času ni našel znanega dela.
- **R, d = 83**: vsi primeri imajo pri d = null odgovor »obstaja«, odgovor je torej odvisen od 112-kap. Pri **30 primerih izhodiščna kapa sama ne zadošča in nobena posamezna kapa iz dokaza ne zadošča**: šibko iskanje s katero koli eno kapo iz L ima rešitev, potrebni sta obe. Pri 42 primerih zadošča ena kapa.
- **»obstaja« pri d = 83 ni nobenega.** Nobena preizkušena dopolnitev ni dosegla max n2 ≤ 27, iskanje kap (maxint) pa je vedno našlo kapo z ≥ 84 skupnimi točkami. Takih primerov torej ne morem ponuditi.

## Kako preverjeno
- **Postopek A**: lastno izčrpno sestopanje (C++, `solver.cpp`). Pogoje izpelje generično iz vseh trojk z vsoto 0.
- **Postopek B**: SAT (CaDiCaL prek python-sat, `engine.py`). Neodvisno kodiranje: klavzula za vsako trojko z vsoto 0, kardinalnosti s totalizatorjem.
- Vsako pričo neodvisno preveri `check_witness`: unija je kapa po definiciji, velikosti in prag.
- `verify_all.py` na koncu vse primere znova reši z A in B. Ujemanje je bilo 426/426.
- **Izpuščeni primeri**: neujemanj med A in B ni bilo (0). Nedokončanih kandidatov je bilo 115 (pri M 58, pri napakah 51 zaradi omejitve vozlišč v A, pri napakah še 6, ker je iskanje kape, ki vsebuje pričo, preseglo 60 s). Vse sem izpustil, še preden so postali testi.

## Pogoj »vsaka 112-kapa« (točka 5)
1. Zgradil sem 56-kapo na eliptični kvadriki x₀x₁+x₂x₃+x₄²+x₅² (vsako od 280 premic kvadrike seka v natanko 2 točkah). Dvignil sem jo v C0 ⊂ F₃⁶. Preverjeno: 112 točk, kapa, simetrična okoli 0, 0 ∉ C0. |Aut_aff(C0)| = 80640, delovanje na C0 je tranzitivno (112/112).
2. Lema A: po dani enoličnosti je vsaka 112-kapa C = g(C0), torej unija 56 parov {c+v, c−v} okoli središča c = g(0) ∉ C. Zato |A∩C| ≤ 56 + n2_A(c), kjer je n2_A(c) število parov {a,b} ⊂ A z a+b+c = 0.
3. **Dokaz »ne« pri pragu d**: seznam L konkretnih 112-kap (vsaka neposredno preverjena kot kapa s 112 točkami; shranjeno v `dokazi_d.json`). Postopka A in B oba dokažeta, da ne obstaja dopolnitev z |A∩C| ≤ d za vse C ∈ L. Ta dokaz je za vsak primer popoln in ne potrebuje niti enoličnosti.
4. **Dokaz »obstaja« pri pragu d** je zapisan le, kjer trdno sledi: d ≥ |A| (trivialno) ali 56 + max n2 ≤ d (lema A). V testih je uporabljen samo prvi.
5. Pomožni iskalnik maxint (»ali obstaja C z |A∩C| ≥ m«) je popoln. Pregleda samo središča z n2 ≥ m−56 (lema A). Prvo sliko fiksira zaradi tranzitivnosti, simetrijo lomi z orbitami točkovnih stabilizatorjev (σ∘φ ohrani vse dosedanje odločitve in isto kapo), reže pa z mejo 56 razredov. Rabim ga le za iskanje kap v L. Kjer bi bil edini dokaz za »obstaja«, nimam drugega neodvisnega postopka, zato takih primerov v testih ni (pojavili se tudi niso).

## Napake (`napake.csv`)
Za vsako od 21 vrst napak so našteti vsi primeri »ne«, ki jih mutant (A in B) spremeni v »obstaja«. Najmanj so 4 primeri na vrsto (prag d+1); trojke celic imajo 9–42, k-napake 39–46. Vrste napak: znotraj celice (vse in vsaka posebej), 6 trojk »dve novi + ena znana«, 4 trojke »dve znani + ena nova«, kᵢ−1 za vsak i, zamenjava k₁/k₂, d+1.

## Uporabljena orodja
Ukazna lupina (Bash), pisanje datotek v delovno mapo (Write), ustavljanje lastnih procesov v ozadju (TaskStop), poizvedba trenutnega časa (current_time). Prek `pip` sem iz uradnega registra PyPI namestil paket python-sat; to je bil edini omrežni dostop, brez brskanja ali iskanja informacij. Nobenega spleta, spomina, preteklih pogovorov, repozitorijev, uporabnikovega računalnika ali podagentov.
**Preklop modela**: med delom je okolje sporočilo, da teče Claude Opus 5.5 namesto Opus 5.6.

## Čas
Začetek 03:30, konec ~05:35 (Europe/Ljubljana), skupaj ~2 h. Končna generacija: R null 8 s, R d=83 342 s, M 281 s, napake 888 s. Končno preverjanje 962 s.
