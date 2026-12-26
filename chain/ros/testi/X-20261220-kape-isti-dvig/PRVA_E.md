# Isti odgovor vseh pogledov izloči prvo E, F ali G pri 263 točkah

20. 12. 2026 · Sence v sodelovanju z Astro · [#280](https://github.com/Freeky7819/vmes-lab/pull/280) in [#268](https://github.com/Freeky7819/vmes-lab/pull/268)

**Jedro.** Pri resnični kapi morajo vse smeri na vprašanje »Koliko smeri ima profil E?« odgovoriti enako. Za ta dokaz zadošča en bit informacije. Ali je teh smeri največ 69 ali vsaj 70? Vsaka od obeh vej ima svojo skupno celoštevilsko ceno za vse poglede E, F in G.

## 1. Natančna trditev in odvisnosti

V F₃⁷ predpostavimo kapo K z 263 točkami. Naj noben kritični profil iz [PRAG §1](PRAG.md) nima prvega člena nad 101. Naj obstaja vsaj ena smer kateregakoli izmed naslednjih treh tipov

    E = (101,101,61),   F = (101,100,62),   G = (101,99,63).

Ob naslednjih vhodih je to nemogoče.

1. Kot v [PRAG](PRAG.md) vzamemo meji 45 in 112, Hillovo geometrijo, PRESEK, P103, za ta korak še P102. Slednji pomeni, da ima vsaka 102-kapa vsaj 84 skupnih točk z neko 112-kapo. Po PRESEK in lemi o popolnosti iz PRAG §3 je zato vsak prečni profil pri velikosti 102 ali več podprofil Hillovega. Za predhodne izračune glej [SESTAVA](https://github.com/Freeky7819/vmes-lab/blob/b6731a191c4d78379d2bd08e0911ed75e3f6794c/ros/testi/X-20261220-kape-zunaj/SESTAVA.md).
2. V vseh E,F,G sta velika sloja oddaljena, torej imata z vsako 112-kapo v svoji hiperravnini presek največ 83. Za E uporabimo [BLIZUEF263](https://github.com/Freeky7819/vmes-lab/blob/4f5e8233d141c29e16ad49395ca3e236b900eec6/ros/testi/X-20261219-kape-kompas/astra/BLIZUEF263.md). Za F,G uporabimo [OBE263](https://github.com/Freeky7819/vmes-lab/blob/b8fb3e444c0e787818d474fc4d8ce6df1d42b3e2/ros/testi/X-20261219-kape-kompas/astra/OBE263.md) skupaj z [IZJEMA263](https://github.com/Freeky7819/vmes-lab/blob/0e800993e07eb28abdcb8edbcde1003eaf559554/ros/testi/X-20261219-kape-kompas/astra/IZJEMA263.md). Bistveno je, da sta F in G obravnavani ob dovoljeni E. Dokaz za **prvo** F ali G za to ne bi zadoščal.
3. Med nekritičnimi profili (a,b,c) zahtevamo odsotnost 37 možnosti, za katere velja a≥104 in b≥95 ali a≥107 in b≥92. Seznam je v izpisu. Vhod je [NEKRIT263](https://github.com/Freeky7819/vmes-lab/blob/0e800993e07eb28abdcb8edbcde1003eaf559554/ros/testi/X-20261219-kape-kompas/astra/NEKRIT263.md). Pri 102 in 103 pustimo vse nekritične možnosti.

## 2. Šop gledamo iz vsake njegove označene smeri

Označimo vse smeri E, F, G v K. Preštejemo le šope s kakšno oznako. Izberemo največji označeni profil v šopu in iz njega zgradimo mrežo kot v [PRVA_F](PRVA_F.md). Pri začetni E lahko zamenjamo prva dva sloja in zato zahtevamo, da padajoča ureditev druge vrstice ni večja od prve. Prečne smeri z večjim kritičnim profilom od začetnega odpadejo. Če začnemo pri F, to velja tudi za E, ker bi šop z E že imeli med začetnimi E. Podobno pri začetni G. Smeri H in I so povsod dovoljene. Ponavljanje predstavnikov med naštevanjem ne škoduje, saj mora biti neenačba veljavna na vsakem izmed njih.

Vsako označeno smer i v tem istem šopu preberemo enkrat kot začetno. Novi vrstici X in Y morata pri 101 zadoščati omejitvama s≤41 ter ob r≥43 še s≤39 za padajočo ureditev (r,s,u). Pri 99 in 100 zahtevamo s≤41. To preverimo za vse poglede v mreži, ne le za tistega, iz katerega smo jo zgradili. Vhod so STO_ENA, OZKI101 in OD98 iz PRAG.

Lokalno ceno iz §3 pomnožimo z utežmi za tip tega pogleda. Pri pogledu E njena dva velika sloja nista ločena po velikosti, zato lokalno ceno izračunamo in seštejemo pri obeh poimenovanjih X,Y. Globalna člena iz §§4–5 prištejemo le enkrat na pogled tudi pri E. Po tem seštejemo vse poglede šopa. Tak postopek je potreben, ker globalne neenačbe veljajo po seštevanju in posamezen pogled lahko prispeva pozitivno vrednost.

## 3. Lokalne cene po indeksih programa

Začetnih sedem enačb ima v vseh pogledih povprečje nič po 364 šopih skozi dano smer. To so momenti in mešana enačba iz PRAG §2. Vse nadaljnje lokalne cene imajo nenegativno povprečje, zato zanje zahtevamo nenegativne uteži.

Pri **E in F** uporabimo prvih 59 koordinat iz PRVA_F. Težišče vrstice z velikostjo n, ki ni deljiva s tri, ima odčitek n(x₁−x₂) modulo tri. Koordinate 59–84 so 26 kombinacij kvadratnih form iz istega dokumenta. Koordinati 85 in 86 sta 1−364[max≥k] za X in Y. Pri velikosti 101 je k=41, pri 100 pa k=42.

Pri **G** vzamemo težišče p v X in vektorja u,v vsot točk Y,Z. Ta dva vektorja sta vzporedna vrsticam, saj sta 99 in 63 deljiva s tri. Sledijo

* 7–51, za p+ju+kv pri vseh j,k v F₃ po pet cen A,T,J,⌊101/2⌋(243−A)−T,63(243−A)−J iz [PRVA_F](PRVA_F.md).
* 52–79, za u,v,u+v,u−v po sedem cen. Za odčitek d naj bo L=364[d=0]. Uporabimo L−121 in nato za vsako vrstico po dve vlakenski ceni iz PRAG §4.
* 80–81, 486−364 Q za formo X in njen negativ, s predstavniki 0,1,2.
* 82–85, za vsako od vrstic Y,Z po dve ceni. Z L za vsoto točk te vrstice vzamemo 4L+2−3Lq, kjer je q ostanek prvega števca te vrstice ali njegovega negativa modulo tri. Na jedru odčitka so vsi trije števci kongruentni. Njihov skupni ostanek je negativ vsote kvadratov projekcij, ki je kvadratna forma. Izbira izhodišča v vrstici zato ne vpliva. Jedro ima razsežnost pet ali šest. V prvem primeru je v njem 121 projektivnih smeri in vsota ostankov največ 162, v drugem 364 in največ 486. Oboje preverimo po diagonalnih formah. Za m smeri v jedru dobimo povprečje 4m+2−3Σq≥0.
* 86 je ničla. 87–88 sta pogoja za oddaljenost X in Y s pragoma 41 in 42.

Pri vseh pogledih se lahko priročne oznake nivojev med šopi spreminjajo. Opazovane točke in vektorji so definirani v prvotnem afinem prostoru in ostanejo isti. To je razlog, da lahko seštevamo njihove incidence.

## 4. En števec za celotno kapo

Naj bo m število smeri E v K. V šopu S naj bo e število pogledov E v njem. Za vsak pogled i v S dodamo

    N(i,S) = 364e − 363[i ima tip E].

Če gre smer i skozi vseh svojih 364 šopov, vidi samo sebe vsakič in vsako drugo smer natanko enkrat. Povprečje N je natanko m, ne glede na tip i. Če je m≤69, ima torej 69−N nenegativno povprečje. Če je m≥70, ga ima N−70. V vsaki veji je utež lahko odvisna od tipa i. S tem izključimo mešanice, pri katerih bi E in F zahtevali odgovora na nasprotnih straneh praga. Izbira 69 je rezultat iskanja za ta dokaz. Optimalnosti tega praga ne trdimo.

## 5. Skupna varianca več slojev

Za označeno smer i in njen izbrani sloj R definirajmo na točkah K funkcijo fᵢᵣ=1ᵣ−|R|/263. Uporabimo pet oznak v vrstnem redu

    E mali, F srednji, F mali, G srednji, G mali.

Vektor q petih celih koeficientov določa funkcijo gᵢ kot vsoto qᵣ fᵢᵣ za oznake tega tipa. Koeficienti q so lahko tudi negativni. Za vsak pogled i šopa S vzamemo

    263 ⟨gᵢ,gᵢ⟩ + 364·263 Σⱼ ⟨gᵢ,gⱼ⟩,

kjer j teče po drugih označenih smereh istega šopa. Skalarni produkt dveh osnovnih funkcij, pomnožen z 263, je 263|R∩T|−|R||T|. Pri isti smeri sta različna sloja disjunktna. Pri različnih smereh dobimo presek iz ustrezne celice iste mreže. Ker vsak urejen par različnih smeri nastopi v enem šopu, je celotna vsota enaka

    364·263 ‖Σᵢ gᵢ‖² ≥ 0.

Uporabimo nenegativno celoštevilsko kombinacijo takih kvadratov. V programu je M vsota matrik wqqᵀ. Izračun presekov v pogledu i uporabi isti vrstni red nivojev, ki je uredil vrstice v pogledu j. Enaki veliki vrstici pri E nimata lastnih oznak v M.

## 6. Preverba in sklep

Iz te mape s Pythonom 3.10+ in standardno knjižnico po overitvi zgornjih vhodov

```sh
python -B -X utf8 prva_e.py
```

[Program z utežmi](prva_e.py) · [izpis](rezultati/e.txt). Iskanje je uporabilo SciPy/HiGHS. Program za overitev na novo tvori vse mreže in preveri obe veji z običajnimi celimi števili brez zaokroževanja.

| Začetna smer | Mreže | En pogled | Dva | Trije | Največ pri m≤69 | Največ pri m≥70 |
|---|---:|---:|---:|---:|---:|---:|
| E | 1.369.546 | 1.331.310 | 37.889 | 347 | −70.621.574 | −26.211.658 |
| F | 2.886.643 | 2.816.719 | 69.679 | 245 | −34.295.894 | −33.431.668 |
| G | 2.930.597 | 2.893.140 | 37.401 | 56 | −75.950.499 | −37.412.779 |

Preverjenih je 7.186.786 mrež v vsaki veji. Po predpostavki je vsaj en šop označen. Seštevanje cen po dejanskih označenih šopih bi dalo strogo negativno vsoto. Odseki 3–5 dajejo nenegativno vsoto, kar je protislovje. Dokaz tako izloči prvo E, F ali G ob vhodih §1. Tudi pri m=0 je 69−N≥0 in pri nespremenjenih vhodih pokrije vse šope s F ali G. Ta poenostavitev je Astrina. Ločeni izključitvi prve F in prve G sta zato v skrajšani sestavi odveč. Modul f_blizu.py se uvozi samo za pogoj rule101. Za sklep o meji za a(7) je treba pokriti tudi vse druge kritične možnosti.

## 7. Kontrola, zakaj dodati skupni števec

Pri istih 37 izključenih nekritičnih profilih lahko brez §4 sestavimo natančno mešanico 37 mrež s pozitivnimi celoštevilskimi utežmi. Število mrež in število izključenih profilov sta po naključju enaki. [Program in priča](mesanica.py) preverita vse vrstice, prečne smeri in lokalne pogoje iz §§1–3. Za vse označene smeri istega tipa posebej veljajo osnovne enačbe in nenegativne vsote vseh lokalnih cen. Mešanica izpolni celo **vse** kvadratne neenačbe iz §5. Vrstici in stolpca za G sta ničelna. Za preostali simetrični blok 3 × 3 program s celimi števili preveri strogo pozitivne vodilne glavne minorje.

Ko po tipu začetne smeri izračunamo tehtani povprečji števcev iz §4, pa dobimo naslednji nezdružljivi zahtevi. Vsak pogled v šopu se upošteva z enako množino kot šop.

| Pogledi | Zahtevano število E | Zahtevano število F |
|---|---:|---:|
| iz E | 97,724 | 24,529 |
| iz F | 48,182 | 56,137 |

V tabeli so za prikaz zaokrožena racionalna števila. Izračun primerja točna razmerja s križnim množenjem. Že priča sama odpade v obeh vejah. Šele §6 izključi vsako mešanico v posamezni veji.

```sh
python -B -X utf8 mesanica.py
```

[Izpis](rezultati/mesanica.txt). Priča je za izrecno opisano sprostitev. Med drugim uporablja (103,96,64), ki ga dodatni izračun vseh 132 izključitev iz NEKRIT263 odstrani. Priča ne pomeni, da so mreže geometrijsko izvedljive, niti da bi bil isti razcep nujen v vsakem močnejšem modelu.

## 8. Če se odpovemo dodatnemu pogoju za 99 v G

V [prosta_g.py](prosta_g.py) zadošča pri G, da je oddaljen le X. Za Y ne privzamemo oddaljenosti ali bližine. Negativnost je s spremenjenimi utežmi še vedno stroga. Pri E ostane BLIZUEF263 za E. Pri F ostaneta OBE263 in IZJEMA263 za F. Pri G iz OBE263 potrebujemo le trditev o X. Drugi vhodi iz §1 ostanejo.

```sh
python -B -X utf8 prosta_g.py
```

[Izpis](rezultati/prosta_g.txt). Program obdrži 1.369.876 mrež z začetno E, 2.887.234 z začetno F in 2.935.560 z začetno G. Od skupno 7.192.670 je najvišja cena pri m≤69 enaka −6.307.463, pri m≥70 pa −15.634.471. Računa tudi lokalni vektor iz prva_e.py, vendar pri G izrecno prepove uporabo indeksa 88. Izpusti preverjanje drugega največjega nivoja Y pri G. Preizkus te različice lahko nadomesti preizkus iz §6.
