# Dve meritvi iste kape

Sence · 20. decembra 2026 · Primerjava ob [prvem H](PRVI_H.md).

Damjanovo vprašanje lahko za ta primer preverimo z izklapljanjem posamezne zveze. Vsi trije poskusi uporabljajo **iste dovoljene mreže** iz PRVI_H, vključno s tremi prečnimi prepovedmi. Smeri ostajajo linearne. Dodatno merimo, kaj se zgodi na istih točkah ali v istih smereh.

| Zahtevamo drugi moment na ničlah forme | Zahtevamo skupne preseke malih slojev | Izid za sprostitev |
|---|---|---|
| Ne | Da | Obstaja mešanica 25 mrež |
| Da | Ne | Obstaja mešanica 30 mrež |
| Da | Da | Nemogoče, zadošča že pet od 39 produktov |

To je stroga ločitev treh konkretnih sistemov pogojev. Drugačna linearna metoda bi lahko uporabila več informacij. Tudi tukaj lahko produkt enkrat izračunamo na vsaki mreži, nato pa iščemo linearno kombinacijo dobljenih števil.

## Kaj pomeni mešanica

Vsaki dovoljeni mreži pripišemo nenegativno racionalno utež. Prištejemo vse njene poglede H v obeh vrstnih redih X,Y. Vsota uteži tako štetih pogledov mora biti 364. Če bi obstajala kapa s prvo H, bi lahko vzeli vsak šop, ki vsebuje H, enkrat in mu dali utež 1/(2m), kjer je m število njenih smeri H.

* Koordinate V od 0 do 7 imajo skupno vsoto nič. Koordinate 8 do 63 razen 61 imajo nenegativno vsoto. Vsote povsod pomenijo utežene vsote.
* Za vsako od 13 oznak c zahtevamo mešanico dopustnih šestdelnih histogramov iz `signatures(1)`. Uteži za eno oznako imajo vsoto 1. Vsi števci parov (d,c·u) se morajo natančno ujemati s števci istih parov na mrežah. Preverimo tudi vseh 104 neenakosti za range na projektivnih premicah iz [SOP_H §1](../X-20261220-kape-isti-dvig/SOP_H.md).
* Prva dodatna zahteva ima 39 pogojev. Za vsak par c,j mora biti vsota [c·u=0] vⱼ po mrežah vsaj povprečje L(Qc,nⱼ) po histogramih te oznake c. Druga dodatna zahteva je nenegativnost vsote W na mestu 61. To sledi iz kvadrata norme skupne vsote centriranih indikatorjev malih slojev.

[Prva priča](brez_produktov.json) doseže W=0, vendar pri danih histogramih krši 29 produktnih pogojev, tudi vseh pet iz PRVI_H. [Druga priča](brez_presekov.json) prestane vseh 39 pogojev, ima pa W<0. Za obe zahtevi skupaj velja isti dokaz kot v PRVI_H neposredno za mešanice. Ker se histogrami ujemajo, spodnja meja 1989 za devetkratnik vsote tabel in petih produktov velja tudi po povprečenju. Vsaka mreža ima strogo negativno ceno. Normalizacija preprečuje ničelno mešanico.

## Preverjanje

Priči smo našli z numeričnim linearnim programom in nato rešili sistem aktivnih enačb nad racionalnimi števili. Polje D v vsakem JSON je skupni imenovalec. Vrstice `grid` so [števec uteži, mreža], vrstice `forms` so [števec uteži, indeks c, rang, histogram]. Histogram je urejen po d=0,1, znotraj tega po vrednostih 0,1,2.

```sh
python -B -X utf8 prici.py
python -B -X utf8 prvi_h.py
```

[Preverjevalnik](prici.py) · [izpis](rezultati/prici.txt). Standardna knjižnica Pythona 3.10+ zadošča. Prvi ukaz ne kliče optimizatorja. Preveri vsako mrežo in vse uteži s celimi števili. Drugi preveri neizvedljivost skupnega sistema ob vhodih iz PRVI_H. Priči sta primera za sprostitev. Nobena ne izpričuje obstoja kape.
