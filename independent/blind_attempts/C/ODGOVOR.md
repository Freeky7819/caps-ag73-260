Pred začetkom nisem videl ničesar o tem konkretnem problemu, ne naslova ne povzetka; spomin je v tem pogovoru izklopljen. Poznam samo splošno ozadje o kapah v F₃ⁿ (velikosti 9, 20, 45 in 112, Hillova kapa, 236 kot najboljša znana spodnja meja v F₃⁷). Nič od tega ne presega naloge, zato začenjam.

Momentni LP-ji niso prinesli protislovja. Zdaj preizkušam ostrejšo relaksacijo, ki upošteva skupno strukturo plasti A, B′, C′ v smeri H (generiranje stolpcev, cenitev v C).

LP je izvedljiv, vendar uporablja smer z dvema slojema po 45, kar krši (Q3). Relaksacijo zaostrim natančno po (Q3) in (Q4).

**Pred začetkom nisem videl ničesar o tem problemu (niti naslova niti povzetka). Poznam le splošno ozadje o kapah v F₃ⁿ, ki ga naloga že navaja ali ga ne uporablja.**

**Izid za C1: NEODLOČENO.** Ne dokaza ne protiprimera nisem našel. Vse relaksacije, ki sem jih sestavil, so izvedljive, zato z njimi trditve ni mogoče zapreti.

## Kaj je izčrpno preverjeno z računom

**1. Identitete momentov (DOKAZANO, z računom preverjeno).**
- Naj bo X kapa z N točkami v F₃ⁿ in D_k = (3^(n−k)−1)/2. Pri kapi so vsake tri različne točke afino neodvisne, zato vsota po vseh smereh in slojih da:
  - Σn² = D₀N + D₁N(N−1),
  - Σn³ = D₀N + 3D₁N(N−1) + D₂N(N−1)(N−2),
  - Σn⁴ = D₀N + 7D₁N(N−1) + 6D₂N(N−1)(N−2) + D₃N(N−1)(N−2)(N−3) + (D₂−D₃)·P.
- Tu je P število urejenih četveric različnih točk z a+b = c+d. Pri kapi so to natanko koplanarne četverice.
- Formule sem preveril s polnim preštevanjem na naključnih maksimalnih kapah v F₃³ in F₃⁴.
- Natančne vrednosti za T (n=7, N=261): Σd² = 167 562 in Σd³ = −1 912 086. Tu je d odmik velikosti sloja od 87.

**2. Spodnja meja za P (DOKAZANO).**
- Naj bo p_s število parov {a,b} s skupno vsoto a+b = s. Velja P = 24·Σ_s C(p_s, 2).
- Za s ∈ −X je p_s = 0, ker bi sicer dobili tri točke z vsoto 0.
- Iz konveksnosti sledi Q_min: 282 132 za T, 17 038 za 100-kapo in 1 656 za 61-kapo.
- Program je izpisal, da je prepovedanih profilov v (Z3) res 205, kar se ujema z nalogo.

**3. LP samo nad profili T (izvedljiv).**
- Upošteva (Z3), vsaj eno smer s profilom H, momente 1–3 in mejo za 4. moment.
- LP je izvedljiv. Smeri s profilom H je lahko do približno 154.

**4. LP za oddaljeno 100-kapo v F₃⁶ (izvedljiv).**
- Upošteva (Q3), (Q4), momente in Q_min.
- LP je izvedljiv, zato samo iz (Q3) in (Q4) ne sledi, da oddaljene 100-kape ne obstajajo.
- Zanimivost: najmanjša vrednost 4. momenta v LP (1 475 734 251) je le približno 1 700 nad kombinatorično spodnjo mejo (1 475 732 524). Meji sta zelo blizu, a protislovja ni.

**5. Skupni LP v smeri H z generiranjem stolpcev (izvedljiv).**
- En stolpec je trojica urejenih profilov (α, β, γ) plasti A, B′ = B−e in C′ = C−2e v eni od 364 smeri w v F₃⁶.
- Na vsako smer w odpadejo tri smeri v F₃⁷ s profili L_k(μ) = α_k + β_{k−μ} + γ_{k−2μ}.
- Omejitve:
  - (Z3) za vse tri μ;
  - (Z2) prek (Q3) in (Q4): skupno največ en sloj z ≥42 točkami in vsi sloji z 41 točkami v eni smeri;
  - momenti 2–4 za A, B′ in C′ posebej;
  - 4. moment za T;
  - število trojic iz A×B′×C′ z vsoto 0 je 0, kar da Σ_w Σ α_kβ_{k−μ}γ_{k−2μ} = 121·610 000 natančno.
- LP je izvedljiv (faza I = 0 po 6 iteracijah). Rešitev je večinoma enakomerna, približno (33,33,34 | 33,33,34 | 20,20,21), z nekaj desetinami zamaknjenih smeri.

## Kaj ostaja odprto

Vse informacije iz štetja smeri so izčrpane do 4. momenta in ne dajo protislovja. Pogoj, da v A+B′+C′ ni trojice z vsoto 0, se v štetju smeri pozna le kot primanjkljaj 1/364 na smer, kar je preslabo.

Za zaprtje bi bil verjetno potreben eden od teh dveh korakov:
- strukturni rezultat, da oddaljenih 100-kap ni ali da so zelo omejene (to bi C1 takoj dokazalo, ker bi bila (Z1) in (Z2) v protislovju);
- neposredna obravnava množice A+B′ z vsaj 61 manjkajočimi točkami, kar je zunaj dosega profilnih LP-jev.

Tudi celoštevilski LP (MIP) ne bi pomagal: izvedljiv sistem profilov še ne pomeni, da kapa obstaja, neizvedljivost pa je malo verjetna.

**Uporaba privzetih trditev:**
- (Q3) in (Q4) v točkah 4 in 5;
- (Z1), (Z2) in (Z3) v točkah 3 in 5.
- (Q1), (Q2) in (Q5) niso bili uporabljeni.

**Dodatne predpostavke:** nobene. LP-ji so relaksacije, zato njihova izvedljivost ne pove ničesar o obstoju T.

**Natančnost:** vse vrednosti na desni strani so natančna cela števila. Izvedljivost LP-jev je odločena s HiGHS v plavajoči vejici. Ker so vsi LP-ji izvedljivi, je to vprašanje le, ali relaksacija sploh ima rešitev. Dokaz na tem ne sloni.

## Orodja in okolje
- **Uporabljena orodja:** Read (priloga), Write, Bash (Python 3 s SciPy 1.18.1/HiGHS in gcc -O3) ter SendUserFile.
- **Česa nisem uporabil:** spleta, spomina, preteklih pogovorov, repozitorijev, skillov ali podagentov.
- **Menjava modela:** pogovor je med delom preklopil s Claude Opus 5.6 na Claude Opus 5.5, po preverjanju razpoložljivosti SciPy in pred prvim LP-jem.

## Tabela

| Trditev | Izid | Kako preverjeno | Čas |
|---|---|---|---|
| Identitete momentov 1–4 | DOKAZANO | izpeljava + polno preštevanje v F₃³, F₃⁴ | <1 s |
| Q_min (meja za 4. moment) | DOKAZANO | dokaz (konveksnost, p_s=0 na −X) | – |
| LP s profili T + (Z3) + H | izvedljiv | HiGHS | <1 s |
| LP za oddaljeno 100-kapo (Q3, Q4) | izvedljiv | HiGHS | <1 s |
| Skupni LP (α,β,γ) v smeri H | izvedljiv | generiranje stolpcev, C-cenitev približno 3 s na krog | približno 30 s |
| **C1** | **NEODLOČENO** | nobena relaksacija ni neizvedljiva | skupaj približno 1 h |

Datoteki: koda_C1.tar.gz (vsa koda; master3.py s price3.c je končni LP) in surovi_izpisi.txt. Ponovni zagon: `gcc -O3 -march=native -o price3 price3.c && python3 master3.py`, približno 30 s na dveh jedrih.