Najprej preverim stanje okolja po premoru. Delam samo v oblačni delovni mapi, računalnika, ki je zdaj povezan s pogovorom, ne uporabljam (pravila to prepovedujejo).

Lupinski ovoj je pokvarjen zaradi narekovajev. Napišem ga v Pythonu.

Zadnja primerjava je bila brez izpisa množic (PRINT), zato jo ponovim. Nato preverim še ničelne primere a = 9…13.

Pospešitev je okoli 13-kratna (a = 12: 64 s namesto 14,5 min), rezultati se ujemajo. Zdaj ponovim a = 13, L = 27.

Medtem se lotim A1. Spletno iskanje uporabim samo za obe dovoljeni razvrstitvi kap v F₃⁵.

Povzetek ne vsebuje izreka, zato odprem polno besedilo.

Mesto je potrjeno: oddelek 3, druga opomba za opombo o Δ686, slika 10. Preverim napredek teka a = 14.

Lastnost drži. Čakam na tek a = 14.

Končanih je 7 od 21 orbit, vse z 0 množicami; vsaka je trajala 1–5 min. Čakam naprej.

a = 14, L = 28: vseh 21 orbit je končalo z 0 množicami, torej T(14) ≥ 29. Zberem kodo in surove izpise tega dela.

Pred začetkom nisem videl ničesar o tem problemu: ne naslova ne povzetka, spomin je izklopljen. Vem samo, kar piše v nalogi, in splošno ozadje o kapah, kot sem napisal v prvem poročilu.

**Popravek prejšnjega poročila.** Prvi odstavek z oznako »Dodatek« je bil napačen in ga umikam. Iskanje a = 14, L = 28 takrat ni bilo končano: končal je samo prvi par, z 0 množicami v 54 s. Veljata le opomba in končna tabela. V tem poročilu navajam samo, kar je res teklo in ima surov izpis.

**Okoliščine seje.** Uporabil sem lupino Bash (Python 3 z numpy, g++ C++17) v oblačni delovni mapi in WebFetch, trikrat na arXiv:2206.09719 (stran s povzetkom in PDF). Datoteke sem poslal z SendUserFile. S pogovorom je bil med delom povezan tvoj računalnik, vendar ga nisem uporabil, ker pravila to prepovedujejo. Spomina, preteklih pogovorov, repozitorijev, povezanih aplikacij in podagentov nisem uporabil. Ta seja je tekla na modelu Opus 5.5 (preklop ob začetku tega sporočila); v prvi seji je model preklopil z Opus 5.6 na Opus 5.5.

---

## A2 — DOKAZANO (a), (b) in (c)

**Kaj je dokazano z argumentom.** Pišem Y = A ∪ (M \ R), kjer je A = Y \ M, a = |A| in |R| ≤ 28. τ(A) je najmanjši možni |R|, T(a) pa najmanjši τ(A) pri |A| = a.
- T je naraščajoča, ker podmnožica dopustne množice A ostane dopustna, τ pa se pri tem ne poveča.
- Ker smem po dovoljeni enoličnosti 112-kape vzeti svoj M, se deli prevedejo takole:
  - (a): |Y| = 98 pomeni |R| = 14 + a ≤ 28. Zato potrebujem **T(a) ≥ 15 + a za 3 ≤ a ≤ 14**.
  - (b): |Y| ≥ 99 pomeni |R| ≤ min(a + 13, 28). Zato potrebujem **T(a) ≥ a + 14 za 2 ≤ a ≤ 14** in **T(a) ≥ 29 za a ≥ 15**. Drugo sledi iz T(14) ≥ 29.
  - (c): |Y| ≥ 104 pomeni |R| ≤ min(a + 8, 28). Zato potrebujem **T(a) ≥ a + 9 za 1 ≤ a ≤ 19** in **T(a) ≥ 29 za a ≥ 20**. Drugo spet sledi iz T(14) ≥ 29.

  Ta ponovni pregled popravi tudi prejšnje poročilo: (c) je bil že tedaj pokrit do a = 19, ne le do a = 18.

**Izčrpno izračunane vrednosti:**

| a | T(a) | potrebno za (a) | potrebno za (b) | potrebno za (c) |
|---|---|---|---|---|
| 1 | 10 | – | – | 10 |
| 2 | 16 | – | 16 | 11 |
| 3 | 18 | 18 | 17 | 12 |
| 4 | 19 | 19 | 18 | 13 |
| 5 | 23 | 20 | 19 | 14 |
| 6–8 | 24 | 21–23 | 20–22 | 15–17 |
| 9 | ≥ 24 | 24 | 23 | 18 |
| 10 | ≥ 25 | 25 | 24 | 19 |
| 11 | ≥ 26 | 26 | 25 | 20 |
| 12 | ≥ 27 | 27 | 26 | 21 |
| 13 | ≥ 28 | 28 | 27 | 22 |
| 14 | **≥ 29** | **29** | 28 | 23 |

Vsi pogoji so izpolnjeni; pri a = 3, 4 in 9–14 velja enakost.

**Nov program (`a2can.cpp`).** Grupa linearnih avtomorfizmov M ima red 80640. Na neurejenih parih zunanjih točk ima 21 orbit; njihove velikosti se seštejejo v 189420. Vsako množico A program obdela samo pri predstavniku orbite z najmanjšim rangom med pari v A. Pravilnost: ta par se z nekim g ∈ G preslika v predstavnika, τ in rangi pa so G-invariantni. Vsaka orbita zapiše svojo izhodno datoteko.

**Preverjanje novega programa na znanih primerih:**
- Pri a = 3 (L = 20), 5 (23), 6 (24), 7 (24) in 8 (24) najde natanko iste G-orbite množic s τ ≤ L kot stari program: 44, 9, 4, 1 in 1 orbit.
- Ponovno je dal 0 množic pri a = 9…13 (L = 14 + a), enako kot v prvi seji. a = 13 je trajal 230 s, prej 48 min.

**Odprti primer:** a = 14, L = 28 je na vseh 21 orbitah dal 0 množic. Stenski čas je bil približno 18 min, CPU čas približno 35 min (orbita z največ dela je trajala 467 s). Torej T(14) ≥ 29, s tem pa so zaprti vsi trije deli.

**Dodatna predpostavka:** samo dovoljena enoličnost 112-kape. Rezultat za a = 14 je dal en sam program, ki pa je bil zgoraj preverjen proti dvema starima.

---

## A1 — NEODLOČENO; odprte so le kape velikosti 38, 39 in 40 določene oblike

**Prevedba (dokaz).** D je kapa (dokaz iz prvega poročila), S1 pa leži v množici prostih točk F(D): to so točke izven D, ki niso na nobeni sekanti D. Zato je |K| = 2|D| + |S1| ≤ 2|D| + f(D), kjer je f(D) = |F(D)|. A1 torej sledi iz trditve: **za vsako kapo D ⊂ F₃⁵ z |D| ≥ 38 velja 2|D| + f(D) ≤ 96.**

Velja tudi obratno v tej smeri: K = D×{1,2} ∪ S×{0} je kapa natanko tedaj, ko je S kapa v F(D). Protiprimer bi zato nastal že iz D in kape S ⊂ F(D) z 2|D| + |S| ≥ 97.

**Uporabljena razvrstitev.** Thackeray, arXiv:2206.09719 (odprl sem povzetek in PDF):
- **izrek 4.3**: 45-kapa je enolična;
- **izrek 6.3**: kapa z vsaj 43 točkami je 45-kapa brez največ dveh točk; kapa z 42 točkami je 45-kapa brez treh točk ali Δ686; kapa z 41 točkami je ena od 13 možnosti (45-kapa brez štirih točk, Δ686 brez ene točke, ostale so polne kape);
- **oddelek 3**, druga opomba za opombo o Δ686 (slika 10): vsaka točka izven Δ686 je razpolovišče vsaj treh daljic s krajišči v kapi.

Vira Edel–Ferret–Landjev–Storme nisem odprl. Dodatna predpostavka: besedilo sem bral prek WebFetch, ki vrne povzetek in kratke dobesedne citate, ne celotnega PDF-ja.

**Zaprti primeri:**
- **D ⊂ 45-kapa, |D| = 45 − k.** Izračunal sem, da vsaka od 198 točk izven 45-kape leži na 5 paroma disjunktnih sekantah. Odstranjene točke so proste, zunanja točka pa se sprosti šele, ko je odstranjenih vsaj 5 točk. Zato:
  - za k ≤ 4 je f = k in 2d + f = 90 − k;
  - za k = 5, 6, 7 izčrpni pregled da največ 1, 2, 2 sproščeni zunanji točki, torej 2d + f ≤ 86.
- **|D| = 42, D = Δ686.** Po opombi je Δ686 polna, torej 2d + f = 84.
- **|D| = 41, D = Δ686 − p.** Vsaka zunanja točka ima vsaj 3 disjunktne daljice, odstranitev ene točke uniči največ eno, zato je F = {p} in 2d + f = 83. Ostale možnosti pri 41 so polne kape, kjer je 2d + f = 82.
- **|D| = 40 in D ⊂ Δ686**, ali pa D ∪ {z} = Δ686 − q za neko prosto točko z: f ≤ 2, torej 2d + f ≤ 82.
- **Velikosti 41–45 so s tem zaprte v celoti.**

**Kaj ostaja odprto.** Manjka trditev 2|D| + f(D) ≤ 96 v teh primerih:
- **|D| = 40**, D ni v nobeni 45-kapi in ne v Δ686, kar pomeni, da vsaka prosta točka razširi D v polno 41-kapo. Potreben je f(D) ≤ 16. Pokazal sem, da je F(D) tedaj kapa in da tretja točka premice skozi poljubni dve točki F(D) leži v D. To mi ne zadošča.
- **|D| = 39 in |D| = 38**, D ni v nobeni 45-kapi. Potreben je f(D) ≤ 18 oziroma f(D) ≤ 20. To vključuje tudi podmnožice Δ686, ker brez koordinat Δ686 in polnih 41-kap iz dodatnih datotek tega nisem mogel izračunati.

---

## A3 — NEODLOČENO (v tej seji nisem nadaljeval)

Stanje je enako kot po prvi seji. Identiteti za vsoti po smereh sta dokazani. MILP najde celoštevilsko porazdelitev profilov brez profila s seznama; to ni protiprimer, pokaže pa, da identiteti sami trditve ne dokažeta.

---

| Trditev | Izid | Kako preverjeno | Čas |
|---|---|---|---|
| A1 | NEODLOČENO: zaprto za \|D\| ≥ 41 in za D v 45-kapi; odprto za \|D\| = 38, 39, 40 (zgoraj) | prevedba z dokazom + razvrstitev (izrek 4.3, izrek 6.3, opomba o Δ686) + izčrpni pregled na 45-kapi | nekaj minut računa |
| A2 (a) | DOKAZANO | prevedba z dokazom; izčrpno do a = 14 z redukcijo po simetriji; nov program preverjen proti starima | seja 2: ~40 min (a = 14: ~18 min stensko) |
| A2 (b) | DOKAZANO | isto; potrebno T(a) ≥ a + 14 za a ≤ 14 in T(14) ≥ 29 | isto |
| A2 (c) | DOKAZANO | isto; potrebno T(a) ≥ a + 9 za a ≤ 19 in T(14) ≥ 29 | isto |
| A3 | NEODLOČENO | identiteti dokazani; MILP pokaže, da sami ne zadoščata (seja 1) | < 1 min |

Vsa koda in surovi izpisi so v `koda_in_izpisi_2.tar.gz` in `SUROVI_IZPISI_2.txt`, skupaj z ločenimi izpisi za vseh 21 orbit pri a = 14.