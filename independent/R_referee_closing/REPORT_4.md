# Recenzija VERIGA260 – četrti del

Delo je potekalo samo v oblaku, v delovni mapi pogovora. Splet, spomin, repozitoriji, povezane aplikacije in uporabnikov računalnik niso bili uporabljeni. Model: Opus 5.5, preklopa nisem opazil.
Spodaj so našteti samo teki, ki so se končali in imajo surov izpis v tej mapi.

## 1. dalje.py – zagon na drugem stroju

| Vprašanje | Preverjeno | Izid | Surovi izpis |
|---|---|---|---|
| Ali skripta računa isto kot `dalje.py`? | Branje: kliče `dalje.part` na enakih blokih (ns.reverse, skupna kvadrika prva, bloki po 32 = dalje.py:96–98), enak sklepni del (dalje.py:117–125); `h=5` je enako `triple()`. Manjka le izpis zadnje vrstice »11+11 ali 12+10«, ki ga veriga ne potrebuje. | da | — |
| Ali stanje pokrije vse bloke natanko enkrat? | `preveri_stanje.py`: 1.319 vrstic, 0 pokvarjenih, 1.319 različnih blokov, 0 ponovljenih, 0 manjkajočih, vsak blok ima natanko 648·\|blok\| parov | da | `dalje_pregled/preveri_stanje.txt` |
| Ali se vsote ujemajo? | 27.314.496 parov; pari 18.639.764, malo 6.500.478, robovi 2.174.155, posebni 98, enaki 1; 0 odprtih vej; blok 0 = »Skupna kvadrika« iz referenčnega izpisa | enako referenci | isto |
| Ali stanje res ustreza izračunu? | `vzorec.py`: sam sem ponovno izračunal `part()` na bloku 0 in na 14 naključnih blokih (seme 20261224) | 15/15 enako (blok 0: 446 s) | `dalje_pregled/vzorec.txt` |
| Ali sklepa sledita? | `sklepi.py`: lastni preračun mej; izpeljava `expensive` (trojica izbrisov v ≤5 luknjah, minimum po p je veljaven); veje malo, pari (`direct_pairs`, pairs.py:121: ≤ d+1 lukenj), robovi (`possible`, pairs.py:43, sprostitev), posebni (`special`, dalje.py:21); `strosek.need` (strosek.py:21) konservativen | 11/11 mej enako (15, 20, …, 27 pri 16, …, 62 pri 21); pri e ≥ 17 je poceni lukenj ≤ 22, pri e ≤ 16 skupaj ≤ 27 | `dalje_pregled/sklepi.txt` |
| Fourierjevo štetje m(z) (pakirano, `low`) | `mz_test.py`: neposredno štetje #{(x,y)∈M×A: x+y=v} proti `low(m,e)` za 25 oblik × 6 primerov × e=0..24; tudi m(0)=2k | 3.750/3.750 enako (vzorec) | `dalje_pregled/mz_test.txt` |

**Ocena:** zagon s tem ni več odprt v smislu »ni izveden«. Logiko vseh vej sem izpeljal, sklepne meje preračunal, pokritost preveril.
Odprti ostajata dve stvari:
- 1.304 od 1.319 blokov je izračunal samo drugi stroj; sam sem jih preračunal 15, vse enako;
- pakirano štetje m(z) sem preveril na vzorcu, ne izčrpno.

## 2. Katalogi (vsi z lastno kodo, primerjava množic)

| Katalog | Metoda | Izid | Surovi izpis |
|---|---|---|---|
| 6 izbrisov (`legasest`, 10.968) | Lastna grupa (80.640) je tranzitivna na M (`aut_m.txt`: ena orbita s 112 točkami). Zato vse 6-množice, ki vsebujejo točko 0: C(111,5) = 128.164.707, brez nadaljnje redukcije, v dveh procesih. | 10.968 = 10.968, **množici enaki** | `aut_m.txt`, `katalog6_0.err`, `katalog6_1.err`, `katalog6_primerjava.txt` |
| 36.253 za vrsto B pri 101 (`sredina101`) | Tretji del: lastna grupa, dve orbiti zunanjih točk, vsi izbrisi (2 × 4.769.024) | **množici enaki**, 71 vrst | `orbite_y.txt`, `katalog101.txt` |
| 150 označenih (`rang261`) | Tretji del: vseh 6.210.820 izbrisov 4 točk, brez simetrije; 27.720 s histogramom #32; 726 vektorjev V | **množici enaki** | `izbrisi32.txt`, `marked32.txt` |

## 3. Podkoraki 20–24

Vseh pet datotek sem v tretjem delu prebral do zadnje uteži; tabela uteži je v `POROCILO_DEL3.md` §2. Dodatno sem z `test_sence.py` numerično preveril vse gradnike teh cen na dveh pravih konfiguracijah:
1. X = M brez 12 točk;
2. X = M brez 13 točk + zunanja točka (vrsta B).

Gradniki: `rowinfo` V in H, `mixed`, `F`, `secants`, `ker`, `L−121`, G = 364·cross[odčitek P]−121bc, `near`. Vsota po 364 premicah sem primerjal z neposrednim štetjem: **80/80 enako**.
- Pri konfiguraciji z zunanjo točko je vsota druge cene N natanko 0, kar pomeni, da konstanta +9 natanko pokrije izjemo.
- Moj prvi poskus te konfiguracije je bil napačen (y ni bil dodan), popravljeno.

Ujemanje z besedilom:
- `sredisce_i.py` ↔ SREDISCE_I.md (V = O−p, tabela leg središča, T≠0 iz ND2);
- `prvi_i261.py` ↔ PRVI_I261.md (tabela ND0…DDw, meje 90/34/4/21/18 = `lower` v `validate`);
- `prvi_i.py` ↔ PRVI_I.md §2–3 (5 form, L, ≤3 I na premici);
- `skupaj_kj.py` ↔ SKUPAJ_KJ.md (matrika 15162/5264/2184);
- `obe_sredisci.py` ↔ OBE_SREDISCI.md §2.

## 4. Pregled prejšnjih odprtih točk

| Prejšnja opomba | Kako zaprto | Izid |
|---|---|---|
| dalje.py ni dokončan | razdelek 1 | zaprto razen 1.304 blokov drugega stroja in vzorčnega m(z) |
| PARI: Fourierjeva formula m(z) | `mz_test.py`, 3.750 primerjav | zaprto vzorčno |
| ODBOJ (1) le vzorčno | `odboj1.py`: izčrpno iskanje (1.068.725 vozlišč) po W = Q∖P (≤8 točk) in R = P∖Q z \|R\| = \|W\|; potrebuje le V1 (45 je največ). Vsaka zunanja točka ima 5 sekant. 0 protiprimerov. | **zaprto, izčrpno** |
| ODBOJ (3) meja 33 | `odboj3.py`: vseh 616 stranskih 36-slojev, največ prostih točk 0/5/10 pri 0/1/2 izbrisih (potrebno 9/10/11) | **zaprto, izčrpno** (enako besedilu) |
| katalog 10.968 | razdelek 2 | **zaprto** |
| dve orbiti zunanjih točk (BLIZU) | lastna grupa: 504 + 112 | **zaprto** |
| `lower4` le prebran | izpeljava M = 36k−3k²+18e in porazdelitev (drugi del); `prvi_i` uporablja šibkejši 36[k=9] | zaprto z izpeljavo |
| koda Senc ne do zadnje uteži | tretji del + `test_sence.py` | **zaprto** |
