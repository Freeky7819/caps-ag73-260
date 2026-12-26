---
id: X-20261220-kape-isti-dvig
tip: test
naslov: Skupna kapa pri vseh pogledih na 263 in 262 točk
veja: kape
status: PASS
datum: 2026-12-20
predregistracija: PREDREG.md
kontekst: polni-repo
povezave: []
slovar: []
---

# Kaj morajo videti vsi opazovalci iste kape

**Za zamrznjeno mejo 262** začni pri [VERIGA262.md](https://github.com/Freeky7819/vmes-lab/blob/d1fd419aa9200cc7559c8bf202513f2fe5b4cc8a/ros/testi/X-20261219-kape-kompas/astra/VERIGA262.md). Tam so izrek, predpostavke, vhodna commita, ukazi in obseg preverbe. Pri izključitvi hipotetične **263**-kape lahko vse poglede E, F in G vprašamo, ali je smeri E največ 69 ali vsaj 70. Za isto kapo je odgovor en sam. Skupni dokaz je v [PRVA_E](PRVA_E.md), zaključek za H in I v [PRAG](PRAG.md). Dodatek [POSNETEK262](POSNETEK262.md) omogoča ločen izvoz obeh posnetkov in primerjavo uvozov ter izpisov.

**Za odprto mejo 261** obravnavamo hipotetično **262**-kapo. Oznake profilov se zato spremenijo. Na prilagojenem seznamu odpadejo kot prvi K, J in I. Pri prvem H=(100,100,62) dobimo nujne pogoje. [Pregled rezultatov in omejitev](REZULTATI.md) loči obe velikosti. Znižanje na 261 ostaja odprto.

## Ponovitev posameznih korakov

Iz imenika te datoteke v drevesu z mapami iz A in S, za nove preizkuse še z dodatnimi datotekami #280 po zamrznitvi. Za večino programov zadošča Python 3.10+ in standardna knjižnica. Pri `osem.py` in `dva_para.py` glej [DVA_PARA](DVA_PARA.md) za odvisnosti, med njimi NumPy in Numba. Vhodnih geometrijskih in klasifikacijskih izrekov posamezni programi sami ne dokazujejo znova.

| Namen | Overitelji in izpisi |
|---|---|
| Kontrola prejšnjega H pri 264 | [kontrola264.py](kontrola264.py) · [izpis](rezultati/kontrola264.txt) |
| Napovedana I in H pri 263 | [PRAG](PRAG.md) · [I](rezultati/i.txt) · [H](rezultati/h.txt) · [popolnost](rezultati/popolni.txt) |
| Skupna cena E,F,G pri 263 | [PRVA_E](PRVA_E.md) · [izpis](rezultati/e.txt) · [priči za različno moč testov](rezultati/mesanica.txt) |
| Dodatna pot za F in različica brez omejitve za 99 v G | [PRVA_F](PRVA_F.md) · [F](rezultati/f.txt) · [bližnja](rezultati/f_blizu.txt) · [prosta G](rezultati/prosta_g.txt) |
| Razcep pri 98 in 28 izbrisih | [rob98.py](rob98.py) · [izpis](rezultati/rob98.txt) |
| Oddaljena 99 in 100 | [DVA_PARA](DVA_PARA.md) · [osem](rezultati/osem.txt) · [dva para](rezultati/dva_para.txt) |
| K,J,I pri 262 | [ROB262](ROB262.md) · [izpis](rezultati/rob262.txt) · [I-DD](rezultati/rob_dd.txt) |
| H pri 262 | [RANG_H](RANG_H.md) · [NIC_H](NIC_H.md) · [SOP_H](SOP_H.md) · [GLOBALNI_H](GLOBALNI_H.md) |

Prvi sklop pri 263 s kontrolami in dodatnimi potmi

```sh
python -B -X utf8 kontrola264.py
python -B -X utf8 popolni.py
python -B -X utf8 overi_i.py
python -B -X utf8 overi_h.py
python -B -X utf8 f_blizu.py
python -B -X utf8 prva_f.py
python -B -X utf8 prva_e.py
python -B -X utf8 prosta_g.py
python -B -X utf8 mesanica.py
python -B -X utf8 rob98.py
```

Raziskovalni del pri 262 za nadaljevanje proti 261

```sh
python -B -X utf8 osem.py 3
python -B -X utf8 dva_para.py
python -B -X utf8 rob262.py
python -B -X utf8 rob_dd.py
python -B -X utf8 rang_h.py
python -B -X utf8 nic_h.py
python -B -X utf8 sop_h.py
python -B -X utf8 globalni_h.py
python -B -X utf8 trojni_h.py
```

[Prvotna napoved](PREDREG.md) · [evidenca in poreklo](EVIDENCA_DATOTEK.md) · [prvi pilot](../X-20261220-kape-isti-rez/README.md)
