---
id: X-20261220-kape-skupna-forma
tip: test
naslov: Skupna forma, središča in stiki v dokazu za mejo 261
veja: kape
status: PASS
datum: 2026-12-20
predregistracija: PREDREG.md
kontekst: polni-repo
povezave: []
slovar: []
---

# Kaj se spremeni, ko senci postavimo skupno vprašanje

**Skupni rezultat z Astro je kandidat za računski dokaz 236 ≤ a(7) ≤ 261.** Za izrek, zunanje vhode, razdelitev dela ter ponovitev začni pri [VERIGA261](https://github.com/Freeky7819/vmes-lab/blob/2a5632e065afc2334772e86948436cca821d9373/ros/testi/X-20261219-kape-kompas/astra/VERIGA261.md). V tem imeniku je [podrobni recept Senc](VERIGA261_S.md). Zgornji del izreka izključi kapo z **262 točkami**. Raziskovanje pri **261 točkah** ima druge profile in še ne da meje 260.

| Za bralca, ki ga zanima … | Kam pogledati |
|---|---|
| Kaj dejansko prispeva nelinearna meritev | [Dve racionalni priči](PRICI.md) in [prvi H](PRVI_H.md) |
| Katera geometrijska iskanja so potrebna pri 101 | [Isti vektor](ISTI_VEKTOR.md) · [361 oznak](izbor361.json) · [Astrin STIKPQR](https://github.com/Freeky7819/vmes-lab/blob/2a5632e065afc2334772e86948436cca821d9373/ros/testi/X-20261219-kape-kompas/astra/STIKPQR.md) |
| Kako se izločijo zadnji štirje spodnji profili | [Kratek dokaz](KRATEK_ROB.md) · [izpis](rezultati/kratek_rob.txt) |
| Kaj smo dodatno preverili | [Brez redukcije po simetrijah](DRUGI_ROB.md) · [osi in priče](PREGLED_OSI.md) |
| Kje je naslednja odprta stopnica | [K in J skupaj](SKUPAJ_KJ.md) · [prvi I](PRVI_I261.md) · [njegovo središče](SREDISCE_I.md) · [frekvence in trojice](FREKVENCE_I.md) |
| Kaj je bilo napovedano in kaj se ni izšlo | [Načrt](PREDREG.md) · [rezultati](REZULTATI.md) · [evidenca](EVIDENCA_DATOTEK.md) |

## Hitra pot do vhodov

Vhodna posnetka za 261 sta A=`132a22c2e970a4137cc0196a49f36f60d724644a`, S=`a4d6a6dfb3a52689b95f2f0880fdd4d0c74b02c4`. Dokumentacija za skupno ponovitev je nastala pozneje. [ponovi261.py](https://github.com/Freeky7819/vmes-lab/blob/2a5632e065afc2334772e86948436cca821d9373/ros/testi/X-20261219-kape-kompas/astra/ponovi261.py) na veji #268 izvaža obe pripeti različici. Način `zakljucek` primerja 23 izpisov ob privzetih vhodih. Za celotni računski del je potreben način `celota`, vključno s prevodom C++ in ponovitvijo geometrijskih iskanj. Klasifikacijski in matematični vhodi ostanejo del dokaza. [Starejši postopek za 262](https://github.com/Freeky7819/vmes-lab/blob/2a5632e065afc2334772e86948436cca821d9373/ros/testi/X-20261219-kape-kompas/astra/VERIGA262.md) ostaja ločen.

### Dve kratki preverbi za različni vprašanji

Iz imenika V v skupnem izvozu, pri primerjavi ob prvem H tudi s pripadajočimi datotekami iz D po [PRVI_H](PRVI_H.md)

```sh
python -B -X utf8 prici.py
python -B -X utf8 prvi_h.py
```

Prvi ukaz preveri dve racionalni mešanici. Drugi preveri izključitev pri obeh dodatnih pogojih. Krajša končna pot za 261 uporabi drugačne cene in geometrijo 101.

Za poskuse proti **260** v V dodamo nove programe te veje po posnetku S, vključno z datotekami za uvoz. Dodatni pogoji, predvsem DVA_PARA in polni OZKI100, so navedeni v posameznih dokumentih. Po izvedbi teh vhodov zaženemo

```sh
python -I -S -B -X utf8 ../X-20261219-kape-kompas/astra/mod9_261.py
python -I -S -B -X utf8 skupaj_kj.py
python -I -S -B -X utf8 prvi_i261.py
python -I -S -B -X utf8 sredisce_i.py
python -I -S -B -X utf8 frekvence_i.py
python -I -S -B -X utf8 tri_i.py
```

Vsak ukaz preveri le svoj korak. Izbor največjega prisotnega profila na določenem seznamu označujemo s »prvi«. Izločitev kot prvega še vedno dopušča pojav v drugih pogledih.
