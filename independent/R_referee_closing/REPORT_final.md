# Recenzija VERIGA260 – peti del (6b' in 6c)

Delo je potekalo samo v oblaku, v delovni mapi pogovora. Model: Opus 5.5, preklopa nisem opazil. Spodaj so samo končani teki s surovim izpisom.

## 6b' – lasten polni zagon dalje.py

- Skripta: `dalje_pregled/moj_zagon.py`. Kliče `dalje.part` na enakih blokih kot dalje.py:96–98. Vsak končan blok se sproti shrani v `moje_stanje.jsonl`, ki ga nadaljevanje bere samo iz lastne datoteke.
- Zagon: 05:16:03–06:46:07 (dva delavca), brez prekinitve, nadaljevanje ni bilo potrebno. Najdaljši bloki: 44 (700 s), 134 (390 s), 0 (299 s). Dnevnik je `moj_zagon.log`.
- Primerjava (`primerjaj.py` → `primerjava_polna.txt`):
  - 1.319 blokov, vsak natanko enkrat, z velikostjo 648·|blok|;
  - vsota 27.314.496 = 42.152·648; pari 18.639.764, malo 6.500.478, robovi 2.174.155, posebni 98, enaki 1;
  - 0 odprtih vej;
  - **enako referenčnemu izpisu paketa**;
  - **0 blokov z razliko proti drugemu stroju**;
  - 0 razlik proti mojemu prejšnjemu vzorcu (15 blokov).
- Sklepne meje 15, 20, 21, 24, 26, 27, 40, 45, 50, 56, 62 sem preračunal že v četrtem delu (`sklepi.txt`).

## 6c – dokaz, da pairs.py računa natanko m(v)

Oznake: M je 112-kapa (`geometry.M`, 56 projektivnih predstavnikov), s_i ∈ SING (112 izotropnih projektivnih točk).

**Kaj koda računa.**
- `image(t)` je linearna preslikava x ↦ x·T (geometry.py:32), `inverse(t)` da T⁻¹ (geometry.py:46), `transpose(t)` da Tᵀ (geometry.py:40). Zato a_i = s_i·T⁻¹ in b_i = s_i·Tᵀ (pairs.py:22–28).
- Primer c je kopija Y_c = g(M) z ortogonalnim g (geometry.py:122–134). Druga kapa je A = {±a_i : i ∈ c} = Y_c·T⁻¹, štetje pa je m(v) = #{(x,y) ∈ M×A : x+y = v} (`edge_masks`, pairs.py:43).
- Iz dalje.py:44–49 je vrednost polja v:
  m_v = 16 + 4[v∈M] + 4[v∈A] + 3·n_p(v) − k,
  kjer je k = #{i∈c : b_i ∈ M} in n_p(v) = #{i∈c : b_i ∈ M, ⟨b_i, v⟩ = 0}.

**Izpeljava.**
1. Za simetrično 112-kapo S in u ≠ 0 je f_S(u) = Σ_{x∈S} ω^{u·x} = c₀ − c₁. Iz izčrpne preverbe (L1, L2) sledi, da je f = −23, če je u ∈ S (posebna smer), in 4 sicer. Torej f_S = 4 − 27·[u∈S]; to velja za M in za vseh 648 kopij Y_c.
2. Kapa A = Y_c·T⁻¹ ima f_A(u) = f_Y(u·T⁻ᵀ). Posebne normale A so zato {±b_i : i ∈ c}. Simetrično ima B = Y_c·Tᵀ posebne normale ±A.
3. Konvolucija: m(v) = 729⁻¹ Σ_u f_M(u) f_A(u) ω^{−u·v}, kjer je f_M f_A = 16 − 108·(s_M + s_A) + 729·s_M·s_A. Za v ≠ 0 velja:
   - Σ_{u≠0} ω^{−uv} = −1;
   - Σ s_M ω^{−uv} = f_M(v) = 4 − 27[v∈M];
   - Σ s_A ω^{−uv} = f_B(v) = 4 − 27[v∈A];
   - Σ s_M s_A ω^{−uv} = Σ po ±(M∩B) = 2n_p − (k − n_p) = 3n_p − k.

   Skupaj: m(v) = (12544 − 16 − 864 + 2916[v∈M] + 2916[v∈A])/729 + 3n_p − k = 16 + 4[v∈M] + 4[v∈A] + 3n_p − k, kar je natanko formula v kodi. Pri v = 0 isti račun da m(0) = 2k, kot ga koda uporabi.

**Izčrpne preverbe** (`mz_dokaz.py` → `mz_dokaz.txt`, 45 s):
- (L1) f_M v vseh 728 smereh: 0 neujemanj.
- (L2) vseh 648 kopij Y_c (vsaka ima 112 točk): 0 neujemanj.
- (L3) največ 20 projektivnih točk M na hiperravnini skozi 0.
- (L4) za vseh 42.152 oblik so a_i in b_i različni in ⟨a_i,b_j⟩ = 0 ⇔ ⟨s_i,s_j⟩ = 0 (polno na vsaki 50. obliki, na drugih v 6 vrsticah proti vsem). To je skladnost z linearnostjo, ki sicer sledi že iz konstrukcije.

**Pakiranje (ni prelivanja).**
- Spodnji del h ima v polju v vrednost 4·[v∈A] + 3·n_p ≤ 4 + 3·20 = 64 < 128 (L3; a_i so različni). Zato ni prenosov, h ≫ WIDTH = k natančno in h & maska = spodnji del.
- m_v je število reprezentacij, torej ≥ 0, in velja m_v ≤ 24 + 3·min(k,20) − k ≤ 64. Zato ima m = BASE + spodnji del − k·U natanko ta polja.
- V `low(m,e)` (pairs.py:32) je polje (e+64) − m_v ∈ [e, e+64] ⊂ [0,127] za e ≤ 63; koda uporablja e ≤ 19. Bit 6 (FLAG) je postavljen natanko tedaj, ko m_v ≤ e.
- Mesta se torej ne morejo prelivati, `low` pa za vse oblike in vse primere vrne natanko {v : m(v) ≤ e}.

**Dodatno (iz četrtega dela):** neposredno štetje se ujema s pakiranim v 3.750 od 3.750 primerjav (`mz_test.txt`).

## Končna tabela točk 1–8

| Točka | Izid | Kako preverjeno | Datoteka in vrstica |
|---|---|---|---|
| 1 Momenta, C, prvi profil | POTRJENO | lastna koda na kapi v F₃⁷; lasten izračun C; ročni pregled MOD9 | `preveri_identitete.py`, `c_seznam.py`; MOD9_261.md §1–3 |
| 2 Vrstni red 6–26 | POTRJENO | lastna tabela iz kode, disjunktnost, pogojne prepovedi | `tabela_korakov.py`; vrh6_261.py, obe261.py |
| 3 205 prepovedi, ostanejo H, I, J, K | POTRJENO | lastno štetje | `c_seznam.py`; obrobje2_261.py `whole()` |
| 4 Podkoraki 20–24 | POTRJENO | koda do zadnje uteži; gradniki 80/80; T≠0 iz ND2 | `test_sence.py`; skupaj_kj.py:108,127; prvi_i261.py:233; sredisce_i.py; prvi_i.py; obe_sredisci.py |
| 5 §5 in 27–29 | POTRJENO | identitete; 4/7 vrstic z lastnim naštevanjem; invarianca | `preveri_identitete.py`, `mreze_H.py`, `invarianca.py`; razprsenost261.py:138 |
| 6a Lokalne leme in katalogi | POTRJENO | izpeljave; ODBOJ (1), (3) izčrpno; trije katalogi neodvisno | `odboj1.py`, `odboj3.py`, `katalog6.c`, `katalog101.c`, `marked32.c`, `hill_*.py`, `test_sidro.py`, `test_params.py` |
| 6b dalje.py: logika in meje | POTRJENO | izpeljava vej; 11/11 mej | `sklepi.py`; dalje.py:35–127, pairs.py:43,121, strosek.py:21 |
| 6b' dalje.py: vseh 1.319 blokov | POTRJENO | lasten polni zagon; 0 razlik proti drugemu stroju in referenci | `moj_zagon.py`, `moje_stanje.jsonl`, `primerjava_polna.txt` |
| 6c Štetje m(z) in pakiranje | POTRJENO | dokaz (Fourier) + izčrpne L1–L4 + meja polj ≤ 64 | `mz_dokaz.py`, `mz_dokaz.txt`; pairs.py:22,32; dalje.py:44–49; geometry.py:32–46,122 |
| 7 Programi in potrdila | POTRJENO | polna ponovitev 848 vrstic identična; 5 pokvarjenih potrdil zavrnjenih | `veriga_moj.txt`, `pokvari.txt`; trije263.py:96 |
| 8 Predpostavke zunaj V1–V9 | brez vrzeli | vse lokalne leme izpeljane ali izčrpno preračunane; ODBOJ (1) potrebuje le V1 | — |

**Skupna sodba o trditvi R:** napake nisem našel. Ob vhodih V1–V9 so vsi pregledani deli argumenta (podkoraki 2, 3 in 5–29 ter §5) potrjeni z lastnim preračunom, izpeljavo ali izčrpno preverbo.
To je sodba recenzije v okviru teh preverb:
- Preverjam, da programi računajo, kar trdijo dokumenti, in da so cene veljavne.
- Pravilnost interpreterja Python in prevajalnika C privzemam.
- Pri vrsticah certifikatov se zanašam na celoštevilske overitelje, ki sem jih ponovno pognal.
