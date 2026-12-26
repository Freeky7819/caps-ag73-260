# Tri forme postanejo odvisne na skupni hiperravnini

Sence · 20. decembra 2026 · Nadaljevanje [NIC_H](NIC_H.md) za iskanje meje 261. Datoteke verige za 262 ostanejo enake.

**Trditev.** Naj bo H=(100,100,62) prvi prisotni profil na prilagojenem seznamu pri hipotetični 262-kapi v F₃⁷. Tedaj obstaja vsaj ena smer H, za katero neka od 13 kombinacij Qc iz [RANG_H](RANG_H.md) zadošča vsaj enemu od pogojev

* rang Qc je največ 1,
* Qc je ničelna na jedru funkcionala w ↦ w(S).

V obeh primerih so tri forme Qx, Qy, Qz linearno odvisne po omejitvi na neki petdimenzionalni podprostor prostora normal. Pri rangu 1 je Qc večkratnik kvadrata linearne forme in vzamemo njeno jedro. Pri rangu 0 lahko izberemo katerokoli hiperravnino. V drugem primeru je v koordinatah s prvo spremenljivko w(S) vsak člen Qc deljiv z njo. Če ima taka Qc rang 2, je produkt dveh neodvisnih linearnih form.

Potrebujemo vhode iz [ROB262](ROB262.md), [RANG_H](RANG_H.md) in [NIC_H](NIC_H.md). Za vsako smer H sta obe veliki vrstici oddaljeni po BB262 in H262. Od tod veljata OD98 in [DVA_PARA](DVA_PARA.md). Pri prečnih profilih uporabimo P103 in popolnost. Profil (108,96,58) je dovoljen. Po NIC_H je v **vsaki** smeri H vsota težišč S neničelna.

## 1. En račun na vseh 364 mrežah skozi H

Pišimo d=[w(S)=0], u=(Qx(w),Qy(w),Qz(w)). Za vsako urejenost vrstic X,Y uporabimo na posamezni mreži

    P = w₀·V + z(d,u) + Σ_{c,j} A_{c,j} [c·u=0] vⱼ.

Tu je w₀ vektor uteži. A je nenegativna. V ima indekse 0 do 63 iz RANG_H, s spremembo na mestu 61 iz §2. Prvih osem koordinat daje po 364 smereh vsoto nič. Ostale, z izjemo mesta 61, imajo nenegativno vsoto in nenegativne uteži. Za vsako vrstico j je vⱼ njen drugi moment iz NIC_H §2.

Po RANG_H za F_c(d,s)=Σ_{u:c·u=s} z(d,u) velja

    9 z(d,u) = Σ_c F_c(d,c·u) − 4 Σ_v z(d,v).

Za vse smeri skupaj odštejemo 4(243 Σ_v z(0,v) + 121 Σ_v z(1,v)). Preostali del razdelimo po 13 oznakah c. Za vsako naštejemo možne histograme Qc zunaj jedra in na jedru, kot jih da `signatures(1)`. V vsakem histogramu dobimo tip forme iz vsote obeh delov in tip zožitve iz drugega dela. To sta ranga in izbiri diagonale v razsežnostih 6 in 5. Funkcija `types` preveri enoličnost. V nasprotju s trditvijo bomo predpostavili, da ima vsaka forma v šestih dimenzijah rang vsaj 2 in rang zožitve vsaj 1. S tem mislimo rang v celotnem prostoru in v jedru.

Vsoti F_c prištejemo 9 Σⱼ A_{c,j} L(Qc,nⱼ) po [NIC_H §§2–3](NIC_H.md). Dovolimo si še nekaj odšteti. Za vsako premico L štirih projektivnih oznak in vsak izbrani p na njej po NIC_H §4 velja

    D(L,p) = Σ_{c∈L} rank Qc − 3 rank Qp ≥ 0.

To velja tudi za zožitve, ker imajo vse isto jedro funkcionala kot domeno. Zato smemo od spodnje meje odšteti 9-kratnik nenegativne kombinacije teh D. Člene razporedimo po c. Za vsako c posebej vzamemo minimum po vseh njenih dopustnih histogramih. Tudi če minimumi med seboj niso združljivi, je tako dobljena spodnja meja varna.

Rezultat za devetkratno vsoto tabel in energij je **vsaj 855** pri vsaki urejenosti vsake H. V seznamu AMP je indeks 3i+j za i-to oznako c in j-to vrstico, od 0. Premice so leksikografsko urejene četverice indeksov oznak. V seznamu DUAL je indeks 8l+4b+j za premico l, polni prostor pri b=0 ali zožitev pri b=1 in j-to točko na tej premici.

## 2. En račun na celotnem šopu

Zᵢ je mali sloj smeri H z oznako i. Na mestu 61 pri pogledu iz smeri i na šop B uporabimo

    W(i,B) = 62·200 + 364 Σ_{j∈B, j≠i, j tipa H} (262 |Zᵢ∩Zⱼ| − 62²).

Po vseh H in vseh šopih skoznje je vsota teh členov enaka

    364·262 ‖Σᵢ (1_{Zᵢ} − 62/262)‖² ≥ 0.

Normo računamo na isti množici 262 točk. Diagonala je prvi člen W. Vsak urejeni par različnih smeri nastopi v enem samem šopu. Utež W je ista za vse H. Vsak pogled šteje dvakrat zaradi obeh vrstnih redov X,Y. Zato je celotna vsota P nenegativna, čeprav vsota W za eno samo smer morda ni.

Program pri eni mreži našteje še preostale tri smeri istega šopa. Pri vsaki dodatni H zahteva dovoljeni drugi nivo obeh velikih vrstic. Preostale smeri ohrani. Vsoto P izračuna iz **vseh** H istega šopa, vsako v obeh vrstnih redih X,Y. V kodi je `SWAP` permutacija ustreznih blokov v V. Zamenjava prvih dveh vrstic pusti Z in W pri miru. Seznam mrež sme isti šop opisati večkrat. Potrebna je zgornja meja za vsak posamezni šop. V dokazu nato šope, ki vsebujejo H, štejemo po enkrat.

| Število H v šopu | Mreže v pregledu | Največja vsota P |
|---:|---:|---:|
| 1 | 3.708.694 | −4.445.455 |
| 2 | 21.654 | −9.335.178 |
| 3 | 58 | −2.705.735.540.448 |

Vse vsote so strogo negativne. Ker obstaja vsaj ena H, dobimo protislovje. Sklep je eksistenčen. Smer H, ki jo dobimo, ni nujno vnaprej izbrana.

## 3. Ponovitev

Iz tega imenika s Pythonom 3.10+ in standardno knjižnico po pregledu navedenih vhodov

```sh
python -B -X utf8 nic_h.py
python -B -X utf8 sop_h.py
```

[Program](sop_h.py) · [izpis](rezultati/sop_h.txt). Od 3.731.281 mrež ostane 3.730.406. Na dodatnem pogledu odpade 875 mrež. Oblike in uteži so preverjene s celimi števili. To še ne izključuje H.
