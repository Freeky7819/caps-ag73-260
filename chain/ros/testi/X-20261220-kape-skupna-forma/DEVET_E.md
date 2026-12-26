# Devet smeri ob prisotni E in notranjem težišču

Sence · 20. decembra 2026

**Trditev ob vhodih spodaj.** Naj bo K ⊂ F₃⁷ kapa velikosti 262, ki vsebuje svoje težišče g in ima smer E=(101,101,60). V eni od smeri E, F=(101,100,61) ali G=(101,99,62) ima eden od slojev s 101 točko vsaj devet smeri s profilom P=(40,40,21) ali Q=(40,39,22) skupaj.

**Povezava z [DEVET](https://github.com/Freeky7819/vmes-lab/blob/ed3c34be0b6d193d2e0ea27bd994fe62e8614f95/ros/testi/X-20261220-kape-skupna-forma/DEVET.md).** Če noben oddaljeni 101-točkovni sloj v K ne doseže devet P ali Q skupaj, ima K smer E in g leži zunaj K. V tem primeru sta pri E oba velika sloja oddaljena, imata rang vsaj dve in oba imata svoji težišči zunaj sebe. Za vsak tak sloj je potrebnih tudi vsaj pet smeri R=(40,38,23), saj je P+Q+R≥13.

## Vhodi

1. Vzamemo geometrijske in klasifikacijske predpostavke iz [NOTRANJI_F](https://github.com/Freeky7819/vmes-lab/blob/6a902c33668f0ce70eea8df19cecbd6c62bd2949/ros/testi/X-20261220-kape-skupna-forma/NOTRANJI_F.md), zlasti prečne omejitve B196, DVA_PARA in Astrine rezultate MESANI101, HIST100 in STIRI99 na `454440acc5a046ae8e5f0333239093098bd37a8e`. Vsi veliki sloji v E, F, G so oddaljeni. Tu je dovoljena prečna E. Iz NOTRANJI_F uporabljamo metodo, mreže in vhode. Spodnja meja za število F ni potrebna.
2. Uporabimo [STO_ENA_NIVOJI](https://github.com/Freeky7819/vmes-lab/blob/25d0ca307a37ee5b53823f19e53fa82108e11ade/ros/testi/X-20261220-kape-skupna-forma/STO_ENA_NIVOJI.md) z vsemi tam navedenimi vhodi. Tega koraka ne smemo zamenjati z domnevo o legi težišča posameznega sloja glede na g. Izračun potrebujemo za **vsak** od dveh velikih slojev E in za prvi sloj vsake F ali G.

## Skupna cena

Za protislovje privzemimo P+Q≤8 v vsakem od teh slojev. Označimo vse smeri E, F in G. Uporabimo dvojne cene, vzorce pri notranjem g, pet stolpcev centriranih indikatorjev in skupni kvadrat iz NOTRANJI_F. Ista vrstica iz matrike za mesto g je pri E enaka (202), pri F (−100,−61) in pri G (163,−62). Pri E povprečimo lokalno ceno po obeh vrstnih redih velikih slojev.

* V vsaki vrstici s 101 točko uporabimo namesto dveh energijskih mest števili 364·[P ali Q] in 8−364·[P ali Q], kakor v DEVET. To sta mesti 23 in 24, pri drugem velikem sloju E tudi 40 in 41.
* Po STO_ENA_NIVOJI je rang vsake centrirane forme takega sloja vsaj dve. Pri izračunu spodnje meje za tabele in produkte izločimo ranga 0 in 1 za koeficientno trojico (1,0,0), pri E tudi za (0,1,0). Vse druge forme ohranijo celoten seznam. Program izračuna spodnje meje za vseh šest kombinacij smeri in ničelnosti vektorja S v vsakem od obeh razcepov.
* Število m₀ smeri E je pozitivno celo število. V prvi veji veljata m₀≥1 in m₀≤20, v drugi m₀≥21. Za vsako uporabljeno neenakost s(m₀−b)≥0 vzamemo vrstico r nenegativnih uteži iz polja `R` v potrdilu. K skupni ceni pred podvojitvijo dodamo

      364 · s(m₀−b) Σᵢ rᵢ mᵢ,

  kjer mᵢ šteje smeri E, F, G po vrsti. Ta člen je nenegativen. V vsakem od 364 šopov skozi oznako i zapišemo s rᵢ([i=0]−b). Neurejeni par različnih smeri z oznakama i,j v svojem edinem skupnem šopu prispeva še 364 s(rᵢ[j=0]+rⱼ[i=0]). To da natanko navedeno vsoto. Preverjevalnik vsebuje oba razcepa neposredno, tako da potrdilo ne more spremeniti intervalov.

Po vseh šopih z oznako mora biti vsota dvojnih cen nenegativna. Vsaj en tak šop obstaja zaradi E. Naslednji pregled pokaže strogo negativnost na vsakem izmed njih.

| Število E | Začetna smer | Mreže | Največja dvojna cena |
|---|---|---:|---:|
| 1–20 | [E](rezultati/devet_e_0e.txt) | 2.966.923 | −56.923.792 |
| 1–20 | [F](rezultati/devet_e_0f.txt) | 3.034.619 | −41.981.576 |
| 1–20 | [G](rezultati/devet_e_0g.txt) | 3.079.504 | −71.482.754 |
| ≥ 21 | [E](rezultati/devet_e_1e.txt) | 2.966.923 | −59.462.414 |
| ≥ 21 | [F](rezultati/devet_e_1f.txt) | 3.034.619 | −41.674.992 |
| ≥ 21 | [G](rezultati/devet_e_1g.txt) | 3.079.504 | −241.665.734 |

## Ponovitev

[Preverjevalnik](devet_e.py) in [celoštevilsko potrdilo](devet_e.json) uporabljata standardni Python 3.10+ in lokalne funkcije iz NOTRANJI_F ter SAM_F. Po potrditvi vhodov zaženemo

```sh
python -B -X utf8 devet_e.py
```

Za razdeljeni pregled uporabimo isti ukaz z enim izmed argumentov 0E, 0F, 0G, 1E, 1F, 1G. Prva števka tu izbere interval za m₀. Skupaj je 18.162.092 pregledov mrež. Primer prisotne E z zunanjim težiščem K ostaja odprt.
